import re
import tempfile
import types
import unittest
from pathlib import Path

import Clouds_Coder as cc

QUESTIONS = [f"question {turn}: please check module {turn} and report each failure" for turn in range(6)]


def build_compacted_session(root: Path) -> cc.SessionState:
    """Six user turns of 40 tool rounds each, then a compaction that keeps 20 rows."""
    session = cc.SessionState(
        "bubbles", "Bubbles", root / "sessions", "http://127.0.0.1:11434", "demo-model",
        root / "skills", cc.CryptoBox(root / "codes"), root,
    )
    session.messages, session.operations, session.user_bubble_log = [], [], []
    ts = 1000.0
    for turn, question in enumerate(QUESTIONS):
        session.messages.append({"role": "user", "content": question, "ts": ts})
        session._record_user_bubble(question, ts)
        ts += 1
        for step in range(40):
            call_id = f"c{turn}-{step}"
            session.messages.append({"role": "assistant", "content": f"step {step}", "ts": ts, "tool_calls": [
                {"id": call_id, "type": "function", "function": {"name": "bash", "arguments": "{}"}}]})
            session.messages.append({"role": "tool", "content": "x" * 3000, "tool_call_id": call_id, "ts": ts + 0.1})
            session.operations.append({
                "id": f"op-{turn}-{step}", "seq": len(session.operations) + 1, "ts": ts + 0.2, "type": "command",
                "data": {"name": "bash", "command": "seq 1 1500", "output": "1\n" * 1500, "exit_code": 0},
            })
            ts += 1
    resume = {"role": "user", "content": "<compact-resume>\nsummary\n</compact-resume>", "ts": ts}
    session.messages = [resume] + session.messages[-20:]
    session._ui_runtime_state_ready = False
    return session


def user_texts(feed: list) -> list:
    return [row["text"] for row in feed if row.get("role") == "user" and row.get("user_input")]


class UserBubblesAfterCompactTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.session = build_compacted_session(Path(self.temp.name))

    def tearDown(self):
        self.temp.cleanup()

    def test_lite_and_full_snapshots_keep_every_user_message(self):
        for lite in (True, False):
            with self.subTest(lite=lite):
                feed = self.session.snapshot(lite=lite)["conversation_feed"]
                self.assertEqual(user_texts(feed), QUESTIONS)
                stamps = [float(row.get("ts", 0.0)) for row in feed]
                self.assertEqual(stamps, sorted(stamps))
                # Tool rows still fill the window; the user rows are added to it.
                self.assertTrue(any(row.get("type") == "command" for row in feed))

    def test_ide_agent_state_keeps_every_user_message(self):
        app = types.SimpleNamespace(_ide_session=lambda user_id, session_id: self.session)
        state = cc.AppContext.ide_agent_state(app, "local", "bubbles")
        users = [row for row in state["feed"] if row.get("role") == "user"]
        self.assertEqual([row["text"] for row in users], QUESTIONS)
        self.assertTrue(all(row.get("user_input") for row in users))
        self.assertLessEqual(len(cc.json_dumps(state).encode("utf-8")), cc.IDE_AGENT_STATE_MAX_BYTES)

    def test_payload_budget_drops_tool_rows_before_user_rows(self):
        rows = [{"id": f"u{i}", "role": "user", "user_input": True, "text": "q", "ts": float(i)} for i in range(3)]
        rows += [{"id": f"t{i}", "role": "system", "type": "command", "text": "y" * 4000, "ts": 10.0 + i} for i in range(60)]
        out = cc._enforce_ui_payload_budget({"conversation_feed": rows}, 64 * 1024)
        kept = out["conversation_feed"]
        self.assertEqual([row["id"] for row in kept if row.get("user_input")], ["u0", "u1", "u2"])
        self.assertLess(len(kept), len(rows))

    def test_file_buffer_pointer_shows_the_users_text(self):
        long_question = "please refactor the parser. " * 200
        stamp = 5000.0
        self.session._record_user_bubble(long_question, stamp)
        pointer = self.session._offload_to_file_buffer(long_question, label="compact-msg")
        self.assertTrue(pointer.startswith("[file_buffer:"))
        self.session.messages.append({"role": "user", "content": pointer, "ts": stamp})
        feed = self.session.snapshot(lite=False)["conversation_feed"]
        texts = user_texts(feed)
        self.assertEqual(texts[-1], long_question.strip())
        self.assertFalse(any(text.startswith("[file_buffer:") for text in texts))
        self.assertEqual(sum(1 for text in texts if text == long_question.strip()), 1)

    def test_runtime_rows_in_the_user_role_are_not_kept_as_user_messages(self):
        adjustment = "<live-user-adjustment id=\"3\" priority=\"high\" weight=\"1.00\">\n" + "z" * 5000 + "\n</live-user-adjustment>"
        self.session.messages += [
            {"role": "user", "content": self.session._offload_to_file_buffer(adjustment, label="compact-msg"), "ts": 6000.0},
            {"role": "user", "content": "[previous compact-resume archived; use context_recall for details]", "ts": 6001.0},
            {"role": "user", "content": "<loaded-skill name=\"x\">body</loaded-skill>", "ts": 6002.0,
             "_skill_notify": True, "_ui_text": "Skill loaded: x"},
        ]
        feed = self.session.snapshot(lite=False)["conversation_feed"]
        self.assertEqual(user_texts(feed), QUESTIONS)
        texts = [str(row.get("text", "")) for row in feed if row.get("role") == "user"]
        self.assertFalse(any(text.startswith("[file_buffer:") or text.startswith("[previous compact-resume") for text in texts))
        skill_rows = [row for row in feed if row.get("text") == "Skill loaded: x"]
        self.assertEqual(len(skill_rows), 1)
        self.assertNotIn("user_input", skill_rows[0])

    def test_frontends_keep_user_rows_when_trimming(self):
        app_js, ide_js = cc.APP_JS, cc.IDE_JS
        self.assertIn("if(role==='user'&&data.user_input)msgRow.user_input=true;", app_js)
        self.assertRegex(app_js, r"function _deltaAppendConversationRow\(row\)\{[^\n]*feed\[i\]\.user_input")
        self.assertIn("if(row.role==='user'&&row.user_input&&Number(row.ts||0)>0)return`feed-user:", ide_js)
        self.assertIn("if(row.user_input&&node)node.dataset.userInput='1';", ide_js)
        trim = re.search(r"function trimAgentMessages\([^\n]*", ide_js).group(0)
        self.assertIn("row.dataset.userInput!=='1'", trim)


if __name__ == "__main__":
    unittest.main()
