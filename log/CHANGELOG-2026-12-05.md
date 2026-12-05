# Clouds Coder 2026.12.5

## 中文

- 单 Agent、Manager 和多 Agent 工作轮将时间、Todo、技能、证据和进程状态放到请求末尾。模型仍会收到最新状态，前面的系统指令和对话历史可以继续复用。
- MCP 工具和参数定义按稳定顺序发送。服务连接状态、审批和工具权限仍决定本轮可用的工具。
- 阶段确认完成后，模型请求会缩短较早且已成功闭合的工具轮推理。保留最近的交接判断、工具结果和失败证据。重新打开阶段时恢复完整推理，完整历史继续保存在会话中。
- 修复 Python 3.9 的测试收集和 macOS 单文件直接启动兼容问题。
- 首次提交 Todo 前，已选技能仍有正文未读时，Agent 优先获得准确读取路径。完成全文阅读后恢复 Todo 工具，继续依据实际任务和当前状态制定待办。补读占用观察阶段，避免反复提交和消耗建表重试额度。
- Todo 接受 `preparation.skills: []`，保留非空技能列表和旧字符串写法。`preparation.state` 有独立说明和字段级错误提示；模型已给出准备判断但省略来源类别时，运行时根据实际读取记录补上来源。`{"t1":"completed"}` 一类按现有 ID 提交的简写只变更状态，保留原 Todo 标题和现有完成校验。
- L2 准备阶段允许切换目录后执行只读探测，并允许 `node --version` 与 `python3 --version`。脚本执行、重定向到文件和实际写入继续接受权限校验。IDE 会根据工具结束事件关闭命令卡，即使门槛拦截导致没有退出码。
- 系统规则与实时状态分别放在提示前缀和末尾。工具定义在阶段内使用稳定顺序，已交付的工具结果保留至确有上下文压力后批量压缩。按任务阶段和上下文余量从原始归档找回精确证据，主执行请求与辅助请求分别计入缓存指标。
- 单文件与 `Code_Structure` 由同一份运行源码生成。默认模型输出上限为 65,536 token，保留当前模型配置的覆盖行为。

本地 `Qwen4-35B-A3B-4bit` 对照任务中，两个续跑轮的 token 加权缓存命中率从 **16.8%** 提高到 **69.1%**。需要重新 prefill 的输入从 **27,410** 降至 **10,278** token，减少 **62.5%**。两版都正确选用了读取和验证工具，并报告了 4 项测试通过及空行处理结果。实际收益随任务历史和模型服务而变化。

较早的兼容性检查覆盖了 Python 3.9。此前的完整矩阵记录和本次修复验证见 CI 记录。 [CI 记录 / CI results](../CI-VERIFICATION.md)

若通过 `clouds-coder` 命令启动，请在同一 Python 环境安装本次发布的 wheel，再按原方式启动。直接运行单文件的用户可使用 ZIP 中的 `Clouds_Coder.py`。继续使用原运行环境和会话目录即可保留状态。

## English

- Single-Agent, Manager, and worker rounds send current time, Todos, skills, evidence, and process state at the end of each request so more of the system instructions and conversation history can be reused.
- MCP tools and argument schemas use a stable order. Connection status, approvals, and permissions continue to determine the tools available on each turn.
- Once a phase is confirmed complete, model requests shorten older reasoning from successfully closed tool exchanges. Recent handoffs, tool results, and failure evidence remain available. Reopening the phase restores its full reasoning, and the session retains the original transcript.
- Fixed Python 3.9 test collection and direct single-file startup on macOS.
- Guide the agent to read selected workflows before offering the initial Todo writers. Keep the preparation phase open while source evidence is still missing.
- Normalize ID-keyed status updates without changing task titles. Validate the model's account of the current state separately from its summary of the goal.
- Allow read-only directory and interpreter version probes during L2 preparation. Finalize IDE command cards when tool results arrive, including results without a shell exit code.
- Keep system rules, historical tool evidence, and same-stage tool schemas stable for prefill reuse. Recover scoped evidence from the archive after compaction and report execution and auxiliary cache metrics separately.

In a local `Qwen4-35B-A3B-4bit` comparison, token-weighted cache hits across two continuation rounds rose from **16.8%** to **69.1%**. Input tokens requiring prefill fell from **27,410** to **10,278**, a **62.5%** reduction. Both versions chose the expected read and verification tools, reported four passing tests, and correctly described blank-row handling. Results vary with the task history and model server.

An earlier compatibility check covered Python 3.9. See CI results for the earlier matrix and the validation of this update. [CI 记录 / CI results](../CI-VERIFICATION.md)

Install the release wheel into the same Python environment before starting with `clouds-coder`. For a single-file launch, use `Clouds_Coder.py` from the ZIP. Keep the existing runtime environment and session directory to retain session state.

## 日本語

- 単一 Agent、Manager、各 Worker のリクエスト末尾に時刻、Todo、スキル、根拠、プロセスの最新状態を配置し、システム指示と会話履歴のキャッシュを再利用しやすくしました。
- MCP ツールと引数定義の順序を固定しました。利用できるツールは、接続状態、承認、実行権限に従います。
- 完了が確認された段階では、成功した古いツール実行の推論を短縮します。直近の引き継ぎ、ツール結果、失敗の根拠を保持し、再開した段階では完全な推論を復元します。元の履歴はセッションに保存されます。
- Python 3.9 でのテスト収集と、macOS で単一ファイルを直接起動する際の互換性を修正しました。
- 選択済みの手順に未読箇所がある間は、読み取り先を示し、全文を確認した後に最初の Todo 作成へ進みます。
- スキルが不要な場合は空のリストを受け付けます。Todo ID をキーにした状態更新では、項目名と完了条件を保持します。
- L2 の準備中に、ディレクトリ確認と Node.js・Python のバージョン確認を実行できます。書き込みの権限チェックは維持し、終了コードが返らない場合でも IDE のコマンドカードを終了します。
- コンテキスト圧縮後は、作業段階に応じてアーカイブから根拠を復元します。実行用と補助用のリクエストのキャッシュ利用率を別々に集計します。

ローカルの `Qwen4-35B-A3B-4bit` を用いた比較では、継続 2 ラウンドのトークン加重キャッシュヒット率が **16.8%** から **69.1%** に上がりました。prefill が必要だった入力は **27,410** から **10,278** トークンに減り、**62.5%** 削減されました。両版とも読み取りと検証のツールを正しく選び、4 件のテスト成功と空行の扱いを報告しました。

初期の互換性確認では Python 3.9 を対象に含めました。以前のマトリクスと今回の検証結果は CI 記録を参照してください。 [CI 记录 / CI results](../CI-VERIFICATION.md)

`clouds-coder` で起動する場合は、同じ Python 環境に新しい wheel をインストールしてください。単一ファイルで起動する場合は ZIP 内の `Clouds_Coder.py` を使います。セッションを引き継ぐには既存の実行環境とセッションディレクトリを使用します。

## 探测、预览和回归修复

- 准备阶段识别 `command -v` 的程序查找语义、引号内的搜索表达式和不产生输出文件的重定向。同轮被暂缓的写入不会阻止其他只读探测。
- WebUI 的快照轮询会保留当前 HTML iframe，只有文件版本或选择的历史阶段变化才重新加载。
- 本地协作用例在销毁临时目录前等待会话索引写入线程，避免 Linux runner 清理文件目录时同时写入。

## 发布基线

公开 GitHub `main` 和标签 `v2026.12.04` 均指向 `c19b38a6d5f94838d153deda99f94af92958108a`。该提交与 `Clouds-Coder-multimodal-update.zip` 的五个文件逐字节一致。发布包以该上游源码为基础，并包含本版本的运行时和兼容性更新。整包保留上游公开技能资源和仓库工作流。

- [GitHub 主分支包 CI #296](https://github.com/FonaTech/Clouds-Coder/actions/runs/47363210256)
- [GitHub 主分支应用 CI #260](https://github.com/FonaTech/Clouds-Coder/actions/runs/47363210236)
- [GitHub v2026.12.04 发布 CI #297](https://github.com/FonaTech/Clouds-Coder/actions/runs/47364964733)

本包有单独的本地校验记录。源码 ZIP 内的 `UPDATE_MANIFEST.json` 列出相对最新 GitHub 验证提交和本地上一个发布快照的文件差异。`FILES_SHA256.json` 列出内容校验值。
