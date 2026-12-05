# CI 验证记录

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
