# Liquid Kernel · Plan、Todo 与连续任务 · 2026-11-01

## 中文

本次强化普通 WebUI、IDE 与 Liquid Kernel 共用的任务执行基础。L3/L4 修订保持 Todo 身份和角色所有权，审核查看实际提交的完整任务图，避免补回同伴任务与越权拒绝互相冲突。用户中途变更目标可以更新开放步骤的正文和验收条件；完成状态仍要求真实证据。

Plan 审批保留语义等级并遵守 Admin 上限。L4 完成后，开发需求重新分流到 L3/L4 Plan，概念问答可进入 L1。研究或合成中断后的“继续”会重新完成尚未审批的 Plan。Plan Off 仍被尊重。规划遵循执行时的阶段边界，Todo 维护作为贯穿约束，减少重复未来任务。

Todo、Manager、Plan 和独立审核使用 Admin 输出额度。独立审核能够检索冻结黑板报告的全文与文件正文；归档摘要不再成为无法取回的证据缺口。控制操作与产物证据分开保存，缓存审核经过续接仍保留。脚本及测试命令重新执行，直接源文件读取继续缓存。

验证采用真实 DeepSeek 请求、原生任务循环、文件工具、Python 单元测试与临时 HTTP 服务。完整结果与中间失败的处理见 [验证报告](../docs/l3_l4_todo_verification_20261031.md)。未修改生产配置、进化版本、签名或 Canary，未触发 GitHub Actions。

无 Plan 的 L3+ 任务增加执行前的模型 Todo 约束，各活动角色维护自己的条目；Plan 模式继续沿用审批的分步图。所有结束入口检查缺清单、未审批计划与未完任务，按真实 owner 派回修复。无关读取成功不能解除失败测试；完成结算在四模式均幂等。

## English

This update strengthens the execution foundation shared by WebUI, IDE and Liquid Kernel. L3/L4 Todo revisions retain identities and role ownership. Review sees the full graph that will actually be saved, avoiding conflicting demands to restore peers and then reject their IDs as unauthorized. Live user changes can revise open steps and acceptance criteria; completion still requires observed evidence.

Plan approval preserves semantic levels under the Admin ceiling. Development requests after completed L4 work enter a fresh L3/L4 Plan, while conceptual questions may use L1. Continuing interrupted research or synthesis finishes the unapproved Plan first. Explicit Plan Off remains effective. Planning follows execution boundaries and treats Todo maintenance as a continuing constraint.

Todo, Manager, Plan and independent review use the Admin output allowance. Independent review can recall complete frozen blackboard reports and file bodies. Control observations remain separate from product evidence, and valid audit caches survive continuation. Scripts and tests execute again; direct source reads retain caching.

Verification uses real DeepSeek calls, native task loops, file tools, Python tests and temporary HTTP services. See the [verification report](../docs/l3_l4_todo_verification_20261031.md) for results and intermediate failures. Production configuration, evolved versions, signatures and Canary state were preserved. GitHub Actions was not triggered.

L3+ execution without Plan now requires model-authored Todo tracking for each acting role before side effects. Plan modes keep the approved graph. Finish paths check missing tracking, unapproved plans and open work, route repairs to the actual owner, and finalize idempotently. An unrelated successful read cannot clear a failed test.

## 日本語

WebUI、IDE、Liquid Kernel が共用する実行基盤を強化しました。L3/L4 の Todo 修正では ID と担当者を保持し、実際に保存する全体グラフを審査します。他担当のタスク復元要求と所有権エラーの競合を解消しました。実行中の利用者の変更は未完了ステップと受入条件に反映でき、完了には実証を必要とします。

Plan 承認は Admin 上限内で意味分類のレベルを保持します。L4 完了後の開発依頼は新規 L3/L4 Plan に進み、概念的な質問は L1 に戻れます。調査・合成中断後の継続では未承認 Plan を先に完成させます。明示した Plan Off は維持します。計画は実行時の段階制約に従い、Todo 管理を全段階共通の制約として扱います。

Todo、Manager、Plan、独立審査の出力枠を Admin 設定に合わせました。独立審査は凍結したブラックボード報告とファイルの全文を検索できます。制御操作は成果物の証拠と分離し、有効な審査キャッシュは継続後も保持します。スクリプトとテストは再実行し、直接ソース読み取りはキャッシュします。

実 DeepSeek 呼出し、標準タスクループ、ファイルツール、Python テスト、実 HTTP サービスで検証しました。結果と中間失敗は[検証報告](../docs/l3_l4_todo_verification_20261031.md)を参照してください。運用設定、進化版、署名、Canary は変更せず、GitHub Actions は起動していません。

Plan なしの L3 以上では副作用の前に担当者自身の Todo をモデルが作成します。Plan モードは承認済みグラフを維持します。終了経路は Todo 欠落・未承認計画・未完了作業を確認し、実担当者へ修正を戻します。無関係な読み取り成功は失敗テストを解消せず、完了処理は冪等です。

## 验证 / Verification / 検証

四种真实执行模式全部通过，并在 Agent 外独立复跑脚本和各 2 个测试；完成 L4 后的新开发需求通过新 L3 Plan，随后概念问答进入 L1、无 Todo。追加产物与 9 个测试独立复跑通过。Python 3.10/3.13 全量各 1064 passed、11 skipped、340 subtests；3.9/3.11/3.12 相关功能各 170 passed。Ruff 与 68 模块拆分自检通过，unclassified=0。

All four real execution modes passed, followed by independent script/test reruns. Completed L4 work accepted a new development request through a fresh L3 Plan, then routed a simple question to L1 without Todos. Full Python 3.10/3.13 regression: 1064 passed, 11 skipped and 340 subtests each; focused 3.9/3.11/3.12: 170 passed each. Ruff and the 68-module split self-check passed with zero unclassified statements.

4 種類の実行モードが実タスクを完了し、スクリプトとテストを独立に再実行しました。L4 完了後の開発依頼は新しい L3 Plan を完了し、その後の単純な質問は Todo なしの L1 に進みました。Python 3.10/3.13 は各 1064 passed、11 skipped、340 subtests、3.9/3.11/3.12 の関連回帰は各 170 passed。Ruff と 68 モジュールの分割検証も通過し、未分類は 0 です。
