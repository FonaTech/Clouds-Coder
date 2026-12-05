import unittest
from unittest import mock

import Clouds_Coder as cc
import test_context_memory_recall as fixtures
from test_read_compaction_visibility import tool_pair


def budget(used):
    limit = 100_000
    return {"effective_limit": limit, "used": used, "left": limit - used, "left_percent": 100 - used / 1000}


def user(text):
    return {"role": "user", "content": text}


class CompactionRecoveryTests(unittest.TestCase):
    def session(self):
        state = fixtures.ContextMemoryRecallTests().bare_session()
        state.active_agent_role = ""
        state.agent_messages = []
        state.manager_context = []
        state.contexts = {}
        state.last_compact_ts = 0.0
        state.context_recovery_index = {}
        return state

    def test_light_recovery_keeps_exact_reference_and_reuses_wire_prefix(self):
        state = self.session()
        raw = "PRECISION_SOURCE=47\n" + "Archived body. " * 1000
        state.messages.extend(tool_pair("source", "read_file", {"path": "data/input.txt"}, raw))
        state.messages.extend(tool_pair("unrelated", "read_file", {"path": "other.txt"}, "Unrelated body. " * 1000))
        for idx in range(2):
            state.messages.extend(tool_pair(f"recent{idx}", "list_skills", {}, "recent result"))
        state.messages.append(user("Continue work using data/input.txt."))
        state._tool_memory_pinned_tool_message_ids = mock.Mock(return_value=set())
        state._microcompact_protected_ids = mock.Mock(return_value=set())
        state._active_next_call_context_metrics = mock.Mock(side_effect=[budget(42_000), budget(42_300)])
        state._emit = mock.Mock()

        self.assertFalse(state._apply_auto_compact_if_needed(metrics=budget(76_000)))
        note = state.messages[-1]
        self.assertEqual(note["control_tag"], "context-compaction-recovery")
        self.assertTrue(state._is_ui_hidden_runtime_message(note))
        self.assertIn("PRECISION_SOURCE=47", note["content"])
        self.assertNotIn("Unrelated body", note["content"])
        identity = state.context_recovery_index["single"]["data/input.txt"]
        result = state._full_history_archive().recall({"archive_id": identity, "field": "content", "start_char": 0, "char_count": 21})
        self.assertEqual(result["matches"][0]["content"], raw[:21])

        client = cc.OllamaClient("http://model.test", "demo", provider="openai_compat")
        first = client._prepare_request_messages(state.messages, "openai_compat")
        state.messages.extend([{"role": "assistant", "content": "Reviewed."}, user("Continue with data/input.txt.")])
        state._apply_auto_compact_if_needed(metrics=budget(43_000))
        second = client._prepare_request_messages(state.messages, "openai_compat")
        self.assertEqual(second[:len(first)], first)
        self.assertEqual(sum(row.get("control_tag") == "context-compaction-recovery" for row in state.messages), 1)

    def test_tier_two_recovers_a_decision_and_tier_three_keeps_a_locator(self):
        for tier in (2, 3):
            with self.subTest(tier=tier):
                state = self.session()
                raw = "Validated migration order: schema before data."
                state.messages = [{"role": "assistant", "content": raw, "thinking": "PRIVATE_ANALYSIS"}]
                state._archive_full_context()
                before = [dict(state.messages[0])]
                state.messages = [user("Continue the migration.")]
                self.assertEqual(state._recover_compacted_context("single", tier, before, budget(95_000), budget(34_000)), 1)
                note = state.messages[-1]
                self.assertIn("archive_id", note["content"])
                self.assertEqual(raw in note["content"], tier == 2)
                self.assertNotIn("PRIVATE_ANALYSIS", note["content"])

    def test_full_compaction_can_recover_evidence_rewritten_by_microcompact(self):
        state = self.session()
        state._maybe_create_checkpoint = mock.Mock()
        state._build_state_handoff = mock.Mock(return_value="TASK_STATE")
        state._open_work_brief = mock.Mock(return_value="PENDING_WORK")
        state._failure_aware_brief = mock.Mock(return_value="")
        state._compact_agent_contexts = mock.Mock()
        state._summarize_compact_rows = mock.Mock(return_value="HISTORICAL_SUMMARY")
        state._emit = mock.Mock()
        state._tool_memory_pinned_tool_message_ids = mock.Mock(return_value=set())
        state._microcompact_protected_ids = mock.Mock(return_value=set())
        state._active_next_call_context_metrics = mock.Mock(side_effect=[budget(85_000), budget(26_000), budget(26_250)])
        state.messages = tool_pair("evidence", "read_file", {"path": "current-task.txt"}, "EXACT_ARCHIVED_VALUE=73\n" + "body " * 300)
        for idx in range(18):
            state.messages.extend(tool_pair(f"stage{idx}", "list_skills", {}, "Unrelated output. " * 120))
        state.messages.append(user("Resume current-task.txt."))

        self.assertTrue(state._apply_auto_compact_if_needed(metrics=budget(87_000)))
        self.assertIn("EXACT_ARCHIVED_VALUE=73", state.messages[-1]["content"])
        self.assertEqual(state.context_last_compact_after["used"], 26_250)
        self.assertEqual(state._emit.call_args.args[1]["recovery_records"], 1)

    def test_new_focus_reopens_cold_evidence_without_duplicating_or_using_other_role(self):
        state = self.session()
        state._role_specific_context_is_live_call = mock.Mock(return_value=True)
        raw = "WORKER_RESULT=8 " + "evidence " * 300
        for row in tool_pair("worker-source", "read_file", {"path": "component.txt"}, raw):
            row["agent_role"] = "developer"
            state.agent_messages.append(row)
        state._archive_full_context()
        before = [dict(row) for row in state.agent_messages]
        state.agent_messages = []
        state._recover_compacted_context("developer", 1, before, budget(77_000), budget(40_000))
        self.assertEqual(state.agent_messages, [])

        state.context_recovery_index = state._normalize_context_recovery_index(state.context_recovery_index)
        state.agent_messages.extend([dict(user("Continue component.txt."), agent_role=role) for role in ("developer", "reviewer")])
        state._apply_auto_compact_if_needed(role="reviewer", metrics=budget(40_000))
        state._apply_auto_compact_if_needed(role="developer", metrics=budget(40_000))
        state._apply_auto_compact_if_needed(role="developer", metrics=budget(40_000))
        notes = [row for row in state.agent_messages if row.get("control_tag") == "context-compaction-recovery"]
        self.assertEqual(len(notes), 1)
        self.assertIn("WORKER_RESULT=8", notes[0]["content"])
        self.assertEqual(notes[0]["agent_role"], "developer")
        self.assertNotIn(notes[0], state._agent_context("reviewer"))

    def test_legacy_archive_backfills_on_first_followup(self):
        state = self.session()
        state.messages = tool_pair("older", "read_file", {"path": "historical.txt"}, "OLD_SOURCE=25")
        state._archive_full_context()
        state.messages = [user("Reopen historical.txt.")]
        state.last_compact_ts = 1.0
        state._apply_auto_compact_if_needed(metrics=budget(30_000))
        self.assertIn("OLD_SOURCE=25", state.messages[-1]["content"])

    def test_later_focused_path_can_be_restored_under_light_pressure(self):
        state = self.session()
        state.messages = tool_pair("older", "read_file", {"path": "next-step.txt"}, "DEFERRED_SOURCE=19")
        state._archive_full_context()
        before = [dict(row) for row in state.messages]
        state.messages = [user("Continue another step.")]
        self.assertEqual(state._recover_compacted_context("single", 1, before, budget(71_000), budget(70_000)), 0)
        state.messages.append(user("Resume next-step.txt."))
        state._active_next_call_context_metrics = mock.Mock(side_effect=[budget(70_000), budget(70_100)])
        self.assertFalse(state._apply_auto_compact_if_needed(metrics=budget(70_000)))
        self.assertIn("DEFERRED_SOURCE=19", state.messages[-1]["content"])

    def test_focus_can_select_a_window_beyond_the_start_of_an_old_result(self):
        state = self.session()
        body = "Unrelated inventory row.\n" * 500 + "Review authorization code: AR-256.\n"
        offset, excerpt = state._context_recovery_excerpt(body, "what was the review authorization code?", 1050)
        self.assertGreater(offset, 1000)
        self.assertIn("AR-256", excerpt)
        self.assertEqual(body[offset:offset + len(excerpt)], excerpt)

    def test_no_headroom_defers_recovery_and_live_result_shadows_archive(self):
        state = self.session()
        state.messages = tool_pair("old", "read_file", {"path": "source.txt"}, "OLD_VALUE=1")
        state._archive_full_context()
        before = [dict(row) for row in state.messages]
        state.messages = [user("Work on source.txt.")]
        self.assertEqual(state._recover_compacted_context("single", 3, before, budget(99_900), budget(99_800)), 0)
        self.assertIn("source.txt", state.context_recovery_index["single"])
        state.messages.extend(tool_pair("current", "read_file", {"path": "source.txt"}, "CURRENT_VALUE=2"))
        state._apply_auto_compact_if_needed(metrics=budget(30_000))
        self.assertNotIn("OLD_VALUE", str(state.messages))
