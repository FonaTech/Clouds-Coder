# Code_Structure Framework

## Overview

- Source snapshot: `Clouds_Coder.py` (1382 top-level statements)
- Generated source modules: 69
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
│   ├── logos.py
│   └── skills_assets.py
├── __init__.py
├── __main__.py
├── _imports.py
└── _runtime.py
```

## Module Summary

| Module | Statements | Exported names | Dependencies | Original line span |
| --- | ---: | ---: | --- | --- |
| `_imports.py` | 76 | 94 | — | 1–4910 |
| `admin/auth.py` | 3 | 3 | `admin/constants.py`, `utils/misc.py`, `utils/sqlite.py` | 16792–17634 |
| `admin/config.py` | 9 | 9 | `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/constants.py`, `llm/gate.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 18382–18915 |
| `admin/constants.py` | 17 | 16 | `web/logos.py` | 4917–130218 |
| `agent/background.py` | 1 | 1 | `agent/process.py`, `config/constants.py`, `ide/sandbox.py`, `utils/misc.py`, `utils/text.py` | 26450–27075 |
| `agent/bus.py` | 1 | 1 | `config/constants.py`, `utils/crypto.py`, `utils/misc.py` | 27076–27141 |
| `agent/context.py` | 2 | 2 | `agent/tools.py` | 5655–14309 |
| `agent/errors.py` | 1 | 1 | — | 13994–13997 |
| `agent/events.py` | 1 | 1 | — | 19642–19696 |
| `agent/evidence.py` | 2 | 2 | `utils/sqlite.py` | 33560–33899 |
| `agent/process.py` | 9 | 9 | `ide/sandbox.py`, `utils/errors.py`, `utils/misc.py`, `utils/text.py` | 6003–26449 |
| `agent/tasks.py` | 1 | 1 | `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py` | 25949–26083 |
| `agent/todo.py` | 1 | 1 | `config/constants.py`, `config/settings.py`, `utils/misc.py`, `utils/text.py` | 19697–20123 |
| `agent/tools.py` | 17 | 21 | `config/constants.py`, `config/settings.py`, `utils/text.py` | 19521–33027 |
| `agent/worktree.py` | 1 | 1 | `agent/process.py`, `agent/tasks.py`, `config/constants.py`, `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 27142–27354 |
| `app/context.py` | 1 | 1 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `agent/tools.py`, `app/services.py`, `collaboration/core.py`, `config/bootstrap.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/assets.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `ide/toolchains.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/driver.py`, `rag/assets.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `rag/store.py`, `server/http.py`, `session/manager.py`, `session/state.py`, `skills/provisioning.py`, `skills/store.py`, `skills/studio.py`, `utils/crypto.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/assets.py`, `web/skills_assets.py` | 130284–142185 |
| `app/main.py` | 2 | 1 | `admin/config.py`, `admin/constants.py`, `agent/tools.py`, `app/context.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/handler.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/service.py`, `rag/constants.py`, `server/http.py`, `server/rag_admin.py`, `server/skills.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 149308–151370 |
| `app/services.py` | 2 | 2 | `admin/constants.py`, `config/settings.py`, `skills/embedded.py`, `skills/store.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 142226–143444 |
| `collaboration/core.py` | 23 | 23 | `config/constants.py`, `utils/sqlite.py` | 1529–4770 |
| `collaboration/watcher.py` | 2 | 2 | `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 149215–149307 |
| `config/bootstrap.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `utils/json_utils.py`, `utils/misc.py` | 126–17347 |
| `config/constants.py` | 555 | 549 | `config/bootstrap.py`, `rag/constants.py`, `web/logos.py` | 1480–130213 |
| `config/paths.py` | 13 | 13 | `agent/process.py`, `utils/crypto.py`, `utils/text.py` | 4916–9972 |
| `config/settings.py` | 79 | 79 | `agent/tools.py`, `config/constants.py`, `config/paths.py`, `ide/preview.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/constants.py`, `skills/provisioning.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7597–32215 |
| `ide/assets.py` | 11 | 3 | `web/logos.py` | 127077–128284 |
| `ide/auth.py` | 2 | 2 | `admin/auth.py`, `admin/constants.py`, `config/constants.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 17635–18366 |
| `ide/errors.py` | 2 | 2 | — | 18367–18381 |
| `ide/events.py` | 1 | 1 | `config/constants.py`, `utils/text.py` | 10937–10999 |
| `ide/handler.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `session/manager.py`, `session/state.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 146781–148437 |
| `ide/preview.py` | 12 | 12 | `config/constants.py`, `utils/text.py` | 19201–19641 |
| `ide/sandbox.py` | 21 | 21 | `agent/process.py`, `utils/misc.py` | 9794–33559 |
| `ide/toolchains.py` | 7 | 7 | — | 6391–130283 |
| `llm/client.py` | 2 | 2 | `agent/context.py`, `agent/tools.py`, `config/constants.py`, `config/settings.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 28745–32121 |
| `llm/constants.py` | 24 | 24 | — | 4914–14680 |
| `llm/gate.py` | 22 | 22 | `config/constants.py`, `config/settings.py`, `llm/client.py`, `utils/misc.py`, `utils/text.py` | 5797–29222 |
| `llm/utils.py` | 52 | 52 | `agent/context.py`, `agent/process.py`, `config/settings.py`, `llm/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 13910–15797 |
| `mcp/constants.py` | 8 | 8 | — | 5286–27390 |
| `mcp/driver.py` | 13 | 13 | `mcp/constants.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 27391–28744 |
| `mcp/service.py` | 1 | 1 | `app/context.py`, `config/constants.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py`, `web/logos.py` | 148910–149129 |
| `rag/assets.py` | 8 | 6 | `web/logos.py` | 124446–127076 |
| `rag/constants.py` | 77 | 77 | — | 5282–117400 |
| `rag/index.py` | 5 | 5 | `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `utils/misc.py`, `utils/text.py` | 117425–124066 |
| `rag/ingestion.py` | 13 | 13 | `config/constants.py`, `config/settings.py`, `rag/constants.py`, `rag/parsers.py`, `rag/store.py`, `session/state.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 116747–124445 |
| `rag/parsers.py` | 31 | 31 | `agent/process.py`, `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/text.py` | 116370–118596 |
| `rag/store.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `ide/preview.py`, `rag/constants.py`, `rag/index.py`, `rag/ingestion.py`, `rag/parsers.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 120292–124357 |
| `rag/web_search.py` | 15 | 15 | `config/constants.py`, `config/paths.py`, `rag/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 11034–13192 |
| `server/http.py` | 17 | 17 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `app/context.py`, `collaboration/core.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/auth.py`, `ide/handler.py`, `ide/preview.py`, `llm/gate.py`, `llm/utils.py`, `server/rag_admin.py`, `session/manager.py`, `session/state.py`, `skills/studio.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/admin_assets.py`, `web/logos.py` | 7760–148909 |
| `server/rag_admin.py` | 3 | 3 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `rag/constants.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 146109–146780 |
| `server/skills.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/gate.py`, `session/manager.py`, `skills/provisioning.py`, `skills/studio.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 145459–146108 |
| `session/manager.py` | 2 | 2 | `agent/process.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/store.py`, `session/state.py`, `skills/store.py`, `utils/crypto.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 8964–102944 |
| `session/state.py` | 1 | 1 | `admin/constants.py`, `agent/background.py`, `agent/bus.py`, `agent/context.py`, `agent/errors.py`, `agent/events.py`, `agent/evidence.py`, `agent/process.py`, `agent/tasks.py`, `agent/todo.py`, `agent/tools.py`, `agent/worktree.py`, `collaboration/core.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/driver.py`, `rag/constants.py`, `rag/parsers.py`, `rag/web_search.py`, `server/http.py`, `skills/provisioning.py`, `skills/store.py`, `utils/compress.py`, `utils/crypto.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 33900–100296 |
| `skills/embedded.py` | 10 | 10 | — | 20124–23923 |
| `skills/provisioning.py` | 26 | 26 | `config/paths.py`, `skills/embedded.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py` | 20150–23886 |
| `skills/store.py` | 3 | 3 | `config/constants.py`, `config/settings.py`, `llm/utils.py`, `skills/embedded.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 6410–25948 |
| `skills/studio.py` | 5 | 5 | `agent/process.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 128310–130207 |
| `utils/compress.py` | 2 | 2 | — | 13357–13373 |
| `utils/crypto.py` | 1 | 1 | `utils/json_utils.py` | 16825–16978 |
| `utils/errors.py` | 2 | 2 | — | 13990–26089 |
| `utils/files.py` | 29 | 29 | `config/constants.py`, `config/paths.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7516–18870 |
| `utils/http.py` | 7 | 7 | `utils/json_utils.py`, `utils/text.py` | 4911–9948 |
| `utils/json_utils.py` | 17 | 17 | `utils/text.py` | 5281–17289 |
| `utils/media.py` | 6 | 6 | — | 7134–9363 |
| `utils/misc.py` | 25 | 25 | `config/constants.py` | 9364–20225 |
| `utils/sqlite.py` | 3 | 3 | — | 76–149214 |
| `utils/text.py` | 36 | 36 | `config/constants.py` | 5269–19200 |
| `web/admin_assets.py` | 4 | 3 | `web/logos.py` | 110410–111435 |
| `web/assets.py` | 9 | 4 | `web/logos.py` | 103053–110004 |
| `web/logos.py` | 8 | 8 | — | 102945–103052 |
| `web/skills_assets.py` | 4 | 3 | `web/logos.py` | 110005–110409 |

## Source Mapping

### `_imports.py`

- order 0: `_import_5` (import), lines 1-5, exports `annotations`
- order 1: `_import_7` (import), lines 6-7, exports `argparse`
- order 2: `_import_8` (import), lines 8-8, exports `ast`
- order 3: `_import_9` (import), lines 9-9, exports `base64`
- order 4: `_import_10` (import), lines 10-10, exports `concurrent`
- order 5: `_import_11` (import), lines 11-11, exports `contextlib`
- order 6: `_import_12` (import), lines 12-12, exports `copy`
- order 7: `_import_13` (import), lines 13-13, exports `csv`
- order 8: `_import_14` (import), lines 14-14, exports `ctypes`
- order 9: `_import_15` (import), lines 15-15, exports `difflib`
- order 10: `_import_16` (import), lines 16-16, exports `errno`
- order 11: `_import_17` (import), lines 17-17, exports `fnmatch`
- order 12: `_import_18` (import), lines 18-18, exports `hashlib`
- order 13: `_import_19` (import), lines 19-19, exports `hmac`
- order 14: `_import_20` (import), lines 20-20, exports `html`
- order 15: `_import_21` (import), lines 21-21, exports `importlib`
- order 16: `_import_22` (import), lines 22-22, exports `io`
- order 17: `_import_23` (import), lines 23-23, exports `ipaddress`
- order 18: `_import_24` (import), lines 24-24, exports `json`
- order 19: `_import_25` (import), lines 25-25, exports `locale`
- order 20: `_import_26` (import), lines 26-26, exports `math`
- order 21: `_import_27` (import), lines 27-27, exports `mimetypes`
- order 22: `_import_28` (import), lines 28-28, exports `multiprocessing`
- order 23: `_import_29` (import), lines 29-29, exports `os`
- order 24: `_import_30` (import), lines 30-30, exports `platform`
- order 25: `_import_31` (import), lines 31-31, exports `posixpath`
- order 26: `_import_32` (import), lines 32-32, exports `queue`
- order 27: `_import_33` (import), lines 33-33, exports `random`
- order 28: `_import_34` (import), lines 34-34, exports `re`
- order 29: `_import_35` (import), lines 35-35, exports `secrets`
- order 30: `_import_36` (import), lines 36-36, exports `select`
- order 31: `_import_37` (import), lines 37-37, exports `selectors`
- order 32: `_import_38` (import), lines 38-38, exports `shlex`
- order 33: `_import_39` (import), lines 39-39, exports `shutil`
- order 34: `_import_40` (import), lines 40-40, exports `signal`
- order 35: `_import_41` (import), lines 41-41, exports `socket`
- order 36: `_import_42` (import), lines 42-42, exports `sqlite3`
- order 37: `_import_43` (import), lines 43-43, exports `ssl`
- order 38: `_import_44` (import), lines 44-44, exports `stat`
- order 39: `_import_45` (import), lines 45-45, exports `struct`
- order 40: `_import_46` (import), lines 46-46, exports `subprocess`
- order 41: `_import_47` (import), lines 47-47, exports `sys`
- order 42: `_import_48` (import), lines 48-48, exports `tarfile`
- order 43: `_import_49` (import), lines 49-49, exports `tempfile`
- order 44: `_import_50` (import), lines 50-50, exports `threading`
- order 45: `_import_51` (import), lines 51-51, exports `time`
- order 46: `_import_52` (import), lines 52-52, exports `traceback`
- order 47: `_import_53` (import), lines 53-53, exports `unicodedata`
- order 48: `_import_54` (import), lines 54-54, exports `robotparser`
- order 49: `_import_55` (import), lines 55-55, exports `uuid`
- order 50: `_import_56` (import), lines 56-56, exports `ET`
- order 51: `_import_57` (import), lines 57-57, exports `zipfile`
- order 52: `_import_58` (import), lines 58-58, exports `zlib`
- order 53: `_import_59` (import), lines 59-59, exports `Counter`, `defaultdict`, `deque`
- order 54: `_import_60` (import), lines 60-60, exports `Iterable`
- order 55: `_import_61` (import), lines 61-61, exports `asdict`, `dataclass`
- order 56: `_import_62` (import), lines 62-62, exports `dataclass_field`
- order 57: `_import_63` (import), lines 63-63, exports `datetime`, `timedelta`, `timezone`
- order 58: `_import_64` (import), lines 64-64, exports `parsedate_to_datetime`
- order 59: `_import_65` (import), lines 65-65, exports `HTMLParser`
- order 60: `_import_66` (import), lines 66-66, exports `HTTPStatus`
- order 61: `_import_67` (import), lines 67-67, exports `IncompleteRead`
- order 62: `_import_68` (import), lines 68-68, exports `SimpleCookie`
- order 63: `_import_69` (import), lines 69-69, exports `BaseHTTPRequestHandler`, `ThreadingHTTPServer`
- order 64: `_import_70` (import), lines 70-70, exports `Path`, `PurePosixPath`
- order 65: `_import_71` (import), lines 71-71, exports `Any`
- order 66: `_import_72` (import), lines 72-72, exports `HTTPError`, `URLError`
- order 67: `_import_73` (import), lines 73-73, exports `parse_qs`, `quote`, `unquote`, `urljoin`, `urlparse`, `urlunparse`
- order 68: `_import_74` (import), lines 74-74, exports `Request`, `urlopen`
- order 69: `_import_75` (import), lines 75-75, exports `ZoneInfo`
- order 72: `_try_import_122` (import), lines 120-125, exports `_AESGCM`
- order 77: `_import_1483` (import), lines 1482-1487, exports `EVOLUTION_MODES`, `LiquidKernelControlPlane`, `LiquidKernelError`
- order 79: `_import_1508` (import), lines 1504-1510, exports `_LiquidKernelRegistry`
- order 120: `_try_import_4894` (import), lines 4892-4901, exports `_fcntl`, `_pty`, `_termios`
- order 121: `_try_import_4903` (import), lines 4902-4906, exports `_certifi`
- order 122: `_try_import_4907` (import), lines 4907-4910, exports `_yaml`

### `admin/auth.py`

- order 1040: `trusted_client_ip` (function), lines 16792-16824, exports `trusted_client_ip`
- order 1054: `AdminAuthError` (class), lines 17348-17355, exports `AdminAuthError`
- order 1055: `AdminAuthStore` (class), lines 17356-17634, exports `AdminAuthStore`

### `admin/config.py`

- order 1060: `_admin_config_schema` (function), lines 18382-18506, exports `_admin_config_schema`
- order 1061: `_admin_factory_config` (function), lines 18507-18510, exports `_admin_factory_config`
- order 1062: `_admin_upgrade_stored_config` (function), lines 18511-18527, exports `_admin_upgrade_stored_config`
- order 1063: `_admin_coerce_config` (function), lines 18528-18683, exports `_admin_coerce_config`
- order 1064: `_admin_config_to_argv` (function), lines 18684-18724, exports `_admin_config_to_argv`
- order 1065: `_admin_restart_probe_url` (function), lines 18725-18740, exports `_admin_restart_probe_url`
- order 1066: `_admin_supervised_restart` (function), lines 18741-18852, exports `_admin_supervised_restart`
- order 1068: `_admin_argparse_defaults` (function), lines 18871-18894, exports `_admin_argparse_defaults`
- order 1069: `_admin_config_from_namespace` (function), lines 18895-18915, exports `_admin_config_from_namespace`

### `admin/constants.py`

- order 129: `ADMIN_STATE_DIRNAME` (constant), lines 4917-4917, exports `ADMIN_STATE_DIRNAME`
- order 130: `ADMIN_CONFIG_FILENAME` (constant), lines 4918-4918, exports `ADMIN_CONFIG_FILENAME`
- order 131: `ADMIN_APPS_FILENAME` (constant), lines 4919-4919, exports `ADMIN_APPS_FILENAME`
- order 132: `ADMIN_TELEMETRY_FILENAME` (constant), lines 4920-4920, exports `ADMIN_TELEMETRY_FILENAME`
- order 133: `ADMIN_AUTH_FILENAME` (constant), lines 4921-4921, exports `ADMIN_AUTH_FILENAME`
- order 143: `ADMIN_MAX_APP_SKILLS` (constant), lines 4968-4968, exports `ADMIN_MAX_APP_SKILLS`
- order 144: `ADMIN_MAX_APP_CAPSULE_CHARS` (constant), lines 4969-4969, exports `ADMIN_MAX_APP_CAPSULE_CHARS`
- order 145: `ADMIN_MAX_APP_RESOURCE_FILES` (constant), lines 4970-4970, exports `ADMIN_MAX_APP_RESOURCE_FILES`
- order 146: `ADMIN_MAX_APP_RESOURCE_BYTES` (constant), lines 4971-4971, exports `ADMIN_MAX_APP_RESOURCE_BYTES`
- order 147: `ADMIN_APP_INLINE_BLOB_BYTES` (constant), lines 4972-4972, exports `ADMIN_APP_INLINE_BLOB_BYTES`
- order 148: `ADMIN_AUTH_SESSION_TTL_SECONDS` (constant), lines 4973-4973, exports `ADMIN_AUTH_SESSION_TTL_SECONDS`
- order 149: `ADMIN_AUTH_PASSWORD_ITERATIONS` (constant), lines 4974-4974, exports `ADMIN_AUTH_PASSWORD_ITERATIONS`
- order 150: `ADMIN_AUTH_MAX_ACTIVE_SESSIONS` (constant), lines 4975-4975, exports `ADMIN_AUTH_MAX_ACTIVE_SESSIONS`
- order 1357: `ADMIN_SKILLS_REVIEW_HTML` (constant), lines 130214-130215, exports `ADMIN_SKILLS_REVIEW_HTML`
- order 1358: `ADMIN_SKILLS_REVIEW_HTML` (constant), lines 130216-130216, exports `ADMIN_SKILLS_REVIEW_HTML`
- order 1359: `ADMIN_SKILLS_REVIEW_CSS` (constant), lines 130217-130217, exports `ADMIN_SKILLS_REVIEW_CSS`
- order 1360: `ADMIN_SKILLS_REVIEW_JS` (constant), lines 130218-130218, exports `ADMIN_SKILLS_REVIEW_JS`

### `agent/background.py`

- order 1141: `BackgroundManager` (class), lines 26450-27075, exports `BackgroundManager`

### `agent/bus.py`

- order 1142: `MessageBus` (class), lines 27076-27141, exports `MessageBus`

### `agent/context.py`

- order 346: `_READ_DISPATCH_CONTEXT` (assignment), lines 5655-5658, exports `_READ_DISPATCH_CONTEXT`
- order 962: `compact_successful_write_history` (function), lines 14306-14309, exports `compact_successful_write_history`

### `agent/errors.py`

- order 947: `CircuitBreakerTriggered` (class), lines 13994-13997, exports `CircuitBreakerTriggered`

### `agent/events.py`

- order 1097: `EventHub` (class), lines 19642-19696, exports `EventHub`

### `agent/evidence.py`

- order 1224: `EvidenceRetrievalController` (class), lines 33560-33896, exports `EvidenceRetrievalController`
- order 1225: `_EVIDENCE_CONTROLLER_INIT_LOCK` (assignment), lines 33897-33899, exports `_EVIDENCE_CONTROLLER_INIT_LOCK`

### `agent/process.py`

- order 463: `_TOOL_CANCEL_LOCAL` (assignment), lines 6003-6006, exports `_TOOL_CANCEL_LOCAL`
- order 464: `_TOOL_ORPHAN_LOCK` (assignment), lines 6007-6007, exports `_TOOL_ORPHAN_LOCK`
- order 845: `subprocess_text_encodings` (function), lines 9812-9833, exports `subprocess_text_encodings`
- order 846: `decode_subprocess_bytes` (function), lines 9834-9860, exports `decode_subprocess_bytes`
- order 847: `run_subprocess_text` (function), lines 9861-9883, exports `run_subprocess_text`
- order 848: `windows_utf8_shell_command` (function), lines 9884-9890, exports `windows_utf8_shell_command`
- order 849: `shell_process_invocation` (function), lines 9891-9901, exports `shell_process_invocation`
- order 850: `join_shell_task_command` (function), lines 9902-9913, exports `join_shell_task_command`
- order 1140: `UserProcessManager` (class), lines 26090-26449, exports `UserProcessManager`

### `agent/tasks.py`

- order 1138: `TaskManager` (class), lines 25949-26083, exports `TaskManager`

### `agent/todo.py`

- order 1098: `TodoManager` (class), lines 19697-20123, exports `TodoManager`

### `agent/tools.py`

- order 1092: `_ask_user_option_rows` (function), lines 19521-19554, exports `_ask_user_option_rows`
- order 1093: `_ask_user_option_value` (function), lines 19555-19560, exports `_ask_user_option_value`
- order 1185: `tool_def` (function), lines 32122-32135, exports `tool_def`
- order 1190: `bash_operation_is_observation` (function), lines 32216-32219, exports `bash_operation_is_observation`
- order 1191: `bash_operation_is_marked_observation` (function), lines 32220-32224, exports `bash_operation_is_marked_observation`
- order 1192: `TOOLS` (constant), lines 32225-32863, exports `TOOLS`
- order 1193: `TOOL_REQUIRED_ARGS` (constant), lines 32864-32865, exports `TOOL_REQUIRED_ARGS`
- order 1194: `TOOL_SPEC_BY_NAME` (constant), lines 32866-32866, exports `TOOL_SPEC_BY_NAME`
- order 1195: `_for_32867` (statement), lines 32867-32876, exports `_tool`, `_fn`, `_name`, `_required`
- order 1196: `TOOL_NAME_FUZZY_MAP` (constant), lines 32877-32878, exports `TOOL_NAME_FUZZY_MAP`
- order 1197: `_for_32879` (statement), lines 32879-32882, exports `_name`, `_key`
- order 1198: `_for_32884` (statement), lines 32883-32900, exports `_alias`, `_target`
- order 1199: `is_todo_resume_tool_name` (function), lines 32901-32917, exports `is_todo_resume_tool_name`
- order 1200: `canonicalize_tool_name` (function), lines 32918-32936, exports `canonicalize_tool_name`
- order 1201: `filter_tool_specs_for_runtime` (function), lines 32937-32952, exports `filter_tool_specs_for_runtime`
- order 1202: `DEVELOPER_TOOL_DROP` (constant), lines 32953-32963, exports `DEVELOPER_TOOL_DROP`
- order 1203: `AGENT_TOOL_ALLOWLIST` (constant), lines 32964-33027, exports `AGENT_TOOL_ALLOWLIST`

### `agent/worktree.py`

- order 1143: `WorktreeManager` (class), lines 27142-27354, exports `WorktreeManager`

### `app/context.py`

- order 1364: `AppContext` (class), lines 130284-142185, exports `AppContext`

### `app/main.py`

- order 1380: `main` (function), lines 149308-151367, exports `main`
- order 1381: `_main_guard_151369` (main_guard), lines 151368-151370, exports —

### `app/services.py`

- order 1366: `TelemetryStore` (class), lines 142226-142634, exports `TelemetryStore`
- order 1367: `ApplicationRegistry` (class), lines 142635-143444, exports `ApplicationRegistry`

### `collaboration/core.py`

- order 94: `_now` (function), lines 1529-1532, exports `_now`
- order 95: `_json` (function), lines 1533-1536, exports `_json`
- order 96: `_load_json` (function), lines 1537-1543, exports `_load_json`
- order 97: `_b64_token` (function), lines 1544-1547, exports `_b64_token`
- order 98: `_branch_label` (function), lines 1548-1556, exports `_branch_label`
- order 99: `_digest` (function), lines 1557-1560, exports `_digest`
- order 100: `_password_hash` (function), lines 1561-1564, exports `_password_hash`
- order 101: `_normalize_ip` (function), lines 1565-1574, exports `_normalize_ip`
- order 102: `_normalize_name` (function), lines 1575-1581, exports `_normalize_name`
- order 103: `_COLLAB_PUBLIC_SECRET_PATTERNS` (assignment), lines 1582-1593, exports `_COLLAB_PUBLIC_SECRET_PATTERNS`
- order 104: `_collaboration_public_text` (function), lines 1594-1624, exports `_collaboration_public_text`
- order 105: `_collaboration_task_objective` (function), lines 1625-1649, exports `_collaboration_task_objective`
- order 106: `_collaboration_task_title` (function), lines 1650-1657, exports `_collaboration_task_title`
- order 107: `_collaboration_task_key` (function), lines 1658-1664, exports `_collaboration_task_key`
- order 108: `_collaboration_plan_steps` (function), lines 1665-1683, exports `_collaboration_plan_steps`
- order 109: `CollaborationError` (class), lines 1684-1691, exports `CollaborationError`
- order 110: `CollaborationPrincipal` (class), lines 1692-1702, exports `CollaborationPrincipal`
- order 111: `_normalize_operation` (function), lines 1703-1736, exports `_normalize_operation`
- order 112: `operation_input_length` (function), lines 1737-1740, exports `operation_input_length`
- order 113: `apply_text_operation` (function), lines 1741-1763, exports `apply_text_operation`
- order 114: `transform_text_operation` (function), lines 1764-1840, exports `transform_text_operation`
- order 115: `CollaborationStore` (class), lines 1841-4556, exports `CollaborationStore`
- order 116: `CollaborationWriteCoordinator` (class), lines 4557-4770, exports `CollaborationWriteCoordinator`

### `collaboration/watcher.py`

- order 1378: `collaboration_file_watcher_loop` (function), lines 149215-149289, exports `collaboration_file_watcher_loop`
- order 1379: `collaboration_watcher_health` (function), lines 149290-149307, exports `collaboration_watcher_health`

### `config/bootstrap.py`

- order 73: `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64` (assignment), lines 126-1362, exports `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64`
- order 74: `sync_embedded_liquid_kernel_bundle` (function), lines 1363-1386, exports `sync_embedded_liquid_kernel_bundle`
- order 75: `_ensure_embedded_liquid_kernel_package` (function), lines 1387-1479, exports `_ensure_embedded_liquid_kernel_package`
- order 78: `_ensure_liquid_kernel_sqlite_lifecycle` (function), lines 1488-1503, exports `_ensure_liquid_kernel_sqlite_lifecycle`
- order 1051: `_liquid_kernel_history_present` (function), lines 17299-17303, exports `_liquid_kernel_history_present`
- order 1052: `prepare_liquid_kernel_runtime` (function), lines 17304-17333, exports `prepare_liquid_kernel_runtime`
- order 1053: `_persist_liquid_kernel_bootstrap` (function), lines 17334-17347, exports `_persist_liquid_kernel_bootstrap`

### `config/constants.py`

- order 76: `LIQUID_KERNEL_PACKAGE_STATUS` (constant), lines 1480-1481, exports `LIQUID_KERNEL_PACKAGE_STATUS`
- order 80: `_call_ensure_liquid_kernel_sqlite_lifecycle_1512` (expression), lines 1511-1512, exports —
- order 81: `COLLAB_DB_FILENAME` (constant), lines 1513-1516, exports `COLLAB_DB_FILENAME`
- order 82: `COLLAB_SESSION_TTL_SECONDS` (constant), lines 1517-1517, exports `COLLAB_SESSION_TTL_SECONDS`
- order 83: `COLLAB_PRESENCE_TTL_SECONDS` (constant), lines 1518-1518, exports `COLLAB_PRESENCE_TTL_SECONDS`
- order 84: `COLLAB_PASSWORD_ITERATIONS` (constant), lines 1519-1519, exports `COLLAB_PASSWORD_ITERATIONS`
- order 85: `COLLAB_MAX_AVATAR_BYTES` (constant), lines 1520-1520, exports `COLLAB_MAX_AVATAR_BYTES`
- order 86: `COLLAB_MAX_TEXT_BYTES` (constant), lines 1521-1521, exports `COLLAB_MAX_TEXT_BYTES`
- order 87: `COLLAB_DELETE_RETENTION_DAYS` (constant), lines 1522-1522, exports `COLLAB_DELETE_RETENTION_DAYS`
- order 88: `COLLAB_EVENT_RETENTION` (constant), lines 1523-1523, exports `COLLAB_EVENT_RETENTION`
- order 89: `COLLAB_AGENT_STALE_SECONDS` (constant), lines 1524-1524, exports `COLLAB_AGENT_STALE_SECONDS`
- order 90: `COLLAB_AGENT_HEARTBEAT_INTERVAL_SECONDS` (constant), lines 1525-1525, exports `COLLAB_AGENT_HEARTBEAT_INTERVAL_SECONDS`
- order 91: `COLLAB_EXTERNAL_WRITE_SETTLE_SECONDS` (constant), lines 1526-1526, exports `COLLAB_EXTERNAL_WRITE_SETTLE_SECONDS`
- order 92: `COLLAB_EXTERNAL_WRITE_CONFIRMATIONS` (constant), lines 1527-1527, exports `COLLAB_EXTERNAL_WRITE_CONFIRMATIONS`
- order 93: `COLLAB_SCHEMA_VERSION` (constant), lines 1528-1528, exports `COLLAB_SCHEMA_VERSION`
- order 117: `COLLAB_INDEX_HTML` (constant), lines 4771-4842, exports `COLLAB_INDEX_HTML`
- order 118: `COLLAB_CSS` (constant), lines 4843-4850, exports `COLLAB_CSS`
- order 119: `COLLAB_JS` (constant), lines 4851-4891, exports `COLLAB_JS`
- order 125: `APP_VERSION` (constant), lines 4913-4913, exports `APP_VERSION`
- order 134: `IDE_AUTH_FILENAME` (constant), lines 4922-4922, exports `IDE_AUTH_FILENAME`
- order 135: `IDE_AUTH_SESSION_TTL_SECONDS` (constant), lines 4923-4923, exports `IDE_AUTH_SESSION_TTL_SECONDS`
- order 136: `IDE_AUTH_MAX_ACTIVE_SESSIONS` (constant), lines 4924-4924, exports `IDE_AUTH_MAX_ACTIVE_SESSIONS`
- order 137: `IDE_DEVICE_SECRET_MIN_BYTES` (constant), lines 4925-4925, exports `IDE_DEVICE_SECRET_MIN_BYTES`
- order 138: `IDE_DEVICE_LABEL_MAX_CHARS` (constant), lines 4926-4926, exports `IDE_DEVICE_LABEL_MAX_CHARS`
- order 139: `IDE_DEVICE_PAIRING_TTL_SECONDS` (constant), lines 4927-4927, exports `IDE_DEVICE_PAIRING_TTL_SECONDS`
- order 140: `IDE_WORKBENCH_STATE_FILENAME` (constant), lines 4928-4928, exports `IDE_WORKBENCH_STATE_FILENAME`
- order 141: `IDE_PROMPT_ENHANCEMENT_BUDGETS` (constant), lines 4929-4966, exports `IDE_PROMPT_ENHANCEMENT_BUDGETS`
- order 142: `IDE_EXTENSIONS_DIRNAME` (constant), lines 4967-4967, exports `IDE_EXTENSIONS_DIRNAME`
- order 164: `LONG_OUTPUT_MODEL_PAGE_CHARS` (constant), lines 5270-5270, exports `LONG_OUTPUT_MODEL_PAGE_CHARS`
- order 165: `LONG_OUTPUT_UI_PAGE_CHARS` (constant), lines 5271-5271, exports `LONG_OUTPUT_UI_PAGE_CHARS`
- order 166: `LONG_OUTPUT_UI_PREVIEW_MAX_PAGES` (constant), lines 5272-5272, exports `LONG_OUTPUT_UI_PREVIEW_MAX_PAGES`
- order 167: `LONG_OUTPUT_LISTING_OFFLOAD_CHARS` (constant), lines 5273-5273, exports `LONG_OUTPUT_LISTING_OFFLOAD_CHARS`
- order 168: `LONG_OUTPUT_READ_PAGE_LINES` (constant), lines 5274-5274, exports `LONG_OUTPUT_READ_PAGE_LINES`
- order 169: `LONG_OUTPUT_READ_PAGE_MAX_CHARS` (constant), lines 5275-5275, exports `LONG_OUTPUT_READ_PAGE_MAX_CHARS`
- order 170: `LONG_OUTPUT_TEMP_MAX_FILES` (constant), lines 5276-5276, exports `LONG_OUTPUT_TEMP_MAX_FILES`
- order 171: `READ_FILE_DEFAULT_MAX_CHARS` (constant), lines 5277-5277, exports `READ_FILE_DEFAULT_MAX_CHARS`
- order 172: `READ_FILE_HARD_MAX_CHARS` (constant), lines 5278-5278, exports `READ_FILE_HARD_MAX_CHARS`
- order 173: `READ_FILE_OVERVIEW_HEAD_LINES` (constant), lines 5279-5279, exports `READ_FILE_OVERVIEW_HEAD_LINES`
- order 174: `READ_FILE_SEARCH_MAX_MATCHES` (constant), lines 5280-5280, exports `READ_FILE_SEARCH_MAX_MATCHES`
- order 179: `CODE_ADMIN_PORT_OFFSET` (constant), lines 5285-5285, exports `CODE_ADMIN_PORT_OFFSET`
- order 181: `IDE_PORT_OFFSET` (constant), lines 5287-5290, exports `IDE_PORT_OFFSET`
- order 182: `IDE_DEFAULT_PORT` (constant), lines 5291-5291, exports `IDE_DEFAULT_PORT`
- order 183: `COLLAB_PORT_OFFSET` (constant), lines 5292-5292, exports `COLLAB_PORT_OFFSET`
- order 185: `DEFAULT_WEB_SEARCH_ENABLED` (constant), lines 5294-5294, exports `DEFAULT_WEB_SEARCH_ENABLED`
- order 190: `DEFAULT_USER_MEMORY_MODE` (constant), lines 5299-5299, exports `DEFAULT_USER_MEMORY_MODE`
- order 198: `AGENT_WEB_SEARCH_USER_AGENT` (constant), lines 5310-5310, exports `AGENT_WEB_SEARCH_USER_AGENT`
- order 199: `AGENT_WEB_SEARCH_DEFAULT_MAX_RESULTS` (constant), lines 5311-5311, exports `AGENT_WEB_SEARCH_DEFAULT_MAX_RESULTS`
- order 200: `AGENT_WEB_SEARCH_DEFAULT_MAX_PAGES` (constant), lines 5312-5312, exports `AGENT_WEB_SEARCH_DEFAULT_MAX_PAGES`
- order 201: `AGENT_WEB_SEARCH_HARD_MAX_PAGES` (constant), lines 5313-5313, exports `AGENT_WEB_SEARCH_HARD_MAX_PAGES`
- order 202: `AGENT_WEB_SEARCH_DEFAULT_DEPTH` (constant), lines 5314-5314, exports `AGENT_WEB_SEARCH_DEFAULT_DEPTH`
- order 203: `AGENT_WEB_SEARCH_HARD_DEPTH` (constant), lines 5315-5315, exports `AGENT_WEB_SEARCH_HARD_DEPTH`
- order 204: `AGENT_WEB_SEARCH_FETCH_TIMEOUT` (constant), lines 5316-5316, exports `AGENT_WEB_SEARCH_FETCH_TIMEOUT`
- order 205: `AGENT_WEB_SEARCH_TOOL_SOFT_TIMEOUT` (constant), lines 5317-5317, exports `AGENT_WEB_SEARCH_TOOL_SOFT_TIMEOUT`
- order 206: `AGENT_WEB_SEARCH_MAX_PAGE_BYTES` (constant), lines 5318-5318, exports `AGENT_WEB_SEARCH_MAX_PAGE_BYTES`
- order 207: `AGENT_WEB_SEARCH_MAX_TEXT_CHARS` (constant), lines 5319-5319, exports `AGENT_WEB_SEARCH_MAX_TEXT_CHARS`
- order 208: `AGENT_WEB_SEARCH_PUBLIC_DISCOVERY_ENABLED` (constant), lines 5320-5322, exports `AGENT_WEB_SEARCH_PUBLIC_DISCOVERY_ENABLED`
- order 209: `AGENT_WEB_SEARCH_PUBLIC_FEED_URL` (constant), lines 5323-5323, exports `AGENT_WEB_SEARCH_PUBLIC_FEED_URL`
- order 210: `AGENT_WEB_SEARCH_PUBLIC_FEED_MAX_BYTES` (constant), lines 5324-5324, exports `AGENT_WEB_SEARCH_PUBLIC_FEED_MAX_BYTES`
- order 211: `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_NODES` (constant), lines 5325-5325, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_NODES`
- order 212: `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_EDGES` (constant), lines 5326-5326, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_MAX_EDGES`
- order 213: `AGENT_WEB_SEARCH_LOCAL_GRAPH_EDGE_SCAN_MULTIPLIER` (constant), lines 5327-5327, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_EDGE_SCAN_MULTIPLIER`
- order 214: `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_ITERATIONS` (constant), lines 5328-5328, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_ITERATIONS`
- order 215: `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_DAMPING` (constant), lines 5329-5329, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_PAGERANK_DAMPING`
- order 216: `AGENT_WEB_SEARCH_LOCAL_GRAPH_AUTHORITY_BONUS_MAX` (constant), lines 5330-5330, exports `AGENT_WEB_SEARCH_LOCAL_GRAPH_AUTHORITY_BONUS_MAX`
- order 226: `CODE_CHUNK_CHARS` (constant), lines 5352-5352, exports `CODE_CHUNK_CHARS`
- order 227: `CODE_CHUNK_OVERLAP` (constant), lines 5353-5353, exports `CODE_CHUNK_OVERLAP`
- order 228: `CODE_MAX_CHUNKS_PER_DOC` (constant), lines 5354-5354, exports `CODE_MAX_CHUNKS_PER_DOC`
- order 229: `CODE_SOURCE_ANALYSIS_MAX_CHARS` (constant), lines 5355-5364, exports `CODE_SOURCE_ANALYSIS_MAX_CHARS`
- order 270: `CODE_IMPORT_WORKER_COUNT` (constant), lines 5433-5436, exports `CODE_IMPORT_WORKER_COUNT`
- order 272: `CODE_PARSE_TIMEOUT_SECONDS` (constant), lines 5441-5444, exports `CODE_PARSE_TIMEOUT_SECONDS`
- order 273: `DEFAULT_CONTEXT_TOKEN_LIMIT` (constant), lines 5445-5445, exports `DEFAULT_CONTEXT_TOKEN_LIMIT`
- order 274: `TOKEN_THRESHOLD` (constant), lines 5446-5446, exports `TOKEN_THRESHOLD`
- order 275: `CONTEXT_AUTO_COMPACT_RESERVE_RATIO` (constant), lines 5447-5450, exports `CONTEXT_AUTO_COMPACT_RESERVE_RATIO`
- order 276: `CONTEXT_ESTIMATE_SAFETY_MULTIPLIER` (constant), lines 5451-5454, exports `CONTEXT_ESTIMATE_SAFETY_MULTIPLIER`
- order 277: `CONTEXT_USAGE_CALIBRATION_MAX` (constant), lines 5455-5458, exports `CONTEXT_USAGE_CALIBRATION_MAX`
- order 278: `CONTEXT_ACTUAL_USAGE_RECENT_SECONDS` (constant), lines 5459-5462, exports `CONTEXT_ACTUAL_USAGE_RECENT_SECONDS`
- order 279: `LARGE_FILE_AUTO_PAGE_BYTES` (constant), lines 5463-5466, exports `LARGE_FILE_AUTO_PAGE_BYTES`
- order 280: `LARGE_FILE_AUTO_PAGE_LINES` (constant), lines 5467-5470, exports `LARGE_FILE_AUTO_PAGE_LINES`
- order 281: `LARGE_SOURCE_UPLOAD_EXCERPT_CHARS` (constant), lines 5471-5474, exports `LARGE_SOURCE_UPLOAD_EXCERPT_CHARS`
- order 282: `CHAT_UPLOAD_PARSE_QUEUE_MAX` (constant), lines 5475-5478, exports `CHAT_UPLOAD_PARSE_QUEUE_MAX`
- order 283: `CHAT_UPLOAD_PARSE_TIMEOUT_SECONDS` (constant), lines 5479-5482, exports `CHAT_UPLOAD_PARSE_TIMEOUT_SECONDS`
- order 284: `CHAT_UPLOAD_INLINE_TEXT_BYTES` (constant), lines 5483-5486, exports `CHAT_UPLOAD_INLINE_TEXT_BYTES`
- order 285: `CHAT_UPLOAD_PARSE_MAX_BYTES` (constant), lines 5487-5493, exports `CHAT_UPLOAD_PARSE_MAX_BYTES`
- order 286: `CHAT_UPLOAD_ZIP_ENTRY_MAX_BYTES` (constant), lines 5494-5500, exports `CHAT_UPLOAD_ZIP_ENTRY_MAX_BYTES`
- order 287: `CHAT_UPLOAD_TEXT_CONTEXT_CHARS` (constant), lines 5501-5504, exports `CHAT_UPLOAD_TEXT_CONTEXT_CHARS`
- order 288: `CHAT_UPLOAD_PROMPT_MAX_FILES` (constant), lines 5505-5508, exports `CHAT_UPLOAD_PROMPT_MAX_FILES`
- order 289: `CHAT_UPLOAD_PROMPT_MAX_CHARS` (constant), lines 5509-5512, exports `CHAT_UPLOAD_PROMPT_MAX_CHARS`
- order 290: `CHAT_UPLOAD_PROMPT_PER_FILE_CHARS` (constant), lines 5513-5516, exports `CHAT_UPLOAD_PROMPT_PER_FILE_CHARS`
- order 291: `CHAT_UPLOAD_MAX_BYTES` (constant), lines 5517-5519, exports `CHAT_UPLOAD_MAX_BYTES`
- order 292: `CHAT_UPLOAD_FRONTEND_WAIT_MS` (constant), lines 5520-5523, exports `CHAT_UPLOAD_FRONTEND_WAIT_MS`
- order 293: `CHAT_UPLOAD_AUTO_LIBRARY_INGEST` (constant), lines 5524-5527, exports `CHAT_UPLOAD_AUTO_LIBRARY_INGEST`
- order 294: `CHAT_UPLOAD_INGEST_QUEUE_MAX` (constant), lines 5528-5531, exports `CHAT_UPLOAD_INGEST_QUEUE_MAX`
- order 295: `SESSION_SUBMIT_LOCK_TIMEOUT_SECONDS` (constant), lines 5532-5535, exports `SESSION_SUBMIT_LOCK_TIMEOUT_SECONDS`
- order 296: `SESSION_DEFERRED_START_QUEUE_MAX` (constant), lines 5536-5539, exports `SESSION_DEFERRED_START_QUEUE_MAX`
- order 297: `SESSION_SUBMISSION_DEDUPE_MAX` (constant), lines 5540-5540, exports `SESSION_SUBMISSION_DEDUPE_MAX`
- order 298: `SESSION_SUBMISSION_DEDUPE_SECONDS` (constant), lines 5541-5541, exports `SESSION_SUBMISSION_DEDUPE_SECONDS`
- order 299: `SCHEDULER_SUBMISSION_DEDUPE_MAX` (constant), lines 5542-5542, exports `SCHEDULER_SUBMISSION_DEDUPE_MAX`
- order 300: `FAST_START_LOCAL_CLASSIFICATION` (constant), lines 5543-5547, exports `FAST_START_LOCAL_CLASSIFICATION`
- order 301: `FAST_START_LOCAL_TITLE` (constant), lines 5548-5550, exports `FAST_START_LOCAL_TITLE`
- order 302: `AUTO_TITLE_MODEL_REFINE` (constant), lines 5551-5553, exports `AUTO_TITLE_MODEL_REFINE`
- order 303: `AUTO_TITLE_MODEL_TIMEOUT_SECONDS` (constant), lines 5554-5557, exports `AUTO_TITLE_MODEL_TIMEOUT_SECONDS`
- order 304: `AUTO_TITLE_MODEL_RETRY_COOLDOWN_SECONDS` (constant), lines 5558-5564, exports `AUTO_TITLE_MODEL_RETRY_COOLDOWN_SECONDS`
- order 305: `FAST_START_DEFER_CAPABILITY_PROBE` (constant), lines 5565-5567, exports `FAST_START_DEFER_CAPABILITY_PROBE`
- order 306: `SESSION_RUNTIME_MESSAGE_WINDOW` (constant), lines 5568-5568, exports `SESSION_RUNTIME_MESSAGE_WINDOW`
- order 307: `SESSION_RUNTIME_ACTIVITY_WINDOW` (constant), lines 5569-5569, exports `SESSION_RUNTIME_ACTIVITY_WINDOW`
- order 308: `SESSION_RUNTIME_OPERATION_WINDOW` (constant), lines 5570-5570, exports `SESSION_RUNTIME_OPERATION_WINDOW`
- order 309: `SESSION_RUNTIME_UPLOAD_WINDOW` (constant), lines 5571-5571, exports `SESSION_RUNTIME_UPLOAD_WINDOW`
- order 310: `LITE_SNAPSHOT_MAX_BYTES` (constant), lines 5572-5575, exports `LITE_SNAPSHOT_MAX_BYTES`
- order 311: `LITE_SNAPSHOT_MESSAGES_BYTES` (constant), lines 5576-5576, exports `LITE_SNAPSHOT_MESSAGES_BYTES`
- order 312: `LITE_SNAPSHOT_FEED_BYTES` (constant), lines 5577-5577, exports `LITE_SNAPSHOT_FEED_BYTES`
- order 313: `LITE_SNAPSHOT_OPERATIONS_BYTES` (constant), lines 5578-5578, exports `LITE_SNAPSHOT_OPERATIONS_BYTES`
- order 314: `IDE_AGENT_STATE_MAX_BYTES` (constant), lines 5579-5582, exports `IDE_AGENT_STATE_MAX_BYTES`
- order 315: `IDE_AGENT_FEED_BYTES` (constant), lines 5583-5583, exports `IDE_AGENT_FEED_BYTES`
- order 316: `IDE_AGENT_OPERATIONS_BYTES` (constant), lines 5584-5584, exports `IDE_AGENT_OPERATIONS_BYTES`
- order 317: `SESSION_WATCHDOG_INTERVAL_SECONDS` (constant), lines 5585-5588, exports `SESSION_WATCHDOG_INTERVAL_SECONDS`
- order 318: `SESSION_HEARTBEAT_STALE_SECONDS` (constant), lines 5589-5592, exports `SESSION_HEARTBEAT_STALE_SECONDS`
- order 319: `SESSION_LIST_DEFAULT_LIMIT` (constant), lines 5593-5596, exports `SESSION_LIST_DEFAULT_LIMIT`
- order 320: `SESSION_INDEX_SYNC_SNAPSHOT_MAX` (constant), lines 5597-5600, exports `SESSION_INDEX_SYNC_SNAPSHOT_MAX`
- order 321: `SESSION_INDEX_JOURNAL_COMPACT_RECORDS` (constant), lines 5601-5604, exports `SESSION_INDEX_JOURNAL_COMPACT_RECORDS`
- order 322: `SESSION_INDEX_JOURNAL_COMPACT_BYTES` (constant), lines 5605-5608, exports `SESSION_INDEX_JOURNAL_COMPACT_BYTES`
- order 323: `SESSION_CATALOG_RECENT_MAX` (constant), lines 5609-5612, exports `SESSION_CATALOG_RECENT_MAX`
- order 324: `IDE_SESSION_LIST_DEFAULT_LIMIT` (constant), lines 5613-5616, exports `IDE_SESSION_LIST_DEFAULT_LIMIT`
- order 325: `IDLE_TIMEOUT` (constant), lines 5617-5617, exports `IDLE_TIMEOUT`
- order 326: `POLL_INTERVAL` (constant), lines 5618-5618, exports `POLL_INTERVAL`
- order 327: `SSE_HEARTBEAT_SECONDS` (constant), lines 5619-5619, exports `SSE_HEARTBEAT_SECONDS`
- order 328: `MODEL_CALL_PROGRESS_DELAY` (constant), lines 5620-5620, exports `MODEL_CALL_PROGRESS_DELAY`
- order 329: `MODEL_CALL_PROGRESS_INTERVAL` (constant), lines 5621-5621, exports `MODEL_CALL_PROGRESS_INTERVAL`
- order 330: `RUN_COMPLETION_SUMMARY_ENABLED` (constant), lines 5622-5625, exports `RUN_COMPLETION_SUMMARY_ENABLED`
- order 331: `LLM_HTTP_RETRY_MAX_ATTEMPTS` (constant), lines 5626-5629, exports `LLM_HTTP_RETRY_MAX_ATTEMPTS`
- order 332: `LLM_HTTP_RETRY_DELAY_SECONDS` (constant), lines 5630-5633, exports `LLM_HTTP_RETRY_DELAY_SECONDS`
- order 333: `LLM_HTTP_RETRY_MAX_SECONDS` (constant), lines 5634-5637, exports `LLM_HTTP_RETRY_MAX_SECONDS`
- order 334: `LLM_HTTP_RETRY_404_ON_VLLM` (constant), lines 5638-5641, exports `LLM_HTTP_RETRY_404_ON_VLLM`
- order 335: `LLM_HTTP_RETRY_STATUSES` (constant), lines 5642-5642, exports `LLM_HTTP_RETRY_STATUSES`
- order 336: `MAX_AGENT_ROUNDS` (constant), lines 5643-5643, exports `MAX_AGENT_ROUNDS`
- order 337: `MIN_AGENT_ROUNDS` (constant), lines 5644-5644, exports `MIN_AGENT_ROUNDS`
- order 338: `MAX_AGENT_ROUNDS_CAP` (constant), lines 5645-5645, exports `MAX_AGENT_ROUNDS_CAP`
- order 339: `REPEATED_TOOL_LOOP_THRESHOLD` (constant), lines 5646-5646, exports `REPEATED_TOOL_LOOP_THRESHOLD`
- order 340: `BASH_READ_LOOP_THRESHOLD` (constant), lines 5647-5647, exports `BASH_READ_LOOP_THRESHOLD`
- order 341: `READ_FILE_LOOP_THRESHOLD` (constant), lines 5648-5648, exports `READ_FILE_LOOP_THRESHOLD`
- order 342: `READ_FILE_LOOP_DISTINCT_SOFT_LIMIT` (constant), lines 5649-5649, exports `READ_FILE_LOOP_DISTINCT_SOFT_LIMIT`
- order 343: `READ_FILE_COMPACT_PIN_DISTINCT` (constant), lines 5650-5650, exports `READ_FILE_COMPACT_PIN_DISTINCT`
- order 344: `READ_FILE_COMPACT_PIN_MAX_CHARS` (constant), lines 5651-5651, exports `READ_FILE_COMPACT_PIN_MAX_CHARS`
- order 345: `READ_FILE_PIN_TOTAL_CHARS` (constant), lines 5652-5654, exports `READ_FILE_PIN_TOTAL_CHARS`
- order 347: `READ_RESULT_PLACEHOLDER_PREFIXES` (constant), lines 5659-5668, exports `READ_RESULT_PLACEHOLDER_PREFIXES`
- order 348: `READ_CONTEXT_REGISTRY_MAX` (constant), lines 5669-5669, exports `READ_CONTEXT_REGISTRY_MAX`
- order 349: `READ_CONTEXT_PROMPT_MAX_ITEMS` (constant), lines 5670-5670, exports `READ_CONTEXT_PROMPT_MAX_ITEMS`
- order 350: `READ_CONTEXT_PROMPT_MAX_CHARS` (constant), lines 5671-5671, exports `READ_CONTEXT_PROMPT_MAX_CHARS`
- order 351: `READ_CONTEXT_SUMMARY_MAX_CHARS` (constant), lines 5672-5672, exports `READ_CONTEXT_SUMMARY_MAX_CHARS`
- order 352: `READ_CONTEXT_SHARED_MAX_ITEMS` (constant), lines 5673-5673, exports `READ_CONTEXT_SHARED_MAX_ITEMS`
- order 353: `READ_CONTEXT_POLICY_CHOICES` (constant), lines 5674-5674, exports `READ_CONTEXT_POLICY_CHOICES`
- order 354: `DEFAULT_READ_CONTEXT_POLICY` (constant), lines 5675-5675, exports `DEFAULT_READ_CONTEXT_POLICY`
- order 355: `READ_CONTEXT_CACHE_SEARCH_MAX_BYTES` (constant), lines 5676-5682, exports `READ_CONTEXT_CACHE_SEARCH_MAX_BYTES`
- order 356: `READ_CONTEXT_CACHE_SEARCH_MAX_MATCHES` (constant), lines 5683-5683, exports `READ_CONTEXT_CACHE_SEARCH_MAX_MATCHES`
- order 357: `READ_CONTEXT_CACHE_SNIPPET_CHARS` (constant), lines 5684-5684, exports `READ_CONTEXT_CACHE_SNIPPET_CHARS`
- order 358: `READ_CONTEXT_CACHE_LINE_CONTEXT` (constant), lines 5685-5685, exports `READ_CONTEXT_CACHE_LINE_CONTEXT`
- order 359: `LONG_CONTENT_SOURCE_CACHE_MAX_BYTES` (constant), lines 5686-5692, exports `LONG_CONTENT_SOURCE_CACHE_MAX_BYTES`
- order 360: `LONG_CONTENT_SOURCE_CACHE_MAX_FILES` (constant), lines 5693-5696, exports `LONG_CONTENT_SOURCE_CACHE_MAX_FILES`
- order 361: `LONG_CONTENT_SYMBOL_MEMORY_MAX` (constant), lines 5697-5700, exports `LONG_CONTENT_SYMBOL_MEMORY_MAX`
- order 362: `TOOL_MEMORY_REGISTRY_MAX` (constant), lines 5701-5701, exports `TOOL_MEMORY_REGISTRY_MAX`
- order 363: `TOOL_MEMORY_PROMPT_MAX_ITEMS` (constant), lines 5702-5702, exports `TOOL_MEMORY_PROMPT_MAX_ITEMS`
- order 364: `TOOL_MEMORY_PROMPT_MAX_CHARS` (constant), lines 5703-5703, exports `TOOL_MEMORY_PROMPT_MAX_CHARS`
- order 365: `TOOL_MEMORY_SUMMARY_MAX_CHARS` (constant), lines 5704-5704, exports `TOOL_MEMORY_SUMMARY_MAX_CHARS`
- order 366: `TOOL_MEMORY_SHARED_MAX_ITEMS` (constant), lines 5705-5705, exports `TOOL_MEMORY_SHARED_MAX_ITEMS`
- order 367: `TOOL_MEMORY_COMPACT_PIN_DISTINCT` (constant), lines 5706-5706, exports `TOOL_MEMORY_COMPACT_PIN_DISTINCT`
- order 368: `TOOL_MEMORY_COMPACT_PIN_MAX_CHARS` (constant), lines 5707-5707, exports `TOOL_MEMORY_COMPACT_PIN_MAX_CHARS`
- order 369: `TOOL_MEMORY_POLICY_CHOICES` (constant), lines 5708-5708, exports `TOOL_MEMORY_POLICY_CHOICES`
- order 370: `DEFAULT_TOOL_MEMORY_POLICY` (constant), lines 5709-5709, exports `DEFAULT_TOOL_MEMORY_POLICY`
- order 371: `LONG_CONTENT_MEMORY_VERSION` (constant), lines 5710-5722, exports `LONG_CONTENT_MEMORY_VERSION`
- order 372: `LONG_CONTENT_MEMORY_MAX_ITEMS` (constant), lines 5723-5726, exports `LONG_CONTENT_MEMORY_MAX_ITEMS`
- order 373: `LONG_CONTENT_MEMORY_MAX_SEGMENTS` (constant), lines 5727-5730, exports `LONG_CONTENT_MEMORY_MAX_SEGMENTS`
- order 374: `LONG_CONTENT_TEXT_SEGMENT_LINES` (constant), lines 5731-5734, exports `LONG_CONTENT_TEXT_SEGMENT_LINES`
- order 375: `LONG_CONTENT_CODE_SEGMENT_LINES` (constant), lines 5735-5738, exports `LONG_CONTENT_CODE_SEGMENT_LINES`
- order 376: `LONG_CONTENT_CARD_CHARS` (constant), lines 5739-5742, exports `LONG_CONTENT_CARD_CHARS`
- order 377: `LONG_CONTENT_STRUCTURE_MAX_CHARS` (constant), lines 5743-5746, exports `LONG_CONTENT_STRUCTURE_MAX_CHARS`
- order 378: `LONG_CONTENT_SEMANTIC_ENABLED` (constant), lines 5747-5754, exports `LONG_CONTENT_SEMANTIC_ENABLED`
- order 379: `LONG_CONTENT_SEMANTIC_TIMEOUT_SECONDS` (constant), lines 5755-5758, exports `LONG_CONTENT_SEMANTIC_TIMEOUT_SECONDS`
- order 380: `LONG_CONTENT_SEMANTIC_MAX_INPUT_CHARS` (constant), lines 5759-5762, exports `LONG_CONTENT_SEMANTIC_MAX_INPUT_CHARS`
- order 381: `LONG_CONTENT_SEMANTIC_MAX_OUTPUT_TOKENS` (constant), lines 5763-5766, exports `LONG_CONTENT_SEMANTIC_MAX_OUTPUT_TOKENS`
- order 382: `LONG_CONTENT_SEMANTIC_MAX_KEY_POINTS` (constant), lines 5767-5767, exports `LONG_CONTENT_SEMANTIC_MAX_KEY_POINTS`
- order 383: `LONG_CONTENT_SEMANTIC_MAX_DEFINITIONS` (constant), lines 5768-5768, exports `LONG_CONTENT_SEMANTIC_MAX_DEFINITIONS`
- order 384: `LONG_CONTENT_SEMANTIC_MAX_RELATIONS` (constant), lines 5769-5769, exports `LONG_CONTENT_SEMANTIC_MAX_RELATIONS`
- order 385: `LONG_CONTENT_SEMANTIC_MAX_UNCERTAINTIES` (constant), lines 5770-5770, exports `LONG_CONTENT_SEMANTIC_MAX_UNCERTAINTIES`
- order 386: `LONG_CONTENT_SEMANTIC_MAX_EVIDENCE` (constant), lines 5771-5771, exports `LONG_CONTENT_SEMANTIC_MAX_EVIDENCE`
- order 387: `LONG_CONTENT_SEMANTIC_MAX_NEXT_SEGMENTS` (constant), lines 5772-5772, exports `LONG_CONTENT_SEMANTIC_MAX_NEXT_SEGMENTS`
- order 388: `LONG_CONTENT_SEMANTIC_MAX_COVERED` (constant), lines 5773-5773, exports `LONG_CONTENT_SEMANTIC_MAX_COVERED`
- order 389: `LONG_CONTENT_SEMANTIC_MAX_OPEN_QUESTIONS` (constant), lines 5774-5774, exports `LONG_CONTENT_SEMANTIC_MAX_OPEN_QUESTIONS`
- order 390: `LONG_CONTENT_SEMANTIC_MAX_REFRESHES` (constant), lines 5775-5778, exports `LONG_CONTENT_SEMANTIC_MAX_REFRESHES`
- order 391: `LONG_CONTENT_OBSERVATION_MAX` (constant), lines 5779-5782, exports `LONG_CONTENT_OBSERVATION_MAX`
- order 392: `LONG_CONTENT_OBSERVATION_MAX_RANGES` (constant), lines 5783-5783, exports `LONG_CONTENT_OBSERVATION_MAX_RANGES`
- order 393: `LONG_CONTENT_OBSERVATION_MAX_EXCERPTS` (constant), lines 5784-5784, exports `LONG_CONTENT_OBSERVATION_MAX_EXCERPTS`
- order 394: `LONG_CONTENT_OBSERVATION_EXCERPT_CHARS` (constant), lines 5785-5785, exports `LONG_CONTENT_OBSERVATION_EXCERPT_CHARS`
- order 395: `LONG_CONTENT_RELATED_SOURCE_MAX` (constant), lines 5786-5786, exports `LONG_CONTENT_RELATED_SOURCE_MAX`
- order 396: `SHELL_SOURCE_CANDIDATE_MAX` (constant), lines 5787-5787, exports `SHELL_SOURCE_CANDIDATE_MAX`
- order 397: `LONG_CONTENT_TEXT_EXTS` (constant), lines 5788-5790, exports `LONG_CONTENT_TEXT_EXTS`
- order 398: `LONG_CONTENT_DATA_EXTS` (constant), lines 5791-5795, exports `LONG_CONTENT_DATA_EXTS`
- order 399: `DEFAULT_AUTO_TASK_LEVEL_CEILING` (constant), lines 5796-5796, exports `DEFAULT_AUTO_TASK_LEVEL_CEILING`
- order 405: `HARD_BREAK_TOOL_ERROR_THRESHOLD` (constant), lines 5816-5816, exports `HARD_BREAK_TOOL_ERROR_THRESHOLD`
- order 406: `HARD_BREAK_RECOVERY_ROUND_THRESHOLD` (constant), lines 5817-5819, exports `HARD_BREAK_RECOVERY_ROUND_THRESHOLD`
- order 407: `FUSED_FAULT_BREAK_THRESHOLD` (constant), lines 5820-5820, exports `FUSED_FAULT_BREAK_THRESHOLD`
- order 408: `STALL_SEVERITY_ESCALATION_THRESHOLD` (constant), lines 5821-5821, exports `STALL_SEVERITY_ESCALATION_THRESHOLD`
- order 409: `STALL_SEVERITY_WEIGHT_BASH_READ_LOOP` (constant), lines 5822-5822, exports `STALL_SEVERITY_WEIGHT_BASH_READ_LOOP`
- order 410: `STALL_SEVERITY_WEIGHT_REPEATED_TOOL` (constant), lines 5823-5823, exports `STALL_SEVERITY_WEIGHT_REPEATED_TOOL`
- order 411: `STALL_SEVERITY_WEIGHT_FAULT` (constant), lines 5824-5824, exports `STALL_SEVERITY_WEIGHT_FAULT`
- order 412: `STALL_SEVERITY_WEIGHT_RECOVERY_RETRY` (constant), lines 5825-5825, exports `STALL_SEVERITY_WEIGHT_RECOVERY_RETRY`
- order 413: `STALL_SEVERITY_WEIGHT_WATCHDOG` (constant), lines 5826-5826, exports `STALL_SEVERITY_WEIGHT_WATCHDOG`
- order 414: `STALL_SEVERITY_DECAY_ON_SUCCESS` (constant), lines 5827-5827, exports `STALL_SEVERITY_DECAY_ON_SUCCESS`
- order 415: `STALL_ESCALATION_MIN_LEVEL` (constant), lines 5828-5828, exports `STALL_ESCALATION_MIN_LEVEL`
- order 416: `STALL_PLAN_SYNTHESIS_MAX_TOKENS` (constant), lines 5829-5829, exports `STALL_PLAN_SYNTHESIS_MAX_TOKENS`
- order 417: `STALL_ESCALATION_CONTEXT_MAX_CHARS` (constant), lines 5830-5830, exports `STALL_ESCALATION_CONTEXT_MAX_CHARS`
- order 418: `MAX_RUN_SECONDS` (constant), lines 5831-5831, exports `MAX_RUN_SECONDS`
- order 419: `MIN_RUN_TIMEOUT_SECONDS` (constant), lines 5832-5832, exports `MIN_RUN_TIMEOUT_SECONDS`
- order 420: `MAX_RUN_TIMEOUT_SECONDS` (constant), lines 5833-5833, exports `MAX_RUN_TIMEOUT_SECONDS`
- order 421: `MIN_TIMEOUT_SECONDS` (constant), lines 5834-5834, exports `MIN_TIMEOUT_SECONDS`
- order 422: `MAX_TIMEOUT_SECONDS` (constant), lines 5835-5835, exports `MAX_TIMEOUT_SECONDS`
- order 423: `DEFAULT_TIMEOUT_SECONDS` (constant), lines 5836-5842, exports `DEFAULT_TIMEOUT_SECONDS`
- order 424: `DEFAULT_REQUEST_TIMEOUT` (constant), lines 5843-5843, exports `DEFAULT_REQUEST_TIMEOUT`
- order 425: `_SHELL_AUTO_CONFIRM_PATTERNS` (assignment), lines 5844-5859, exports `_SHELL_AUTO_CONFIRM_PATTERNS`
- order 426: `MIN_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5860-5860, exports `MIN_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 427: `MAX_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5861-5861, exports `MAX_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 428: `SHELL_TIMEOUT_MODES` (constant), lines 5862-5862, exports `SHELL_TIMEOUT_MODES`
- order 429: `_DEFAULT_SHELL_TIMEOUT_MODE_RAW` (assignment), lines 5863-5866, exports `_DEFAULT_SHELL_TIMEOUT_MODE_RAW`
- order 430: `DEFAULT_SHELL_TIMEOUT_MODE` (constant), lines 5867-5871, exports `DEFAULT_SHELL_TIMEOUT_MODE`
- order 431: `MIN_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5872-5872, exports `MIN_SHELL_ASYNC_HANDOFF_SECONDS`
- order 432: `MAX_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5873-5873, exports `MAX_SHELL_ASYNC_HANDOFF_SECONDS`
- order 433: `SHELL_FAILURE_GUIDANCE_SECONDS` (constant), lines 5874-5876, exports `SHELL_FAILURE_GUIDANCE_SECONDS`
- order 434: `DEFAULT_SHELL_ASYNC_HANDOFF_SECONDS` (constant), lines 5877-5891, exports `DEFAULT_SHELL_ASYNC_HANDOFF_SECONDS`
- order 435: `DEFAULT_SHELL_COMMAND_TIMEOUT_SECONDS` (constant), lines 5892-5906, exports `DEFAULT_SHELL_COMMAND_TIMEOUT_SECONDS`
- order 436: `DEFAULT_SINGLE_NO_PLAN_TODO_PROMPT` (constant), lines 5907-5924, exports `DEFAULT_SINGLE_NO_PLAN_TODO_PROMPT`
- order 437: `TODO_PREPARATION_ARGUMENT_EXAMPLE` (constant), lines 5925-5929, exports `TODO_PREPARATION_ARGUMENT_EXAMPLE`
- order 438: `SINGLE_NO_PLAN_TODO_PREPARATION_INSTRUCTION` (constant), lines 5930-5938, exports `SINGLE_NO_PLAN_TODO_PREPARATION_INSTRUCTION`
- order 439: `SINGLE_NO_PLAN_TODO_OBSERVATION_RETRY` (constant), lines 5939-5945, exports `SINGLE_NO_PLAN_TODO_OBSERVATION_RETRY`
- order 440: `SINGLE_NO_PLAN_TODO_BOOTSTRAP_MAX_ATTEMPTS` (constant), lines 5946-5946, exports `SINGLE_NO_PLAN_TODO_BOOTSTRAP_MAX_ATTEMPTS`
- order 441: `TODO_PREPARATION_GAP_MAX_REJECTIONS` (constant), lines 5947-5950, exports `TODO_PREPARATION_GAP_MAX_REJECTIONS`
- order 442: `AUTO_CONTINUE_BUDGET_DEFAULT` (constant), lines 5951-5951, exports `AUTO_CONTINUE_BUDGET_DEFAULT`
- order 443: `AGENT_MAX_OUTPUT_TOKENS` (constant), lines 5952-5952, exports `AGENT_MAX_OUTPUT_TOKENS`
- order 444: `OLLAMA_THINKING_TOOL_BUFFER` (constant), lines 5953-5953, exports `OLLAMA_THINKING_TOOL_BUFFER`
- order 445: `WATCHDOG_INTENT_NO_TOOL_THRESHOLD` (constant), lines 5954-5954, exports `WATCHDOG_INTENT_NO_TOOL_THRESHOLD`
- order 446: `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD` (constant), lines 5955-5955, exports `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD`
- order 447: `WATCHDOG_INTENT_NO_TOOL_THRESHOLD_SINGLE` (constant), lines 5956-5956, exports `WATCHDOG_INTENT_NO_TOOL_THRESHOLD_SINGLE`
- order 448: `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD_SINGLE` (constant), lines 5957-5957, exports `WATCHDOG_REPEAT_NO_TOOL_THRESHOLD_SINGLE`
- order 449: `WATCHDOG_STATE_STALL_THRESHOLD` (constant), lines 5958-5958, exports `WATCHDOG_STATE_STALL_THRESHOLD`
- order 450: `WATCHDOG_CONTEXT_STALL_THRESHOLD` (constant), lines 5959-5959, exports `WATCHDOG_CONTEXT_STALL_THRESHOLD`
- order 451: `WATCHDOG_REPEAT_SIMILARITY_THRESHOLD` (constant), lines 5960-5960, exports `WATCHDOG_REPEAT_SIMILARITY_THRESHOLD`
- order 452: `WATCHDOG_CONTEXT_NEAR_RATIO` (constant), lines 5961-5961, exports `WATCHDOG_CONTEXT_NEAR_RATIO`
- order 453: `WATCHDOG_MAX_DECOMPOSE_STEPS` (constant), lines 5962-5962, exports `WATCHDOG_MAX_DECOMPOSE_STEPS`
- order 454: `WATCHDOG_STEP_MAX_ATTEMPTS` (constant), lines 5963-5963, exports `WATCHDOG_STEP_MAX_ATTEMPTS`
- order 455: `EMPTY_ACTION_MIN_CONTENT_CHARS` (constant), lines 5964-5964, exports `EMPTY_ACTION_MIN_CONTENT_CHARS`
- order 456: `EMPTY_ACTION_WAKEUP_RETRY_LIMIT` (constant), lines 5965-5965, exports `EMPTY_ACTION_WAKEUP_RETRY_LIMIT`
- order 457: `EMPTY_ACTION_INTERVENTION_THRESHOLD` (constant), lines 5966-5972, exports `EMPTY_ACTION_INTERVENTION_THRESHOLD`
- order 458: `EMPTY_ACTION_BOOTSTRAP_THINKING_GRACE_ROUNDS` (constant), lines 5973-5977, exports `EMPTY_ACTION_BOOTSTRAP_THINKING_GRACE_ROUNDS`
- order 459: `EMPTY_ACTION_RECOVERY_MAX_TOKENS` (constant), lines 5978-5978, exports `EMPTY_ACTION_RECOVERY_MAX_TOKENS`
- order 460: `THINKING_BUDGET_FORCE_RATIO` (constant), lines 5979-5979, exports `THINKING_BUDGET_FORCE_RATIO`
- order 461: `_TOOL_TIMEOUT_MAP` (assignment), lines 5980-6001, exports `_TOOL_TIMEOUT_MAP`
- order 462: `_DEFAULT_TOOL_TIMEOUT` (assignment), lines 6002-6002, exports `_DEFAULT_TOOL_TIMEOUT`
- order 465: `CONVERSATION_VISIBLE_TOOL_EVENTS` (constant), lines 6008-6020, exports `CONVERSATION_VISIBLE_TOOL_EVENTS`
- order 466: `PERSIST_ON_EVENT_TYPES` (constant), lines 6021-6039, exports `PERSIST_ON_EVENT_TYPES`
- order 467: `PERSIST_EVENT_MIN_INTERVAL_SECONDS` (constant), lines 6040-6040, exports `PERSIST_EVENT_MIN_INTERVAL_SECONDS`
- order 468: `TRUNCATION_CONTINUATION_MAX_PASSES` (constant), lines 6041-6041, exports `TRUNCATION_CONTINUATION_MAX_PASSES`
- order 469: `TRUNCATION_CONTINUATION_MAX_TOKENS` (constant), lines 6042-6042, exports `TRUNCATION_CONTINUATION_MAX_TOKENS`
- order 470: `TRUNCATION_CONTINUATION_TAIL_CHARS` (constant), lines 6043-6043, exports `TRUNCATION_CONTINUATION_TAIL_CHARS`
- order 471: `TRUNCATION_CONTINUATION_ECHO_CHARS` (constant), lines 6044-6044, exports `TRUNCATION_CONTINUATION_ECHO_CHARS`
- order 472: `TRUNCATION_OVERLAP_SCAN_CHARS` (constant), lines 6045-6045, exports `TRUNCATION_OVERLAP_SCAN_CHARS`
- order 473: `TRUNCATION_PAIR_SCAN_CHARS` (constant), lines 6046-6046, exports `TRUNCATION_PAIR_SCAN_CHARS`
- order 474: `TRUNCATION_LIVE_BUFFER_MAX_CHARS` (constant), lines 6047-6047, exports `TRUNCATION_LIVE_BUFFER_MAX_CHARS`
- order 475: `MIN_CONTEXT_TOKEN_LIMIT` (constant), lines 6048-6048, exports `MIN_CONTEXT_TOKEN_LIMIT`
- order 476: `COMPACT_TIER1_PCT` (constant), lines 6049-6050, exports `COMPACT_TIER1_PCT`
- order 477: `COMPACT_TIER2_PCT` (constant), lines 6051-6051, exports `COMPACT_TIER2_PCT`
- order 478: `COMPACT_TIER3_PCT` (constant), lines 6052-6052, exports `COMPACT_TIER3_PCT`
- order 479: `COMPACT_TIER1_ABS` (constant), lines 6053-6054, exports `COMPACT_TIER1_ABS`
- order 480: `COMPACT_TIER2_ABS` (constant), lines 6055-6055, exports `COMPACT_TIER2_ABS`
- order 481: `CONTEXT_COMPACT_INEFFECTIVE_COOLDOWN_SECONDS` (constant), lines 6056-6062, exports `CONTEXT_COMPACT_INEFFECTIVE_COOLDOWN_SECONDS`
- order 482: `FILE_BUFFER_CONTENT_THRESHOLD` (constant), lines 6063-6064, exports `FILE_BUFFER_CONTENT_THRESHOLD`
- order 483: `FILE_BUFFER_MAX_FILES` (constant), lines 6065-6065, exports `FILE_BUFFER_MAX_FILES`
- order 484: `AUTHORITATIVE_USER_GOAL_OPEN` (constant), lines 6066-6066, exports `AUTHORITATIVE_USER_GOAL_OPEN`
- order 485: `AUTHORITATIVE_USER_GOAL_CLOSE` (constant), lines 6067-6067, exports `AUTHORITATIVE_USER_GOAL_CLOSE`
- order 486: `AGENT_MSG_LIMIT_TIER0` (constant), lines 6068-6069, exports `AGENT_MSG_LIMIT_TIER0`
- order 487: `AGENT_MSG_LIMIT_TIER1` (constant), lines 6070-6070, exports `AGENT_MSG_LIMIT_TIER1`
- order 488: `AGENT_MSG_LIMIT_TIER2` (constant), lines 6071-6071, exports `AGENT_MSG_LIMIT_TIER2`
- order 489: `AGENT_MSG_LIMIT_TIER3` (constant), lines 6072-6072, exports `AGENT_MSG_LIMIT_TIER3`
- order 490: `AGENT_CTX_LIMIT_TIER0` (constant), lines 6073-6073, exports `AGENT_CTX_LIMIT_TIER0`
- order 491: `AGENT_CTX_LIMIT_TIER1` (constant), lines 6074-6074, exports `AGENT_CTX_LIMIT_TIER1`
- order 492: `AGENT_CTX_LIMIT_TIER2` (constant), lines 6075-6075, exports `AGENT_CTX_LIMIT_TIER2`
- order 493: `AGENT_CTX_LIMIT_TIER3` (constant), lines 6076-6076, exports `AGENT_CTX_LIMIT_TIER3`
- order 494: `MANAGER_CTX_LIMIT_TIER0` (constant), lines 6077-6077, exports `MANAGER_CTX_LIMIT_TIER0`
- order 495: `MANAGER_CTX_LIMIT_TIER1` (constant), lines 6078-6078, exports `MANAGER_CTX_LIMIT_TIER1`
- order 496: `MANAGER_CTX_LIMIT_TIER2` (constant), lines 6079-6079, exports `MANAGER_CTX_LIMIT_TIER2`
- order 497: `MANAGER_CTX_LIMIT_TIER3` (constant), lines 6080-6080, exports `MANAGER_CTX_LIMIT_TIER3`
- order 498: `MAX_CONTEXT_ARCHIVE_SEGMENTS` (constant), lines 6081-6081, exports `MAX_CONTEXT_ARCHIVE_SEGMENTS`
- order 499: `MAX_USER_BUBBLE_LOG` (constant), lines 6082-6083, exports `MAX_USER_BUBBLE_LOG`
- order 500: `UI_PINNED_USER_ROWS_LITE` (constant), lines 6084-6087, exports `UI_PINNED_USER_ROWS_LITE`
- order 501: `UI_PINNED_USER_ROWS_FULL` (constant), lines 6088-6088, exports `UI_PINNED_USER_ROWS_FULL`
- order 502: `UI_PINNED_USER_ROWS_BYTES` (constant), lines 6089-6089, exports `UI_PINNED_USER_ROWS_BYTES`
- order 503: `UI_PINNED_USER_ROWS_IDE` (constant), lines 6090-6090, exports `UI_PINNED_USER_ROWS_IDE`
- order 504: `UI_PINNED_USER_ROWS_IDE_BYTES` (constant), lines 6091-6091, exports `UI_PINNED_USER_ROWS_IDE_BYTES`
- order 505: `UI_COMPACT_RESUME_ARCHIVED_MARKER` (constant), lines 6092-6093, exports `UI_COMPACT_RESUME_ARCHIVED_MARKER`
- order 506: `GOAL_OBJECTIVE_MAX_CHARS` (constant), lines 6094-6097, exports `GOAL_OBJECTIVE_MAX_CHARS`
- order 507: `GOAL_DEFAULT_MAX_TURNS` (constant), lines 6098-6100, exports `GOAL_DEFAULT_MAX_TURNS`
- order 508: `GOAL_MAX_TURNS_LIMIT` (constant), lines 6101-6101, exports `GOAL_MAX_TURNS_LIMIT`
- order 509: `GOAL_TOKEN_BUDGET_LIMIT` (constant), lines 6102-6102, exports `GOAL_TOKEN_BUDGET_LIMIT`
- order 510: `GOAL_TIME_BUDGET_LIMIT_SECONDS` (constant), lines 6103-6103, exports `GOAL_TIME_BUDGET_LIMIT_SECONDS`
- order 511: `GOAL_PREFERENCE_KEYS` (constant), lines 6104-6104, exports `GOAL_PREFERENCE_KEYS`
- order 512: `GOAL_PROPOSAL_ACCEPT` (constant), lines 6105-6106, exports `GOAL_PROPOSAL_ACCEPT`
- order 513: `GOAL_PROPOSAL_DECLINE` (constant), lines 6107-6107, exports `GOAL_PROPOSAL_DECLINE`
- order 514: `GOAL_PROPOSAL_LABELS` (constant), lines 6108-6113, exports `GOAL_PROPOSAL_LABELS`
- order 515: `GOAL_STATUSES` (constant), lines 6114-6114, exports `GOAL_STATUSES`
- order 516: `GOAL_TERMINAL_STATUSES` (constant), lines 6115-6115, exports `GOAL_TERMINAL_STATUSES`
- order 517: `GOAL_EVALUATOR_TIMEOUT_SECONDS` (constant), lines 6116-6116, exports `GOAL_EVALUATOR_TIMEOUT_SECONDS`
- order 518: `GOAL_EVALUATOR_MAX_TOKENS` (constant), lines 6117-6117, exports `GOAL_EVALUATOR_MAX_TOKENS`
- order 519: `GOAL_EVALUATOR_ATTEMPTS` (constant), lines 6118-6118, exports `GOAL_EVALUATOR_ATTEMPTS`
- order 520: `GOAL_EVIDENCE_MAX_CHARS` (constant), lines 6119-6119, exports `GOAL_EVIDENCE_MAX_CHARS`
- order 521: `GOAL_VERDICT_HISTORY_MAX` (constant), lines 6120-6120, exports `GOAL_VERDICT_HISTORY_MAX`
- order 522: `GOAL_NO_PROGRESS_PAUSE_TURNS` (constant), lines 6121-6123, exports `GOAL_NO_PROGRESS_PAUSE_TURNS`
- order 523: `GOAL_ERROR_PAUSE_TURNS` (constant), lines 6124-6124, exports `GOAL_ERROR_PAUSE_TURNS`
- order 524: `GOAL_EVALUATION_FAILURE_PAUSE` (constant), lines 6125-6125, exports `GOAL_EVALUATION_FAILURE_PAUSE`
- order 525: `GOAL_CONTINUATION_TAG` (constant), lines 6126-6126, exports `GOAL_CONTINUATION_TAG`
- order 526: `MANAGER_INSTRUCTION_MAX_CHARS` (constant), lines 6127-6131, exports `MANAGER_INSTRUCTION_MAX_CHARS`
- order 527: `MANAGER_MOMENTUM_MAX_SKIPS` (constant), lines 6132-6137, exports `MANAGER_MOMENTUM_MAX_SKIPS`
- order 528: `MODEL_OUTPUT_RETRY_TIMES` (constant), lines 6138-6142, exports `MODEL_OUTPUT_RETRY_TIMES`
- order 529: `ARBITER_TRIGGER_MIN_CONTENT_CHARS` (constant), lines 6143-6143, exports `ARBITER_TRIGGER_MIN_CONTENT_CHARS`
- order 530: `ARBITER_VALID_PLANNING_STREAK_LIMIT` (constant), lines 6144-6144, exports `ARBITER_VALID_PLANNING_STREAK_LIMIT`
- order 531: `ARBITER_DEFAULT_TIMEOUT_SECONDS` (constant), lines 6145-6145, exports `ARBITER_DEFAULT_TIMEOUT_SECONDS`
- order 532: `ARBITER_DEFAULT_MAX_TOKENS` (constant), lines 6146-6146, exports `ARBITER_DEFAULT_MAX_TOKENS`
- order 533: `ARBITER_DEFAULT_TEMPERATURE` (constant), lines 6147-6147, exports `ARBITER_DEFAULT_TEMPERATURE`
- order 534: `LIVE_INPUT_DELAY_WRITE_ROUNDS` (constant), lines 6148-6148, exports `LIVE_INPUT_DELAY_WRITE_ROUNDS`
- order 535: `LIVE_INPUT_DELAY_TOOL_ROUNDS` (constant), lines 6149-6149, exports `LIVE_INPUT_DELAY_TOOL_ROUNDS`
- order 536: `LIVE_INPUT_DELAY_NORMAL_ROUNDS` (constant), lines 6150-6150, exports `LIVE_INPUT_DELAY_NORMAL_ROUNDS`
- order 537: `LIVE_INPUT_MAX_INJECTIONS` (constant), lines 6151-6151, exports `LIVE_INPUT_MAX_INJECTIONS`
- order 538: `LIVE_INPUT_REINJECT_INTERVAL` (constant), lines 6152-6152, exports `LIVE_INPUT_REINJECT_INTERVAL`
- order 539: `LIVE_INPUT_WEIGHT_BASE_DELAYED` (constant), lines 6153-6153, exports `LIVE_INPUT_WEIGHT_BASE_DELAYED`
- order 540: `LIVE_INPUT_WEIGHT_BASE_NORMAL` (constant), lines 6154-6154, exports `LIVE_INPUT_WEIGHT_BASE_NORMAL`
- order 541: `LIVE_INPUT_WEIGHT_STEP_DELAYED` (constant), lines 6155-6155, exports `LIVE_INPUT_WEIGHT_STEP_DELAYED`
- order 542: `LIVE_INPUT_WEIGHT_STEP_NORMAL` (constant), lines 6156-6156, exports `LIVE_INPUT_WEIGHT_STEP_NORMAL`
- order 544: `BENIGN_SOCKET_DEBUG_LOG_ENABLED` (constant), lines 6163-6169, exports `BENIGN_SOCKET_DEBUG_LOG_ENABLED`
- order 545: `BENIGN_SOCKET_LOG_INTERVAL_SECONDS` (constant), lines 6170-6170, exports `BENIGN_SOCKET_LOG_INTERVAL_SECONDS`
- order 546: `FINAL_SUMMARY_MIN_CHARS` (constant), lines 6171-6171, exports `FINAL_SUMMARY_MIN_CHARS`
- order 547: `FINAL_SUMMARY_STRICT_MIN_CHARS` (constant), lines 6172-6172, exports `FINAL_SUMMARY_STRICT_MIN_CHARS`
- order 548: `RUNTIME_CONTROL_HINT_PREFIXES` (constant), lines 6173-6195, exports `RUNTIME_CONTROL_HINT_PREFIXES`
- order 549: `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES` (constant), lines 6196-6225, exports `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES`
- order 550: `UI_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6226-6249, exports `UI_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 551: `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6250-6254, exports `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 552: `RETRY_RUNTIME_HINT_PREFIXES` (constant), lines 6255-6269, exports `RETRY_RUNTIME_HINT_PREFIXES`
- order 553: `EXECUTION_MODE_SINGLE` (constant), lines 6270-6270, exports `EXECUTION_MODE_SINGLE`
- order 554: `EXECUTION_MODE_SEQUENTIAL` (constant), lines 6271-6271, exports `EXECUTION_MODE_SEQUENTIAL`
- order 555: `EXECUTION_MODE_SYNC` (constant), lines 6272-6272, exports `EXECUTION_MODE_SYNC`
- order 556: `EXECUTION_MODE_CHOICES` (constant), lines 6273-6277, exports `EXECUTION_MODE_CHOICES`
- order 557: `AGENT_ROLES` (constant), lines 6278-6278, exports `AGENT_ROLES`
- order 558: `AGENT_BUBBLE_ROLES` (constant), lines 6279-6279, exports `AGENT_BUBBLE_ROLES`
- order 559: `AGENT_ROLE_LABELS` (constant), lines 6280-6286, exports `AGENT_ROLE_LABELS`
- order 560: `AGENT_ROLE_BUBBLE_COLORS` (constant), lines 6287-6293, exports `AGENT_ROLE_BUBBLE_COLORS`
- order 561: `BLACKBOARD_STATUSES` (constant), lines 6294-6304, exports `BLACKBOARD_STATUSES`
- order 562: `TASK_COMPLEXITY_LEVELS` (constant), lines 6305-6305, exports `TASK_COMPLEXITY_LEVELS`
- order 563: `TASK_COMPLEXITY_RANKS` (constant), lines 6306-6311, exports `TASK_COMPLEXITY_RANKS`
- order 564: `TASK_PROFILE_TYPES` (constant), lines 6312-6318, exports `TASK_PROFILE_TYPES`
- order 565: `TASK_LEVEL_CHOICES` (constant), lines 6319-6319, exports `TASK_LEVEL_CHOICES`
- order 566: `TASK_SCALE_PREFERENCES` (constant), lines 6320-6320, exports `TASK_SCALE_PREFERENCES`
- order 567: `SEMANTIC_CONFIDENCE_CHOICES` (constant), lines 6321-6321, exports `SEMANTIC_CONFIDENCE_CHOICES`
- order 568: `L2_TODO_POLICY_CHOICES` (constant), lines 6322-6326, exports `L2_TODO_POLICY_CHOICES`
- order 569: `DEFAULT_L2_TODO_POLICY` (constant), lines 6327-6327, exports `DEFAULT_L2_TODO_POLICY`
- order 570: `TASK_LEVEL_POLICIES` (constant), lines 6328-6381, exports `TASK_LEVEL_POLICIES`
- order 571: `MANAGER_ROUTE_TARGETS` (constant), lines 6382-6382, exports `MANAGER_ROUTE_TARGETS`
- order 572: `BLACKBOARD_MAX_LOG_ENTRIES` (constant), lines 6383-6383, exports `BLACKBOARD_MAX_LOG_ENTRIES`
- order 573: `BLACKBOARD_MAX_TEXT` (constant), lines 6384-6384, exports `BLACKBOARD_MAX_TEXT`
- order 574: `BLACKBOARD_MEMORY_SHORT_MAX` (constant), lines 6385-6385, exports `BLACKBOARD_MEMORY_SHORT_MAX`
- order 575: `BLACKBOARD_MEMORY_MID_MAX_STEPS` (constant), lines 6386-6386, exports `BLACKBOARD_MEMORY_MID_MAX_STEPS`
- order 576: `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP` (constant), lines 6387-6387, exports `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP`
- order 577: `BLACKBOARD_MEMORY_LONG_MAX` (constant), lines 6388-6388, exports `BLACKBOARD_MEMORY_LONG_MAX`
- order 578: `BLACKBOARD_MEMORY_INDEX_MAX` (constant), lines 6389-6389, exports `BLACKBOARD_MEMORY_INDEX_MAX`
- order 579: `SKILL_REFRESH_MIN_INTERVAL_SECONDS` (constant), lines 6390-6390, exports `SKILL_REFRESH_MIN_INTERVAL_SECONDS`
- order 584: `SKILL_RECALL_CACHE_TTL_SECONDS` (constant), lines 6401-6401, exports `SKILL_RECALL_CACHE_TTL_SECONDS`
- order 585: `SKILL_RECALL_CACHE_MAX_ENTRIES` (constant), lines 6402-6402, exports `SKILL_RECALL_CACHE_MAX_ENTRIES`
- order 586: `SKILL_RECALL_GENERIC_TOKENS` (constant), lines 6403-6409, exports `SKILL_RECALL_GENERIC_TOKENS`
- order 588: `SKILL_CATALOG_FULL_REFRESH_SECONDS` (constant), lines 6431-6434, exports `SKILL_CATALOG_FULL_REFRESH_SECONDS`
- order 589: `SKILL_PROMPT_MAX_ITEMS` (constant), lines 6435-6435, exports `SKILL_PROMPT_MAX_ITEMS`
- order 590: `SKILL_PROMPT_MAX_CHARS` (constant), lines 6436-6436, exports `SKILL_PROMPT_MAX_CHARS`
- order 591: `SKILL_RUNTIME_CACHE_MAX_ENTRIES` (constant), lines 6437-6437, exports `SKILL_RUNTIME_CACHE_MAX_ENTRIES`
- order 592: `SKILL_RUNTIME_CACHE_MAX_BYTES` (constant), lines 6438-6438, exports `SKILL_RUNTIME_CACHE_MAX_BYTES`
- order 593: `SKILL_AUTOLOAD_SCORE_THRESHOLD` (constant), lines 6439-6442, exports `SKILL_AUTOLOAD_SCORE_THRESHOLD`
- order 594: `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6443-6443, exports `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD`
- order 595: `SKILL_RUNTIME_EVALUATION_TTL_SECONDS` (constant), lines 6444-6444, exports `SKILL_RUNTIME_EVALUATION_TTL_SECONDS`
- order 596: `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS` (constant), lines 6445-6445, exports `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS`
- order 597: `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS` (constant), lines 6446-6451, exports `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS`
- order 598: `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6452-6452, exports `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD`
- order 599: `SKILL_RUNTIME_KEY_TOOL_INTERVAL` (constant), lines 6453-6453, exports `SKILL_RUNTIME_KEY_TOOL_INTERVAL`
- order 600: `SKILL_RUNTIME_EVENTS_MAX` (constant), lines 6454-6454, exports `SKILL_RUNTIME_EVENTS_MAX`
- order 601: `SKILL_METADATA_CAPSULE_MAX_CHARS` (constant), lines 6455-6455, exports `SKILL_METADATA_CAPSULE_MAX_CHARS`
- order 602: `SKILL_DEPENDENCY_MAX_DEPTH` (constant), lines 6456-6456, exports `SKILL_DEPENDENCY_MAX_DEPTH`
- order 603: `AUTO_SKILLS_ROOT_CANDIDATES` (constant), lines 6457-6457, exports `AUTO_SKILLS_ROOT_CANDIDATES`
- order 604: `SKILL_DEFAULT_ATTACHMENT_GLOBS` (constant), lines 6458-6488, exports `SKILL_DEFAULT_ATTACHMENT_GLOBS`
- order 605: `SKILL_INLINE_ATTACHMENT_MAX_FILES` (constant), lines 6489-6489, exports `SKILL_INLINE_ATTACHMENT_MAX_FILES`
- order 606: `SKILL_INLINE_ATTACHMENT_MAX_CHARS` (constant), lines 6490-6490, exports `SKILL_INLINE_ATTACHMENT_MAX_CHARS`
- order 607: `SKILL_RESOURCE_MANIFEST_MAX_ITEMS` (constant), lines 6491-6491, exports `SKILL_RESOURCE_MANIFEST_MAX_ITEMS`
- order 608: `SKILL_BODY_COMPACT_THRESHOLD_CHARS` (constant), lines 6492-6492, exports `SKILL_BODY_COMPACT_THRESHOLD_CHARS`
- order 609: `SKILL_BODY_PREVIEW_CHARS` (constant), lines 6493-6493, exports `SKILL_BODY_PREVIEW_CHARS`
- order 610: `SKILLS_VIRTUAL_PREFIX` (constant), lines 6494-6494, exports `SKILLS_VIRTUAL_PREFIX`
- order 611: `SKILLS_EXTERNAL_MOUNT` (constant), lines 6495-6495, exports `SKILLS_EXTERNAL_MOUNT`
- order 612: `PLAN_MODE_ENABLED_LEVELS` (constant), lines 6496-6496, exports `PLAN_MODE_ENABLED_LEVELS`
- order 613: `PLAN_MODE_FORCED_LEVELS` (constant), lines 6497-6497, exports `PLAN_MODE_FORCED_LEVELS`
- order 614: `PLAN_MODE_USER_CHOICES` (constant), lines 6498-6498, exports `PLAN_MODE_USER_CHOICES`
- order 615: `TASK_PHASES` (constant), lines 6499-6500, exports `TASK_PHASES`
- order 616: `TASK_PHASE_ROUTING` (constant), lines 6501-6508, exports `TASK_PHASE_ROUTING`
- order 617: `COMPLEXITY_KEYWORDS` (constant), lines 6509-6515, exports `COMPLEXITY_KEYWORDS`
- order 618: `USER_COMPLEXITY_SIMPLE_TOKENS` (constant), lines 6516-6520, exports `USER_COMPLEXITY_SIMPLE_TOKENS`
- order 619: `USER_COMPLEXITY_MODERATE_TOKENS` (constant), lines 6521-6525, exports `USER_COMPLEXITY_MODERATE_TOKENS`
- order 620: `USER_COMPLEXITY_COMPLEX_TOKENS` (constant), lines 6526-6530, exports `USER_COMPLEXITY_COMPLEX_TOKENS`
- order 621: `USER_COMPLEXITY_EXPERT_TOKENS` (constant), lines 6531-6535, exports `USER_COMPLEXITY_EXPERT_TOKENS`
- order 622: `PLAN_MODE_EXPLORER_MAX_ROUNDS` (constant), lines 6536-6539, exports `PLAN_MODE_EXPLORER_MAX_ROUNDS`
- order 623: `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS` (constant), lines 6540-6540, exports `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS`
- order 624: `PLAN_MODE_EXPLORER_STALE_ROUNDS` (constant), lines 6541-6541, exports `PLAN_MODE_EXPLORER_STALE_ROUNDS`
- order 625: `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS` (constant), lines 6542-6542, exports `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS`
- order 626: `REVIEWER_DEBUG_MODE_MAX_ROUNDS` (constant), lines 6543-6544, exports `REVIEWER_DEBUG_MODE_MAX_ROUNDS`
- order 627: `REVIEWER_DEBUG_TOOL_ALLOWLIST` (constant), lines 6545-6550, exports `REVIEWER_DEBUG_TOOL_ALLOWLIST`
- order 628: `EXPLORER_STALL_THRESHOLD` (constant), lines 6551-6551, exports `EXPLORER_STALL_THRESHOLD`
- order 629: `DEVELOPER_EDIT_STALL_THRESHOLD` (constant), lines 6552-6552, exports `DEVELOPER_EDIT_STALL_THRESHOLD`
- order 630: `ACCEPTANCE_GATE_STALL_THRESHOLD` (constant), lines 6553-6556, exports `ACCEPTANCE_GATE_STALL_THRESHOLD`
- order 631: `ACCEPTANCE_GATE_HARD_CEILING` (constant), lines 6557-6560, exports `ACCEPTANCE_GATE_HARD_CEILING`
- order 632: `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING` (constant), lines 6561-6561, exports `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING`
- order 633: `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS` (constant), lines 6562-6562, exports `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS`
- order 634: `PLAN_MODE_MAX_OPTIONS` (constant), lines 6563-6563, exports `PLAN_MODE_MAX_OPTIONS`
- order 635: `PLAN_FILE_RELATIVE_PATH` (constant), lines 6564-6564, exports `PLAN_FILE_RELATIVE_PATH`
- order 636: `PLAN_BUBBLE_MAX_CHARS` (constant), lines 6565-6565, exports `PLAN_BUBBLE_MAX_CHARS`
- order 637: `PLAN_NOTICE_BODY_MAX_CHARS` (constant), lines 6566-6566, exports `PLAN_NOTICE_BODY_MAX_CHARS`
- order 638: `PLAN_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6567-6567, exports `PLAN_MESSAGE_EVENT_MAX_CHARS`
- order 639: `PLAN_STEP_FULL_CONTENT_MAX_CHARS` (constant), lines 6568-6568, exports `PLAN_STEP_FULL_CONTENT_MAX_CHARS`
- order 640: `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST` (constant), lines 6569-6576, exports `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST`
- order 641: `FAILURE_LEDGER_MAX_FIXES` (constant), lines 6577-6577, exports `FAILURE_LEDGER_MAX_FIXES`
- order 642: `FAILURE_LEDGER_MAX_COMPILE_ERRORS` (constant), lines 6578-6578, exports `FAILURE_LEDGER_MAX_COMPILE_ERRORS`
- order 643: `FAILURE_LEDGER_MAX_DELEGATIONS` (constant), lines 6579-6579, exports `FAILURE_LEDGER_MAX_DELEGATIONS`
- order 644: `FAILURE_LEDGER_MAX_STALLS` (constant), lines 6580-6580, exports `FAILURE_LEDGER_MAX_STALLS`
- order 645: `FAILURE_LEDGER_MAX_TOOL_FPS` (constant), lines 6581-6581, exports `FAILURE_LEDGER_MAX_TOOL_FPS`
- order 646: `FAILURE_LEDGER_MAX_ERRORS` (constant), lines 6582-6582, exports `FAILURE_LEDGER_MAX_ERRORS`
- order 647: `ERROR_CATEGORY_DEFS` (constant), lines 6583-6622, exports `ERROR_CATEGORY_DEFS`
- order 648: `CHECKPOINT_MAX_COUNT` (constant), lines 6623-6623, exports `CHECKPOINT_MAX_COUNT`
- order 649: `CHECKPOINT_INTERVAL_ROUNDS` (constant), lines 6624-6624, exports `CHECKPOINT_INTERVAL_ROUNDS`
- order 650: `PERSISTED_ROUTES_MAX` (constant), lines 6625-6625, exports `PERSISTED_ROUTES_MAX`
- order 651: `HTML_FRONTEND_REQUEST_KEYWORDS` (constant), lines 6626-6665, exports `HTML_FRONTEND_REQUEST_KEYWORDS`
- order 652: `DEEP_RESEARCH_REQUEST_KEYWORDS` (constant), lines 6666-6688, exports `DEEP_RESEARCH_REQUEST_KEYWORDS`
- order 653: `DEEP_RESEARCH_RETRIEVAL_KEYWORDS` (constant), lines 6689-6708, exports `DEEP_RESEARCH_RETRIEVAL_KEYWORDS`
- order 654: `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS` (constant), lines 6709-6726, exports `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS`
- order 655: `DANGEROUS_PATTERNS` (constant), lines 6727-6728, exports `DANGEROUS_PATTERNS`
- order 656: `VALID_MSG_TYPES` (constant), lines 6729-6735, exports `VALID_MSG_TYPES`
- order 657: `SUPPORTED_UI_LANGUAGES` (constant), lines 6736-6742, exports `SUPPORTED_UI_LANGUAGES`
- order 658: `UI_LANGUAGE_LABELS` (constant), lines 6743-6743, exports `UI_LANGUAGE_LABELS`
- order 659: `DEFAULT_UI_LANGUAGE` (constant), lines 6744-6746, exports `DEFAULT_UI_LANGUAGE`
- order 660: `LEGACY_DEFAULT_UI_LANGUAGE` (constant), lines 6747-6747, exports `LEGACY_DEFAULT_UI_LANGUAGE`
- order 661: `UI_LANGUAGE_AUTO` (constant), lines 6748-6748, exports `UI_LANGUAGE_AUTO`
- order 662: `SYSTEM_LANGUAGE_FILENAME` (constant), lines 6749-6749, exports `SYSTEM_LANGUAGE_FILENAME`
- order 663: `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED` (constant), lines 6750-6752, exports `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED`
- order 664: `AGENT_LANGUAGE_PREFERENCES` (constant), lines 6753-6794, exports `AGENT_LANGUAGE_PREFERENCES`
- order 665: `UI_STYLE_CHOICES` (constant), lines 6795-6795, exports `UI_STYLE_CHOICES`
- order 666: `UI_STYLE_LABELS` (constant), lines 6796-6796, exports `UI_STYLE_LABELS`
- order 667: `DEFAULT_UI_STYLE` (constant), lines 6797-6797, exports `DEFAULT_UI_STYLE`
- order 668: `DEFAULT_WEB_UI_DIR` (constant), lines 6798-6798, exports `DEFAULT_WEB_UI_DIR`
- order 669: `DEFAULT_WEB_UI_CONFIG` (constant), lines 6799-6799, exports `DEFAULT_WEB_UI_CONFIG`
- order 670: `WEB_UI_REQUIRED_FILES` (constant), lines 6800-6807, exports `WEB_UI_REQUIRED_FILES`
- order 671: `WEB_UI_IDE_FILES` (constant), lines 6808-6810, exports `WEB_UI_IDE_FILES`
- order 672: `WEB_UI_OPTIONAL_FILES` (constant), lines 6811-6811, exports `WEB_UI_OPTIONAL_FILES`
- order 673: `WEB_UI_SHELL_VERSION` (constant), lines 6812-6812, exports `WEB_UI_SHELL_VERSION`
- order 674: `WEB_UI_EXPORT_FORMAT_VERSION` (constant), lines 6813-6813, exports `WEB_UI_EXPORT_FORMAT_VERSION`
- order 675: `WEB_UI_EXPORT_MANIFEST` (constant), lines 6814-6814, exports `WEB_UI_EXPORT_MANIFEST`
- order 676: `WEB_UI_EXPORT_BACKUP_DIR` (constant), lines 6815-6815, exports `WEB_UI_EXPORT_BACKUP_DIR`
- order 677: `WEB_UI_APPLICATION_CONTRACT_VERSION` (constant), lines 6816-6816, exports `WEB_UI_APPLICATION_CONTRACT_VERSION`
- order 678: `WEB_UI_APPLICATION_FEATURE_MARKERS` (constant), lines 6817-6836, exports `WEB_UI_APPLICATION_FEATURE_MARKERS`
- order 679: `IMAGE_EXTS` (constant), lines 6837-6851, exports `IMAGE_EXTS`
- order 680: `IMAGE_FORMATS_NEED_CONVERSION` (constant), lines 6852-6852, exports `IMAGE_FORMATS_NEED_CONVERSION`
- order 681: `IMAGE_SAFE_FORMATS` (constant), lines 6853-6853, exports `IMAGE_SAFE_FORMATS`
- order 682: `AUDIO_EXTS` (constant), lines 6854-6864, exports `AUDIO_EXTS`
- order 683: `VIDEO_EXTS` (constant), lines 6865-6875, exports `VIDEO_EXTS`
- order 684: `CODE_PREVIEW_STAGE_MAX_BYTES` (constant), lines 6876-6876, exports `CODE_PREVIEW_STAGE_MAX_BYTES`
- order 685: `CODE_PREVIEW_STAGE_MAX_ROWS` (constant), lines 6877-6877, exports `CODE_PREVIEW_STAGE_MAX_ROWS`
- order 686: `CODE_PREVIEW_STAGE_MAX_PER_FILE` (constant), lines 6878-6878, exports `CODE_PREVIEW_STAGE_MAX_PER_FILE`
- order 687: `CODE_PREVIEW_STAGE_MAX_TOTAL` (constant), lines 6879-6879, exports `CODE_PREVIEW_STAGE_MAX_TOTAL`
- order 688: `CODE_PREVIEW_DIFF_CONTEXT_LINES` (constant), lines 6880-6880, exports `CODE_PREVIEW_DIFF_CONTEXT_LINES`
- order 689: `CODE_PREVIEW_DIFF_MERGE_GAP` (constant), lines 6881-6881, exports `CODE_PREVIEW_DIFF_MERGE_GAP`
- order 690: `PREVIEW_DOWNLOAD_MAX_FILES` (constant), lines 6882-6882, exports `PREVIEW_DOWNLOAD_MAX_FILES`
- order 691: `PREVIEW_DOWNLOAD_MAX_BYTES` (constant), lines 6883-6883, exports `PREVIEW_DOWNLOAD_MAX_BYTES`
- order 692: `FILES_TREE_DEFAULT_MAX_NODES` (constant), lines 6884-6884, exports `FILES_TREE_DEFAULT_MAX_NODES`
- order 693: `FILES_TREE_DEFAULT_MAX_DEPTH` (constant), lines 6885-6885, exports `FILES_TREE_DEFAULT_MAX_DEPTH`
- order 694: `FILES_TREE_SKIP_DIRS` (constant), lines 6886-6894, exports `FILES_TREE_SKIP_DIRS`
- order 695: `FILES_TREE_SKIP_REL_DIRS` (constant), lines 6895-6897, exports `FILES_TREE_SKIP_REL_DIRS`
- order 696: `IDE_FILE_MAX_BYTES` (constant), lines 6898-6898, exports `IDE_FILE_MAX_BYTES`
- order 697: `IDE_UPLOAD_MAX_BYTES` (constant), lines 6899-6899, exports `IDE_UPLOAD_MAX_BYTES`
- order 698: `IDE_UPLOAD_TOTAL_MAX_BYTES` (constant), lines 6900-6900, exports `IDE_UPLOAD_TOTAL_MAX_BYTES`
- order 699: `IDE_UPLOAD_MAX_ITEMS` (constant), lines 6901-6901, exports `IDE_UPLOAD_MAX_ITEMS`
- order 700: `IDE_UPLOAD_CHUNK_MAX_BYTES` (constant), lines 6902-6902, exports `IDE_UPLOAD_CHUNK_MAX_BYTES`
- order 701: `IDE_UPLOAD_STREAM_MAX_BYTES` (constant), lines 6903-6903, exports `IDE_UPLOAD_STREAM_MAX_BYTES`
- order 702: `IDE_TEXT_PREVIEW_MAX_BYTES` (constant), lines 6904-6904, exports `IDE_TEXT_PREVIEW_MAX_BYTES`
- order 703: `IDE_MARKDOWN_PREVIEW_MAX_LINES` (constant), lines 6905-6905, exports `IDE_MARKDOWN_PREVIEW_MAX_LINES`
- order 704: `IDE_IMAGE_PREVIEW_MAX_EDGE` (constant), lines 6906-6906, exports `IDE_IMAGE_PREVIEW_MAX_EDGE`
- order 705: `IDE_IMAGE_PREVIEW_MAX_PIXELS` (constant), lines 6907-6907, exports `IDE_IMAGE_PREVIEW_MAX_PIXELS`
- order 706: `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS` (constant), lines 6908-6908, exports `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS`
- order 707: `IDE_VECTOR_PREVIEW_MAX_BYTES` (constant), lines 6909-6909, exports `IDE_VECTOR_PREVIEW_MAX_BYTES`
- order 708: `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES` (constant), lines 6910-6910, exports `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES`
- order 709: `IDE_TABLE_PREVIEW_CELL_MAX_CHARS` (constant), lines 6911-6911, exports `IDE_TABLE_PREVIEW_CELL_MAX_CHARS`
- order 710: `IDE_TABLE_PREVIEW_TOTAL_CHARS` (constant), lines 6912-6912, exports `IDE_TABLE_PREVIEW_TOTAL_CHARS`
- order 711: `IDE_OFFICE_PREVIEW_MAX_ENTRIES` (constant), lines 6913-6913, exports `IDE_OFFICE_PREVIEW_MAX_ENTRIES`
- order 712: `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES` (constant), lines 6914-6914, exports `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES`
- order 713: `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES` (constant), lines 6915-6915, exports `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES`
- order 714: `IDE_COMMAND_TIMEOUT_DEFAULT` (constant), lines 6916-6916, exports `IDE_COMMAND_TIMEOUT_DEFAULT`
- order 715: `IDE_TREE_DEFAULT_MAX_NODES` (constant), lines 6917-6917, exports `IDE_TREE_DEFAULT_MAX_NODES`
- order 716: `IDE_TREE_MAX_NODES` (constant), lines 6918-6918, exports `IDE_TREE_MAX_NODES`
- order 717: `IDE_SEARCH_MAX_RESULTS` (constant), lines 6919-6919, exports `IDE_SEARCH_MAX_RESULTS`
- order 718: `IDE_SEARCH_MAX_FILE_BYTES` (constant), lines 6920-6920, exports `IDE_SEARCH_MAX_FILE_BYTES`
- order 719: `IDE_TERMINAL_SCROLLBACK_BYTES` (constant), lines 6921-6921, exports `IDE_TERMINAL_SCROLLBACK_BYTES`
- order 720: `IDE_TERMINAL_IDLE_SECONDS` (constant), lines 6922-6922, exports `IDE_TERMINAL_IDLE_SECONDS`
- order 721: `IDE_DEBUG_ADAPTER_START_ATTEMPTS` (constant), lines 6923-6923, exports `IDE_DEBUG_ADAPTER_START_ATTEMPTS`
- order 722: `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS` (constant), lines 6924-6924, exports `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS`
- order 723: `IDE_VSIX_MAX_BYTES` (constant), lines 6925-6925, exports `IDE_VSIX_MAX_BYTES`
- order 724: `IDE_VSIX_MAX_EXPANDED_BYTES` (constant), lines 6926-6926, exports `IDE_VSIX_MAX_EXPANDED_BYTES`
- order 725: `IDE_VSIX_MAX_FILES` (constant), lines 6927-6927, exports `IDE_VSIX_MAX_FILES`
- order 726: `IDE_VSIX_MAX_FILE_BYTES` (constant), lines 6928-6928, exports `IDE_VSIX_MAX_FILE_BYTES`
- order 727: `IDE_TREE_SKIP_DIRS` (constant), lines 6929-6937, exports `IDE_TREE_SKIP_DIRS`
- order 728: `RENDER_FRAME_MAX_B64_CHARS` (constant), lines 6938-6938, exports `RENDER_FRAME_MAX_B64_CHARS`
- order 729: `RENDER_FRAME_MAX_POINTS` (constant), lines 6939-6939, exports `RENDER_FRAME_MAX_POINTS`
- order 730: `RENDER_FRAME_MAX_LINES` (constant), lines 6940-6940, exports `RENDER_FRAME_MAX_LINES`
- order 731: `RENDER_FRAME_MAX_LINE_POINTS` (constant), lines 6941-6941, exports `RENDER_FRAME_MAX_LINE_POINTS`
- order 732: `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS` (constant), lines 6942-6942, exports `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS`
- order 733: `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD` (constant), lines 6943-6943, exports `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD`
- order 734: `ASSISTANT_TEXT_PERSIST_MAX_CHARS` (constant), lines 6944-6944, exports `ASSISTANT_TEXT_PERSIST_MAX_CHARS`
- order 735: `ASSISTANT_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6945-6945, exports `ASSISTANT_MESSAGE_EVENT_MAX_CHARS`
- order 736: `CODE_PREVIEW_EXTS` (constant), lines 6946-7073, exports `CODE_PREVIEW_EXTS`
- order 737: `CODE_PREVIEW_FILENAMES` (constant), lines 7074-7125, exports `CODE_PREVIEW_FILENAMES`
- order 738: `MEDIA_CAPABILITY_KEYS` (constant), lines 7126-7133, exports `MEDIA_CAPABILITY_KEYS`
- order 742: `OFFLINE_JS_LIB_CATALOG` (constant), lines 7186-7512, exports `OFFLINE_JS_LIB_CATALOG`
- order 743: `OFFLINE_JS_ASSET_LOCK` (constant), lines 7513-7513, exports `OFFLINE_JS_ASSET_LOCK`
- order 744: `OFFLINE_JS_LIB_INDEX_FILE` (constant), lines 7514-7514, exports `OFFLINE_JS_LIB_INDEX_FILE`
- order 745: `OFFLINE_JS_LIB_README_FILE` (constant), lines 7515-7515, exports `OFFLINE_JS_LIB_README_FILE`
- order 763: `BACKEND_I18N` (constant), lines 7835-7906, exports `BACKEND_I18N`
- order 764: `_call_backend_i18n_en_update_7908` (expression), lines 7907-8008, exports —
- order 765: `_call_backend_i18n_zh_cn_update_8009` (expression), lines 8009-8109, exports —
- order 766: `_call_backend_i18n_zh_tw_update_8110` (expression), lines 8110-8210, exports —
- order 767: `_call_backend_i18n_ja_update_8211` (expression), lines 8211-8311, exports —
- order 1027: `MODEL_RUNTIME_SETTING_KEYS` (constant), lines 15581-15586, exports `MODEL_RUNTIME_SETTING_KEYS`
- order 1048: `LIQUID_KERNEL_STARTUP_POLICIES` (constant), lines 17290-17292, exports `LIQUID_KERNEL_STARTUP_POLICIES`
- order 1049: `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME` (constant), lines 17293-17293, exports `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME`
- order 1081: `TABULAR_PREVIEW_EXTS` (constant), lines 19261-19263, exports `TABULAR_PREVIEW_EXTS`
- order 1082: `EXCEL_PREVIEW_EXTS` (constant), lines 19264-19264, exports `EXCEL_PREVIEW_EXTS`
- order 1083: `PRESENTATION_PREVIEW_EXTS` (constant), lines 19265-19265, exports `PRESENTATION_PREVIEW_EXTS`
- order 1084: `DOCUMENT_PREVIEW_EXTS` (constant), lines 19266-19266, exports `DOCUMENT_PREVIEW_EXTS`
- order 1165: `SESSION_LLM_PRIORITY_RANKS` (constant), lines 28787-28791, exports `SESSION_LLM_PRIORITY_RANKS`
- order 1171: `TODO_REVISION_FALLBACK_MAX_ROWS` (constant), lines 28801-28803, exports `TODO_REVISION_FALLBACK_MAX_ROWS`
- order 1186: `BASH_OPERATION_CODES` (constant), lines 32136-32158, exports `BASH_OPERATION_CODES`
- order 1187: `BASH_OBSERVATION_OPERATION_CODES` (constant), lines 32159-32170, exports `BASH_OBSERVATION_OPERATION_CODES`
- order 1188: `BASH_OPERATION_ALIASES` (constant), lines 32171-32197, exports `BASH_OPERATION_ALIASES`
- order 1340: `STUDIO_DEVICE_COOKIE` (constant), lines 128285-128302, exports `STUDIO_DEVICE_COOKIE`
- order 1341: `STUDIO_SESSION_COOKIE` (constant), lines 128303-128303, exports `STUDIO_SESSION_COOKIE`
- order 1342: `STUDIO_DEVICE_TTL` (constant), lines 128304-128304, exports `STUDIO_DEVICE_TTL`
- order 1343: `STUDIO_SESSION_TTL` (constant), lines 128305-128305, exports `STUDIO_SESSION_TTL`
- order 1344: `STUDIO_MAX_FILE_BYTES` (constant), lines 128306-128306, exports `STUDIO_MAX_FILE_BYTES`
- order 1345: `STUDIO_MAX_PROJECT_BYTES` (constant), lines 128307-128307, exports `STUDIO_MAX_PROJECT_BYTES`
- order 1346: `STUDIO_MAX_FILES` (constant), lines 128308-128308, exports `STUDIO_MAX_FILES`
- order 1347: `STUDIO_MAX_JOB_SECONDS` (constant), lines 128309-128309, exports `STUDIO_MAX_JOB_SECONDS`
- order 1353: `STUDIO_INDEX_HTML` (constant), lines 130208-130210, exports `STUDIO_INDEX_HTML`
- order 1354: `STUDIO_INDEX_HTML` (constant), lines 130211-130211, exports `STUDIO_INDEX_HTML`
- order 1355: `STUDIO_CSS` (constant), lines 130212-130212, exports `STUDIO_CSS`
- order 1356: `STUDIO_JS` (constant), lines 130213-130213, exports `STUDIO_JS`

### `config/paths.py`

- order 128: `SCRIPT_DIR` (constant), lines 4916-4916, exports `SCRIPT_DIR`
- order 153: `_resolve_default_agent_workdir` (function), lines 5010-5019, exports `_resolve_default_agent_workdir`
- order 154: `_is_installed_python_runtime` (function), lines 5020-5023, exports `_is_installed_python_runtime`
- order 155: `_runtime_storage_mode` (function), lines 5024-5030, exports `_runtime_storage_mode`
- order 156: `_runtime_tree_has_content` (function), lines 5031-5036, exports `_runtime_tree_has_content`
- order 157: `_copy_runtime_tree_with_crypto_migration` (function), lines 5037-5107, exports `_copy_runtime_tree_with_crypto_migration`
- order 158: `_merge_legacy_codes_root` (function), lines 5108-5173, exports `_merge_legacy_codes_root`
- order 159: `_migrate_legacy_runtime_roots` (function), lines 5174-5264, exports `_migrate_legacy_runtime_roots`
- order 160: `WORKDIR` (constant), lines 5265-5266, exports `WORKDIR`
- order 161: `CODES_ROOT` (constant), lines 5267-5267, exports `CODES_ROOT`
- order 162: `LLM_CONFIG_PATH` (constant), lines 5268-5268, exports `LLM_CONFIG_PATH`
- order 857: `detect_repo_root` (function), lines 9956-9970, exports `detect_repo_root`
- order 858: `REPO_ROOT` (constant), lines 9971-9972, exports `REPO_ROOT`

### `config/settings.py`

- order 749: `normalize_ui_language` (function), lines 7597-7621, exports `normalize_ui_language`
- order 750: `ui_language_from_locale_tag` (function), lines 7622-7649, exports `ui_language_from_locale_tag`
- order 751: `_locale_tags_from_env` (function), lines 7650-7662, exports `_locale_tags_from_env`
- order 752: `_locale_tags_from_files` (function), lines 7663-7678, exports `_locale_tags_from_files`
- order 753: `_locale_tags_from_macos` (function), lines 7679-7689, exports `_locale_tags_from_macos`
- order 754: `_locale_tags_from_windows` (function), lines 7690-7705, exports `_locale_tags_from_windows`
- order 755: `_SYSTEM_UI_LANGUAGE_CACHE` (assignment), lines 7706-7708, exports `_SYSTEM_UI_LANGUAGE_CACHE`
- order 756: `detect_system_ui_language` (function), lines 7709-7735, exports `detect_system_ui_language`
- order 757: `normalize_ui_style` (function), lines 7736-7755, exports `normalize_ui_style`
- order 758: `supported_ui_languages_payload` (function), lines 7756-7759, exports `supported_ui_languages_payload`
- order 760: `agent_language_preference_payload` (function), lines 7772-7781, exports `agent_language_preference_payload`
- order 761: `normalize_execution_mode` (function), lines 7782-7803, exports `normalize_execution_mode`
- order 762: `model_language_instruction` (function), lines 7804-7834, exports `model_language_instruction`
- order 768: `backend_i18n_text` (function), lines 8312-8324, exports `backend_i18n_text`
- order 769: `backend_role_label` (function), lines 8325-8331, exports `backend_role_label`
- order 770: `_detect_os_shell_instruction` (function), lines 8332-8373, exports `_detect_os_shell_instruction`
- order 771: `resolve_web_ui_dir_path` (function), lines 8374-8382, exports `resolve_web_ui_dir_path`
- order 772: `resolve_optional_file_path` (function), lines 8383-8392, exports `resolve_optional_file_path`
- order 773: `resolve_skills_root_path` (function), lines 8393-8402, exports `resolve_skills_root_path`
- order 774: `_count_skill_markdown_files` (function), lines 8403-8416, exports `_count_skill_markdown_files`
- order 775: `select_preferred_skills_root` (function), lines 8417-8453, exports `select_preferred_skills_root`
- order 776: `load_web_ui_config_file` (function), lines 8454-8470, exports `load_web_ui_config_file`
- order 777: `extract_show_upload_list_setting` (function), lines 8471-8487, exports `extract_show_upload_list_setting`
- order 778: `extract_ui_style_setting` (function), lines 8488-8504, exports `extract_ui_style_setting`
- order 779: `extract_js_lib_download_setting` (function), lines 8505-8526, exports `extract_js_lib_download_setting`
- order 780: `extract_daily_session_limit_setting` (function), lines 8527-8572, exports `extract_daily_session_limit_setting`
- order 781: `extract_shell_command_timeout_setting` (function), lines 8573-8621, exports `extract_shell_command_timeout_setting`
- order 782: `normalize_shell_timeout_mode` (function), lines 8622-8639, exports `normalize_shell_timeout_mode`
- order 783: `extract_shell_timeout_mode_setting` (function), lines 8640-8652, exports `extract_shell_timeout_mode_setting`
- order 784: `extract_shell_async_handoff_setting` (function), lines 8653-8680, exports `extract_shell_async_handoff_setting`
- order 785: `extract_context_token_limit_setting` (function), lines 8681-8715, exports `extract_context_token_limit_setting`
- order 786: `normalize_auto_task_level_ceiling` (function), lines 8716-8737, exports `normalize_auto_task_level_ceiling`
- order 787: `normalize_l2_todo_policy` (function), lines 8738-8773, exports `normalize_l2_todo_policy`
- order 788: `extract_l2_todo_policy_setting` (function), lines 8774-8816, exports `extract_l2_todo_policy_setting`
- order 789: `extract_auto_task_level_ceiling_setting` (function), lines 8817-8846, exports `extract_auto_task_level_ceiling_setting`
- order 790: `normalize_session_llm_concurrency` (function), lines 8847-8868, exports `normalize_session_llm_concurrency`
- order 791: `extract_session_llm_concurrency_setting` (function), lines 8869-8890, exports `extract_session_llm_concurrency_setting`
- order 792: `normalize_read_context_policy` (function), lines 8891-8911, exports `normalize_read_context_policy`
- order 793: `normalize_tool_memory_policy` (function), lines 8912-8915, exports `normalize_tool_memory_policy`
- order 794: `extract_read_context_policy_setting` (function), lines 8916-8939, exports `extract_read_context_policy_setting`
- order 795: `extract_tool_memory_policy_setting` (function), lines 8940-8963, exports `extract_tool_memory_policy_setting`
- order 797: `default_multimodal_capabilities` (function), lines 8970-8980, exports `default_multimodal_capabilities`
- order 798: `_to_bool_like` (function), lines 8981-8993, exports `_to_bool_like`
- order 799: `extract_web_search_enabled_setting` (function), lines 8994-9006, exports `extract_web_search_enabled_setting`
- order 800: `_single_no_plan_todo_setting_sections` (function), lines 9007-9033, exports `_single_no_plan_todo_setting_sections`
- order 801: `_single_no_plan_todo_setting_present` (function), lines 9034-9059, exports `_single_no_plan_todo_setting_present`
- order 802: `extract_single_no_plan_todo_settings` (function), lines 9060-9106, exports `extract_single_no_plan_todo_settings`
- order 803: `normalize_user_memory_mode` (function), lines 9107-9137, exports `normalize_user_memory_mode`
- order 804: `user_memory_enabled_from_mode` (function), lines 9138-9141, exports `user_memory_enabled_from_mode`
- order 805: `extract_user_memory_mode_setting` (function), lines 9142-9181, exports `extract_user_memory_mode_setting`
- order 806: `set_web_search_enabled_on_runtime` (function), lines 9182-9197, exports `set_web_search_enabled_on_runtime`
- order 807: `infer_model_multimodal_capabilities` (function), lines 9198-9244, exports `infer_model_multimodal_capabilities`
- order 808: `parse_capability_overrides` (function), lines 9245-9284, exports `parse_capability_overrides`
- order 809: `merge_multimodal_capabilities` (function), lines 9285-9294, exports `merge_multimodal_capabilities`
- order 810: `resolve_configured_media_capabilities` (function), lines 9295-9312, exports `resolve_configured_media_capabilities`
- order 811: `parse_media_endpoints` (function), lines 9313-9329, exports `parse_media_endpoints`
- order 836: `extract_runtime_region_hint_setting` (function), lines 9642-9668, exports `extract_runtime_region_hint_setting`
- order 837: `extract_runtime_timezone_hint_setting` (function), lines 9669-9686, exports `extract_runtime_timezone_hint_setting`
- order 838: `runtime_environment_context_snapshot` (function), lines 9687-9736, exports `runtime_environment_context_snapshot`
- order 839: `runtime_environment_context_block` (function), lines 9737-9766, exports `runtime_environment_context_block`
- order 941: `extract_ollama_model_capabilities` (function), lines 13925-13947, exports `extract_ollama_model_capabilities`
- order 970: `infer_user_complexity_value` (function), lines 14519-14536, exports `infer_user_complexity_value`
- order 971: `normalize_task_complexity` (function), lines 14537-14566, exports `normalize_task_complexity`
- order 972: `task_complexity_rank` (function), lines 14567-14569, exports `task_complexity_rank`
- order 973: `task_complexity_at_least` (function), lines 14570-14572, exports `task_complexity_at_least`
- order 974: `max_task_complexity` (function), lines 14573-14583, exports `max_task_complexity`
- order 1028: `merge_probed_models_into_profile` (function), lines 15587-15632, exports `merge_probed_models_into_profile`
- order 1029: `probe_and_merge_model_profiles` (function), lines 15633-15690, exports `probe_and_merge_model_profiles`
- order 1030: `normalize_model_runtime_settings` (function), lines 15691-15716, exports `normalize_model_runtime_settings`
- order 1031: `apply_model_runtime_settings` (function), lines 15717-15732, exports `apply_model_runtime_settings`
- order 1032: `model_runtime_settings_for` (function), lines 15733-15743, exports `model_runtime_settings_for`
- order 1033: `apply_model_option_runtime_fields` (function), lines 15744-15765, exports `apply_model_option_runtime_fields`
- order 1036: `load_llm_config_from_source` (function), lines 15798-15833, exports `load_llm_config_from_source`
- order 1037: `parse_llm_config_profiles` (function), lines 15834-16693, exports `parse_llm_config_profiles`
- order 1038: `looks_like_llm_config` (function), lines 16694-16783, exports `looks_like_llm_config`
- order 1042: `parse_front_matter` (function), lines 16979-17207, exports `parse_front_matter`
- order 1050: `normalize_liquid_kernel_startup_policy` (function), lines 17294-17298, exports `normalize_liquid_kernel_startup_policy`
- order 1079: `normalize_upload_rel_path` (function), lines 19215-19249, exports `normalize_upload_rel_path`
- order 1189: `normalize_bash_operation` (function), lines 32198-32215, exports `normalize_bash_operation`

### `ide/assets.py`

- order 1329: `IDE_INDEX_HTML` (constant), lines 127077-127233, exports `IDE_INDEX_HTML`
- order 1330: `IDE_INDEX_HTML` (constant), lines 127234-127234, exports `IDE_INDEX_HTML`
- order 1331: `IDE_CSS` (constant), lines 127235-127277, exports `IDE_CSS`
- order 1332: `IDE_JS` (constant), lines 127278-127471, exports `IDE_JS`
- order 1333: `IDE_CSS` (constant), lines 127472-127493, exports `IDE_CSS`
- order 1334: `IDE_JS` (constant), lines 127494-127757, exports `IDE_JS`
- order 1335: `IDE_JS` (constant), lines 127758-127886, exports `IDE_JS`
- order 1336: `IDE_JS` (constant), lines 127887-128126, exports `IDE_JS`
- order 1337: `IDE_JS` (constant), lines 128127-128253, exports `IDE_JS`
- order 1338: `IDE_JS` (constant), lines 128254-128266, exports `IDE_JS`
- order 1339: `IDE_CSS` (constant), lines 128267-128284, exports `IDE_CSS`

### `ide/auth.py`

- order 1056: `IDEAuthError` (class), lines 17635-17642, exports `IDEAuthError`
- order 1057: `IDEAuthStore` (class), lines 17643-18366, exports `IDEAuthStore`

### `ide/errors.py`

- order 1058: `IDECapabilityError` (class), lines 18367-18373, exports `IDECapabilityError`
- order 1059: `IDEFileConflict` (class), lines 18374-18381, exports `IDEFileConflict`

### `ide/events.py`

- order 897: `ide_public_operation_data` (function), lines 10937-10999, exports `ide_public_operation_data`

### `ide/handler.py`

- order 1374: `IdeHandler` (class), lines 146781-148437, exports `IdeHandler`

### `ide/preview.py`

- order 1078: `normalize_rel_preview_path` (function), lines 19201-19214, exports `normalize_rel_preview_path`
- order 1080: `is_code_preview_candidate` (function), lines 19250-19260, exports `is_code_preview_candidate`
- order 1085: `preview_kind_for_path` (function), lines 19267-19296, exports `preview_kind_for_path`
- order 1086: `normalize_markdown_preview_text` (function), lines 19297-19330, exports `normalize_markdown_preview_text`
- order 1087: `_preview_markdown_value_html` (function), lines 19331-19351, exports `_preview_markdown_value_html`
- order 1088: `_preview_markdown_frontmatter_html` (function), lines 19352-19367, exports `_preview_markdown_frontmatter_html`
- order 1089: `_preview_markdown_task_lists` (function), lines 19368-19381, exports `_preview_markdown_task_lists`
- order 1090: `_preview_markdown_fallback_inline` (function), lines 19382-19423, exports `_preview_markdown_fallback_inline`
- order 1091: `_preview_markdown_fallback_html` (function), lines 19424-19520, exports `_preview_markdown_fallback_html`
- order 1094: `workspace_file_revision_map` (function), lines 19561-19585, exports `workspace_file_revision_map`
- order 1095: `workspace_revision_delta` (function), lines 19586-19592, exports `workspace_revision_delta`
- order 1096: `build_code_preview_rows` (function), lines 19593-19641, exports `build_code_preview_rows`

### `ide/sandbox.py`

- order 844: `_windows_subprocess_encodings` (function), lines 9794-9811, exports `_windows_subprocess_encodings`
- order 1204: `_IDE_SANDBOX_BACKEND_CACHE` (assignment), lines 33028-33036, exports `_IDE_SANDBOX_BACKEND_CACHE`
- order 1205: `_IDE_SANDBOX_BACKEND_LOCK` (assignment), lines 33037-33037, exports `_IDE_SANDBOX_BACKEND_LOCK`
- order 1206: `WINDOWS_JOB_SANDBOX_MARKER` (constant), lines 33038-33038, exports `WINDOWS_JOB_SANDBOX_MARKER`
- order 1207: `_WINDOWS_LOW_INTEGRITY_ROOTS` (assignment), lines 33039-33039, exports `_WINDOWS_LOW_INTEGRITY_ROOTS`
- order 1208: `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS` (assignment), lines 33040-33040, exports `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS`
- order 1209: `_WINDOWS_LOW_INTEGRITY_LOCK` (assignment), lines 33041-33041, exports `_WINDOWS_LOW_INTEGRITY_LOCK`
- order 1210: `_is_windows_job_sandbox_prefix` (function), lines 33042-33048, exports `_is_windows_job_sandbox_prefix`
- order 1211: `_windows_builtin_sandbox_probe` (function), lines 33049-33072, exports `_windows_builtin_sandbox_probe`
- order 1212: `_windows_last_error` (function), lines 33073-33080, exports `_windows_last_error`
- order 1213: `_windows_set_integrity_label` (function), lines 33081-33134, exports `_windows_set_integrity_label`
- order 1214: `_windows_set_low_integrity_label` (function), lines 33135-33137, exports `_windows_set_low_integrity_label`
- order 1215: `_windows_protect_application_snapshot` (function), lines 33138-33161, exports `_windows_protect_application_snapshot`
- order 1216: `_windows_prepare_low_integrity_workspace` (function), lines 33162-33199, exports `_windows_prepare_low_integrity_workspace`
- order 1217: `_windows_job_memory_limit` (function), lines 33200-33207, exports `_windows_job_memory_limit`
- order 1218: `_windows_lower_process_integrity` (function), lines 33208-33255, exports `_windows_lower_process_integrity`
- order 1219: `_windows_attach_sandbox_job` (function), lines 33256-33348, exports `_windows_attach_sandbox_job`
- order 1220: `_windows_close_sandbox_job` (function), lines 33349-33365, exports `_windows_close_sandbox_job`
- order 1221: `_popen_windows_sandboxed` (function), lines 33366-33397, exports `_popen_windows_sandboxed`
- order 1222: `_run_windows_sandboxed_command` (function), lines 33398-33451, exports `_run_windows_sandboxed_command`
- order 1223: `_detect_ide_sandbox_backend` (function), lines 33452-33559, exports `_detect_ide_sandbox_backend`

### `ide/toolchains.py`

- order 580: `IDE_TOOLCHAIN_CACHE_TTL_SECONDS` (constant), lines 6391-6397, exports `IDE_TOOLCHAIN_CACHE_TTL_SECONDS`
- order 581: `_IDE_TOOLCHAIN_CACHE_LOCK` (assignment), lines 6398-6398, exports `_IDE_TOOLCHAIN_CACHE_LOCK`
- order 582: `_IDE_TOOLCHAIN_CACHE` (assignment), lines 6399-6399, exports `_IDE_TOOLCHAIN_CACHE`
- order 583: `_IDE_TOOLCHAIN_REFRESHING` (assignment), lines 6400-6400, exports `_IDE_TOOLCHAIN_REFRESHING`
- order 1361: `_ide_toolchain_cache_key` (function), lines 130219-130229, exports `_ide_toolchain_cache_key`
- order 1362: `_probe_ide_toolchains` (function), lines 130230-130273, exports `_probe_ide_toolchains`
- order 1363: `_refresh_ide_toolchains_in_background` (function), lines 130274-130283, exports `_refresh_ide_toolchains_in_background`

### `llm/client.py`

- order 1164: `OllamaError` (class), lines 28745-28786, exports `OllamaError`
- order 1184: `OllamaClient` (class), lines 29223-32121, exports `OllamaClient`

### `llm/constants.py`

- order 126: `DEFAULT_OLLAMA_BASE_URL` (constant), lines 4914-4914, exports `DEFAULT_OLLAMA_BASE_URL`
- order 127: `DEFAULT_OLLAMA_MODEL` (constant), lines 4915-4915, exports `DEFAULT_OLLAMA_MODEL`
- order 976: `OPENAI_COMPAT_PROVIDER_NAMES` (constant), lines 14601-14610, exports `OPENAI_COMPAT_PROVIDER_NAMES`
- order 977: `OPENAI_LIKE_PROVIDER_NAMES` (constant), lines 14611-14612, exports `OPENAI_LIKE_PROVIDER_NAMES`
- order 980: `EFFORT_OFF` (constant), lines 14619-14630, exports `EFFORT_OFF`
- order 981: `EFFORT_LOW` (constant), lines 14631-14631, exports `EFFORT_LOW`
- order 982: `EFFORT_MEDIUM` (constant), lines 14632-14632, exports `EFFORT_MEDIUM`
- order 983: `EFFORT_HIGH` (constant), lines 14633-14633, exports `EFFORT_HIGH`
- order 984: `EFFORT_MAX` (constant), lines 14634-14634, exports `EFFORT_MAX`
- order 985: `EFFORT_LEVELS` (constant), lines 14635-14635, exports `EFFORT_LEVELS`
- order 986: `EFFORT_ORDER` (constant), lines 14636-14636, exports `EFFORT_ORDER`
- order 987: `EFFORT_DEFAULT` (constant), lines 14637-14637, exports `EFFORT_DEFAULT`
- order 988: `EFFORT_ANTHROPIC_BUDGET` (constant), lines 14638-14645, exports `EFFORT_ANTHROPIC_BUDGET`
- order 989: `EFFORT_OPENAI_REASONING` (constant), lines 14646-14652, exports `EFFORT_OPENAI_REASONING`
- order 990: `EFFORT_USER_DEFAULT` (constant), lines 14653-14660, exports `EFFORT_USER_DEFAULT`
- order 991: `TASK_LEVEL_EFFORT` (constant), lines 14661-14668, exports `TASK_LEVEL_EFFORT`
- order 992: `EFFORT_TASK_LEVELS` (constant), lines 14669-14669, exports `EFFORT_TASK_LEVELS`
- order 993: `EFFORT_PROBE_FILENAME` (constant), lines 14670-14674, exports `EFFORT_PROBE_FILENAME`
- order 994: `EFFORT_PROBE_TIMEOUT_SECONDS` (constant), lines 14675-14675, exports `EFFORT_PROBE_TIMEOUT_SECONDS`
- order 995: `EFFORT_PROBE_OUTPUT_TOKENS` (constant), lines 14676-14676, exports `EFFORT_PROBE_OUTPUT_TOKENS`
- order 996: `EFFORT_PROBE_MAX_ENTRIES` (constant), lines 14677-14677, exports `EFFORT_PROBE_MAX_ENTRIES`
- order 997: `EFFORT_PROBE_PROMPT` (constant), lines 14678-14678, exports `EFFORT_PROBE_PROMPT`
- order 998: `EFFORT_PROBE_STATE` (constant), lines 14679-14679, exports `EFFORT_PROBE_STATE`
- order 999: `EFFORT_PROBE_LOCK` (constant), lines 14680-14680, exports `EFFORT_PROBE_LOCK`

### `llm/gate.py`

- order 400: `SESSION_LLM_CONCURRENCY_MIN` (constant), lines 5797-5801, exports `SESSION_LLM_CONCURRENCY_MIN`
- order 401: `SESSION_LLM_CONCURRENCY_MAX` (constant), lines 5802-5802, exports `SESSION_LLM_CONCURRENCY_MAX`
- order 402: `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT` (constant), lines 5803-5803, exports `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT`
- order 403: `_session_llm_concurrency_env_default` (function), lines 5804-5812, exports `_session_llm_concurrency_env_default`
- order 404: `DEFAULT_SESSION_LLM_CONCURRENCY` (constant), lines 5813-5815, exports `DEFAULT_SESSION_LLM_CONCURRENCY`
- order 1166: `SESSION_LLM_GATE_POLL_SECONDS` (constant), lines 28792-28792, exports `SESSION_LLM_GATE_POLL_SECONDS`
- order 1167: `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS` (constant), lines 28793-28793, exports `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS`
- order 1168: `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS` (constant), lines 28794-28796, exports `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS`
- order 1169: `TODO_LLM_CALL_BUDGET` (constant), lines 28797-28799, exports `TODO_LLM_CALL_BUDGET`
- order 1170: `TODO_LLM_TIMEOUT_FACTORY_DEFAULT` (constant), lines 28800-28800, exports `TODO_LLM_TIMEOUT_FACTORY_DEFAULT`
- order 1172: `_todo_llm_timeout_env_default` (function), lines 28804-28814, exports `_todo_llm_timeout_env_default`
- order 1173: `TODO_LLM_TIMEOUT_SECONDS` (constant), lines 28815-28820, exports `TODO_LLM_TIMEOUT_SECONDS`
- order 1174: `LLMGateBusy` (class), lines 28821-28830, exports `LLMGateBusy`
- order 1175: `TodoLLMBudgetExhausted` (class), lines 28831-28834, exports `TodoLLMBudgetExhausted`
- order 1176: `_TODO_LLM_BUDGET_LOCAL` (assignment), lines 28835-28837, exports `_TODO_LLM_BUDGET_LOCAL`
- order 1177: `todo_llm_budget_scope` (function), lines 28838-28863, exports `todo_llm_budget_scope`
- order 1178: `_consume_todo_llm_budget` (function), lines 28864-28875, exports `_consume_todo_llm_budget`
- order 1179: `todo_llm_budget_active` (function), lines 28876-28880, exports `todo_llm_budget_active`
- order 1180: `todo_llm_skip_reason` (function), lines 28881-28908, exports `todo_llm_skip_reason`
- order 1181: `SessionLLMGate` (class), lines 28909-29209, exports `SessionLLMGate`
- order 1182: `_SESSION_LLM_GATE_INIT_LOCK` (assignment), lines 29210-29212, exports `_SESSION_LLM_GATE_INIT_LOCK`
- order 1183: `set_session_llm_concurrency_on_runtime` (function), lines 29213-29222, exports `set_session_llm_concurrency_on_runtime`

### `llm/utils.py`

- order 940: `probe_ollama_environment` (function), lines 13910-13924, exports `probe_ollama_environment`
- order 942: `probe_ollama_model_records` (function), lines 13948-13981, exports `probe_ollama_model_records`
- order 943: `list_ollama_models` (function), lines 13982-13986, exports `list_ollama_models`
- order 944: `_OLLAMA_TAG_CACHE_LOCK` (assignment), lines 13987-13988, exports `_OLLAMA_TAG_CACHE_LOCK`
- order 945: `_OLLAMA_TAG_CACHE` (assignment), lines 13989-13989, exports `_OLLAMA_TAG_CACHE`
- order 948: `_fetch_ollama_models_cached` (function), lines 13998-14023, exports `_fetch_ollama_models_cached`
- order 949: `list_ollama_models_cached` (function), lines 14024-14069, exports `list_ollama_models_cached`
- order 950: `resolve_ollama_model` (function), lines 14070-14081, exports `resolve_ollama_model`
- order 951: `infer_thinking_model` (function), lines 14082-14085, exports `infer_thinking_model`
- order 952: `split_thinking_content` (function), lines 14086-14130, exports `split_thinking_content`
- order 953: `strip_thinking_content` (function), lines 14131-14133, exports `strip_thinking_content`
- order 954: `check_ollama_model_ready` (function), lines 14134-14159, exports `check_ollama_model_ready`
- order 955: `list_loaded_ollama_models` (function), lines 14160-14174, exports `list_loaded_ollama_models`
- order 956: `wake_ollama_model` (function), lines 14175-14206, exports `wake_ollama_model`
- order 957: `try_pull_ollama_model` (function), lines 14207-14225, exports `try_pull_ollama_model`
- order 958: `ordered_model_candidates` (function), lines 14226-14245, exports `ordered_model_candidates`
- order 959: `pick_working_ollama_model` (function), lines 14246-14263, exports `pick_working_ollama_model`
- order 966: `evolution_worker_chat_messages` (function), lines 14421-14472, exports `evolution_worker_chat_messages`
- order 968: `extract_base_url` (function), lines 14498-14507, exports `extract_base_url`
- order 969: `complete_chat_endpoint` (function), lines 14508-14518, exports `complete_chat_endpoint`
- order 975: `normalize_openai_compat_provider_name` (function), lines 14584-14600, exports `normalize_openai_compat_provider_name`
- order 978: `is_openai_compat_provider` (function), lines 14613-14615, exports `is_openai_compat_provider`
- order 979: `is_openai_like_provider` (function), lines 14616-14618, exports `is_openai_like_provider`
- order 1000: `clamp_effort` (function), lines 14681-14692, exports `clamp_effort`
- order 1001: `clamp_effort_prefs` (function), lines 14693-14716, exports `clamp_effort_prefs`
- order 1002: `clamp_effort_for_level` (function), lines 14717-14727, exports `clamp_effort_for_level`
- order 1003: `clamp_effort_prefs_payload` (function), lines 14728-14739, exports `clamp_effort_prefs_payload`
- order 1004: `clamp_effort_to_native` (function), lines 14740-14757, exports `clamp_effort_to_native`
- order 1005: `model_reasoning_style` (function), lines 14758-14800, exports `model_reasoning_style`
- order 1006: `resolve_reasoning_payload` (function), lines 14801-14876, exports `resolve_reasoning_payload`
- order 1007: `model_reasoning_http_post` (function), lines 14877-14902, exports `model_reasoning_http_post`
- order 1008: `model_reasoning_evidence` (function), lines 14903-14933, exports `model_reasoning_evidence`
- order 1009: `model_reasoning_probe_key` (function), lines 14934-14942, exports `model_reasoning_probe_key`
- order 1010: `model_reasoning_probe_config` (function), lines 14943-14964, exports `model_reasoning_probe_config`
- order 1011: `model_reasoning_probe` (function), lines 14965-15101, exports `model_reasoning_probe`
- order 1012: `model_reasoning_probe_configure` (function), lines 15102-15118, exports `model_reasoning_probe_configure`
- order 1013: `model_reasoning_probe_lookup` (function), lines 15119-15129, exports `model_reasoning_probe_lookup`
- order 1014: `model_reasoning_probe_record` (function), lines 15130-15158, exports `model_reasoning_probe_record`
- order 1015: `model_reasoning_probe_start` (function), lines 15159-15194, exports `model_reasoning_probe_start`
- order 1016: `model_reasoning_probe_public` (function), lines 15195-15220, exports `model_reasoning_probe_public`
- order 1017: `model_reasoning_probe_capabilities` (function), lines 15221-15234, exports `model_reasoning_probe_capabilities`
- order 1018: `openai_compat_probe_headers` (function), lines 15235-15253, exports `openai_compat_probe_headers`
- order 1019: `openai_compat_model_list_urls` (function), lines 15254-15287, exports `openai_compat_model_list_urls`
- order 1020: `anthropic_model_list_url` (function), lines 15288-15302, exports `anthropic_model_list_url`
- order 1021: `extract_openai_compat_model_ids` (function), lines 15303-15337, exports `extract_openai_compat_model_ids`
- order 1022: `extract_openai_compat_model_records` (function), lines 15338-15434, exports `extract_openai_compat_model_records`
- order 1023: `_PROVIDER_MODEL_CACHE_LOCK` (assignment), lines 15435-15437, exports `_PROVIDER_MODEL_CACHE_LOCK`
- order 1024: `_PROVIDER_MODEL_CACHE` (assignment), lines 15438-15438, exports `_PROVIDER_MODEL_CACHE`
- order 1025: `_fetch_provider_models_cached` (function), lines 15439-15512, exports `_fetch_provider_models_cached`
- order 1026: `probe_provider_models` (function), lines 15513-15580, exports `probe_provider_models`
- order 1034: `_is_http_url` (function), lines 15766-15779, exports `_is_http_url`
- order 1035: `_resolve_local_path` (function), lines 15780-15797, exports `_resolve_local_path`

### `mcp/constants.py`

- order 180: `MCP_SERVICE_PORT_OFFSET` (constant), lines 5286-5286, exports `MCP_SERVICE_PORT_OFFSET`
- order 1144: `MCP_PROTOCOL_VERSION` (constant), lines 27355-27384, exports `MCP_PROTOCOL_VERSION`
- order 1145: `MCP_NAME_RE` (constant), lines 27385-27385, exports `MCP_NAME_RE`
- order 1146: `MCP_TOOL_PREFIX` (constant), lines 27386-27386, exports `MCP_TOOL_PREFIX`
- order 1147: `_MCP_DEFAULT_HANDSHAKE_TIMEOUT` (assignment), lines 27387-27387, exports `_MCP_DEFAULT_HANDSHAKE_TIMEOUT`
- order 1148: `_MCP_DEFAULT_CALL_TIMEOUT` (assignment), lines 27388-27388, exports `_MCP_DEFAULT_CALL_TIMEOUT`
- order 1149: `_MCP_MAX_RESULT_CHARS` (assignment), lines 27389-27389, exports `_MCP_MAX_RESULT_CHARS`
- order 1150: `_MCP_TRUST_STORE_VERSION` (assignment), lines 27390-27390, exports `_MCP_TRUST_STORE_VERSION`

### `mcp/driver.py`

- order 1151: `mcp_normalize_name` (function), lines 27391-27400, exports `mcp_normalize_name`
- order 1152: `mcp_normalize_server_configs` (function), lines 27401-27485, exports `mcp_normalize_server_configs`
- order 1153: `mcp_extract_server_configs` (function), lines 27486-27505, exports `mcp_extract_server_configs`
- order 1154: `_mcp_sha256_file` (function), lines 27506-27516, exports `_mcp_sha256_file`
- order 1155: `_mcp_file_identity` (function), lines 27517-27534, exports `_mcp_file_identity`
- order 1156: `mcp_workspace_identity` (function), lines 27535-27553, exports `mcp_workspace_identity`
- order 1157: `mcp_config_file_digest` (function), lines 27554-27561, exports `mcp_config_file_digest`
- order 1158: `mcp_default_trust_store_path` (function), lines 27562-27596, exports `mcp_default_trust_store_path`
- order 1159: `mcp_record_definition_fingerprint` (function), lines 27597-27611, exports `mcp_record_definition_fingerprint`
- order 1160: `_mcp_effective_spawn` (function), lines 27612-27699, exports `_mcp_effective_spawn`
- order 1161: `MCPWorkspaceTrustStore` (class), lines 27700-27761, exports `MCPWorkspaceTrustStore`
- order 1162: `MCPServerProcess` (class), lines 27762-28117, exports `MCPServerProcess`
- order 1163: `MCPManager` (class), lines 28118-28744, exports `MCPManager`

### `mcp/service.py`

- order 1376: `McpServiceHandler` (class), lines 148910-149129, exports `McpServiceHandler`

### `rag/assets.py`

- order 1321: `RAG_ADMIN_INDEX_HTML` (constant), lines 124446-124679, exports `RAG_ADMIN_INDEX_HTML`
- order 1322: `RAG_ADMIN_CSS` (constant), lines 124680-124784, exports `RAG_ADMIN_CSS`
- order 1323: `RAG_ADMIN_JS` (constant), lines 124785-127022, exports `RAG_ADMIN_JS`
- order 1324: `CODE_ADMIN_INDEX_HTML` (constant), lines 127023-127037, exports `CODE_ADMIN_INDEX_HTML`
- order 1325: `RAG_ADMIN_INDEX_HTML` (constant), lines 127038-127038, exports `RAG_ADMIN_INDEX_HTML`
- order 1326: `CODE_ADMIN_INDEX_HTML` (constant), lines 127039-127039, exports `CODE_ADMIN_INDEX_HTML`
- order 1327: `CODE_ADMIN_CSS` (constant), lines 127040-127071, exports `CODE_ADMIN_CSS`
- order 1328: `CODE_ADMIN_JS` (constant), lines 127072-127076, exports `CODE_ADMIN_JS`

### `rag/constants.py`

- order 176: `RAG_LIBRARY_DIRNAME` (constant), lines 5282-5282, exports `RAG_LIBRARY_DIRNAME`
- order 177: `RAG_ADMIN_PORT_OFFSET` (constant), lines 5283-5283, exports `RAG_ADMIN_PORT_OFFSET`
- order 178: `CODE_LIBRARY_DIRNAME` (constant), lines 5284-5284, exports `CODE_LIBRARY_DIRNAME`
- order 184: `WEB_SEARCH_INDEX_DIRNAME` (constant), lines 5293-5293, exports `WEB_SEARCH_INDEX_DIRNAME`
- order 186: `USER_MEMORY_DIRNAME` (constant), lines 5295-5295, exports `USER_MEMORY_DIRNAME`
- order 187: `USER_MEMORY_DB_FILENAME` (constant), lines 5296-5296, exports `USER_MEMORY_DB_FILENAME`
- order 188: `USER_MEMORY_PROFILE_FILENAME` (constant), lines 5297-5297, exports `USER_MEMORY_PROFILE_FILENAME`
- order 189: `USER_MEMORY_MODE_CHOICES` (constant), lines 5298-5298, exports `USER_MEMORY_MODE_CHOICES`
- order 191: `USER_MEMORY_WEAK_CAPSULE_CHARS` (constant), lines 5300-5300, exports `USER_MEMORY_WEAK_CAPSULE_CHARS`
- order 192: `USER_MEMORY_ON_CAPSULE_CHARS` (constant), lines 5301-5301, exports `USER_MEMORY_ON_CAPSULE_CHARS`
- order 193: `USER_MEMORY_CAPSULE_INJECT_CHARS` (constant), lines 5302-5305, exports `USER_MEMORY_CAPSULE_INJECT_CHARS`
- order 194: `USER_MEMORY_MAX_SUMMARY_CHARS` (constant), lines 5306-5306, exports `USER_MEMORY_MAX_SUMMARY_CHARS`
- order 195: `USER_MEMORY_QUERY_LIMIT` (constant), lines 5307-5307, exports `USER_MEMORY_QUERY_LIMIT`
- order 196: `USER_MEMORY_DECAY_HALFLIFE_DAYS` (constant), lines 5308-5308, exports `USER_MEMORY_DECAY_HALFLIFE_DAYS`
- order 197: `USER_MEMORY_PROFILE_SCHEMA_VERSION` (constant), lines 5309-5309, exports `USER_MEMORY_PROFILE_SCHEMA_VERSION`
- order 217: `WEB_SEARCH_CONTEXT_REGISTRY_MAX` (constant), lines 5331-5331, exports `WEB_SEARCH_CONTEXT_REGISTRY_MAX`
- order 218: `WEB_SEARCH_CONTEXT_PROMPT_MAX_ITEMS` (constant), lines 5332-5332, exports `WEB_SEARCH_CONTEXT_PROMPT_MAX_ITEMS`
- order 219: `WEB_SEARCH_CONTEXT_PROMPT_MAX_CHARS` (constant), lines 5333-5333, exports `WEB_SEARCH_CONTEXT_PROMPT_MAX_CHARS`
- order 220: `WEB_SEARCH_CONTEXT_NODE_MAX` (constant), lines 5334-5334, exports `WEB_SEARCH_CONTEXT_NODE_MAX`
- order 221: `WEB_SEARCH_CONTEXT_URL_MAX` (constant), lines 5335-5335, exports `WEB_SEARCH_CONTEXT_URL_MAX`
- order 222: `RAG_CHUNK_CHARS` (constant), lines 5336-5336, exports `RAG_CHUNK_CHARS`
- order 223: `RAG_CHUNK_OVERLAP` (constant), lines 5337-5337, exports `RAG_CHUNK_OVERLAP`
- order 224: `RAG_MAX_CHUNKS_PER_DOC` (constant), lines 5338-5340, exports `RAG_MAX_CHUNKS_PER_DOC`
- order 225: `RAG_MAX_DOCUMENT_CHARS` (constant), lines 5341-5351, exports `RAG_MAX_DOCUMENT_CHARS`
- order 230: `RAG_MAX_QUERY_RESULTS` (constant), lines 5365-5365, exports `RAG_MAX_QUERY_RESULTS`
- order 231: `RAG_HIGH_RECALL_POOL_MULTIPLIER` (constant), lines 5366-5366, exports `RAG_HIGH_RECALL_POOL_MULTIPLIER`
- order 232: `RAG_HIGH_RECALL_MIN_POOL` (constant), lines 5367-5367, exports `RAG_HIGH_RECALL_MIN_POOL`
- order 233: `RAG_RETRIEVAL_MAX_PER_DOC` (constant), lines 5368-5368, exports `RAG_RETRIEVAL_MAX_PER_DOC`
- order 234: `RAG_BM25_K1` (constant), lines 5369-5372, exports `RAG_BM25_K1`
- order 235: `RAG_BM25_B` (constant), lines 5373-5373, exports `RAG_BM25_B`
- order 236: `RAG_BM25_SATURATION` (constant), lines 5374-5380, exports `RAG_BM25_SATURATION`
- order 237: `RAG_SYMBOL_EXACT_BOOST` (constant), lines 5381-5384, exports `RAG_SYMBOL_EXACT_BOOST`
- order 238: `RAG_INDEX_SNAPSHOT_FORMAT` (constant), lines 5385-5388, exports `RAG_INDEX_SNAPSHOT_FORMAT`
- order 239: `RAG_GRAPH_MAX_NODES` (constant), lines 5389-5389, exports `RAG_GRAPH_MAX_NODES`
- order 240: `RAG_TASK_HISTORY_LIMIT` (constant), lines 5390-5390, exports `RAG_TASK_HISTORY_LIMIT`
- order 241: `RAG_MODEL_MEDIA_MAX_BYTES` (constant), lines 5391-5391, exports `RAG_MODEL_MEDIA_MAX_BYTES`
- order 242: `RAG_MAX_IMPORT_FILES` (constant), lines 5392-5392, exports `RAG_MAX_IMPORT_FILES`
- order 243: `RAG_MAX_IMPORT_BATCH_ITEMS` (constant), lines 5393-5393, exports `RAG_MAX_IMPORT_BATCH_ITEMS`
- order 244: `RAG_MAX_IMPORT_BATCH_BYTES` (constant), lines 5394-5394, exports `RAG_MAX_IMPORT_BATCH_BYTES`
- order 245: `RAG_PDF_IMAGE_LIMIT` (constant), lines 5395-5395, exports `RAG_PDF_IMAGE_LIMIT`
- order 246: `RAG_QUERY_CONTEXT_CHARS` (constant), lines 5396-5396, exports `RAG_QUERY_CONTEXT_CHARS`
- order 247: `RAG_MAX_GLOBAL_COMMUNITIES` (constant), lines 5397-5397, exports `RAG_MAX_GLOBAL_COMMUNITIES`
- order 248: `RAG_MAX_COMMUNITY_MAP_SUPPORT` (constant), lines 5398-5398, exports `RAG_MAX_COMMUNITY_MAP_SUPPORT`
- order 249: `RAG_INCLUDE_FILENAME_ENTITIES_DEFAULT` (constant), lines 5399-5399, exports `RAG_INCLUDE_FILENAME_ENTITIES_DEFAULT`
- order 250: `RAG_DYNAMIC_NOISE_MIN_DOC_FREQ` (constant), lines 5400-5400, exports `RAG_DYNAMIC_NOISE_MIN_DOC_FREQ`
- order 251: `RAG_DYNAMIC_NOISE_MIN_COMMUNITY_FREQ` (constant), lines 5401-5401, exports `RAG_DYNAMIC_NOISE_MIN_COMMUNITY_FREQ`
- order 252: `RAG_DYNAMIC_NOISE_SOFT_DOC_RATIO` (constant), lines 5402-5402, exports `RAG_DYNAMIC_NOISE_SOFT_DOC_RATIO`
- order 253: `RAG_DYNAMIC_NOISE_HARD_DOC_RATIO` (constant), lines 5403-5403, exports `RAG_DYNAMIC_NOISE_HARD_DOC_RATIO`
- order 254: `RAG_DYNAMIC_NOISE_SOFT_COMMUNITY_RATIO` (constant), lines 5404-5404, exports `RAG_DYNAMIC_NOISE_SOFT_COMMUNITY_RATIO`
- order 255: `RAG_DYNAMIC_NOISE_HARD_COMMUNITY_RATIO` (constant), lines 5405-5405, exports `RAG_DYNAMIC_NOISE_HARD_COMMUNITY_RATIO`
- order 256: `RAG_MIN_SYNTHESIS_SCORE` (constant), lines 5406-5406, exports `RAG_MIN_SYNTHESIS_SCORE`
- order 257: `RAG_NO_EVIDENCE_THRESHOLD` (constant), lines 5407-5407, exports `RAG_NO_EVIDENCE_THRESHOLD`
- order 258: `RAG_WEAK_MATCH_SCORE_CAP` (constant), lines 5408-5408, exports `RAG_WEAK_MATCH_SCORE_CAP`
- order 259: `RAG_SYNTHESIS_MAX_PER_DOC` (constant), lines 5409-5409, exports `RAG_SYNTHESIS_MAX_PER_DOC`
- order 260: `RAG_WORKFLOW_ACCEPT_SCORE` (constant), lines 5410-5410, exports `RAG_WORKFLOW_ACCEPT_SCORE`
- order 261: `RAG_NO_EVIDENCE_MESSAGE` (constant), lines 5411-5411, exports `RAG_NO_EVIDENCE_MESSAGE`
- order 262: `RAG_CONTEXT_BUDGETS` (constant), lines 5412-5416, exports `RAG_CONTEXT_BUDGETS`
- order 263: `RAG_WEAK_EVIDENCE_MESSAGE` (constant), lines 5417-5417, exports `RAG_WEAK_EVIDENCE_MESSAGE`
- order 264: `RAG_EVIDENCE_SCHEMA_VERSION` (constant), lines 5418-5418, exports `RAG_EVIDENCE_SCHEMA_VERSION`
- order 265: `RAG_EVIDENCE_BATCH_CHARS` (constant), lines 5419-5422, exports `RAG_EVIDENCE_BATCH_CHARS`
- order 266: `RAG_EVALUATION_SUMMARY_CHARS` (constant), lines 5423-5426, exports `RAG_EVALUATION_SUMMARY_CHARS`
- order 267: `RAG_DENSE_DEFAULT_ENABLED` (constant), lines 5427-5427, exports `RAG_DENSE_DEFAULT_ENABLED`
- order 268: `RAG_EMBEDDING_MODE_VALUES` (constant), lines 5428-5428, exports `RAG_EMBEDDING_MODE_VALUES`
- order 269: `RAG_IMPORT_WORKER_COUNT` (constant), lines 5429-5432, exports `RAG_IMPORT_WORKER_COUNT`
- order 271: `RAG_PARSE_TIMEOUT_SECONDS` (constant), lines 5437-5440, exports `RAG_PARSE_TIMEOUT_SECONDS`
- order 1253: `RAG_TERM_GROUPS` (constant), lines 111436-116069, exports `RAG_TERM_GROUPS`
- order 1254: `RAG_RESEARCH_HINTS` (constant), lines 116070-116091, exports `RAG_RESEARCH_HINTS`
- order 1255: `RAG_CODE_HINTS` (constant), lines 116092-116102, exports `RAG_CODE_HINTS`
- order 1256: `RAG_SHORT_TOKEN_ALLOWLIST` (constant), lines 116103-116118, exports `RAG_SHORT_TOKEN_ALLOWLIST`
- order 1257: `RAG_EN_STOPWORDS` (constant), lines 116119-116191, exports `RAG_EN_STOPWORDS`
- order 1258: `RAG_ZH_STOPWORDS` (constant), lines 116192-116228, exports `RAG_ZH_STOPWORDS`
- order 1259: `RAG_GENERIC_ENTITY_TERMS_EN` (constant), lines 116229-116307, exports `RAG_GENERIC_ENTITY_TERMS_EN`
- order 1260: `RAG_GENERIC_ENTITY_TERMS_ZH` (constant), lines 116308-116350, exports `RAG_GENERIC_ENTITY_TERMS_ZH`
- order 1261: `RAG_STRUCTURAL_ENTITY_PATTERNS` (constant), lines 116351-116369, exports `RAG_STRUCTURAL_ENTITY_PATTERNS`
- order 1293: `CODE_LIBRARY_IGNORED_DIRS` (constant), lines 117327-117336, exports `CODE_LIBRARY_IGNORED_DIRS`
- order 1294: `CODE_LIBRARY_LANGUAGE_BY_EXT` (constant), lines 117337-117393, exports `CODE_LIBRARY_LANGUAGE_BY_EXT`
- order 1295: `CODE_LIBRARY_SPECIAL_FILENAMES` (constant), lines 117394-117400, exports `CODE_LIBRARY_SPECIAL_FILENAMES`

### `rag/index.py`

- order 1298: `_code_module_name` (function), lines 117425-117441, exports `_code_module_name`
- order 1299: `_code_choose_community` (function), lines 117442-117451, exports `_code_choose_community`
- order 1300: `_code_query_terms` (function), lines 117452-117466, exports `_code_query_terms`
- order 1309: `TFGraphIDFIndex` (class), lines 118597-120291, exports `TFGraphIDFIndex`
- order 1318: `CodeGraphIndex` (class), lines 123578-124066, exports `CodeGraphIndex`

### `rag/ingestion.py`

- order 1277: `_rag_trigram_set` (function), lines 116747-116754, exports `_rag_trigram_set`
- order 1278: `_rag_jaccard_sim` (function), lines 116755-116764, exports `_rag_jaccard_sim`
- order 1279: `_rag_mmr_select` (function), lines 116765-116814, exports `_rag_mmr_select`
- order 1284: `_rag_embed_text` (function), lines 116949-116972, exports `_rag_embed_text`
- order 1285: `_rag_embed_batch` (function), lines 116973-116981, exports `_rag_embed_batch`
- order 1286: `_rag_window_for_query` (function), lines 116982-116996, exports `_rag_window_for_query`
- order 1287: `_rag_focused_excerpt` (function), lines 116997-117039, exports `_rag_focused_excerpt`
- order 1288: `_rag_query_variants` (function), lines 117040-117079, exports `_rag_query_variants`
- order 1289: `_rag_parse_segments` (function), lines 117080-117142, exports `_rag_parse_segments`
- order 1290: `_rag_boundary_split` (function), lines 117143-117200, exports `_rag_boundary_split`
- order 1316: `_rag_parse_file_worker` (function), lines 122677-122693, exports `_rag_parse_file_worker`
- order 1317: `RAGIngestionService` (class), lines 122694-123577, exports `RAGIngestionService`
- order 1320: `CodeIngestionService` (class), lines 124358-124445, exports `CodeIngestionService`

### `rag/parsers.py`

- order 1262: `EvidenceRecord` (class), lines 116370-116404, exports `EvidenceRecord`
- order 1263: `_rag_float` (function), lines 116405-116411, exports `_rag_float`
- order 1264: `_rag_evidence_source_type` (function), lines 116412-116428, exports `_rag_evidence_source_type`
- order 1265: `_rag_normalize_evidence_record` (function), lines 116429-116484, exports `_rag_normalize_evidence_record`
- order 1266: `_rag_validate_evidence_record` (function), lines 116485-116527, exports `_rag_validate_evidence_record`
- order 1267: `_rag_evidence_batches` (function), lines 116528-116545, exports `_rag_evidence_batches`
- order 1268: `_rag_safe_name` (function), lines 116546-116551, exports `_rag_safe_name`
- order 1269: `_rag_detect_language` (function), lines 116552-116568, exports `_rag_detect_language`
- order 1270: `_rag_cjk_ngrams` (function), lines 116569-116583, exports `_rag_cjk_ngrams`
- order 1271: `_rag_is_noise_token` (function), lines 116584-116605, exports `_rag_is_noise_token`
- order 1272: `_rag_entity_allowed` (function), lines 116606-116620, exports `_rag_entity_allowed`
- order 1273: `_rag_filter_entities` (function), lines 116621-116637, exports `_rag_filter_entities`
- order 1274: `_rag_filename_entity_aliases` (function), lines 116638-116673, exports `_rag_filename_entity_aliases`
- order 1275: `_rag_apply_filename_entity_policy` (function), lines 116674-116706, exports `_rag_apply_filename_entity_policy`
- order 1276: `_rag_choose_community` (function), lines 116707-116746, exports `_rag_choose_community`
- order 1280: `_rag_tokenize` (function), lines 116815-116868, exports `_rag_tokenize`
- order 1281: `_rag_expand_tokens` (function), lines 116869-116892, exports `_rag_expand_tokens`
- order 1282: `_rag_extract_entities` (function), lines 116893-116911, exports `_rag_extract_entities`
- order 1283: `_rag_classify_document` (function), lines 116912-116948, exports `_rag_classify_document`
- order 1291: `_rag_structure_outline` (function), lines 117201-117239, exports `_rag_structure_outline`
- order 1292: `_rag_chunk_text` (function), lines 117240-117326, exports `_rag_chunk_text`
- order 1296: `_code_language_from_name` (function), lines 117401-117419, exports `_code_language_from_name`
- order 1297: `_code_is_test_path` (function), lines 117420-117424, exports `_code_is_test_path`
- order 1301: `_CallCollector` (class), lines 117467-117481, exports `_CallCollector`
- order 1302: `_ALGO_COMPLEXITY_RE` (assignment), lines 117482-117484, exports `_ALGO_COMPLEXITY_RE`
- order 1303: `_ALGO_STEP_RE` (assignment), lines 117485-117485, exports `_ALGO_STEP_RE`
- order 1304: `_ALGO_MATH_VARS` (assignment), lines 117486-117486, exports `_ALGO_MATH_VARS`
- order 1305: `_ALGO_DOC_KEYWORDS` (assignment), lines 117487-117487, exports `_ALGO_DOC_KEYWORDS`
- order 1306: `_detect_algo_chunk` (function), lines 117488-117513, exports `_detect_algo_chunk`
- order 1307: `CodeContentParser` (class), lines 117514-118080, exports `CodeContentParser`
- order 1308: `RAGContentParser` (class), lines 118081-118596, exports `RAGContentParser`

### `rag/store.py`

- order 1310: `RAGLibraryStore` (class), lines 120292-120930, exports `RAGLibraryStore`
- order 1311: `WikiStore` (class), lines 120931-121486, exports `WikiStore`
- order 1312: `UserMemoryStore` (class), lines 121487-122164, exports `UserMemoryStore`
- order 1313: `UserInteractionOptimizer` (class), lines 122165-122233, exports `UserInteractionOptimizer`
- order 1314: `UserIntentProfiler` (class), lines 122234-122275, exports `UserIntentProfiler`
- order 1315: `WorkflowMemoryStore` (class), lines 122276-122676, exports `WorkflowMemoryStore`
- order 1319: `CodeLibraryStore` (class), lines 124067-124357, exports `CodeLibraryStore`

### `rag/web_search.py`

- order 900: `_agent_web_bool` (function), lines 11034-11041, exports `_agent_web_bool`
- order 901: `_agent_web_int` (function), lines 11042-11049, exports `_agent_web_int`
- order 902: `_agent_web_host_is_local_name` (function), lines 11050-11056, exports `_agent_web_host_is_local_name`
- order 903: `_agent_web_ip_is_blocked` (function), lines 11057-11071, exports `_agent_web_ip_is_blocked`
- order 904: `_agent_web_canonical_url` (function), lines 11072-11101, exports `_agent_web_canonical_url`
- order 905: `_agent_web_domain_to_seed` (function), lines 11102-11113, exports `_agent_web_domain_to_seed`
- order 906: `_agent_web_query_terms` (function), lines 11114-11131, exports `_agent_web_query_terms`
- order 907: `_agent_web_query_domain_hints` (function), lines 11132-11172, exports `_agent_web_query_domain_hints`
- order 908: `_agent_web_query_needs_fresh_network` (function), lines 11173-11195, exports `_agent_web_query_needs_fresh_network`
- order 909: `_agent_web_extract_text_snippet` (function), lines 11196-11213, exports `_agent_web_extract_text_snippet`
- order 910: `AgentWebHTMLParser` (class), lines 11214-11293, exports `AgentWebHTMLParser`
- order 911: `_agent_web_decompress_bytes` (function), lines 11294-11317, exports `_agent_web_decompress_bytes`
- order 912: `_agent_web_charset_candidates` (function), lines 11318-11376, exports `_agent_web_charset_candidates`
- order 913: `_agent_web_decode_text_bytes` (function), lines 11377-11411, exports `_agent_web_decode_text_bytes`
- order 914: `AgentWebSearchEngine` (class), lines 11412-13192, exports `AgentWebSearchEngine`

### `server/http.py`

- order 759: `admin_language_payload` (function), lines 7760-7771, exports `admin_language_payload`
- order 884: `_UI_TRUNCATION_MARKER` (assignment), lines 10560-10562, exports `_UI_TRUNCATION_MARKER`
- order 885: `_ui_trim_text` (function), lines 10563-10571, exports `_ui_trim_text`
- order 886: `_bounded_ui_value` (function), lines 10572-10632, exports `_bounded_ui_value`
- order 887: `_bounded_ui_row` (function), lines 10633-10684, exports `_bounded_ui_row`
- order 888: `_bounded_ui_rows` (function), lines 10685-10733, exports `_bounded_ui_rows`
- order 889: `_bounded_ui_is_pinned` (function), lines 10734-10738, exports `_bounded_ui_is_pinned`
- order 890: `_bounded_ui_row_identity` (function), lines 10739-10745, exports `_bounded_ui_row_identity`
- order 891: `_bounded_ui_feed_window` (function), lines 10746-10756, exports `_bounded_ui_feed_window`
- order 892: `_bounded_ui_feed_rows` (function), lines 10757-10789, exports `_bounded_ui_feed_rows`
- order 893: `_bounded_ui_drop_oldest` (function), lines 10790-10800, exports `_bounded_ui_drop_oldest`
- order 894: `_enforce_ui_payload_budget` (function), lines 10801-10848, exports `_enforce_ui_payload_budget`
- order 895: `_apply_lite_snapshot_bounds` (function), lines 10849-10916, exports `_apply_lite_snapshot_bounds`
- order 1365: `AgentHTTPServer` (class), lines 142186-142225, exports `AgentHTTPServer`
- order 1368: `Handler` (class), lines 143445-145458, exports `Handler`
- order 1371: `SkillsReviewHandler` (class), lines 146267-146380, exports `SkillsReviewHandler`
- order 1375: `CollaborationHandler` (class), lines 148438-148909, exports `CollaborationHandler`

### `server/rag_admin.py`

- order 1370: `_RagAdminAuthMixin` (class), lines 146109-146266, exports `_RagAdminAuthMixin`
- order 1372: `RagAdminHandler` (class), lines 146381-146581, exports `RagAdminHandler`
- order 1373: `CodeAdminHandler` (class), lines 146582-146780, exports `CodeAdminHandler`

### `server/skills.py`

- order 1369: `SkillsHandler` (class), lines 145459-146108, exports `SkillsHandler`

### `session/manager.py`

- order 796: `SessionCreationLimitExceeded` (class), lines 8964-8969, exports `SessionCreationLimitExceeded`
- order 1227: `SessionManager` (class), lines 100297-102944, exports `SessionManager`

### `session/state.py`

- order 1226: `SessionState` (class), lines 33900-100296, exports `SessionState`

### `skills/embedded.py`

- order 1099: `EMBEDDED_SKILLS_ARCHIVE_B64` (constant), lines 20124-20125, exports `EMBEDDED_SKILLS_ARCHIVE_B64`
- order 1100: `EMBEDDED_SKILLS_ARCHIVE_SHA256` (constant), lines 20126-20126, exports `EMBEDDED_SKILLS_ARCHIVE_SHA256`
- order 1101: `EMBEDDED_SKILLS_ARCHIVE_FILES` (constant), lines 20127-20149, exports `EMBEDDED_SKILLS_ARCHIVE_FILES`
- order 1126: `BUILTIN_CLAWHUB_SKILLS_VERSION` (constant), lines 23385-23387, exports `BUILTIN_CLAWHUB_SKILLS_VERSION`
- order 1127: `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64` (constant), lines 23388-23633, exports `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64`
- order 1129: `MCP_BUILDER_SKILL_MD` (constant), lines 23681-23855, exports `MCP_BUILDER_SKILL_MD`
- order 1132: `SKILL_PROTOCOL_LOCAL` (constant), lines 23887-23888, exports `SKILL_PROTOCOL_LOCAL`
- order 1133: `SKILL_PROTOCOL_CLAWHUB` (constant), lines 23889-23889, exports `SKILL_PROTOCOL_CLAWHUB`
- order 1134: `SKILL_PROTOCOL_HTTP_JSON` (constant), lines 23890-23890, exports `SKILL_PROTOCOL_HTTP_JSON`
- order 1135: `SKILL_PROTOCOL_SPECS` (constant), lines 23891-23923, exports `SKILL_PROTOCOL_SPECS`

### `skills/provisioning.py`

- order 1102: `ensure_embedded_skills_at_root` (function), lines 20150-20215, exports `ensure_embedded_skills_at_root`
- order 1103: `ensure_embedded_skills` (function), lines 20216-20219, exports `ensure_embedded_skills`
- order 1105: `detect_upload_parser_capabilities` (function), lines 20226-20242, exports `detect_upload_parser_capabilities`
- order 1106: `_render_cap_markdown` (function), lines 20243-20258, exports `_render_cap_markdown`
- order 1107: `_write_text_if_changed` (function), lines 20259-20265, exports `_write_text_if_changed`
- order 1108: `ensure_generated_document_skills` (function), lines 20266-20355, exports `ensure_generated_document_skills`
- order 1109: `ensure_generated_image_coding_feedback_skill` (function), lines 20356-20456, exports `ensure_generated_image_coding_feedback_skill`
- order 1110: `_skill_knowledge_files` (function), lines 20457-20477, exports `_skill_knowledge_files`
- order 1111: `analyze_skill_building_knowledge` (function), lines 20478-20533, exports `analyze_skill_building_knowledge`
- order 1112: `_sanitize_skill_slug` (function), lines 20534-20537, exports `_sanitize_skill_slug`
- order 1113: `_build_skills_gen_skill_content` (function), lines 20538-20570, exports `_build_skills_gen_skill_content`
- order 1114: `ensure_generated_skills_gen_skill` (function), lines 20571-20576, exports `ensure_generated_skills_gen_skill`
- order 1115: `ensure_generated_execution_recovery_skill` (function), lines 20577-20661, exports `ensure_generated_execution_recovery_skill`
- order 1116: `ensure_generated_systematic_debugging_skill` (function), lines 20662-20935, exports `ensure_generated_systematic_debugging_skill`
- order 1117: `ensure_generated_code_engineering_mastery_skill` (function), lines 20936-21055, exports `ensure_generated_code_engineering_mastery_skill`
- order 1118: `ensure_generated_smart_file_navigation_skill` (function), lines 21056-21172, exports `ensure_generated_smart_file_navigation_skill`
- order 1119: `ensure_generated_html_frontend_report_skills` (function), lines 21173-21381, exports `ensure_generated_html_frontend_report_skills`
- order 1120: `ensure_generated_deep_research_skills` (function), lines 21382-21651, exports `ensure_generated_deep_research_skills`
- order 1121: `ensure_generated_research_scientific_skills` (function), lines 21652-22289, exports `ensure_generated_research_scientific_skills`
- order 1122: `ensure_generated_rag_mastery_skills` (function), lines 22290-22591, exports `ensure_generated_rag_mastery_skills`
- order 1123: `ensure_generated_multimodal_comprehension_skills` (function), lines 22592-23286, exports `ensure_generated_multimodal_comprehension_skills`
- order 1124: `ensure_generated_runtime_skills_manifest` (function), lines 23287-23321, exports `ensure_generated_runtime_skills_manifest`
- order 1125: `ensure_generated_agent_web_search_skill` (function), lines 23322-23384, exports `ensure_generated_agent_web_search_skill`
- order 1128: `ensure_embedded_clawhub_skills` (function), lines 23634-23680, exports `ensure_embedded_clawhub_skills`
- order 1130: `ensure_generated_mcp_builder_skill` (function), lines 23856-23867, exports `ensure_generated_mcp_builder_skill`
- order 1131: `ensure_runtime_skills` (function), lines 23868-23886, exports `ensure_runtime_skills`

### `skills/store.py`

- order 587: `_skill_term_match` (function), lines 6410-6430, exports `_skill_term_match`
- order 1136: `_BUILTIN_SKILLS` (assignment), lines 23924-24032, exports `_BUILTIN_SKILLS`
- order 1137: `SkillStore` (class), lines 24033-25948, exports `SkillStore`

### `skills/studio.py`

- order 1348: `SkillsStudioError` (class), lines 128310-128319, exports `SkillsStudioError`
- order 1349: `_studio_slug` (function), lines 128320-128335, exports `_studio_slug`
- order 1350: `_studio_hash` (function), lines 128336-128339, exports `_studio_hash`
- order 1351: `_studio_cookie_value` (function), lines 128340-128349, exports `_studio_cookie_value`
- order 1352: `SkillsStudioStore` (class), lines 128350-130207, exports `SkillsStudioStore`

### `utils/compress.py`

- order 918: `compress_text_blob` (function), lines 13357-13363, exports `compress_text_blob`
- order 919: `decompress_text_blob` (function), lines 13364-13373, exports `decompress_text_blob`

### `utils/crypto.py`

- order 1041: `CryptoBox` (class), lines 16825-16978, exports `CryptoBox`

### `utils/errors.py`

- order 946: `EmptyActionError` (class), lines 13990-13993, exports `EmptyActionError`
- order 1139: `ProcessManagerError` (class), lines 26084-26089, exports `ProcessManagerError`

### `utils/files.py`

- order 746: `_normalize_js_lib_asset_ref` (function), lines 7516-7531, exports `_normalize_js_lib_asset_ref`
- order 747: `_resolve_js_lib_asset_path` (function), lines 7532-7563, exports `_resolve_js_lib_asset_path`
- order 748: `_discover_extra_js_lib_files` (function), lines 7564-7596, exports `_discover_extra_js_lib_files`
- order 859: `safe_path` (function), lines 9973-9983, exports `safe_path`
- order 860: `_safe_js_filename` (function), lines 9984-9992, exports `_safe_js_filename`
- order 861: `_sha256_bytes` (function), lines 9993-9995, exports `_sha256_bytes`
- order 862: `_sha256_file` (function), lines 9996-10005, exports `_sha256_file`
- order 863: `_download_http_bytes` (function), lines 10006-10015, exports `_download_http_bytes`
- order 864: `offline_js_lib_root` (function), lines 10016-10018, exports `offline_js_lib_root`
- order 865: `_offline_js_entry_relative_path` (function), lines 10019-10024, exports `_offline_js_entry_relative_path`
- order 866: `_archive_member_relative_path` (function), lines 10025-10035, exports `_archive_member_relative_path`
- order 867: `_path_size_bytes` (function), lines 10036-10052, exports `_path_size_bytes`
- order 868: `_extract_archive_to_dir` (function), lines 10053-10094, exports `_extract_archive_to_dir`
- order 869: `_package_required_paths` (function), lines 10095-10102, exports `_package_required_paths`
- order 870: `_package_required_globs` (function), lines 10103-10119, exports `_package_required_globs`
- order 871: `_package_install_ready` (function), lines 10120-10142, exports `_package_install_ready`
- order 872: `_postprocess_offline_js_package` (function), lines 10143-10179, exports `_postprocess_offline_js_package`
- order 873: `_ensure_offline_js_package` (function), lines 10180-10224, exports `_ensure_offline_js_package`
- order 874: `_render_offline_js_catalog_md` (function), lines 10225-10242, exports `_render_offline_js_catalog_md`
- order 875: `load_offline_js_lib_index` (function), lines 10243-10253, exports `load_offline_js_lib_index`
- order 876: `ensure_offline_js_libs` (function), lines 10254-10412, exports `ensure_offline_js_libs`
- order 877: `_offline_js_catalog_entry_for_asset` (function), lines 10413-10433, exports `_offline_js_catalog_entry_for_asset`
- order 878: `ensure_offline_js_asset` (function), lines 10434-10491, exports `ensure_offline_js_asset`
- order 879: `_normalize_external_js_url` (function), lines 10492-10497, exports `_normalize_external_js_url`
- order 880: `is_external_js_src` (function), lines 10498-10501, exports `is_external_js_src`
- order 881: `match_offline_js_catalog_by_url` (function), lines 10502-10519, exports `match_offline_js_catalog_by_url`
- order 882: `cache_external_js_url` (function), lines 10520-10555, exports `cache_external_js_url`
- order 1044: `try_read_text` (function), lines 17222-17231, exports `try_read_text`
- order 1067: `_start_offline_js_warmup` (function), lines 18853-18870, exports `_start_offline_js_warmup`

### `utils/http.py`

- order 123: `_URL_OPEN_ORIGINAL` (assignment), lines 4911-4911, exports `_URL_OPEN_ORIGINAL`
- order 124: `_HTTP_SSL_CONTEXT` (assignment), lines 4912-4912, exports `_HTTP_SSL_CONTEXT`
- order 151: `_shared_http_ssl_context` (function), lines 4976-4999, exports `_shared_http_ssl_context`
- order 152: `urlopen` (function), lines 5000-5009, exports `urlopen`
- order 852: `json_response_bytes` (function), lines 9918-9920, exports `json_response_bytes`
- order 853: `read_http_json_body` (function), lines 9921-9934, exports `read_http_json_body`
- order 854: `close_if_http_request_body_unread` (function), lines 9935-9948, exports `close_if_http_request_body_unread`

### `utils/json_utils.py`

- order 175: `JSON_FSYNC_ENABLED` (constant), lines 5281-5281, exports `JSON_FSYNC_ENABLED`
- order 851: `json_dumps` (function), lines 9914-9917, exports `json_dumps`
- order 934: `parse_tool_arguments` (function), lines 13737-13747, exports `parse_tool_arguments`
- order 935: `repair_truncated_json_object` (function), lines 13748-13802, exports `repair_truncated_json_object`
- order 936: `parse_tool_arguments_with_error` (function), lines 13803-13834, exports `parse_tool_arguments_with_error`
- order 937: `_is_valid_json_object` (function), lines 13835-13840, exports `_is_valid_json_object`
- order 938: `_scan_top_level_json_objects` (function), lines 13841-13864, exports `_scan_top_level_json_objects`
- order 939: `reconstruct_streamed_tool_args` (function), lines 13865-13909, exports `reconstruct_streamed_tool_args`
- order 960: `parse_json_object` (function), lines 14264-14270, exports `parse_json_object`
- order 961: `decode_model_json_object` (function), lines 14271-14305, exports `decode_model_json_object`
- order 963: `standard_model_json_object` (function), lines 14310-14373, exports `standard_model_json_object`
- order 964: `semantic_json_repair_request` (function), lines 14374-14390, exports `semantic_json_repair_request`
- order 965: `validate_semantic_json_repair` (function), lines 14391-14420, exports `validate_semantic_json_repair`
- order 967: `extract_json_object_from_text` (function), lines 14473-14497, exports `extract_json_object_from_text`
- order 1045: `_json_default_copy` (function), lines 17232-17238, exports `_json_default_copy`
- order 1046: `_read_json_file` (function), lines 17239-17260, exports `_read_json_file`
- order 1047: `_write_json_file` (function), lines 17261-17289, exports `_write_json_file`

### `utils/media.py`

- order 739: `_capability_probe_png_bytes` (function), lines 7134-7152, exports `_capability_probe_png_bytes`
- order 740: `_capability_probe_audio_bytes` (function), lines 7153-7166, exports `_capability_probe_audio_bytes`
- order 741: `_capability_probe_video_bytes` (function), lines 7167-7185, exports `_capability_probe_video_bytes`
- order 812: `guess_mime_from_name` (function), lines 9330-9334, exports `guess_mime_from_name`
- order 813: `_convert_image_to_safe_format` (function), lines 9335-9354, exports `_convert_image_to_safe_format`
- order 814: `guess_ext_from_mime` (function), lines 9355-9363, exports `guess_ext_from_mime`

### `utils/misc.py`

- order 815: `now_ts` (function), lines 9364-9366, exports `now_ts`
- order 816: `_benign_socket_log_lock` (assignment), lines 9367-9369, exports `_benign_socket_log_lock`
- order 817: `_benign_socket_log_state` (assignment), lines 9370-9370, exports `_benign_socket_log_state`
- order 819: `is_network_change_socket_error` (function), lines 9386-9410, exports `is_network_change_socket_error`
- order 820: `is_benign_socket_error` (function), lines 9411-9435, exports `is_benign_socket_error`
- order 821: `_socket_error_code` (function), lines 9436-9447, exports `_socket_error_code`
- order 822: `_log_benign_socket_error_limited` (function), lines 9448-9484, exports `_log_benign_socket_error_limited`
- order 823: `swallow_benign_socket_error` (function), lines 9485-9493, exports `swallow_benign_socket_error`
- order 824: `normalize_timeout_seconds` (function), lines 9494-9509, exports `normalize_timeout_seconds`
- order 825: `detect_local_lan_ip` (function), lines 9510-9521, exports `detect_local_lan_ip`
- order 826: `_LOCAL_LAN_IP_CACHE` (assignment), lines 9522-9523, exports `_LOCAL_LAN_IP_CACHE`
- order 827: `detect_local_lan_ip_cached` (function), lines 9524-9537, exports `detect_local_lan_ip_cached`
- order 828: `_NETWORK_CHANGE_STATE` (assignment), lines 9538-9543, exports `_NETWORK_CHANGE_STATE`
- order 829: `_network_change_lock` (assignment), lines 9544-9544, exports `_network_change_lock`
- order 830: `NETWORK_CHANGE_RECHECK_DELAYS` (constant), lines 9545-9546, exports `NETWORK_CHANGE_RECHECK_DELAYS`
- order 831: `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS` (constant), lines 9547-9547, exports `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS`
- order 832: `register_network_change_listeners` (function), lines 9548-9561, exports `register_network_change_listeners`
- order 833: `_network_change_urls` (function), lines 9562-9569, exports `_network_change_urls`
- order 834: `_network_change_watch` (function), lines 9570-9621, exports `_network_change_watch`
- order 835: `_report_network_change` (function), lines 9622-9641, exports `_report_network_change`
- order 855: `make_id` (function), lines 9949-9951, exports `make_id`
- order 856: `sanitize_profile_id` (function), lines 9952-9955, exports `sanitize_profile_id`
- order 1039: `user_id_from_ip` (function), lines 16784-16791, exports `user_id_from_ip`
- order 1043: `_meta_string_list` (function), lines 17208-17221, exports `_meta_string_list`
- order 1104: `_module_exists` (function), lines 20220-20225, exports `_module_exists`

### `utils/sqlite.py`

- order 70: `_ClosingSQLiteConnection` (class), lines 76-85, exports `_ClosingSQLiteConnection`
- order 71: `_connect_sqlite` (function), lines 86-119, exports `_connect_sqlite`
- order 1377: `sqlite_failure_diagnostics` (function), lines 149130-149214, exports `sqlite_failure_diagnostics`

### `utils/text.py`

- order 163: `MAX_TOOL_OUTPUT` (constant), lines 5269-5269, exports `MAX_TOOL_OUTPUT`
- order 543: `SOCKET_NOISE_LINE_PATTERNS` (constant), lines 6157-6162, exports `SOCKET_NOISE_LINE_PATTERNS`
- order 818: `filter_runtime_noise_lines` (function), lines 9371-9385, exports `filter_runtime_noise_lines`
- order 840: `safe_utf8_bytes` (function), lines 9767-9771, exports `safe_utf8_bytes`
- order 841: `escape_invalid_utf8_text` (function), lines 9772-9774, exports `escape_invalid_utf8_text`
- order 842: `sanitize_utf8_surrogates` (function), lines 9775-9788, exports `sanitize_utf8_surrogates`
- order 843: `decode_utf8_replace` (function), lines 9789-9793, exports `decode_utf8_replace`
- order 883: `trim` (function), lines 10556-10559, exports `trim`
- order 896: `is_synthetic_public_progress` (function), lines 10917-10936, exports `is_synthetic_public_progress`
- order 898: `display_clean` (function), lines 11000-11014, exports `display_clean`
- order 899: `short_title_from` (function), lines 11015-11033, exports `short_title_from`
- order 915: `_fmt_export_ts` (function), lines 13193-13203, exports `_fmt_export_ts`
- order 916: `_html_esc` (function), lines 13204-13207, exports `_html_esc`
- order 917: `_text_to_minimal_pdf` (function), lines 13208-13356, exports `_text_to_minimal_pdf`
- order 920: `normalize_embedded_newlines` (function), lines 13374-13383, exports `normalize_embedded_newlines`
- order 921: `_map_todo_status_token` (function), lines 13384-13422, exports `_map_todo_status_token`
- order 922: `_TODO_SHORT_ID_RE` (assignment), lines 13423-13430, exports `_TODO_SHORT_ID_RE`
- order 923: `_TODO_SHORT_ID_TAG_RE` (assignment), lines 13431-13431, exports `_TODO_SHORT_ID_TAG_RE`
- order 924: `normalize_todo_short_id` (function), lines 13432-13437, exports `normalize_todo_short_id`
- order 925: `strip_todo_short_id_tag` (function), lines 13438-13446, exports `strip_todo_short_id_tag`
- order 926: `split_todo_status_text` (function), lines 13447-13451, exports `split_todo_status_text`
- order 927: `split_todo_status_text_with_id` (function), lines 13452-13525, exports `split_todo_status_text_with_id`
- order 928: `extract_todo_rows_from_text` (function), lines 13526-13608, exports `extract_todo_rows_from_text`
- order 929: `decode_structured_todo_container` (function), lines 13609-13627, exports `decode_structured_todo_container`
- order 930: `infer_todo_status_from_text` (function), lines 13628-13636, exports `infer_todo_status_from_text`
- order 931: `split_structured_todo_content` (function), lines 13637-13692, exports `split_structured_todo_content`
- order 932: `is_todo_transport_metadata` (function), lines 13693-13706, exports `is_todo_transport_metadata`
- order 933: `normalize_work_text` (function), lines 13707-13736, exports `normalize_work_text`
- order 1070: `make_unified_diff` (function), lines 18916-18934, exports `make_unified_diff`
- order 1071: `_skip_row` (function), lines 18935-18940, exports `_skip_row`
- order 1072: `_row_is_hot` (function), lines 18941-18944, exports `_row_is_hot`
- order 1073: `_hotspot_index` (function), lines 18945-18968, exports `_hotspot_index`
- order 1074: `_compress_rows_keep_hotspot` (function), lines 18969-19018, exports `_compress_rows_keep_hotspot`
- order 1075: `_focused_diff_rows_from_opcodes` (function), lines 19019-19153, exports `_focused_diff_rows_from_opcodes`
- order 1076: `make_numbered_diff` (function), lines 19154-19186, exports `make_numbered_diff`
- order 1077: `render_numbered_diff_text` (function), lines 19187-19200, exports `render_numbered_diff_text`

### `web/admin_assets.py`

- order 1249: `ADMIN_INDEX_HTML` (constant), lines 110410-110737, exports `ADMIN_INDEX_HTML`
- order 1250: `ADMIN_INDEX_HTML` (constant), lines 110738-110738, exports `ADMIN_INDEX_HTML`
- order 1251: `ADMIN_CSS` (constant), lines 110739-110903, exports `ADMIN_CSS`
- order 1252: `ADMIN_JS` (constant), lines 110904-111435, exports `ADMIN_JS`

### `web/assets.py`

- order 1236: `INDEX_HTML` (constant), lines 103053-103435, exports `INDEX_HTML`
- order 1237: `INDEX_HTML` (constant), lines 103436-103436, exports `INDEX_HTML`
- order 1238: `APP_CSS` (constant), lines 103437-104388, exports `APP_CSS`
- order 1239: `APP_JS` (constant), lines 104389-109349, exports `APP_JS`
- order 1240: `APP_JS` (constant), lines 109350-109789, exports `APP_JS`
- order 1241: `APP_JS` (constant), lines 109790-109898, exports `APP_JS`
- order 1242: `APP_CSS` (constant), lines 109899-109945, exports `APP_CSS`
- order 1243: `APP_CSS` (constant), lines 109946-109964, exports `APP_CSS`
- order 1244: `APP_TS` (constant), lines 109965-110004, exports `APP_TS`

### `web/logos.py`

- order 1228: `SERVICE_LOGOS` (constant), lines 102945-103007, exports `SERVICE_LOGOS`
- order 1229: `service_logo_svg` (function), lines 103008-103024, exports `service_logo_svg`
- order 1230: `service_favicon_link` (function), lines 103025-103030, exports `service_favicon_link`
- order 1231: `_SERVICE_LOGO_MARKER_RE` (assignment), lines 103031-103033, exports `_SERVICE_LOGO_MARKER_RE`
- order 1232: `_SERVICE_LOGO_SVG_RE` (assignment), lines 103034-103034, exports `_SERVICE_LOGO_SVG_RE`
- order 1233: `_SERVICE_FAVICON_RE` (assignment), lines 103035-103035, exports `_SERVICE_FAVICON_RE`
- order 1234: `embed_service_logos` (function), lines 103036-103046, exports `embed_service_logos`
- order 1235: `rebrand_service_logos` (function), lines 103047-103052, exports `rebrand_service_logos`

### `web/skills_assets.py`

- order 1245: `SKILLS_INDEX_HTML` (constant), lines 110005-110161, exports `SKILLS_INDEX_HTML`
- order 1246: `SKILLS_INDEX_HTML` (constant), lines 110162-110162, exports `SKILLS_INDEX_HTML`
- order 1247: `SKILLS_EXTRA_CSS` (constant), lines 110163-110263, exports `SKILLS_EXTRA_CSS`
- order 1248: `SKILLS_APP_JS` (constant), lines 110264-110409, exports `SKILLS_APP_JS`
