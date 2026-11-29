# tests 与运行时同步说明 · 2026-11-01

本次修复 L3/L4 的 Todo 稳定身份、跨角色修订审核、Plan 审批等级与用户中途改目标；完成 L4 后的新开发需求重走语义分流与 Plan，简单问答允许 L1。新增 test_l3_l4_todo_runtime.py 的 15 项回归，扩展 test_semantic_task_routing.py、test_shared_context_runtime.py 与 test_json_restart_defenses.py，覆盖 Plan 中断恢复、冻结黑板全文检索和独立审核输出额度。继续包含之前的 CI 自包含、启动/Canary 持久化与语义分级修复。

请同步上传本次 Clouds_Coder.py、tests 和 Code_Structure。UPLOAD_MANIFEST.json 记录对应源码与全部 69 个 Python 测试源文件的哈希，避免旧主文件配新测试。测试不要求可选 tools 或 tests/fixtures 存在；原来的自包含回归继续执行。

验证报告：docs/l3_l4_todo_verification_20261031.md。内嵌框架能力版本 19、评分协议 2 保持不变，用户配置、进化产物、签名与 Canary 状态不在更新包内。

新增 test_todo_finish_mode_matrix.py 覆盖四种模式的必需清单、角色建表、owner 收尾路由、未审批/未完状态、真实结束幂等，以及读取成功不掩盖失败测试。
