# CI 验证记录

GitHub 上游提交 `c19b38a6d5f94838d153deda99f94af92958108a`。主分支和发布标签指向同一提交。

- Python Package CI/CD [#296](https://github.com/FonaTech/Clouds-Coder/actions/runs/47363210256) 通过 Python 3.10、3.11、3.12、3.13 的测试和构建，主分支运行跳过发布。
- Python application [#260](https://github.com/FonaTech/Clouds-Coder/actions/runs/47363210236) 通过。
- `v2026.12.04` [#297](https://github.com/FonaTech/Clouds-Coder/actions/runs/47364964733) 通过四个测试作业、构建和发布。

## 2026.12.5 本地验证

运行源码 SHA-256 `8d41ca1b4bd18d15795282bb89407c8e76a2012e2010aa254b738f579fbdeca7`。Python 矩阵与真实模型结果对应这一份运行源码和测试文件。合并后重新构建 2026.12.5 发行物，并验证完整 ZIP 与增量 ZIP 的内容一致性。GitHub 托管记录对应上述上游提交。

- Python 3.10.20  1240 passed, 11 skipped, 492 subtests passed in 226.66s (0:03:46)
- Python 3.11.9  1240 passed, 11 skipped, 492 subtests passed in 242.24s (0:04:02)
- Python 3.12.11  1240 passed, 11 skipped, 492 subtests passed in 290.14s (0:04:50)
- Python 3.13.12  1240 passed, 11 skipped, 492 subtests passed in 318.65s (0:05:18)
- Ruff 和 Flake8 阻断检查通过。
- 拆分完整性、单文件独立启动入口和生成包导入通过自检。
- wheel 与 sdist 构建完成，两份构建产物均通过 Twine 检查。wheel 安装后可以运行命令行帮助。
- IDE 命令卡另做了六组实际 JavaScript 状态渲染测试。
- 使用本地 Qwen4-35B-A3B-4bit 复测，先读完所选长技能，再建 Todo，复现失败并修复。原验收脚本复跑通过且保持字节一致，三个 Todo 均完成。
