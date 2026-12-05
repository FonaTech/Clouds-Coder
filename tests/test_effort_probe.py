"""Effort per task level, per-user effort choices, and measured reasoning support."""
from __future__ import annotations

import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import Clouds_Coder as cc


def _manager(root: Path):
    return cc.SessionManager(
        root / "sessions", "ip_10_0_0_7", "http://127.0.0.1:9", "test-model", root / "skills",
        root / "js_lib", cc.CryptoBox(root / "crypto"), root, default_language="en",
    )


def _bare_session(profile: dict | None = None, level: int = 0, prefs: dict | None = None):
    session = cc.SessionState.__new__(cc.SessionState)
    session.model_profiles = {"p": dict(profile or {"provider": "openai_compat", "model": "m"})}
    session.active_profile_id = "p"
    session.runtime_task_level = level
    session.user_effort_prefs = cc.clamp_effort_prefs(prefs or {})
    return session


class Endpoint:
    """Scripted model endpoint for model_reasoning_probe(post=...)."""

    def __init__(self, rule):
        self.rule, self.calls = rule, []

    def __call__(self, url, payload, headers, timeout):
        self.calls.append({"url": url, "payload": json.loads(json.dumps(payload)), "headers": dict(headers)})
        return self.rule(payload)

    def tried(self):
        return [c["payload"].get("reasoning_effort", c["payload"].get("thinking", c["payload"].get("think", "plain")))
                for c in self.calls]


def _openai_reply(reasoning_tokens=0, reasoning_text=""):
    message = {"role": "assistant", "content": "391"}
    if reasoning_text:
        message["reasoning_content"] = reasoning_text
    usage = {"completion_tokens": 9, "completion_tokens_details": {"reasoning_tokens": reasoning_tokens}}
    return 200, {"choices": [{"message": message}], "usage": usage}, ""


class EffortGradientTests(unittest.TestCase):
    def test_builtin_gradient_uses_the_user_default_for_l2(self):
        self.assertEqual([cc.clamp_effort_for_level(level) for level in range(6)], ["", "low", "", "medium", "high", "max"])
        prefs = {"default": "high"}
        self.assertEqual([cc.clamp_effort_for_level(level, prefs) for level in range(6)],
                         ["high", "low", "high", "medium", "high", "max"])

    def test_user_levels_override_the_builtin_gradient(self):
        prefs = cc.clamp_effort_prefs({"default": "low", "levels": {"L1": "default", "3": "max", "5": "off",
                                                                    "9": "max", "4": "turbo"}})
        self.assertEqual(prefs, {"default": "low", "levels": {"1": "default", "3": "max", "5": "off"}})
        self.assertEqual(cc.clamp_effort_prefs_payload(prefs)["effective"],
                         {"1": "low", "2": "low", "3": "max", "4": "high", "5": "off"})
        self.assertEqual(cc.clamp_effort_prefs({"default": "turbo"})["default"], "")

    def test_session_resolution_order_and_ceiling(self):
        self.assertEqual(_bare_session(level=2)._resolve_effort_for_call(), "")
        self.assertEqual(_bare_session(level=2, prefs={"default": "high"})._resolve_effort_for_call(), "high")
        capped = {"provider": "openai_compat", "model": "m", "max_effort": "medium"}
        self.assertEqual(_bare_session(capped, level=5)._resolve_effort_for_call(role_hint="manager"), "medium")
        self.assertEqual(_bare_session(capped, level=2)._resolve_effort_for_call(), "")
        pinned = {"provider": "openai_compat", "model": "m", "effort": "low"}
        self.assertEqual(_bare_session(pinned, level=5)._resolve_effort_for_call(coordination=True), "low")
        self.assertEqual(_bare_session(pinned, level=5)._resolve_effort_for_call(explicit="off"), "off")
        for role in ("manager", "reviewer", "developer"):
            with self.subTest(role=role):
                self.assertEqual(_bare_session(level=1)._resolve_effort_for_call(role_hint=role), "low")

    def test_probed_levels_pick_the_nearest_accepted_native_value(self):
        caps = {"reasoning_style": "openai", "effort_native": {"low": "low", "medium": "medium", "high": "high", "max": "xhigh"}}
        self.assertEqual(cc.resolve_reasoning_payload("openai_compat", "m", "max", capabilities=caps)["payload"],
                         {"reasoning_effort": "xhigh"})
        caps["effort_native"] = {"low": "low", "high": "high"}
        self.assertEqual(cc.resolve_reasoning_payload("openai_compat", "m", "medium", capabilities=caps)["payload"],
                         {"reasoning_effort": "low"})
        self.assertEqual(cc.resolve_reasoning_payload("openai_compat", "m", "", capabilities=caps), {})
        ollama = {"reasoning_style": "ollama", "effort_native": {"low": "low", "medium": "medium", "high": "high", "max": "high"}}
        self.assertEqual(cc.resolve_reasoning_payload("ollama", "m", "max", capabilities=ollama), {"think": "high"})
        ollama["effort_native"] = {name: True for name in ("low", "medium", "high", "max")}
        self.assertEqual(cc.resolve_reasoning_payload("ollama", "m", "max", capabilities=ollama), {"think": True})
        anthropic = {"reasoning_style": "anthropic", "effort_native": dict(cc.EFFORT_ANTHROPIC_BUDGET)}
        thinking = cc.resolve_reasoning_payload("anthropic", "m", "high", capabilities=anthropic)["payload"]["thinking"]
        self.assertEqual(thinking["budget_tokens"], cc.EFFORT_ANTHROPIC_BUDGET["high"])


class UserEffortPrefsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="effort-prefs-中文-")
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_prefs_persist_per_user_and_reach_open_sessions(self):
        mgr = _manager(self.root)
        sess = mgr.create("effort")
        self.assertIs(sess.user_effort_prefs, mgr.effort_prefs)
        out = mgr.set_effort_prefs({"default": "medium", "levels": {"5": "high", "1": "default"}})
        self.assertEqual(out["effective"], {"1": "medium", "2": "medium", "3": "medium", "4": "high", "5": "high"})
        sess.runtime_task_level = 1
        self.assertEqual(sess._resolve_effort_for_call(), "medium")
        mgr.set_effort_prefs({"levels": {"1": "builtin"}})
        self.assertEqual(sess._resolve_effort_for_call(), "low")
        reloaded = _manager(self.root)
        self.assertEqual(reloaded.effort_prefs, {"default": "medium", "levels": {"5": "high"}})
        with self.assertRaises(ValueError):
            mgr.set_effort_prefs({"default": "turbo"})
        with self.assertRaises(ValueError):
            mgr.set_effort_prefs({"levels": {"2": "turbo"}})
        self.assertEqual(mgr.effort_prefs["default"], "medium")


class ReasoningProbeTests(unittest.TestCase):
    cfg = {"provider": "openai_compat", "base_url": "http://gw.test/v1", "model": "m", "api_key": "sk-secret-中文"}

    def probe(self, rule, **cfg):
        endpoint = Endpoint(rule)
        return cc.model_reasoning_probe({**self.cfg, **cfg}, post=endpoint), endpoint

    def test_openai_levels_are_confirmed_by_reasoning_tokens(self):
        def rule(p):
            if p.get("reasoning_effort") in ("low", "medium", "high"):
                return _openai_reply(reasoning_tokens=12)
            return 400, None, '{"error":"invalid reasoning_effort"}'
        result, endpoint = self.probe(rule)
        self.assertEqual((result["status"], result["style"], result["evidence"]), ("ok", "openai", "reasoning_tokens"))
        self.assertEqual(result["native"], {"low": "low", "medium": "medium", "high": "high", "max": "high"})
        self.assertEqual(endpoint.tried(), ["low", "medium", "high", "xhigh"])
        self.assertEqual(endpoint.calls[0]["headers"]["Authorization"], "Bearer sk-secret-中文")
        self.assertEqual(endpoint.calls[0]["url"], "http://gw.test/v1/chat/completions")
        self.assertNotIn("sk-secret", json.dumps(cc.model_reasoning_probe_public(result), ensure_ascii=False))

    def test_xhigh_is_used_for_max_when_accepted(self):
        result, _ = self.probe(lambda p: _openai_reply(reasoning_tokens=3) if p.get("reasoning_effort") != "clouds-coder-invalid" else (400, None, "bad"))
        self.assertEqual(result["native"]["max"], "xhigh")

    def test_silent_reasoning_is_confirmed_by_field_validation(self):
        result, endpoint = self.probe(lambda p: (400, None, "invalid value") if p.get("reasoning_effort") == "clouds-coder-invalid" else _openai_reply())
        self.assertEqual((result["style"], result["evidence"]), ("openai", "validated_field"))
        self.assertEqual(endpoint.tried()[:2], ["low", "clouds-coder-invalid"])

    def test_a_gateway_that_ignores_reasoning_fields_is_none(self):
        result, endpoint = self.probe(lambda p: _openai_reply())
        self.assertEqual((result["status"], result["style"], result["supported"]), ("ok", "none", False))
        self.assertEqual(len(endpoint.calls), 4)

    def test_rejected_fields_with_a_working_endpoint_mean_none(self):
        result, endpoint = self.probe(lambda p: _openai_reply() if set(p) == {"model", "messages", "stream", "max_tokens"} else (400, None, "Unrecognized request argument"))
        self.assertEqual((result["status"], result["style"]), ("ok", "none"))
        self.assertEqual(endpoint.tried(), ["low", {"type": "enabled"}, "plain"])

    def test_auth_and_network_errors_are_not_read_as_no_reasoning(self):
        for status in (401, 404, 429, 503, 0):
            with self.subTest(status=status):
                result, endpoint = self.probe(lambda p, s=status: (s, None, "denied"))
                self.assertEqual((result["status"], result["style"], len(endpoint.calls)), ("error", "none", 1))
        result, _ = self.probe(lambda p: (400, None, "model not found"))
        self.assertEqual(result["status"], "error")

    def test_glm_provider_probes_the_thinking_switch_first(self):
        def rule(p):
            if p.get("thinking") == {"type": "enabled"}:
                return _openai_reply(reasoning_text="17*23 = 391")
            return 400, None, "unexpected"
        result, endpoint = self.probe(rule, provider="glm")
        self.assertEqual((result["style"], result["native"]["off"], result["native"]["max"]), ("glm", "disabled", "enabled"))
        self.assertEqual(len(endpoint.calls), 1)

    def test_max_completion_tokens_is_used_when_max_tokens_is_rejected(self):
        def rule(p):
            if "max_tokens" in p:
                return 400, None, "Unsupported parameter: 'max_tokens'. Use 'max_completion_tokens' instead."
            return _openai_reply(reasoning_tokens=5) if p.get("reasoning_effort") in ("low", "medium", "high") else (400, None, "bad")
        result, endpoint = self.probe(rule)
        self.assertEqual(result["style"], "openai")
        self.assertTrue(all("max_completion_tokens" in c["payload"] for c in endpoint.calls[1:]))

    def test_anthropic_thinking_block_enables_budget_levels(self):
        def rule(p):
            if "thinking" in p:
                return 200, {"content": [{"type": "thinking", "thinking": "..."}, {"type": "text", "text": "391"}]}, ""
            return 200, {"content": [{"type": "text", "text": "391"}]}, ""
        result, endpoint = self.probe(rule, provider="anthropic", base_url="https://api.anthropic.test")
        self.assertEqual(result["style"], "anthropic")
        self.assertEqual(result["native"], {k: cc.EFFORT_ANTHROPIC_BUDGET[k] for k in ("low", "medium", "high", "max")})
        self.assertEqual(endpoint.calls[0]["url"], "https://api.anthropic.test/v1/messages")
        self.assertEqual(endpoint.calls[0]["headers"]["x-api-key"], "sk-secret-中文")

    def test_ollama_think_levels_and_booleans(self):
        def levels(p):
            return 200, {"message": {"content": "391", "thinking": "multiply"}}, ""
        result, endpoint = self.probe(levels, provider="ollama", base_url="http://127.0.0.1:11434", api_key="")
        self.assertEqual((result["style"], result["native"]["high"]), ("ollama", "high"))
        self.assertEqual(endpoint.calls[0]["url"], "http://127.0.0.1:11434/api/chat")
        self.assertEqual(endpoint.tried(), [True, "high"])
        booleans, _ = self.probe(lambda p: levels(p) if p.get("think") is True else (400, None, "bad think value"), provider="ollama", api_key="")
        self.assertEqual(booleans["native"]["max"], True)
        plain, _ = self.probe(lambda p: (400, None, "does not support thinking") if "think" in p else (200, {"message": {"content": "391"}}, ""), provider="ollama", api_key="")
        self.assertEqual((plain["status"], plain["style"]), ("ok", "none"))


class ReasoningProbeStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="effort-store-中文-")
        self.path = Path(self.temp.name) / "admin" / cc.EFFORT_PROBE_FILENAME
        cc.model_reasoning_probe_configure(self.path)
        self.profile = {"provider": "openai_compat", "base_url": "http://gw.test/v1/", "model": "M", "api_key": "sk-x"}
        self.key = cc.model_reasoning_probe_key(self.profile)
        self.config = cc.model_reasoning_probe_config(self.profile)

    def tearDown(self):
        cc.model_reasoning_probe_configure(None)
        self.temp.cleanup()

    def test_probe_runs_once_per_key_and_force_rechecks(self):
        endpoint = Endpoint(lambda p: _openai_reply(reasoning_tokens=4))
        self.assertEqual(self.key, "openai_compat|http://gw.test/v1|m")
        first = cc.model_reasoning_probe_start(self.key, self.config, post=endpoint, wait=True)
        self.assertEqual(first["style"], "openai")
        calls = len(endpoint.calls)
        cc.model_reasoning_probe_start(self.key, self.config, post=endpoint, wait=True)
        self.assertEqual(len(endpoint.calls), calls)
        failing = Endpoint(lambda p: (503, None, "overloaded"))
        kept = cc.model_reasoning_probe_start(self.key, self.config, post=failing, force=True, wait=True)
        self.assertEqual((kept["status"], kept["style"], kept["last_error"]), ("ok", "openai", "overloaded"))
        saved = json.loads(self.path.read_text(encoding="utf-8"))["entries"][self.key]
        self.assertEqual(saved["native"]["low"], "low")
        self.assertNotIn("sk-x", self.path.read_text(encoding="utf-8"))
        cc.model_reasoning_probe_configure(self.path)
        self.assertEqual(cc.model_reasoning_probe_lookup(self.key)["style"], "openai")

    def test_background_probe_reports_running_until_done(self):
        gate = threading.Event()
        endpoint = Endpoint(lambda p: (gate.wait(5), _openai_reply(reasoning_tokens=2))[1])
        running = cc.model_reasoning_probe_start(self.key, self.config, post=endpoint)
        self.assertEqual(cc.model_reasoning_probe_public(running)["status"], "running")
        gate.set()
        for _ in range(200):
            if not cc.model_reasoning_probe_lookup(self.key).get("running"):
                break
            threading.Event().wait(0.02)
        self.assertEqual(cc.model_reasoning_probe_lookup(self.key)["status"], "ok")

    def test_client_and_catalog_use_the_measured_result(self):
        client = cc.OllamaClient("http://127.0.0.1:9", "old")
        client.apply_profile(self.profile)
        self.assertEqual(client._reasoning_capabilities(), {"reasoning_supported": None, "reasoning_style": ""})
        option = cc.apply_model_option_runtime_fields({"model": "M", "reasoning_supported": False}, self.profile, "M")
        self.assertEqual((option["reasoning_probe"]["status"], option["reasoning_supported"]), ("unknown", False))
        cc.model_reasoning_probe_start(self.key, self.config, post=Endpoint(lambda p: _openai_reply(reasoning_tokens=4)), wait=True)
        caps = client._reasoning_capabilities()
        self.assertEqual((caps["reasoning_supported"], caps["reasoning_style"]), (True, "openai"))
        self.assertEqual(cc.resolve_reasoning_payload(client.provider, client.model, "max", capabilities=caps)["payload"],
                         {"reasoning_effort": "xhigh"})
        option = cc.apply_model_option_runtime_fields({"model": "M", "reasoning_supported": False}, self.profile, "M")
        self.assertEqual((option["reasoning_supported"], option["reasoning_style"]), (True, "openai"))
        self.assertEqual(option["effort_levels"], ["low", "medium", "high", "max"])

    def test_manager_probe_uses_the_selected_profile(self):
        temp = tempfile.TemporaryDirectory(prefix="effort-mgr-")
        self.addCleanup(temp.cleanup)
        mgr = _manager(Path(temp.name))
        mgr.user_model_profiles["gw"] = dict(self.profile, id="gw")
        with mock.patch.object(cc, "model_reasoning_probe_start", return_value={"running": True}) as start:
            out = mgr.start_reasoning_probe("gw::other-model", force=True)
        key, config = start.call_args.args
        self.assertEqual((key, config["model"], config["api_key"]), ("openai_compat|http://gw.test/v1|other-model", "other-model", "sk-x"))
        self.assertTrue(start.call_args.kwargs["force"])
        self.assertEqual((out["selection"], out["probe"]["status"]), ("gw::other-model", "running"))
        with self.assertRaises(KeyError):
            mgr.start_reasoning_probe("missing::m")


class _ReasoningHandler(BaseHTTPRequestHandler):
    seen: list = []

    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        type(self).seen.append((self.headers.get("Authorization"), body.get("reasoning_effort")))
        if body.get("reasoning_effort") in (None, "low", "medium", "high"):
            status, out = 200, {"choices": [{"message": {"content": "391"}}],
                                "usage": {"completion_tokens_details": {"reasoning_tokens": 7}}}
        else:
            status, out = 400, {"error": {"message": "Invalid value for reasoning_effort"}}
        raw = json.dumps(out).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


class ReasoningProbeHttpTests(unittest.TestCase):
    def test_probe_over_real_http(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), _ReasoningHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_address[1]}/v1"
        result = cc.model_reasoning_probe({"provider": "openai_compat", "base_url": base, "model": "m", "api_key": "k", "timeout": 10})
        self.assertEqual((result["status"], result["style"], result["native"]["max"]), ("ok", "openai", "high"))
        self.assertEqual(result["trail"][-1]["status"], 400)
        self.assertEqual(_ReasoningHandler.seen[0], ("Bearer k", "low"))


class EffortGuiTests(unittest.TestCase):
    def test_web_popup_has_probe_and_user_effort_controls_in_four_languages(self):
        for key in ("effort_probe_redetect:", "effort_user_title:", "effort_probe_running:", "effort_follow_level:"):
            with self.subTest(key=key):
                self.assertEqual(cc.APP_JS.count(key), 4)
        for needle in ("/api/model-reasoning/probe", "/api/config/effort", 'id="webEffortProbe"', "renderEffortPanels(selected)"):
            self.assertIn(needle, cc.APP_JS)


if __name__ == "__main__":
    unittest.main()
