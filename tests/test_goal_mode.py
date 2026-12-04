import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import Clouds_Coder as cc


def make_session(root: Path) -> cc.SessionState:
    session = cc.SessionState(
        "goal", "Goal", root / "sessions", "http://127.0.0.1:11434", "demo-model",
        root / "skills", cc.CryptoBox(root / "codes"), root,
    )
    session.messages, session.operations = [], []
    return session


def set_goal(session: cc.SessionState, text: str = "/goal all tests in tests/ pass") -> dict:
    reply = session.goal_command(cc.SessionState.parse_goal_command(text))
    session._goal_turn_started_at = cc.now_ts()
    return reply


def add_tool_round(session: cc.SessionState, command: str = "pytest -q", output: str = "3 passed") -> None:
    stamp = cc.now_ts()
    session.messages.append({"role": "assistant", "content": "Running the tests.", "ts": stamp, "tool_calls": [
        {"id": f"c{stamp}", "type": "function", "function": {"name": "bash", "arguments": f'{{"command": "{command}"}}'}}]})
    session.messages.append({"role": "tool", "content": output, "tool_call_id": f"c{stamp}", "ts": stamp + 0.01})


class GoalCommandParsingTests(unittest.TestCase):
    def test_forms(self):
        parse = cc.SessionState.parse_goal_command
        self.assertIsNone(parse("please add a goal"))
        self.assertIsNone(parse("/goals"))
        self.assertEqual(parse("/goal"), {"action": "status"})
        self.assertEqual(parse("/GOAL status"), {"action": "status"})
        for word in ("pause", "resume", "clear"):
            self.assertEqual(parse(f"/goal {word}"), {"action": word})
        self.assertEqual(parse("/goal stop"), {"action": "clear"})
        cmd = parse("/goal --turns 12 --tokens 2m --time=90m make lint clean\nand keep the API")
        self.assertEqual(cmd["action"], "set")
        self.assertEqual(cmd["objective"], "make lint clean\nand keep the API")
        self.assertEqual((cmd["max_turns"], cmd["token_budget"], cmd["time_budget_seconds"]), (12, 2_000_000, 5400))
        self.assertNotIn("max_turns", parse("/goal fix it"))
        self.assertEqual(parse(f"/goal --turns {cc.GOAL_MAX_TURNS_LIMIT} fix it")["max_turns"], cc.GOAL_MAX_TURNS_LIMIT)
        self.assertEqual(parse("/goal propose on"), {"action": "preferences", "allow_model_proposals": True})
        self.assertEqual(parse("/goal Propose OFF"), {"action": "preferences", "allow_model_proposals": False})
        self.assertEqual(parse("/goal propose a cleaner API")["objective"], "propose a cleaner API")

    def test_bad_input_is_rejected(self):
        parse = cc.SessionState.parse_goal_command
        for text in ("/goal --turns 0 x", f"/goal --turns {cc.GOAL_MAX_TURNS_LIMIT + 1} x", "/goal --tokens lots x", "/goal --turns 3"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse(text)
        with self.assertRaises(ValueError):
            parse("/goal " + "x" * (cc.GOAL_OBJECTIVE_MAX_CHARS + 1))


class GoalLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.session = make_session(Path(self.temp.name))
        self.cards = []
        original = self.session._emit

        def capture(kind, data):
            if kind == "goal":
                self.cards.append(dict(data))
            return original(kind, data)

        self.session._emit = capture

    def tearDown(self):
        self.temp.cleanup()

    def evaluate_with(self, *verdicts):
        replies = list(verdicts)
        return mock.patch.object(self.session, "_goal_evaluate", side_effect=lambda evidence: replies.pop(0))

    def test_set_pause_resume_clear(self):
        reply = set_goal(self.session)
        self.assertEqual(reply["start_text"], "all tests in tests/ pass")
        self.assertEqual(self.session.goal_state["status"], "active")
        self.assertFalse(self.session.goal_command({"action": "resume"})["ok"])
        self.assertTrue(self.session.goal_command({"action": "pause"})["ok"])
        self.assertEqual(self.session.goal_state["status"], "paused")
        resumed = self.session.goal_command({"action": "resume"})
        self.assertTrue(resumed["resume_run"])
        self.assertEqual(self.session.goal_state["status"], "active")
        cleared = self.session.goal_command({"action": "clear"})
        self.assertEqual(cleared["goal"]["status"], "cleared")
        self.assertEqual(self.session.goal_state, {})
        self.assertEqual([card["phase"] for card in self.cards], ["set", "error", "pause", "resume", "clear"])

    def test_turn_budget_default_is_its_own_setting(self):
        self.session.max_agent_rounds = 64  # the per-run round limit is a different unit
        set_goal(self.session, "/goal fix it")
        self.assertEqual(self.session.goal_state["max_turns"], cc.GOAL_DEFAULT_MAX_TURNS)
        self.session.goal_default_turns = 12  # admin --goal_turns
        set_goal(self.session, "/goal fix it")
        self.assertEqual(self.session.goal_state["max_turns"], 12)
        self.assertIn('max_turns="12"', self.session._goal_prompt_block())
        self.session.goal_set_preferences({"max_turns": 5, "token_budget": 9000, "time_budget_seconds": 600, "other": 1})
        self.assertNotIn("other", self.session.goal_preferences)
        set_goal(self.session, "/goal fix it")
        goal = self.session.goal_state
        self.assertEqual((goal["max_turns"], goal["token_budget"], goal["time_budget_seconds"]), (5, 9000, 600))
        set_goal(self.session, "/goal --turns 7 --tokens 50k --time 2h fix it")
        goal = self.session.goal_state
        self.assertEqual((goal["max_turns"], goal["token_budget"], goal["time_budget_seconds"]), (7, 50_000, 7200))
        prefs = self.session.snapshot()["goal_preferences"]
        self.assertEqual((prefs["default_turns"], prefs["effective_turns"], prefs["max_turns_limit"]), (12, 5, 500))
        self.assertFalse(prefs["allow_model_proposals"])

    def test_admin_setting_and_preferences_survive_reload(self):
        rows = {row["key"]: row for row in cc._admin_config_schema()}
        row = rows["goal_turns"]
        self.assertEqual((row["flag"], row["factory_default"], row["minimum"], row["maximum"]), ("--goal_turns", 30, 1, 500))
        self.assertIn("goal_default_turns", cc.AppContext.__init__.__code__.co_varnames)
        self.session.goal_set_preferences({"max_turns": 9, "allow_model_proposals": True})
        self.assertTrue(self.session.goal_command({"action": "preferences", "allow_model_proposals": False})["ok"])
        self.assertEqual((self.cards[-1]["phase"], self.cards[-1]["mode"]), ("preferences", "off"))
        self.session._persist()
        again = make_session(Path(self.temp.name))  # the constructor loads the saved session
        self.assertEqual((again.goal_preferences["max_turns"], again.goal_preferences["allow_model_proposals"]), (9, False))

    def test_not_met_returns_the_next_turn_and_met_completes(self):
        set_goal(self.session)
        add_tool_round(self.session, output="1 failed, 2 passed")
        with self.evaluate_with({"verdict": "not_met", "reason": "1 test fails", "next_step": "fix test_b"}):
            directive = self.session._goal_after_run()
        self.assertEqual((directive["turn"], directive["next_step"]), (2, "fix test_b"))
        self.assertEqual(self.session.goal_state["turns"], 1)
        add_tool_round(self.session, output="3 passed")
        with self.evaluate_with({"verdict": "met", "reason": "3 passed", "next_step": ""}):
            self.assertIsNone(self.session._goal_after_run())
        self.assertEqual(self.session.goal_state["status"], "complete")
        self.assertEqual([row["verdict"] for row in self.session.goal_state["verdicts"]], ["not_met", "met"])

    def test_budgets_and_stalls_stop_the_goal(self):
        not_met = {"verdict": "not_met", "reason": "still failing", "next_step": "retry"}
        set_goal(self.session, "/goal --turns 2 make it pass")
        add_tool_round(self.session)
        with self.evaluate_with(not_met, not_met):
            self.assertIsNotNone(self.session._goal_after_run())
            self.assertIsNone(self.session._goal_after_run())
        self.assertEqual(self.session.goal_state["status"], "budget_limited")
        set_goal(self.session, "/goal make it pass")
        with self.evaluate_with(*[not_met] * cc.GOAL_NO_PROGRESS_PAUSE_TURNS):
            for _ in range(cc.GOAL_NO_PROGRESS_PAUSE_TURNS - 1):
                self.assertIsNotNone(self.session._goal_after_run())
            self.assertIsNone(self.session._goal_after_run())
        self.assertEqual(self.session.goal_state["status"], "paused")
        self.assertIn("no tool calls", self.session.goal_state["status_reason"])
        set_goal(self.session, "/goal --tokens 100 make it pass")
        add_tool_round(self.session)
        self.session._goal_note_usage(150)
        with self.evaluate_with(not_met):
            self.assertIsNone(self.session._goal_after_run())
        self.assertEqual(self.session.goal_state["status"], "budget_limited")


class GoalTurnTests(GoalLifecycleTests):
    def directive(self, turn=2):
        return {"goal_id": self.session.goal_state["id"], "turn": turn, "reason": "1 test fails", "next_step": "fix it"}

    def test_continuation_reopens_a_finished_board_and_hides_its_message(self):
        set_goal(self.session)
        board = self.session._ensure_blackboard()
        board["status"] = "COMPLETED"
        board["completion"] = dict(self.session._new_completion_state(), state="completed")
        with self.session.lock:
            self.assertTrue(self.session._goal_prepare_continuation_locked(self.directive()))
        self.assertTrue(self.session.running)
        self.assertFalse(self.session._blackboard_is_finished_or_aborted())
        row = self.session.messages[-1]
        self.assertEqual(row["control_tag"], cc.GOAL_CONTINUATION_TAG)
        self.assertIn("Next step: fix it", row["content"])
        self.assertTrue(self.session._is_ui_hidden_runtime_message(row))
        feed = self.session.snapshot()["conversation_feed"]
        self.assertFalse(any(cc.GOAL_CONTINUATION_TAG in str(item.get("text", "")) for item in feed))
        with self.session.lock:
            self.assertFalse(self.session._goal_prepare_continuation_locked(dict(self.directive(), goal_id="other")))

    def test_goal_block_reaches_the_system_prompt_and_skips_reclassification(self):
        set_goal(self.session, "/goal --turns 5 ship the parser")
        prompt = self.session._system_prompt()
        self.assertIn('<active-goal turn="1" max_turns="5">', prompt)
        self.assertIn("ship the parser", prompt)
        with self.session.lock:
            self.session._goal_prepare_continuation_locked(self.directive())
        with mock.patch.object(self.session, "_manager_classify_task_level", side_effect=AssertionError("reclassified")):
            decision = self.session._refresh_runtime_task_policy(pinned_selection="", force=True)
        self.assertEqual(decision["source"], "goal-continuation")
        self.assertFalse(self.session._goal_continuation_turn)

    def test_interrupt_pauses_an_active_goal(self):
        set_goal(self.session)
        self.session.running = True
        self.session.interrupt()
        self.assertEqual(self.session.goal_state["status"], "paused")
        self.assertEqual(self.cards[-1]["phase"], "paused")

    def test_questions_and_new_input_hold_the_goal_without_evaluating(self):
        set_goal(self.session)
        add_tool_round(self.session)
        with mock.patch.object(self.session, "_goal_evaluate", side_effect=AssertionError("evaluated")):
            self.session.pending_user_question = {"id": "q1", "question": "Which file?"}
            self.assertIsNone(self.session._goal_after_run())
            self.session.pending_user_question = None
            self.session.pending_user_inputs.append({"content": "also update docs", "applied_count": 0})
            self.assertIsNone(self.session._goal_after_run())
        self.assertEqual((self.session.goal_state["status"], self.session.goal_state["turns"]), ("active", 0))
        self.assertEqual([card["phase"] for card in self.cards[-2:]], ["waiting", "deferred"])

    def test_snapshot_and_ide_projection_carry_the_goal(self):
        set_goal(self.session)
        snap = self.session.snapshot()
        self.assertEqual(snap["goal"]["status"], "active")
        self.assertEqual([row["data"]["phase"] for row in snap["conversation_feed"] if row.get("type") == "goal"], ["set"])
        public = cc.ide_public_operation_data({
            "phase": "continue", "turn": 2, "tool_calls": 3, "verdict": "not_met", "next_step": "fix it",
            "goal": dict(self.session.goal_public_state(), secret="drop me"),
        })
        self.assertEqual((public["phase"], public["turn"], public["next_step"]), ("continue", 2, "fix it"))
        self.assertEqual(public["goal"]["objective"], "all tests in tests/ pass")
        self.assertNotIn("secret", public["goal"])
        self.assertNotIn("verdicts", public["goal"])


class GoalProposalTests(GoalLifecycleTests):
    def ask(self, condition="pytest -q passes"):
        return self.session._handle_ask_user_tool({"question": "Set this as the goal?", "goal_condition": condition})

    def test_proposals_are_off_by_default(self):
        self.assertTrue(self.ask().startswith("Error: goal proposals are off"))
        self.assertIsNone(self.session.pending_user_question)
        self.assertEqual(self.session._goal_prompt_block(), "")

    def test_accepting_a_proposal_sets_the_goal_and_resumes_the_run(self):
        self.session.goal_set_preferences({"allow_model_proposals": True})
        self.assertIn("<goal-proposals>", self.session._goal_prompt_block())
        self.session.ui_language = "zh-CN"
        self.assertNotIn("Error", self.ask())
        question = dict(self.session.pending_user_question)
        self.assertEqual(question["goal_proposal"]["objective"], "pytest -q passes")
        self.assertFalse(question["allow_free_text"])
        self.assertEqual([row["value"] for row in question["options"]], [cc.GOAL_PROPOSAL_ACCEPT, cc.GOAL_PROPOSAL_DECLINE])
        self.assertEqual(question["options"][0]["label"], "设为目标")
        self.assertIn("/goal pytest -q passes", question["question"])
        with mock.patch.object(self.session, "_agent_worker"):
            self.session.submit_user_message(cc.GOAL_PROPOSAL_ACCEPT)
        goal = self.session.goal_state
        self.assertEqual((goal["status"], goal["objective"], goal["turns"]), ("active", "pytest -q passes", 0))
        self.assertLessEqual(goal["created_at"], question["ts"])
        self.assertIsNone(self.session.pending_user_question)
        self.assertEqual((self.cards[-1]["phase"], self.cards[-1]["origin"]), ("set", "proposal"))

    def test_declining_or_an_existing_goal_sets_nothing(self):
        self.session.goal_set_preferences({"allow_model_proposals": True})
        self.ask("lint is clean")
        self.session._persist()
        reloaded = make_session(Path(self.temp.name))
        self.assertEqual(reloaded.pending_user_question["goal_proposal"]["objective"], "lint is clean")
        with mock.patch.object(self.session, "_agent_worker"):
            self.session.submit_user_message(cc.GOAL_PROPOSAL_DECLINE)
        self.assertEqual(self.session.goal_state, {})
        set_goal(self.session)
        self.assertIn("already has a goal", self.ask())
        self.assertNotIn("<goal-proposals>", self.session._goal_prompt_block())


class GoalRoutingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.session = make_session(Path(self.temp.name))
        self.app = types.SimpleNamespace(submit_user_message=mock.Mock(return_value={"ok": True, "running": True}))

    def tearDown(self):
        self.temp.cleanup()

    def route(self, text, wrap=None):
        return cc.AppContext._handle_goal_command(self.app, "user", self.session, text, wrap=wrap)

    def test_setting_a_goal_submits_the_condition_once(self):
        self.assertIsNone(self.route("fix the parser"))
        reply = self.route("/goal --turns 4 fix the parser", wrap=lambda objective: "IDE context\n" + objective)
        self.assertTrue(reply["running"])
        self.assertNotIn("start_text", reply)
        self.app.submit_user_message.assert_called_once_with(
            "user", self.session.id, "IDE context\nfix the parser", goal_commands=False)
        self.assertEqual(self.session.goal_state["max_turns"], 4)

    def test_controls_do_not_submit_messages(self):
        self.assertFalse(self.route("/goal --turns nine x")["ok"])
        self.route("/goal fix the parser")
        self.app.submit_user_message.reset_mock()
        self.assertTrue(self.route("/goal pause")["ok"])
        with mock.patch.object(self.session, "goal_resume_run", return_value=True) as resume:
            self.assertTrue(self.route("/goal resume")["running"])
        resume.assert_called_once_with()
        self.assertEqual(self.route("/goal")["goal"]["status"], "active")
        self.app.submit_user_message.assert_not_called()

    def plan(self, text, wrap=None):
        return cc.AppContext._handle_plan_command(self.app, "user", self.session, text, wrap=wrap)

    def test_plan_commands_set_the_plan_mode_and_send_a_task(self):
        self.assertIsNone(cc.SessionState.parse_plan_command("/planning"))
        self.assertIsNone(self.plan("plan the work"))
        for text, mode in (("/plan", "on"), ("/plan off", "off"), ("/PLAN Auto", "auto")):
            reply = self.plan(text)
            self.assertEqual((reply["slash_command"], reply["plan_mode"]), ("plan", mode))
            self.assertEqual(self.session.plan_mode_user_preference, mode)
        self.app.submit_user_message.assert_not_called()
        reply = self.plan("/plan refactor the parser", wrap=lambda task: "IDE context\n" + task)
        self.assertEqual(self.session.plan_mode_user_preference, "on")
        self.assertTrue(reply["task_submitted"] and reply["running"])
        self.app.submit_user_message.assert_called_once_with(
            "user", self.session.id, "IDE context\nrefactor the parser", goal_commands=False)
        feed = [row for row in self.session.snapshot()["conversation_feed"] if row.get("type") == "slash_command"]
        self.assertEqual([row["data"]["mode"] for row in feed], ["on", "off", "auto", "on"])

    def test_slash_router_covers_goal_and_plan(self):
        for name in ("_handle_goal_command", "_handle_plan_command"):
            setattr(self.app, name, types.MethodType(getattr(cc.AppContext, name), self.app))

        def route(text):
            return cc.AppContext._handle_slash_command(self.app, "user", self.session, text)

        self.assertTrue(route("/goal propose on")["goal_command"])
        self.assertTrue(self.session.goal_preferences["allow_model_proposals"])
        self.assertEqual(route("/plan off")["slash_command"], "plan")
        self.assertIsNone(route("/planx"))
        self.app.submit_user_message.assert_not_called()


class GoalFrontendTests(unittest.TestCase):
    def test_web_and_ide_render_goal_rows(self):
        self.assertIn('id="goalBar"', cc.INDEX_HTML)
        self.assertIn("kind==='goal'", cc.APP_JS)
        self.assertIn("renderAskUserCard();renderGoalBar();", cc.APP_JS)
        for pack in ("en", "zh-CN", "zh-TW", "ja"):
            self.assertIn(f"Object.assign(I18N['{pack}'],{{goal_label:", cc.APP_JS)
        self.assertIn('id="agentGoalBar"', cc.IDE_INDEX_HTML)
        self.assertIn("if(type==='goal'){renderAgentGoalCard(row);continue}", cc.IDE_JS)
        self.assertIn("renderAgentAskUser(state);renderAgentGoalBar(state);", cc.IDE_JS)
        self.assertIn(".agent-goal{", cc.IDE_CSS)

    def test_composer_goal_menu_and_plan_cards(self):
        self.assertIn('id="goalDropdown" class="popup-dropdown goal-dropdown" hidden', cc.INDEX_HTML)
        self.assertIn("renderGoalBar();renderGoalChip();", cc.APP_JS)
        self.assertIn("'/config/goal'", cc.APP_JS)
        self.assertIn("kind==='slash_command'", cc.APP_JS)
        for pack in ("en", "zh-CN", "zh-TW", "ja"):
            self.assertIn(f"Object.assign(I18N['{pack}'],{{goal_menu_none:", cc.APP_JS)
        self.assertIn("if(type==='slash_command'){renderAgentSlashCard(row);continue}", cc.IDE_JS)
        self.assertIn("answerAskUser(_ov(opts[idx]))", cc.APP_JS)

    def test_ide_goal_code_uses_ide_helpers(self):
        segment = cc.IDE_JS[cc.IDE_JS.index("/* goal mode in the IDE agent panel */"):]
        self.assertNotIn("${esc(", segment)
        self.assertIn("${escapeHtml(", segment)
        self.assertIn("if(out&&(out.goal_command||out.slash_command)){", cc.IDE_JS)
