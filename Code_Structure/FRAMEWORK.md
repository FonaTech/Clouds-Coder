# Code_Structure Framework

## Overview

- Source snapshot: `Clouds_Coder.py` (1383 top-level statements)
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
| `admin/auth.py` | 3 | 3 | `admin/constants.py`, `utils/misc.py`, `utils/sqlite.py` | 16801–17643 |
| `admin/config.py` | 9 | 9 | `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/constants.py`, `llm/gate.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 18391–18924 |
| `admin/constants.py` | 17 | 16 | `web/logos.py` | 4917–130325 |
| `agent/background.py` | 1 | 1 | `agent/process.py`, `config/constants.py`, `ide/sandbox.py`, `utils/misc.py`, `utils/text.py` | 26459–27084 |
| `agent/bus.py` | 1 | 1 | `config/constants.py`, `utils/crypto.py`, `utils/misc.py` | 27085–27150 |
| `agent/context.py` | 2 | 2 | `agent/tools.py` | 5655–14318 |
| `agent/errors.py` | 1 | 1 | — | 14003–14006 |
| `agent/events.py` | 1 | 1 | — | 19651–19705 |
| `agent/evidence.py` | 2 | 2 | `utils/sqlite.py` | 33621–33960 |
| `agent/process.py` | 9 | 9 | `ide/sandbox.py`, `utils/errors.py`, `utils/misc.py`, `utils/text.py` | 6003–26458 |
| `agent/tasks.py` | 1 | 1 | `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py` | 25958–26092 |
| `agent/todo.py` | 1 | 1 | `config/constants.py`, `config/settings.py`, `utils/misc.py`, `utils/text.py` | 19706–20132 |
| `agent/tools.py` | 17 | 21 | `config/constants.py`, `config/settings.py`, `utils/text.py` | 19530–33088 |
| `agent/worktree.py` | 1 | 1 | `agent/process.py`, `agent/tasks.py`, `config/constants.py`, `utils/crypto.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 27151–27363 |
| `app/context.py` | 1 | 1 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `agent/tools.py`, `app/services.py`, `collaboration/core.py`, `config/bootstrap.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/assets.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `ide/toolchains.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/driver.py`, `rag/assets.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `rag/store.py`, `server/http.py`, `session/manager.py`, `session/state.py`, `skills/provisioning.py`, `skills/store.py`, `skills/studio.py`, `utils/crypto.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/assets.py`, `web/skills_assets.py` | 130391–142292 |
| `app/main.py` | 2 | 1 | `admin/config.py`, `admin/constants.py`, `agent/tools.py`, `app/context.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/handler.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/service.py`, `rag/constants.py`, `server/http.py`, `server/rag_admin.py`, `server/skills.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 149415–151477 |
| `app/services.py` | 2 | 2 | `admin/constants.py`, `config/settings.py`, `skills/embedded.py`, `skills/store.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 142333–143551 |
| `collaboration/core.py` | 23 | 23 | `config/constants.py`, `utils/sqlite.py` | 1529–4770 |
| `collaboration/watcher.py` | 2 | 2 | `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 149322–149414 |
| `config/bootstrap.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `utils/json_utils.py`, `utils/misc.py` | 126–17356 |
| `config/constants.py` | 556 | 550 | `config/bootstrap.py`, `rag/constants.py`, `web/logos.py` | 1480–130320 |
| `config/paths.py` | 13 | 13 | `agent/process.py`, `utils/crypto.py`, `utils/text.py` | 4916–9981 |
| `config/settings.py` | 79 | 79 | `agent/tools.py`, `config/constants.py`, `config/paths.py`, `ide/preview.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/constants.py`, `skills/provisioning.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7601–32273 |
| `ide/assets.py` | 11 | 3 | `web/logos.py` | 127184–128391 |
| `ide/auth.py` | 2 | 2 | `admin/auth.py`, `admin/constants.py`, `config/constants.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 17644–18375 |
| `ide/errors.py` | 2 | 2 | — | 18376–18390 |
| `ide/events.py` | 1 | 1 | `config/constants.py`, `utils/text.py` | 10946–11008 |
| `ide/handler.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/auth.py`, `ide/errors.py`, `ide/events.py`, `session/manager.py`, `session/state.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 146888–148544 |
| `ide/preview.py` | 12 | 12 | `config/constants.py`, `utils/text.py` | 19210–19650 |
| `ide/sandbox.py` | 21 | 21 | `agent/process.py`, `utils/misc.py` | 9803–33620 |
| `ide/toolchains.py` | 7 | 7 | — | 6395–130390 |
| `llm/client.py` | 2 | 2 | `agent/context.py`, `agent/tools.py`, `config/constants.py`, `config/settings.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 28754–32179 |
| `llm/constants.py` | 24 | 24 | — | 4914–14689 |
| `llm/gate.py` | 22 | 22 | `config/constants.py`, `config/settings.py`, `llm/client.py`, `utils/misc.py`, `utils/text.py` | 5797–29231 |
| `llm/utils.py` | 52 | 52 | `agent/context.py`, `agent/process.py`, `config/settings.py`, `llm/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 13919–15806 |
| `mcp/constants.py` | 8 | 8 | — | 5286–27399 |
| `mcp/driver.py` | 13 | 13 | `mcp/constants.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 27400–28753 |
| `mcp/service.py` | 1 | 1 | `app/context.py`, `config/constants.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py`, `web/logos.py` | 149017–149236 |
| `rag/assets.py` | 8 | 6 | `web/logos.py` | 124553–127183 |
| `rag/constants.py` | 77 | 77 | — | 5282–117507 |
| `rag/index.py` | 5 | 5 | `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `rag/parsers.py`, `utils/misc.py`, `utils/text.py` | 117532–124173 |
| `rag/ingestion.py` | 13 | 13 | `config/constants.py`, `config/settings.py`, `rag/constants.py`, `rag/parsers.py`, `rag/store.py`, `session/state.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 116854–124552 |
| `rag/parsers.py` | 31 | 31 | `agent/process.py`, `config/constants.py`, `rag/constants.py`, `rag/ingestion.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/text.py` | 116477–118703 |
| `rag/store.py` | 7 | 7 | `config/constants.py`, `config/settings.py`, `ide/preview.py`, `rag/constants.py`, `rag/index.py`, `rag/ingestion.py`, `rag/parsers.py`, `skills/provisioning.py`, `utils/files.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 120399–124464 |
| `rag/web_search.py` | 15 | 15 | `config/constants.py`, `config/paths.py`, `rag/constants.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 11043–13201 |
| `server/http.py` | 17 | 17 | `admin/auth.py`, `admin/config.py`, `admin/constants.py`, `agent/process.py`, `app/context.py`, `collaboration/core.py`, `collaboration/watcher.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/auth.py`, `ide/handler.py`, `ide/preview.py`, `llm/gate.py`, `llm/utils.py`, `server/rag_admin.py`, `session/manager.py`, `session/state.py`, `skills/studio.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py`, `web/admin_assets.py`, `web/logos.py` | 7764–149016 |
| `server/rag_admin.py` | 3 | 3 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `rag/constants.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 146216–146887 |
| `server/skills.py` | 1 | 1 | `admin/auth.py`, `app/context.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/gate.py`, `session/manager.py`, `skills/provisioning.py`, `skills/studio.py`, `utils/http.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 145566–146215 |
| `session/manager.py` | 2 | 2 | `agent/process.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `rag/store.py`, `session/state.py`, `skills/store.py`, `utils/crypto.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 8968–103051 |
| `session/state.py` | 1 | 1 | `admin/constants.py`, `agent/background.py`, `agent/bus.py`, `agent/context.py`, `agent/errors.py`, `agent/events.py`, `agent/evidence.py`, `agent/process.py`, `agent/tasks.py`, `agent/todo.py`, `agent/tools.py`, `agent/worktree.py`, `collaboration/core.py`, `config/constants.py`, `config/paths.py`, `config/settings.py`, `ide/events.py`, `ide/preview.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `llm/gate.py`, `llm/utils.py`, `mcp/constants.py`, `mcp/driver.py`, `rag/constants.py`, `rag/parsers.py`, `rag/web_search.py`, `server/http.py`, `skills/provisioning.py`, `skills/store.py`, `utils/compress.py`, `utils/crypto.py`, `utils/errors.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/media.py`, `utils/misc.py`, `utils/text.py` | 33961–100403 |
| `skills/embedded.py` | 10 | 10 | — | 20133–23932 |
| `skills/provisioning.py` | 26 | 26 | `config/paths.py`, `skills/embedded.py`, `utils/files.py`, `utils/json_utils.py`, `utils/misc.py` | 20159–23895 |
| `skills/store.py` | 3 | 3 | `config/constants.py`, `config/settings.py`, `llm/utils.py`, `skills/embedded.py`, `utils/files.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 6414–25957 |
| `skills/studio.py` | 5 | 5 | `agent/process.py`, `collaboration/core.py`, `config/constants.py`, `config/settings.py`, `ide/sandbox.py`, `llm/client.py`, `llm/constants.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/sqlite.py`, `utils/text.py` | 128417–130314 |
| `utils/compress.py` | 2 | 2 | — | 13366–13382 |
| `utils/crypto.py` | 1 | 1 | `utils/json_utils.py` | 16834–16987 |
| `utils/errors.py` | 2 | 2 | — | 13999–26098 |
| `utils/files.py` | 29 | 29 | `config/constants.py`, `config/paths.py`, `utils/http.py`, `utils/json_utils.py`, `utils/misc.py`, `utils/text.py` | 7520–18879 |
| `utils/http.py` | 7 | 7 | `utils/json_utils.py`, `utils/text.py` | 4911–9957 |
| `utils/json_utils.py` | 17 | 17 | `utils/text.py` | 5281–17298 |
| `utils/media.py` | 6 | 6 | — | 7138–9367 |
| `utils/misc.py` | 25 | 25 | `config/constants.py` | 9368–20234 |
| `utils/sqlite.py` | 3 | 3 | — | 76–149321 |
| `utils/text.py` | 36 | 36 | `config/constants.py` | 5269–19209 |
| `web/admin_assets.py` | 4 | 3 | `web/logos.py` | 110517–111542 |
| `web/assets.py` | 9 | 4 | `web/logos.py` | 103160–110111 |
| `web/logos.py` | 8 | 8 | — | 103052–103159 |
| `web/skills_assets.py` | 4 | 3 | `web/logos.py` | 110112–110516 |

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

- order 1041: `trusted_client_ip` (function), lines 16801-16833, exports `trusted_client_ip`
- order 1055: `AdminAuthError` (class), lines 17357-17364, exports `AdminAuthError`
- order 1056: `AdminAuthStore` (class), lines 17365-17643, exports `AdminAuthStore`

### `admin/config.py`

- order 1061: `_admin_config_schema` (function), lines 18391-18515, exports `_admin_config_schema`
- order 1062: `_admin_factory_config` (function), lines 18516-18519, exports `_admin_factory_config`
- order 1063: `_admin_upgrade_stored_config` (function), lines 18520-18536, exports `_admin_upgrade_stored_config`
- order 1064: `_admin_coerce_config` (function), lines 18537-18692, exports `_admin_coerce_config`
- order 1065: `_admin_config_to_argv` (function), lines 18693-18733, exports `_admin_config_to_argv`
- order 1066: `_admin_restart_probe_url` (function), lines 18734-18749, exports `_admin_restart_probe_url`
- order 1067: `_admin_supervised_restart` (function), lines 18750-18861, exports `_admin_supervised_restart`
- order 1069: `_admin_argparse_defaults` (function), lines 18880-18903, exports `_admin_argparse_defaults`
- order 1070: `_admin_config_from_namespace` (function), lines 18904-18924, exports `_admin_config_from_namespace`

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
- order 1358: `ADMIN_SKILLS_REVIEW_HTML` (constant), lines 130321-130322, exports `ADMIN_SKILLS_REVIEW_HTML`
- order 1359: `ADMIN_SKILLS_REVIEW_HTML` (constant), lines 130323-130323, exports `ADMIN_SKILLS_REVIEW_HTML`
- order 1360: `ADMIN_SKILLS_REVIEW_CSS` (constant), lines 130324-130324, exports `ADMIN_SKILLS_REVIEW_CSS`
- order 1361: `ADMIN_SKILLS_REVIEW_JS` (constant), lines 130325-130325, exports `ADMIN_SKILLS_REVIEW_JS`

### `agent/background.py`

- order 1142: `BackgroundManager` (class), lines 26459-27084, exports `BackgroundManager`

### `agent/bus.py`

- order 1143: `MessageBus` (class), lines 27085-27150, exports `MessageBus`

### `agent/context.py`

- order 346: `_READ_DISPATCH_CONTEXT` (assignment), lines 5655-5658, exports `_READ_DISPATCH_CONTEXT`
- order 963: `compact_successful_write_history` (function), lines 14315-14318, exports `compact_successful_write_history`

### `agent/errors.py`

- order 948: `CircuitBreakerTriggered` (class), lines 14003-14006, exports `CircuitBreakerTriggered`

### `agent/events.py`

- order 1098: `EventHub` (class), lines 19651-19705, exports `EventHub`

### `agent/evidence.py`

- order 1225: `EvidenceRetrievalController` (class), lines 33621-33957, exports `EvidenceRetrievalController`
- order 1226: `_EVIDENCE_CONTROLLER_INIT_LOCK` (assignment), lines 33958-33960, exports `_EVIDENCE_CONTROLLER_INIT_LOCK`

### `agent/process.py`

- order 463: `_TOOL_CANCEL_LOCAL` (assignment), lines 6003-6006, exports `_TOOL_CANCEL_LOCAL`
- order 464: `_TOOL_ORPHAN_LOCK` (assignment), lines 6007-6007, exports `_TOOL_ORPHAN_LOCK`
- order 846: `subprocess_text_encodings` (function), lines 9821-9842, exports `subprocess_text_encodings`
- order 847: `decode_subprocess_bytes` (function), lines 9843-9869, exports `decode_subprocess_bytes`
- order 848: `run_subprocess_text` (function), lines 9870-9892, exports `run_subprocess_text`
- order 849: `windows_utf8_shell_command` (function), lines 9893-9899, exports `windows_utf8_shell_command`
- order 850: `shell_process_invocation` (function), lines 9900-9910, exports `shell_process_invocation`
- order 851: `join_shell_task_command` (function), lines 9911-9922, exports `join_shell_task_command`
- order 1141: `UserProcessManager` (class), lines 26099-26458, exports `UserProcessManager`

### `agent/tasks.py`

- order 1139: `TaskManager` (class), lines 25958-26092, exports `TaskManager`

### `agent/todo.py`

- order 1099: `TodoManager` (class), lines 19706-20132, exports `TodoManager`

### `agent/tools.py`

- order 1093: `_ask_user_option_rows` (function), lines 19530-19563, exports `_ask_user_option_rows`
- order 1094: `_ask_user_option_value` (function), lines 19564-19569, exports `_ask_user_option_value`
- order 1186: `tool_def` (function), lines 32180-32193, exports `tool_def`
- order 1191: `bash_operation_is_observation` (function), lines 32274-32277, exports `bash_operation_is_observation`
- order 1192: `bash_operation_is_marked_observation` (function), lines 32278-32282, exports `bash_operation_is_marked_observation`
- order 1193: `TOOLS` (constant), lines 32283-32924, exports `TOOLS`
- order 1194: `TOOL_REQUIRED_ARGS` (constant), lines 32925-32926, exports `TOOL_REQUIRED_ARGS`
- order 1195: `TOOL_SPEC_BY_NAME` (constant), lines 32927-32927, exports `TOOL_SPEC_BY_NAME`
- order 1196: `_for_32928` (statement), lines 32928-32937, exports `_tool`, `_fn`, `_name`, `_required`
- order 1197: `TOOL_NAME_FUZZY_MAP` (constant), lines 32938-32939, exports `TOOL_NAME_FUZZY_MAP`
- order 1198: `_for_32940` (statement), lines 32940-32943, exports `_name`, `_key`
- order 1199: `_for_32945` (statement), lines 32944-32961, exports `_alias`, `_target`
- order 1200: `is_todo_resume_tool_name` (function), lines 32962-32978, exports `is_todo_resume_tool_name`
- order 1201: `canonicalize_tool_name` (function), lines 32979-32997, exports `canonicalize_tool_name`
- order 1202: `filter_tool_specs_for_runtime` (function), lines 32998-33013, exports `filter_tool_specs_for_runtime`
- order 1203: `DEVELOPER_TOOL_DROP` (constant), lines 33014-33024, exports `DEVELOPER_TOOL_DROP`
- order 1204: `AGENT_TOOL_ALLOWLIST` (constant), lines 33025-33088, exports `AGENT_TOOL_ALLOWLIST`

### `agent/worktree.py`

- order 1144: `WorktreeManager` (class), lines 27151-27363, exports `WorktreeManager`

### `app/context.py`

- order 1365: `AppContext` (class), lines 130391-142292, exports `AppContext`

### `app/main.py`

- order 1381: `main` (function), lines 149415-151474, exports `main`
- order 1382: `_main_guard_151476` (main_guard), lines 151475-151477, exports —

### `app/services.py`

- order 1367: `TelemetryStore` (class), lines 142333-142741, exports `TelemetryStore`
- order 1368: `ApplicationRegistry` (class), lines 142742-143551, exports `ApplicationRegistry`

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

- order 1379: `collaboration_file_watcher_loop` (function), lines 149322-149396, exports `collaboration_file_watcher_loop`
- order 1380: `collaboration_watcher_health` (function), lines 149397-149414, exports `collaboration_watcher_health`

### `config/bootstrap.py`

- order 73: `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64` (assignment), lines 126-1362, exports `_EMBEDDED_LIQUID_KERNEL_PACKAGE_B64`
- order 74: `sync_embedded_liquid_kernel_bundle` (function), lines 1363-1386, exports `sync_embedded_liquid_kernel_bundle`
- order 75: `_ensure_embedded_liquid_kernel_package` (function), lines 1387-1479, exports `_ensure_embedded_liquid_kernel_package`
- order 78: `_ensure_liquid_kernel_sqlite_lifecycle` (function), lines 1488-1503, exports `_ensure_liquid_kernel_sqlite_lifecycle`
- order 1052: `_liquid_kernel_history_present` (function), lines 17308-17312, exports `_liquid_kernel_history_present`
- order 1053: `prepare_liquid_kernel_runtime` (function), lines 17313-17342, exports `prepare_liquid_kernel_runtime`
- order 1054: `_persist_liquid_kernel_bootstrap` (function), lines 17343-17356, exports `_persist_liquid_kernel_bootstrap`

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
- order 486: `RUNTIME_STATE_SNAPSHOT_KEY` (constant), lines 6068-6071, exports `RUNTIME_STATE_SNAPSHOT_KEY`
- order 487: `AGENT_MSG_LIMIT_TIER0` (constant), lines 6072-6073, exports `AGENT_MSG_LIMIT_TIER0`
- order 488: `AGENT_MSG_LIMIT_TIER1` (constant), lines 6074-6074, exports `AGENT_MSG_LIMIT_TIER1`
- order 489: `AGENT_MSG_LIMIT_TIER2` (constant), lines 6075-6075, exports `AGENT_MSG_LIMIT_TIER2`
- order 490: `AGENT_MSG_LIMIT_TIER3` (constant), lines 6076-6076, exports `AGENT_MSG_LIMIT_TIER3`
- order 491: `AGENT_CTX_LIMIT_TIER0` (constant), lines 6077-6077, exports `AGENT_CTX_LIMIT_TIER0`
- order 492: `AGENT_CTX_LIMIT_TIER1` (constant), lines 6078-6078, exports `AGENT_CTX_LIMIT_TIER1`
- order 493: `AGENT_CTX_LIMIT_TIER2` (constant), lines 6079-6079, exports `AGENT_CTX_LIMIT_TIER2`
- order 494: `AGENT_CTX_LIMIT_TIER3` (constant), lines 6080-6080, exports `AGENT_CTX_LIMIT_TIER3`
- order 495: `MANAGER_CTX_LIMIT_TIER0` (constant), lines 6081-6081, exports `MANAGER_CTX_LIMIT_TIER0`
- order 496: `MANAGER_CTX_LIMIT_TIER1` (constant), lines 6082-6082, exports `MANAGER_CTX_LIMIT_TIER1`
- order 497: `MANAGER_CTX_LIMIT_TIER2` (constant), lines 6083-6083, exports `MANAGER_CTX_LIMIT_TIER2`
- order 498: `MANAGER_CTX_LIMIT_TIER3` (constant), lines 6084-6084, exports `MANAGER_CTX_LIMIT_TIER3`
- order 499: `MAX_CONTEXT_ARCHIVE_SEGMENTS` (constant), lines 6085-6085, exports `MAX_CONTEXT_ARCHIVE_SEGMENTS`
- order 500: `MAX_USER_BUBBLE_LOG` (constant), lines 6086-6087, exports `MAX_USER_BUBBLE_LOG`
- order 501: `UI_PINNED_USER_ROWS_LITE` (constant), lines 6088-6091, exports `UI_PINNED_USER_ROWS_LITE`
- order 502: `UI_PINNED_USER_ROWS_FULL` (constant), lines 6092-6092, exports `UI_PINNED_USER_ROWS_FULL`
- order 503: `UI_PINNED_USER_ROWS_BYTES` (constant), lines 6093-6093, exports `UI_PINNED_USER_ROWS_BYTES`
- order 504: `UI_PINNED_USER_ROWS_IDE` (constant), lines 6094-6094, exports `UI_PINNED_USER_ROWS_IDE`
- order 505: `UI_PINNED_USER_ROWS_IDE_BYTES` (constant), lines 6095-6095, exports `UI_PINNED_USER_ROWS_IDE_BYTES`
- order 506: `UI_COMPACT_RESUME_ARCHIVED_MARKER` (constant), lines 6096-6097, exports `UI_COMPACT_RESUME_ARCHIVED_MARKER`
- order 507: `GOAL_OBJECTIVE_MAX_CHARS` (constant), lines 6098-6101, exports `GOAL_OBJECTIVE_MAX_CHARS`
- order 508: `GOAL_DEFAULT_MAX_TURNS` (constant), lines 6102-6104, exports `GOAL_DEFAULT_MAX_TURNS`
- order 509: `GOAL_MAX_TURNS_LIMIT` (constant), lines 6105-6105, exports `GOAL_MAX_TURNS_LIMIT`
- order 510: `GOAL_TOKEN_BUDGET_LIMIT` (constant), lines 6106-6106, exports `GOAL_TOKEN_BUDGET_LIMIT`
- order 511: `GOAL_TIME_BUDGET_LIMIT_SECONDS` (constant), lines 6107-6107, exports `GOAL_TIME_BUDGET_LIMIT_SECONDS`
- order 512: `GOAL_PREFERENCE_KEYS` (constant), lines 6108-6108, exports `GOAL_PREFERENCE_KEYS`
- order 513: `GOAL_PROPOSAL_ACCEPT` (constant), lines 6109-6110, exports `GOAL_PROPOSAL_ACCEPT`
- order 514: `GOAL_PROPOSAL_DECLINE` (constant), lines 6111-6111, exports `GOAL_PROPOSAL_DECLINE`
- order 515: `GOAL_PROPOSAL_LABELS` (constant), lines 6112-6117, exports `GOAL_PROPOSAL_LABELS`
- order 516: `GOAL_STATUSES` (constant), lines 6118-6118, exports `GOAL_STATUSES`
- order 517: `GOAL_TERMINAL_STATUSES` (constant), lines 6119-6119, exports `GOAL_TERMINAL_STATUSES`
- order 518: `GOAL_EVALUATOR_TIMEOUT_SECONDS` (constant), lines 6120-6120, exports `GOAL_EVALUATOR_TIMEOUT_SECONDS`
- order 519: `GOAL_EVALUATOR_MAX_TOKENS` (constant), lines 6121-6121, exports `GOAL_EVALUATOR_MAX_TOKENS`
- order 520: `GOAL_EVALUATOR_ATTEMPTS` (constant), lines 6122-6122, exports `GOAL_EVALUATOR_ATTEMPTS`
- order 521: `GOAL_EVIDENCE_MAX_CHARS` (constant), lines 6123-6123, exports `GOAL_EVIDENCE_MAX_CHARS`
- order 522: `GOAL_VERDICT_HISTORY_MAX` (constant), lines 6124-6124, exports `GOAL_VERDICT_HISTORY_MAX`
- order 523: `GOAL_NO_PROGRESS_PAUSE_TURNS` (constant), lines 6125-6127, exports `GOAL_NO_PROGRESS_PAUSE_TURNS`
- order 524: `GOAL_ERROR_PAUSE_TURNS` (constant), lines 6128-6128, exports `GOAL_ERROR_PAUSE_TURNS`
- order 525: `GOAL_EVALUATION_FAILURE_PAUSE` (constant), lines 6129-6129, exports `GOAL_EVALUATION_FAILURE_PAUSE`
- order 526: `GOAL_CONTINUATION_TAG` (constant), lines 6130-6130, exports `GOAL_CONTINUATION_TAG`
- order 527: `MANAGER_INSTRUCTION_MAX_CHARS` (constant), lines 6131-6135, exports `MANAGER_INSTRUCTION_MAX_CHARS`
- order 528: `MANAGER_MOMENTUM_MAX_SKIPS` (constant), lines 6136-6141, exports `MANAGER_MOMENTUM_MAX_SKIPS`
- order 529: `MODEL_OUTPUT_RETRY_TIMES` (constant), lines 6142-6146, exports `MODEL_OUTPUT_RETRY_TIMES`
- order 530: `ARBITER_TRIGGER_MIN_CONTENT_CHARS` (constant), lines 6147-6147, exports `ARBITER_TRIGGER_MIN_CONTENT_CHARS`
- order 531: `ARBITER_VALID_PLANNING_STREAK_LIMIT` (constant), lines 6148-6148, exports `ARBITER_VALID_PLANNING_STREAK_LIMIT`
- order 532: `ARBITER_DEFAULT_TIMEOUT_SECONDS` (constant), lines 6149-6149, exports `ARBITER_DEFAULT_TIMEOUT_SECONDS`
- order 533: `ARBITER_DEFAULT_MAX_TOKENS` (constant), lines 6150-6150, exports `ARBITER_DEFAULT_MAX_TOKENS`
- order 534: `ARBITER_DEFAULT_TEMPERATURE` (constant), lines 6151-6151, exports `ARBITER_DEFAULT_TEMPERATURE`
- order 535: `LIVE_INPUT_DELAY_WRITE_ROUNDS` (constant), lines 6152-6152, exports `LIVE_INPUT_DELAY_WRITE_ROUNDS`
- order 536: `LIVE_INPUT_DELAY_TOOL_ROUNDS` (constant), lines 6153-6153, exports `LIVE_INPUT_DELAY_TOOL_ROUNDS`
- order 537: `LIVE_INPUT_DELAY_NORMAL_ROUNDS` (constant), lines 6154-6154, exports `LIVE_INPUT_DELAY_NORMAL_ROUNDS`
- order 538: `LIVE_INPUT_MAX_INJECTIONS` (constant), lines 6155-6155, exports `LIVE_INPUT_MAX_INJECTIONS`
- order 539: `LIVE_INPUT_REINJECT_INTERVAL` (constant), lines 6156-6156, exports `LIVE_INPUT_REINJECT_INTERVAL`
- order 540: `LIVE_INPUT_WEIGHT_BASE_DELAYED` (constant), lines 6157-6157, exports `LIVE_INPUT_WEIGHT_BASE_DELAYED`
- order 541: `LIVE_INPUT_WEIGHT_BASE_NORMAL` (constant), lines 6158-6158, exports `LIVE_INPUT_WEIGHT_BASE_NORMAL`
- order 542: `LIVE_INPUT_WEIGHT_STEP_DELAYED` (constant), lines 6159-6159, exports `LIVE_INPUT_WEIGHT_STEP_DELAYED`
- order 543: `LIVE_INPUT_WEIGHT_STEP_NORMAL` (constant), lines 6160-6160, exports `LIVE_INPUT_WEIGHT_STEP_NORMAL`
- order 545: `BENIGN_SOCKET_DEBUG_LOG_ENABLED` (constant), lines 6167-6173, exports `BENIGN_SOCKET_DEBUG_LOG_ENABLED`
- order 546: `BENIGN_SOCKET_LOG_INTERVAL_SECONDS` (constant), lines 6174-6174, exports `BENIGN_SOCKET_LOG_INTERVAL_SECONDS`
- order 547: `FINAL_SUMMARY_MIN_CHARS` (constant), lines 6175-6175, exports `FINAL_SUMMARY_MIN_CHARS`
- order 548: `FINAL_SUMMARY_STRICT_MIN_CHARS` (constant), lines 6176-6176, exports `FINAL_SUMMARY_STRICT_MIN_CHARS`
- order 549: `RUNTIME_CONTROL_HINT_PREFIXES` (constant), lines 6177-6199, exports `RUNTIME_CONTROL_HINT_PREFIXES`
- order 550: `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES` (constant), lines 6200-6229, exports `UI_HIDDEN_RUNTIME_CONTROL_PREFIXES`
- order 551: `UI_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6230-6253, exports `UI_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 552: `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS` (constant), lines 6254-6258, exports `UI_LEGACY_PROJECTED_RUNTIME_CONTROL_TAGS`
- order 553: `RETRY_RUNTIME_HINT_PREFIXES` (constant), lines 6259-6273, exports `RETRY_RUNTIME_HINT_PREFIXES`
- order 554: `EXECUTION_MODE_SINGLE` (constant), lines 6274-6274, exports `EXECUTION_MODE_SINGLE`
- order 555: `EXECUTION_MODE_SEQUENTIAL` (constant), lines 6275-6275, exports `EXECUTION_MODE_SEQUENTIAL`
- order 556: `EXECUTION_MODE_SYNC` (constant), lines 6276-6276, exports `EXECUTION_MODE_SYNC`
- order 557: `EXECUTION_MODE_CHOICES` (constant), lines 6277-6281, exports `EXECUTION_MODE_CHOICES`
- order 558: `AGENT_ROLES` (constant), lines 6282-6282, exports `AGENT_ROLES`
- order 559: `AGENT_BUBBLE_ROLES` (constant), lines 6283-6283, exports `AGENT_BUBBLE_ROLES`
- order 560: `AGENT_ROLE_LABELS` (constant), lines 6284-6290, exports `AGENT_ROLE_LABELS`
- order 561: `AGENT_ROLE_BUBBLE_COLORS` (constant), lines 6291-6297, exports `AGENT_ROLE_BUBBLE_COLORS`
- order 562: `BLACKBOARD_STATUSES` (constant), lines 6298-6308, exports `BLACKBOARD_STATUSES`
- order 563: `TASK_COMPLEXITY_LEVELS` (constant), lines 6309-6309, exports `TASK_COMPLEXITY_LEVELS`
- order 564: `TASK_COMPLEXITY_RANKS` (constant), lines 6310-6315, exports `TASK_COMPLEXITY_RANKS`
- order 565: `TASK_PROFILE_TYPES` (constant), lines 6316-6322, exports `TASK_PROFILE_TYPES`
- order 566: `TASK_LEVEL_CHOICES` (constant), lines 6323-6323, exports `TASK_LEVEL_CHOICES`
- order 567: `TASK_SCALE_PREFERENCES` (constant), lines 6324-6324, exports `TASK_SCALE_PREFERENCES`
- order 568: `SEMANTIC_CONFIDENCE_CHOICES` (constant), lines 6325-6325, exports `SEMANTIC_CONFIDENCE_CHOICES`
- order 569: `L2_TODO_POLICY_CHOICES` (constant), lines 6326-6330, exports `L2_TODO_POLICY_CHOICES`
- order 570: `DEFAULT_L2_TODO_POLICY` (constant), lines 6331-6331, exports `DEFAULT_L2_TODO_POLICY`
- order 571: `TASK_LEVEL_POLICIES` (constant), lines 6332-6385, exports `TASK_LEVEL_POLICIES`
- order 572: `MANAGER_ROUTE_TARGETS` (constant), lines 6386-6386, exports `MANAGER_ROUTE_TARGETS`
- order 573: `BLACKBOARD_MAX_LOG_ENTRIES` (constant), lines 6387-6387, exports `BLACKBOARD_MAX_LOG_ENTRIES`
- order 574: `BLACKBOARD_MAX_TEXT` (constant), lines 6388-6388, exports `BLACKBOARD_MAX_TEXT`
- order 575: `BLACKBOARD_MEMORY_SHORT_MAX` (constant), lines 6389-6389, exports `BLACKBOARD_MEMORY_SHORT_MAX`
- order 576: `BLACKBOARD_MEMORY_MID_MAX_STEPS` (constant), lines 6390-6390, exports `BLACKBOARD_MEMORY_MID_MAX_STEPS`
- order 577: `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP` (constant), lines 6391-6391, exports `BLACKBOARD_MEMORY_MID_ITEMS_PER_STEP`
- order 578: `BLACKBOARD_MEMORY_LONG_MAX` (constant), lines 6392-6392, exports `BLACKBOARD_MEMORY_LONG_MAX`
- order 579: `BLACKBOARD_MEMORY_INDEX_MAX` (constant), lines 6393-6393, exports `BLACKBOARD_MEMORY_INDEX_MAX`
- order 580: `SKILL_REFRESH_MIN_INTERVAL_SECONDS` (constant), lines 6394-6394, exports `SKILL_REFRESH_MIN_INTERVAL_SECONDS`
- order 585: `SKILL_RECALL_CACHE_TTL_SECONDS` (constant), lines 6405-6405, exports `SKILL_RECALL_CACHE_TTL_SECONDS`
- order 586: `SKILL_RECALL_CACHE_MAX_ENTRIES` (constant), lines 6406-6406, exports `SKILL_RECALL_CACHE_MAX_ENTRIES`
- order 587: `SKILL_RECALL_GENERIC_TOKENS` (constant), lines 6407-6413, exports `SKILL_RECALL_GENERIC_TOKENS`
- order 589: `SKILL_CATALOG_FULL_REFRESH_SECONDS` (constant), lines 6435-6438, exports `SKILL_CATALOG_FULL_REFRESH_SECONDS`
- order 590: `SKILL_PROMPT_MAX_ITEMS` (constant), lines 6439-6439, exports `SKILL_PROMPT_MAX_ITEMS`
- order 591: `SKILL_PROMPT_MAX_CHARS` (constant), lines 6440-6440, exports `SKILL_PROMPT_MAX_CHARS`
- order 592: `SKILL_RUNTIME_CACHE_MAX_ENTRIES` (constant), lines 6441-6441, exports `SKILL_RUNTIME_CACHE_MAX_ENTRIES`
- order 593: `SKILL_RUNTIME_CACHE_MAX_BYTES` (constant), lines 6442-6442, exports `SKILL_RUNTIME_CACHE_MAX_BYTES`
- order 594: `SKILL_AUTOLOAD_SCORE_THRESHOLD` (constant), lines 6443-6446, exports `SKILL_AUTOLOAD_SCORE_THRESHOLD`
- order 595: `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6447-6447, exports `SKILL_AUTOLOAD_CONFIDENCE_THRESHOLD`
- order 596: `SKILL_RUNTIME_EVALUATION_TTL_SECONDS` (constant), lines 6448-6448, exports `SKILL_RUNTIME_EVALUATION_TTL_SECONDS`
- order 597: `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS` (constant), lines 6449-6449, exports `SKILL_RUNTIME_EVALUATION_TIMEOUT_SECONDS`
- order 598: `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS` (constant), lines 6450-6455, exports `ACCEPTANCE_VERIFY_TIMEOUT_SECONDS`
- order 599: `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD` (constant), lines 6456-6456, exports `SKILL_RUNTIME_UNLOAD_CONFIDENCE_THRESHOLD`
- order 600: `SKILL_RUNTIME_KEY_TOOL_INTERVAL` (constant), lines 6457-6457, exports `SKILL_RUNTIME_KEY_TOOL_INTERVAL`
- order 601: `SKILL_RUNTIME_EVENTS_MAX` (constant), lines 6458-6458, exports `SKILL_RUNTIME_EVENTS_MAX`
- order 602: `SKILL_METADATA_CAPSULE_MAX_CHARS` (constant), lines 6459-6459, exports `SKILL_METADATA_CAPSULE_MAX_CHARS`
- order 603: `SKILL_DEPENDENCY_MAX_DEPTH` (constant), lines 6460-6460, exports `SKILL_DEPENDENCY_MAX_DEPTH`
- order 604: `AUTO_SKILLS_ROOT_CANDIDATES` (constant), lines 6461-6461, exports `AUTO_SKILLS_ROOT_CANDIDATES`
- order 605: `SKILL_DEFAULT_ATTACHMENT_GLOBS` (constant), lines 6462-6492, exports `SKILL_DEFAULT_ATTACHMENT_GLOBS`
- order 606: `SKILL_INLINE_ATTACHMENT_MAX_FILES` (constant), lines 6493-6493, exports `SKILL_INLINE_ATTACHMENT_MAX_FILES`
- order 607: `SKILL_INLINE_ATTACHMENT_MAX_CHARS` (constant), lines 6494-6494, exports `SKILL_INLINE_ATTACHMENT_MAX_CHARS`
- order 608: `SKILL_RESOURCE_MANIFEST_MAX_ITEMS` (constant), lines 6495-6495, exports `SKILL_RESOURCE_MANIFEST_MAX_ITEMS`
- order 609: `SKILL_BODY_COMPACT_THRESHOLD_CHARS` (constant), lines 6496-6496, exports `SKILL_BODY_COMPACT_THRESHOLD_CHARS`
- order 610: `SKILL_BODY_PREVIEW_CHARS` (constant), lines 6497-6497, exports `SKILL_BODY_PREVIEW_CHARS`
- order 611: `SKILLS_VIRTUAL_PREFIX` (constant), lines 6498-6498, exports `SKILLS_VIRTUAL_PREFIX`
- order 612: `SKILLS_EXTERNAL_MOUNT` (constant), lines 6499-6499, exports `SKILLS_EXTERNAL_MOUNT`
- order 613: `PLAN_MODE_ENABLED_LEVELS` (constant), lines 6500-6500, exports `PLAN_MODE_ENABLED_LEVELS`
- order 614: `PLAN_MODE_FORCED_LEVELS` (constant), lines 6501-6501, exports `PLAN_MODE_FORCED_LEVELS`
- order 615: `PLAN_MODE_USER_CHOICES` (constant), lines 6502-6502, exports `PLAN_MODE_USER_CHOICES`
- order 616: `TASK_PHASES` (constant), lines 6503-6504, exports `TASK_PHASES`
- order 617: `TASK_PHASE_ROUTING` (constant), lines 6505-6512, exports `TASK_PHASE_ROUTING`
- order 618: `COMPLEXITY_KEYWORDS` (constant), lines 6513-6519, exports `COMPLEXITY_KEYWORDS`
- order 619: `USER_COMPLEXITY_SIMPLE_TOKENS` (constant), lines 6520-6524, exports `USER_COMPLEXITY_SIMPLE_TOKENS`
- order 620: `USER_COMPLEXITY_MODERATE_TOKENS` (constant), lines 6525-6529, exports `USER_COMPLEXITY_MODERATE_TOKENS`
- order 621: `USER_COMPLEXITY_COMPLEX_TOKENS` (constant), lines 6530-6534, exports `USER_COMPLEXITY_COMPLEX_TOKENS`
- order 622: `USER_COMPLEXITY_EXPERT_TOKENS` (constant), lines 6535-6539, exports `USER_COMPLEXITY_EXPERT_TOKENS`
- order 623: `PLAN_MODE_EXPLORER_MAX_ROUNDS` (constant), lines 6540-6543, exports `PLAN_MODE_EXPLORER_MAX_ROUNDS`
- order 624: `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS` (constant), lines 6544-6544, exports `PLAN_MODE_EXPLORER_PRODUCTIVE_ROUNDS`
- order 625: `PLAN_MODE_EXPLORER_STALE_ROUNDS` (constant), lines 6545-6545, exports `PLAN_MODE_EXPLORER_STALE_ROUNDS`
- order 626: `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS` (constant), lines 6546-6546, exports `PLAN_MODE_SYNTHESIS_MAX_ATTEMPTS`
- order 627: `REVIEWER_DEBUG_MODE_MAX_ROUNDS` (constant), lines 6547-6548, exports `REVIEWER_DEBUG_MODE_MAX_ROUNDS`
- order 628: `REVIEWER_DEBUG_TOOL_ALLOWLIST` (constant), lines 6549-6554, exports `REVIEWER_DEBUG_TOOL_ALLOWLIST`
- order 629: `EXPLORER_STALL_THRESHOLD` (constant), lines 6555-6555, exports `EXPLORER_STALL_THRESHOLD`
- order 630: `DEVELOPER_EDIT_STALL_THRESHOLD` (constant), lines 6556-6556, exports `DEVELOPER_EDIT_STALL_THRESHOLD`
- order 631: `ACCEPTANCE_GATE_STALL_THRESHOLD` (constant), lines 6557-6560, exports `ACCEPTANCE_GATE_STALL_THRESHOLD`
- order 632: `ACCEPTANCE_GATE_HARD_CEILING` (constant), lines 6561-6564, exports `ACCEPTANCE_GATE_HARD_CEILING`
- order 633: `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING` (constant), lines 6565-6565, exports `ACCEPTANCE_GATE_TOTAL_ROUND_CEILING`
- order 634: `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS` (constant), lines 6566-6566, exports `PLAN_MODE_MANAGER_SYNTHESIS_MAX_TOKENS`
- order 635: `PLAN_MODE_MAX_OPTIONS` (constant), lines 6567-6567, exports `PLAN_MODE_MAX_OPTIONS`
- order 636: `PLAN_FILE_RELATIVE_PATH` (constant), lines 6568-6568, exports `PLAN_FILE_RELATIVE_PATH`
- order 637: `PLAN_BUBBLE_MAX_CHARS` (constant), lines 6569-6569, exports `PLAN_BUBBLE_MAX_CHARS`
- order 638: `PLAN_NOTICE_BODY_MAX_CHARS` (constant), lines 6570-6570, exports `PLAN_NOTICE_BODY_MAX_CHARS`
- order 639: `PLAN_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6571-6571, exports `PLAN_MESSAGE_EVENT_MAX_CHARS`
- order 640: `PLAN_STEP_FULL_CONTENT_MAX_CHARS` (constant), lines 6572-6572, exports `PLAN_STEP_FULL_CONTENT_MAX_CHARS`
- order 641: `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST` (constant), lines 6573-6580, exports `PLAN_MODE_RESEARCH_TOOL_ALLOWLIST`
- order 642: `FAILURE_LEDGER_MAX_FIXES` (constant), lines 6581-6581, exports `FAILURE_LEDGER_MAX_FIXES`
- order 643: `FAILURE_LEDGER_MAX_COMPILE_ERRORS` (constant), lines 6582-6582, exports `FAILURE_LEDGER_MAX_COMPILE_ERRORS`
- order 644: `FAILURE_LEDGER_MAX_DELEGATIONS` (constant), lines 6583-6583, exports `FAILURE_LEDGER_MAX_DELEGATIONS`
- order 645: `FAILURE_LEDGER_MAX_STALLS` (constant), lines 6584-6584, exports `FAILURE_LEDGER_MAX_STALLS`
- order 646: `FAILURE_LEDGER_MAX_TOOL_FPS` (constant), lines 6585-6585, exports `FAILURE_LEDGER_MAX_TOOL_FPS`
- order 647: `FAILURE_LEDGER_MAX_ERRORS` (constant), lines 6586-6586, exports `FAILURE_LEDGER_MAX_ERRORS`
- order 648: `ERROR_CATEGORY_DEFS` (constant), lines 6587-6626, exports `ERROR_CATEGORY_DEFS`
- order 649: `CHECKPOINT_MAX_COUNT` (constant), lines 6627-6627, exports `CHECKPOINT_MAX_COUNT`
- order 650: `CHECKPOINT_INTERVAL_ROUNDS` (constant), lines 6628-6628, exports `CHECKPOINT_INTERVAL_ROUNDS`
- order 651: `PERSISTED_ROUTES_MAX` (constant), lines 6629-6629, exports `PERSISTED_ROUTES_MAX`
- order 652: `HTML_FRONTEND_REQUEST_KEYWORDS` (constant), lines 6630-6669, exports `HTML_FRONTEND_REQUEST_KEYWORDS`
- order 653: `DEEP_RESEARCH_REQUEST_KEYWORDS` (constant), lines 6670-6692, exports `DEEP_RESEARCH_REQUEST_KEYWORDS`
- order 654: `DEEP_RESEARCH_RETRIEVAL_KEYWORDS` (constant), lines 6693-6712, exports `DEEP_RESEARCH_RETRIEVAL_KEYWORDS`
- order 655: `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS` (constant), lines 6713-6730, exports `DEEP_RESEARCH_TEXT_ONLY_HINT_KEYWORDS`
- order 656: `DANGEROUS_PATTERNS` (constant), lines 6731-6732, exports `DANGEROUS_PATTERNS`
- order 657: `VALID_MSG_TYPES` (constant), lines 6733-6739, exports `VALID_MSG_TYPES`
- order 658: `SUPPORTED_UI_LANGUAGES` (constant), lines 6740-6746, exports `SUPPORTED_UI_LANGUAGES`
- order 659: `UI_LANGUAGE_LABELS` (constant), lines 6747-6747, exports `UI_LANGUAGE_LABELS`
- order 660: `DEFAULT_UI_LANGUAGE` (constant), lines 6748-6750, exports `DEFAULT_UI_LANGUAGE`
- order 661: `LEGACY_DEFAULT_UI_LANGUAGE` (constant), lines 6751-6751, exports `LEGACY_DEFAULT_UI_LANGUAGE`
- order 662: `UI_LANGUAGE_AUTO` (constant), lines 6752-6752, exports `UI_LANGUAGE_AUTO`
- order 663: `SYSTEM_LANGUAGE_FILENAME` (constant), lines 6753-6753, exports `SYSTEM_LANGUAGE_FILENAME`
- order 664: `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED` (constant), lines 6754-6756, exports `PUBLIC_TOOL_PROGRESS_SUMMARY_ENABLED`
- order 665: `AGENT_LANGUAGE_PREFERENCES` (constant), lines 6757-6798, exports `AGENT_LANGUAGE_PREFERENCES`
- order 666: `UI_STYLE_CHOICES` (constant), lines 6799-6799, exports `UI_STYLE_CHOICES`
- order 667: `UI_STYLE_LABELS` (constant), lines 6800-6800, exports `UI_STYLE_LABELS`
- order 668: `DEFAULT_UI_STYLE` (constant), lines 6801-6801, exports `DEFAULT_UI_STYLE`
- order 669: `DEFAULT_WEB_UI_DIR` (constant), lines 6802-6802, exports `DEFAULT_WEB_UI_DIR`
- order 670: `DEFAULT_WEB_UI_CONFIG` (constant), lines 6803-6803, exports `DEFAULT_WEB_UI_CONFIG`
- order 671: `WEB_UI_REQUIRED_FILES` (constant), lines 6804-6811, exports `WEB_UI_REQUIRED_FILES`
- order 672: `WEB_UI_IDE_FILES` (constant), lines 6812-6814, exports `WEB_UI_IDE_FILES`
- order 673: `WEB_UI_OPTIONAL_FILES` (constant), lines 6815-6815, exports `WEB_UI_OPTIONAL_FILES`
- order 674: `WEB_UI_SHELL_VERSION` (constant), lines 6816-6816, exports `WEB_UI_SHELL_VERSION`
- order 675: `WEB_UI_EXPORT_FORMAT_VERSION` (constant), lines 6817-6817, exports `WEB_UI_EXPORT_FORMAT_VERSION`
- order 676: `WEB_UI_EXPORT_MANIFEST` (constant), lines 6818-6818, exports `WEB_UI_EXPORT_MANIFEST`
- order 677: `WEB_UI_EXPORT_BACKUP_DIR` (constant), lines 6819-6819, exports `WEB_UI_EXPORT_BACKUP_DIR`
- order 678: `WEB_UI_APPLICATION_CONTRACT_VERSION` (constant), lines 6820-6820, exports `WEB_UI_APPLICATION_CONTRACT_VERSION`
- order 679: `WEB_UI_APPLICATION_FEATURE_MARKERS` (constant), lines 6821-6840, exports `WEB_UI_APPLICATION_FEATURE_MARKERS`
- order 680: `IMAGE_EXTS` (constant), lines 6841-6855, exports `IMAGE_EXTS`
- order 681: `IMAGE_FORMATS_NEED_CONVERSION` (constant), lines 6856-6856, exports `IMAGE_FORMATS_NEED_CONVERSION`
- order 682: `IMAGE_SAFE_FORMATS` (constant), lines 6857-6857, exports `IMAGE_SAFE_FORMATS`
- order 683: `AUDIO_EXTS` (constant), lines 6858-6868, exports `AUDIO_EXTS`
- order 684: `VIDEO_EXTS` (constant), lines 6869-6879, exports `VIDEO_EXTS`
- order 685: `CODE_PREVIEW_STAGE_MAX_BYTES` (constant), lines 6880-6880, exports `CODE_PREVIEW_STAGE_MAX_BYTES`
- order 686: `CODE_PREVIEW_STAGE_MAX_ROWS` (constant), lines 6881-6881, exports `CODE_PREVIEW_STAGE_MAX_ROWS`
- order 687: `CODE_PREVIEW_STAGE_MAX_PER_FILE` (constant), lines 6882-6882, exports `CODE_PREVIEW_STAGE_MAX_PER_FILE`
- order 688: `CODE_PREVIEW_STAGE_MAX_TOTAL` (constant), lines 6883-6883, exports `CODE_PREVIEW_STAGE_MAX_TOTAL`
- order 689: `CODE_PREVIEW_DIFF_CONTEXT_LINES` (constant), lines 6884-6884, exports `CODE_PREVIEW_DIFF_CONTEXT_LINES`
- order 690: `CODE_PREVIEW_DIFF_MERGE_GAP` (constant), lines 6885-6885, exports `CODE_PREVIEW_DIFF_MERGE_GAP`
- order 691: `PREVIEW_DOWNLOAD_MAX_FILES` (constant), lines 6886-6886, exports `PREVIEW_DOWNLOAD_MAX_FILES`
- order 692: `PREVIEW_DOWNLOAD_MAX_BYTES` (constant), lines 6887-6887, exports `PREVIEW_DOWNLOAD_MAX_BYTES`
- order 693: `FILES_TREE_DEFAULT_MAX_NODES` (constant), lines 6888-6888, exports `FILES_TREE_DEFAULT_MAX_NODES`
- order 694: `FILES_TREE_DEFAULT_MAX_DEPTH` (constant), lines 6889-6889, exports `FILES_TREE_DEFAULT_MAX_DEPTH`
- order 695: `FILES_TREE_SKIP_DIRS` (constant), lines 6890-6898, exports `FILES_TREE_SKIP_DIRS`
- order 696: `FILES_TREE_SKIP_REL_DIRS` (constant), lines 6899-6901, exports `FILES_TREE_SKIP_REL_DIRS`
- order 697: `IDE_FILE_MAX_BYTES` (constant), lines 6902-6902, exports `IDE_FILE_MAX_BYTES`
- order 698: `IDE_UPLOAD_MAX_BYTES` (constant), lines 6903-6903, exports `IDE_UPLOAD_MAX_BYTES`
- order 699: `IDE_UPLOAD_TOTAL_MAX_BYTES` (constant), lines 6904-6904, exports `IDE_UPLOAD_TOTAL_MAX_BYTES`
- order 700: `IDE_UPLOAD_MAX_ITEMS` (constant), lines 6905-6905, exports `IDE_UPLOAD_MAX_ITEMS`
- order 701: `IDE_UPLOAD_CHUNK_MAX_BYTES` (constant), lines 6906-6906, exports `IDE_UPLOAD_CHUNK_MAX_BYTES`
- order 702: `IDE_UPLOAD_STREAM_MAX_BYTES` (constant), lines 6907-6907, exports `IDE_UPLOAD_STREAM_MAX_BYTES`
- order 703: `IDE_TEXT_PREVIEW_MAX_BYTES` (constant), lines 6908-6908, exports `IDE_TEXT_PREVIEW_MAX_BYTES`
- order 704: `IDE_MARKDOWN_PREVIEW_MAX_LINES` (constant), lines 6909-6909, exports `IDE_MARKDOWN_PREVIEW_MAX_LINES`
- order 705: `IDE_IMAGE_PREVIEW_MAX_EDGE` (constant), lines 6910-6910, exports `IDE_IMAGE_PREVIEW_MAX_EDGE`
- order 706: `IDE_IMAGE_PREVIEW_MAX_PIXELS` (constant), lines 6911-6911, exports `IDE_IMAGE_PREVIEW_MAX_PIXELS`
- order 707: `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS` (constant), lines 6912-6912, exports `IDE_IMAGE_PREVIEW_SOURCE_MAX_PIXELS`
- order 708: `IDE_VECTOR_PREVIEW_MAX_BYTES` (constant), lines 6913-6913, exports `IDE_VECTOR_PREVIEW_MAX_BYTES`
- order 709: `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES` (constant), lines 6914-6914, exports `IDE_TABLE_PREVIEW_SOURCE_MAX_BYTES`
- order 710: `IDE_TABLE_PREVIEW_CELL_MAX_CHARS` (constant), lines 6915-6915, exports `IDE_TABLE_PREVIEW_CELL_MAX_CHARS`
- order 711: `IDE_TABLE_PREVIEW_TOTAL_CHARS` (constant), lines 6916-6916, exports `IDE_TABLE_PREVIEW_TOTAL_CHARS`
- order 712: `IDE_OFFICE_PREVIEW_MAX_ENTRIES` (constant), lines 6917-6917, exports `IDE_OFFICE_PREVIEW_MAX_ENTRIES`
- order 713: `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES` (constant), lines 6918-6918, exports `IDE_OFFICE_PREVIEW_MAX_EXPANDED_BYTES`
- order 714: `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES` (constant), lines 6919-6919, exports `IDE_OFFICE_PREVIEW_MAX_ENTRY_BYTES`
- order 715: `IDE_COMMAND_TIMEOUT_DEFAULT` (constant), lines 6920-6920, exports `IDE_COMMAND_TIMEOUT_DEFAULT`
- order 716: `IDE_TREE_DEFAULT_MAX_NODES` (constant), lines 6921-6921, exports `IDE_TREE_DEFAULT_MAX_NODES`
- order 717: `IDE_TREE_MAX_NODES` (constant), lines 6922-6922, exports `IDE_TREE_MAX_NODES`
- order 718: `IDE_SEARCH_MAX_RESULTS` (constant), lines 6923-6923, exports `IDE_SEARCH_MAX_RESULTS`
- order 719: `IDE_SEARCH_MAX_FILE_BYTES` (constant), lines 6924-6924, exports `IDE_SEARCH_MAX_FILE_BYTES`
- order 720: `IDE_TERMINAL_SCROLLBACK_BYTES` (constant), lines 6925-6925, exports `IDE_TERMINAL_SCROLLBACK_BYTES`
- order 721: `IDE_TERMINAL_IDLE_SECONDS` (constant), lines 6926-6926, exports `IDE_TERMINAL_IDLE_SECONDS`
- order 722: `IDE_DEBUG_ADAPTER_START_ATTEMPTS` (constant), lines 6927-6927, exports `IDE_DEBUG_ADAPTER_START_ATTEMPTS`
- order 723: `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS` (constant), lines 6928-6928, exports `IDE_DEBUG_ADAPTER_START_TIMEOUT_SECONDS`
- order 724: `IDE_VSIX_MAX_BYTES` (constant), lines 6929-6929, exports `IDE_VSIX_MAX_BYTES`
- order 725: `IDE_VSIX_MAX_EXPANDED_BYTES` (constant), lines 6930-6930, exports `IDE_VSIX_MAX_EXPANDED_BYTES`
- order 726: `IDE_VSIX_MAX_FILES` (constant), lines 6931-6931, exports `IDE_VSIX_MAX_FILES`
- order 727: `IDE_VSIX_MAX_FILE_BYTES` (constant), lines 6932-6932, exports `IDE_VSIX_MAX_FILE_BYTES`
- order 728: `IDE_TREE_SKIP_DIRS` (constant), lines 6933-6941, exports `IDE_TREE_SKIP_DIRS`
- order 729: `RENDER_FRAME_MAX_B64_CHARS` (constant), lines 6942-6942, exports `RENDER_FRAME_MAX_B64_CHARS`
- order 730: `RENDER_FRAME_MAX_POINTS` (constant), lines 6943-6943, exports `RENDER_FRAME_MAX_POINTS`
- order 731: `RENDER_FRAME_MAX_LINES` (constant), lines 6944-6944, exports `RENDER_FRAME_MAX_LINES`
- order 732: `RENDER_FRAME_MAX_LINE_POINTS` (constant), lines 6945-6945, exports `RENDER_FRAME_MAX_LINE_POINTS`
- order 733: `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS` (constant), lines 6946-6946, exports `RENDER_FRAME_ACTIVITY_INTERVAL_SECONDS`
- order 734: `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD` (constant), lines 6947-6947, exports `RAW_TOOLCALL_TEXT_FILTER_THRESHOLD`
- order 735: `ASSISTANT_TEXT_PERSIST_MAX_CHARS` (constant), lines 6948-6948, exports `ASSISTANT_TEXT_PERSIST_MAX_CHARS`
- order 736: `ASSISTANT_MESSAGE_EVENT_MAX_CHARS` (constant), lines 6949-6949, exports `ASSISTANT_MESSAGE_EVENT_MAX_CHARS`
- order 737: `CODE_PREVIEW_EXTS` (constant), lines 6950-7077, exports `CODE_PREVIEW_EXTS`
- order 738: `CODE_PREVIEW_FILENAMES` (constant), lines 7078-7129, exports `CODE_PREVIEW_FILENAMES`
- order 739: `MEDIA_CAPABILITY_KEYS` (constant), lines 7130-7137, exports `MEDIA_CAPABILITY_KEYS`
- order 743: `OFFLINE_JS_LIB_CATALOG` (constant), lines 7190-7516, exports `OFFLINE_JS_LIB_CATALOG`
- order 744: `OFFLINE_JS_ASSET_LOCK` (constant), lines 7517-7517, exports `OFFLINE_JS_ASSET_LOCK`
- order 745: `OFFLINE_JS_LIB_INDEX_FILE` (constant), lines 7518-7518, exports `OFFLINE_JS_LIB_INDEX_FILE`
- order 746: `OFFLINE_JS_LIB_README_FILE` (constant), lines 7519-7519, exports `OFFLINE_JS_LIB_README_FILE`
- order 764: `BACKEND_I18N` (constant), lines 7839-7910, exports `BACKEND_I18N`
- order 765: `_call_backend_i18n_en_update_7912` (expression), lines 7911-8012, exports —
- order 766: `_call_backend_i18n_zh_cn_update_8013` (expression), lines 8013-8113, exports —
- order 767: `_call_backend_i18n_zh_tw_update_8114` (expression), lines 8114-8214, exports —
- order 768: `_call_backend_i18n_ja_update_8215` (expression), lines 8215-8315, exports —
- order 1028: `MODEL_RUNTIME_SETTING_KEYS` (constant), lines 15590-15595, exports `MODEL_RUNTIME_SETTING_KEYS`
- order 1049: `LIQUID_KERNEL_STARTUP_POLICIES` (constant), lines 17299-17301, exports `LIQUID_KERNEL_STARTUP_POLICIES`
- order 1050: `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME` (constant), lines 17302-17302, exports `LIQUID_KERNEL_BOOTSTRAP_STATE_FILENAME`
- order 1082: `TABULAR_PREVIEW_EXTS` (constant), lines 19270-19272, exports `TABULAR_PREVIEW_EXTS`
- order 1083: `EXCEL_PREVIEW_EXTS` (constant), lines 19273-19273, exports `EXCEL_PREVIEW_EXTS`
- order 1084: `PRESENTATION_PREVIEW_EXTS` (constant), lines 19274-19274, exports `PRESENTATION_PREVIEW_EXTS`
- order 1085: `DOCUMENT_PREVIEW_EXTS` (constant), lines 19275-19275, exports `DOCUMENT_PREVIEW_EXTS`
- order 1166: `SESSION_LLM_PRIORITY_RANKS` (constant), lines 28796-28800, exports `SESSION_LLM_PRIORITY_RANKS`
- order 1172: `TODO_REVISION_FALLBACK_MAX_ROWS` (constant), lines 28810-28812, exports `TODO_REVISION_FALLBACK_MAX_ROWS`
- order 1187: `BASH_OPERATION_CODES` (constant), lines 32194-32216, exports `BASH_OPERATION_CODES`
- order 1188: `BASH_OBSERVATION_OPERATION_CODES` (constant), lines 32217-32228, exports `BASH_OBSERVATION_OPERATION_CODES`
- order 1189: `BASH_OPERATION_ALIASES` (constant), lines 32229-32255, exports `BASH_OPERATION_ALIASES`
- order 1341: `STUDIO_DEVICE_COOKIE` (constant), lines 128392-128409, exports `STUDIO_DEVICE_COOKIE`
- order 1342: `STUDIO_SESSION_COOKIE` (constant), lines 128410-128410, exports `STUDIO_SESSION_COOKIE`
- order 1343: `STUDIO_DEVICE_TTL` (constant), lines 128411-128411, exports `STUDIO_DEVICE_TTL`
- order 1344: `STUDIO_SESSION_TTL` (constant), lines 128412-128412, exports `STUDIO_SESSION_TTL`
- order 1345: `STUDIO_MAX_FILE_BYTES` (constant), lines 128413-128413, exports `STUDIO_MAX_FILE_BYTES`
- order 1346: `STUDIO_MAX_PROJECT_BYTES` (constant), lines 128414-128414, exports `STUDIO_MAX_PROJECT_BYTES`
- order 1347: `STUDIO_MAX_FILES` (constant), lines 128415-128415, exports `STUDIO_MAX_FILES`
- order 1348: `STUDIO_MAX_JOB_SECONDS` (constant), lines 128416-128416, exports `STUDIO_MAX_JOB_SECONDS`
- order 1354: `STUDIO_INDEX_HTML` (constant), lines 130315-130317, exports `STUDIO_INDEX_HTML`
- order 1355: `STUDIO_INDEX_HTML` (constant), lines 130318-130318, exports `STUDIO_INDEX_HTML`
- order 1356: `STUDIO_CSS` (constant), lines 130319-130319, exports `STUDIO_CSS`
- order 1357: `STUDIO_JS` (constant), lines 130320-130320, exports `STUDIO_JS`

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
- order 858: `detect_repo_root` (function), lines 9965-9979, exports `detect_repo_root`
- order 859: `REPO_ROOT` (constant), lines 9980-9981, exports `REPO_ROOT`

### `config/settings.py`

- order 750: `normalize_ui_language` (function), lines 7601-7625, exports `normalize_ui_language`
- order 751: `ui_language_from_locale_tag` (function), lines 7626-7653, exports `ui_language_from_locale_tag`
- order 752: `_locale_tags_from_env` (function), lines 7654-7666, exports `_locale_tags_from_env`
- order 753: `_locale_tags_from_files` (function), lines 7667-7682, exports `_locale_tags_from_files`
- order 754: `_locale_tags_from_macos` (function), lines 7683-7693, exports `_locale_tags_from_macos`
- order 755: `_locale_tags_from_windows` (function), lines 7694-7709, exports `_locale_tags_from_windows`
- order 756: `_SYSTEM_UI_LANGUAGE_CACHE` (assignment), lines 7710-7712, exports `_SYSTEM_UI_LANGUAGE_CACHE`
- order 757: `detect_system_ui_language` (function), lines 7713-7739, exports `detect_system_ui_language`
- order 758: `normalize_ui_style` (function), lines 7740-7759, exports `normalize_ui_style`
- order 759: `supported_ui_languages_payload` (function), lines 7760-7763, exports `supported_ui_languages_payload`
- order 761: `agent_language_preference_payload` (function), lines 7776-7785, exports `agent_language_preference_payload`
- order 762: `normalize_execution_mode` (function), lines 7786-7807, exports `normalize_execution_mode`
- order 763: `model_language_instruction` (function), lines 7808-7838, exports `model_language_instruction`
- order 769: `backend_i18n_text` (function), lines 8316-8328, exports `backend_i18n_text`
- order 770: `backend_role_label` (function), lines 8329-8335, exports `backend_role_label`
- order 771: `_detect_os_shell_instruction` (function), lines 8336-8377, exports `_detect_os_shell_instruction`
- order 772: `resolve_web_ui_dir_path` (function), lines 8378-8386, exports `resolve_web_ui_dir_path`
- order 773: `resolve_optional_file_path` (function), lines 8387-8396, exports `resolve_optional_file_path`
- order 774: `resolve_skills_root_path` (function), lines 8397-8406, exports `resolve_skills_root_path`
- order 775: `_count_skill_markdown_files` (function), lines 8407-8420, exports `_count_skill_markdown_files`
- order 776: `select_preferred_skills_root` (function), lines 8421-8457, exports `select_preferred_skills_root`
- order 777: `load_web_ui_config_file` (function), lines 8458-8474, exports `load_web_ui_config_file`
- order 778: `extract_show_upload_list_setting` (function), lines 8475-8491, exports `extract_show_upload_list_setting`
- order 779: `extract_ui_style_setting` (function), lines 8492-8508, exports `extract_ui_style_setting`
- order 780: `extract_js_lib_download_setting` (function), lines 8509-8530, exports `extract_js_lib_download_setting`
- order 781: `extract_daily_session_limit_setting` (function), lines 8531-8576, exports `extract_daily_session_limit_setting`
- order 782: `extract_shell_command_timeout_setting` (function), lines 8577-8625, exports `extract_shell_command_timeout_setting`
- order 783: `normalize_shell_timeout_mode` (function), lines 8626-8643, exports `normalize_shell_timeout_mode`
- order 784: `extract_shell_timeout_mode_setting` (function), lines 8644-8656, exports `extract_shell_timeout_mode_setting`
- order 785: `extract_shell_async_handoff_setting` (function), lines 8657-8684, exports `extract_shell_async_handoff_setting`
- order 786: `extract_context_token_limit_setting` (function), lines 8685-8719, exports `extract_context_token_limit_setting`
- order 787: `normalize_auto_task_level_ceiling` (function), lines 8720-8741, exports `normalize_auto_task_level_ceiling`
- order 788: `normalize_l2_todo_policy` (function), lines 8742-8777, exports `normalize_l2_todo_policy`
- order 789: `extract_l2_todo_policy_setting` (function), lines 8778-8820, exports `extract_l2_todo_policy_setting`
- order 790: `extract_auto_task_level_ceiling_setting` (function), lines 8821-8850, exports `extract_auto_task_level_ceiling_setting`
- order 791: `normalize_session_llm_concurrency` (function), lines 8851-8872, exports `normalize_session_llm_concurrency`
- order 792: `extract_session_llm_concurrency_setting` (function), lines 8873-8894, exports `extract_session_llm_concurrency_setting`
- order 793: `normalize_read_context_policy` (function), lines 8895-8915, exports `normalize_read_context_policy`
- order 794: `normalize_tool_memory_policy` (function), lines 8916-8919, exports `normalize_tool_memory_policy`
- order 795: `extract_read_context_policy_setting` (function), lines 8920-8943, exports `extract_read_context_policy_setting`
- order 796: `extract_tool_memory_policy_setting` (function), lines 8944-8967, exports `extract_tool_memory_policy_setting`
- order 798: `default_multimodal_capabilities` (function), lines 8974-8984, exports `default_multimodal_capabilities`
- order 799: `_to_bool_like` (function), lines 8985-8997, exports `_to_bool_like`
- order 800: `extract_web_search_enabled_setting` (function), lines 8998-9010, exports `extract_web_search_enabled_setting`
- order 801: `_single_no_plan_todo_setting_sections` (function), lines 9011-9037, exports `_single_no_plan_todo_setting_sections`
- order 802: `_single_no_plan_todo_setting_present` (function), lines 9038-9063, exports `_single_no_plan_todo_setting_present`
- order 803: `extract_single_no_plan_todo_settings` (function), lines 9064-9110, exports `extract_single_no_plan_todo_settings`
- order 804: `normalize_user_memory_mode` (function), lines 9111-9141, exports `normalize_user_memory_mode`
- order 805: `user_memory_enabled_from_mode` (function), lines 9142-9145, exports `user_memory_enabled_from_mode`
- order 806: `extract_user_memory_mode_setting` (function), lines 9146-9185, exports `extract_user_memory_mode_setting`
- order 807: `set_web_search_enabled_on_runtime` (function), lines 9186-9201, exports `set_web_search_enabled_on_runtime`
- order 808: `infer_model_multimodal_capabilities` (function), lines 9202-9248, exports `infer_model_multimodal_capabilities`
- order 809: `parse_capability_overrides` (function), lines 9249-9288, exports `parse_capability_overrides`
- order 810: `merge_multimodal_capabilities` (function), lines 9289-9298, exports `merge_multimodal_capabilities`
- order 811: `resolve_configured_media_capabilities` (function), lines 9299-9316, exports `resolve_configured_media_capabilities`
- order 812: `parse_media_endpoints` (function), lines 9317-9333, exports `parse_media_endpoints`
- order 837: `extract_runtime_region_hint_setting` (function), lines 9646-9672, exports `extract_runtime_region_hint_setting`
- order 838: `extract_runtime_timezone_hint_setting` (function), lines 9673-9690, exports `extract_runtime_timezone_hint_setting`
- order 839: `runtime_environment_context_snapshot` (function), lines 9691-9745, exports `runtime_environment_context_snapshot`
- order 840: `runtime_environment_context_block` (function), lines 9746-9775, exports `runtime_environment_context_block`
- order 942: `extract_ollama_model_capabilities` (function), lines 13934-13956, exports `extract_ollama_model_capabilities`
- order 971: `infer_user_complexity_value` (function), lines 14528-14545, exports `infer_user_complexity_value`
- order 972: `normalize_task_complexity` (function), lines 14546-14575, exports `normalize_task_complexity`
- order 973: `task_complexity_rank` (function), lines 14576-14578, exports `task_complexity_rank`
- order 974: `task_complexity_at_least` (function), lines 14579-14581, exports `task_complexity_at_least`
- order 975: `max_task_complexity` (function), lines 14582-14592, exports `max_task_complexity`
- order 1029: `merge_probed_models_into_profile` (function), lines 15596-15641, exports `merge_probed_models_into_profile`
- order 1030: `probe_and_merge_model_profiles` (function), lines 15642-15699, exports `probe_and_merge_model_profiles`
- order 1031: `normalize_model_runtime_settings` (function), lines 15700-15725, exports `normalize_model_runtime_settings`
- order 1032: `apply_model_runtime_settings` (function), lines 15726-15741, exports `apply_model_runtime_settings`
- order 1033: `model_runtime_settings_for` (function), lines 15742-15752, exports `model_runtime_settings_for`
- order 1034: `apply_model_option_runtime_fields` (function), lines 15753-15774, exports `apply_model_option_runtime_fields`
- order 1037: `load_llm_config_from_source` (function), lines 15807-15842, exports `load_llm_config_from_source`
- order 1038: `parse_llm_config_profiles` (function), lines 15843-16702, exports `parse_llm_config_profiles`
- order 1039: `looks_like_llm_config` (function), lines 16703-16792, exports `looks_like_llm_config`
- order 1043: `parse_front_matter` (function), lines 16988-17216, exports `parse_front_matter`
- order 1051: `normalize_liquid_kernel_startup_policy` (function), lines 17303-17307, exports `normalize_liquid_kernel_startup_policy`
- order 1080: `normalize_upload_rel_path` (function), lines 19224-19258, exports `normalize_upload_rel_path`
- order 1190: `normalize_bash_operation` (function), lines 32256-32273, exports `normalize_bash_operation`

### `ide/assets.py`

- order 1330: `IDE_INDEX_HTML` (constant), lines 127184-127340, exports `IDE_INDEX_HTML`
- order 1331: `IDE_INDEX_HTML` (constant), lines 127341-127341, exports `IDE_INDEX_HTML`
- order 1332: `IDE_CSS` (constant), lines 127342-127384, exports `IDE_CSS`
- order 1333: `IDE_JS` (constant), lines 127385-127578, exports `IDE_JS`
- order 1334: `IDE_CSS` (constant), lines 127579-127600, exports `IDE_CSS`
- order 1335: `IDE_JS` (constant), lines 127601-127864, exports `IDE_JS`
- order 1336: `IDE_JS` (constant), lines 127865-127993, exports `IDE_JS`
- order 1337: `IDE_JS` (constant), lines 127994-128233, exports `IDE_JS`
- order 1338: `IDE_JS` (constant), lines 128234-128360, exports `IDE_JS`
- order 1339: `IDE_JS` (constant), lines 128361-128373, exports `IDE_JS`
- order 1340: `IDE_CSS` (constant), lines 128374-128391, exports `IDE_CSS`

### `ide/auth.py`

- order 1057: `IDEAuthError` (class), lines 17644-17651, exports `IDEAuthError`
- order 1058: `IDEAuthStore` (class), lines 17652-18375, exports `IDEAuthStore`

### `ide/errors.py`

- order 1059: `IDECapabilityError` (class), lines 18376-18382, exports `IDECapabilityError`
- order 1060: `IDEFileConflict` (class), lines 18383-18390, exports `IDEFileConflict`

### `ide/events.py`

- order 898: `ide_public_operation_data` (function), lines 10946-11008, exports `ide_public_operation_data`

### `ide/handler.py`

- order 1375: `IdeHandler` (class), lines 146888-148544, exports `IdeHandler`

### `ide/preview.py`

- order 1079: `normalize_rel_preview_path` (function), lines 19210-19223, exports `normalize_rel_preview_path`
- order 1081: `is_code_preview_candidate` (function), lines 19259-19269, exports `is_code_preview_candidate`
- order 1086: `preview_kind_for_path` (function), lines 19276-19305, exports `preview_kind_for_path`
- order 1087: `normalize_markdown_preview_text` (function), lines 19306-19339, exports `normalize_markdown_preview_text`
- order 1088: `_preview_markdown_value_html` (function), lines 19340-19360, exports `_preview_markdown_value_html`
- order 1089: `_preview_markdown_frontmatter_html` (function), lines 19361-19376, exports `_preview_markdown_frontmatter_html`
- order 1090: `_preview_markdown_task_lists` (function), lines 19377-19390, exports `_preview_markdown_task_lists`
- order 1091: `_preview_markdown_fallback_inline` (function), lines 19391-19432, exports `_preview_markdown_fallback_inline`
- order 1092: `_preview_markdown_fallback_html` (function), lines 19433-19529, exports `_preview_markdown_fallback_html`
- order 1095: `workspace_file_revision_map` (function), lines 19570-19594, exports `workspace_file_revision_map`
- order 1096: `workspace_revision_delta` (function), lines 19595-19601, exports `workspace_revision_delta`
- order 1097: `build_code_preview_rows` (function), lines 19602-19650, exports `build_code_preview_rows`

### `ide/sandbox.py`

- order 845: `_windows_subprocess_encodings` (function), lines 9803-9820, exports `_windows_subprocess_encodings`
- order 1205: `_IDE_SANDBOX_BACKEND_CACHE` (assignment), lines 33089-33097, exports `_IDE_SANDBOX_BACKEND_CACHE`
- order 1206: `_IDE_SANDBOX_BACKEND_LOCK` (assignment), lines 33098-33098, exports `_IDE_SANDBOX_BACKEND_LOCK`
- order 1207: `WINDOWS_JOB_SANDBOX_MARKER` (constant), lines 33099-33099, exports `WINDOWS_JOB_SANDBOX_MARKER`
- order 1208: `_WINDOWS_LOW_INTEGRITY_ROOTS` (assignment), lines 33100-33100, exports `_WINDOWS_LOW_INTEGRITY_ROOTS`
- order 1209: `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS` (assignment), lines 33101-33101, exports `_WINDOWS_LOW_INTEGRITY_FAILED_ROOTS`
- order 1210: `_WINDOWS_LOW_INTEGRITY_LOCK` (assignment), lines 33102-33102, exports `_WINDOWS_LOW_INTEGRITY_LOCK`
- order 1211: `_is_windows_job_sandbox_prefix` (function), lines 33103-33109, exports `_is_windows_job_sandbox_prefix`
- order 1212: `_windows_builtin_sandbox_probe` (function), lines 33110-33133, exports `_windows_builtin_sandbox_probe`
- order 1213: `_windows_last_error` (function), lines 33134-33141, exports `_windows_last_error`
- order 1214: `_windows_set_integrity_label` (function), lines 33142-33195, exports `_windows_set_integrity_label`
- order 1215: `_windows_set_low_integrity_label` (function), lines 33196-33198, exports `_windows_set_low_integrity_label`
- order 1216: `_windows_protect_application_snapshot` (function), lines 33199-33222, exports `_windows_protect_application_snapshot`
- order 1217: `_windows_prepare_low_integrity_workspace` (function), lines 33223-33260, exports `_windows_prepare_low_integrity_workspace`
- order 1218: `_windows_job_memory_limit` (function), lines 33261-33268, exports `_windows_job_memory_limit`
- order 1219: `_windows_lower_process_integrity` (function), lines 33269-33316, exports `_windows_lower_process_integrity`
- order 1220: `_windows_attach_sandbox_job` (function), lines 33317-33409, exports `_windows_attach_sandbox_job`
- order 1221: `_windows_close_sandbox_job` (function), lines 33410-33426, exports `_windows_close_sandbox_job`
- order 1222: `_popen_windows_sandboxed` (function), lines 33427-33458, exports `_popen_windows_sandboxed`
- order 1223: `_run_windows_sandboxed_command` (function), lines 33459-33512, exports `_run_windows_sandboxed_command`
- order 1224: `_detect_ide_sandbox_backend` (function), lines 33513-33620, exports `_detect_ide_sandbox_backend`

### `ide/toolchains.py`

- order 581: `IDE_TOOLCHAIN_CACHE_TTL_SECONDS` (constant), lines 6395-6401, exports `IDE_TOOLCHAIN_CACHE_TTL_SECONDS`
- order 582: `_IDE_TOOLCHAIN_CACHE_LOCK` (assignment), lines 6402-6402, exports `_IDE_TOOLCHAIN_CACHE_LOCK`
- order 583: `_IDE_TOOLCHAIN_CACHE` (assignment), lines 6403-6403, exports `_IDE_TOOLCHAIN_CACHE`
- order 584: `_IDE_TOOLCHAIN_REFRESHING` (assignment), lines 6404-6404, exports `_IDE_TOOLCHAIN_REFRESHING`
- order 1362: `_ide_toolchain_cache_key` (function), lines 130326-130336, exports `_ide_toolchain_cache_key`
- order 1363: `_probe_ide_toolchains` (function), lines 130337-130380, exports `_probe_ide_toolchains`
- order 1364: `_refresh_ide_toolchains_in_background` (function), lines 130381-130390, exports `_refresh_ide_toolchains_in_background`

### `llm/client.py`

- order 1165: `OllamaError` (class), lines 28754-28795, exports `OllamaError`
- order 1185: `OllamaClient` (class), lines 29232-32179, exports `OllamaClient`

### `llm/constants.py`

- order 126: `DEFAULT_OLLAMA_BASE_URL` (constant), lines 4914-4914, exports `DEFAULT_OLLAMA_BASE_URL`
- order 127: `DEFAULT_OLLAMA_MODEL` (constant), lines 4915-4915, exports `DEFAULT_OLLAMA_MODEL`
- order 977: `OPENAI_COMPAT_PROVIDER_NAMES` (constant), lines 14610-14619, exports `OPENAI_COMPAT_PROVIDER_NAMES`
- order 978: `OPENAI_LIKE_PROVIDER_NAMES` (constant), lines 14620-14621, exports `OPENAI_LIKE_PROVIDER_NAMES`
- order 981: `EFFORT_OFF` (constant), lines 14628-14639, exports `EFFORT_OFF`
- order 982: `EFFORT_LOW` (constant), lines 14640-14640, exports `EFFORT_LOW`
- order 983: `EFFORT_MEDIUM` (constant), lines 14641-14641, exports `EFFORT_MEDIUM`
- order 984: `EFFORT_HIGH` (constant), lines 14642-14642, exports `EFFORT_HIGH`
- order 985: `EFFORT_MAX` (constant), lines 14643-14643, exports `EFFORT_MAX`
- order 986: `EFFORT_LEVELS` (constant), lines 14644-14644, exports `EFFORT_LEVELS`
- order 987: `EFFORT_ORDER` (constant), lines 14645-14645, exports `EFFORT_ORDER`
- order 988: `EFFORT_DEFAULT` (constant), lines 14646-14646, exports `EFFORT_DEFAULT`
- order 989: `EFFORT_ANTHROPIC_BUDGET` (constant), lines 14647-14654, exports `EFFORT_ANTHROPIC_BUDGET`
- order 990: `EFFORT_OPENAI_REASONING` (constant), lines 14655-14661, exports `EFFORT_OPENAI_REASONING`
- order 991: `EFFORT_USER_DEFAULT` (constant), lines 14662-14669, exports `EFFORT_USER_DEFAULT`
- order 992: `TASK_LEVEL_EFFORT` (constant), lines 14670-14677, exports `TASK_LEVEL_EFFORT`
- order 993: `EFFORT_TASK_LEVELS` (constant), lines 14678-14678, exports `EFFORT_TASK_LEVELS`
- order 994: `EFFORT_PROBE_FILENAME` (constant), lines 14679-14683, exports `EFFORT_PROBE_FILENAME`
- order 995: `EFFORT_PROBE_TIMEOUT_SECONDS` (constant), lines 14684-14684, exports `EFFORT_PROBE_TIMEOUT_SECONDS`
- order 996: `EFFORT_PROBE_OUTPUT_TOKENS` (constant), lines 14685-14685, exports `EFFORT_PROBE_OUTPUT_TOKENS`
- order 997: `EFFORT_PROBE_MAX_ENTRIES` (constant), lines 14686-14686, exports `EFFORT_PROBE_MAX_ENTRIES`
- order 998: `EFFORT_PROBE_PROMPT` (constant), lines 14687-14687, exports `EFFORT_PROBE_PROMPT`
- order 999: `EFFORT_PROBE_STATE` (constant), lines 14688-14688, exports `EFFORT_PROBE_STATE`
- order 1000: `EFFORT_PROBE_LOCK` (constant), lines 14689-14689, exports `EFFORT_PROBE_LOCK`

### `llm/gate.py`

- order 400: `SESSION_LLM_CONCURRENCY_MIN` (constant), lines 5797-5801, exports `SESSION_LLM_CONCURRENCY_MIN`
- order 401: `SESSION_LLM_CONCURRENCY_MAX` (constant), lines 5802-5802, exports `SESSION_LLM_CONCURRENCY_MAX`
- order 402: `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT` (constant), lines 5803-5803, exports `SESSION_LLM_CONCURRENCY_FACTORY_DEFAULT`
- order 403: `_session_llm_concurrency_env_default` (function), lines 5804-5812, exports `_session_llm_concurrency_env_default`
- order 404: `DEFAULT_SESSION_LLM_CONCURRENCY` (constant), lines 5813-5815, exports `DEFAULT_SESSION_LLM_CONCURRENCY`
- order 1167: `SESSION_LLM_GATE_POLL_SECONDS` (constant), lines 28801-28801, exports `SESSION_LLM_GATE_POLL_SECONDS`
- order 1168: `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS` (constant), lines 28802-28802, exports `SESSION_LLM_GATE_SNAPSHOT_MAX_REQUESTS`
- order 1169: `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS` (constant), lines 28803-28805, exports `SESSION_LLM_CONCURRENCY_PUSH_INTERVAL_SECONDS`
- order 1170: `TODO_LLM_CALL_BUDGET` (constant), lines 28806-28808, exports `TODO_LLM_CALL_BUDGET`
- order 1171: `TODO_LLM_TIMEOUT_FACTORY_DEFAULT` (constant), lines 28809-28809, exports `TODO_LLM_TIMEOUT_FACTORY_DEFAULT`
- order 1173: `_todo_llm_timeout_env_default` (function), lines 28813-28823, exports `_todo_llm_timeout_env_default`
- order 1174: `TODO_LLM_TIMEOUT_SECONDS` (constant), lines 28824-28829, exports `TODO_LLM_TIMEOUT_SECONDS`
- order 1175: `LLMGateBusy` (class), lines 28830-28839, exports `LLMGateBusy`
- order 1176: `TodoLLMBudgetExhausted` (class), lines 28840-28843, exports `TodoLLMBudgetExhausted`
- order 1177: `_TODO_LLM_BUDGET_LOCAL` (assignment), lines 28844-28846, exports `_TODO_LLM_BUDGET_LOCAL`
- order 1178: `todo_llm_budget_scope` (function), lines 28847-28872, exports `todo_llm_budget_scope`
- order 1179: `_consume_todo_llm_budget` (function), lines 28873-28884, exports `_consume_todo_llm_budget`
- order 1180: `todo_llm_budget_active` (function), lines 28885-28889, exports `todo_llm_budget_active`
- order 1181: `todo_llm_skip_reason` (function), lines 28890-28917, exports `todo_llm_skip_reason`
- order 1182: `SessionLLMGate` (class), lines 28918-29218, exports `SessionLLMGate`
- order 1183: `_SESSION_LLM_GATE_INIT_LOCK` (assignment), lines 29219-29221, exports `_SESSION_LLM_GATE_INIT_LOCK`
- order 1184: `set_session_llm_concurrency_on_runtime` (function), lines 29222-29231, exports `set_session_llm_concurrency_on_runtime`

### `llm/utils.py`

- order 941: `probe_ollama_environment` (function), lines 13919-13933, exports `probe_ollama_environment`
- order 943: `probe_ollama_model_records` (function), lines 13957-13990, exports `probe_ollama_model_records`
- order 944: `list_ollama_models` (function), lines 13991-13995, exports `list_ollama_models`
- order 945: `_OLLAMA_TAG_CACHE_LOCK` (assignment), lines 13996-13997, exports `_OLLAMA_TAG_CACHE_LOCK`
- order 946: `_OLLAMA_TAG_CACHE` (assignment), lines 13998-13998, exports `_OLLAMA_TAG_CACHE`
- order 949: `_fetch_ollama_models_cached` (function), lines 14007-14032, exports `_fetch_ollama_models_cached`
- order 950: `list_ollama_models_cached` (function), lines 14033-14078, exports `list_ollama_models_cached`
- order 951: `resolve_ollama_model` (function), lines 14079-14090, exports `resolve_ollama_model`
- order 952: `infer_thinking_model` (function), lines 14091-14094, exports `infer_thinking_model`
- order 953: `split_thinking_content` (function), lines 14095-14139, exports `split_thinking_content`
- order 954: `strip_thinking_content` (function), lines 14140-14142, exports `strip_thinking_content`
- order 955: `check_ollama_model_ready` (function), lines 14143-14168, exports `check_ollama_model_ready`
- order 956: `list_loaded_ollama_models` (function), lines 14169-14183, exports `list_loaded_ollama_models`
- order 957: `wake_ollama_model` (function), lines 14184-14215, exports `wake_ollama_model`
- order 958: `try_pull_ollama_model` (function), lines 14216-14234, exports `try_pull_ollama_model`
- order 959: `ordered_model_candidates` (function), lines 14235-14254, exports `ordered_model_candidates`
- order 960: `pick_working_ollama_model` (function), lines 14255-14272, exports `pick_working_ollama_model`
- order 967: `evolution_worker_chat_messages` (function), lines 14430-14481, exports `evolution_worker_chat_messages`
- order 969: `extract_base_url` (function), lines 14507-14516, exports `extract_base_url`
- order 970: `complete_chat_endpoint` (function), lines 14517-14527, exports `complete_chat_endpoint`
- order 976: `normalize_openai_compat_provider_name` (function), lines 14593-14609, exports `normalize_openai_compat_provider_name`
- order 979: `is_openai_compat_provider` (function), lines 14622-14624, exports `is_openai_compat_provider`
- order 980: `is_openai_like_provider` (function), lines 14625-14627, exports `is_openai_like_provider`
- order 1001: `clamp_effort` (function), lines 14690-14701, exports `clamp_effort`
- order 1002: `clamp_effort_prefs` (function), lines 14702-14725, exports `clamp_effort_prefs`
- order 1003: `clamp_effort_for_level` (function), lines 14726-14736, exports `clamp_effort_for_level`
- order 1004: `clamp_effort_prefs_payload` (function), lines 14737-14748, exports `clamp_effort_prefs_payload`
- order 1005: `clamp_effort_to_native` (function), lines 14749-14766, exports `clamp_effort_to_native`
- order 1006: `model_reasoning_style` (function), lines 14767-14809, exports `model_reasoning_style`
- order 1007: `resolve_reasoning_payload` (function), lines 14810-14885, exports `resolve_reasoning_payload`
- order 1008: `model_reasoning_http_post` (function), lines 14886-14911, exports `model_reasoning_http_post`
- order 1009: `model_reasoning_evidence` (function), lines 14912-14942, exports `model_reasoning_evidence`
- order 1010: `model_reasoning_probe_key` (function), lines 14943-14951, exports `model_reasoning_probe_key`
- order 1011: `model_reasoning_probe_config` (function), lines 14952-14973, exports `model_reasoning_probe_config`
- order 1012: `model_reasoning_probe` (function), lines 14974-15110, exports `model_reasoning_probe`
- order 1013: `model_reasoning_probe_configure` (function), lines 15111-15127, exports `model_reasoning_probe_configure`
- order 1014: `model_reasoning_probe_lookup` (function), lines 15128-15138, exports `model_reasoning_probe_lookup`
- order 1015: `model_reasoning_probe_record` (function), lines 15139-15167, exports `model_reasoning_probe_record`
- order 1016: `model_reasoning_probe_start` (function), lines 15168-15203, exports `model_reasoning_probe_start`
- order 1017: `model_reasoning_probe_public` (function), lines 15204-15229, exports `model_reasoning_probe_public`
- order 1018: `model_reasoning_probe_capabilities` (function), lines 15230-15243, exports `model_reasoning_probe_capabilities`
- order 1019: `openai_compat_probe_headers` (function), lines 15244-15262, exports `openai_compat_probe_headers`
- order 1020: `openai_compat_model_list_urls` (function), lines 15263-15296, exports `openai_compat_model_list_urls`
- order 1021: `anthropic_model_list_url` (function), lines 15297-15311, exports `anthropic_model_list_url`
- order 1022: `extract_openai_compat_model_ids` (function), lines 15312-15346, exports `extract_openai_compat_model_ids`
- order 1023: `extract_openai_compat_model_records` (function), lines 15347-15443, exports `extract_openai_compat_model_records`
- order 1024: `_PROVIDER_MODEL_CACHE_LOCK` (assignment), lines 15444-15446, exports `_PROVIDER_MODEL_CACHE_LOCK`
- order 1025: `_PROVIDER_MODEL_CACHE` (assignment), lines 15447-15447, exports `_PROVIDER_MODEL_CACHE`
- order 1026: `_fetch_provider_models_cached` (function), lines 15448-15521, exports `_fetch_provider_models_cached`
- order 1027: `probe_provider_models` (function), lines 15522-15589, exports `probe_provider_models`
- order 1035: `_is_http_url` (function), lines 15775-15788, exports `_is_http_url`
- order 1036: `_resolve_local_path` (function), lines 15789-15806, exports `_resolve_local_path`

### `mcp/constants.py`

- order 180: `MCP_SERVICE_PORT_OFFSET` (constant), lines 5286-5286, exports `MCP_SERVICE_PORT_OFFSET`
- order 1145: `MCP_PROTOCOL_VERSION` (constant), lines 27364-27393, exports `MCP_PROTOCOL_VERSION`
- order 1146: `MCP_NAME_RE` (constant), lines 27394-27394, exports `MCP_NAME_RE`
- order 1147: `MCP_TOOL_PREFIX` (constant), lines 27395-27395, exports `MCP_TOOL_PREFIX`
- order 1148: `_MCP_DEFAULT_HANDSHAKE_TIMEOUT` (assignment), lines 27396-27396, exports `_MCP_DEFAULT_HANDSHAKE_TIMEOUT`
- order 1149: `_MCP_DEFAULT_CALL_TIMEOUT` (assignment), lines 27397-27397, exports `_MCP_DEFAULT_CALL_TIMEOUT`
- order 1150: `_MCP_MAX_RESULT_CHARS` (assignment), lines 27398-27398, exports `_MCP_MAX_RESULT_CHARS`
- order 1151: `_MCP_TRUST_STORE_VERSION` (assignment), lines 27399-27399, exports `_MCP_TRUST_STORE_VERSION`

### `mcp/driver.py`

- order 1152: `mcp_normalize_name` (function), lines 27400-27409, exports `mcp_normalize_name`
- order 1153: `mcp_normalize_server_configs` (function), lines 27410-27494, exports `mcp_normalize_server_configs`
- order 1154: `mcp_extract_server_configs` (function), lines 27495-27514, exports `mcp_extract_server_configs`
- order 1155: `_mcp_sha256_file` (function), lines 27515-27525, exports `_mcp_sha256_file`
- order 1156: `_mcp_file_identity` (function), lines 27526-27543, exports `_mcp_file_identity`
- order 1157: `mcp_workspace_identity` (function), lines 27544-27562, exports `mcp_workspace_identity`
- order 1158: `mcp_config_file_digest` (function), lines 27563-27570, exports `mcp_config_file_digest`
- order 1159: `mcp_default_trust_store_path` (function), lines 27571-27605, exports `mcp_default_trust_store_path`
- order 1160: `mcp_record_definition_fingerprint` (function), lines 27606-27620, exports `mcp_record_definition_fingerprint`
- order 1161: `_mcp_effective_spawn` (function), lines 27621-27708, exports `_mcp_effective_spawn`
- order 1162: `MCPWorkspaceTrustStore` (class), lines 27709-27770, exports `MCPWorkspaceTrustStore`
- order 1163: `MCPServerProcess` (class), lines 27771-28126, exports `MCPServerProcess`
- order 1164: `MCPManager` (class), lines 28127-28753, exports `MCPManager`

### `mcp/service.py`

- order 1377: `McpServiceHandler` (class), lines 149017-149236, exports `McpServiceHandler`

### `rag/assets.py`

- order 1322: `RAG_ADMIN_INDEX_HTML` (constant), lines 124553-124786, exports `RAG_ADMIN_INDEX_HTML`
- order 1323: `RAG_ADMIN_CSS` (constant), lines 124787-124891, exports `RAG_ADMIN_CSS`
- order 1324: `RAG_ADMIN_JS` (constant), lines 124892-127129, exports `RAG_ADMIN_JS`
- order 1325: `CODE_ADMIN_INDEX_HTML` (constant), lines 127130-127144, exports `CODE_ADMIN_INDEX_HTML`
- order 1326: `RAG_ADMIN_INDEX_HTML` (constant), lines 127145-127145, exports `RAG_ADMIN_INDEX_HTML`
- order 1327: `CODE_ADMIN_INDEX_HTML` (constant), lines 127146-127146, exports `CODE_ADMIN_INDEX_HTML`
- order 1328: `CODE_ADMIN_CSS` (constant), lines 127147-127178, exports `CODE_ADMIN_CSS`
- order 1329: `CODE_ADMIN_JS` (constant), lines 127179-127183, exports `CODE_ADMIN_JS`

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
- order 1254: `RAG_TERM_GROUPS` (constant), lines 111543-116176, exports `RAG_TERM_GROUPS`
- order 1255: `RAG_RESEARCH_HINTS` (constant), lines 116177-116198, exports `RAG_RESEARCH_HINTS`
- order 1256: `RAG_CODE_HINTS` (constant), lines 116199-116209, exports `RAG_CODE_HINTS`
- order 1257: `RAG_SHORT_TOKEN_ALLOWLIST` (constant), lines 116210-116225, exports `RAG_SHORT_TOKEN_ALLOWLIST`
- order 1258: `RAG_EN_STOPWORDS` (constant), lines 116226-116298, exports `RAG_EN_STOPWORDS`
- order 1259: `RAG_ZH_STOPWORDS` (constant), lines 116299-116335, exports `RAG_ZH_STOPWORDS`
- order 1260: `RAG_GENERIC_ENTITY_TERMS_EN` (constant), lines 116336-116414, exports `RAG_GENERIC_ENTITY_TERMS_EN`
- order 1261: `RAG_GENERIC_ENTITY_TERMS_ZH` (constant), lines 116415-116457, exports `RAG_GENERIC_ENTITY_TERMS_ZH`
- order 1262: `RAG_STRUCTURAL_ENTITY_PATTERNS` (constant), lines 116458-116476, exports `RAG_STRUCTURAL_ENTITY_PATTERNS`
- order 1294: `CODE_LIBRARY_IGNORED_DIRS` (constant), lines 117434-117443, exports `CODE_LIBRARY_IGNORED_DIRS`
- order 1295: `CODE_LIBRARY_LANGUAGE_BY_EXT` (constant), lines 117444-117500, exports `CODE_LIBRARY_LANGUAGE_BY_EXT`
- order 1296: `CODE_LIBRARY_SPECIAL_FILENAMES` (constant), lines 117501-117507, exports `CODE_LIBRARY_SPECIAL_FILENAMES`

### `rag/index.py`

- order 1299: `_code_module_name` (function), lines 117532-117548, exports `_code_module_name`
- order 1300: `_code_choose_community` (function), lines 117549-117558, exports `_code_choose_community`
- order 1301: `_code_query_terms` (function), lines 117559-117573, exports `_code_query_terms`
- order 1310: `TFGraphIDFIndex` (class), lines 118704-120398, exports `TFGraphIDFIndex`
- order 1319: `CodeGraphIndex` (class), lines 123685-124173, exports `CodeGraphIndex`

### `rag/ingestion.py`

- order 1278: `_rag_trigram_set` (function), lines 116854-116861, exports `_rag_trigram_set`
- order 1279: `_rag_jaccard_sim` (function), lines 116862-116871, exports `_rag_jaccard_sim`
- order 1280: `_rag_mmr_select` (function), lines 116872-116921, exports `_rag_mmr_select`
- order 1285: `_rag_embed_text` (function), lines 117056-117079, exports `_rag_embed_text`
- order 1286: `_rag_embed_batch` (function), lines 117080-117088, exports `_rag_embed_batch`
- order 1287: `_rag_window_for_query` (function), lines 117089-117103, exports `_rag_window_for_query`
- order 1288: `_rag_focused_excerpt` (function), lines 117104-117146, exports `_rag_focused_excerpt`
- order 1289: `_rag_query_variants` (function), lines 117147-117186, exports `_rag_query_variants`
- order 1290: `_rag_parse_segments` (function), lines 117187-117249, exports `_rag_parse_segments`
- order 1291: `_rag_boundary_split` (function), lines 117250-117307, exports `_rag_boundary_split`
- order 1317: `_rag_parse_file_worker` (function), lines 122784-122800, exports `_rag_parse_file_worker`
- order 1318: `RAGIngestionService` (class), lines 122801-123684, exports `RAGIngestionService`
- order 1321: `CodeIngestionService` (class), lines 124465-124552, exports `CodeIngestionService`

### `rag/parsers.py`

- order 1263: `EvidenceRecord` (class), lines 116477-116511, exports `EvidenceRecord`
- order 1264: `_rag_float` (function), lines 116512-116518, exports `_rag_float`
- order 1265: `_rag_evidence_source_type` (function), lines 116519-116535, exports `_rag_evidence_source_type`
- order 1266: `_rag_normalize_evidence_record` (function), lines 116536-116591, exports `_rag_normalize_evidence_record`
- order 1267: `_rag_validate_evidence_record` (function), lines 116592-116634, exports `_rag_validate_evidence_record`
- order 1268: `_rag_evidence_batches` (function), lines 116635-116652, exports `_rag_evidence_batches`
- order 1269: `_rag_safe_name` (function), lines 116653-116658, exports `_rag_safe_name`
- order 1270: `_rag_detect_language` (function), lines 116659-116675, exports `_rag_detect_language`
- order 1271: `_rag_cjk_ngrams` (function), lines 116676-116690, exports `_rag_cjk_ngrams`
- order 1272: `_rag_is_noise_token` (function), lines 116691-116712, exports `_rag_is_noise_token`
- order 1273: `_rag_entity_allowed` (function), lines 116713-116727, exports `_rag_entity_allowed`
- order 1274: `_rag_filter_entities` (function), lines 116728-116744, exports `_rag_filter_entities`
- order 1275: `_rag_filename_entity_aliases` (function), lines 116745-116780, exports `_rag_filename_entity_aliases`
- order 1276: `_rag_apply_filename_entity_policy` (function), lines 116781-116813, exports `_rag_apply_filename_entity_policy`
- order 1277: `_rag_choose_community` (function), lines 116814-116853, exports `_rag_choose_community`
- order 1281: `_rag_tokenize` (function), lines 116922-116975, exports `_rag_tokenize`
- order 1282: `_rag_expand_tokens` (function), lines 116976-116999, exports `_rag_expand_tokens`
- order 1283: `_rag_extract_entities` (function), lines 117000-117018, exports `_rag_extract_entities`
- order 1284: `_rag_classify_document` (function), lines 117019-117055, exports `_rag_classify_document`
- order 1292: `_rag_structure_outline` (function), lines 117308-117346, exports `_rag_structure_outline`
- order 1293: `_rag_chunk_text` (function), lines 117347-117433, exports `_rag_chunk_text`
- order 1297: `_code_language_from_name` (function), lines 117508-117526, exports `_code_language_from_name`
- order 1298: `_code_is_test_path` (function), lines 117527-117531, exports `_code_is_test_path`
- order 1302: `_CallCollector` (class), lines 117574-117588, exports `_CallCollector`
- order 1303: `_ALGO_COMPLEXITY_RE` (assignment), lines 117589-117591, exports `_ALGO_COMPLEXITY_RE`
- order 1304: `_ALGO_STEP_RE` (assignment), lines 117592-117592, exports `_ALGO_STEP_RE`
- order 1305: `_ALGO_MATH_VARS` (assignment), lines 117593-117593, exports `_ALGO_MATH_VARS`
- order 1306: `_ALGO_DOC_KEYWORDS` (assignment), lines 117594-117594, exports `_ALGO_DOC_KEYWORDS`
- order 1307: `_detect_algo_chunk` (function), lines 117595-117620, exports `_detect_algo_chunk`
- order 1308: `CodeContentParser` (class), lines 117621-118187, exports `CodeContentParser`
- order 1309: `RAGContentParser` (class), lines 118188-118703, exports `RAGContentParser`

### `rag/store.py`

- order 1311: `RAGLibraryStore` (class), lines 120399-121037, exports `RAGLibraryStore`
- order 1312: `WikiStore` (class), lines 121038-121593, exports `WikiStore`
- order 1313: `UserMemoryStore` (class), lines 121594-122271, exports `UserMemoryStore`
- order 1314: `UserInteractionOptimizer` (class), lines 122272-122340, exports `UserInteractionOptimizer`
- order 1315: `UserIntentProfiler` (class), lines 122341-122382, exports `UserIntentProfiler`
- order 1316: `WorkflowMemoryStore` (class), lines 122383-122783, exports `WorkflowMemoryStore`
- order 1320: `CodeLibraryStore` (class), lines 124174-124464, exports `CodeLibraryStore`

### `rag/web_search.py`

- order 901: `_agent_web_bool` (function), lines 11043-11050, exports `_agent_web_bool`
- order 902: `_agent_web_int` (function), lines 11051-11058, exports `_agent_web_int`
- order 903: `_agent_web_host_is_local_name` (function), lines 11059-11065, exports `_agent_web_host_is_local_name`
- order 904: `_agent_web_ip_is_blocked` (function), lines 11066-11080, exports `_agent_web_ip_is_blocked`
- order 905: `_agent_web_canonical_url` (function), lines 11081-11110, exports `_agent_web_canonical_url`
- order 906: `_agent_web_domain_to_seed` (function), lines 11111-11122, exports `_agent_web_domain_to_seed`
- order 907: `_agent_web_query_terms` (function), lines 11123-11140, exports `_agent_web_query_terms`
- order 908: `_agent_web_query_domain_hints` (function), lines 11141-11181, exports `_agent_web_query_domain_hints`
- order 909: `_agent_web_query_needs_fresh_network` (function), lines 11182-11204, exports `_agent_web_query_needs_fresh_network`
- order 910: `_agent_web_extract_text_snippet` (function), lines 11205-11222, exports `_agent_web_extract_text_snippet`
- order 911: `AgentWebHTMLParser` (class), lines 11223-11302, exports `AgentWebHTMLParser`
- order 912: `_agent_web_decompress_bytes` (function), lines 11303-11326, exports `_agent_web_decompress_bytes`
- order 913: `_agent_web_charset_candidates` (function), lines 11327-11385, exports `_agent_web_charset_candidates`
- order 914: `_agent_web_decode_text_bytes` (function), lines 11386-11420, exports `_agent_web_decode_text_bytes`
- order 915: `AgentWebSearchEngine` (class), lines 11421-13201, exports `AgentWebSearchEngine`

### `server/http.py`

- order 760: `admin_language_payload` (function), lines 7764-7775, exports `admin_language_payload`
- order 885: `_UI_TRUNCATION_MARKER` (assignment), lines 10569-10571, exports `_UI_TRUNCATION_MARKER`
- order 886: `_ui_trim_text` (function), lines 10572-10580, exports `_ui_trim_text`
- order 887: `_bounded_ui_value` (function), lines 10581-10641, exports `_bounded_ui_value`
- order 888: `_bounded_ui_row` (function), lines 10642-10693, exports `_bounded_ui_row`
- order 889: `_bounded_ui_rows` (function), lines 10694-10742, exports `_bounded_ui_rows`
- order 890: `_bounded_ui_is_pinned` (function), lines 10743-10747, exports `_bounded_ui_is_pinned`
- order 891: `_bounded_ui_row_identity` (function), lines 10748-10754, exports `_bounded_ui_row_identity`
- order 892: `_bounded_ui_feed_window` (function), lines 10755-10765, exports `_bounded_ui_feed_window`
- order 893: `_bounded_ui_feed_rows` (function), lines 10766-10798, exports `_bounded_ui_feed_rows`
- order 894: `_bounded_ui_drop_oldest` (function), lines 10799-10809, exports `_bounded_ui_drop_oldest`
- order 895: `_enforce_ui_payload_budget` (function), lines 10810-10857, exports `_enforce_ui_payload_budget`
- order 896: `_apply_lite_snapshot_bounds` (function), lines 10858-10925, exports `_apply_lite_snapshot_bounds`
- order 1366: `AgentHTTPServer` (class), lines 142293-142332, exports `AgentHTTPServer`
- order 1369: `Handler` (class), lines 143552-145565, exports `Handler`
- order 1372: `SkillsReviewHandler` (class), lines 146374-146487, exports `SkillsReviewHandler`
- order 1376: `CollaborationHandler` (class), lines 148545-149016, exports `CollaborationHandler`

### `server/rag_admin.py`

- order 1371: `_RagAdminAuthMixin` (class), lines 146216-146373, exports `_RagAdminAuthMixin`
- order 1373: `RagAdminHandler` (class), lines 146488-146688, exports `RagAdminHandler`
- order 1374: `CodeAdminHandler` (class), lines 146689-146887, exports `CodeAdminHandler`

### `server/skills.py`

- order 1370: `SkillsHandler` (class), lines 145566-146215, exports `SkillsHandler`

### `session/manager.py`

- order 797: `SessionCreationLimitExceeded` (class), lines 8968-8973, exports `SessionCreationLimitExceeded`
- order 1228: `SessionManager` (class), lines 100404-103051, exports `SessionManager`

### `session/state.py`

- order 1227: `SessionState` (class), lines 33961-100403, exports `SessionState`

### `skills/embedded.py`

- order 1100: `EMBEDDED_SKILLS_ARCHIVE_B64` (constant), lines 20133-20134, exports `EMBEDDED_SKILLS_ARCHIVE_B64`
- order 1101: `EMBEDDED_SKILLS_ARCHIVE_SHA256` (constant), lines 20135-20135, exports `EMBEDDED_SKILLS_ARCHIVE_SHA256`
- order 1102: `EMBEDDED_SKILLS_ARCHIVE_FILES` (constant), lines 20136-20158, exports `EMBEDDED_SKILLS_ARCHIVE_FILES`
- order 1127: `BUILTIN_CLAWHUB_SKILLS_VERSION` (constant), lines 23394-23396, exports `BUILTIN_CLAWHUB_SKILLS_VERSION`
- order 1128: `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64` (constant), lines 23397-23642, exports `EMBEDDED_CLAWHUB_SKILLS_ARCHIVE_B64`
- order 1130: `MCP_BUILDER_SKILL_MD` (constant), lines 23690-23864, exports `MCP_BUILDER_SKILL_MD`
- order 1133: `SKILL_PROTOCOL_LOCAL` (constant), lines 23896-23897, exports `SKILL_PROTOCOL_LOCAL`
- order 1134: `SKILL_PROTOCOL_CLAWHUB` (constant), lines 23898-23898, exports `SKILL_PROTOCOL_CLAWHUB`
- order 1135: `SKILL_PROTOCOL_HTTP_JSON` (constant), lines 23899-23899, exports `SKILL_PROTOCOL_HTTP_JSON`
- order 1136: `SKILL_PROTOCOL_SPECS` (constant), lines 23900-23932, exports `SKILL_PROTOCOL_SPECS`

### `skills/provisioning.py`

- order 1103: `ensure_embedded_skills_at_root` (function), lines 20159-20224, exports `ensure_embedded_skills_at_root`
- order 1104: `ensure_embedded_skills` (function), lines 20225-20228, exports `ensure_embedded_skills`
- order 1106: `detect_upload_parser_capabilities` (function), lines 20235-20251, exports `detect_upload_parser_capabilities`
- order 1107: `_render_cap_markdown` (function), lines 20252-20267, exports `_render_cap_markdown`
- order 1108: `_write_text_if_changed` (function), lines 20268-20274, exports `_write_text_if_changed`
- order 1109: `ensure_generated_document_skills` (function), lines 20275-20364, exports `ensure_generated_document_skills`
- order 1110: `ensure_generated_image_coding_feedback_skill` (function), lines 20365-20465, exports `ensure_generated_image_coding_feedback_skill`
- order 1111: `_skill_knowledge_files` (function), lines 20466-20486, exports `_skill_knowledge_files`
- order 1112: `analyze_skill_building_knowledge` (function), lines 20487-20542, exports `analyze_skill_building_knowledge`
- order 1113: `_sanitize_skill_slug` (function), lines 20543-20546, exports `_sanitize_skill_slug`
- order 1114: `_build_skills_gen_skill_content` (function), lines 20547-20579, exports `_build_skills_gen_skill_content`
- order 1115: `ensure_generated_skills_gen_skill` (function), lines 20580-20585, exports `ensure_generated_skills_gen_skill`
- order 1116: `ensure_generated_execution_recovery_skill` (function), lines 20586-20670, exports `ensure_generated_execution_recovery_skill`
- order 1117: `ensure_generated_systematic_debugging_skill` (function), lines 20671-20944, exports `ensure_generated_systematic_debugging_skill`
- order 1118: `ensure_generated_code_engineering_mastery_skill` (function), lines 20945-21064, exports `ensure_generated_code_engineering_mastery_skill`
- order 1119: `ensure_generated_smart_file_navigation_skill` (function), lines 21065-21181, exports `ensure_generated_smart_file_navigation_skill`
- order 1120: `ensure_generated_html_frontend_report_skills` (function), lines 21182-21390, exports `ensure_generated_html_frontend_report_skills`
- order 1121: `ensure_generated_deep_research_skills` (function), lines 21391-21660, exports `ensure_generated_deep_research_skills`
- order 1122: `ensure_generated_research_scientific_skills` (function), lines 21661-22298, exports `ensure_generated_research_scientific_skills`
- order 1123: `ensure_generated_rag_mastery_skills` (function), lines 22299-22600, exports `ensure_generated_rag_mastery_skills`
- order 1124: `ensure_generated_multimodal_comprehension_skills` (function), lines 22601-23295, exports `ensure_generated_multimodal_comprehension_skills`
- order 1125: `ensure_generated_runtime_skills_manifest` (function), lines 23296-23330, exports `ensure_generated_runtime_skills_manifest`
- order 1126: `ensure_generated_agent_web_search_skill` (function), lines 23331-23393, exports `ensure_generated_agent_web_search_skill`
- order 1129: `ensure_embedded_clawhub_skills` (function), lines 23643-23689, exports `ensure_embedded_clawhub_skills`
- order 1131: `ensure_generated_mcp_builder_skill` (function), lines 23865-23876, exports `ensure_generated_mcp_builder_skill`
- order 1132: `ensure_runtime_skills` (function), lines 23877-23895, exports `ensure_runtime_skills`

### `skills/store.py`

- order 588: `_skill_term_match` (function), lines 6414-6434, exports `_skill_term_match`
- order 1137: `_BUILTIN_SKILLS` (assignment), lines 23933-24041, exports `_BUILTIN_SKILLS`
- order 1138: `SkillStore` (class), lines 24042-25957, exports `SkillStore`

### `skills/studio.py`

- order 1349: `SkillsStudioError` (class), lines 128417-128426, exports `SkillsStudioError`
- order 1350: `_studio_slug` (function), lines 128427-128442, exports `_studio_slug`
- order 1351: `_studio_hash` (function), lines 128443-128446, exports `_studio_hash`
- order 1352: `_studio_cookie_value` (function), lines 128447-128456, exports `_studio_cookie_value`
- order 1353: `SkillsStudioStore` (class), lines 128457-130314, exports `SkillsStudioStore`

### `utils/compress.py`

- order 919: `compress_text_blob` (function), lines 13366-13372, exports `compress_text_blob`
- order 920: `decompress_text_blob` (function), lines 13373-13382, exports `decompress_text_blob`

### `utils/crypto.py`

- order 1042: `CryptoBox` (class), lines 16834-16987, exports `CryptoBox`

### `utils/errors.py`

- order 947: `EmptyActionError` (class), lines 13999-14002, exports `EmptyActionError`
- order 1140: `ProcessManagerError` (class), lines 26093-26098, exports `ProcessManagerError`

### `utils/files.py`

- order 747: `_normalize_js_lib_asset_ref` (function), lines 7520-7535, exports `_normalize_js_lib_asset_ref`
- order 748: `_resolve_js_lib_asset_path` (function), lines 7536-7567, exports `_resolve_js_lib_asset_path`
- order 749: `_discover_extra_js_lib_files` (function), lines 7568-7600, exports `_discover_extra_js_lib_files`
- order 860: `safe_path` (function), lines 9982-9992, exports `safe_path`
- order 861: `_safe_js_filename` (function), lines 9993-10001, exports `_safe_js_filename`
- order 862: `_sha256_bytes` (function), lines 10002-10004, exports `_sha256_bytes`
- order 863: `_sha256_file` (function), lines 10005-10014, exports `_sha256_file`
- order 864: `_download_http_bytes` (function), lines 10015-10024, exports `_download_http_bytes`
- order 865: `offline_js_lib_root` (function), lines 10025-10027, exports `offline_js_lib_root`
- order 866: `_offline_js_entry_relative_path` (function), lines 10028-10033, exports `_offline_js_entry_relative_path`
- order 867: `_archive_member_relative_path` (function), lines 10034-10044, exports `_archive_member_relative_path`
- order 868: `_path_size_bytes` (function), lines 10045-10061, exports `_path_size_bytes`
- order 869: `_extract_archive_to_dir` (function), lines 10062-10103, exports `_extract_archive_to_dir`
- order 870: `_package_required_paths` (function), lines 10104-10111, exports `_package_required_paths`
- order 871: `_package_required_globs` (function), lines 10112-10128, exports `_package_required_globs`
- order 872: `_package_install_ready` (function), lines 10129-10151, exports `_package_install_ready`
- order 873: `_postprocess_offline_js_package` (function), lines 10152-10188, exports `_postprocess_offline_js_package`
- order 874: `_ensure_offline_js_package` (function), lines 10189-10233, exports `_ensure_offline_js_package`
- order 875: `_render_offline_js_catalog_md` (function), lines 10234-10251, exports `_render_offline_js_catalog_md`
- order 876: `load_offline_js_lib_index` (function), lines 10252-10262, exports `load_offline_js_lib_index`
- order 877: `ensure_offline_js_libs` (function), lines 10263-10421, exports `ensure_offline_js_libs`
- order 878: `_offline_js_catalog_entry_for_asset` (function), lines 10422-10442, exports `_offline_js_catalog_entry_for_asset`
- order 879: `ensure_offline_js_asset` (function), lines 10443-10500, exports `ensure_offline_js_asset`
- order 880: `_normalize_external_js_url` (function), lines 10501-10506, exports `_normalize_external_js_url`
- order 881: `is_external_js_src` (function), lines 10507-10510, exports `is_external_js_src`
- order 882: `match_offline_js_catalog_by_url` (function), lines 10511-10528, exports `match_offline_js_catalog_by_url`
- order 883: `cache_external_js_url` (function), lines 10529-10564, exports `cache_external_js_url`
- order 1045: `try_read_text` (function), lines 17231-17240, exports `try_read_text`
- order 1068: `_start_offline_js_warmup` (function), lines 18862-18879, exports `_start_offline_js_warmup`

### `utils/http.py`

- order 123: `_URL_OPEN_ORIGINAL` (assignment), lines 4911-4911, exports `_URL_OPEN_ORIGINAL`
- order 124: `_HTTP_SSL_CONTEXT` (assignment), lines 4912-4912, exports `_HTTP_SSL_CONTEXT`
- order 151: `_shared_http_ssl_context` (function), lines 4976-4999, exports `_shared_http_ssl_context`
- order 152: `urlopen` (function), lines 5000-5009, exports `urlopen`
- order 853: `json_response_bytes` (function), lines 9927-9929, exports `json_response_bytes`
- order 854: `read_http_json_body` (function), lines 9930-9943, exports `read_http_json_body`
- order 855: `close_if_http_request_body_unread` (function), lines 9944-9957, exports `close_if_http_request_body_unread`

### `utils/json_utils.py`

- order 175: `JSON_FSYNC_ENABLED` (constant), lines 5281-5281, exports `JSON_FSYNC_ENABLED`
- order 852: `json_dumps` (function), lines 9923-9926, exports `json_dumps`
- order 935: `parse_tool_arguments` (function), lines 13746-13756, exports `parse_tool_arguments`
- order 936: `repair_truncated_json_object` (function), lines 13757-13811, exports `repair_truncated_json_object`
- order 937: `parse_tool_arguments_with_error` (function), lines 13812-13843, exports `parse_tool_arguments_with_error`
- order 938: `_is_valid_json_object` (function), lines 13844-13849, exports `_is_valid_json_object`
- order 939: `_scan_top_level_json_objects` (function), lines 13850-13873, exports `_scan_top_level_json_objects`
- order 940: `reconstruct_streamed_tool_args` (function), lines 13874-13918, exports `reconstruct_streamed_tool_args`
- order 961: `parse_json_object` (function), lines 14273-14279, exports `parse_json_object`
- order 962: `decode_model_json_object` (function), lines 14280-14314, exports `decode_model_json_object`
- order 964: `standard_model_json_object` (function), lines 14319-14382, exports `standard_model_json_object`
- order 965: `semantic_json_repair_request` (function), lines 14383-14399, exports `semantic_json_repair_request`
- order 966: `validate_semantic_json_repair` (function), lines 14400-14429, exports `validate_semantic_json_repair`
- order 968: `extract_json_object_from_text` (function), lines 14482-14506, exports `extract_json_object_from_text`
- order 1046: `_json_default_copy` (function), lines 17241-17247, exports `_json_default_copy`
- order 1047: `_read_json_file` (function), lines 17248-17269, exports `_read_json_file`
- order 1048: `_write_json_file` (function), lines 17270-17298, exports `_write_json_file`

### `utils/media.py`

- order 740: `_capability_probe_png_bytes` (function), lines 7138-7156, exports `_capability_probe_png_bytes`
- order 741: `_capability_probe_audio_bytes` (function), lines 7157-7170, exports `_capability_probe_audio_bytes`
- order 742: `_capability_probe_video_bytes` (function), lines 7171-7189, exports `_capability_probe_video_bytes`
- order 813: `guess_mime_from_name` (function), lines 9334-9338, exports `guess_mime_from_name`
- order 814: `_convert_image_to_safe_format` (function), lines 9339-9358, exports `_convert_image_to_safe_format`
- order 815: `guess_ext_from_mime` (function), lines 9359-9367, exports `guess_ext_from_mime`

### `utils/misc.py`

- order 816: `now_ts` (function), lines 9368-9370, exports `now_ts`
- order 817: `_benign_socket_log_lock` (assignment), lines 9371-9373, exports `_benign_socket_log_lock`
- order 818: `_benign_socket_log_state` (assignment), lines 9374-9374, exports `_benign_socket_log_state`
- order 820: `is_network_change_socket_error` (function), lines 9390-9414, exports `is_network_change_socket_error`
- order 821: `is_benign_socket_error` (function), lines 9415-9439, exports `is_benign_socket_error`
- order 822: `_socket_error_code` (function), lines 9440-9451, exports `_socket_error_code`
- order 823: `_log_benign_socket_error_limited` (function), lines 9452-9488, exports `_log_benign_socket_error_limited`
- order 824: `swallow_benign_socket_error` (function), lines 9489-9497, exports `swallow_benign_socket_error`
- order 825: `normalize_timeout_seconds` (function), lines 9498-9513, exports `normalize_timeout_seconds`
- order 826: `detect_local_lan_ip` (function), lines 9514-9525, exports `detect_local_lan_ip`
- order 827: `_LOCAL_LAN_IP_CACHE` (assignment), lines 9526-9527, exports `_LOCAL_LAN_IP_CACHE`
- order 828: `detect_local_lan_ip_cached` (function), lines 9528-9541, exports `detect_local_lan_ip_cached`
- order 829: `_NETWORK_CHANGE_STATE` (assignment), lines 9542-9547, exports `_NETWORK_CHANGE_STATE`
- order 830: `_network_change_lock` (assignment), lines 9548-9548, exports `_network_change_lock`
- order 831: `NETWORK_CHANGE_RECHECK_DELAYS` (constant), lines 9549-9550, exports `NETWORK_CHANGE_RECHECK_DELAYS`
- order 832: `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS` (constant), lines 9551-9551, exports `NETWORK_CHANGE_NOTICE_INTERVAL_SECONDS`
- order 833: `register_network_change_listeners` (function), lines 9552-9565, exports `register_network_change_listeners`
- order 834: `_network_change_urls` (function), lines 9566-9573, exports `_network_change_urls`
- order 835: `_network_change_watch` (function), lines 9574-9625, exports `_network_change_watch`
- order 836: `_report_network_change` (function), lines 9626-9645, exports `_report_network_change`
- order 856: `make_id` (function), lines 9958-9960, exports `make_id`
- order 857: `sanitize_profile_id` (function), lines 9961-9964, exports `sanitize_profile_id`
- order 1040: `user_id_from_ip` (function), lines 16793-16800, exports `user_id_from_ip`
- order 1044: `_meta_string_list` (function), lines 17217-17230, exports `_meta_string_list`
- order 1105: `_module_exists` (function), lines 20229-20234, exports `_module_exists`

### `utils/sqlite.py`

- order 70: `_ClosingSQLiteConnection` (class), lines 76-85, exports `_ClosingSQLiteConnection`
- order 71: `_connect_sqlite` (function), lines 86-119, exports `_connect_sqlite`
- order 1378: `sqlite_failure_diagnostics` (function), lines 149237-149321, exports `sqlite_failure_diagnostics`

### `utils/text.py`

- order 163: `MAX_TOOL_OUTPUT` (constant), lines 5269-5269, exports `MAX_TOOL_OUTPUT`
- order 544: `SOCKET_NOISE_LINE_PATTERNS` (constant), lines 6161-6166, exports `SOCKET_NOISE_LINE_PATTERNS`
- order 819: `filter_runtime_noise_lines` (function), lines 9375-9389, exports `filter_runtime_noise_lines`
- order 841: `safe_utf8_bytes` (function), lines 9776-9780, exports `safe_utf8_bytes`
- order 842: `escape_invalid_utf8_text` (function), lines 9781-9783, exports `escape_invalid_utf8_text`
- order 843: `sanitize_utf8_surrogates` (function), lines 9784-9797, exports `sanitize_utf8_surrogates`
- order 844: `decode_utf8_replace` (function), lines 9798-9802, exports `decode_utf8_replace`
- order 884: `trim` (function), lines 10565-10568, exports `trim`
- order 897: `is_synthetic_public_progress` (function), lines 10926-10945, exports `is_synthetic_public_progress`
- order 899: `display_clean` (function), lines 11009-11023, exports `display_clean`
- order 900: `short_title_from` (function), lines 11024-11042, exports `short_title_from`
- order 916: `_fmt_export_ts` (function), lines 13202-13212, exports `_fmt_export_ts`
- order 917: `_html_esc` (function), lines 13213-13216, exports `_html_esc`
- order 918: `_text_to_minimal_pdf` (function), lines 13217-13365, exports `_text_to_minimal_pdf`
- order 921: `normalize_embedded_newlines` (function), lines 13383-13392, exports `normalize_embedded_newlines`
- order 922: `_map_todo_status_token` (function), lines 13393-13431, exports `_map_todo_status_token`
- order 923: `_TODO_SHORT_ID_RE` (assignment), lines 13432-13439, exports `_TODO_SHORT_ID_RE`
- order 924: `_TODO_SHORT_ID_TAG_RE` (assignment), lines 13440-13440, exports `_TODO_SHORT_ID_TAG_RE`
- order 925: `normalize_todo_short_id` (function), lines 13441-13446, exports `normalize_todo_short_id`
- order 926: `strip_todo_short_id_tag` (function), lines 13447-13455, exports `strip_todo_short_id_tag`
- order 927: `split_todo_status_text` (function), lines 13456-13460, exports `split_todo_status_text`
- order 928: `split_todo_status_text_with_id` (function), lines 13461-13534, exports `split_todo_status_text_with_id`
- order 929: `extract_todo_rows_from_text` (function), lines 13535-13617, exports `extract_todo_rows_from_text`
- order 930: `decode_structured_todo_container` (function), lines 13618-13636, exports `decode_structured_todo_container`
- order 931: `infer_todo_status_from_text` (function), lines 13637-13645, exports `infer_todo_status_from_text`
- order 932: `split_structured_todo_content` (function), lines 13646-13701, exports `split_structured_todo_content`
- order 933: `is_todo_transport_metadata` (function), lines 13702-13715, exports `is_todo_transport_metadata`
- order 934: `normalize_work_text` (function), lines 13716-13745, exports `normalize_work_text`
- order 1071: `make_unified_diff` (function), lines 18925-18943, exports `make_unified_diff`
- order 1072: `_skip_row` (function), lines 18944-18949, exports `_skip_row`
- order 1073: `_row_is_hot` (function), lines 18950-18953, exports `_row_is_hot`
- order 1074: `_hotspot_index` (function), lines 18954-18977, exports `_hotspot_index`
- order 1075: `_compress_rows_keep_hotspot` (function), lines 18978-19027, exports `_compress_rows_keep_hotspot`
- order 1076: `_focused_diff_rows_from_opcodes` (function), lines 19028-19162, exports `_focused_diff_rows_from_opcodes`
- order 1077: `make_numbered_diff` (function), lines 19163-19195, exports `make_numbered_diff`
- order 1078: `render_numbered_diff_text` (function), lines 19196-19209, exports `render_numbered_diff_text`

### `web/admin_assets.py`

- order 1250: `ADMIN_INDEX_HTML` (constant), lines 110517-110844, exports `ADMIN_INDEX_HTML`
- order 1251: `ADMIN_INDEX_HTML` (constant), lines 110845-110845, exports `ADMIN_INDEX_HTML`
- order 1252: `ADMIN_CSS` (constant), lines 110846-111010, exports `ADMIN_CSS`
- order 1253: `ADMIN_JS` (constant), lines 111011-111542, exports `ADMIN_JS`

### `web/assets.py`

- order 1237: `INDEX_HTML` (constant), lines 103160-103542, exports `INDEX_HTML`
- order 1238: `INDEX_HTML` (constant), lines 103543-103543, exports `INDEX_HTML`
- order 1239: `APP_CSS` (constant), lines 103544-104495, exports `APP_CSS`
- order 1240: `APP_JS` (constant), lines 104496-109456, exports `APP_JS`
- order 1241: `APP_JS` (constant), lines 109457-109896, exports `APP_JS`
- order 1242: `APP_JS` (constant), lines 109897-110005, exports `APP_JS`
- order 1243: `APP_CSS` (constant), lines 110006-110052, exports `APP_CSS`
- order 1244: `APP_CSS` (constant), lines 110053-110071, exports `APP_CSS`
- order 1245: `APP_TS` (constant), lines 110072-110111, exports `APP_TS`

### `web/logos.py`

- order 1229: `SERVICE_LOGOS` (constant), lines 103052-103114, exports `SERVICE_LOGOS`
- order 1230: `service_logo_svg` (function), lines 103115-103131, exports `service_logo_svg`
- order 1231: `service_favicon_link` (function), lines 103132-103137, exports `service_favicon_link`
- order 1232: `_SERVICE_LOGO_MARKER_RE` (assignment), lines 103138-103140, exports `_SERVICE_LOGO_MARKER_RE`
- order 1233: `_SERVICE_LOGO_SVG_RE` (assignment), lines 103141-103141, exports `_SERVICE_LOGO_SVG_RE`
- order 1234: `_SERVICE_FAVICON_RE` (assignment), lines 103142-103142, exports `_SERVICE_FAVICON_RE`
- order 1235: `embed_service_logos` (function), lines 103143-103153, exports `embed_service_logos`
- order 1236: `rebrand_service_logos` (function), lines 103154-103159, exports `rebrand_service_logos`

### `web/skills_assets.py`

- order 1246: `SKILLS_INDEX_HTML` (constant), lines 110112-110268, exports `SKILLS_INDEX_HTML`
- order 1247: `SKILLS_INDEX_HTML` (constant), lines 110269-110269, exports `SKILLS_INDEX_HTML`
- order 1248: `SKILLS_EXTRA_CSS` (constant), lines 110270-110370, exports `SKILLS_EXTRA_CSS`
- order 1249: `SKILLS_APP_JS` (constant), lines 110371-110516, exports `SKILLS_APP_JS`
