import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path

import Clouds_Coder as cc


EXPECTED_EXPORT_FILES = {
    "index.html",
    "style.css",
    "app.js",
    "app.ts",
    "skills.html",
    "skills.js",
    "skills-extra.css",
    "ide/index.html",
    "ide/ide.css",
    "ide/ide.js",
}
LANGS = ("en", "zh-CN", "zh-TW", "ja")


def _bare_app(root: Path):
    app = cc.AppContext.__new__(cc.AppContext)
    app.workspace = root
    app.web_ui_config_path = ""
    return app


def _sha(fp: Path) -> str:
    return hashlib.sha256(fp.read_bytes()).hexdigest()


class WebUiExportTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        self.ui = self.root / "web_UI"
        self.app = _bare_app(self.root)

    def tearDown(self):
        self._tmp.cleanup()

    def _manifest(self) -> dict:
        return json.loads((self.ui / cc.WEB_UI_EXPORT_MANIFEST).read_text(encoding="utf-8"))

    def test_export_writes_agent_skills_ide_files_and_manifest(self):
        out = self.app.export_builtin_web_ui(self.ui)
        self.assertTrue(out["ok"], out["errors"])
        written = {Path(p).relative_to(self.ui).as_posix() for p in out["written"]}
        self.assertEqual(written, EXPECTED_EXPORT_FILES)
        self.assertEqual((self.ui / "index.html").read_text(encoding="utf-8"), cc.INDEX_HTML)
        self.assertEqual((self.ui / "ide" / "index.html").read_text(encoding="utf-8"), cc.IDE_INDEX_HTML)
        self.assertEqual((self.ui / "ide" / "ide.js").read_text(encoding="utf-8"), cc.IDE_JS)
        manifest = self._manifest()
        self.assertEqual(manifest["shell"], cc.WEB_UI_SHELL_VERSION)
        self.assertEqual(manifest["contract"], cc.WEB_UI_APPLICATION_CONTRACT_VERSION)
        self.assertEqual(manifest["format"], cc.WEB_UI_EXPORT_FORMAT_VERSION)
        self.assertEqual(set(manifest["files"]), EXPECTED_EXPORT_FILES)
        for name, entry in manifest["files"].items():
            self.assertEqual(entry["sha256"], _sha(self.ui / name), name)
        self.assertEqual(manifest["files"]["ide/ide.css"]["role"], "ide")
        self.assertEqual(manifest["files"]["skills.js"]["role"], "skills")
        self.assertEqual(manifest["files"]["app.js"]["role"], "agent")

    def test_repeat_export_leaves_identical_files_alone(self):
        self.app.export_builtin_web_ui(self.ui)
        out = self.app.export_builtin_web_ui(self.ui)
        self.assertTrue(out["ok"])
        self.assertEqual(out["written"], [])
        self.assertEqual(len(out["unchanged"]), len(EXPECTED_EXPORT_FILES))

    def test_unedited_old_export_is_refreshed_and_edited_file_is_kept(self):
        self.app.export_builtin_web_ui(self.ui)
        old_js = b"/* older built-in app.js */"
        (self.ui / "app.js").write_bytes(old_js)
        manifest = self._manifest()
        manifest["files"]["app.js"]["sha256"] = hashlib.sha256(old_js).hexdigest()
        (self.ui / cc.WEB_UI_EXPORT_MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        (self.ui / "style.css").write_text("/* my theme */", encoding="utf-8")

        state = self.app.web_ui_export_state(self.ui)
        self.assertEqual(state["outdated"], ["app.js"])
        self.assertEqual(state["customized"], ["style.css"])

        out = self.app.export_builtin_web_ui(self.ui)
        self.assertEqual([Path(p).name for p in out["updated"]], ["app.js"])
        self.assertEqual([Path(p).name for p in out["skipped"]], ["style.css"])
        self.assertEqual((self.ui / "app.js").read_text(encoding="utf-8"), cc.APP_JS)
        self.assertEqual((self.ui / "style.css").read_text(encoding="utf-8"), "/* my theme */")
        state = self.app.web_ui_export_state(self.ui)
        self.assertEqual(state["outdated"], [])
        self.assertEqual(state["customized"], ["style.css"])

    def test_forced_export_backs_up_edited_files(self):
        self.app.export_builtin_web_ui(self.ui)
        (self.ui / "style.css").write_text("/* my theme */", encoding="utf-8")
        out = self.app.export_builtin_web_ui(self.ui, overwrite=True)
        self.assertTrue(out["ok"], out["errors"])
        self.assertEqual([Path(p).name for p in out["updated"]], ["style.css"])
        self.assertEqual(len(out["backups"]), 1)
        backup = Path(out["backups"][0])
        self.assertIn(cc.WEB_UI_EXPORT_BACKUP_DIR, backup.parts)
        self.assertEqual(backup.read_text(encoding="utf-8"), "/* my theme */")
        self.assertEqual((self.ui / "style.css").read_text(encoding="utf-8"), cc.APP_CSS)

    def test_pre_manifest_export_is_kept_without_force_and_gains_new_files(self):
        self.ui.mkdir()
        for name in cc.WEB_UI_REQUIRED_FILES:
            (self.ui / name).write_text(f"/* legacy {name} */", encoding="utf-8")
        out = self.app.export_builtin_web_ui(self.ui)
        self.assertTrue(out["ok"], out["errors"])
        self.assertEqual({Path(p).name for p in out["skipped"]}, set(cc.WEB_UI_REQUIRED_FILES))
        created = {Path(p).relative_to(self.ui).as_posix() for p in out["created"]}
        self.assertEqual(created, {"app.ts", "ide/index.html", "ide/ide.css", "ide/ide.js"})
        self.assertEqual((self.ui / "index.html").read_text(encoding="utf-8"), "/* legacy index.html */")
        self.assertNotIn("index.html", self._manifest()["files"])

    def test_external_mode_serves_exported_ide_files(self):
        state = self.app.configure_web_ui(ui_dir=self.ui, enable_external=True, export_builtin=True)
        self.assertTrue(state["external_enabled"], state["validation"])
        self.assertEqual(state["validation"]["export_state"]["outdated"], [])
        self.assertEqual(self.app.web_ui_ide_style_css(), cc.IDE_CSS)
        builtin_html = self.app.web_ui_ide_index_html()

        (self.ui / "ide" / "ide.css").write_text("/* custom ide */", encoding="utf-8")
        self.app.refresh_web_ui_validation(reload_external=True)
        self.assertEqual(self.app.web_ui_ide_style_css(), "/* custom ide */")
        self.assertEqual(self.app.web_ui_ide_js(), cc.IDE_JS)
        html = self.app.web_ui_ide_index_html()
        self.assertRegex(html, r'href="/assets/ide\.css\?v=[0-9a-f]{12}"')
        self.assertNotEqual(html, builtin_html, "revision must follow the served IDE css")

    def test_external_folder_without_ide_files_falls_back_to_builtin_ide(self):
        self.app.export_builtin_web_ui(self.ui)
        for name in cc.WEB_UI_IDE_FILES:
            (self.ui / name).unlink()
        state = self.app.configure_web_ui(ui_dir=self.ui, enable_external=True)
        self.assertTrue(state["external_enabled"], state["validation"])
        self.assertEqual(self.app.web_ui_ide_js(), cc.IDE_JS)
        self.assertEqual(self.app.web_ui_ide_style_css(), cc.IDE_CSS)
        self.assertEqual(
            sorted(state["validation"]["export_state"]["missing"]),
            sorted(cc.WEB_UI_IDE_FILES),
        )

    def test_builtin_ide_index_without_initialised_app(self):
        app = cc.AppContext.__new__(cc.AppContext)
        self.assertIn("/assets/ide.js?v=", app.web_ui_ide_index_html())


class WebAgentShellContractTests(unittest.TestCase):
    REQUIRED_IDS = (
        "sidebar", "sessionList", "sessionSearch", "newSessionBtn", "renameSessionBtn", "deleteSessionBtn",
        "sessionsSideTab", "appsSideTab", "personalAppsTab", "sharedAppsTab", "applicationList",
        "langSelect", "themeToggleBtn", "prefsBtn", "guideBtn", "paletteBtn", "inspectorToggleBtn",
        "modelPicker", "modelSelect", "modelManageBtn", "exportMenuBtn", "downloadSessionBtn",
        "exportMdBtn", "exportPdfBtn", "exportPngBtn", "programBtn", "chatTabs", "chat", "chatEmpty",
        "prompt", "promptComposerShell", "promptFilePick", "uploadInput", "uploadList", "toolsMenuBtn",
        "compactAction", "memoryModeAction", "levelBtn", "planModeBtn", "sendBtn", "interruptBtn",
        "askUserCard", "errorBox", "previewView", "inspector", "runtimeScroll", "topStats", "todos",
        "tasks", "activity", "commands", "diffs", "fileExplorer", "catalog", "userProcesses",
        "llmConfigModal", "kernelUpdateModal", "menuPopup", "applicationEditor", "paletteOverlay",
        "guideOverlay", "tourLayer",
    )

    def _block(self, source: str, start_marker: str) -> str:
        start = source.index(start_marker)
        return source[start:source.index("\n};", start)]

    def test_index_keeps_required_controls_and_contract(self):
        for el_id in self.REQUIRED_IDS:
            self.assertEqual(cc.INDEX_HTML.count(f'id="{el_id}"'), 1, el_id)
        self.assertIn('data-cc-shell="agent-v2"', cc.INDEX_HTML)
        self.assertIn(cc.WEB_UI_APPLICATION_CONTRACT_VERSION, cc.INDEX_HTML)
        self.assertIn('<script src="/assets/app.js"></script>', cc.INDEX_HTML)

    def test_mathjax_inline_delimiters_are_escaped_once(self):
        # The page source must hold '\\(' so the JS string MathJax reads is \(.
        compact = cc.INDEX_HTML.replace(" ", "")
        self.assertIn("['\\\\(','\\\\)']", compact)
        self.assertIn("['\\\\[','\\\\]']", compact)

    def test_shell_strings_exist_in_all_four_languages(self):
        packs = self._block(cc.APP_JS, "const CC_UI_I18N={")
        parts = re.split(r"\n  '(en|zh-CN|zh-TW|ja)':\{", packs)
        langs = dict(zip(parts[1::2], parts[2::2]))
        self.assertEqual(set(langs), set(LANGS))
        key_re = re.compile(r"(?<![A-Za-z0-9_])(ui_[a-z0-9_]+):")
        keys = {lang: set(key_re.findall(body)) for lang, body in langs.items()}
        for lang in LANGS[1:]:
            self.assertEqual(keys[lang], keys["en"], lang)

    def test_every_data_i18n_key_has_four_translations(self):
        core = self._block(cc.APP_JS, "const I18N={")
        shell = self._block(cc.APP_JS, "const CC_UI_I18N={")
        used = set(re.findall(r'data-i18n(?:-title|-aria|-placeholder)?="([A-Za-z0-9_]+)"', cc.INDEX_HTML))
        self.assertTrue(used)
        for key in sorted(used):
            pat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(key) + r":")
            count = len(pat.findall(core)) + len(pat.findall(shell))
            self.assertGreaterEqual(count, 4, key)

    def test_plan_mode_label_is_translated(self):
        self.assertNotIn("'Plan: '+", cc.APP_JS)
        for call in (
            "setTextIfChanged(_pmBtn,ccPlanModeLabel(_pm))",
            "_pmBtn.textContent=ccPlanModeLabel(_pm)",
            "btn.textContent=ccPlanModeLabel(next)",
        ):
            self.assertIn(call, cc.APP_JS)
        self.assertIn("function ccPlanModeLabel(mode)", cc.APP_JS)

    def test_chat_row_gap_matches_message_margin(self):
        self.assertIn("const CHAT_ROW_GAP_PX=14;", cc.APP_JS)
        self.assertRegex(cc.APP_CSS, r"\.msg\{[^}]*margin:0 0 14px")


    def test_tool_call_turns_render_model_speech(self):
        js = cc.APP_JS
        self.assertIn("kind=_chatVirtToolCallSpeech(m)?'tool_calls_said':'tool_calls'", js)
        self.assertIn("function _chatVirtToolCallSpeech(m){", js)
        self.assertIn("if(kind==='tool_calls'||kind==='tool_calls_said'){", js)
        # The speech goes through the markdown renderer, not esc(), and the
        # tag-only text never becomes speech.
        self.assertIn("renderMarkdownCached(said,saidKey)", js)
        self.assertIn("if(!said&&raw&&!/^\\[tool calls\\]/i.test(raw))said=raw;", js)
        self.assertNotIn("'tool_calls_said'", js[js.index("const CHAT_EVENT_CARD_KINDS="):js.index("\n", js.index("const CHAT_EVENT_CARD_KINDS="))])
        self.assertNotIn("event_tool_calls_note'))}</div><div class=\"msg-event-tool-grid", js)

    def test_feed_keeps_tool_call_speech_in_public_progress(self):
        src = Path(cc.__file__).read_text(encoding="utf-8")
        self.assertIn('row["data"]["public_progress"] = trim(', src)

    def test_uploads_are_staged_until_send(self):
        js = cc.APP_JS
        self.assertIn('id="ccAttachTray"', cc.INDEX_HTML)
        self.assertIn("uploadFiles=async function(fileList){const n=ccAttachAdd(fileList);", js)
        self.assertIn("const _ccOrigSendMessage=sendMessage;", js)
        self.assertIn("res=await ccAttachUploadAll(sid)", js)
        # A failed upload stops the message so the prompt is not sent without its files.
        self.assertIn("if(res.failed){showError(t('ui_attach_failed',{n:res.failed}));return}", js)
        # The wrappers are installed at top level, before DOMContentLoaded binds the send button.
        self.assertLess(js.index("sendMessage=async function(){"), js.index("window.addEventListener('DOMContentLoaded',()=>{try{ccBindShell()}"))
        self.assertIn("bindClick('sendBtn',sendMessage)", js)

    def test_ide_page_keeps_its_own_upload_path(self):
        self.assertNotIn("ccAttachAdd", cc.IDE_JS)
        self.assertNotIn("ccAttachTray", cc.IDE_INDEX_HTML)

    def test_message_copy_button(self):
        js = cc.APP_JS
        self.assertIn("function ccBindCopy(){", js)
        self.assertIn("chat.addEventListener('pointerover',host,{passive:true})", js)
        self.assertIn("document.execCommand('copy')", js[js.index("async function ccCopyText(text){"):])
        self.assertIn(".ic-copy{--ic:", cc.APP_CSS)
        self.assertIn(".msg.cc-copy-host{contain:layout}", cc.APP_CSS)

    def test_idle_sync_pauses_in_background_tabs(self):
        self.assertIn("setInterval(()=>{if(document.hidden)return;try{ccSync()}catch(_){}},400);", cc.APP_JS)

    def test_welcome_panel_waits_for_the_session_restore_on_reload(self):
        js = cc.APP_JS
        refresh = js[js.index("async function refreshSessions(opt={}){"):js.index("async function loadMoreSessions(")]
        self.assertLess(refresh.index("await selectSession(selectedId"), refresh.index("S.sessionsReady=true;"))
        self.assertIn("const showEmpty=!hasMsg&&!convHidden&&((!sid&&!!S.sessionsReady)||", js)

    def test_reload_reopens_the_session_the_tab_was_showing(self):
        js = cc.APP_JS
        select = js[js.index("async function selectSession(id,opt={}){"):js.index("async function deleteSession(")]
        self.assertLess(select.index("S.activeId=id;"), select.index("_rememberActiveSession(id);"))
        remember = js[js.index("function _rememberActiveSession(id){"):js.index("async function refreshSessions(opt={}){")]
        self.assertIn("sessionStorage.setItem(CC_ACTIVE_SESSION_KEY,sid)", remember)
        self.assertIn("localStorage.setItem(CC_ACTIVE_SESSION_KEY,sid)", remember)
        # sessionStorage (this tab) wins over localStorage (last tab used).
        self.assertLess(remember.index("sessionStorage.getItem"), remember.index("localStorage.getItem"))
        self.assertIn("api('/api/sessions/'+encodeURIComponent(sid)+'?lite=1')", remember)
        refresh = js[js.index("async function refreshSessions(opt={}){"):js.index("async function loadMoreSessions(")]
        restore = refresh.index("await _restoreRememberedSession()")
        self.assertLess(restore, refresh.index("selectedId=String(S.sessions[0]?.id||'').trim();"))
        self.assertIn("const restore=!S.sessionsReady?", refresh)

    def test_dropped_bootstrap_calls_have_a_card_in_four_languages(self):
        js = cc.APP_JS
        self.assertIn("'single-no-plan-todo-bootstrap-dropped':{labelKey:'event_todo_bootstrap_dropped_title'", js)
        self.assertIn("runtimeHint.name==='single-no-plan-todo-bootstrap-dropped'", js)
        # Event strings are merged into each pack by Object.assign(I18N[lang],{...}).
        for key in ("event_todo_bootstrap_dropped_title", "event_todo_bootstrap_dropped_note",
                    "event_todo_bootstrap_dropped_count", "event_todo_bootstrap_dropped_more"):
            self.assertEqual(js.count(key + ":'"), 4, key)
        self.assertIn(".msg-event-dropped-why{", cc.INDEX_HTML + cc.APP_CSS)

    def test_cjk_font_stacks_follow_document_language(self):
        self.assertIn('documentElement.lang=currentLang()', cc.APP_JS)
        self.assertRegex(cc.APP_CSS, r':root:lang\(ja\)\{--font:[^}]*"Yu Gothic UI"[^}]*"Noto Sans CJK JP"')
        self.assertRegex(cc.APP_CSS, r':root:lang\(zh-TW\)\{--font:[^}]*"Microsoft JhengHei"[^}]*"Noto Sans CJK TC"')


class WebUiExportHashTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        self.ui = self.root / "web_UI"
        self.app = _bare_app(self.root)

    def tearDown(self):
        self._tmp.cleanup()

    def test_crlf_checkout_still_counts_as_unedited(self):
        self.app.export_builtin_web_ui(self.ui)
        fp = self.ui / "app.js"
        fp.write_bytes(fp.read_bytes().replace(b"\n", b"\r\n"))
        state = self.app.web_ui_export_state(self.ui)
        self.assertEqual(state["files"]["app.js"], "current")
        out = self.app.export_builtin_web_ui(self.ui)
        self.assertIn(str(fp), out["unchanged"])

    def test_export_keeps_only_hashes_cached(self):
        self.app.export_builtin_web_ui(self.ui)
        self.assertFalse(hasattr(self.app, "_builtin_web_ui_export_cache"))
        hashes = self.app._builtin_web_ui_export_hashes()
        self.assertTrue(all(isinstance(v, str) and len(v) == 64 for v in hashes.values()))
        self.assertEqual(set(hashes), EXPECTED_EXPORT_FILES)


class ChatUploadLimitTests(unittest.TestCase):
    def test_single_file_limit_is_50mb_on_server_and_client(self):
        self.assertEqual(cc.CHAT_UPLOAD_MAX_BYTES, 50 * 1024 * 1024)
        src = Path(cc.__file__).read_text(encoding="utf-8")
        self.assertIn("if len(raw) > CHAT_UPLOAD_MAX_BYTES:", src)
        self.assertIn('"chat_upload_max_bytes": int(CHAT_UPLOAD_MAX_BYTES),', src)
        self.assertNotIn("max upload size is 20MB", src)
        js = cc.APP_JS
        self.assertNotIn("20*1024*1024", js)
        self.assertIn("const CHAT_UPLOAD_MAX_BYTES_DEFAULT=50*1024*1024;", js)
        # Both the staging tray and the immediate upload path use the shared limit and timeout.
        self.assertIn("if(file.size>chatUploadMaxBytes())", js)
        self.assertIn("if(named.size>chatUploadMaxBytes())", js)
        self.assertEqual(js.count("timeoutMs:chatUploadTimeoutMs("), 2)


if __name__ == "__main__":
    unittest.main()
