# Clouds Coder 2026.12.5

- 提高连续工具轮的提示词缓存复用，减少重复 prefill，保留当前任务状态和验证证据。
- Reuse more of the prompt across tool rounds while preserving current task state and verification evidence.
- ツール実行間でプロンプトを再利用しやすくし、現在のタスク状態と検証の根拠を保持します。

- 修复首次 Todo 建表反复撞上技能阅读门槛、Todo 状态简写被当成标题，以及 IDE 命令卡停留在 Running 的问题。
- Correct initial Todo workflow gating, preserve titles during ID-keyed status updates, and finish IDE command cards when a result arrives.
- Todo の初回作成、ID による状態更新、IDE のコマンドカードの終了表示を修正しました。

- Todo 建立前允许 `command -v`、带引号搜索和连续只读探测。一次被暂缓的写入仍允许同轮的只读动作完成。
- WebUI 保留已加载的 HTML 预览，状态轮询只在文件版本变化时更换 iframe。
- 协作测试在清理临时目录前等待会话索引线程完成写入，修复 GitHub CI #298 的清理竞态。

[更新日志 / Changelog / 変更履歴](./log/CHANGELOG-2026-12-05.md) · [CI 验证记录 / CI results](./CI-VERIFICATION.md)

---

# Liquid Kernel · 2026-11-04

## 中文

CI 超时勘误：区分配置时限与网络剩余时限；使用可控时钟验证请求准备扣减和主/辅线程隔离，并检查截止时间耗尽时不发出网络请求。

CI 勘误：权限测试按沙箱后端区分宿主路径与 /workspace、私有 /tmp，并固定覆盖五种后端的路径约定。运行时代码不变。

加强普通任务和应用共用的执行路径：先理解目标、当前状态及完整技能规程，再提交可执行 Todo。准备可持续多轮，缺少必要选择时先询问；资料已充分时不强迫读取。Plan 不再把研究轮数当成准备完成，独立上下文收到用户澄清答复和当前准备判断，避免将已经解决的问题重新列成阻塞阶段。思考兼容重试不强制建表，不从用户目标机械生成清单。

修复应用的合法 `/workspace/.application_skills` 读取被拒、嵌套 cwd 错映射和任务缓存写入宿主目录等问题。只为当前已选技能提供保留相对布局的校验副本，脚本保持原样、目录允许新缓存；全局技能与发布快照仍受保护。普通任务自动发现技能、长规程读取、全归档压缩及重载后续接都有真实任务记录。审核中的 Python 数值比较不再被当作 shell 重定向，真实写入仍会拦截。

## English

CI timeout correction: distinguish configured and remaining timeouts; controlled-clock tests verify preparation cost, thread isolation and refusal to send after deadline exhaustion.

CI correction: permission tests distinguish host paths from sandbox /workspace and private /tmp across five backend contracts. Runtime code is unchanged.

The shared application and ordinary-task execution path now commits executable Todos after understanding the goal, current state and complete selected workflows. Preparation may span several turns; material choices require clarification, while sufficient supplied context can proceed directly. Plan research uses explicit semantic readiness rather than a read or round count. Its separate context receives clarification replies and the current preparation assessment. Thinking compatibility retries preserve preparation actions instead of forcing or fabricating a checklist.

Correct application source reads, nested workspace mapping and task-local caches allow unchanged selected scripts to run with their relative resource layout intact. Global and published sources remain protected. Real tasks cover automatic skill discovery, long workflows, full-archive compaction and continuation after reload. Numeric comparisons in reviewer Python commands no longer look like shell redirection; actual writes remain blocked.

## 日本語

CI timeout 訂正：設定値と残り時間を分け、制御可能な時計で準備時間の減算・スレッド間の独立性・期限切れ後の送信拒否を検証します。

CI 訂正：ホストと sandbox 内のパスを区別し、5 種類の backend と専用 /tmp の規約を検証します。実行コードの変更はありません。

アプリと通常タスクの共通実行経路は、目標・現状・選択したスキルの完全な手順を理解してから Todo を確定します。準備は複数ターン継続でき、必要な選択はユーザーへ確認し、十分な情報があれば直接進めます。Plan は調査回数ではなく明示的な準備判断を使い、独立コンテキストへ確認への回答と現在の判断を渡します。思考モデルの互換性再試行でも Todo を強制・捏造しません。

アプリの正当なソース読み取り、入れ子 cwd の変換、タスク内キャッシュを修正しました。選択したスクリプトは相対配置を保つ検証済みコピーで変更せず実行し、公開元とグローバルスキルを保護します。自動スキル発見、長い手順、全履歴保存を伴う圧縮、再読込後の継続を実タスクで検証しました。Reviewer の Python 数値比較を shell リダイレクトと誤認しなくなり、実際の書き込みは引き続き拒否します。

[Verification / 验证 / 検証](./docs/skills_permissions_verification_20261104.md)。本次强化共用宿主执行逻辑；能力版本 19、评分协议 2 与现存自主进化内核产物保持原有契约。

---

# Liquid Kernel · 2026-11-01

## 中文

统一普通 WebUI/IDE 的 L3/L4 Todo、Plan 与结束流程。无 Plan 的 single/multi 任务由模型在副作用前建立待办；Plan 任务保持已审批的分步图。执行中修订保留 ID 和同伴条目，独立审核可查完整工具证据及冻结黑板全文。finish 阻止缺清单、未审批、未完工作和过期验证，按实际负责人派回，并防止重复结束。L4 完成后的新开发需求重新进入 L3/L4 Plan，简单问答仍可 L1；未完成任务继承旧等级，Admin 上限和手动选择继续优先。

## English

Ordinary WebUI and IDE share corrected L3/L4 Todo, Plan and finish behavior. Model-authored tracking precedes side effects without Plan; Plan modes retain the approved graph. Revisions preserve IDs and peers, and independent review can recall complete tool observations and frozen blackboard reports. Finish rejects missing tracking, unapproved plans, open work and stale checks, routes to the actual owner, and finalizes once. New development after completed L4 work receives a fresh L3/L4 Plan; simple questions may use L1. Active tasks retain their level, with Admin ceilings and manual choices preserved.

## 日本語

通常 WebUI/IDE の L3/L4 Todo、Plan、終了処理を共通修正しました。Plan なしでは副作用の前にモデルが Todo を作成し、Plan ありでは承認済みグラフを保持します。修正時は ID と他担当者の項目を維持し、独立審査はツール出力と凍結した報告の全文を参照できます。終了時は Todo 欠落、未承認、未完了、古い検証を確認し、実担当者へ戻して一度だけ完了します。L4 完了後の開発依頼は新規 L3/L4 Plan、単純な質問は L1 に進めます。進行中のレベル継承、Admin 上限、手動選択を維持します。

4 real execution modes passed / 四种真实模式通过 / 実 4 モード通過。Python 3.10/3.13: 1064 passed, 11 skipped, 340 subtests each. [Verification / 验证 / 検証](./docs/l3_l4_todo_verification_20261031.md)。Framework capability 19 and scoring protocol 2 remain unchanged.

---

# Liquid Kernel · 2026-10-31

## 中文

普通对话与 IDE 的任务分级改为默认经过语义路由，本地复杂度预筛仅提供提示。IDE 的路径、活动文件和附件元信息不再进入用户意图分级。自动判级统一受 Admin 上限约束，包含续接与缓存策略；手动指定等级继续优先。未完成任务继承旧等级，完成或终止后重新判级并清除旧 Plan/Todo 锁。修复 ABORTED 被规范化为初始化状态的问题，保留前一任务摘要和证据记忆。L1 执行提示、工具和思考强度策略未改动。[验证报告](./docs/semantic_routing_verification_20261031.md)。

修复重启丢失进化策略及模型指纹变化阻断服务启动的问题。Liquid Kernel 的持久化配置是运行策略的来源；旧 Admin 默认值与自动生成的重启参数不再覆盖它。实时保存策略会同步启动配置中的对应字段，保留其他草稿设置。显式 CLI 参数和用户刻意修改的重启策略仍可覆盖保存值。

重复指定相同模式不再重置自定义周期或增加配置版本。失效的模型绑定只阻止新的评测；服务与 Admin 页面继续可用，保留已有策略和 Canary。刷新模型并保存后清除过期诊断。模型所有权、禁用状态与指纹校验仍在新任务启动时执行。

Canary 保留版本、部署编号、阶段、计时与数据库观测数据。后台每 30 秒依照原门槛检查已有证据；即使模型配置失效或暂时没有新任务，重启后也可继续等待、推进与部署。回归限制、样本门槛、24／48 小时等待时间及独立复跑门槛保持不变。用户显式关闭、拒绝或紧急停止仍按原逻辑回退。

本次修改已内嵌到单文件入口，框架能力版本仍为 19、评分协议仍为 2；评分含义、签名与进化产物保留。验证包括三次真实进程启动、HTTP 健康检查、新任务安全拦截、跨重启 Canary 推进与数据库一致性。详见[验证报告](./docs/kernel_restart_verification_20261031.md)。

## English

Ordinary chat and IDE now use semantic task-level routing; the local complexity pre-screen supplies hints only. IDE workspace metadata is excluded from intent classification. The Admin automatic ceiling also covers continuation and cached policies, while explicit user levels remain authoritative. Unfinished tasks retain their level; completed or aborted tasks receive a fresh classification and release old Plan/Todo locks. ABORTED now survives normalization. Prior-task summaries and evidence memory remain available. L1 execution prompts, tools, and effort policy are unchanged. See [verification](./docs/semantic_routing_verification_20261031.md).

Saved Liquid Kernel policy now survives ordinary and Admin restarts. Stale defaults and generated restart arguments cannot replace it with Off. Live saves synchronize the relevant startup fields while preserving unrelated drafts. Explicit CLI flags and deliberate Admin restart changes remain authoritative.

Reapplying the same mode preserves its custom schedule and configuration revision. Invalid model bindings block new evaluations while HTTP startup, Admin access and an existing Canary continue. Refreshing and saving the model clears stale diagnostics; ownership, disabled-account and fingerprint checks remain enforced for new runs.

Canary keeps its version, deployment ID, stage, timer and durable observations. A 30-second monitor evaluates existing evidence without inventing task results or calling a model. Regression checks, sample requirements, 24/48-hour waits and independent confirmation gates remain intact. Explicit Off, rejection and emergency stop retain rollback behavior.

The single-file entrypoint includes these fixes. Framework capability 19 and scoring protocol 2 remain unchanged, preserving scores, signatures and evolved artifacts. Verification includes three real process boots, HTTP readiness, safe rejection of new runs and Canary resumption. See the [verification report](./docs/kernel_restart_verification_20261031.md).

## 日本語

通常チャットと IDE は意味に基づくタスク分類を使い、ローカル複雑度判定は補助情報だけを提供します。IDE の作業領域メタデータを意図分類から分離しました。Admin の自動分類上限は継続・キャッシュにも適用し、明示指定のレベルを優先します。未完了タスクはレベルを継承し、完了・中止後は再分類して古い Plan/Todo の制約を解除します。ABORTED の正規化を修正し、前タスクの要約と証拠メモリーを保持します。L1 実行プロンプト、ツール、推論強度は変更しません。[検証](./docs/semantic_routing_verification_20261031.md)。

保存済み Liquid Kernel ポリシーを通常起動と Admin 再起動で継承します。古い既定値や自動生成の起動引数で Off に戻る問題を修正しました。保存時は関連する起動設定だけを同期し、他の下書きを保持します。明示 CLI と利用者が意図して変更した再起動設定は引き続き適用します。

同じモードの再指定で独自スケジュールやリビジョンを変更しません。モデル設定が無効でも HTTP と Admin を起動し、既存 Canary を保持します。新規評価では所有権、無効化状態、指紋を検証します。モデルを更新して保存すると古い診断を解除します。

Canary の版、配置 ID、段階、時刻、観測値を永続化し、30 秒ごとの確認で再開します。実測の追加やモデル呼出しをせず、既存の証拠を使います。回帰基準、必要標本数、24/48 時間の待機、独立再実行の条件は保持します。明示 Off、却下、緊急停止時のロールバックも維持します。

修正は単一ファイルに内蔵します。能力 19 と評価プロトコル 2 を維持し、得点、署名、進化成果物を保持します。実プロセスの 3 回起動、HTTP 準備確認、新規評価の安全な拒否、Canary 再開を検証します。[検証報告](./docs/kernel_restart_verification_20261031.md)を参照してください。
