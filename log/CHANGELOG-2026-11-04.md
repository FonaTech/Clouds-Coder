# Liquid Kernel · 2026-11-04

## 中文

CI 超时勘误：区分配置时限与网络剩余时限；使用可控时钟验证请求准备扣减和主/辅线程隔离，并检查截止时间耗尽时不发出网络请求。

CI 勘误：权限测试现按沙箱后端区分宿主路径与 /workspace、私有 /tmp，并固定覆盖五种后端的路径约定。运行时代码不变。

加强普通任务和应用共用的执行路径：先理解目标、当前状态及完整技能规程，再提交可执行 Todo。准备可持续多轮，缺少必要选择时先询问；资料已充分时不强迫读取。Plan 不再把研究轮数当成准备完成，独立上下文收到用户澄清答复和当前准备判断，避免将已经解决的问题重新列成阻塞阶段。思考兼容重试不强制建表，不从用户目标机械生成清单。

修复应用的合法 `/workspace/.application_skills` 读取被拒、嵌套 cwd 错映射和任务缓存写入宿主目录等问题。只为当前已选技能提供保留相对布局的校验副本，脚本保持原样、目录允许新缓存；全局技能与发布快照仍受保护。普通任务自动发现技能、长规程读取、全归档压缩及重载后续接都有真实任务记录。审核中的 Python 数值比较不再被当作 shell 重定向，真实写入仍会拦截。

## English

CI timeout correction: distinguish configured and remaining timeouts; controlled-clock tests verify preparation cost, thread isolation and refusal to send after deadline exhaustion.

CI correction: permission tests now distinguish host paths from sandbox /workspace and private /tmp, with fixed path-contract coverage for five backends. Runtime code is unchanged.

The shared application and ordinary-task execution path now commits executable Todos after understanding the goal, current state and complete selected workflows. Preparation may span several turns; material choices require clarification, while sufficient supplied context can proceed directly. Plan research uses explicit semantic readiness rather than a read or round count. Its separate context receives clarification replies and the current preparation assessment. Thinking compatibility retries preserve preparation actions instead of forcing or fabricating a checklist.

Correct application source reads, nested workspace mapping and task-local caches allow unchanged selected scripts to run with their relative resource layout intact. Global and published sources remain protected. Real tasks cover automatic skill discovery, long workflows, full-archive compaction and continuation after reload. Numeric comparisons in reviewer Python commands no longer look like shell redirection; actual writes remain blocked.

## 日本語

CI timeout 訂正：設定値と残り時間を分け、制御可能な時計で準備時間の減算・スレッド間の独立性・期限切れ後の送信拒否を検証します。

CI 訂正：権限テストでホストのパスと sandbox 内の /workspace・専用 /tmp を区別し、5 種類の backend のパス規約を固定して検証します。実行コードの変更はありません。

アプリと通常タスクの共通実行経路は、目標・現状・選択したスキルの完全な手順を理解してから Todo を確定します。準備は複数ターン継続でき、必要な選択はユーザーへ確認し、十分な情報があれば直接進めます。Plan は調査回数ではなく明示的な準備判断を使い、独立コンテキストへ確認への回答と現在の判断を渡します。思考モデルの互換性再試行でも Todo を強制・捏造しません。

アプリの正当なソース読み取り、入れ子 cwd の変換、タスク内キャッシュを修正しました。選択したスクリプトは相対配置を保つ検証済みコピーで変更せず実行し、公開元とグローバルスキルを保護します。自動スキル発見、長い手順、全履歴保存を伴う圧縮、再読込後の継続を実タスクで検証しました。Reviewer の Python 数値比較を shell リダイレクトと誤認しなくなり、実際の書き込みは引き続き拒否します。

[Verification / 验证 / 検証](../docs/skills_permissions_verification_20261104.md)。本次强化共用宿主执行逻辑；能力版本 19、评分协议 2 与现存自主进化内核产物保持原有契约。
