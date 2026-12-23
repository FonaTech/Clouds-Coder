"""Regression checks for real-response accounting and fresh source reuse.

Remote and local model acceptance is exercised separately by the real verifiers.
"""
import json
import os
import sqlite3
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

import Clouds_Coder as cc
from liquid_kernel.context import ModelTokenLedger


class CacheRuntimeTests(unittest.TestCase):
    @staticmethod
    def usage(raw):
        return cc.OllamaClient._usage_tokens({'raw': raw})

    def test_provider_cache_absence_zero_and_hit_remain_distinct(self):
        unknown = self.usage({'prompt_eval_count': 100, 'eval_count': 10})
        zero = self.usage({'usage': {'prompt_tokens': 100, 'completion_tokens': 10,
                                    'prompt_tokens_details': {'cached_tokens': 0}}})
        hit = self.usage({'usage': {'prompt_tokens': 100, 'completion_tokens': 10,
                                   'prompt_tokens_details': {'cached_tokens': 70}}})
        self.assertIsNone(unknown['cached_input_tokens'])
        self.assertFalse(unknown['cache_metrics_available'])
        self.assertEqual(zero['cached_input_tokens'], 0)
        self.assertEqual(hit['cache_hit_ratio'], 0.7)
        self.assertEqual(hit['total_tokens'], 110)
        ledger = ModelTokenLedger()
        for usage in (unknown, zero, hit):
            ledger.note_cache(usage)
        stats = ledger.snapshot()['cache']
        self.assertEqual((stats['reported_calls'], stats['input_tokens'], stats['cached_input_tokens']), (2, 200, 70))
        self.assertEqual(ModelTokenLedger(state=ledger.snapshot()).snapshot()['cache'], stats)

    def test_anthropic_cache_charges_input_and_responses_details_do_not_double_count(self):
        native = self.usage({'usage': {'input_tokens': 20, 'output_tokens': 10,
                                      'cache_read_input_tokens': 70, 'cache_creation_input_tokens': 30,
                                      'total_tokens': 30}})
        responses = self.usage({'usage': {'input_tokens': 120, 'output_tokens': 10,
                                         'input_tokens_details': {'cached_tokens': 70}}})
        self.assertEqual(native['prompt_tokens'], 120)
        self.assertEqual(native['total_tokens'], 130)
        self.assertEqual(responses['prompt_tokens'], 120)
        self.assertEqual(native['cached_input_tokens'], responses['cached_input_tokens'])

    def test_openai_stream_requests_usage_and_falls_back_on_rejected_option(self):
        client = cc.OllamaClient('https://example.invalid/v1', 'qwen', provider='openai_compat')
        history = [{'role': 'user', 'content': 'Question'}]
        frames = [
            'data: ' + json.dumps({'choices': [{'delta': {'content': 'OK'}, 'finish_reason': 'stop'}]}),
            'data: ' + json.dumps({'choices': [], 'usage': {
                'prompt_tokens': 100, 'completion_tokens': 1,
                'prompt_tokens_details': {'cached_tokens': 70, 'created_cache_tokens': 20},
            }}),
            'data: [DONE]',
        ]
        with mock.patch.object(client, '_iter_response_lines_url_with_retries', return_value=iter(frames)) as send:
            result = client.chat(history, response_stream=True)
        self.assertEqual(send.call_args.args[1]['stream_options'], {'include_usage': True})
        self.assertEqual(result['content'], 'OK')
        usage = cc.OllamaClient._usage_tokens(result)
        self.assertEqual((usage['cached_input_tokens'], usage['cache_creation_input_tokens']), (70, 20))
        rejection = cc.OllamaError('Invalid request', status=400, body='unknown field include_usage')
        with mock.patch.object(client, '_iter_response_lines_url_with_retries',
                               side_effect=[rejection, iter(frames[:1])]) as send:
            result = client.chat(history, response_stream=True)
        first, second = [call.args[1] for call in send.call_args_list]
        self.assertEqual(second, {key: value for key, value in first.items() if key != 'stream_options'})
        self.assertFalse(cc.OllamaClient._usage_tokens(result).get('cache_metrics_available'))

    def test_reset_preserves_answered_bootstrap_and_replay_checks_anchor(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            session = cc.SessionState(
                'cache-cont', 'Continuation', root/'sessions', 'http://127.0.0.1:11434', 'qwen',
                root/'skills', cc.CryptoBox(root/'Codes'), root/'repo', js_lib_root=root/'js',
                js_lib_download_enabled=False, web_search_enabled=False, defer_initial_persist=True,
            )
            user = {'role': 'user', 'content': 'Task A', 'ts': 1}
            control = {'role': 'user', 'content': '<single-no-plan-todo-bootstrap>prepare', 'ts': 2}
            snapshot = {'anchor': cc.OllamaClient._runtime_state_snapshot_anchor(control), 'text': 'state A'}
            answer = {'role': 'assistant', 'content': 'Done', cc.RUNTIME_STATE_SNAPSHOT_KEY: snapshot}
            unused_hint = {'role': 'user', 'content': '<single-no-plan-todo-bootstrap-retry>retry', 'ts': 3}
            session.messages = [user, control, answer, unused_hint]
            self.assertEqual(session._reset_runtime_state_locked(purge_runtime_hints=True), 1)
            self.assertEqual(session.messages, [user, control, answer])
            request = session.ollama._prepare_request_messages(session.messages, 'openai_compat')
            self.assertEqual(request[1]['content'], control['content'] + '\n\nstate A')
            self.assertNotIn(cc.RUNTIME_STATE_SNAPSHOT_KEY, request[2])
            shifted = session.ollama._prepare_request_messages([user, answer], 'openai_compat')
            self.assertEqual(shifted[0]['content'], 'Task A')

    def test_native_empty_object_tool_arguments_and_thinking_fragments(self):
        client = cc.OllamaClient('http://127.0.0.1:11434', 'qwen3.6:latest')
        client.context_token_limit, client.strict_output_token_limit = 48000, True
        rows = [
            {'message': {'thinking': 'Part '}}, {'message': {'thinking': 'two.'}},
            {'message': {'tool_calls': [{'function': {'name': 'list_files', 'arguments': {}}}]}},
            {'done': True, 'done_reason': 'stop', 'prompt_eval_count': 20, 'eval_count': 10},
        ]
        with mock.patch.object(client, '_iter_response_lines_url_with_retries', return_value=iter(map(json.dumps, rows))) as transport:
            result = client.chat([{'role': 'user', 'content': 'List files'}], tools=[{
                'type': 'function', 'function': {'name': 'list_files', 'parameters': {'type': 'object', 'properties': {}}}}],
                max_tokens=256, think=False)
        self.assertEqual(result['tool_calls'][0]['function']['arguments'], {})
        self.assertNotIn('args_error', result['tool_calls'][0])
        self.assertEqual(result['thinking'], 'Part two.')
        payload = transport.call_args.args[1]
        self.assertIs(payload['think'], False)
        self.assertEqual(payload['options'], {'temperature': 0.2, 'num_predict': 256, 'num_ctx': 48000})

    def test_native_stream_preserves_whitespace_and_split_inline_tags(self):
        client = cc.OllamaClient('http://127.0.0.1:11434', 'qwen3.6:latest')
        client.context_token_limit = 48000
        pieces = ['<thi', 'nk>private reasoning</thi', 'nk>', '```json\n', '{"text": "a ', 'b",\n', '"count": 2}', '\n```']
        rows = [{'message': {'content': piece}} for piece in pieces] + [{'done': True}]
        with mock.patch.object(client, '_iter_response_lines_url_with_retries', return_value=iter(map(json.dumps, rows))):
            result = client.chat([{'role': 'user', 'content': 'Return JSON'}])
        self.assertEqual(cc.decode_model_json_object(result['content']), {'text': 'a b', 'count': 2})
        self.assertEqual(result['thinking'], 'private reasoning')

    def test_reasoning_cannot_inflate_reserved_output_budget(self):
        client = cc.OllamaClient('https://example.invalid', 'claude-test', provider='anthropic')
        client.reasoning_supported, client.reasoning_style = True, 'anthropic'
        client.strict_output_token_limit = True
        with mock.patch.object(client, '_chat_anthropic', return_value={'content': 'ok'}) as transport:
            client.chat([{'role': 'user', 'content': 'Review'}], max_tokens=3000, effort='high')
        self.assertEqual(transport.call_args.kwargs['max_tokens'], 3000)
        self.assertLess(transport.call_args.kwargs['reasoning']['payload']['thinking']['budget_tokens'], 3000)

    def test_source_cache_reuses_unchanged_and_invalidates_same_size_mtime_edit(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'source.py'
            session = cc.SessionState.__new__(cc.SessionState)
            session._long_content_source_cache = {}
            session._source_fingerprint_cache = {}
            path.write_text('old value\n')
            first, fingerprint = session._read_text_and_fingerprint(path, 'source.py')
            original_stat = path.stat()
            again, _ = session._read_text_and_fingerprint(path, 'source.py')
            self.assertEqual(again, first)
            self.assertEqual(session.source_cache_hits, 1)
            path.write_text('new value\n')
            os.utime(path, ns=(original_stat.st_atime_ns, original_stat.st_mtime_ns))
            newer, new_fingerprint = session._read_text_and_fingerprint(path, 'source.py')
            self.assertEqual(newer, 'new value\n')
            self.assertEqual(fingerprint['source_size'], new_fingerprint['source_size'])
            self.assertNotEqual(fingerprint['source_sha256'], new_fingerprint['source_sha256'])
            session._read_text_and_fingerprint(path, 'source.py', fresh=True)
            self.assertEqual(session.source_cache_misses, 3)

    def test_telemetry_migrates_old_rows_and_counts_only_reported_cache(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'telemetry.sqlite'
            with sqlite3.connect(path) as connection:
                connection.execute('CREATE TABLE telemetry_events (id INTEGER PRIMARY KEY, ts REAL, boot_id TEXT, kind TEXT, '
                    'user_hash TEXT, session_id TEXT, app_id TEXT, name TEXT, status TEXT, duration_ms REAL, '
                    'prompt_tokens INTEGER, completion_tokens INTEGER, total_tokens INTEGER, provider TEXT, model TEXT)')
            store = cc.TelemetryStore(path)
            for cached in (None, 0, 70):
                store.record('llm_call', status='success', provider='test', model='m',
                    prompt_tokens=100, completion_tokens=10, total_tokens=110, cached_input_tokens=cached,
                    llm_scope='main' if cached==70 else 'auxiliary')
            dashboard = store.dashboard(types.SimpleNamespace(_lock=threading.RLock(), _session_mgrs={}))
            self.assertEqual(dashboard['tokens']['cache_measured_calls'], 2)
            self.assertEqual(dashboard['tokens']['cache_reported_prompt_tokens'], 200)
            self.assertEqual(dashboard['tokens']['cached_input_tokens'], 70)
            self.assertEqual(dashboard['models'][0]['cache_measured_calls'], 2)
            self.assertEqual(dashboard['cache_by_scope']['main']['cache_hit_ratio'], 0.7)
            self.assertEqual(dashboard['cache_by_scope']['auxiliary']['cache_measured_calls'], 1)
            self.assertEqual(dashboard['cache_by_scope']['auxiliary']['cache_hit_ratio'], 0.0)

    def test_live_state_only_changes_at_request_tail(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            session = cc.SessionState('cache-prefix', 'Prefix', root/'sessions', 'http://127.0.0.1:11434', 'qwen3.6:latest',
                root/'skills', cc.CryptoBox(root/'Codes'), root/'repo', js_lib_root=root/'js',
                js_lib_download_enabled=False, web_search_enabled=False, defer_initial_persist=True)
            session.ollama.provider = 'vllm'
            history = [{'role': 'user', 'content': 'Read the fixture'}, {
                'role': 'assistant', 'thinking': 'Need the exact data.', 'tool_calls': [{
                    'id': 'call', 'function': {'name': 'read_file', 'arguments': {'path': 'fixture.txt'}},
                }],
            }, {'role': 'tool', 'tool_call_id': 'call', 'content': 'verified result', '_unseen': True}]
            with mock.patch.object(session, '_runtime_environment_context_prompt_block', side_effect=['CLOCK_A', 'CLOCK_B']), \
                    mock.patch.object(session, '_single_agent_todo_alignment_prompt_block', side_effect=['TODO_A', 'TODO_B']), \
                    mock.patch.object(session.ollama, '_chat_openai_compat', return_value={'content': 'ok'}) as transport:
                for index in range(2):
                    session.runtime_round_budget = 20 + index
                    blocks = []
                    system = session._system_prompt(runtime_context=blocks)
                    session._chat_with_same_model_retry(history, system=system, runtime_context=blocks,
                        context_label='agent turn', max_tokens=256, retries=0)
            first, second = [call.args[0] for call in transport.call_args_list]
            self.assertEqual(first[:-1], second[:-1])
            self.assertIn('Need the exact data.', second[-2]['reasoning_content'])
            self.assertEqual(first[-1]['tool_call_id'], second[-1]['tool_call_id'])
            self.assertTrue(first[-1]['content'].startswith('verified result\n\n<clouds-runtime-state>'))
            self.assertIn('TODO_A', first[-1]['content'])
            self.assertIn('CLOCK_A', first[-1]['content'])
            self.assertIn('TODO_B', second[-1]['content'])
            self.assertIn('CLOCK_B', second[-1]['content'])
            self.assertIn('budget=21', second[-1]['content'])
            self.assertEqual(history[-1]['content'], 'verified result')
            self.assertNotIn('_unseen', history[-1])

    def test_request_tool_order_is_stable_and_keeps_membership(self):
        tools = [{'type':'function','function':{'name':name}} for name in ('write_file', 'read_file')]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            session = cc.SessionState('tool-order', 'Tools', root/'sessions', 'http://127.0.0.1:11434', 'demo',
                root/'skills', cc.CryptoBox(root/'Codes'), root/'repo', js_lib_root=root/'js',
                js_lib_download_enabled=False, defer_initial_persist=True)
            client = session.ollama
            client.provider = 'vllm'
            history = [{'role':'user','content':'Continue.'}]
            with mock.patch.object(client, '_chat_openai_compat', return_value={'content':'ok'}) as transport:
                for sequence in (tools, list(reversed(tools))):
                    session._chat_with_same_model_retry(history, tools=sequence, context_label='agent turn', retries=0)
                client.chat(history, tools=tools, auxiliary=True)
        sent = [call.kwargs['tools'] for call in transport.call_args_list]
        self.assertEqual(sent[0], sent[1])
        self.assertEqual([tool['function']['name'] for tool in sent[0]], ['read_file', 'write_file'])
        self.assertEqual(sent[2], tools)

    def test_retry_state_can_change_without_discarding_old_tool_exchanges(self):
        session = cc.SessionState.__new__(cc.SessionState)
        error = {'role':'tool','tool_call_id':'old','content':'Error: earlier result'}
        hint = {'role':'user','content':'<tool-retry>Latest</tool-retry>'}
        session.messages = [error, {'role':'user','content':'<tool-retry>Earlier</tool-retry>'}, hint]
        self.assertEqual(session._sanitize_runtime_context_for_model()['removed'], 1)
        self.assertEqual(session._model_history_with_retry_state(session.messages), ([error], hint))

    def test_skill_metadata_changes_in_runtime_tail_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            session = cc.SessionState(
                'skill-prefix', 'Skill metadata', root/'sessions', 'http://127.0.0.1:11434', 'qwen',
                root/'skills', cc.CryptoBox(root/'Codes'), root/'repo', js_lib_root=root/'js',
                js_lib_download_enabled=False, web_search_enabled=False, defer_initial_persist=True,
            )
            first, second = [], []
            with mock.patch.object(session, '_skill_metadata_capsule', side_effect=['SKILL_A', 'SKILL_B']):
                a = session._system_prompt(runtime_context=first)
                b = session._system_prompt(runtime_context=second)
            self.assertEqual(a, b)
            self.assertIn('SKILL SYSTEM:', a)
            self.assertIn('SKILL_A', first)
            self.assertIn('SKILL_B', second)

    def test_runtime_tail_keeps_media_parts_and_repaired_tool_pairs(self):
        client = cc.OllamaClient('https://example.invalid', 'vision', provider='vllm')
        user = {'role': 'user', 'content': 'Describe the image'}
        with mock.patch.object(client, '_chat_openai_compat', return_value={'content': 'ok'}) as transport:
            client.chat([user], media_inputs=[{'type': 'image', 'mime': 'image/png', 'data_b64': 'YQ=='}],
                runtime_context='current state')
        parts = transport.call_args.args[0][0]['content']
        self.assertEqual([part['type'] for part in parts], ['text', 'image_url', 'text'])
        self.assertEqual(parts[-1]['text'], 'current state')
        self.assertEqual(user['content'], 'Describe the image')
        calls = [{'id': call_id, 'function': {'name': 'read_file', 'arguments': {}}} for call_id in ('ok', 'missing')]
        history = [user, {'role': 'assistant', 'tool_calls': calls},
            {'role': 'tool', 'tool_call_id': 'ok', 'content': 'image metadata'}]
        with mock.patch.object(client, '_chat_openai_compat', return_value={'content': 'ok'}) as transport:
            client.chat(history, runtime_context='current state')
        request = transport.call_args.args[0]
        self.assertEqual([call['id'] for call in request[-2]['tool_calls']], ['ok'])
        self.assertEqual(request[-1]['content'], 'image metadata\n\ncurrent state')

    def test_mcp_catalog_is_stable_across_equivalent_rediscovery(self):
        manager = cc.MCPManager.__new__(cc.MCPManager)
        manager._lock = threading.RLock()
        alpha = {'name': 'alpha', 'inputSchema': {'properties': {'x': {'type': 'string'}, 'y': {'type': 'number'}},
            'required': ['y', 'x']}}
        proc = types.SimpleNamespace(state='ready', tools=[{'name': 'beta'}, alpha])
        manager.servers = {'provider': proc}
        manager._rebuild_specs()
        wire = json.dumps(manager.tool_specs())
        proc.tools.reverse()
        alpha['inputSchema']['properties'] = dict(reversed(list(alpha['inputSchema']['properties'].items())))
        alpha['inputSchema']['required'].reverse()
        manager._rebuild_specs()
        self.assertEqual(json.dumps(manager.tool_specs()), wire)
        proc.state = 'approval_required'
        manager._rebuild_specs()
        self.assertEqual(manager.tool_specs(), [])
        self.assertEqual(manager.tool_names(), set())

    def test_only_closed_successful_stage_reasoning_is_shortened_for_model(self):
        session = cc.SessionState.__new__(cc.SessionState)
        session.blackboard = {'project_todos': [{'id': 's1', 'category': 'plan_step', 'status': 'completed'}],
            'plan': {'step_results': {'s1': {'evidence': 'passed check', 'completed_at': 12}}}}
        reason = 'design constraint ' * 250 + 'Final decision: keep existing parsing behavior.'
        messages = [{'role': 'user', 'content': 'Fix the fixture'}]
        for i in range(8):
            messages.extend([
                {'role': 'assistant', 'thinking': reason, 'content': 'Public decision', 'tool_calls': [{'id': str(i)}]},
                {'role': 'tool', 'tool_call_id': str(i), 'result_ok': i != 1, 'content': 'source evidence', 'ts': 2 * i + 2},
            ])
        view = session._reasoning_history_for_model(messages, role='developer')
        self.assertLess(len(view[1]['reasoning_content']), len(reason))
        self.assertTrue(view[1]['reasoning_content'].endswith('keep existing parsing behavior.'))
        self.assertEqual(view[1]['content'], messages[1]['content'])
        self.assertEqual(view[2], messages[2])
        self.assertEqual(view[3], messages[3])
        self.assertEqual(view[-8:], messages[-8:])
        self.assertEqual(messages[1]['thinking'], reason)
        session.blackboard['project_todos'][0]['status'] = 'in_progress'
        self.assertEqual(session._reasoning_history_for_model(messages, role='developer'), messages)

        session.blackboard = {}
        session.todo = cc.TodoManager()
        closed = {'content': 'Read the source', 'key': 'read-source', 'status': 'completed', 'completed_at': 12.0}
        session.todo.items = [closed, {'content': 'Verify the fix', 'status': 'in_progress'}]
        messages[12]['_closed_flat_todo'] = ['external:read-source', 12.0]
        self.assertIn('reasoning_content', session._reasoning_history_for_model(messages)[1])
        closed['status'] = 'in_progress'
        self.assertEqual(session._reasoning_history_for_model(messages), messages)


if __name__ == '__main__':
    unittest.main()
