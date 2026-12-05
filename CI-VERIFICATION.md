# CI 验证记录

## 2026.12.5 L3/L4 Plan 增量

验证源码 SHA-256 为 `b1f4ab65857b321af606f9704ce1e590963901f0045103a8b5b3ab3e4fb82f68`。在 macOS 上将修复覆盖到 2026.12.5 发布包后运行 CI 测试。

| Python | 测试结果 |
| --- | --- |
| 3.9 | 1245 passed, 11 skipped |
| 3.10 | 1245 passed, 11 skipped, 501 subtests passed |
| 3.11 | 1245 passed, 11 skipped, 501 subtests passed |
| 3.12 | 1245 passed, 11 skipped, 501 subtests passed |
| 3.13 | 1245 passed, 11 skipped, 501 subtests passed |

Ruff、阻断级 Flake8 和拆分包独立启动检查通过。Python 3.12 构建的 wheel 和 sdist 通过 Twine 严格校验。

OpenAI 兼容 HTTP 模拟器按默认研究轮次回放 L3 的 16 轮和 L4 的 24 轮。旧版在两级都停在研究阶段。修复版各完成一次准备判断和方案生成，写入 `plan.md` 并等待用户选择。

Python 3.13 的 Conda 环境曾在 SQLite 集成测试中停滞。随后分进程运行，14 个 HTTP 集成用例与其余用例均完成。各版本跳过了发布包缺少的 11 项历史源码快照测试。

本次 CI 在本地运行。

---

GitHub 比对基线 `5b4c8b1dc49be75ad022b46ca4128ff514ed2a67`。[#298 的 Python 3.11 作业](https://github.com/FonaTech/Clouds-Coder/actions/runs/47467739559/job/145508621755) 在测试临时目录清理时失败。该运行的 Python 3.10、3.13 通过，3.12 被取消。

## 本地修复版 2026.12.5

运行源码 SHA-256 `4274f6d1bf85b44a0ba8e08d191766f0941947b27d6755abb77cbad856723082`。同一源码在本地四个版本上验证。

- Python 3.10.20  1242 passed, 11 skipped, 499 subtests passed in 111.77s (0:01:51)
- Python 3.11.9  1242 passed, 11 skipped, 499 subtests passed in 120.77s (0:02:00)
- Python 3.12.11  1242 passed, 11 skipped, 499 subtests passed in 143.19s (0:02:23)
- Python 3.13.12  1242 passed, 11 skipped, 499 subtests passed in 150.62s (0:02:30)
- Ruff、阻断级 Flake8 和拆分包自检通过。
- Python 3.12 构建 wheel 和 sdist，两份产物通过 Twine 校验。
- Chromium 复现了重复状态刷新删除 HTML iframe 的问题，修复版保留现有 iframe 并能加载新阶段。
- Python 3.11 复测观察到，会话索引写入线程现在在临时目录清理前完成。

GitHub 托管记录对应上述基线提交。修复版的托管结果以实际上传后的运行记录为准。
