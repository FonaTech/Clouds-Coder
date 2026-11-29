import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import Clouds_Coder as cc


def _manager(root: Path, language: str = "en"):
    return cc.SessionManager(
        root / "sessions",
        "ip_10_0_0_5",
        "http://127.0.0.1:9",
        "test-model",
        root / "skills",
        root / "js_lib",
        cc.CryptoBox(root / "crypto"),
        root,
        default_language=language,
    )


def _bare_app(root: Path, startup: str = "en", source: str = "system:env:LANG"):
    app = cc.AppContext.__new__(cc.AppContext)
    app._lock = threading.RLock()
    app._session_mgrs = {}
    app.default_language = startup
    app.admin_state_root = root / "admin"
    app.system_language_path = app.admin_state_root / cc.SYSTEM_LANGUAGE_FILENAME
    app.system_language_lock = threading.Lock()
    app.startup_language = startup
    app.startup_language_source = source
    app.system_language_setting = cc.UI_LANGUAGE_AUTO
    app.system_language_updated_at = 0.0
    app.system_language_override_at = 0.0
    return app


class LocaleTagTests(unittest.TestCase):
    def test_maps_os_locale_tags(self):
        cases = {
            "zh_CN.UTF-8": "zh-CN",
            "zh-Hans-CN": "zh-CN",
            "zh-Hans-HK": "zh-CN",
            "zh-Hant-TW": "zh-TW",
            "zh_HK": "zh-TW",
            "zh-MO": "zh-TW",
            "ja_JP.UTF-8": "ja",
            "en_US@euro": "en",
            "Chinese (Simplified)_China": "zh-CN",
            "Chinese (Traditional)_Taiwan": "zh-TW",
            "Japanese_Japan": "ja",
            "English_United States": "en",
            "C": "",
            "POSIX": "",
            "C.UTF-8": "",
            "fr_FR.UTF-8": "",
            "": "",
        }
        for tag, want in cases.items():
            with self.subTest(tag=tag):
                self.assertEqual(cc.ui_language_from_locale_tag(tag), want)

    def test_env_order_and_language_list(self):
        env = {"LANGUAGE": "fr:ja_JP", "LANG": "zh_CN.UTF-8"}
        rows = cc._locale_tags_from_env(env)
        self.assertEqual(rows[0], ("env:LANGUAGE", "fr"))
        self.assertEqual(rows[1], ("env:LANGUAGE", "ja_JP"))
        self.assertEqual(rows[-1], ("env:LANG", "zh_CN.UTF-8"))

    def test_linux_locale_files(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "locale.conf"
            path.write_text('# comment\nLANG="zh_TW.UTF-8"\n', encoding="utf-8")
            rows = cc._locale_tags_from_files((str(path), str(Path(temp) / "missing")))
        self.assertEqual(rows, [(f"file:{path}", "zh_TW.UTF-8")])

    def test_macos_apple_languages_output(self):
        out = SimpleNamespace(returncode=0, stdout=b'(\n    "fr-FR",\n    "zh-Hant-TW",\n    en\n)\n')
        with mock.patch.object(cc.subprocess, "run", return_value=out):
            rows = cc._locale_tags_from_macos()
        self.assertEqual([tag for _, tag in rows], ["fr-FR", "zh-Hant-TW", "en"])

    def test_windows_ui_language(self):
        def locale_name(buf, size):
            buf.value = "ja-JP"
            return 6

        kernel32 = SimpleNamespace(GetUserDefaultUILanguage=lambda: 0x0404, GetUserDefaultLocaleName=locale_name)
        with mock.patch.object(cc.ctypes, "windll", SimpleNamespace(kernel32=kernel32), create=True):
            rows = cc._locale_tags_from_windows()
        self.assertEqual(rows[0], ("windows:GetUserDefaultUILanguage", "zh_TW"))
        self.assertEqual(rows[1], ("windows:GetUserDefaultLocaleName", "ja-JP"))


class DetectSystemLanguageTests(unittest.TestCase):
    def _detect(self, *, platform, os_name, env=None, mac=(), win=(), files=(), getlocale=(None, None)):
        with mock.patch.object(cc.sys, "platform", platform), \
                mock.patch.object(cc.os, "name", os_name), \
                mock.patch.object(cc.os, "environ", dict(env or {})), \
                mock.patch.object(cc, "_locale_tags_from_macos", return_value=list(mac)), \
                mock.patch.object(cc, "_locale_tags_from_windows", return_value=list(win)), \
                mock.patch.object(cc, "_locale_tags_from_files", return_value=list(files)), \
                mock.patch.object(cc.locale, "getlocale", return_value=getlocale):
            return cc.detect_system_ui_language(refresh=True)

    def tearDown(self):
        cc._SYSTEM_UI_LANGUAGE_CACHE = None

    def test_linux_uses_env_then_locale_files(self):
        out = self._detect(platform="linux", os_name="posix", env={"LANG": "ja_JP.UTF-8"})
        self.assertEqual((out["language"], out["source"]), ("ja", "env:LANG"))
        out = self._detect(platform="linux", os_name="posix", env={"LANG": "C.UTF-8"},
                           files=[("file:/etc/locale.conf", "zh_CN.UTF-8")])
        self.assertEqual((out["language"], out["source"]), ("zh-CN", "file:/etc/locale.conf"))

    def test_macos_prefers_apple_languages_over_env(self):
        out = self._detect(platform="darwin", os_name="posix", env={"LANG": "en_US.UTF-8"},
                           mac=[("macos:AppleLanguages", "fr-FR"), ("macos:AppleLanguages", "zh-Hant-TW")])
        self.assertEqual((out["language"], out["source"]), ("zh-TW", "macos:AppleLanguages"))

    def test_windows_prefers_ui_language(self):
        out = self._detect(platform="win32", os_name="nt", env={"LANG": "en_US"},
                           win=[("windows:GetUserDefaultUILanguage", "ja_JP")])
        self.assertEqual((out["language"], out["source"]), ("ja", "windows:GetUserDefaultUILanguage"))

    def test_unsupported_or_missing_language_falls_back_to_english(self):
        out = self._detect(platform="linux", os_name="posix", env={"LANG": "de_DE.UTF-8"})
        self.assertEqual((out["language"], out["source"]), ("en", "fallback"))
        out = self._detect(platform="linux", os_name="posix")
        self.assertEqual((out["language"], out["source"]), ("en", "fallback"))

    def test_unknown_language_codes_normalize_to_english(self):
        self.assertEqual(cc.DEFAULT_UI_LANGUAGE, "en")
        self.assertEqual(cc.normalize_ui_language("fr"), "en")
        self.assertEqual(cc.normalize_ui_language(""), "en")


class UserLanguagePreferenceTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_new_user_follows_system_language(self):
        mgr = _manager(self.root, "ja")
        self.assertEqual(mgr.user_language, "ja")
        self.assertTrue(mgr.language_follows_system())
        self.assertTrue(mgr.apply_system_language("zh-TW"))
        self.assertEqual(mgr.user_language, "zh-TW")
        self.assertEqual(mgr.create("t").ui_language, "zh-TW")

    def test_own_choice_survives_system_change_and_restart(self):
        mgr = _manager(self.root, "ja")
        mgr.set_user_language("en")
        self.assertFalse(mgr.apply_system_language("zh-CN", 0.0))
        self.assertEqual(mgr.user_language, "en")
        reloaded = _manager(self.root, "zh-CN")
        self.assertEqual(reloaded.user_language, "en")
        self.assertFalse(reloaded.language_follows_system())
        # Admin "apply to all users" is newer than the user's choice.
        self.assertTrue(reloaded.apply_system_language("zh-CN", time.time() + 1))
        self.assertEqual(reloaded.user_language, "zh-CN")
        self.assertTrue(reloaded.language_follows_system())

    def test_session_default_choice_counts_as_own_choice(self):
        mgr = _manager(self.root, "en")
        sess = mgr.create("t")
        mgr.set_session_language(sess.id, "ja", set_user_default=False)
        self.assertTrue(mgr.language_follows_system())
        mgr.set_session_language(sess.id, "ja", set_user_default=True)
        self.assertFalse(mgr.language_follows_system())

    def _write_legacy_prefs(self, language):
        mgr = _manager(self.root, "en")
        mgr._persist_user_prefs()
        raw = mgr.crypto.read_json(mgr.user_prefs_path, {})
        raw.pop("ui_language_explicit_at", None)
        raw["ui_language"] = language
        mgr.crypto.write_json(mgr.user_prefs_path, raw)

    def test_legacy_prefs_with_old_default_follow_system(self):
        self._write_legacy_prefs("zh-CN")
        mgr = _manager(self.root, "ja")
        self.assertEqual(mgr.user_language, "ja")
        self.assertTrue(mgr.language_follows_system())

    def test_legacy_prefs_with_other_language_keep_it(self):
        self._write_legacy_prefs("zh-TW")
        mgr = _manager(self.root, "ja")
        self.assertEqual(mgr.user_language, "zh-TW")
        self.assertFalse(mgr.language_follows_system())


class SystemLanguageDistributionTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.app = _bare_app(self.root, startup="en")
        self.follower = _manager(self.root / "a", "en")
        self.picker = _manager(self.root / "b", "en")
        self.picker.set_user_language("zh-TW")
        self.app._session_mgrs = {"a": self.follower, "b": self.picker}

    def tearDown(self):
        self._tmp.cleanup()

    def test_admin_language_reaches_followers_only(self):
        out = self.app.set_system_language("ja")
        self.assertEqual((out["language"], out["source"], out["setting"]), ("ja", "admin", "ja"))
        self.assertEqual(self.follower.user_language, "ja")
        self.assertEqual(self.picker.user_language, "zh-TW")
        self.assertEqual((out["users_loaded"], out["users_own_choice"]), (2, 1))
        self.assertEqual(self.app.default_language, "ja")

    def test_apply_to_all_replaces_own_choices(self):
        self.app.set_system_language("ja", apply_to_all=True)
        self.assertEqual(self.picker.user_language, "ja")
        self.assertTrue(self.picker.language_follows_system())
        # A choice made after the override is kept again.
        self.picker.set_user_language("en")
        self.app.set_system_language("zh-CN")
        self.assertEqual(self.picker.user_language, "en")

    def test_auto_returns_to_startup_language_and_persists(self):
        self.app.set_system_language("ja")
        out = self.app.set_system_language("auto")
        self.assertEqual((out["language"], out["source"]), ("en", "system:env:LANG"))
        self.assertEqual(self.follower.user_language, "en")
        restarted = _bare_app(self.root, startup="zh-CN")
        self.app.set_system_language("ja")
        restarted._load_system_language_setting()
        self.assertEqual((restarted.system_language_setting, restarted.default_language), ("ja", "ja"))

    def test_rejects_unsupported_language(self):
        with self.assertRaises(ValueError):
            self.app.set_system_language("fr")
        self.assertFalse(self.app.system_language_path.exists())

    def test_v1_startup_config_with_old_default_reads_as_auto(self):
        factory = cc._admin_factory_config()
        v1 = {"version": 1, "draft": {**factory, "language": "zh-CN"},
              "defaults": {**factory, "language": "zh-CN"}, "updated_at": 1}
        out = cc._admin_upgrade_stored_config(v1)
        self.assertEqual((out["draft"]["language"], out["defaults"]["language"]), ("auto", "auto"))
        self.assertEqual(v1["draft"]["language"], "zh-CN")
        kept = cc._admin_upgrade_stored_config({**v1, "draft": {**factory, "language": "ja"}})
        self.assertEqual(kept["draft"]["language"], "ja")
        v2 = cc._admin_upgrade_stored_config({**v1, "version": 2})
        self.assertEqual(v2["draft"]["language"], "zh-CN")

    def test_admin_saved_language_survives_reload(self):
        app = cc.AppContext.__new__(cc.AppContext)
        app.admin_config_lock = threading.RLock()
        app.admin_config_path = self.root / "startup_config.json"
        app.admin_restart_error_path = self.root / "restart_error.json"
        app.admin_initial_config = cc._admin_factory_config()
        app.admin_active_config = dict(app.admin_initial_config)
        app.telemetry = SimpleNamespace(boot_id="boot-test")
        cc._write_json_file(app.admin_config_path, {"version": 1, "draft": {**app.admin_initial_config, "language": "zh-CN"},
                                                    "defaults": dict(app.admin_initial_config), "updated_at": 1})
        before = cc.AppContext.admin_config_payload(app)
        self.assertEqual(before["draft"]["language"], "auto")
        saved = cc.AppContext.save_admin_config(app, {**before["draft"], "language": "zh-CN"}, expected_revision=before["revision"])
        self.assertTrue(saved["ok"])
        self.assertEqual(cc._read_json_file(app.admin_config_path, {})["version"], 2)
        self.assertEqual(cc.AppContext.admin_config_payload(app)["draft"]["language"], "zh-CN")

    def test_startup_schema_accepts_auto(self):
        factory = cc._admin_factory_config()
        self.assertEqual(factory["language"], cc.UI_LANGUAGE_AUTO)
        clean, errors = cc._admin_coerce_config(dict(factory))
        self.assertEqual(errors, [])
        self.assertEqual(clean["language"], cc.UI_LANGUAGE_AUTO)


class LanguageFrontendTests(unittest.TestCase):
    def test_agent_page_follows_system_language(self):
        js = cc.APP_JS
        self.assertIn("function ccFollowSystemLanguage()", js)
        self.assertIn("ccFollowSystemLanguage();", js)
        self.assertIn("language_follows_system", js)
        self.assertNotIn("return fromCfg;return 'zh-CN'}", js)
        self.assertNotIn("if(c&&I18N[c])return c;return 'zh-CN'}", cc.SKILLS_APP_JS)

    def test_admin_page_has_system_language_panel(self):
        self.assertIn('id="systemLanguagePanel"', cc.ADMIN_INDEX_HTML)
        self.assertIn('id="systemLanguageApplyAll"', cc.ADMIN_INDEX_HTML)
        self.assertIn("/api/admin/system-language", cc.ADMIN_JS)
        self.assertIn("ADMIN_SYSLANG_I18N_ROWS", cc.ADMIN_JS)


if __name__ == "__main__":
    unittest.main()
