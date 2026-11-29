# Code_Structure Framework

## Overview

- Source snapshot: `Clouds_Coder.py` (1327 top-level statements)
- Generated source modules: 68
- Unclassified statements: 0
- Execution model: real source fragments initialized in original top-level order
- Runtime dependency on original monolith: none

The generated modules contain the actual Python source. `_runtime.py` only preserves the original
global initialization order and shared-global semantics required by this legacy monolith's circular
dependency graph; it does not import or read `Clouds_Coder.py`.

## Package Tree

```text
Code_Structure/
├── admin
│   ├── auth.py
│   ├── config.py
│   └── constants.py
├── agent
│   ├── background.py
│   ├── bus.py
│   ├── context.py
│   ├── errors.py
│   ├── events.py
│   ├── evidence.py
│   ├── process.py
│   ├── tasks.py
│   ├── todo.py
│   ├── tools.py
│   └── worktree.py
├── app
│   ├── context.py
│   ├── main.py
│   └── services.py
├── collaboration
│   ├── core.py
│   └── watcher.py
├── config
│   ├── bootstrap.py
│   ├── constants.py
│   ├── paths.py
│   └── settings.py
├── ide
│   ├── assets.py
│   ├── auth.py
│   ├── errors.py
│   ├── events.py
│   ├── handler.py
│   ├── preview.py
│   ├── sandbox.py
│   └── toolchains.py
├── llm
│   ├── client.py
│   ├── constants.py
│   ├── gate.py
│   └── utils.py
├── mcp
│   ├── constants.py
│   ├── driver.py
│   └── service.py
├── rag
│   ├── assets.py
│   ├── constants.py
│   ├── index.py
│   ├── ingestion.py
│   ├── parsers.py
│   ├── store.py
│   └── web_search.py
├── server
│   ├── http.py
│   ├── rag_admin.py
│   └── skills.py
├── session
│   ├── manager.py
│   └── state.py
├── skills
│   ├── embedded.py
│   ├── provisioning.py
│   ├── store.py
│   └── studio.py
├── utils
│   ├── compress.py
│   ├── crypto.py
│   ├── errors.py
│   ├── files.py
│   ├── http.py
│   ├── json_utils.py
│   ├── media.py
│   ├── misc.py
│   ├── sqlite.py
│   └── text.py
├── web
│   ├── admin_assets.py
│   ├── assets.py
│   └── skills_assets.py
├── __init__.py
├── __main__.py
├── _imports.py
└── _runtime.py
```

## Module Summary

| Module | Statements | Exported names | Dependencies | Original line span |
| --- | ---: | ---: | --- | --- |
| `_imports.py` | 76 | 94 | — | 1–4908 |
| `admin/auth.py` | 3 | 3 | `admin/constants.py`, `utils/misc.py`, `utils/sqlite.py` | 16584–17426 |
| `admin/config.py` | 9 | 9 | `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/constants.py`, `llm/gate.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 18174–18706 |
| `admin/constants.py` | 16 | 16 | — | 4915–127935 |
| `agent/background.py` | 1 | 1 | `agent/process.py`, `config/constants.py`, `ide/sandbox.py`, `utils/misc.py`, `utils/text.py` | 26241–26866 |
| `agent/bus.py` | 1 | 1 | `config/constants.py`, `utils/crypto.py`, `utils/misc.py` | 26867–26932 |
| `agent/context.py` | 2 | 2 | `agent/tools.py` | 5653–14112 |
| `agent/errors.py` | 1 | 1 | — | 13797–13800 |
| `agent/events.py` | 1 | 1 | — | 19433–19487 |
| `agent/evidence.py` | 2 | 2 | `utils/sqlite.py` | 33301–33640 |
| `agent/process.py` | 9 | 9 | `ide/sandbox.py`, `utils/errors.py`, `utils/misc.py`, `utils/text.py` | 5980–26240 |
| `agent/tasks.py` | 1 | 1 | `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py` | 25740–25874 |
| `agent/todo.py` | 1 | 1 | `config/constants.py`, `config/settings.py`, `utils/misc.py`, `utils/text.py` | 19488–19914 |
| `agent/tools.py` | 17 | 21 | `config/constants.py`, `config/settings.py`, `utils/text.py` | 19312–32768 |
| `agent/worktree.py` | 1 | 1 | `agent/process.py`, `agent/tasks.py`, `config/constants.py`, `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 26933–27145 |
| `app/context.py` | 1 | 1 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `agent/tools.py`, `app/services.py`, `collaboration/core.py`, `config/bootstrap.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/assets.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `ide/toolchains.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/driver.py`, `rag/assets.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `rag/store.py`, `server/http.py`, `session/manager.py`, `session/state.py`, `skills/provisioning.py`, `skills/store.py`, `skills/studio.py`, `utils/crypto.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/assets.py`, `web/skills_assets.py` | 128001–139827 |
| `app/main.py` | 2 | 1 | `admin/config.py`, `admin/constants.py`, `agent/tools.py`, `app/context.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/handler.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/service.py`, `rag/constants.py`, `server/http.py`, `server/rag_admin.py`, `server/skills.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 146901–148956 |
| `app/services.py` | 2 | 2 | `admin/constants.py`, `config/settings.py`, `skills/embedded.py`, `skills/store.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 139868–141068 |
| `collaboration/core.py` | 23 | 23 | `config/constants.py`, `utils/sqlite.py` | 1527–4768 |
| `collaboration/watcher.py` | 2 | 2 | `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 146808–146900 |
| `config/bootstrap.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `utils/json_utils.py`, `utils/misc.py` | 124–17139 |
| `config/constants.py` | 525 | 520 | `config/bootstrap.py`, `rag/constants.py` | 1478–127931 |
| `config/paths.py` | 13 | 13 | `agent/process.py`, `utils/crypto.py`, `utils/text.py` | 4914–9868 |
| `config/settings.py` | 78 | 78 | `agent/tools.py`, `config/constants.py`, `config/paths.py`, `ide/preview.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/constants.py`, `skills/provisioning.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7511–31971 |
| `ide/assets.py` | 8 | 3 | — | 124846–126003 |
| `ide/auth.py` | 2 | 2 | `admin/auth.py`, `admin/constants.py`, `config/constants.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 17427–18158 |
| `ide/errors.py` | 2 | 2 | — | 18159–18173 |
| `ide/events.py` | 1 | 1 | `config/constants.py`, `utils/text.py` | 10751–10802 |
| `ide/handler.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `session/manager.py`, `session/state.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 144377–146033 |
| `ide/preview.py` | 12 | 12 | `config/constants.py`, `utils/text.py` | 18992–19432 |
| `ide/sandbox.py` | 21 | 21 | `agent/process.py`, `utils/misc.py` | 9690–33300 |
| `ide/toolchains.py` | 7 | 7 | — | 6325–128000 |
| `llm/client.py` | 2 | 2 | `agent/context.py`, `agent/tools.py`, `config/constants.py`, `config/settings.py`, `llm/gate.py`, `llm/utils.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 28528–31877 |
| `llm/constants.py` | 24 | 24 | — | 4912–14483 |
| `llm/gate.py` | 22 | 22 | `config/constants.py`, `config/settings.py`, `llm/client.py`, `utils/misc.py`, `utils/text.py` | 5795–29005 |
| `llm/utils.py` | 52 | 52 | `agent/context.py`, `agent/process.py`, `config/settings.py`, `llm/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 13713–15583 |
| `mcp/constants.py` | 8 | 8 | — | 5284–27181 |
| `mcp/driver.py` | 13 | 13 | `mcp/constants.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 27182–28527 |
| `mcp/service.py` | 1 | 1 | `app/context.py`, `config/constants.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 146505–146722 |
| `rag/assets.py` | 6 | 6 | — | 122222–124845 |
| `rag/constants.py` | 77 | 77 | — | 5280–115176 |
| `rag/index.py` | 5 | 5 | `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `utils/misc.py`, `utils/text.py` | 115201–121842 |
| `rag/ingestion.py` | 13 | 13 | `config/constants.py`, `config/settings.py`, `rag/constants.py`, `rag/parsers.py`, `rag/store.py`, `session/state.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 114523–122221 |
| `rag/parsers.py` | 31 | 31 | `agent/process.py`, `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/text.py` | 114146–116372 |
| `rag/store.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `ide/preview.py`, `rag/constants.py`, `rag/index.py`, `rag/ingestion.py`, `rag/parsers.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 118068–122133 |
| `rag/web_search.py` | 15 | 15 | `config/constants.py`, `config/paths.py`, `rag/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 10837–12995 |
| `server/http.py` | 12 | 12 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `app/context.py`, `collaboration/core.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/auth.py`, `ide/handler.py`, `ide/preview.py`, `llm/gate.py`, `llm/utils.py`, `server/rag_admin.py`, `session/manager.py`, `session/state.py`, `skills/studio.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/admin_assets.py` | 7674–146504 |
| `server/rag_admin.py` | 3 | 3 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `rag/constants.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 143705–144376 |
| `server/skills.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/gate.py`, `session/manager.py`, `skills/provisioning.py`, `skills/studio.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 143055–143704 |
| `session/manager.py` | 2 | 2 | `agent/process.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/store.py`, `session/state.py`, `skills/store.py`, `utils/crypto.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 8878–101087 |
| `session/state.py` | 1 | 1 | `admin/constants.py`, `agent/background.py`, `agent/bus.py`, `agent/context.py`, `agent/errors.py`, `agent/events.py`, `agent/evidence.py`, `agent/process.py`, `agent/tasks.py`, `agent/todo.py`, `agent/tools.py`, `agent/worktree.py`, `collaboration/core.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/driver.py`, `rag/constants.py`, `rag/parsers.py`, `rag/web_search.py`, `server/http.py`, `skills/provisioning.py`, `skills/store.py`, `utils/compress.py`, `utils/crypto.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 33641–98444 |
| `skills/embedded.py` | 10 | 10 | — | 19915–23714 |
| `skills/provisioning.py` | 26 | 26 | `config/paths.py`, `skills/embedded.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py` | 19941–23677 |
| `skills/store.py` | 3 | 3 | `config/constants.py`, `config/settings.py`, `llm/utils.py`, `skills/embedded.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 6344–25739 |
| `skills/studio.py` | 5 | 5 | `agent/process.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 126029–127926 |
| `utils/compress.py` | 2 | 2 | — | 13160–13176 |
| `utils/crypto.py` | 1 | 1 | `utils/json_utils.py` | 16617–16770 |
| `utils/errors.py` | 2 | 2 | — | 13793–25880 |
| `utils/files.py` | 29 | 29 | `config/constants.py`, `config/paths.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7430–18661 |
| `utils/http.py` | 7 | 7 | `utils/json_utils.py`, `utils/text.py` | 4909–9844 |
| `utils/json_utils.py` | 17 | 17 | `utils/text.py` | 5279–17081 |
| `utils/media.py` | 6 | 6 | — | 7068–9259 |
| `utils/misc.py` | 25 | 25 | `config/constants.py` | 9260–20016 |
| `utils/sqlite.py` | 3 | 3 | — | 74–146807 |
| `utils/text.py` | 36 | 36 | `config/constants.py` | 5267–18991 |
| `web/admin_assets.py` | 3 | 3 | — | 108189–109211 |
| `web/assets.py` | 6 | 4 | — | 101088–107786 |
| `web/skills_assets.py` | 3 | 3 | — | 107787–108188 |

## Source Mapping

### `_imports.py`

- order 0: `_import_3` (import), lines 1-3, exports `annotations`
- order 1: `_import_5` (import), lines 4-5, exports `argparse`
- order 2: `_import_6` (import), lines 6-6, exports `ast`
- order 3: `_import_7` (import), lines 7-7, exports `base64`
- order 4: `_import_8` (import), lines 8-8, exports `concurrent`
- order 5: `_import_9` (import), lines 9-9, exports `contextlib`
- order 6: `_import_10` (import), lines 10-10, exports `copy`
- order 7: `_import_11` (import), lines 11-11, exports `csv`
- order 8: `_import_12` (import), lines 12-12, exports `ctypes`
- order 9: `_import_13` (import), lines 13-13, exports `difflib`
- order 10: `_import_14` (import), lines 14-14, exports `errno`
- order 11: `_import_15` (import), lines 15-15, exports `fnmatch`
- order 12: `_import_16` (import), lines 16-16, exports `hashlib`
- order 13: `_import_17` (import), lines 17-17, exports `hmac`
- order 14: `_import_18` (import), lines 18-18, exports `html`
- order 15: `_import_19` (import), lines 19-19, exports `importlib`
- order 16: `_import_20` (import), lines 20-20, exports `io`
- order 17: `_import_21` (import), lines 21-21, exports `ipaddress`
- order 18: `_import_22` (import), lines 22-22, exports `json`
- order 19: `_import_23` (import), lines 23-23, exports `locale`
- order 20: `_import_24` (import), lines 24-24, exports `math`
- order 21: `_import_25` (import), lines 25-25, exports `mimetypes`
- order 22: `_import_26` (import), lines 26-26, exports `multiprocessing`
- order 23: `_import_27` (import), lines 27-27, exports `os`
- order 24: `_import_28` (import), lines 28-28, exports `platform`
- order 25: `_import_29` (import), lines 29-29, exports `posixpath`
- order 26: `_import_30` (import), lines 30-30, exports `queue`
- order 27: `_import_31` (import), lines 31-31, exports `random`
- order 28: `_import_32` (import), lines 32-32, exports `re`
- order 29: `_import_33` (import), lines 33-33, exports `secrets`
- order 30: `_import_34` (import), lines 34-34, exports `select`
- order 31: `_import_35` (import), lines 35-35, exports `selectors`
- order 32: `_import_36` (import), lines 36-36, exports `shlex`
- order 33: `_import_37` (import), lines 37-37, exports `shutil`
- order 34: `_import_38` (import), lines 38-38, exports `signal`
- order 35: `_import_39` (import), lines 39-39, exports `socket`
- order 36: `_import_40` (import), lines 40-40, exports `sqlite3`
- order 37: `_import_41` (import), lines 41-41, exports `ssl`
- order 38: `_import_42` (import), lines 42-42, exports `stat`
- order 39: `_import_43` (import), lines 43-43, exports `struct`
- order 40: `_import_44` (import), lines 44-44, exports `subprocess`
- order 41: `_import_45` (import), lines 45-45, exports `sys`
- order 42: `_import_46` (import), lines 46-46, exports `tarfile`
- order 43: `_import_47` (import), lines 47-47, exports `tempfile`
- order 44: `_import_48` (import), lines 48-48, exports `threading`
- order 45: `_import_49` (import), lines 49-49, exports `time`
- order 46: `_import_50` (import), lines 50-50, exports `traceback`
- order 47: `_import_51` (import), lines 51-51, exports `unicodedata`
- order 48: `_import_52` (import), lines 52-52, exports `robotparser`
- order 49: `_import_53` (import), lines 53-53, exports `uuid`
- order 50: `_import_54` (import), lines 54-54, exports `ET`
- order 51: `_import_55` (import), lines 55-55, exports `zipfile`
- order 52: `_import_56` (import), lines 56-56, exports `zlib`
- order 53: `_import_57` (import), lines 57-57, exports `Counter`, `defaultdict`, `deque`
- order 54: `_import_58` (import), lines 58-58, exports `Iterable`
- order 55: `_import_59` (import), lines 59-59, exports `asdict`, `dataclass`
- order 56: `_import_60` (import), lines 60-60, exports `dataclass_field`
- order 57: `_import_61` (import), lines 61-61, exports `datetime`, `timedelta`, `timezone`
- order 58: `_import_62` (import), lines 62-62, exports `parsedate_to_datetime`
- order 59: `_import_63` (import), lines 63-63, exports `HTMLParser`
- order 60: `_import_64` (import), lines 64-64, exports `HTTPStatus`
- order 61: `_import_65` (import), lines 65-65, exports `IncompleteRead`
- order 62: `_import_66` (import), lines 66-66, exports `SimpleCookie`
- order 63: `_import_67` (import), lines 67-67, exports `BaseHTTPRequestHandler`, `ThreadingHTTPServer`
- order 64: `_import_68` (import), lines 68-68, exports `Path`, `PurePosixPath`
- order 65: `_import_69` (import), lines 69-69, exports `Any`
- order 66: `_import_70` (import), lines 70-70, exports `HTTPError`, `URLError`
- order 67: `_import_71` (import), lines 71-71, exports `parse_qs`, `quote`, `unquote`, `urljoin`, `urlparse`, `urlunparse`
- order 68: `_import_72` (import), lines 72-72, exports `Request`, `urlopen`
- order 69: `_import_73` (import), lines 73-73, exports `ZoneInfo`
- order 72: `_try_import_120` (import), lines 118-123, exports `_AESGCM`
- order 77: `_import_1481` (import), lines 1480-1485, exports `EVOLUTION_MODES`, `LiquidKernelControlPlane`, `LiquidKernelError`
- order 79: `_import_1506` (import), lines 1502-1508, exports `_LiquidKernelRegistry`
- order 120: `_try_import_4892` (import), lines 4890-4899, exports `_fcntl`, `_pty`, `_termios`
- order 121: `_try_import_4901` (import), lines 4900-4904, exports `_certifi`
- order 122: `_try_import_4905` (import), lines 4905-4908, exports `_yaml`

### `admin/auth.py`

- order 1005: `trusted_client_ip` (function), lines 16584-16616, exports `trusted_client_ip`
- order 1019: `AdminAuthError` (class), lines 17140-17147, exports `AdminAuthError`
- order 1020: `AdminAuthStore` (class), lines 17148-17426, exports `AdminAuthStore`

### `admin/config.py`

- order 1025: `_admin_config_schema` (function), lines 18174-18297, exports `_admin_config_schema`
- order 1026: `_admin_factory_config` (function), lines 18298-18301, exports `_admin_factory_config`
- order 1027: `_admin_upgrade_stored_config` (function), lines 18302-18318, exports `_admin_upgrade_stored_config`
- order 1028: `_admin_coerce_config` (function), lines 18319-18474, exports `_admin_coerce_config`
- order 1029: `_admin_config_to_argv` (function), lines 18475-18515, exports `_admin_config_to_argv`
- order 1030: `_admin_restart_probe_url` (function), lines 18516-18531, exports `_admin_restart_probe_url`
- order 1031: `_admin_supervised_restart` (function), lines 18532-18643, exports `_admin_supervised_restart`
- order 1033: `_admin_argparse_defaults` (function), lines 18662-18685, exports `_admin_argparse_defaults`
- order 1034: `_admin_config_from_namespace` (function), lines 18686-18706, exports `_admin_config_from_namespace`

### `admin/constants.py`

- order 129: `ADMIN_STATE_DIRNAME` (constant), lines 4915-4915, exports `ADMIN_STATE_DIRNAME`
- order 130: `ADMIN_CONFIG_FILENAME` (constant), lines 4916-4916, exports `ADMIN_CONFIG_FILENAME`
- order 131: `ADMIN_APPS_FILENAME` (constant), lines 4917-4917, exports `ADMIN_APPS_FILENAME`
- order 132: `ADMIN_TELEMETRY_FILENAME` (constant), lines 4918-4918, exports `ADMIN_TELEMETRY_FILENAME`
- order 133: `ADMIN_AUTH_FILENAME` (constant), lines 4919-4919, exports `ADMIN_AUTH_FILENAME`
- order 143: `ADMIN_MAX_APP_SKILLS` (constant), lines 4966-4966, exports `ADMIN_MAX_APP_SKILLS`
- order 144: `ADMIN_MAX_APP_CAPSULE_CHARS` (constant), lines 4967-4967, exports `ADMIN_MAX_APP_CAPSULE_CHARS`
- order 145: `ADMIN_MAX_APP_RESOURCE_FILES` (constant), lines 4968-4968, exports `ADMIN_MAX_APP_RESOURCE_FILES`
- order 146: `ADMIN_MAX_APP_RESOURCE_BYTES` (constant), lines 4969-4969, exports `ADMIN_MAX_APP_RESOURCE_BYTES`
- order 147: `ADMIN_APP_INLINE_BLOB_BYTES` (constant), lines 4970-4970, exports `ADMIN_APP_INLINE_BLOB_BYTES`
- order 148: `ADMIN_AUTH_SESSION_TTL_SECONDS` (constant), lines 4971-4971, exports `ADMIN_AUTH_SESSION_TTL_SECONDS`
- order 149: `ADMIN_AUTH_PASSWORD_ITERATIONS` (constant), lines 4972-4972, exports `ADMIN_AUTH_PASSWORD_ITERATIONS`
- order 150: `ADMIN_AUTH_MAX_ACTIVE_SESSIONS` (constant), lines 4973-4973, exports `ADMIN_AUTH_MAX_ACTIVE_SESSIONS`
- order 1303: `ADMIN_SKILLS_REVIEW_HTML` (constant), lines 127932-127933, exports `ADMIN_SKILLS_REVIEW_HTML`
- order 1304: `ADMIN_SKILLS_REVIEW_CSS` (constant), lines 127934-127934, exports `ADMIN_SKILLS_REVIEW_CSS`
- order 1305: `ADMIN_SKILLS_REVIEW_JS` (constant), lines 127935-127935, exports `ADMIN_SKILLS_REVIEW_JS`

### `agent/background.py`

- order 1106: `BackgroundManager` (class), lines 26241-26866, exports `BackgroundManager`

### `agent/bus.py`

- order 1107: `MessageBus` (class), lines 26867-26932, exports `MessageBus`

### `agent/context.py`

- order 346: `_READ_DISPATCH_CONTEXT` (assignment), lines 5653-5656, exports `_READ_DISPATCH_CONTEXT`
- order 927: `compact_successful_write_history` (function), lines 14109-14112, exports `compact_successful_write_history`

### `agent/errors.py`

- order 912: `CircuitBreakerTriggered` (class), lines 13797-13800, exports `CircuitBreakerTriggered`

### `agent/events.py`

- order 1062: `EventHub` (class), lines 19433-19487, exports `EventHub`

### `agent/evidence.py`

- order 1189: `EvidenceRetrievalController` (class), lines 33301-33637, exports `EvidenceRetrievalController`
- order 1190: `_EVIDENCE_CONTROLLER_INIT_LOCK` (assignment), lines 33638-33640, exports `_EVIDENCE_CONTROLLER_INIT_LOCK`

### `agent/process.py`

- order 460: `_TOOL_CANCEL_LOCAL` (assignment), lines 5980-5983, exports `_TOOL_CANCEL_LOCAL`
- order 461: `_TOOL_ORPHAN_LOCK` (assignment), lines 5984-5984, exports `_TOOL_ORPHAN_LOCK`
- order 815: `subprocess_text_encodings` (function), lines 9708-9729, exports `subprocess_text_encodings`
- order 816: `decode_subprocess_bytes` (function), lines 9730-9756, exports `decode_subprocess_bytes`
- order 817: `run_subprocess_text` (function), lines 9757-9779, exports `run_subprocess_text`
- order 818: `windows_utf8_shell_command` (function), lines 9780-9786, exports `windows_utf8_shell_command`
- order 819: `shell_process_invocation` (function), lines 9787-9797, exports `shell_process_invocation`
- order 820: `join_shell_task_command` (function), lines 9798-9809, exports `join_shell_task_command`
- order 1105: `UserProcessManager` (class), lines 25881-26240, exports `UserProcessManager`

### `agent/tasks.py`

- order 1103: `TaskManager` (class), lines 25740-25874, exports `TaskManager`

### `agent/todo.py`

- order 1063: `TodoManager` (class), lines 19488-19914, exports `TodoManager`

### `agent/tools.py`

- order 1057: `_ask_user_option_rows` (function), lines 19312-19345, exports `_ask_user_option_rows`
- order 1058: `_ask_user_option_value` (function), lines 19346-19351, exports `_ask_user_option_value`
- order 1150: `tool_def` (function), lines 31878-31891, exports `tool_def`
- order 1155: `bash_operation_is_observation` (function), lines 31972-31975, exports `bash_operation_is_observation`
- order 1156: `bash_operation_is_marked_observation` (function), lines 31976-31980, exports `bash_operation_is_marked_observation`
- order 1157: `TOOLS` (constant), lines 31981-32604, exports `TOOLS`
- order 1158: `TOOL_REQUIRED_ARGS` (constant), lines 32605-32606, exports `TOOL_REQUIRED_ARGS`
- order 1159: `TOOL_SPEC_BY_NAME` (constant), lines 32607-32607, exports `TOOL_SPEC_BY_NAME`
- order 1160: `_for_32608` (statement), lines 32608-32617, exports `_tool`, `_fn`, `_name`, `_required`
- order 1161: `TOOL_NAME_FUZZY_MAP` (constant), lines 32618-32619, exports `TOOL_NAME_FUZZY_MAP`
- order 1162: `_for_32620` (statement), lines 32620-32623, exports `_name`, `_key`
- order 1163: `_for_32625` (statement), lines 32624-32641, exports `_alias`, `_target`
- order 1164: `is_todo_resume_tool_name` (function), lines 32642-32658, exports `is_todo_resume_tool_name`
- order 1165: `canonicalize_tool_name` (function), lines 32659-32677, exports `canonicalize_tool_name`
- order 1166: `filter_tool_specs_for_runtime` (function), lines 32678-32693, exports `filter_tool_specs_for_runtime`
- order 1167: `DEVELOPER_TOOL_DROP` (constant), lines 32694-32704, exports `DEVELOPER_TOOL_DROP`
- order 1168: `AGENT_TOOL_ALLOWLIST` (constant), lines 32705-32768, exports `AGENT_TOOL_ALLOWLIST`

### `agent/worktree.py`

- order 1108: `WorktreeManager` (class), lines 26933-27145, exports `WorktreeManager`

### `app/context.py`

- order 1309: `AppContext` (class), lines 128001-139827, exports `AppContext`

### `app/main.py`

- order 1325: `main` (function), lines 146901-148953, exports `main`
- order 1326: `_main_guard_148955` (main_guard), lines 148954-148956, exports —

### `app/services.py`

- order 1311: `TelemetryStore` (class), lines 139868-140258, exports `TelemetryStore`
- order 1312: `ApplicationRegistry` (class), lines 140259-141068, exports `ApplicationRegistry`

### `collaboration/core.py`

- order 94: `_now` (function), lines 1527-1530, exports `_now`
- order 95: `_json` (function), lines 1531-1534, exports `_json`
- order 96: `_load_json` (function), lines 1535-1541, exports `_load_json`
- order 97: `_b64_token` (function), lines 1542-1545, exports `_b64_token`
- order 98: `_branch_label` (function), lines 1546-1554, exports `_branch_label`
- order 99: `_digest` (function), lines 1555-1558, exports `_digest`
- order 100: `_password_hash` (function), lines 1559-1562, exports `_password_hash`
- order 101: `_normalize_ip` (function), lines 1563-1572, exports `_normalize_ip`
- order 102: `_normalize_name` (function), lines 1573-1579, exports `_normalize_name`
- order 103: `_COLLAB_PUBLIC_SECRET_PATTERNS` (assignment), lines 1580-1591, exports `_COLLAB_PUBLIC_SECRET_PATTERNS`
- order 104: `_collaboration_public_text` (function), lines 1592-1622, exports `_collaboration_public_text`
- order 105: `_collaboration_task_objective` (function), lines 1623-1647, exports `_collaboration_task_objective`
- order 106: `_collaboration_task_title` (function), lines 1648-1655, exports `_collaboration_task_title`
- order 107: `_collaboration_task_key` (function), lines 1656-1662, exports `_collaboration_task_key`
- order 108: `_collaboration_plan_steps` (function), lines 1663-1681, exports `_collaboration_plan_steps`
- order 109: `CollaborationError` (class), lines 1682-1689, exports `CollaborationError`
- order 110: `CollaborationPrincipal` (class), lines 1690-1700, exports `CollaborationPrincipal`
- order 111: `_normalize_operation` (function), lines 1701-1734, exports `_normalize_operation`
- order 112: `operation_input_length` (function), lines 1735-1738, exports `operation_input_length`
- order 113: `apply_text_operation` (function), lines 1739-1761, exports `apply_text_operation`
- order 114: `transform_text_operation` (function), lines 1762-1838, exports `transform_text_operation`
- order 115: `CollaborationStore` (class), lines 1839-4554, exports `CollaborationStore`
- order 116: `CollaborationWriteCoordinator` (class), lines 4555-4768, exports `CollaborationWriteCoordinator`

### `collaboration/watcher.py`

- order 1323: `collaboration_file_watcher_loop` (function), lines 146808-146882, exports `collaboration_file_watcher_loop`
- order 1324: `collaboration_watcher_health` (function), lines 146883-146900, exports `collaboration_watcher_health`

### `config/bootstrap.py`

- order 73: `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64` (assignment), lines 124-1360, exports `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64`
- order 74: `sync_embedded_liquid_kernel_bundle` (function), lines 1361-1384, exports `sync_embedded_liquid_kernel_bundle`
- order 75: `_ensure_embedded_liquid_kernel_package` (function), lines 1385-1477, exports `_ensure_embedded_liquid_kernel_package`
- order 78: `_ensure_liquid_kernel_sqlite_lifecycle` (function), lines 1486-1501, exports `_ensure_liquid_kernel_sqlite_lifecycle`
- order 1016: `_liquid_kernel_history_present` (function), lines 17091-17095, exports `_liquid_kernel_history_present`
- order 1017: `prepare_liquid_kernel_runtime` (function), lines 17096-17125, exports `prepare_liquid_kernel_runtime`
- order 1018: `_persist_liquid_kernel_bootstrap` (function), lines 17126-17139, exports `_persist_liquid_kernel_bootstrap`

### `config/constants.py`

- order 76: `LIQUID_KERNEL_PACKAGE_STATUS` (constant), lines 1478-1479, exports `LIQUID_KERNEL_PACKAGE_STATUS`
- order 80: `_call_ensure_liquid_kernel_sqlite_lifecycle_1510` (expression), lines 1509-1510, exports —
- order 81: `COLLAB_DB_FILENAME` (constant), lines 1511-1514, exports `COLLAB_DB_FILENAME`
- order 82: `COLLAB_SESSION_TTL_SECONDS` (constant), lines 1515-1515, exports `COLLAB_SESSION_TTL_SECONDS`
- order 83: `COLLAB_PRESENCE_TTL_SECONDS` (constant), lines 1516-1516, exports `COLLAB_PRESENCE_TTL_SECONDS`
- order 84: `COLLAB_PASSWORD_ITERATIONS` (constant), lines 1517-1517, exports `COLLAB_PASSWORD_ITERATIONS`
- order 85: `COLLAB_MAX_AVATAR_BYTES` (constant), lines 1518-1518, exports `COLLAB_MAX_AVATAR_BYTES`
- order 86: `COLLAB_MAX_TEXT_BYTES` (constant), lines 1519-1519, exports `COLLAB_MAX_TEXT_BYTES`
- order 87: `COLLAB_DELETE_RETENTION_DAYS` (constant), lines 1520-1520, exports `COLLAB_DELETE_RETENTION_DAYS`
- order 88: `COLLAB_EVENT_RETENTION` (constant), lines 1521-1521, exports `COLLAB_EVENT_RETENTION`
- order 89: `COLLAB_AGENT_STALE_SECONDS` (constant), lines 1522-1522, exports `COLLAB_AGENT_STALE_SECONDS`
- order 90: `COLLAB_AGENT_HEARTBEAT_INTERVAL_SECONDS` (constant), lines 1523-1523, exports `COLLAB_AGENT_HEARTBEAT_INTERVAL_SECONDS`
- order 91: `COLLAB_EXTERNAL_WRITE_SETTLE_SECONDS` (constant), lines 1524-1524, exports `COLLAB_EXTERNAL_WRITE_SETTLE_SECONDS`
- order 92: `COLLAB_EXTERNAL_WRITE_CONFIRMATIONS` (constant), lines 1525-1525, exports `COLLAB_EXTERNAL_WRITE_CONFIRMATIONS`
- order 93: `COLLAB_SCHEMA_VERSION` (constant), lines 1526-1526, exports `COLLAB_SCHEMA_VERSION`
- order 117: `COLLAB_INDEX_HTML` (constant), lines 4769-4840, exports `COLLAB_INDEX_HTML`
- order 118: `COLLAB_CSS` (constant), lines 4841-4848, exports `COLLAB_CSS`
- order 119: `COLLAB_JS` (constant), lines 4849-4889, exports `COLLAB_JS`
- order 125: `APP_VERSION` (constant), lines 4911-4911, exports `APP_VERSION`
- order 134: `IDE_AUTH_FILENAME` (constant), lines 4920-4920, exports `IDE_AUTH_FILENAME`
- order 135: `IDE_AUTH_SESSION_TTL_SECONDS` (constant), lines 4921-4921, exports `IDE_AUTH_SESSION_TTL_SECONDS`
- order 136: `IDE_AUTH_MAX_ACTIVE_SESSIONS` (constant), lines 4922-4922, exports `IDE_AUTH_MAX_ACTIVE_SESSIONS`
- order 137: `IDE_DEVICE_SECRET_MIN_BYTES` (constant), lines 4923-4923, exports `IDE_DEVICE_SECRET_MIN_BYTES`
- order 138: `IDE_DEVICE_LABEL_MAX_CHARS` (constant), lines 4924-4924, exports `IDE_DEVICE_LABEL_MAX_CHARS`
- order 139: `IDE_DEVICE_PAIRING_TTL_SECONDS` (constant), lines 4925-4925, exports `IDE_DEVICE_PAIRING_TTL_SECONDS`
- order 140: `IDE_WORKBENCH_STATE_FILENAME` (constant), lines 4926-4926, exports `IDE_WORKBENCH_STATE_FILENAME`
- order 141: `IDE_PROMPT_ENHANCEMENT_BUDGETS` (constant), lines 4927-4964, exports `IDE_PROMPT_ENHANCEMENT_BUDGETS`
- order 142: `IDE_EXTENSIONS_DIRNAME` (constant), lines 4965-4965, exports `IDE_EXTENSIONS_DIRNAME`
- order 164: `LONG_OUTPUT_MODEL_PAGE_CHARS` (constant), lines 5268-5268, exports `LONG_OUTPUT_MODEL_PAGE_CHARS`
- order 165: `LONG_OUTPUT_UI_PAGE_CHARS` (constant), lines 5269-5269, exports `LONG_OUTPUT_UI_PAGE_CHARS`
- order 166: `LONG_OUTPUT_UI_PREVIEW_MAX_PAGES` (constant), lines 5270-5270, exports `LONG_OUTPUT_UI_PREVIEW_MAX_PAGES`
- order 167: `LONG_OUTPUT_LISTING_OFFLOAD_CHARS` (constant), lines 5271-5271, exports `LONG_OUTPUT_LISTING_OFFLOAD_CHARS`
- order 168: `LONG_OUTPUT_READ_PAGE_LINES` (constant), lines 5272-5272, exports `LONG_OUTPUT_READ_PAGE_LINES`
- order 169: `LONG_OUTPUT_READ_PAGE_MAX_CHARS` (constant), lines 5273-5273, exports `LONG_OUTPUT_READ_PAGE_MAX_CHARS`
- order 170: `LONG_OUTPUT_TEMP_MAX_FILES` (constant), lines 5274-5274, exports `LONG_OUTPUT_TEMP_MAX_FILES`
- order 171: `READ_FILE_DEFAULT_MAX_CHARS` (constant), lines 5275-5275, exports `READ_FILE_DEFAULT_MAX_CHARS`
- order 172: `READ_FILE_HARD_MAX_CHARS` (constant), lines 5276-5276, exports `READ_FILE_HARD_MAX_CHARS`
- order 173: `READ_FILE_OVERVIEW_HEAD_LINES` (constant), lines 5277-5277, exports `READ_FILE_OVERVIEW_HEAD_LINES`
- order 174: `READ_FILE_SEARCH_MAX_MATCHES` (constant), lines 5278-5278, exports `READ_FILE_SEARCH_MAX_MATCHES`
- order 179: `CODE_ADMIN_PORT_OFFSET` (constant), lines 5283-5283, exports `CODE_ADMIN_PORT_OFFSET`
- order 181: `IDE_PORT_OFFSET` (constant), lines 5285-5288, exports `IDE_PORT_OFFSET`
- order 182: `IDE_DEFAULT_PORT` (constant), lines 5289-5289, exports `IDE_DEFAULT_PORT`
- order 183: `COLLAB_PORT_OFFSET` (constant), lines 5290-5290, exports `COLLAB_PORT_OFFSET`
- order 185: `DEFAULT_WEB_SEARCH_ENABLED` (constant), lines 5292-5292, exports `DEFAULT_WEB_SEARCH_ENABLED`
- order 190: `DEFAULT_USER_MEMORY_MODE` (constant), lines 5297-5297, exports `DEFAULT_USER_MEMORY_MODE`
- order 198: `AGENT_WEB_SEARCH_USER_AGENT` (constant), lines 5308-5308, exports `AGENT_WEB_SEARCH_USER_AGENT`
- order 199: `AGENT_WEB_SEARCH_DEFAULT_MAX_RESULTS` (constant), lines 5309-5309, exports `AGENT_WEB_SEARCH_DEFAULT_MAX_RESULTS`
- order 200: `AGENT_WEB_SEARCH_DEFAULT_MAX_PAGES` (constant), lines 5310-5310, exports `AGENT_WEB_SEARCH_DEFAULT_MAX_PAGES`
- order 201: `AGENT_WEB_SEARCH_HARD_MAX_PAGES` (constant), lines 5311-5311, exports `AGENT_WEB_SEARCH_HARD_MAX_PAGES`
- order 202: `AGENT_WEB_SEARCH_DEFAULT_DEPTH` (constant), lines 5312-5312, exports `AGENT_WEB_SEARCH_DEFAULT_DEPTH`
- order 203: `AGENT_WEB_SEARCH_HARD_DEPTH` (constant), lines 5313-5313, exports `AGENT_WEB_SEARCH_HARD_DEPTH`
- order 204: `AGENT_WEB_SEARCH_FETCH_TIMEOUT` (constant), lines 5314-5314, exports `AGENT_WEB_SEARCH_FETCH_TIMEOUT`
- order 205: `AGENT_WEB_SEARCH_TOOL_SOFT_TIMEOUT` (constant), lines 5315-5315, exports `AGENT_WEB_SEARCH_TOOL_SOFT_TIMEOUT`
- order 206: `AGENT_WEB_SEARCH_MAX_PAGE_BYTES` (constant), lines 5316-5316, exports `AGENT_WEB_SEARCH_MAX_PAGE_BYTES`
- order 207: `AGENT_WEB_SEARCH_MAX_TEXT_CHARS` (constant), lines 5317-5317, exports `AGENT_WEB_SEARCH_MAX_TEXT_CHARS`
- order 208: `AGENT_WEB_SEARCH_PUBLIC_DISCOVERY_ENABLED` (constant), lines 5318-5320, exports `AGENT_WEB_SEARCH_PUBLIC_DISCOVERY_ENABLED`
- order 209: `AGENT_WEB_SEARCH_PUBLIC_FEED_URL` (constant), lines 5321-5321, exports `AGENT_WEB_SEARCH_PUBLIC_FEED_URL`
- order 210: `AGENT_WEB_SEARCH_PUBLIC_FEED_MAX_BYTES` (constant), lines 5322-5322, exports `AGENT_WEB_SEARCH_PUBLIC_FEED_MAX_BYTES`
- order 211: `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_NODES` (constant), lines 5323-5323, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_NODES`
- order 212: `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_EDGES` (constant), lines 5324-5324, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_EDGES`
- order 213: `AGENT_WEB_SEARCH_LOCAL_GRAPH_EDGE_SCAN_MULTIPLIER` (constant), lines 5325-5325, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_EDGE_SCAN_MULTIPLIER`
- order 214: `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_ITERATIONS` (constant), lines 5326-5326, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_ITERATIONS`
- order 215: `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_DAMPING` (constant), lines 5327-5327, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_DAMPING`
- order 216: `AGENT_WEB_SEARCH_LOCAL_GRAPH_AUTHORITY_BONUS_MAX` (constant), lines 5328-5328, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_AUTHORITY_BONUS_MAX`
- order 226: `CODE_CHUNK_CHARS` (constant), lines 5350-5350, exports `CODE_CHUNK_CHARS`
- order 227: `CODE_CHUNK_OVERLAP` (constant), lines 5351-5351, exports `CODE_CHUNK_OVERLAP`
- order 228: `CODE_MAX_CHUNKS_PER_DOC` (constant), lines 5352-5352, exports `CODE_MAX_CHUNKS_PER_DOC`
- order 229: `CODE_SOURCE_ANALYSIS_MAX_CHARS` (constant), lines 5353-5362, exports `CODE_SOURCE_ANALYSIS_MAX_CHARS`
- order 270: `CODE_IMPORT_WORKER_COUNT` (constant), lines 5431-5434, exports `CODE_IMPORT_WORKER_COUNT`
- order 272: `CODE_PARSE_TIMEOUT_SECONDS` (constant), lines 5439-5442, exports `CODE_PARSE_TIMEOUT_SECONDS`
- order 273: `DEFAULT_CONTEXT_TOKEN_LIMIT` (constant), lines 5443-5443, exports `DEFAULT_CONTEXT_TOKEN_LIMIT`
- order 274: `TOKEN_THRESHOLD` (constant), lines 5444-5444, exports `TOKEN_THRESHOLD`
- order 275: `CONTEXT_AUTO_COMPACT_RESERVE_RATIO` (constant), lines 5445-5448, exports `CONTEXT_AUTO_COMPACT_RESERVE_RATIO`
- order 276: `CONTEXT_ESTIMATE_SAFETY_MULTIPLIER` (constant), lines 5449-5452, exports `CONTEXT_ESTIMATE_SAFETY_MULTIPLIER`
- order 277: `CONTEXT_USAGE_CALIBRATION_MAX` (constant), lines 5453-5456, exports `CONTEXT_USAGE_CALIBRATION_MAX`
- order 278: `CONTEXT_ACTUAL_USAGE_RECENT_SECONDS` (constant), lines 5457-5460, exports `CONTEXT_ACTUAL_USAGE_RECENT_SECONDS`
- order 279: `LARGE_FILE_AUTO_PAGE_BYTES` (constant), lines 5461-5464, exports `LARGE_FILE_AUTO_PAGE_BYTES`
- order 280: `LARGE_FILE_AUTO_PAGE_LINES` (constant), lines 5465-5468, exports `LARGE_FILE_AUTO_PAGE_LINES`
- order 281: `LARGE_SOURCE_UPLOAD_EXCERPT_CHARS` (constant), lines 5469-5472, exports `LARGE_SOURCE_UPLOAD_EXCERPT_CHARS`
- order 282: `CHAT_UPLOAD_PARSE_QUEUE_MAX` (constant), lines 5473-5476, exports `CHAT_UPLOAD_PARSE_QUEUE_MAX`
- order 283: `CHAT_UPLOAD_PARSE_TIMEOUT_SECONDS` (constant), lines 5477-5480, exports `CHAT_UPLOAD_PARSE_TIMEOUT_SECONDS`
- order 284: `CHAT_UPLOAD_INLINE_TEXT_BYTES` (constant), lines 5481-5484, exports `CHAT_UPLOAD_INLINE_TEXT_BYTES`
- order 285: `CHAT_UPLOAD_PARSE_MAX_BYTES` (constant), lines 5485-5491, exports `CHAT_UPLOAD_PARSE_MAX_BYTES`
- order 286: `CHAT_UPLOAD_ZIP_ENTRY_MAX_BYTES` (constant), lines 5492-5498, exports `CHAT_UPLOAD_ZIP_ENTRY_MAX_BYTES`
- order 287: `CHAT_UPLOAD_TEXT_CONTEXT_CHARS` (constant), lines 5499-5502, exports `CHAT_UPLOAD_TEXT_CONTEXT_CHARS`
- order 288: `CHAT_UPLOAD_PROMPT_MAX_FILES` (constant), lines 5503-5506, exports `CHAT_UPLOAD_PROMPT_MAX_FILES`
- order 289: `CHAT_UPLOAD_PROMPT_MAX_CHARS` (constant), lines 5507-5510, exports `CHAT_UPLOAD_PROMPT_MAX_CHARS`
- order 290: `CHAT_UPLOAD_PROMPT_PER_FILE_CHARS` (constant), lines 5511-5514, exports `CHAT_UPLOAD_PROMPT_PER_FILE_CHARS`
- order 291: `CHAT_UPLOAD_MAX_BYTES` (constant), lines 5515-5517, exports `CHAT_UPLOAD_MAX_BYTES`
- order 292: `CHAT_UPLOAD_FRONTEND_WAIT_MS` (constant), lines 5518-5521, exports `CHAT_UPLOAD_FRONTEND_WAIT_MS`
- order 293: `CHAT_UPLOAD_AUTO_LIBRARY_INGEST` (constant), lines 5522-5525, exports `CHAT_UPLOAD_AUTO_LIBRARY_INGEST`
- order 294: `CHAT_UPLOAD_INGEST_QUEUE_MAX` (constant), lines 5526-5529, exports `CHAT_UPLOAD_INGEST_QUEUE_MAX`
- order 295: `SESSION_SUBMIT_LOCK_TIMEOUT_SECONDS` (constant), lines 5530-5533, exports `SESSION_SUBMIT_LOCK_TIMEOUT_SECONDS`
- order 296: `SESSION_DEFERRED_START_QUEUE_MAX` (constant), lines 5534-5537, exports `SESSION_DEFERRED_START_QUEUE_MAX`
- order 297: `SESSION_SUBMISSION_DEDUPE_MAX` (constant), lines 5538-5538, exports `SESSION_SUBMISSION_DEDUPE_MAX`
- order 298: `SESSION_SUBMISSION_DEDUPE_SECONDS` (constant), lines 5539-5539, exports `SESSION_SUBMISSION_DEDUPE_SECONDS`
- order 299: `SCHEDULER_SUBMISSION_DEDUPE_MAX` (constant), lines 5540-5540, exports `SCHEDULER_SUBMISSION_DEDUPE_MAX`
- order 300: `FAST_START_LOCAL_CLASSIFICATION` (constant), lines 5541-5545, exports `FAST_START_LOCAL_CLASSIFICATION`
- order 301: `FAST_START_LOCAL_TITLE` (constant), lines 5546-5548, exports `FAST_START_LOCAL_TITLE`
- order 302: `AUTO_TITLE_MODEL_REFINE` (constant), lines 5549-5551, exports `AUTO_TITLE_MODEL_REFINE`
- order 303: `AUTO_TITLE_MODEL_TIMEOUT_SECONDS` (constant), lines 5552-5555, exports `AUTO_TITLE_MODEL_TIMEOUT_SECONDS`
- order 304: `AUTO_TITLE_MODEL_RETRY_COOLDOWN_SECONDS` (constant), lines 5556-5562, exports `AUTO_TITLE_MODEL_RETRY_COOLDOWN_SECONDS`
- order 305: `FAST_START_DEFER_CAPABILITY_PROBE` (constant), lines 5563-5565, exports `FAST_START_DEFER_CAPABILITY_PROBE`
- order 306: `SESSION_RUNTIME_MESSAGE_WINDOW` (constant), lines 5566-5566, exports `SESSION_RUNTIME_MESSAGE_WINDOW`
- order 307: `SESSION_RUNTIME_ACTIVITY_WINDOW` (constant), lines 5567-5567, exports `SESSION_RUNTIME_ACTIVITY_WINDOW`
- order 308: `SESSION_RUNTIME_OPERATION_WINDOW` (constant), lines 5568-5568, exports `SESSION_RUNTIME_OPERATION_WINDOW`
- order 309: `SESSION_RUNTIME_UPLOAD_WINDOW` (constant), lines 5569-5569, exports `SESSION_RUNTIME_UPLOAD_WINDOW`
- order 310: `LITE_SNAPSHOT_MAX_BYTES` (constant), lines 5570-5573, exports `LITE_SNAPSHOT_MAX_BYTES`
- order 311: `LITE_SNAPSHOT_MESSAGES_BYTES` (constant), lines 5574-5574, exports `LITE_SNAPSHOT_MESSAGES_BYTES`
- order 312: `LITE_SNAPSHOT_FEED_BYTES` (constant), lines 5575-5575, exports `LITE_SNAPSHOT_FEED_BYTES`
- order 313: `LITE_SNAPSHOT_OPERATIONS_BYTES` (constant), lines 5576-5576, exports `LITE_SNAPSHOT_OPERATIONS_BYTES`
- order 314: `IDE_AGENT_STATE_MAX_BYTES` (constant), lines 5577-5580, exports `IDE_AGENT_STATE_MAX_BYTES`
- order 315: `IDE_AGENT_FEED_BYTES` (constant), lines 5581-5581, exports `IDE_AGENT_FEED_BYTES`
- order 316: `IDE_AGENT_OPERATIONS_BYTES` (constant), lines 5582-5582, exports `IDE_AGENT_OPERATIONS_BYTES`
- order 317: `SESSION_WATCHDOG_INTERVAL_SECONDS` (constant), lines 5583-5586, exports `SESSION_WATCHDOG_INTERVAL_SECONDS`
- order 318: `SESSION_HEARTBEAT_STALE_SECONDS` (constant), lines 5587-5590, exports `SESSION_HEARTBEAT_STALE_SECONDS`
- order 319: `SESSION_LIST_DEFAULT_LIMIT` (constant), lines 5591-5594, exports `SESSION_LIST_DEFAULT_LIMIT`
- order 320: `SESSION_INDEX_SYNC_SNAPSHOT_MAX` (constant), lines 5595-5598, exports `SESSION_INDEX_SYNC_SNAPSHOT_MAX`
- order 321: `SESSION_INDEX_JOURNAL_COMPACT_RECORDS` (constant), lines 5599-5602, exports `SESSION_INDEX_JOURNAL_COMPACT_RECORDS`
- order 322: `SESSION_INDEX_JOURNAL_COMPACT_BYTES` (constant), lines 5603-5606, exports `SESSION_INDEX_JOURNAL_COMPACT_BYTES`
- order 323: `SESSION_CATALOG_RECENT_MAX` (constant), lines 5607-5610, exports `SESSION_CATALOG_RECENT_MAX`
- order 324: `IDE_SESSION_LIST_DEFAULT_LIMIT` (constant), lines 5611-5614, exports `IDE_SESSION_LIST_DEFAULT_LIMIT`
- order 325: `IDLE_TIMEOUT` (constant), lines 5615-5615, exports `IDLE_TIMEOUT`
- order 326: `POLL_INTERVAL` (constant), lines 5616-5616, exports `POLL_INTERVAL`
- order 327: `SSE_HEARTBEAT_SECONDS` (constant), lines 5617-5617, exports `SSE_HEARTBEAT_SECONDS`
- order 328: `MODEL_CALL_PROGRESS_DELAY` (constant), lines 5618-5618, exports `MODEL_CALL_PROGRESS_DELAY`
- order 329: `MODEL_CALL_PROGRESS_INTERVAL` (constant), lines 5619-5619, exports `MODEL_CALL_PROGRESS_INTERVAL`
- order 330: `RUN_COMPLETION_SUMMARY_ENABLED` (constant), lines 5620-5623, exports `RUN_COMPLETION_SUMMARY_ENABLED`
- order 331: `LLM_HTTP_RETRY_MAX_ATTEMPTS` (constant), lines 5624-5627, exports `LLM_HTTP_RETRY_MAX_ATTEMPTS`
- order 332: `LLM_HTTP_RETRY_DELAY_SECONDS` (constant), lines 5628-5631, exports `LLM_HTTP_RETRY_DELAY_SECONDS`
- order 333: `LLM_HTTP_RETRY_MAX_SECONDS` (constant), lines 5632-5635, exports `LLM_HTTP_RETRY_MAX_SECONDS`
- order 334: `LLM_HTTP_RETRY_404_ON_VLLM` (constant), lines 5636-5639, exports `LLM_HTTP_RETRY_404_ON_VLLM`
- order 335: `LLM_HTTP_RETRY_STATUSES` (constant), lines 5640-5640, exports `LLM_HTTP_RETRY_STATUSES`
- order 336: `MAX_AGENT_ROUNDS` (constant), lines 5641-5641, exports `MAX_AGENT_ROUNDS`
- order 337: `MIN_AGENT_ROUNDS` (constant), lines 5642-5642, exports `MIN_AGENT_ROUNDS`
- order 338: `MAX_AGENT_ROUNDS_CAP` (constant), lines 5643-5643, exports `MAX_AGENT_ROUNDS_CAP`
- order 339: `REPEATED_TOOL_LOOP_THRESHOLD` (constant), lines 5644-5644, exports `REPEATED_TOOL_LOOP_THRESHOLD`
- order 340: `BASH_READ_LOOP_THRESHOLD` (constant), lines 5645-5645, exports `BASH_READ_LOOP_THRESHOLD`
- order 341: `READ_FILE_LOOP_THRESHOLD` (constant), lines 5646-5646, exports `READ_FILE_LOOP_THRESHOLD`
- order 342: `READ_FILE_LOOP_DISTINCT_SOFT_LIMIT` (constant), lines 5647-5647, exports `READ_FILE_LOOP_DISTINCT_SOFT_LIMIT`
- order 343: `READ_FILE_COMPACT_PIN_DISTINCT` (constant), lines 5648-5648, exports `READ_FILE_COMPACT_PIN_DISTINCT`
- order 344: `READ_FILE_COMPACT_PIN_MAX_CHARS` (constant), lines 5649-5649, exports `READ_FILE_COMPACT_PIN_MAX_CHARS`
- order 345: `READ_FILE_PIN_TOTAL_CHARS` (constant), lines 5650-5652, exports `READ_FILE_PIN_TOTAL_CHARS`
- order 347: `READ_RESULT_PLACEHOLDER_PREFIXES` (constant), lines 5657-5666, exports `READ_RESULT_PLACEHOLDER_PREFIXES`
- order 348: `READ_CONTEXT_REGISTRY_MAX` (constant), lines 5667-5667, exports `READ_CONTEXT_REGISTRY_MAX`
- order 349: `READ_CONTEXT_PROMPT_MAX_ITEMS` (constant), lines 5668-5668, exports `READ_CONTEXT_PROMPT_MAX_ITEMS`
- order 350: `READ_CONTEXT_PROMPT_MAX_CHARS` (constant), lines 5669-5669, exports `READ_CONTEXT_PROMPT_MAX_CHARS`
- order 351: `READ_CONTEXT_SUMMARY_MAX_CHARS` (constant), lines 5670-5670, exports `READ_CONTEXT_SUMMARY_MAX_CHARS`
- order 352: `READ_CONTEXT_SHARED_MAX_ITEMS` (constant), lines 5671-5671, exports `READ_CONTEXT_SHARED_MAX_ITEMS`
- order 353: `READ_CONTEXT_POLICY_CHOICES` (constant), lines 5672-5672, exports `READ_CONTEXT_POLICY_CHOICES`
- order 354: `DEFAULT_READ_CONTEXT_POLICY` (constant), lines 5673-5673, exports `DEFAULT_READ_CONTEXT_POLICY`
- order 355: `READ_CONTEXT_CACHE_SEARCH_MAX_BYTES` (constant), lines 5674-5680, exports `READ_CONTEXT_CACHE_SEARCH_MAX_BYTES`
- order 356: `READ_CONTEXT_CACHE_SEARCH_MAX_MATCHES` (constant), lines 5681-5681, exports `READ_CONTEXT_CACHE_SEARCH_MAX_MATCHES`
- order 357: `READ_CONTEXT_CACHE_SNIPPET_CHARS` (constant), lines 5682-5682, exports `READ_CONTEXT_CACHE_SNIPPET_CHARS`
- order 358: `READ_CONTEXT_CACHE_LINE_CONTEXT` (constant), lines 5683-5683, exports `READ_CONTEXT_CACHE_LINE_CONTEXT`
- order 359: `LONG_CONTENT_SOURCE_CACHE_MAX_BYTES` (constant), lines 5684-5690, exports `LONG_CONTENT_SOURCE_CACHE_MAX_BYTES`
- order 360: `LONG_CONTENT_SOURCE_CACHE_MAX_FILES` (constant), lines 5691-5694, exports `LONG_CONTENT_SOURCE_CACHE_MAX_FILES`
- order 361: `LONG_CONTENT_SYMBOL_MEMORY_MAX` (constant), lines 5695-5698, exports `LONG_CONTENT_SYMBOL_MEMORY_MAX`
- order 362: `TOOL_MEMORY_REGISTRY_MAX` (constant), lines 5699-5699, exports `TOOL_MEMORY_REGISTRY_MAX`
- order 363: `TOOL_MEMORY_PROMPT_MAX_ITEMS` (constant), lines 5700-5700, exports `TOOL_MEMORY_PROMPT_MAX_ITEMS`
- order 364: `TOOL_MEMORY_PROMPT_MAX_CHARS` (constant), lines 5701-5701, exports `TOOL_MEMORY_PROMPT_MAX_CHARS`
- order 365: `TOOL_MEMORY_SUMMARY_MAX_CHARS` (constant), lines 5702-5702, exports `TOOL_MEMORY_SUMMARY_MAX_CHARS`
- order 366: `TOOL_MEMORY_SHARED_MAX_ITEMS` (constant), lines 5703-5703, exports `TOOL_MEMORY_SHARED_MAX_ITEMS`
- order 367: `TOOL_MEMORY_COMPACT_PIN_DISTINCT` (constant), lines 5704-5704, exports `TOOL_MEMORY_COMPACT_PIN_DISTINCT`
- order 368: `TOOL_MEMORY_COMPACT_PIN_MAX_CHARS` (constant), lines 5705-5705, exports `TOOL_MEMORY_COMPACT_PIN_MAX_CHARS`
- order 369: `TOOL_MEMORY_POLICY_CHOICES` (constant), lines 5706-5706, exports `TOOL_MEMORY_POLICY_CHOICES`
- order 370: `DEFAULT_TOOL_MEMORY_POLICY` (constant), lines 5707-5707, exports `DEFAULT_TOOL_MEMORY_POLICY`
- order 371: `LONG_CONTENT_MEMORY_VERSION` (constant), lines 5708-5720, exports `LONG_CONTENT_MEMORY_VERSION`
- order 372: `LONG_CONTENT_MEMORY_MAX_ITEMS` (constant), lines 5721-5724, exports `LONG_CONTENT_MEMORY_MAX_ITEMS`
- order 373: `LONG_CONTENT_MEMORY_MAX_SEGMENTS` (constant), lines 5725-5728, exports `LONG_CONTENT_MEMORY_MAX_SEGMENTS`
- order 374: `LONG_CONTENT_TEXT_SEGMENT_LINES` (constant), lines 5729-5732, exports `LONG_CONTENT_TEXT_SEGMENT_LINES`
- order 375: `LONG_CONTENT_CODE_SEGMENT_LINES` (constant), lines 5733-5736, exports `LONG_CONTENT_CODE_SEGMENT_LINES`
- order 376: `LONG_CONTENT_CARD_CHARS` (constant), lines 5737-5740, exports `LONG_CONTENT_CARD_CHARS`
- order 377: `LONG_CONTENT_STRUCTURE_MAX_CHARS` (constant), lines 5741-5744, exports `LONG_CONTENT_STRUCTURE_MAX_CHARS`
- order 378: `LONG_CONTENT_SEMANTIC_ENABLED` (constant), lines 5745-5752, exports `LONG_CONTENT_SEMANTIC_ENABLED`
- order 379: `LONG_CONTENT_SEMANTIC_TIMEOUT_SECONDS` (constant), lines 5753-5756, exports `LONG_CONTENT_SEMANTIC_TIMEOUT_SECONDS`
- order 380: `LONG_CONTENT_SEMANTIC_MAX_INPUT_CHARS` (constant), lines 5757-5760, exports `LONG_CONTENT_SEMANTIC_MAX_INPUT_CHARS`
- order 381: `LONG_CONTENT_SEMANTIC_MAX_OUTPUT_TOKENS` (constant), lines 5761-5764, exports `LONG_CONTENT_SEMANTIC_MAX_OUTPUT_TOKENS`
- order 382: `LONG_CONTENT_SEMANTIC_MAX_KEY_POINTS` (constant), lines 5765-5765, exports `LONG_CONTENT_SEMANTIC_MAX_KEY_POINTS`
- order 383: `LONG_CONTENT_SEMANTIC_MAX_DEFINITIONS` (constant), lines 5766-5766, exports `LONG_CONTENT_SEMANTIC_MAX_DEFINITIONS`
- order 384: `LONG_CONTENT_SEMANTIC_MAX_RELATIONS` (constant), lines 5767-5767, exports `LONG_CONTENT_SEMANTIC_MAX_RELATIONS`
- order 385: `LONG_CONTENT_SEMANTIC_MAX_UNCERTAINTIES` (constant), lines 5768-5768, exports `LONG_CONTENT_SEMANTIC_MAX_UNCERTAINTIES`
- order 386: `LONG_CONTENT_SEMANTIC_MAX_EVIDENCE` (constant), lines 5769-5769, exports `LONG_CONTENT_SEMANTIC_MAX_EVIDENCE`
- order 387: `LONG_CONTENT_SEMANTIC_MAX_NEXT_SEGMENTS` (constant), lines 5770-5770, exports `LONG_CONTENT_SEMANTIC_MAX_NEXT_SEGMENTS`
- order 388: `LONG_CONTENT_SEMANTIC_MAX_COVERED` (constant), lines 5771-5771, exports `LONG_CONTENT_SEMANTIC_MAX_COVERED`
- order 389: `LONG_CONTENT_SEMANTIC_MAX_OPEN_QUESTIONS` (constant), lines 5772-5772, exports `LONG_CONTENT_SEMANTIC_MAX_OPEN_QUESTIONS`
- order 390: `LONG_CONTENT_SEMANTIC_MAX_REFRESHES` (constant), lines 5773-5776, exports `LONG_CONTENT_SEMANTIC_MAX_REFRESHES`
- order 391: `LONG_CONTENT_OBSERVATION_MAX` (constant), lines 5777-5780, exports `LONG_CONTENT_OBSERVATION_MAX`
- order 392: `LONG_CONTENT_OBSERVATION_MAX_RANGES` (constant), lines 5781-5781, exports `LONG_CONTENT_OBSERVATION_MAX_RANGES`
- order 393: `LONG_CONTENT_OBSERVATION_MAX_EXCERPTS` (constant), lines 5782-5782, exports `LONG_CONTENT_OBSERVATION_MAX_EXCERPTS`
- order 394: `LONG_CONTENT_OBSERVATION_EXCERPT_CHARS` (constant), lines 5783-5783, exports `LONG_CONTENT_OBSERVATION_EXCERPT_CHARS`
- order 395: `LONG_CONTENT_RELATED_SOURCE_MAX` (constant), lines 5784-5784, exports `LONG_CONTENT_RELATED_SOURCE_MAX`
- order 396: `SHELL_SOURCE_CANDIDATE_MAX` (constant), lines 5785-5785, exports `SHELL_SOURCE_CANDIDATE_MAX`
- order 397: `LONG_CONTENT_TEXT_EXTS` (constant), lines 5786-5788, exports `LONG_CONTENT_TEXT_EXTS`
- order 398: `LONG_CONTENT_DATA_EXTS` (constant), lines 5789-5793, exports `LONG_CONTENT_DATA_EXTS`
- order 399: `DEFAULT_AUTO_TASK_LEVEL_CEILING` (constant), lines 5794-5794, exports `DEFAULT_AUTO_TASK_LEVEL_CEILING`
- order 405: `HARD_BREAK_TOOL_ERROR_THRESHOLD` (constant), lines 5814-5814, exports `HARD_BREAK_TOOL_ERROR_THRESHOLD`
- order 406: `HARD_BREAK_RECOVERY_ROUND_THRESHOLD` (constant), lines 5815-5817, exports `HARD_BREAK_RECOVERY_ROUND_THRESHOLD`
- order 407: `FUSED_FAULT_BREAK_THRESHOLD` (constant), lines 5818-5818, exports `FUSED_FAULT_BREAK_THRESHOLD`
- order 408: `STALL_SEVERITY_ESCALATION_THRESHOLD` (constant), lines 5819-5819, exports `STALL_SEVERITY_ESCALATION_THRESHOLD`
- order 409: `STALL_SEVERITY_WEIGHT_BASH_READ_LOOP` (constant), lines 5820-5820, exports `STALL_SEVERITY_WEIGHT_BASH_READ_LOOP`
- order 410: `STALL_SEVERITY_WEIGHT_REPEATED_TOOL` (constant), lines 5821-5821, exports `STALL_SEVERITY_WEIGHT_REPEATED_TOOL`
- order 411: `STALL_SEVERITY_WEIGHT_FAULT` (constant), lines 5822-5822, exports `STALL_SEVERITY_WEIGHT_FAULT`
- order 412: `STALL_SEVERITY_WEIGHT_RECOVERY_RETRY` (constant), lines 5823-5823, exports `STALL_SEVERITY_WEIGHT_RECOVERY_RETRY`
- order 413: `STALL_SEVERITY_WEIGHT_WATCHDOG` (constant), lines 5824-5824, exports `STALL_SEVERITY_WEIGHT_WATCHDOG`
- order 414: `STALL_SEVERITY_DECAY_ON_SUCCESS` (constant), lines 5825-5825, exports `STALL_SEVERITY_DECAY_ON_SUCCESS`
- order 415: `STALL_ESCALATION_MIN_LEVEL` (constant), lines 5826-5826, exports `STALL_ESCALATION_MIN_LEVEL`
- order 416: `STALL_PLAN_SYNTHESIS_MAX_TOKENS` (constant), lines 5827-5827, exports `STALL_PLAN_SYNTHESIS_MAX_TOKENS`
- order 417: `STALL_ESCALATION_CONTEXT_MAX_CHARS` (constant), lines 5828-5828, exports `STALL_ESCALATION_CONTEXT_MAX_CHARS`
- order 418: `MAX_RUN_SECONDS` (constant), lines 5829-5829, exports `MAX_RUN_SECONDS`
- order 419: `MIN_RUN_TIMEOUT_SECONDS` (constant), lines 5830-5830, exports `MIN_RUN_TIMEOUT_SECONDS`
- order 420: `MAX_RUN_TIMEOUT_SECONDS` (constant), lines 5831-5831, exports `MAX_RUN_TIMEOUT_SECONDS`
- order 421: `MIN_TIMEOUT_SECONDS` (constant), lines 5832-5832, exports `MIN_TIMEOUT_SECONDS`
- order 422: `MAX_TIMEOUT_SECONDS` (constant), lines 5833-5833, exports `MAX_TIMEOUT_SECONDS`
- order 423: `DEFAULT_TIMEOUT_SECONDS` (constant), lines 5834-5840, exports `DEFAULT_TIMEOUT_SECONDS`
- order 424: `DEFAULT_REQUEST_TIMEOUT` (constant), lines 5841-5841, exports `DEFAULT_REQUEST_TIMEOUT`
- order 425: `_SHELL_AUTO_CONFIRM_PATTERNS` (assignment), lines 5842-5857, exports `_SHELL_AUTO_CONFIRM_PATTERNS`
- order 426: `MIN_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5858-5858, exports `MIN_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 427: `MAX_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5859-5859, exports `MAX_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 428: `SHELL_TIMEOUT_MODES` (constant), lines 5860-5860, exports `SHELL_TIMEOUT_MODES`
- order 429: `_DEFAULT_SHELL_TIMEOUT_MODE_RAW` (assignment), lines 5861-5864, exports `_DEFAULT_SHELL_TIMEOUT_MODE_RAW`
- order 430: `DEFAULT_SHELL_TIMEOUT_MODE` (constant), lines 5865-5869, exports `DEFAULT_SHELL_TIMEOUT_MODE`
- order 431: `MIN_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5870-5870, exports `MIN_SHELL_ASYNC_HANDOFF_SECONDS`
- order 432: `MAX_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5871-5871, exports `MAX_SHELL_ASYNC_HANDOFF_SECONDS`
- order 433: `SHELL_FAILURE_GUIDANCE_SECONDS` (constant), lines 5872-5874, exports `SHELL_FAILURE_GUIDANCE_SECONDS`
- order 434: `DEFAULT_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5875-5889, exports `DEFAULT_SHELL_ASYNC_HANDOFF_SECONDS`
- order 435: `DEFAULT_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5890-5904, exports `DEFAULT_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 436: `DEFAULT_SINGLE_NO_PLAN_TODO_PROMPT` (constant), lines 5905-5922, exports `DEFAULT_SINGLE_NO_PLAN_TODO_PROMPT`
- order 437: `SINGLE_NO_PLAN_TODO_BOOTSTRAP_MAX_ATTEMPTS` (constant), lines 5923-5923, exports `SINGLE_NO_PLAN_TODO_BOOTSTRAP_MAX_ATTEMPTS`
- order 438: `TODO_PREPARATION_GAP_MAX_REJECTIONS` (constant), lines 5924-5927, exports `TODO_PREPARATION_GAP_MAX_REJECTIONS`
- order 439: `AUTO_CONTINUE_BUDGET_DEFAULT` (constant), lines 5928-5928, exports `AUTO_CONTINUE_BUDGET_DEFAULT`
- order 440: `AGENT_MAX_OUTPUT_TOKENS` (constant), lines 5929-5929, exports `AGENT_MAX_OUTPUT_TOKENS`
- order 441: `OLLAMA_THINKING_TOOL_BUFFER` (constant), lines 5930-5930, exports `OLLAMA_THINKING_TOOL_BUFFER`
- order 442: `WATCHDOG_INTENT_NO_TOOL_THRESHOLD` (constant), lines 5931-5931, exports `WATCHDOG_INTENT_NO_TOOL_THRESHOLD`
- order 443: `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD` (constant), lines 5932-5932, exports `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD`
- order 444: `WATCHDOG_INTENT_NO_TOOL_THRESHOLD_SINGLE` (constant), lines 5933-5933, exports `WATCHDOG_INTENT_NO_TOOL_THRESHOLD_SINGLE`
- order 445: `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD_SINGLE` (constant), lines 5934-5934, exports `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD_SINGLE`
- order 446: `WATCHDOG_STATE_STALL_THRESHOLD` (constant), lines 5935-5935, exports `WATCHDOG_STATE_STALL_THRESHOLD`
- order 447: `WATCHDOG_CONTEXT_STALL_THRESHOLD` (constant), lines 5936-5936, exports `WATCHDOG_CONTEXT_STALL_THRESHOLD`
- order 448: `WATCHDOG_REPEAT_SIMILARITY_THRESHOLD` (constant), lines 5937-5937, exports `WATCHDOG_REPEAT_SIMILARITY_THRESHOLD`
- order 449: `WATCHDOG_CONTEXT_NEAR_RATIO` (constant), lines 5938-5938, exports `WATCHDOG_CONTEXT_NEAR_RATIO`
- order 450: `WATCHDOG_MAX_DECOMPOSE_STEPS` (constant), lines 5939-5939, exports `WATCHDOG_MAX_DECOMPOSE_STEPS`
- order 451: `WATCHDOG_STEP_MAX_ATTEMPTS` (constant), lines 5940-5940, exports `WATCHDOG_STEP_MAX_ATTEMPTS`
- order 452: `EMPTY_ACTION_MIN_CONTENT_CHARS` (constant), lines 5941-5941, exports `EMPTY_ACTION_MIN_CONTENT_CHARS`
- order 453: `EMPTY_ACTION_WAKEUP_RETRY_LIMIT` (constant), lines 5942-5942, exports `EMPTY_ACTION_WAKEUP_RETRY_LIMIT`
- order 454: `EMPTY_ACTION_INTERVENTION_THRESHOLD` (constant), lines 5943-5949, exports `EMPTY_ACTION_INTERVENTION_THRESHOLD`
- order 455: `EMPTY_ACTION_BOOTSTRAP_THINKING_GRACE_ROUNDS` (constant), lines 5950-5954, exports `EMPTY_ACTION_BOOTSTRAP_THINKING_GRACE_ROUNDS`
- order 456: `EMPTY_ACTION_RECOVERY_MAX_TOKENS` (constant), lines 5955-5955, exports `EMPTY_ACTION_RECOVERY_MAX_TOKENS`
- order 457: `THINKING_BUDGET_FORCE_RATIO` (constant), lines 5956-5956, exports `THINKING_BUDGET_FORCE_RATIO`
- order 458: `_TOOL_TIMEOUT_MAP` (assignment), lines 5957-5978, exports `_TOOL_TIMEOUT_MAP`
- order 459: `_DEFAULT_TOOL_TIMEOUT` (assignment), lines 5979-5979, exports `_DEFAULT_TOOL_TIMEOUT`
- order 462: `CONVERSATION_VISIBLE_TOOL_EVENTS` (constant), lines 5985-5997, exports `CONVERSATION_VISIBLE_TOOL_EVENTS`
- order 463: `PERSIST_ON_EVENT_TYPES` (constant), lines 5998-6016, exports `PERSIST_ON_EVENT_TYPES`
- order 464: `PERSIST_EVENT_MIN_INTERVAL_SECONDS` (constant), lines 6017-6017, exports `PERSIST_EVENT_MIN_INTERVAL_SECONDS`
- order 465: `TRUNCATION_CONTINUATION_MAX_PASSES` (constant), lines 6018-6018, exports `TRUNCATION_CONTINUATION_MAX_PASSES`
- order 466: `TRUNCATION_CONTINUATION_MAX_TOKENS` (constant), lines 6019-6019, exports `TRUNCATION_CONTINUATION_MAX_TOKENS`
- order 467: `TRUNCATION_CONTINUATION_TAIL_CHARS` (constant), lines 6020-6020, exports `TRUNCATION_CONTINUATION_TAIL_CHARS`
- order 468: `TRUNCATION_CONTINUATION_ECHO_CHARS` (constant), lines 6021-6021, exports `TRUNCATION_CONTINUATION_ECHO_CHARS`
- order 469: `TRUNCATION_OVERLAP_SCAN_CHARS` (constant), lines 6022-6022, exports `TRUNCATION_OVERLAP_SCAN_CHARS`
- order 470: `TRUNCATION_PAIR_SCAN_CHARS` (constant), lines 6023-6023, exports `TRUNCATION_PAIR_SCAN_CHARS`
- order 471: `TRUNCATION_LIVE_BUFFER_MAX_CHARS` (constant), lines 6024-6024, exports `TRUNCATION_LIVE_BUFFER_MAX_CHARS`
- order 472: `MIN_CONTEXT_TOKEN_LIMIT` (constant), lines 6025-6025, exports `MIN_CONTEXT_TOKEN_LIMIT`
- order 473: `COMPACT_TIER1_PCT` (constant), lines 6026-6027, exports `COMPACT_TIER1_PCT`
- order 474: `COMPACT_TIER2_PCT` (constant), lines 6028-6028, exports `COMPACT_TIER2_PCT`
- order 475: `COMPACT_TIER3_PCT` (constant), lines 6029-6029, exports `COMPACT_TIER3_PCT`
- order 476: `COMPACT_TIER1_ABS` (constant), lines 6030-6031, exports `COMPACT_TIER1_ABS`
- order 477: `COMPACT_TIER2_ABS` (constant), lines 6032-6032, exports `COMPACT_TIER2_ABS`
- order 478: `CONTEXT_COMPACT_INEFFECTIVE_COOLDOWN_SECONDS` (constant), lines 6033-6039, exports `CONTEXT_COMPACT_INEFFECTIVE_COOLDOWN_SECONDS`
- order 479: `FILE_BUFFER_CONTENT_THRESHOLD` (constant), lines 6040-6041, exports `FILE_BUFFER_CONTENT_THRESHOLD`
- order 480: `FILE_BUFFER_MAX_FILES` (constant), lines 6042-6042, exports `FILE_BUFFER_MAX_FILES`
- order 481: `AUTHORITATIVE_USER_GOAL_OPEN` (constant), lines 6043-6043, exports `AUTHORITATIVE_USER_GOAL_OPEN`
- order 482: `AUTHORITATIVE_USER_GOAL_CLOSE` (constant), lines 6044-6044, exports `AUTHORITATIVE_USER_GOAL_CLOSE`
- order 483: `AGENT_MSG_LIMIT_TIER0` (constant), lines 6045-6046, exports `AGENT_MSG_LIMIT_TIER0`
- order 484: `AGENT_MSG_LIMIT_TIER1` (constant), lines 6047-6047, exports `AGENT_MSG_LIMIT_TIER1`
- order 485: `AGENT_MSG_LIMIT_TIER2` (constant), lines 6048-6048, exports `AGENT_MSG_LIMIT_TIER2`
- order 486: `AGENT_MSG_LIMIT_TIER3` (constant), lines 6049-6049, exports `AGENT_MSG_LIMIT_TIER3`
- order 487: `AGENT_CTX_LIMIT_TIER0` (constant), lines 6050-6050, exports `AGENT_CTX_LIMIT_TIER0`
- order 488: `AGENT_CTX_LIMIT_TIER1` (constant), lines 6051-6051, exports `AGENT_CTX_LIMIT_TIER1`
- order 489: `AGENT_CTX_LIMIT_TIER2` (constant), lines 6052-6052, exports `AGENT_CTX_LIMIT_TIER2`
- order 490: `AGENT_CTX_LIMIT_TIER3` (constant), lines 6053-6053, exports `AGENT_CTX_LIMIT_TIER3`
- order 491: `MANAGER_CTX_LIMIT_TIER0` (constant), lines 6054-6054, exports `MANAGER_CTX_LIMIT_TIER0`
- order 492: `MANAGER_CTX_LIMIT_TIER1` (constant), lines 6055-6055, exports `MANAGER_CTX_LIMIT_TIER1`
- order 493: `MANAGER_CTX_LIMIT_TIER2` (constant), lines 6056-6056, exports `MANAGER_CTX_LIMIT_TIER2`
- order 494: `MANAGER_CTX_LIMIT_TIER3` (constant), lines 6057-6057, exports `MANAGER_CTX_LIMIT_TIER3`
- order 495: `MAX_CONTEXT_ARCHIVE_SEGMENTS` (constant), lines 6058-6058, exports `MAX_CONTEXT_ARCHIVE_SEGMENTS`
- order 496: `MAX_USER_BUBBLE_LOG` (constant), lines 6059-6060, exports `MAX_USER_BUBBLE_LOG`
- order 497: `MANAGER_INSTRUCTION_MAX_CHARS` (constant), lines 6061-6065, exports `MANAGER_INSTRUCTION_MAX_CHARS`
- order 498: `MANAGER_MOMENTUM_MAX_SKIPS` (constant), lines 6066-6071, exports `MANAGER_MOMENTUM_MAX_SKIPS`
- order 499: `MODEL_OUTPUT_RETRY_TIMES` (constant), lines 6072-6076, exports `MODEL_OUTPUT_RETRY_TIMES`
- order 500: `ARBITER_TRIGGER_MIN_CONTENT_CHARS` (constant), lines 6077-6077, exports `ARBITER_TRIGGER_MIN_CONTENT_CHARS`
- order 501: `ARBITER_VALID_PLANNING_STREAK_LIMIT` (constant), lines 6078-6078, exports `ARBITER_VALID_PLANNING_STREAK_LIMIT`
- order 502: `ARBITER_DEFAULT_TIMEOUT_SECONDS` (constant), lines 6079-6079, exports `ARBITER_DEFAULT_TIMEOUT_SECONDS`
- order 503: `ARBITER_DEFAULT_MAX_TOKENS` (constant), lines 6080-6080, exports `ARBITER_DEFAULT_MAX_TOKENS`
- order 504: `ARBITER_DEFAULT_TEMPERATURE` (constant), lines 6081-6081, exports `ARBITER_DEFAULT_TEMPERATURE`
- order 505: `LIVE_INPUT_DELAY_WRITE_ROUNDS` (constant), lines 6082-6082, exports `LIVE_INPUT_DELAY_WRITE_ROUNDS`
- order 506: `LIVE_INPUT_DELAY_TOOL_ROUNDS` (constant), lines 6083-6083, exports `LIVE_INPUT_DELAY_TOOL_ROUNDS`
- order 507: `LIVE_INPUT_DELAY_NORMAL_ROUNDS` (constant), lines 6084-6084, exports `LIVE_INPUT_DELAY_NORMAL_ROUNDS`
- order 508: `LIVE_INPUT_MAX_INJECTIONS` (constant), lines 6085-6085, exports `LIVE_INPUT_MAX_INJECTIONS`
- order 509: `LIVE_INPUT_REINJECT_INTERVAL` (constant), lines 6086-6086, exports `LIVE_INPUT_REINJECT_INTERVAL`
- order 510: `LIVE_INPUT_WEIGHT_BASE_DELAYED` (constant), lines 6087-6087, exports `LIVE_INPUT_WEIGHT_BASE_DELAYED`
- order 511: `LIVE_INPUT_WEIGHT_BASE_NORMAL` (constant), lines 6088-6088, exports `LIVE_INPUT_WEIGHT_BASE_NORMAL`
- order 512: `LIVE_INPUT_WEIGHT_STEP_DELAYED` (constant), lines 6089-6089, exports `LIVE_INPUT_WEIGHT_STEP_DELAYED`
- order 513: `LIVE_INPUT_WEIGHT_STEP_NORMAL` (constant), lines 6090-6090, exports `LIVE_INPUT_WEIGHT_STEP_NORMAL`
- order 515: `BENIGN_SOCKET_DEBUG_LOG_ENABLED` (constant), lines 6097-6103, exports `BENIGN_SOCKET_DEBUG_LOG_ENABLED`
- order 516: `BENIGN_SOCKET_LOG_INTERVAL_SECONDS` (constant), lines 6104-6104, exports `BENIGN_SOCKET_LOG_INTERVAL_SECONDS`
- order 517: `FINAL_SUMMARY_MIN_CHARS` (constant), lines 6105-6105, exports `FINAL_SUMMARY_MIN_CHARS`
- order 518: `FINAL_SUMMARY_STRICT_MIN_CHARS` (constant), lines 6106-6106, exports `FINAL_SUMMARY_STRICT_MIN_CHARS`
- order 519: `RUNTIME_CONTROL_HINT_PREFIXES` (constant), lines 6107-6129, exports `RUNTIME_CONTROL_HINT_PREFIXES`
- order 520: `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES` (constant), lines 6130-6159, exports `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES`
- order 521: `UI_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6160-6183, exports `UI_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 522: `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6184-6188, exports `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 523: `RETRY_RUNTIME_HINT_PREFIXES` (constant), lines 6189-6203, exports `RETRY_RUNTIME_HINT_PREFIXES`
- order 524: `EXECUTION_MODE_SINGLE` (constant), lines 6204-6204, exports `EXECUTION_MODE_SINGLE`
- order 525: `EXECUTION_MODE_SEQUENTIAL` (constant), lines 6205-6205, exports `EXECUTION_MODE_SEQUENTIAL`
- order 526: `EXECUTION_MODE_SYNC` (constant), lines 6206-6206, exports `EXECUTION_MODE_SYNC`
- order 527: `EXECUTION_MODE_CHOICES` (constant), lines 6207-6211, exports `EXECUTION_MODE_CHOICES`
- order 528: `AGENT_ROLES` (constant), lines 6212-6212, exports `AGENT_ROLES`
- order 529: `AGENT_BUBBLE_ROLES` (constant), lines 6213-6213, exports `AGENT_BUBBLE_ROLES`
- order 530: `AGENT_ROLE_LABELS` (constant), lines 6214-6220, exports `AGENT_ROLE_LABELS`
- order 531: `AGENT_ROLE_BUBBLE_COLORS` (constant), lines 6221-6227, exports `AGENT_ROLE_BUBBLE_COLORS`
- order 532: `BLACKBOARD_STATUSES` (constant), lines 6228-6238, exports `BLACKBOARD_STATUSES`
- order 533: `TASK_COMPLEXITY_LEVELS` (constant), lines 6239-6239, exports `TASK_COMPLEXITY_LEVELS`
- order 534: `TASK_COMPLEXITY_RANKS` (constant), lines 6240-6245, exports `TASK_COMPLEXITY_RANKS`
- order 535: `TASK_PROFILE_TYPES` (constant), lines 6246-6252, exports `TASK_PROFILE_TYPES`
- order 536: `TASK_LEVEL_CHOICES` (constant), lines 6253-6253, exports `TASK_LEVEL_CHOICES`
- order 537: `TASK_SCALE_PREFERENCES` (constant), lines 6254-6254, exports `TASK_SCALE_PREFERENCES`
- order 538: `SEMANTIC_CONFIDENCE_CHOICES` (constant), lines 6255-6255, exports `SEMANTIC_CONFIDENCE_CHOICES`
- order 539: `L2_TODO_POLICY_CHOICES` (constant), lines 6256-6260, exports `L2_TODO_POLICY_CHOICES`
- order 540: `DEFAULT_L2_TODO_POLICY` (constant), lines 6261-6261, exports `DEFAULT_L2_TODO_POLICY`
- order 541: `TASK_LEVEL_POLICIES` (constant), lines 6262-6315, exports `TASK_LEVEL_POLICIES`
- order 542: `MANAGER_ROUTE_TARGETS` (constant), lines 6316-6316, exports `MANAGER_ROUTE_TARGETS`
- order 543: `BLACKBOARD_MAX_LOG_ENTRIES` (constant), lines 6317-6317, exports `BLACKBOARD_MAX_LOG_ENTRIES`
- order 544: `BLACKBOARD_MAX_TEXT` (constant), lines 6318-6318, exports `BLACKBOARD_MAX_TEXT`
- order 545: `BLACKBOARD_MEMORY_SHORT_MAX` (constant), lines 6319-6319, exports `BLACKBOARD_MEMORY_SHORT_MAX`
- order 546: `BLACKBOARD_MEMORY_MID_MAX_STEPS` (constant), lines 6320-6320, exports `BLACKBOARD_MEMORY_MID_MAX_STEPS`
- order 547: `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP` (constant), lines 6321-6321, exports `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP`
- order 548: `BLACKBOARD_MEMORY_LONG_MAX` (constant), lines 6322-6322, exports `BLACKBOARD_MEMORY_LONG_MAX`
- order 549: `BLACKBOARD_MEMORY_INDEX_MAX` (constant), lines 6323-6323, exports `BLACKBOARD_MEMORY_INDEX_MAX`
- order 550: `SKILL_REFRESH_MIN_INTERVAL_SECONDS` (constant), lines 6324-6324, exports `SKILL_REFRESH_MIN_INTERVAL_SECONDS`
- order 555: `SKILL_RECALL_CACHE_TTL_SECONDS` (constant), lines 6335-6335, exports `SKILL_RECALL_CACHE_TTL_SECONDS`
- order 556: `SKILL_RECALL_CACHE_MAX_ENTRIES` (constant), lines 6336-6336, exports `SKILL_RECALL_CACHE_MAX_ENTRIES`
- order 557: `SKILL_RECALL_GENERIC_TOKENS` (constant), lines 6337-6343, exports `SKILL_RECALL_GENERIC_TOKENS`
- order 559: `SKILL_CATALOG_FULL_REFRESH_SECONDS` (constant), lines 6365-6368, exports `SKILL_CATALOG_FULL_REFRESH_SECONDS`
- order 560: `SKILL_PROMPT_MAX_ITEMS` (constant), lines 6369-6369, exports `SKILL_PROMPT_MAX_ITEMS`
- order 561: `SKILL_PROMPT_MAX_CHARS` (constant), lines 6370-6370, exports `SKILL_PROMPT_MAX_CHARS`
- order 562: `SKILL_RUNTIME_CACHE_MAX_ENTRIES` (constant), lines 6371-6371, exports `SKILL_RUNTIME_CACHE_MAX_ENTRIES`
- order 563: `SKILL_RUNTIME_CACHE_MAX_BYTES` (constant), lines 6372-6372, exports `SKILL_RUNTIME_CACHE_MAX_BYTES`
- order 564: `SKILL_AUTOLOAD_SCORE_THRESHOLD` (constant), lines 6373-6376, exports `SKILL_AUTOLOAD_SCORE_THRESHOLD`
- order 565: `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6377-6377, exports `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD`
- order 566: `SKILL_RUNTIME_EVALUATION_TTL_SECONDS` (constant), lines 6378-6378, exports `SKILL_RUNTIME_EVALUATION_TTL_SECONDS`
- order 567: `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS` (constant), lines 6379-6379, exports `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS`
- order 568: `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS` (constant), lines 6380-6385, exports `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS`
- order 569: `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6386-6386, exports `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD`
- order 570: `SKILL_RUNTIME_KEY_TOOL_INTERVAL` (constant), lines 6387-6387, exports `SKILL_RUNTIME_KEY_TOOL_INTERVAL`
- order 571: `SKILL_RUNTIME_EVENTS_MAX` (constant), lines 6388-6388, exports `SKILL_RUNTIME_EVENTS_MAX`
- order 572: `SKILL_METADATA_CAPSULE_MAX_CHARS` (constant), lines 6389-6389, exports `SKILL_METADATA_CAPSULE_MAX_CHARS`
- order 573: `SKILL_DEPENDENCY_MAX_DEPTH` (constant), lines 6390-6390, exports `SKILL_DEPENDENCY_MAX_DEPTH`
- order 574: `AUTO_SKILLS_ROOT_CANDIDATES` (constant), lines 6391-6391, exports `AUTO_SKILLS_ROOT_CANDIDATES`
- order 575: `SKILL_DEFAULT_ATTACHMENT_GLOBS` (constant), lines 6392-6422, exports `SKILL_DEFAULT_ATTACHMENT_GLOBS`
- order 576: `SKILL_INLINE_ATTACHMENT_MAX_FILES` (constant), lines 6423-6423, exports `SKILL_INLINE_ATTACHMENT_MAX_FILES`
- order 577: `SKILL_INLINE_ATTACHMENT_MAX_CHARS` (constant), lines 6424-6424, exports `SKILL_INLINE_ATTACHMENT_MAX_CHARS`
- order 578: `SKILL_RESOURCE_MANIFEST_MAX_ITEMS` (constant), lines 6425-6425, exports `SKILL_RESOURCE_MANIFEST_MAX_ITEMS`
- order 579: `SKILL_BODY_COMPACT_THRESHOLD_CHARS` (constant), lines 6426-6426, exports `SKILL_BODY_COMPACT_THRESHOLD_CHARS`
- order 580: `SKILL_BODY_PREVIEW_CHARS` (constant), lines 6427-6427, exports `SKILL_BODY_PREVIEW_CHARS`
- order 581: `SKILLS_VIRTUAL_PREFIX` (constant), lines 6428-6428, exports `SKILLS_VIRTUAL_PREFIX`
- order 582: `SKILLS_EXTERNAL_MOUNT` (constant), lines 6429-6429, exports `SKILLS_EXTERNAL_MOUNT`
- order 583: `PLAN_MODE_ENABLED_LEVELS` (constant), lines 6430-6430, exports `PLAN_MODE_ENABLED_LEVELS`
- order 584: `PLAN_MODE_FORCED_LEVELS` (constant), lines 6431-6431, exports `PLAN_MODE_FORCED_LEVELS`
- order 585: `PLAN_MODE_USER_CHOICES` (constant), lines 6432-6432, exports `PLAN_MODE_USER_CHOICES`
- order 586: `TASK_PHASES` (constant), lines 6433-6434, exports `TASK_PHASES`
- order 587: `TASK_PHASE_ROUTING` (constant), lines 6435-6442, exports `TASK_PHASE_ROUTING`
- order 588: `COMPLEXITY_KEYWORDS` (constant), lines 6443-6449, exports `COMPLEXITY_KEYWORDS`
- order 589: `USER_COMPLEXITY_SIMPLE_TOKENS` (constant), lines 6450-6454, exports `USER_COMPLEXITY_SIMPLE_TOKENS`
- order 590: `USER_COMPLEXITY_MODERATE_TOKENS` (constant), lines 6455-6459, exports `USER_COMPLEXITY_MODERATE_TOKENS`
- order 591: `USER_COMPLEXITY_COMPLEX_TOKENS` (constant), lines 6460-6464, exports `USER_COMPLEXITY_COMPLEX_TOKENS`
- order 592: `USER_COMPLEXITY_EXPERT_TOKENS` (constant), lines 6465-6469, exports `USER_COMPLEXITY_EXPERT_TOKENS`
- order 593: `PLAN_MODE_EXPLORER_MAX_ROUNDS` (constant), lines 6470-6473, exports `PLAN_MODE_EXPLORER_MAX_ROUNDS`
- order 594: `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS` (constant), lines 6474-6474, exports `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS`
- order 595: `PLAN_MODE_EXPLORER_STALE_ROUNDS` (constant), lines 6475-6475, exports `PLAN_MODE_EXPLORER_STALE_ROUNDS`
- order 596: `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS` (constant), lines 6476-6476, exports `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS`
- order 597: `REVIEWER_DEBUG_MODE_MAX_ROUNDS` (constant), lines 6477-6478, exports `REVIEWER_DEBUG_MODE_MAX_ROUNDS`
- order 598: `REVIEWER_DEBUG_TOOL_ALLOWLIST` (constant), lines 6479-6484, exports `REVIEWER_DEBUG_TOOL_ALLOWLIST`
- order 599: `EXPLORER_STALL_THRESHOLD` (constant), lines 6485-6485, exports `EXPLORER_STALL_THRESHOLD`
- order 600: `DEVELOPER_EDIT_STALL_THRESHOLD` (constant), lines 6486-6486, exports `DEVELOPER_EDIT_STALL_THRESHOLD`
- order 601: `ACCEPTANCE_GATE_STALL_THRESHOLD` (constant), lines 6487-6490, exports `ACCEPTANCE_GATE_STALL_THRESHOLD`
- order 602: `ACCEPTANCE_GATE_HARD_CEILING` (constant), lines 6491-6494, exports `ACCEPTANCE_GATE_HARD_CEILING`
- order 603: `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING` (constant), lines 6495-6495, exports `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING`
- order 604: `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS` (constant), lines 6496-6496, exports `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS`
- order 605: `PLAN_MODE_MAX_OPTIONS` (constant), lines 6497-6497, exports `PLAN_MODE_MAX_OPTIONS`
- order 606: `PLAN_FILE_RELATIVE_PATH` (constant), lines 6498-6498, exports `PLAN_FILE_RELATIVE_PATH`
- order 607: `PLAN_BUBBLE_MAX_CHARS` (constant), lines 6499-6499, exports `PLAN_BUBBLE_MAX_CHARS`
- order 608: `PLAN_NOTICE_BODY_MAX_CHARS` (constant), lines 6500-6500, exports `PLAN_NOTICE_BODY_MAX_CHARS`
- order 609: `PLAN_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6501-6501, exports `PLAN_MESSAGE_EVENT_MAX_CHARS`
- order 610: `PLAN_STEP_FULL_CONTENT_MAX_CHARS` (constant), lines 6502-6502, exports `PLAN_STEP_FULL_CONTENT_MAX_CHARS`
- order 611: `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST` (constant), lines 6503-6510, exports `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST`
- order 612: `FAILURE_LEDGER_MAX_FIXES` (constant), lines 6511-6511, exports `FAILURE_LEDGER_MAX_FIXES`
- order 613: `FAILURE_LEDGER_MAX_COMPILE_ERRORS` (constant), lines 6512-6512, exports `FAILURE_LEDGER_MAX_COMPILE_ERRORS`
- order 614: `FAILURE_LEDGER_MAX_DELEGATIONS` (constant), lines 6513-6513, exports `FAILURE_LEDGER_MAX_DELEGATIONS`
- order 615: `FAILURE_LEDGER_MAX_STALLS` (constant), lines 6514-6514, exports `FAILURE_LEDGER_MAX_STALLS`
- order 616: `FAILURE_LEDGER_MAX_TOOL_FPS` (constant), lines 6515-6515, exports `FAILURE_LEDGER_MAX_TOOL_FPS`
- order 617: `FAILURE_LEDGER_MAX_ERRORS` (constant), lines 6516-6516, exports `FAILURE_LEDGER_MAX_ERRORS`
- order 618: `ERROR_CATEGORY_DEFS` (constant), lines 6517-6556, exports `ERROR_CATEGORY_DEFS`
- order 619: `CHECKPOINT_MAX_COUNT` (constant), lines 6557-6557, exports `CHECKPOINT_MAX_COUNT`
- order 620: `CHECKPOINT_INTERVAL_ROUNDS` (constant), lines 6558-6558, exports `CHECKPOINT_INTERVAL_ROUNDS`
- order 621: `PERSISTED_ROUTES_MAX` (constant), lines 6559-6559, exports `PERSISTED_ROUTES_MAX`
- order 622: `HTML_FRONTEND_REQUEST_KEYWORDS` (constant), lines 6560-6599, exports `HTML_FRONTEND_REQUEST_KEYWORDS`
- order 623: `DEEP_RESEARCH_REQUEST_KEYWORDS` (constant), lines 6600-6622, exports `DEEP_RESEARCH_REQUEST_KEYWORDS`
- order 624: `DEEP_RESEARCH_RETRIEVAL_KEYWORDS` (constant), lines 6623-6642, exports `DEEP_RESEARCH_RETRIEVAL_KEYWORDS`
- order 625: `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS` (constant), lines 6643-6660, exports `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS`
- order 626: `DANGEROUS_PATTERNS` (constant), lines 6661-6662, exports `DANGEROUS_PATTERNS`
- order 627: `VALID_MSG_TYPES` (constant), lines 6663-6669, exports `VALID_MSG_TYPES`
- order 628: `SUPPORTED_UI_LANGUAGES` (constant), lines 6670-6676, exports `SUPPORTED_UI_LANGUAGES`
- order 629: `UI_LANGUAGE_LABELS` (constant), lines 6677-6677, exports `UI_LANGUAGE_LABELS`
- order 630: `DEFAULT_UI_LANGUAGE` (constant), lines 6678-6680, exports `DEFAULT_UI_LANGUAGE`
- order 631: `LEGACY_DEFAULT_UI_LANGUAGE` (constant), lines 6681-6681, exports `LEGACY_DEFAULT_UI_LANGUAGE`
- order 632: `UI_LANGUAGE_AUTO` (constant), lines 6682-6682, exports `UI_LANGUAGE_AUTO`
- order 633: `SYSTEM_LANGUAGE_FILENAME` (constant), lines 6683-6683, exports `SYSTEM_LANGUAGE_FILENAME`
- order 634: `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED` (constant), lines 6684-6686, exports `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED`
- order 635: `AGENT_LANGUAGE_PREFERENCES` (constant), lines 6687-6728, exports `AGENT_LANGUAGE_PREFERENCES`
- order 636: `UI_STYLE_CHOICES` (constant), lines 6729-6729, exports `UI_STYLE_CHOICES`
- order 637: `UI_STYLE_LABELS` (constant), lines 6730-6730, exports `UI_STYLE_LABELS`
- order 638: `DEFAULT_UI_STYLE` (constant), lines 6731-6731, exports `DEFAULT_UI_STYLE`
- order 639: `DEFAULT_WEB_UI_DIR` (constant), lines 6732-6732, exports `DEFAULT_WEB_UI_DIR`
- order 640: `DEFAULT_WEB_UI_CONFIG` (constant), lines 6733-6733, exports `DEFAULT_WEB_UI_CONFIG`
- order 641: `WEB_UI_REQUIRED_FILES` (constant), lines 6734-6741, exports `WEB_UI_REQUIRED_FILES`
- order 642: `WEB_UI_IDE_FILES` (constant), lines 6742-6744, exports `WEB_UI_IDE_FILES`
- order 643: `WEB_UI_OPTIONAL_FILES` (constant), lines 6745-6745, exports `WEB_UI_OPTIONAL_FILES`
- order 644: `WEB_UI_SHELL_VERSION` (constant), lines 6746-6746, exports `WEB_UI_SHELL_VERSION`
- order 645: `WEB_UI_EXPORT_FORMAT_VERSION` (constant), lines 6747-6747, exports `WEB_UI_EXPORT_FORMAT_VERSION`
- order 646: `WEB_UI_EXPORT_MANIFEST` (constant), lines 6748-6748, exports `WEB_UI_EXPORT_MANIFEST`
- order 647: `WEB_UI_EXPORT_BACKUP_DIR` (constant), lines 6749-6749, exports `WEB_UI_EXPORT_BACKUP_DIR`
- order 648: `WEB_UI_APPLICATION_CONTRACT_VERSION` (constant), lines 6750-6750, exports `WEB_UI_APPLICATION_CONTRACT_VERSION`
- order 649: `WEB_UI_APPLICATION_FEATURE_MARKERS` (constant), lines 6751-6770, exports `WEB_UI_APPLICATION_FEATURE_MARKERS`
- order 650: `IMAGE_EXTS` (constant), lines 6771-6785, exports `IMAGE_EXTS`
- order 651: `IMAGE_FORMATS_NEED_CONVERSION` (constant), lines 6786-6786, exports `IMAGE_FORMATS_NEED_CONVERSION`
- order 652: `IMAGE_SAFE_FORMATS` (constant), lines 6787-6787, exports `IMAGE_SAFE_FORMATS`
- order 653: `AUDIO_EXTS` (constant), lines 6788-6798, exports `AUDIO_EXTS`
- order 654: `VIDEO_EXTS` (constant), lines 6799-6809, exports `VIDEO_EXTS`
- order 655: `CODE_PREVIEW_STAGE_MAX_BYTES` (constant), lines 6810-6810, exports `CODE_PREVIEW_STAGE_MAX_BYTES`
- order 656: `CODE_PREVIEW_STAGE_MAX_ROWS` (constant), lines 6811-6811, exports `CODE_PREVIEW_STAGE_MAX_ROWS`
- order 657: `CODE_PREVIEW_STAGE_MAX_PER_FILE` (constant), lines 6812-6812, exports `CODE_PREVIEW_STAGE_MAX_PER_FILE`
- order 658: `CODE_PREVIEW_STAGE_MAX_TOTAL` (constant), lines 6813-6813, exports `CODE_PREVIEW_STAGE_MAX_TOTAL`
- order 659: `CODE_PREVIEW_DIFF_CONTEXT_LINES` (constant), lines 6814-6814, exports `CODE_PREVIEW_DIFF_CONTEXT_LINES`
- order 660: `CODE_PREVIEW_DIFF_MERGE_GAP` (constant), lines 6815-6815, exports `CODE_PREVIEW_DIFF_MERGE_GAP`
- order 661: `PREVIEW_DOWNLOAD_MAX_FILES` (constant), lines 6816-6816, exports `PREVIEW_DOWNLOAD_MAX_FILES`
- order 662: `PREVIEW_DOWNLOAD_MAX_BYTES` (constant), lines 6817-6817, exports `PREVIEW_DOWNLOAD_MAX_BYTES`
- order 663: `FILES_TREE_DEFAULT_MAX_NODES` (constant), lines 6818-6818, exports `FILES_TREE_DEFAULT_MAX_NODES`
- order 664: `FILES_TREE_DEFAULT_MAX_DEPTH` (constant), lines 6819-6819, exports `FILES_TREE_DEFAULT_MAX_DEPTH`
- order 665: `FILES_TREE_SKIP_DIRS` (constant), lines 6820-6828, exports `FILES_TREE_SKIP_DIRS`
- order 666: `FILES_TREE_SKIP_REL_DIRS` (constant), lines 6829-6831, exports `FILES_TREE_SKIP_REL_DIRS`
- order 667: `IDE_FILE_MAX_BYTES` (constant), lines 6832-6832, exports `IDE_FILE_MAX_BYTES`
- order 668: `IDE_UPLOAD_MAX_BYTES` (constant), lines 6833-6833, exports `IDE_UPLOAD_MAX_BYTES`
- order 669: `IDE_UPLOAD_TOTAL_MAX_BYTES` (constant), lines 6834-6834, exports `IDE_UPLOAD_TOTAL_MAX_BYTES`
- order 670: `IDE_UPLOAD_MAX_ITEMS` (constant), lines 6835-6835, exports `IDE_UPLOAD_MAX_ITEMS`
- order 671: `IDE_UPLOAD_CHUNK_MAX_BYTES` (constant), lines 6836-6836, exports `IDE_UPLOAD_CHUNK_MAX_BYTES`
- order 672: `IDE_UPLOAD_STREAM_MAX_BYTES` (constant), lines 6837-6837, exports `IDE_UPLOAD_STREAM_MAX_BYTES`
- order 673: `IDE_TEXT_PREVIEW_MAX_BYTES` (constant), lines 6838-6838, exports `IDE_TEXT_PREVIEW_MAX_BYTES`
- order 674: `IDE_MARKDOWN_PREVIEW_MAX_LINES` (constant), lines 6839-6839, exports `IDE_MARKDOWN_PREVIEW_MAX_LINES`
- order 675: `IDE_IMAGE_PREVIEW_MAX_EDGE` (constant), lines 6840-6840, exports `IDE_IMAGE_PREVIEW_MAX_EDGE`
- order 676: `IDE_IMAGE_PREVIEW_MAX_PIXELS` (constant), lines 6841-6841, exports `IDE_IMAGE_PREVIEW_MAX_PIXELS`
- order 677: `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS` (constant), lines 6842-6842, exports `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS`
- order 678: `IDE_VECTOR_PREVIEW_MAX_BYTES` (constant), lines 6843-6843, exports `IDE_VECTOR_PREVIEW_MAX_BYTES`
- order 679: `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES` (constant), lines 6844-6844, exports `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES`
- order 680: `IDE_TABLE_PREVIEW_CELL_MAX_CHARS` (constant), lines 6845-6845, exports `IDE_TABLE_PREVIEW_CELL_MAX_CHARS`
- order 681: `IDE_TABLE_PREVIEW_TOTAL_CHARS` (constant), lines 6846-6846, exports `IDE_TABLE_PREVIEW_TOTAL_CHARS`
- order 682: `IDE_OFFICE_PREVIEW_MAX_ENTRIES` (constant), lines 6847-6847, exports `IDE_OFFICE_PREVIEW_MAX_ENTRIES`
- order 683: `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES` (constant), lines 6848-6848, exports `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES`
- order 684: `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES` (constant), lines 6849-6849, exports `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES`
- order 685: `IDE_COMMAND_TIMEOUT_DEFAULT` (constant), lines 6850-6850, exports `IDE_COMMAND_TIMEOUT_DEFAULT`
- order 686: `IDE_TREE_DEFAULT_MAX_NODES` (constant), lines 6851-6851, exports `IDE_TREE_DEFAULT_MAX_NODES`
- order 687: `IDE_TREE_MAX_NODES` (constant), lines 6852-6852, exports `IDE_TREE_MAX_NODES`
- order 688: `IDE_SEARCH_MAX_RESULTS` (constant), lines 6853-6853, exports `IDE_SEARCH_MAX_RESULTS`
- order 689: `IDE_SEARCH_MAX_FILE_BYTES` (constant), lines 6854-6854, exports `IDE_SEARCH_MAX_FILE_BYTES`
- order 690: `IDE_TERMINAL_SCROLLBACK_BYTES` (constant), lines 6855-6855, exports `IDE_TERMINAL_SCROLLBACK_BYTES`
- order 691: `IDE_TERMINAL_IDLE_SECONDS` (constant), lines 6856-6856, exports `IDE_TERMINAL_IDLE_SECONDS`
- order 692: `IDE_DEBUG_ADAPTER_START_ATTEMPTS` (constant), lines 6857-6857, exports `IDE_DEBUG_ADAPTER_START_ATTEMPTS`
- order 693: `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS` (constant), lines 6858-6858, exports `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS`
- order 694: `IDE_VSIX_MAX_BYTES` (constant), lines 6859-6859, exports `IDE_VSIX_MAX_BYTES`
- order 695: `IDE_VSIX_MAX_EXPANDED_BYTES` (constant), lines 6860-6860, exports `IDE_VSIX_MAX_EXPANDED_BYTES`
- order 696: `IDE_VSIX_MAX_FILES` (constant), lines 6861-6861, exports `IDE_VSIX_MAX_FILES`
- order 697: `IDE_VSIX_MAX_FILE_BYTES` (constant), lines 6862-6862, exports `IDE_VSIX_MAX_FILE_BYTES`
- order 698: `IDE_TREE_SKIP_DIRS` (constant), lines 6863-6871, exports `IDE_TREE_SKIP_DIRS`
- order 699: `RENDER_FRAME_MAX_B64_CHARS` (constant), lines 6872-6872, exports `RENDER_FRAME_MAX_B64_CHARS`
- order 700: `RENDER_FRAME_MAX_POINTS` (constant), lines 6873-6873, exports `RENDER_FRAME_MAX_POINTS`
- order 701: `RENDER_FRAME_MAX_LINES` (constant), lines 6874-6874, exports `RENDER_FRAME_MAX_LINES`
- order 702: `RENDER_FRAME_MAX_LINE_POINTS` (constant), lines 6875-6875, exports `RENDER_FRAME_MAX_LINE_POINTS`
- order 703: `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS` (constant), lines 6876-6876, exports `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS`
- order 704: `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD` (constant), lines 6877-6877, exports `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD`
- order 705: `ASSISTANT_TEXT_PERSIST_MAX_CHARS` (constant), lines 6878-6878, exports `ASSISTANT_TEXT_PERSIST_MAX_CHARS`
- order 706: `ASSISTANT_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6879-6879, exports `ASSISTANT_MESSAGE_EVENT_MAX_CHARS`
- order 707: `CODE_PREVIEW_EXTS` (constant), lines 6880-7007, exports `CODE_PREVIEW_EXTS`
- order 708: `CODE_PREVIEW_FILENAMES` (constant), lines 7008-7059, exports `CODE_PREVIEW_FILENAMES`
- order 709: `MEDIA_CAPABILITY_KEYS` (constant), lines 7060-7067, exports `MEDIA_CAPABILITY_KEYS`
- order 713: `OFFLINE_JS_LIB_CATALOG` (constant), lines 7100-7426, exports `OFFLINE_JS_LIB_CATALOG`
- order 714: `OFFLINE_JS_ASSET_LOCK` (constant), lines 7427-7427, exports `OFFLINE_JS_ASSET_LOCK`
- order 715: `OFFLINE_JS_LIB_INDEX_FILE` (constant), lines 7428-7428, exports `OFFLINE_JS_LIB_INDEX_FILE`
- order 716: `OFFLINE_JS_LIB_README_FILE` (constant), lines 7429-7429, exports `OFFLINE_JS_LIB_README_FILE`
- order 734: `BACKEND_I18N` (constant), lines 7749-7820, exports `BACKEND_I18N`
- order 735: `_call_backend_i18n_en_update_7822` (expression), lines 7821-7922, exports —
- order 736: `_call_backend_i18n_zh_cn_update_7923` (expression), lines 7923-8023, exports —
- order 737: `_call_backend_i18n_zh_tw_update_8024` (expression), lines 8024-8124, exports —
- order 738: `_call_backend_i18n_ja_update_8125` (expression), lines 8125-8225, exports —
- order 992: `MODEL_RUNTIME_SETTING_KEYS` (constant), lines 15367-15372, exports `MODEL_RUNTIME_SETTING_KEYS`
- order 1013: `LIQUID_KERNEL_STARTUP_POLICIES` (constant), lines 17082-17084, exports `LIQUID_KERNEL_STARTUP_POLICIES`
- order 1014: `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME` (constant), lines 17085-17085, exports `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME`
- order 1046: `TABULAR_PREVIEW_EXTS` (constant), lines 19052-19054, exports `TABULAR_PREVIEW_EXTS`
- order 1047: `EXCEL_PREVIEW_EXTS` (constant), lines 19055-19055, exports `EXCEL_PREVIEW_EXTS`
- order 1048: `PRESENTATION_PREVIEW_EXTS` (constant), lines 19056-19056, exports `PRESENTATION_PREVIEW_EXTS`
- order 1049: `DOCUMENT_PREVIEW_EXTS` (constant), lines 19057-19057, exports `DOCUMENT_PREVIEW_EXTS`
- order 1130: `SESSION_LLM_PRIORITY_RANKS` (constant), lines 28570-28574, exports `SESSION_LLM_PRIORITY_RANKS`
- order 1136: `TODO_REVISION_FALLBACK_MAX_ROWS` (constant), lines 28584-28586, exports `TODO_REVISION_FALLBACK_MAX_ROWS`
- order 1151: `BASH_OPERATION_CODES` (constant), lines 31892-31914, exports `BASH_OPERATION_CODES`
- order 1152: `BASH_OBSERVATION_OPERATION_CODES` (constant), lines 31915-31926, exports `BASH_OBSERVATION_OPERATION_CODES`
- order 1153: `BASH_OPERATION_ALIASES` (constant), lines 31927-31953, exports `BASH_OPERATION_ALIASES`
- order 1287: `STUDIO_DEVICE_COOKIE` (constant), lines 126004-126021, exports `STUDIO_DEVICE_COOKIE`
- order 1288: `STUDIO_SESSION_COOKIE` (constant), lines 126022-126022, exports `STUDIO_SESSION_COOKIE`
- order 1289: `STUDIO_DEVICE_TTL` (constant), lines 126023-126023, exports `STUDIO_DEVICE_TTL`
- order 1290: `STUDIO_SESSION_TTL` (constant), lines 126024-126024, exports `STUDIO_SESSION_TTL`
- order 1291: `STUDIO_MAX_FILE_BYTES` (constant), lines 126025-126025, exports `STUDIO_MAX_FILE_BYTES`
- order 1292: `STUDIO_MAX_PROJECT_BYTES` (constant), lines 126026-126026, exports `STUDIO_MAX_PROJECT_BYTES`
- order 1293: `STUDIO_MAX_FILES` (constant), lines 126027-126027, exports `STUDIO_MAX_FILES`
- order 1294: `STUDIO_MAX_JOB_SECONDS` (constant), lines 126028-126028, exports `STUDIO_MAX_JOB_SECONDS`
- order 1300: `STUDIO_INDEX_HTML` (constant), lines 127927-127929, exports `STUDIO_INDEX_HTML`
- order 1301: `STUDIO_CSS` (constant), lines 127930-127930, exports `STUDIO_CSS`
- order 1302: `STUDIO_JS` (constant), lines 127931-127931, exports `STUDIO_JS`

### `config/paths.py`

- order 128: `SCRIPT_DIR` (constant), lines 4914-4914, exports `SCRIPT_DIR`
- order 153: `_resolve_default_agent_workdir` (function), lines 5008-5017, exports `_resolve_default_agent_workdir`
- order 154: `_is_installed_python_runtime` (function), lines 5018-5021, exports `_is_installed_python_runtime`
- order 155: `_runtime_storage_mode` (function), lines 5022-5028, exports `_runtime_storage_mode`
- order 156: `_runtime_tree_has_content` (function), lines 5029-5034, exports `_runtime_tree_has_content`
- order 157: `_copy_runtime_tree_with_crypto_migration` (function), lines 5035-5105, exports `_copy_runtime_tree_with_crypto_migration`
- order 158: `_merge_legacy_codes_root` (function), lines 5106-5171, exports `_merge_legacy_codes_root`
- order 159: `_migrate_legacy_runtime_roots` (function), lines 5172-5262, exports `_migrate_legacy_runtime_roots`
- order 160: `WORKDIR` (constant), lines 5263-5264, exports `WORKDIR`
- order 161: `CODES_ROOT` (constant), lines 5265-5265, exports `CODES_ROOT`
- order 162: `LLM_CONFIG_PATH` (constant), lines 5266-5266, exports `LLM_CONFIG_PATH`
- order 827: `detect_repo_root` (function), lines 9852-9866, exports `detect_repo_root`
- order 828: `REPO_ROOT` (constant), lines 9867-9868, exports `REPO_ROOT`

### `config/settings.py`

- order 720: `normalize_ui_language` (function), lines 7511-7535, exports `normalize_ui_language`
- order 721: `ui_language_from_locale_tag` (function), lines 7536-7563, exports `ui_language_from_locale_tag`
- order 722: `_locale_tags_from_env` (function), lines 7564-7576, exports `_locale_tags_from_env`
- order 723: `_locale_tags_from_files` (function), lines 7577-7592, exports `_locale_tags_from_files`
- order 724: `_locale_tags_from_macos` (function), lines 7593-7603, exports `_locale_tags_from_macos`
- order 725: `_locale_tags_from_windows` (function), lines 7604-7619, exports `_locale_tags_from_windows`
- order 726: `_SYSTEM_UI_LANGUAGE_CACHE` (assignment), lines 7620-7622, exports `_SYSTEM_UI_LANGUAGE_CACHE`
- order 727: `detect_system_ui_language` (function), lines 7623-7649, exports `detect_system_ui_language`
- order 728: `normalize_ui_style` (function), lines 7650-7669, exports `normalize_ui_style`
- order 729: `supported_ui_languages_payload` (function), lines 7670-7673, exports `supported_ui_languages_payload`
- order 731: `agent_language_preference_payload` (function), lines 7686-7695, exports `agent_language_preference_payload`
- order 732: `normalize_execution_mode` (function), lines 7696-7717, exports `normalize_execution_mode`
- order 733: `model_language_instruction` (function), lines 7718-7748, exports `model_language_instruction`
- order 739: `backend_i18n_text` (function), lines 8226-8238, exports `backend_i18n_text`
- order 740: `backend_role_label` (function), lines 8239-8245, exports `backend_role_label`
- order 741: `_detect_os_shell_instruction` (function), lines 8246-8287, exports `_detect_os_shell_instruction`
- order 742: `resolve_web_ui_dir_path` (function), lines 8288-8296, exports `resolve_web_ui_dir_path`
- order 743: `resolve_optional_file_path` (function), lines 8297-8306, exports `resolve_optional_file_path`
- order 744: `resolve_skills_root_path` (function), lines 8307-8316, exports `resolve_skills_root_path`
- order 745: `_count_skill_markdown_files` (function), lines 8317-8330, exports `_count_skill_markdown_files`
- order 746: `select_preferred_skills_root` (function), lines 8331-8367, exports `select_preferred_skills_root`
- order 747: `load_web_ui_config_file` (function), lines 8368-8384, exports `load_web_ui_config_file`
- order 748: `extract_show_upload_list_setting` (function), lines 8385-8401, exports `extract_show_upload_list_setting`
- order 749: `extract_ui_style_setting` (function), lines 8402-8418, exports `extract_ui_style_setting`
- order 750: `extract_js_lib_download_setting` (function), lines 8419-8440, exports `extract_js_lib_download_setting`
- order 751: `extract_daily_session_limit_setting` (function), lines 8441-8486, exports `extract_daily_session_limit_setting`
- order 752: `extract_shell_command_timeout_setting` (function), lines 8487-8535, exports `extract_shell_command_timeout_setting`
- order 753: `normalize_shell_timeout_mode` (function), lines 8536-8553, exports `normalize_shell_timeout_mode`
- order 754: `extract_shell_timeout_mode_setting` (function), lines 8554-8566, exports `extract_shell_timeout_mode_setting`
- order 755: `extract_shell_async_handoff_setting` (function), lines 8567-8594, exports `extract_shell_async_handoff_setting`
- order 756: `extract_context_token_limit_setting` (function), lines 8595-8629, exports `extract_context_token_limit_setting`
- order 757: `normalize_auto_task_level_ceiling` (function), lines 8630-8651, exports `normalize_auto_task_level_ceiling`
- order 758: `normalize_l2_todo_policy` (function), lines 8652-8687, exports `normalize_l2_todo_policy`
- order 759: `extract_l2_todo_policy_setting` (function), lines 8688-8730, exports `extract_l2_todo_policy_setting`
- order 760: `extract_auto_task_level_ceiling_setting` (function), lines 8731-8760, exports `extract_auto_task_level_ceiling_setting`
- order 761: `normalize_session_llm_concurrency` (function), lines 8761-8782, exports `normalize_session_llm_concurrency`
- order 762: `extract_session_llm_concurrency_setting` (function), lines 8783-8804, exports `extract_session_llm_concurrency_setting`
- order 763: `normalize_read_context_policy` (function), lines 8805-8825, exports `normalize_read_context_policy`
- order 764: `normalize_tool_memory_policy` (function), lines 8826-8829, exports `normalize_tool_memory_policy`
- order 765: `extract_read_context_policy_setting` (function), lines 8830-8853, exports `extract_read_context_policy_setting`
- order 766: `extract_tool_memory_policy_setting` (function), lines 8854-8877, exports `extract_tool_memory_policy_setting`
- order 768: `default_multimodal_capabilities` (function), lines 8884-8894, exports `default_multimodal_capabilities`
- order 769: `_to_bool_like` (function), lines 8895-8907, exports `_to_bool_like`
- order 770: `extract_web_search_enabled_setting` (function), lines 8908-8920, exports `extract_web_search_enabled_setting`
- order 771: `_single_no_plan_todo_setting_sections` (function), lines 8921-8947, exports `_single_no_plan_todo_setting_sections`
- order 772: `_single_no_plan_todo_setting_present` (function), lines 8948-8973, exports `_single_no_plan_todo_setting_present`
- order 773: `extract_single_no_plan_todo_settings` (function), lines 8974-9020, exports `extract_single_no_plan_todo_settings`
- order 774: `normalize_user_memory_mode` (function), lines 9021-9051, exports `normalize_user_memory_mode`
- order 775: `user_memory_enabled_from_mode` (function), lines 9052-9055, exports `user_memory_enabled_from_mode`
- order 776: `extract_user_memory_mode_setting` (function), lines 9056-9095, exports `extract_user_memory_mode_setting`
- order 777: `set_web_search_enabled_on_runtime` (function), lines 9096-9111, exports `set_web_search_enabled_on_runtime`
- order 778: `infer_model_multimodal_capabilities` (function), lines 9112-9158, exports `infer_model_multimodal_capabilities`
- order 779: `parse_capability_overrides` (function), lines 9159-9198, exports `parse_capability_overrides`
- order 780: `merge_multimodal_capabilities` (function), lines 9199-9208, exports `merge_multimodal_capabilities`
- order 781: `parse_media_endpoints` (function), lines 9209-9225, exports `parse_media_endpoints`
- order 806: `extract_runtime_region_hint_setting` (function), lines 9538-9564, exports `extract_runtime_region_hint_setting`
- order 807: `extract_runtime_timezone_hint_setting` (function), lines 9565-9582, exports `extract_runtime_timezone_hint_setting`
- order 808: `runtime_environment_context_snapshot` (function), lines 9583-9632, exports `runtime_environment_context_snapshot`
- order 809: `runtime_environment_context_block` (function), lines 9633-9662, exports `runtime_environment_context_block`
- order 906: `extract_ollama_model_capabilities` (function), lines 13728-13750, exports `extract_ollama_model_capabilities`
- order 935: `infer_user_complexity_value` (function), lines 14322-14339, exports `infer_user_complexity_value`
- order 936: `normalize_task_complexity` (function), lines 14340-14369, exports `normalize_task_complexity`
- order 937: `task_complexity_rank` (function), lines 14370-14372, exports `task_complexity_rank`
- order 938: `task_complexity_at_least` (function), lines 14373-14375, exports `task_complexity_at_least`
- order 939: `max_task_complexity` (function), lines 14376-14386, exports `max_task_complexity`
- order 993: `merge_probed_models_into_profile` (function), lines 15373-15418, exports `merge_probed_models_into_profile`
- order 994: `probe_and_merge_model_profiles` (function), lines 15419-15476, exports `probe_and_merge_model_profiles`
- order 995: `normalize_model_runtime_settings` (function), lines 15477-15502, exports `normalize_model_runtime_settings`
- order 996: `apply_model_runtime_settings` (function), lines 15503-15518, exports `apply_model_runtime_settings`
- order 997: `model_runtime_settings_for` (function), lines 15519-15529, exports `model_runtime_settings_for`
- order 998: `apply_model_option_runtime_fields` (function), lines 15530-15551, exports `apply_model_option_runtime_fields`
- order 1001: `load_llm_config_from_source` (function), lines 15584-15619, exports `load_llm_config_from_source`
- order 1002: `parse_llm_config_profiles` (function), lines 15620-16485, exports `parse_llm_config_profiles`
- order 1003: `looks_like_llm_config` (function), lines 16486-16575, exports `looks_like_llm_config`
- order 1007: `parse_front_matter` (function), lines 16771-16999, exports `parse_front_matter`
- order 1015: `normalize_liquid_kernel_startup_policy` (function), lines 17086-17090, exports `normalize_liquid_kernel_startup_policy`
- order 1044: `normalize_upload_rel_path` (function), lines 19006-19040, exports `normalize_upload_rel_path`
- order 1154: `normalize_bash_operation` (function), lines 31954-31971, exports `normalize_bash_operation`

### `ide/assets.py`

- order 1279: `IDE_INDEX_HTML` (constant), lines 124846-125001, exports `IDE_INDEX_HTML`
- order 1280: `IDE_CSS` (constant), lines 125002-125043, exports `IDE_CSS`
- order 1281: `IDE_JS` (constant), lines 125044-125237, exports `IDE_JS`
- order 1282: `IDE_CSS` (constant), lines 125238-125259, exports `IDE_CSS`
- order 1283: `IDE_JS` (constant), lines 125260-125523, exports `IDE_JS`
- order 1284: `IDE_JS` (constant), lines 125524-125652, exports `IDE_JS`
- order 1285: `IDE_JS` (constant), lines 125653-125876, exports `IDE_JS`
- order 1286: `IDE_JS` (constant), lines 125877-126003, exports `IDE_JS`

### `ide/auth.py`

- order 1021: `IDEAuthError` (class), lines 17427-17434, exports `IDEAuthError`
- order 1022: `IDEAuthStore` (class), lines 17435-18158, exports `IDEAuthStore`

### `ide/errors.py`

- order 1023: `IDECapabilityError` (class), lines 18159-18165, exports `IDECapabilityError`
- order 1024: `IDEFileConflict` (class), lines 18166-18173, exports `IDEFileConflict`

### `ide/events.py`

- order 862: `ide_public_operation_data` (function), lines 10751-10802, exports `ide_public_operation_data`

### `ide/handler.py`

- order 1319: `IdeHandler` (class), lines 144377-146033, exports `IdeHandler`

### `ide/preview.py`

- order 1043: `normalize_rel_preview_path` (function), lines 18992-19005, exports `normalize_rel_preview_path`
- order 1045: `is_code_preview_candidate` (function), lines 19041-19051, exports `is_code_preview_candidate`
- order 1050: `preview_kind_for_path` (function), lines 19058-19087, exports `preview_kind_for_path`
- order 1051: `normalize_markdown_preview_text` (function), lines 19088-19121, exports `normalize_markdown_preview_text`
- order 1052: `_preview_markdown_value_html` (function), lines 19122-19142, exports `_preview_markdown_value_html`
- order 1053: `_preview_markdown_frontmatter_html` (function), lines 19143-19158, exports `_preview_markdown_frontmatter_html`
- order 1054: `_preview_markdown_task_lists` (function), lines 19159-19172, exports `_preview_markdown_task_lists`
- order 1055: `_preview_markdown_fallback_inline` (function), lines 19173-19214, exports `_preview_markdown_fallback_inline`
- order 1056: `_preview_markdown_fallback_html` (function), lines 19215-19311, exports `_preview_markdown_fallback_html`
- order 1059: `workspace_file_revision_map` (function), lines 19352-19376, exports `workspace_file_revision_map`
- order 1060: `workspace_revision_delta` (function), lines 19377-19383, exports `workspace_revision_delta`
- order 1061: `build_code_preview_rows` (function), lines 19384-19432, exports `build_code_preview_rows`

### `ide/sandbox.py`

- order 814: `_windows_subprocess_encodings` (function), lines 9690-9707, exports `_windows_subprocess_encodings`
- order 1169: `_IDE_SANDBOX_BACKEND_CACHE` (assignment), lines 32769-32777, exports `_IDE_SANDBOX_BACKEND_CACHE`
- order 1170: `_IDE_SANDBOX_BACKEND_LOCK` (assignment), lines 32778-32778, exports `_IDE_SANDBOX_BACKEND_LOCK`
- order 1171: `WINDOWS_JOB_SANDBOX_MARKER` (constant), lines 32779-32779, exports `WINDOWS_JOB_SANDBOX_MARKER`
- order 1172: `_WINDOWS_LOW_INTEGRITY_ROOTS` (assignment), lines 32780-32780, exports `_WINDOWS_LOW_INTEGRITY_ROOTS`
- order 1173: `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS` (assignment), lines 32781-32781, exports `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS`
- order 1174: `_WINDOWS_LOW_INTEGRITY_LOCK` (assignment), lines 32782-32782, exports `_WINDOWS_LOW_INTEGRITY_LOCK`
- order 1175: `_is_windows_job_sandbox_prefix` (function), lines 32783-32789, exports `_is_windows_job_sandbox_prefix`
- order 1176: `_windows_builtin_sandbox_probe` (function), lines 32790-32813, exports `_windows_builtin_sandbox_probe`
- order 1177: `_windows_last_error` (function), lines 32814-32821, exports `_windows_last_error`
- order 1178: `_windows_set_integrity_label` (function), lines 32822-32875, exports `_windows_set_integrity_label`
- order 1179: `_windows_set_low_integrity_label` (function), lines 32876-32878, exports `_windows_set_low_integrity_label`
- order 1180: `_windows_protect_application_snapshot` (function), lines 32879-32902, exports `_windows_protect_application_snapshot`
- order 1181: `_windows_prepare_low_integrity_workspace` (function), lines 32903-32940, exports `_windows_prepare_low_integrity_workspace`
- order 1182: `_windows_job_memory_limit` (function), lines 32941-32948, exports `_windows_job_memory_limit`
- order 1183: `_windows_lower_process_integrity` (function), lines 32949-32996, exports `_windows_lower_process_integrity`
- order 1184: `_windows_attach_sandbox_job` (function), lines 32997-33089, exports `_windows_attach_sandbox_job`
- order 1185: `_windows_close_sandbox_job` (function), lines 33090-33106, exports `_windows_close_sandbox_job`
- order 1186: `_popen_windows_sandboxed` (function), lines 33107-33138, exports `_popen_windows_sandboxed`
- order 1187: `_run_windows_sandboxed_command` (function), lines 33139-33192, exports `_run_windows_sandboxed_command`
- order 1188: `_detect_ide_sandbox_backend` (function), lines 33193-33300, exports `_detect_ide_sandbox_backend`

### `ide/toolchains.py`

- order 551: `IDE_TOOLCHAIN_CACHE_TTL_SECONDS` (constant), lines 6325-6331, exports `IDE_TOOLCHAIN_CACHE_TTL_SECONDS`
- order 552: `_IDE_TOOLCHAIN_CACHE_LOCK` (assignment), lines 6332-6332, exports `_IDE_TOOLCHAIN_CACHE_LOCK`
- order 553: `_IDE_TOOLCHAIN_CACHE` (assignment), lines 6333-6333, exports `_IDE_TOOLCHAIN_CACHE`
- order 554: `_IDE_TOOLCHAIN_REFRESHING` (assignment), lines 6334-6334, exports `_IDE_TOOLCHAIN_REFRESHING`
- order 1306: `_ide_toolchain_cache_key` (function), lines 127936-127946, exports `_ide_toolchain_cache_key`
- order 1307: `_probe_ide_toolchains` (function), lines 127947-127990, exports `_probe_ide_toolchains`
- order 1308: `_refresh_ide_toolchains_in_background` (function), lines 127991-128000, exports `_refresh_ide_toolchains_in_background`

### `llm/client.py`

- order 1129: `OllamaError` (class), lines 28528-28569, exports `OllamaError`
- order 1149: `OllamaClient` (class), lines 29006-31877, exports `OllamaClient`

### `llm/constants.py`

- order 126: `DEFAULT_OLLAMA_BASE_URL` (constant), lines 4912-4912, exports `DEFAULT_OLLAMA_BASE_URL`
- order 127: `DEFAULT_OLLAMA_MODEL` (constant), lines 4913-4913, exports `DEFAULT_OLLAMA_MODEL`
- order 941: `OPENAI_COMPAT_PROVIDER_NAMES` (constant), lines 14404-14413, exports `OPENAI_COMPAT_PROVIDER_NAMES`
- order 942: `OPENAI_LIKE_PROVIDER_NAMES` (constant), lines 14414-14415, exports `OPENAI_LIKE_PROVIDER_NAMES`
- order 945: `EFFORT_OFF` (constant), lines 14422-14433, exports `EFFORT_OFF`
- order 946: `EFFORT_LOW` (constant), lines 14434-14434, exports `EFFORT_LOW`
- order 947: `EFFORT_MEDIUM` (constant), lines 14435-14435, exports `EFFORT_MEDIUM`
- order 948: `EFFORT_HIGH` (constant), lines 14436-14436, exports `EFFORT_HIGH`
- order 949: `EFFORT_MAX` (constant), lines 14437-14437, exports `EFFORT_MAX`
- order 950: `EFFORT_LEVELS` (constant), lines 14438-14438, exports `EFFORT_LEVELS`
- order 951: `EFFORT_ORDER` (constant), lines 14439-14439, exports `EFFORT_ORDER`
- order 952: `EFFORT_DEFAULT` (constant), lines 14440-14440, exports `EFFORT_DEFAULT`
- order 953: `EFFORT_ANTHROPIC_BUDGET` (constant), lines 14441-14448, exports `EFFORT_ANTHROPIC_BUDGET`
- order 954: `EFFORT_OPENAI_REASONING` (constant), lines 14449-14455, exports `EFFORT_OPENAI_REASONING`
- order 955: `EFFORT_USER_DEFAULT` (constant), lines 14456-14463, exports `EFFORT_USER_DEFAULT`
- order 956: `TASK_LEVEL_EFFORT` (constant), lines 14464-14471, exports `TASK_LEVEL_EFFORT`
- order 957: `EFFORT_TASK_LEVELS` (constant), lines 14472-14472, exports `EFFORT_TASK_LEVELS`
- order 958: `EFFORT_PROBE_FILENAME` (constant), lines 14473-14477, exports `EFFORT_PROBE_FILENAME`
- order 959: `EFFORT_PROBE_TIMEOUT_SECONDS` (constant), lines 14478-14478, exports `EFFORT_PROBE_TIMEOUT_SECONDS`
- order 960: `EFFORT_PROBE_OUTPUT_TOKENS` (constant), lines 14479-14479, exports `EFFORT_PROBE_OUTPUT_TOKENS`
- order 961: `EFFORT_PROBE_MAX_ENTRIES` (constant), lines 14480-14480, exports `EFFORT_PROBE_MAX_ENTRIES`
- order 962: `EFFORT_PROBE_PROMPT` (constant), lines 14481-14481, exports `EFFORT_PROBE_PROMPT`
- order 963: `EFFORT_PROBE_STATE` (constant), lines 14482-14482, exports `EFFORT_PROBE_STATE`
- order 964: `EFFORT_PROBE_LOCK` (constant), lines 14483-14483, exports `EFFORT_PROBE_LOCK`

### `llm/gate.py`

- order 400: `SESSION_LLM_CONCURRENCY_MIN` (constant), lines 5795-5799, exports `SESSION_LLM_CONCURRENCY_MIN`
- order 401: `SESSION_LLM_CONCURRENCY_MAX` (constant), lines 5800-5800, exports `SESSION_LLM_CONCURRENCY_MAX`
- order 402: `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT` (constant), lines 5801-5801, exports `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT`
- order 403: `_session_llm_concurrency_env_default` (function), lines 5802-5810, exports `_session_llm_concurrency_env_default`
- order 404: `DEFAULT_SESSION_LLM_CONCURRENCY` (constant), lines 5811-5813, exports `DEFAULT_SESSION_LLM_CONCURRENCY`
- order 1131: `SESSION_LLM_GATE_POLL_SECONDS` (constant), lines 28575-28575, exports `SESSION_LLM_GATE_POLL_SECONDS`
- order 1132: `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS` (constant), lines 28576-28576, exports `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS`
- order 1133: `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS` (constant), lines 28577-28579, exports `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS`
- order 1134: `TODO_LLM_CALL_BUDGET` (constant), lines 28580-28582, exports `TODO_LLM_CALL_BUDGET`
- order 1135: `TODO_LLM_TIMEOUT_FACTORY_DEFAULT` (constant), lines 28583-28583, exports `TODO_LLM_TIMEOUT_FACTORY_DEFAULT`
- order 1137: `_todo_llm_timeout_env_default` (function), lines 28587-28597, exports `_todo_llm_timeout_env_default`
- order 1138: `TODO_LLM_TIMEOUT_SECONDS` (constant), lines 28598-28603, exports `TODO_LLM_TIMEOUT_SECONDS`
- order 1139: `LLMGateBusy` (class), lines 28604-28613, exports `LLMGateBusy`
- order 1140: `TodoLLMBudgetExhausted` (class), lines 28614-28617, exports `TodoLLMBudgetExhausted`
- order 1141: `_TODO_LLM_BUDGET_LOCAL` (assignment), lines 28618-28620, exports `_TODO_LLM_BUDGET_LOCAL`
- order 1142: `todo_llm_budget_scope` (function), lines 28621-28646, exports `todo_llm_budget_scope`
- order 1143: `_consume_todo_llm_budget` (function), lines 28647-28658, exports `_consume_todo_llm_budget`
- order 1144: `todo_llm_budget_active` (function), lines 28659-28663, exports `todo_llm_budget_active`
- order 1145: `todo_llm_skip_reason` (function), lines 28664-28691, exports `todo_llm_skip_reason`
- order 1146: `SessionLLMGate` (class), lines 28692-28992, exports `SessionLLMGate`
- order 1147: `_SESSION_LLM_GATE_INIT_LOCK` (assignment), lines 28993-28995, exports `_SESSION_LLM_GATE_INIT_LOCK`
- order 1148: `set_session_llm_concurrency_on_runtime` (function), lines 28996-29005, exports `set_session_llm_concurrency_on_runtime`

### `llm/utils.py`

- order 905: `probe_ollama_environment` (function), lines 13713-13727, exports `probe_ollama_environment`
- order 907: `probe_ollama_model_records` (function), lines 13751-13784, exports `probe_ollama_model_records`
- order 908: `list_ollama_models` (function), lines 13785-13789, exports `list_ollama_models`
- order 909: `_OLLAMA_TAG_CACHE_LOCK` (assignment), lines 13790-13791, exports `_OLLAMA_TAG_CACHE_LOCK`
- order 910: `_OLLAMA_TAG_CACHE` (assignment), lines 13792-13792, exports `_OLLAMA_TAG_CACHE`
- order 913: `_fetch_ollama_models_cached` (function), lines 13801-13826, exports `_fetch_ollama_models_cached`
- order 914: `list_ollama_models_cached` (function), lines 13827-13872, exports `list_ollama_models_cached`
- order 915: `resolve_ollama_model` (function), lines 13873-13884, exports `resolve_ollama_model`
- order 916: `infer_thinking_model` (function), lines 13885-13888, exports `infer_thinking_model`
- order 917: `split_thinking_content` (function), lines 13889-13933, exports `split_thinking_content`
- order 918: `strip_thinking_content` (function), lines 13934-13936, exports `strip_thinking_content`
- order 919: `check_ollama_model_ready` (function), lines 13937-13962, exports `check_ollama_model_ready`
- order 920: `list_loaded_ollama_models` (function), lines 13963-13977, exports `list_loaded_ollama_models`
- order 921: `wake_ollama_model` (function), lines 13978-14009, exports `wake_ollama_model`
- order 922: `try_pull_ollama_model` (function), lines 14010-14028, exports `try_pull_ollama_model`
- order 923: `ordered_model_candidates` (function), lines 14029-14048, exports `ordered_model_candidates`
- order 924: `pick_working_ollama_model` (function), lines 14049-14066, exports `pick_working_ollama_model`
- order 931: `evolution_worker_chat_messages` (function), lines 14224-14275, exports `evolution_worker_chat_messages`
- order 933: `extract_base_url` (function), lines 14301-14310, exports `extract_base_url`
- order 934: `complete_chat_endpoint` (function), lines 14311-14321, exports `complete_chat_endpoint`
- order 940: `normalize_openai_compat_provider_name` (function), lines 14387-14403, exports `normalize_openai_compat_provider_name`
- order 943: `is_openai_compat_provider` (function), lines 14416-14418, exports `is_openai_compat_provider`
- order 944: `is_openai_like_provider` (function), lines 14419-14421, exports `is_openai_like_provider`
- order 965: `clamp_effort` (function), lines 14484-14495, exports `clamp_effort`
- order 966: `clamp_effort_prefs` (function), lines 14496-14519, exports `clamp_effort_prefs`
- order 967: `clamp_effort_for_level` (function), lines 14520-14530, exports `clamp_effort_for_level`
- order 968: `clamp_effort_prefs_payload` (function), lines 14531-14542, exports `clamp_effort_prefs_payload`
- order 969: `clamp_effort_to_native` (function), lines 14543-14560, exports `clamp_effort_to_native`
- order 970: `model_reasoning_style` (function), lines 14561-14603, exports `model_reasoning_style`
- order 971: `resolve_reasoning_payload` (function), lines 14604-14679, exports `resolve_reasoning_payload`
- order 972: `model_reasoning_http_post` (function), lines 14680-14705, exports `model_reasoning_http_post`
- order 973: `model_reasoning_evidence` (function), lines 14706-14736, exports `model_reasoning_evidence`
- order 974: `model_reasoning_probe_key` (function), lines 14737-14745, exports `model_reasoning_probe_key`
- order 975: `model_reasoning_probe_config` (function), lines 14746-14767, exports `model_reasoning_probe_config`
- order 976: `model_reasoning_probe` (function), lines 14768-14904, exports `model_reasoning_probe`
- order 977: `model_reasoning_probe_configure` (function), lines 14905-14921, exports `model_reasoning_probe_configure`
- order 978: `model_reasoning_probe_lookup` (function), lines 14922-14932, exports `model_reasoning_probe_lookup`
- order 979: `model_reasoning_probe_record` (function), lines 14933-14961, exports `model_reasoning_probe_record`
- order 980: `model_reasoning_probe_start` (function), lines 14962-14997, exports `model_reasoning_probe_start`
- order 981: `model_reasoning_probe_public` (function), lines 14998-15023, exports `model_reasoning_probe_public`
- order 982: `model_reasoning_probe_capabilities` (function), lines 15024-15037, exports `model_reasoning_probe_capabilities`
- order 983: `openai_compat_probe_headers` (function), lines 15038-15056, exports `openai_compat_probe_headers`
- order 984: `openai_compat_model_list_urls` (function), lines 15057-15090, exports `openai_compat_model_list_urls`
- order 985: `anthropic_model_list_url` (function), lines 15091-15105, exports `anthropic_model_list_url`
- order 986: `extract_openai_compat_model_ids` (function), lines 15106-15140, exports `extract_openai_compat_model_ids`
- order 987: `extract_openai_compat_model_records` (function), lines 15141-15220, exports `extract_openai_compat_model_records`
- order 988: `_PROVIDER_MODEL_CACHE_LOCK` (assignment), lines 15221-15223, exports `_PROVIDER_MODEL_CACHE_LOCK`
- order 989: `_PROVIDER_MODEL_CACHE` (assignment), lines 15224-15224, exports `_PROVIDER_MODEL_CACHE`
- order 990: `_fetch_provider_models_cached` (function), lines 15225-15298, exports `_fetch_provider_models_cached`
- order 991: `probe_provider_models` (function), lines 15299-15366, exports `probe_provider_models`
- order 999: `_is_http_url` (function), lines 15552-15565, exports `_is_http_url`
- order 1000: `_resolve_local_path` (function), lines 15566-15583, exports `_resolve_local_path`

### `mcp/constants.py`

- order 180: `MCP_SERVICE_PORT_OFFSET` (constant), lines 5284-5284, exports `MCP_SERVICE_PORT_OFFSET`
- order 1109: `MCP_PROTOCOL_VERSION` (constant), lines 27146-27175, exports `MCP_PROTOCOL_VERSION`
- order 1110: `MCP_NAME_RE` (constant), lines 27176-27176, exports `MCP_NAME_RE`
- order 1111: `MCP_TOOL_PREFIX` (constant), lines 27177-27177, exports `MCP_TOOL_PREFIX`
- order 1112: `_MCP_DEFAULT_HANDSHAKE_TIMEOUT` (assignment), lines 27178-27178, exports `_MCP_DEFAULT_HANDSHAKE_TIMEOUT`
- order 1113: `_MCP_DEFAULT_CALL_TIMEOUT` (assignment), lines 27179-27179, exports `_MCP_DEFAULT_CALL_TIMEOUT`
- order 1114: `_MCP_MAX_RESULT_CHARS` (assignment), lines 27180-27180, exports `_MCP_MAX_RESULT_CHARS`
- order 1115: `_MCP_TRUST_STORE_VERSION` (assignment), lines 27181-27181, exports `_MCP_TRUST_STORE_VERSION`

### `mcp/driver.py`

- order 1116: `mcp_normalize_name` (function), lines 27182-27191, exports `mcp_normalize_name`
- order 1117: `mcp_normalize_server_configs` (function), lines 27192-27276, exports `mcp_normalize_server_configs`
- order 1118: `mcp_extract_server_configs` (function), lines 27277-27296, exports `mcp_extract_server_configs`
- order 1119: `_mcp_sha256_file` (function), lines 27297-27307, exports `_mcp_sha256_file`
- order 1120: `_mcp_file_identity` (function), lines 27308-27325, exports `_mcp_file_identity`
- order 1121: `mcp_workspace_identity` (function), lines 27326-27344, exports `mcp_workspace_identity`
- order 1122: `mcp_config_file_digest` (function), lines 27345-27352, exports `mcp_config_file_digest`
- order 1123: `mcp_default_trust_store_path` (function), lines 27353-27387, exports `mcp_default_trust_store_path`
- order 1124: `mcp_record_definition_fingerprint` (function), lines 27388-27402, exports `mcp_record_definition_fingerprint`
- order 1125: `_mcp_effective_spawn` (function), lines 27403-27490, exports `_mcp_effective_spawn`
- order 1126: `MCPWorkspaceTrustStore` (class), lines 27491-27552, exports `MCPWorkspaceTrustStore`
- order 1127: `MCPServerProcess` (class), lines 27553-27908, exports `MCPServerProcess`
- order 1128: `MCPManager` (class), lines 27909-28527, exports `MCPManager`

### `mcp/service.py`

- order 1321: `McpServiceHandler` (class), lines 146505-146722, exports `McpServiceHandler`

### `rag/assets.py`

- order 1273: `RAG_ADMIN_INDEX_HTML` (constant), lines 122222-122454, exports `RAG_ADMIN_INDEX_HTML`
- order 1274: `RAG_ADMIN_CSS` (constant), lines 122455-122558, exports `RAG_ADMIN_CSS`
- order 1275: `RAG_ADMIN_JS` (constant), lines 122559-124796, exports `RAG_ADMIN_JS`
- order 1276: `CODE_ADMIN_INDEX_HTML` (constant), lines 124797-124809, exports `CODE_ADMIN_INDEX_HTML`
- order 1277: `CODE_ADMIN_CSS` (constant), lines 124810-124840, exports `CODE_ADMIN_CSS`
- order 1278: `CODE_ADMIN_JS` (constant), lines 124841-124845, exports `CODE_ADMIN_JS`

### `rag/constants.py`

- order 176: `RAG_LIBRARY_DIRNAME` (constant), lines 5280-5280, exports `RAG_LIBRARY_DIRNAME`
- order 177: `RAG_ADMIN_PORT_OFFSET` (constant), lines 5281-5281, exports `RAG_ADMIN_PORT_OFFSET`
- order 178: `CODE_LIBRARY_DIRNAME` (constant), lines 5282-5282, exports `CODE_LIBRARY_DIRNAME`
- order 184: `WEB_SEARCH_INDEX_DIRNAME` (constant), lines 5291-5291, exports `WEB_SEARCH_INDEX_DIRNAME`
- order 186: `USER_MEMORY_DIRNAME` (constant), lines 5293-5293, exports `USER_MEMORY_DIRNAME`
- order 187: `USER_MEMORY_DB_FILENAME` (constant), lines 5294-5294, exports `USER_MEMORY_DB_FILENAME`
- order 188: `USER_MEMORY_PROFILE_FILENAME` (constant), lines 5295-5295, exports `USER_MEMORY_PROFILE_FILENAME`
- order 189: `USER_MEMORY_MODE_CHOICES` (constant), lines 5296-5296, exports `USER_MEMORY_MODE_CHOICES`
- order 191: `USER_MEMORY_WEAK_CAPSULE_CHARS` (constant), lines 5298-5298, exports `USER_MEMORY_WEAK_CAPSULE_CHARS`
- order 192: `USER_MEMORY_ON_CAPSULE_CHARS` (constant), lines 5299-5299, exports `USER_MEMORY_ON_CAPSULE_CHARS`
- order 193: `USER_MEMORY_CAPSULE_INJECT_CHARS` (constant), lines 5300-5303, exports `USER_MEMORY_CAPSULE_INJECT_CHARS`
- order 194: `USER_MEMORY_MAX_SUMMARY_CHARS` (constant), lines 5304-5304, exports `USER_MEMORY_MAX_SUMMARY_CHARS`
- order 195: `USER_MEMORY_QUERY_LIMIT` (constant), lines 5305-5305, exports `USER_MEMORY_QUERY_LIMIT`
- order 196: `USER_MEMORY_DECAY_HALFLIFE_DAYS` (constant), lines 5306-5306, exports `USER_MEMORY_DECAY_HALFLIFE_DAYS`
- order 197: `USER_MEMORY_PROFILE_SCHEMA_VERSION` (constant), lines 5307-5307, exports `USER_MEMORY_PROFILE_SCHEMA_VERSION`
- order 217: `WEB_SEARCH_CONTEXT_REGISTRY_MAX` (constant), lines 5329-5329, exports `WEB_SEARCH_CONTEXT_REGISTRY_MAX`
- order 218: `WEB_SEARCH_CONTEXT_PROMPT_MAX_ITEMS` (constant), lines 5330-5330, exports `WEB_SEARCH_CONTEXT_PROMPT_MAX_ITEMS`
- order 219: `WEB_SEARCH_CONTEXT_PROMPT_MAX_CHARS` (constant), lines 5331-5331, exports `WEB_SEARCH_CONTEXT_PROMPT_MAX_CHARS`
- order 220: `WEB_SEARCH_CONTEXT_NODE_MAX` (constant), lines 5332-5332, exports `WEB_SEARCH_CONTEXT_NODE_MAX`
- order 221: `WEB_SEARCH_CONTEXT_URL_MAX` (constant), lines 5333-5333, exports `WEB_SEARCH_CONTEXT_URL_MAX`
- order 222: `RAG_CHUNK_CHARS` (constant), lines 5334-5334, exports `RAG_CHUNK_CHARS`
- order 223: `RAG_CHUNK_OVERLAP` (constant), lines 5335-5335, exports `RAG_CHUNK_OVERLAP`
- order 224: `RAG_MAX_CHUNKS_PER_DOC` (constant), lines 5336-5338, exports `RAG_MAX_CHUNKS_PER_DOC`
- order 225: `RAG_MAX_DOCUMENT_CHARS` (constant), lines 5339-5349, exports `RAG_MAX_DOCUMENT_CHARS`
- order 230: `RAG_MAX_QUERY_RESULTS` (constant), lines 5363-5363, exports `RAG_MAX_QUERY_RESULTS`
- order 231: `RAG_HIGH_RECALL_POOL_MULTIPLIER` (constant), lines 5364-5364, exports `RAG_HIGH_RECALL_POOL_MULTIPLIER`
- order 232: `RAG_HIGH_RECALL_MIN_POOL` (constant), lines 5365-5365, exports `RAG_HIGH_RECALL_MIN_POOL`
- order 233: `RAG_RETRIEVAL_MAX_PER_DOC` (constant), lines 5366-5366, exports `RAG_RETRIEVAL_MAX_PER_DOC`
- order 234: `RAG_BM25_K1` (constant), lines 5367-5370, exports `RAG_BM25_K1`
- order 235: `RAG_BM25_B` (constant), lines 5371-5371, exports `RAG_BM25_B`
- order 236: `RAG_BM25_SATURATION` (constant), lines 5372-5378, exports `RAG_BM25_SATURATION`
- order 237: `RAG_SYMBOL_EXACT_BOOST` (constant), lines 5379-5382, exports `RAG_SYMBOL_EXACT_BOOST`
- order 238: `RAG_INDEX_SNAPSHOT_FORMAT` (constant), lines 5383-5386, exports `RAG_INDEX_SNAPSHOT_FORMAT`
- order 239: `RAG_GRAPH_MAX_NODES` (constant), lines 5387-5387, exports `RAG_GRAPH_MAX_NODES`
- order 240: `RAG_TASK_HISTORY_LIMIT` (constant), lines 5388-5388, exports `RAG_TASK_HISTORY_LIMIT`
- order 241: `RAG_MODEL_MEDIA_MAX_BYTES` (constant), lines 5389-5389, exports `RAG_MODEL_MEDIA_MAX_BYTES`
- order 242: `RAG_MAX_IMPORT_FILES` (constant), lines 5390-5390, exports `RAG_MAX_IMPORT_FILES`
- order 243: `RAG_MAX_IMPORT_BATCH_ITEMS` (constant), lines 5391-5391, exports `RAG_MAX_IMPORT_BATCH_ITEMS`
- order 244: `RAG_MAX_IMPORT_BATCH_BYTES` (constant), lines 5392-5392, exports `RAG_MAX_IMPORT_BATCH_BYTES`
- order 245: `RAG_PDF_IMAGE_LIMIT` (constant), lines 5393-5393, exports `RAG_PDF_IMAGE_LIMIT`
- order 246: `RAG_QUERY_CONTEXT_CHARS` (constant), lines 5394-5394, exports `RAG_QUERY_CONTEXT_CHARS`
- order 247: `RAG_MAX_GLOBAL_COMMUNITIES` (constant), lines 5395-5395, exports `RAG_MAX_GLOBAL_COMMUNITIES`
- order 248: `RAG_MAX_COMMUNITY_MAP_SUPPORT` (constant), lines 5396-5396, exports `RAG_MAX_COMMUNITY_MAP_SUPPORT`
- order 249: `RAG_INCLUDE_FILENAME_ENTITIES_DEFAULT` (constant), lines 5397-5397, exports `RAG_INCLUDE_FILENAME_ENTITIES_DEFAULT`
- order 250: `RAG_DYNAMIC_NOISE_MIN_DOC_FREQ` (constant), lines 5398-5398, exports `RAG_DYNAMIC_NOISE_MIN_DOC_FREQ`
- order 251: `RAG_DYNAMIC_NOISE_MIN_COMMUNITY_FREQ` (constant), lines 5399-5399, exports `RAG_DYNAMIC_NOISE_MIN_COMMUNITY_FREQ`
- order 252: `RAG_DYNAMIC_NOISE_SOFT_DOC_RATIO` (constant), lines 5400-5400, exports `RAG_DYNAMIC_NOISE_SOFT_DOC_RATIO`
- order 253: `RAG_DYNAMIC_NOISE_HARD_DOC_RATIO` (constant), lines 5401-5401, exports `RAG_DYNAMIC_NOISE_HARD_DOC_RATIO`
- order 254: `RAG_DYNAMIC_NOISE_SOFT_COMMUNITY_RATIO` (constant), lines 5402-5402, exports `RAG_DYNAMIC_NOISE_SOFT_COMMUNITY_RATIO`
- order 255: `RAG_DYNAMIC_NOISE_HARD_COMMUNITY_RATIO` (constant), lines 5403-5403, exports `RAG_DYNAMIC_NOISE_HARD_COMMUNITY_RATIO`
- order 256: `RAG_MIN_SYNTHESIS_SCORE` (constant), lines 5404-5404, exports `RAG_MIN_SYNTHESIS_SCORE`
- order 257: `RAG_NO_EVIDENCE_THRESHOLD` (constant), lines 5405-5405, exports `RAG_NO_EVIDENCE_THRESHOLD`
- order 258: `RAG_WEAK_MATCH_SCORE_CAP` (constant), lines 5406-5406, exports `RAG_WEAK_MATCH_SCORE_CAP`
- order 259: `RAG_SYNTHESIS_MAX_PER_DOC` (constant), lines 5407-5407, exports `RAG_SYNTHESIS_MAX_PER_DOC`
- order 260: `RAG_WORKFLOW_ACCEPT_SCORE` (constant), lines 5408-5408, exports `RAG_WORKFLOW_ACCEPT_SCORE`
- order 261: `RAG_NO_EVIDENCE_MESSAGE` (constant), lines 5409-5409, exports `RAG_NO_EVIDENCE_MESSAGE`
- order 262: `RAG_CONTEXT_BUDGETS` (constant), lines 5410-5414, exports `RAG_CONTEXT_BUDGETS`
- order 263: `RAG_WEAK_EVIDENCE_MESSAGE` (constant), lines 5415-5415, exports `RAG_WEAK_EVIDENCE_MESSAGE`
- order 264: `RAG_EVIDENCE_SCHEMA_VERSION` (constant), lines 5416-5416, exports `RAG_EVIDENCE_SCHEMA_VERSION`
- order 265: `RAG_EVIDENCE_BATCH_CHARS` (constant), lines 5417-5420, exports `RAG_EVIDENCE_BATCH_CHARS`
- order 266: `RAG_EVALUATION_SUMMARY_CHARS` (constant), lines 5421-5424, exports `RAG_EVALUATION_SUMMARY_CHARS`
- order 267: `RAG_DENSE_DEFAULT_ENABLED` (constant), lines 5425-5425, exports `RAG_DENSE_DEFAULT_ENABLED`
- order 268: `RAG_EMBEDDING_MODE_VALUES` (constant), lines 5426-5426, exports `RAG_EMBEDDING_MODE_VALUES`
- order 269: `RAG_IMPORT_WORKER_COUNT` (constant), lines 5427-5430, exports `RAG_IMPORT_WORKER_COUNT`
- order 271: `RAG_PARSE_TIMEOUT_SECONDS` (constant), lines 5435-5438, exports `RAG_PARSE_TIMEOUT_SECONDS`
- order 1205: `RAG_TERM_GROUPS` (constant), lines 109212-113845, exports `RAG_TERM_GROUPS`
- order 1206: `RAG_RESEARCH_HINTS` (constant), lines 113846-113867, exports `RAG_RESEARCH_HINTS`
- order 1207: `RAG_CODE_HINTS` (constant), lines 113868-113878, exports `RAG_CODE_HINTS`
- order 1208: `RAG_SHORT_TOKEN_ALLOWLIST` (constant), lines 113879-113894, exports `RAG_SHORT_TOKEN_ALLOWLIST`
- order 1209: `RAG_EN_STOPWORDS` (constant), lines 113895-113967, exports `RAG_EN_STOPWORDS`
- order 1210: `RAG_ZH_STOPWORDS` (constant), lines 113968-114004, exports `RAG_ZH_STOPWORDS`
- order 1211: `RAG_GENERIC_ENTITY_TERMS_EN` (constant), lines 114005-114083, exports `RAG_GENERIC_ENTITY_TERMS_EN`
- order 1212: `RAG_GENERIC_ENTITY_TERMS_ZH` (constant), lines 114084-114126, exports `RAG_GENERIC_ENTITY_TERMS_ZH`
- order 1213: `RAG_STRUCTURAL_ENTITY_PATTERNS` (constant), lines 114127-114145, exports `RAG_STRUCTURAL_ENTITY_PATTERNS`
- order 1245: `CODE_LIBRARY_IGNORED_DIRS` (constant), lines 115103-115112, exports `CODE_LIBRARY_IGNORED_DIRS`
- order 1246: `CODE_LIBRARY_LANGUAGE_BY_EXT` (constant), lines 115113-115169, exports `CODE_LIBRARY_LANGUAGE_BY_EXT`
- order 1247: `CODE_LIBRARY_SPECIAL_FILENAMES` (constant), lines 115170-115176, exports `CODE_LIBRARY_SPECIAL_FILENAMES`

### `rag/index.py`

- order 1250: `_code_module_name` (function), lines 115201-115217, exports `_code_module_name`
- order 1251: `_code_choose_community` (function), lines 115218-115227, exports `_code_choose_community`
- order 1252: `_code_query_terms` (function), lines 115228-115242, exports `_code_query_terms`
- order 1261: `TFGraphIDFIndex` (class), lines 116373-118067, exports `TFGraphIDFIndex`
- order 1270: `CodeGraphIndex` (class), lines 121354-121842, exports `CodeGraphIndex`

### `rag/ingestion.py`

- order 1229: `_rag_trigram_set` (function), lines 114523-114530, exports `_rag_trigram_set`
- order 1230: `_rag_jaccard_sim` (function), lines 114531-114540, exports `_rag_jaccard_sim`
- order 1231: `_rag_mmr_select` (function), lines 114541-114590, exports `_rag_mmr_select`
- order 1236: `_rag_embed_text` (function), lines 114725-114748, exports `_rag_embed_text`
- order 1237: `_rag_embed_batch` (function), lines 114749-114757, exports `_rag_embed_batch`
- order 1238: `_rag_window_for_query` (function), lines 114758-114772, exports `_rag_window_for_query`
- order 1239: `_rag_focused_excerpt` (function), lines 114773-114815, exports `_rag_focused_excerpt`
- order 1240: `_rag_query_variants` (function), lines 114816-114855, exports `_rag_query_variants`
- order 1241: `_rag_parse_segments` (function), lines 114856-114918, exports `_rag_parse_segments`
- order 1242: `_rag_boundary_split` (function), lines 114919-114976, exports `_rag_boundary_split`
- order 1268: `_rag_parse_file_worker` (function), lines 120453-120469, exports `_rag_parse_file_worker`
- order 1269: `RAGIngestionService` (class), lines 120470-121353, exports `RAGIngestionService`
- order 1272: `CodeIngestionService` (class), lines 122134-122221, exports `CodeIngestionService`

### `rag/parsers.py`

- order 1214: `EvidenceRecord` (class), lines 114146-114180, exports `EvidenceRecord`
- order 1215: `_rag_float` (function), lines 114181-114187, exports `_rag_float`
- order 1216: `_rag_evidence_source_type` (function), lines 114188-114204, exports `_rag_evidence_source_type`
- order 1217: `_rag_normalize_evidence_record` (function), lines 114205-114260, exports `_rag_normalize_evidence_record`
- order 1218: `_rag_validate_evidence_record` (function), lines 114261-114303, exports `_rag_validate_evidence_record`
- order 1219: `_rag_evidence_batches` (function), lines 114304-114321, exports `_rag_evidence_batches`
- order 1220: `_rag_safe_name` (function), lines 114322-114327, exports `_rag_safe_name`
- order 1221: `_rag_detect_language` (function), lines 114328-114344, exports `_rag_detect_language`
- order 1222: `_rag_cjk_ngrams` (function), lines 114345-114359, exports `_rag_cjk_ngrams`
- order 1223: `_rag_is_noise_token` (function), lines 114360-114381, exports `_rag_is_noise_token`
- order 1224: `_rag_entity_allowed` (function), lines 114382-114396, exports `_rag_entity_allowed`
- order 1225: `_rag_filter_entities` (function), lines 114397-114413, exports `_rag_filter_entities`
- order 1226: `_rag_filename_entity_aliases` (function), lines 114414-114449, exports `_rag_filename_entity_aliases`
- order 1227: `_rag_apply_filename_entity_policy` (function), lines 114450-114482, exports `_rag_apply_filename_entity_policy`
- order 1228: `_rag_choose_community` (function), lines 114483-114522, exports `_rag_choose_community`
- order 1232: `_rag_tokenize` (function), lines 114591-114644, exports `_rag_tokenize`
- order 1233: `_rag_expand_tokens` (function), lines 114645-114668, exports `_rag_expand_tokens`
- order 1234: `_rag_extract_entities` (function), lines 114669-114687, exports `_rag_extract_entities`
- order 1235: `_rag_classify_document` (function), lines 114688-114724, exports `_rag_classify_document`
- order 1243: `_rag_structure_outline` (function), lines 114977-115015, exports `_rag_structure_outline`
- order 1244: `_rag_chunk_text` (function), lines 115016-115102, exports `_rag_chunk_text`
- order 1248: `_code_language_from_name` (function), lines 115177-115195, exports `_code_language_from_name`
- order 1249: `_code_is_test_path` (function), lines 115196-115200, exports `_code_is_test_path`
- order 1253: `_CallCollector` (class), lines 115243-115257, exports `_CallCollector`
- order 1254: `_ALGO_COMPLEXITY_RE` (assignment), lines 115258-115260, exports `_ALGO_COMPLEXITY_RE`
- order 1255: `_ALGO_STEP_RE` (assignment), lines 115261-115261, exports `_ALGO_STEP_RE`
- order 1256: `_ALGO_MATH_VARS` (assignment), lines 115262-115262, exports `_ALGO_MATH_VARS`
- order 1257: `_ALGO_DOC_KEYWORDS` (assignment), lines 115263-115263, exports `_ALGO_DOC_KEYWORDS`
- order 1258: `_detect_algo_chunk` (function), lines 115264-115289, exports `_detect_algo_chunk`
- order 1259: `CodeContentParser` (class), lines 115290-115856, exports `CodeContentParser`
- order 1260: `RAGContentParser` (class), lines 115857-116372, exports `RAGContentParser`

### `rag/store.py`

- order 1262: `RAGLibraryStore` (class), lines 118068-118706, exports `RAGLibraryStore`
- order 1263: `WikiStore` (class), lines 118707-119262, exports `WikiStore`
- order 1264: `UserMemoryStore` (class), lines 119263-119940, exports `UserMemoryStore`
- order 1265: `UserInteractionOptimizer` (class), lines 119941-120009, exports `UserInteractionOptimizer`
- order 1266: `UserIntentProfiler` (class), lines 120010-120051, exports `UserIntentProfiler`
- order 1267: `WorkflowMemoryStore` (class), lines 120052-120452, exports `WorkflowMemoryStore`
- order 1271: `CodeLibraryStore` (class), lines 121843-122133, exports `CodeLibraryStore`

### `rag/web_search.py`

- order 865: `_agent_web_bool` (function), lines 10837-10844, exports `_agent_web_bool`
- order 866: `_agent_web_int` (function), lines 10845-10852, exports `_agent_web_int`
- order 867: `_agent_web_host_is_local_name` (function), lines 10853-10859, exports `_agent_web_host_is_local_name`
- order 868: `_agent_web_ip_is_blocked` (function), lines 10860-10874, exports `_agent_web_ip_is_blocked`
- order 869: `_agent_web_canonical_url` (function), lines 10875-10904, exports `_agent_web_canonical_url`
- order 870: `_agent_web_domain_to_seed` (function), lines 10905-10916, exports `_agent_web_domain_to_seed`
- order 871: `_agent_web_query_terms` (function), lines 10917-10934, exports `_agent_web_query_terms`
- order 872: `_agent_web_query_domain_hints` (function), lines 10935-10975, exports `_agent_web_query_domain_hints`
- order 873: `_agent_web_query_needs_fresh_network` (function), lines 10976-10998, exports `_agent_web_query_needs_fresh_network`
- order 874: `_agent_web_extract_text_snippet` (function), lines 10999-11016, exports `_agent_web_extract_text_snippet`
- order 875: `AgentWebHTMLParser` (class), lines 11017-11096, exports `AgentWebHTMLParser`
- order 876: `_agent_web_decompress_bytes` (function), lines 11097-11120, exports `_agent_web_decompress_bytes`
- order 877: `_agent_web_charset_candidates` (function), lines 11121-11179, exports `_agent_web_charset_candidates`
- order 878: `_agent_web_decode_text_bytes` (function), lines 11180-11214, exports `_agent_web_decode_text_bytes`
- order 879: `AgentWebSearchEngine` (class), lines 11215-12995, exports `AgentWebSearchEngine`

### `server/http.py`

- order 730: `admin_language_payload` (function), lines 7674-7685, exports `admin_language_payload`
- order 854: `_UI_TRUNCATION_MARKER` (assignment), lines 10456-10458, exports `_UI_TRUNCATION_MARKER`
- order 855: `_ui_trim_text` (function), lines 10459-10467, exports `_ui_trim_text`
- order 856: `_bounded_ui_value` (function), lines 10468-10528, exports `_bounded_ui_value`
- order 857: `_bounded_ui_row` (function), lines 10529-10580, exports `_bounded_ui_row`
- order 858: `_bounded_ui_rows` (function), lines 10581-10629, exports `_bounded_ui_rows`
- order 859: `_enforce_ui_payload_budget` (function), lines 10630-10674, exports `_enforce_ui_payload_budget`
- order 860: `_apply_lite_snapshot_bounds` (function), lines 10675-10730, exports `_apply_lite_snapshot_bounds`
- order 1310: `AgentHTTPServer` (class), lines 139828-139867, exports `AgentHTTPServer`
- order 1313: `Handler` (class), lines 141069-143054, exports `Handler`
- order 1316: `SkillsReviewHandler` (class), lines 143863-143976, exports `SkillsReviewHandler`
- order 1320: `CollaborationHandler` (class), lines 146034-146504, exports `CollaborationHandler`

### `server/rag_admin.py`

- order 1315: `_RagAdminAuthMixin` (class), lines 143705-143862, exports `_RagAdminAuthMixin`
- order 1317: `RagAdminHandler` (class), lines 143977-144177, exports `RagAdminHandler`
- order 1318: `CodeAdminHandler` (class), lines 144178-144376, exports `CodeAdminHandler`

### `server/skills.py`

- order 1314: `SkillsHandler` (class), lines 143055-143704, exports `SkillsHandler`

### `session/manager.py`

- order 767: `SessionCreationLimitExceeded` (class), lines 8878-8883, exports `SessionCreationLimitExceeded`
- order 1192: `SessionManager` (class), lines 98445-101087, exports `SessionManager`

### `session/state.py`

- order 1191: `SessionState` (class), lines 33641-98444, exports `SessionState`

### `skills/embedded.py`

- order 1064: `EMBEDDED_SKILLS_ARCHIVE_B64` (constant), lines 19915-19916, exports `EMBEDDED_SKILLS_ARCHIVE_B64`
- order 1065: `EMBEDDED_SKILLS_ARCHIVE_SHA256` (constant), lines 19917-19917, exports `EMBEDDED_SKILLS_ARCHIVE_SHA256`
- order 1066: `EMBEDDED_SKILLS_ARCHIVE_FILES` (constant), lines 19918-19940, exports `EMBEDDED_SKILLS_ARCHIVE_FILES`
- order 1091: `BUILTIN_CLAWHUB_SKILLS_VERSION` (constant), lines 23176-23178, exports `BUILTIN_CLAWHUB_SKILLS_VERSION`
- order 1092: `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64` (constant), lines 23179-23424, exports `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64`
- order 1094: `MCP_BUILDER_SKILL_MD` (constant), lines 23472-23646, exports `MCP_BUILDER_SKILL_MD`
- order 1097: `SKILL_PROTOCOL_LOCAL` (constant), lines 23678-23679, exports `SKILL_PROTOCOL_LOCAL`
- order 1098: `SKILL_PROTOCOL_CLAWHUB` (constant), lines 23680-23680, exports `SKILL_PROTOCOL_CLAWHUB`
- order 1099: `SKILL_PROTOCOL_HTTP_JSON` (constant), lines 23681-23681, exports `SKILL_PROTOCOL_HTTP_JSON`
- order 1100: `SKILL_PROTOCOL_SPECS` (constant), lines 23682-23714, exports `SKILL_PROTOCOL_SPECS`

### `skills/provisioning.py`

- order 1067: `ensure_embedded_skills_at_root` (function), lines 19941-20006, exports `ensure_embedded_skills_at_root`
- order 1068: `ensure_embedded_skills` (function), lines 20007-20010, exports `ensure_embedded_skills`
- order 1070: `detect_upload_parser_capabilities` (function), lines 20017-20033, exports `detect_upload_parser_capabilities`
- order 1071: `_render_cap_markdown` (function), lines 20034-20049, exports `_render_cap_markdown`
- order 1072: `_write_text_if_changed` (function), lines 20050-20056, exports `_write_text_if_changed`
- order 1073: `ensure_generated_document_skills` (function), lines 20057-20146, exports `ensure_generated_document_skills`
- order 1074: `ensure_generated_image_coding_feedback_skill` (function), lines 20147-20247, exports `ensure_generated_image_coding_feedback_skill`
- order 1075: `_skill_knowledge_files` (function), lines 20248-20268, exports `_skill_knowledge_files`
- order 1076: `analyze_skill_building_knowledge` (function), lines 20269-20324, exports `analyze_skill_building_knowledge`
- order 1077: `_sanitize_skill_slug` (function), lines 20325-20328, exports `_sanitize_skill_slug`
- order 1078: `_build_skills_gen_skill_content` (function), lines 20329-20361, exports `_build_skills_gen_skill_content`
- order 1079: `ensure_generated_skills_gen_skill` (function), lines 20362-20367, exports `ensure_generated_skills_gen_skill`
- order 1080: `ensure_generated_execution_recovery_skill` (function), lines 20368-20452, exports `ensure_generated_execution_recovery_skill`
- order 1081: `ensure_generated_systematic_debugging_skill` (function), lines 20453-20726, exports `ensure_generated_systematic_debugging_skill`
- order 1082: `ensure_generated_code_engineering_mastery_skill` (function), lines 20727-20846, exports `ensure_generated_code_engineering_mastery_skill`
- order 1083: `ensure_generated_smart_file_navigation_skill` (function), lines 20847-20963, exports `ensure_generated_smart_file_navigation_skill`
- order 1084: `ensure_generated_html_frontend_report_skills` (function), lines 20964-21172, exports `ensure_generated_html_frontend_report_skills`
- order 1085: `ensure_generated_deep_research_skills` (function), lines 21173-21442, exports `ensure_generated_deep_research_skills`
- order 1086: `ensure_generated_research_scientific_skills` (function), lines 21443-22080, exports `ensure_generated_research_scientific_skills`
- order 1087: `ensure_generated_rag_mastery_skills` (function), lines 22081-22382, exports `ensure_generated_rag_mastery_skills`
- order 1088: `ensure_generated_multimodal_comprehension_skills` (function), lines 22383-23077, exports `ensure_generated_multimodal_comprehension_skills`
- order 1089: `ensure_generated_runtime_skills_manifest` (function), lines 23078-23112, exports `ensure_generated_runtime_skills_manifest`
- order 1090: `ensure_generated_agent_web_search_skill` (function), lines 23113-23175, exports `ensure_generated_agent_web_search_skill`
- order 1093: `ensure_embedded_clawhub_skills` (function), lines 23425-23471, exports `ensure_embedded_clawhub_skills`
- order 1095: `ensure_generated_mcp_builder_skill` (function), lines 23647-23658, exports `ensure_generated_mcp_builder_skill`
- order 1096: `ensure_runtime_skills` (function), lines 23659-23677, exports `ensure_runtime_skills`

### `skills/store.py`

- order 558: `_skill_term_match` (function), lines 6344-6364, exports `_skill_term_match`
- order 1101: `_BUILTIN_SKILLS` (assignment), lines 23715-23823, exports `_BUILTIN_SKILLS`
- order 1102: `SkillStore` (class), lines 23824-25739, exports `SkillStore`

### `skills/studio.py`

- order 1295: `SkillsStudioError` (class), lines 126029-126038, exports `SkillsStudioError`
- order 1296: `_studio_slug` (function), lines 126039-126054, exports `_studio_slug`
- order 1297: `_studio_hash` (function), lines 126055-126058, exports `_studio_hash`
- order 1298: `_studio_cookie_value` (function), lines 126059-126068, exports `_studio_cookie_value`
- order 1299: `SkillsStudioStore` (class), lines 126069-127926, exports `SkillsStudioStore`

### `utils/compress.py`

- order 883: `compress_text_blob` (function), lines 13160-13166, exports `compress_text_blob`
- order 884: `decompress_text_blob` (function), lines 13167-13176, exports `decompress_text_blob`

### `utils/crypto.py`

- order 1006: `CryptoBox` (class), lines 16617-16770, exports `CryptoBox`

### `utils/errors.py`

- order 911: `EmptyActionError` (class), lines 13793-13796, exports `EmptyActionError`
- order 1104: `ProcessManagerError` (class), lines 25875-25880, exports `ProcessManagerError`

### `utils/files.py`

- order 717: `_normalize_js_lib_asset_ref` (function), lines 7430-7445, exports `_normalize_js_lib_asset_ref`
- order 718: `_resolve_js_lib_asset_path` (function), lines 7446-7477, exports `_resolve_js_lib_asset_path`
- order 719: `_discover_extra_js_lib_files` (function), lines 7478-7510, exports `_discover_extra_js_lib_files`
- order 829: `safe_path` (function), lines 9869-9879, exports `safe_path`
- order 830: `_safe_js_filename` (function), lines 9880-9888, exports `_safe_js_filename`
- order 831: `_sha256_bytes` (function), lines 9889-9891, exports `_sha256_bytes`
- order 832: `_sha256_file` (function), lines 9892-9901, exports `_sha256_file`
- order 833: `_download_http_bytes` (function), lines 9902-9911, exports `_download_http_bytes`
- order 834: `offline_js_lib_root` (function), lines 9912-9914, exports `offline_js_lib_root`
- order 835: `_offline_js_entry_relative_path` (function), lines 9915-9920, exports `_offline_js_entry_relative_path`
- order 836: `_archive_member_relative_path` (function), lines 9921-9931, exports `_archive_member_relative_path`
- order 837: `_path_size_bytes` (function), lines 9932-9948, exports `_path_size_bytes`
- order 838: `_extract_archive_to_dir` (function), lines 9949-9990, exports `_extract_archive_to_dir`
- order 839: `_package_required_paths` (function), lines 9991-9998, exports `_package_required_paths`
- order 840: `_package_required_globs` (function), lines 9999-10015, exports `_package_required_globs`
- order 841: `_package_install_ready` (function), lines 10016-10038, exports `_package_install_ready`
- order 842: `_postprocess_offline_js_package` (function), lines 10039-10075, exports `_postprocess_offline_js_package`
- order 843: `_ensure_offline_js_package` (function), lines 10076-10120, exports `_ensure_offline_js_package`
- order 844: `_render_offline_js_catalog_md` (function), lines 10121-10138, exports `_render_offline_js_catalog_md`
- order 845: `load_offline_js_lib_index` (function), lines 10139-10149, exports `load_offline_js_lib_index`
- order 846: `ensure_offline_js_libs` (function), lines 10150-10308, exports `ensure_offline_js_libs`
- order 847: `_offline_js_catalog_entry_for_asset` (function), lines 10309-10329, exports `_offline_js_catalog_entry_for_asset`
- order 848: `ensure_offline_js_asset` (function), lines 10330-10387, exports `ensure_offline_js_asset`
- order 849: `_normalize_external_js_url` (function), lines 10388-10393, exports `_normalize_external_js_url`
- order 850: `is_external_js_src` (function), lines 10394-10397, exports `is_external_js_src`
- order 851: `match_offline_js_catalog_by_url` (function), lines 10398-10415, exports `match_offline_js_catalog_by_url`
- order 852: `cache_external_js_url` (function), lines 10416-10451, exports `cache_external_js_url`
- order 1009: `try_read_text` (function), lines 17014-17023, exports `try_read_text`
- order 1032: `_start_offline_js_warmup` (function), lines 18644-18661, exports `_start_offline_js_warmup`

### `utils/http.py`

- order 123: `_URL_OPEN_ORIGINAL` (assignment), lines 4909-4909, exports `_URL_OPEN_ORIGINAL`
- order 124: `_HTTP_SSL_CONTEXT` (assignment), lines 4910-4910, exports `_HTTP_SSL_CONTEXT`
- order 151: `_shared_http_ssl_context` (function), lines 4974-4997, exports `_shared_http_ssl_context`
- order 152: `urlopen` (function), lines 4998-5007, exports `urlopen`
- order 822: `json_response_bytes` (function), lines 9814-9816, exports `json_response_bytes`
- order 823: `read_http_json_body` (function), lines 9817-9830, exports `read_http_json_body`
- order 824: `close_if_http_request_body_unread` (function), lines 9831-9844, exports `close_if_http_request_body_unread`

### `utils/json_utils.py`

- order 175: `JSON_FSYNC_ENABLED` (constant), lines 5279-5279, exports `JSON_FSYNC_ENABLED`
- order 821: `json_dumps` (function), lines 9810-9813, exports `json_dumps`
- order 899: `parse_tool_arguments` (function), lines 13540-13550, exports `parse_tool_arguments`
- order 900: `repair_truncated_json_object` (function), lines 13551-13605, exports `repair_truncated_json_object`
- order 901: `parse_tool_arguments_with_error` (function), lines 13606-13637, exports `parse_tool_arguments_with_error`
- order 902: `_is_valid_json_object` (function), lines 13638-13643, exports `_is_valid_json_object`
- order 903: `_scan_top_level_json_objects` (function), lines 13644-13667, exports `_scan_top_level_json_objects`
- order 904: `reconstruct_streamed_tool_args` (function), lines 13668-13712, exports `reconstruct_streamed_tool_args`
- order 925: `parse_json_object` (function), lines 14067-14073, exports `parse_json_object`
- order 926: `decode_model_json_object` (function), lines 14074-14108, exports `decode_model_json_object`
- order 928: `standard_model_json_object` (function), lines 14113-14176, exports `standard_model_json_object`
- order 929: `semantic_json_repair_request` (function), lines 14177-14193, exports `semantic_json_repair_request`
- order 930: `validate_semantic_json_repair` (function), lines 14194-14223, exports `validate_semantic_json_repair`
- order 932: `extract_json_object_from_text` (function), lines 14276-14300, exports `extract_json_object_from_text`
- order 1010: `_json_default_copy` (function), lines 17024-17030, exports `_json_default_copy`
- order 1011: `_read_json_file` (function), lines 17031-17052, exports `_read_json_file`
- order 1012: `_write_json_file` (function), lines 17053-17081, exports `_write_json_file`

### `utils/media.py`

- order 710: `_capability_probe_png_bytes` (function), lines 7068-7082, exports `_capability_probe_png_bytes`
- order 711: `_capability_probe_audio_bytes` (function), lines 7083-7094, exports `_capability_probe_audio_bytes`
- order 712: `_capability_probe_video_bytes` (function), lines 7095-7099, exports `_capability_probe_video_bytes`
- order 782: `guess_mime_from_name` (function), lines 9226-9230, exports `guess_mime_from_name`
- order 783: `_convert_image_to_safe_format` (function), lines 9231-9250, exports `_convert_image_to_safe_format`
- order 784: `guess_ext_from_mime` (function), lines 9251-9259, exports `guess_ext_from_mime`

### `utils/misc.py`

- order 785: `now_ts` (function), lines 9260-9262, exports `now_ts`
- order 786: `_benign_socket_log_lock` (assignment), lines 9263-9265, exports `_benign_socket_log_lock`
- order 787: `_benign_socket_log_state` (assignment), lines 9266-9266, exports `_benign_socket_log_state`
- order 789: `is_network_change_socket_error` (function), lines 9282-9306, exports `is_network_change_socket_error`
- order 790: `is_benign_socket_error` (function), lines 9307-9331, exports `is_benign_socket_error`
- order 791: `_socket_error_code` (function), lines 9332-9343, exports `_socket_error_code`
- order 792: `_log_benign_socket_error_limited` (function), lines 9344-9380, exports `_log_benign_socket_error_limited`
- order 793: `swallow_benign_socket_error` (function), lines 9381-9389, exports `swallow_benign_socket_error`
- order 794: `normalize_timeout_seconds` (function), lines 9390-9405, exports `normalize_timeout_seconds`
- order 795: `detect_local_lan_ip` (function), lines 9406-9417, exports `detect_local_lan_ip`
- order 796: `_LOCAL_LAN_IP_CACHE` (assignment), lines 9418-9419, exports `_LOCAL_LAN_IP_CACHE`
- order 797: `detect_local_lan_ip_cached` (function), lines 9420-9433, exports `detect_local_lan_ip_cached`
- order 798: `_NETWORK_CHANGE_STATE` (assignment), lines 9434-9439, exports `_NETWORK_CHANGE_STATE`
- order 799: `_network_change_lock` (assignment), lines 9440-9440, exports `_network_change_lock`
- order 800: `NETWORK_CHANGE_RECHECK_DELAYS` (constant), lines 9441-9442, exports `NETWORK_CHANGE_RECHECK_DELAYS`
- order 801: `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS` (constant), lines 9443-9443, exports `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS`
- order 802: `register_network_change_listeners` (function), lines 9444-9457, exports `register_network_change_listeners`
- order 803: `_network_change_urls` (function), lines 9458-9465, exports `_network_change_urls`
- order 804: `_network_change_watch` (function), lines 9466-9517, exports `_network_change_watch`
- order 805: `_report_network_change` (function), lines 9518-9537, exports `_report_network_change`
- order 825: `make_id` (function), lines 9845-9847, exports `make_id`
- order 826: `sanitize_profile_id` (function), lines 9848-9851, exports `sanitize_profile_id`
- order 1004: `user_id_from_ip` (function), lines 16576-16583, exports `user_id_from_ip`
- order 1008: `_meta_string_list` (function), lines 17000-17013, exports `_meta_string_list`
- order 1069: `_module_exists` (function), lines 20011-20016, exports `_module_exists`

### `utils/sqlite.py`

- order 70: `_ClosingSQLiteConnection` (class), lines 74-83, exports `_ClosingSQLiteConnection`
- order 71: `_connect_sqlite` (function), lines 84-117, exports `_connect_sqlite`
- order 1322: `sqlite_failure_diagnostics` (function), lines 146723-146807, exports `sqlite_failure_diagnostics`

### `utils/text.py`

- order 163: `MAX_TOOL_OUTPUT` (constant), lines 5267-5267, exports `MAX_TOOL_OUTPUT`
- order 514: `SOCKET_NOISE_LINE_PATTERNS` (constant), lines 6091-6096, exports `SOCKET_NOISE_LINE_PATTERNS`
- order 788: `filter_runtime_noise_lines` (function), lines 9267-9281, exports `filter_runtime_noise_lines`
- order 810: `safe_utf8_bytes` (function), lines 9663-9667, exports `safe_utf8_bytes`
- order 811: `escape_invalid_utf8_text` (function), lines 9668-9670, exports `escape_invalid_utf8_text`
- order 812: `sanitize_utf8_surrogates` (function), lines 9671-9684, exports `sanitize_utf8_surrogates`
- order 813: `decode_utf8_replace` (function), lines 9685-9689, exports `decode_utf8_replace`
- order 853: `trim` (function), lines 10452-10455, exports `trim`
- order 861: `is_synthetic_public_progress` (function), lines 10731-10750, exports `is_synthetic_public_progress`
- order 863: `display_clean` (function), lines 10803-10817, exports `display_clean`
- order 864: `short_title_from` (function), lines 10818-10836, exports `short_title_from`
- order 880: `_fmt_export_ts` (function), lines 12996-13006, exports `_fmt_export_ts`
- order 881: `_html_esc` (function), lines 13007-13010, exports `_html_esc`
- order 882: `_text_to_minimal_pdf` (function), lines 13011-13159, exports `_text_to_minimal_pdf`
- order 885: `normalize_embedded_newlines` (function), lines 13177-13186, exports `normalize_embedded_newlines`
- order 886: `_map_todo_status_token` (function), lines 13187-13225, exports `_map_todo_status_token`
- order 887: `_TODO_SHORT_ID_RE` (assignment), lines 13226-13233, exports `_TODO_SHORT_ID_RE`
- order 888: `_TODO_SHORT_ID_TAG_RE` (assignment), lines 13234-13234, exports `_TODO_SHORT_ID_TAG_RE`
- order 889: `normalize_todo_short_id` (function), lines 13235-13240, exports `normalize_todo_short_id`
- order 890: `strip_todo_short_id_tag` (function), lines 13241-13249, exports `strip_todo_short_id_tag`
- order 891: `split_todo_status_text` (function), lines 13250-13254, exports `split_todo_status_text`
- order 892: `split_todo_status_text_with_id` (function), lines 13255-13328, exports `split_todo_status_text_with_id`
- order 893: `extract_todo_rows_from_text` (function), lines 13329-13411, exports `extract_todo_rows_from_text`
- order 894: `decode_structured_todo_container` (function), lines 13412-13430, exports `decode_structured_todo_container`
- order 895: `infer_todo_status_from_text` (function), lines 13431-13439, exports `infer_todo_status_from_text`
- order 896: `split_structured_todo_content` (function), lines 13440-13495, exports `split_structured_todo_content`
- order 897: `is_todo_transport_metadata` (function), lines 13496-13509, exports `is_todo_transport_metadata`
- order 898: `normalize_work_text` (function), lines 13510-13539, exports `normalize_work_text`
- order 1035: `make_unified_diff` (function), lines 18707-18725, exports `make_unified_diff`
- order 1036: `_skip_row` (function), lines 18726-18731, exports `_skip_row`
- order 1037: `_row_is_hot` (function), lines 18732-18735, exports `_row_is_hot`
- order 1038: `_hotspot_index` (function), lines 18736-18759, exports `_hotspot_index`
- order 1039: `_compress_rows_keep_hotspot` (function), lines 18760-18809, exports `_compress_rows_keep_hotspot`
- order 1040: `_focused_diff_rows_from_opcodes` (function), lines 18810-18944, exports `_focused_diff_rows_from_opcodes`
- order 1041: `make_numbered_diff` (function), lines 18945-18977, exports `make_numbered_diff`
- order 1042: `render_numbered_diff_text` (function), lines 18978-18991, exports `render_numbered_diff_text`

### `web/admin_assets.py`

- order 1202: `ADMIN_INDEX_HTML` (constant), lines 108189-108515, exports `ADMIN_INDEX_HTML`
- order 1203: `ADMIN_CSS` (constant), lines 108516-108679, exports `ADMIN_CSS`
- order 1204: `ADMIN_JS` (constant), lines 108680-109211, exports `ADMIN_JS`

### `web/assets.py`

- order 1193: `INDEX_HTML` (constant), lines 101088-101463, exports `INDEX_HTML`
- order 1194: `APP_CSS` (constant), lines 101464-102415, exports `APP_CSS`
- order 1195: `APP_JS` (constant), lines 102416-107287, exports `APP_JS`
- order 1196: `APP_JS` (constant), lines 107288-107727, exports `APP_JS`
- order 1197: `APP_CSS` (constant), lines 107728-107746, exports `APP_CSS`
- order 1198: `APP_TS` (constant), lines 107747-107786, exports `APP_TS`

### `web/skills_assets.py`

- order 1199: `SKILLS_INDEX_HTML` (constant), lines 107787-107942, exports `SKILLS_INDEX_HTML`
- order 1200: `SKILLS_EXTRA_CSS` (constant), lines 107943-108042, exports `SKILLS_EXTRA_CSS`
- order 1201: `SKILLS_APP_JS` (constant), lines 108043-108188, exports `SKILLS_APP_JS`
