# Welcome panel on reload · Held-back Todo calls · Network change notice · 2026-11-29

## English

Reloading the page in a session that already has messages no longer flashes the welcome panel ("What should we do today?" and the example cards) over the conversation. For about 400 ms after a reload the page has not yet restored the session, and the panel used to show during that gap. It now waits until the session list has loaded and the last session has been restored. A new or empty session still shows the panel.

During L2 Todo preparation, tool calls with side effects are held until the Todo list exists. The note about them used to reach the chat as raw text in a user bubble, starting with `<single-no-plan-todo-bootstrap-dropped>`. It is now a card titled "Held Until the Todo List Exists" that lists each held call with its tool, its command and the reason, in English, Simplified Chinese, Traditional Chinese and Japanese. Sessions saved before this change show the same card with the original text under Details. The model receives the same note as before, and the note no longer counts as a message the user wrote.

For shell commands the reason names the part that blocked the call, for example `install can change files` or `xargs is not on the read-only command list`. The model sees this reason too. Read-only commands such as `ls … 2>/dev/null | head` still run during preparation.

When the network under an open LAN connection goes away, for example after a Wi-Fi reconnect, sleep and wake, or a DHCP or VPN change, macOS ends the connection with `OSError: [Errno 49] Can't assign requested address`. The server printed a full traceback for each such connection. It now drops the connection quietly and re-checks the LAN address after 1, 5, 15, 30 and 60 seconds. When the address has changed, it prints one English notice with the old and new address and each service's new URL and port. If the address is unchanged, a single line says so, at most once a minute. A server bound to a fixed `--host` is told to restart with the new address, and a loopback-only server prints nothing. Linux and Windows report the same failure with other codes, which are handled the same way.

## 中文

在已有消息的会话中刷新页面时，欢迎页（“今天要做什么？”和示例卡片）不再在对话上闪现。刷新后约 400 ms 内页面尚未恢复会话，之前欢迎页会在这段时间显示。现在它会等到会话列表加载完成、上次的会话恢复之后再判断。新会话和空会话仍然显示欢迎页。

L2 Todo 准备阶段中，有副作用的工具调用会暂缓到 Todo 列表建立之后。关于这些调用的提示之前以原始文本出现在用户气泡里，开头是 `<single-no-plan-todo-bootstrap-dropped>`。现在它显示为“等待 Todo 列表建立”卡片，逐条列出被暂缓调用的工具、命令和原因，提供英文、简体中文、繁体中文和日文。此次修改之前保存的会话显示同样的卡片，原始文本放在“详细内容”中。模型收到的提示与之前相同，这条提示也不再被当作用户本人写的消息。

对 shell 命令，原因会指出拦下调用的部分，例如 `install can change files` 或 `xargs is not on the read-only command list`。模型同样能看到这个原因。`ls … 2>/dev/null | head` 这类只读命令在准备阶段照常运行。

已打开的局域网连接所在的网络消失时，例如 Wi-Fi 重连、睡眠唤醒或 DHCP、VPN 变化，macOS 会以 `OSError: [Errno 49] Can't assign requested address` 结束该连接。之前服务器会为每个这样的连接打印完整的 traceback。现在它静默关闭连接，并在 1、5、15、30、60 秒后重新检测局域网地址。地址变化时打印一条英文提示，给出旧地址、新地址以及每个服务新的 URL 和端口。地址未变时只打印一行说明，每分钟最多一次。绑定到固定 `--host` 的服务器会提示用新地址重启，只监听本机回环地址的服务器不打印。Linux 和 Windows 以其他错误码报告同样的故障，处理方式相同。

## 日本語

メッセージのあるセッションでページを再読み込みしても、ようこそ画面（「今日は何をしますか？」と例のカード）が会話の上に一瞬表示されることはなくなりました。再読み込み後の約 400 ms はセッションがまだ復元されておらず、以前はその間にようこそ画面が表示されていました。現在はセッション一覧の読み込みと前回のセッションの復元を待ってから判断します。新しいセッションと空のセッションでは従来どおり表示されます。

L2 Todo の準備中、副作用のあるツール呼び出しは Todo リストができるまで保留されます。その通知は以前、`<single-no-plan-todo-bootstrap-dropped>` で始まる生のテキストとしてユーザーの吹き出しに表示されていました。現在は「Todo リスト作成まで保留」カードとして表示され、保留した呼び出しごとにツール、コマンド、理由を示します。英語、簡体字中国語、繁体字中国語、日本語に対応しています。この変更より前に保存したセッションでも同じカードが表示され、元のテキストは「詳細」に入ります。モデルが受け取る通知は以前と同じで、この通知はユーザー自身のメッセージとして扱われなくなりました。

シェルコマンドでは、呼び出しを止めた部分が理由に示されます。例は `install can change files` や `xargs is not on the read-only command list` です。この理由はモデルにも渡ります。`ls … 2>/dev/null | head` のような読み取り専用のコマンドは準備中も実行されます。

開いている LAN 接続の下のネットワークがなくなると（Wi-Fi の再接続、スリープからの復帰、DHCP や VPN の変更など）、macOS は `OSError: [Errno 49] Can't assign requested address` で接続を終了します。以前のサーバーはこうした接続ごとに traceback 全体を表示していました。現在は接続を静かに閉じ、1・5・15・30・60 秒後に LAN アドレスを再確認します。アドレスが変わった場合は、旧アドレスと新アドレス、各サービスの新しい URL とポートを英語の通知で 1 回表示します。変わっていない場合は 1 行だけ、最大で 1 分に 1 回表示します。固定の `--host` で待ち受けるサーバーには新しいアドレスでの再起動を案内し、ループバックだけで待ち受けるサーバーは何も表示しません。Linux と Windows では同じ障害が別のコードで報告され、同じように処理します。

## Verification / 验证 / 検証

The reload flash was checked on a sandbox server with a scripted model and Playwright Chromium. A session with 4 messages was reloaded 4 times while a MutationObserver recorded the panel's `hidden` attribute from page start. Before the fix the panel became visible at about 22 ms and hid again at about 425 ms on every reload. After the fix it stayed hidden through all 4 reloads. A new session showed the panel, and a reload on that empty session showed it once the session was restored at about 426 ms. The held-back card was drawn by the page's own message renderer for a new row with three held calls and for a saved row without call data.

The network notice was checked with unit tests that replace the address lookup: a change from 192.168.1.5 to 192.168.1.8 printed the new URL for each registered port, a second drop within a minute printed nothing, and a missing address, a fixed `--host` and a loopback-only server each gave their own result. A sandbox server started on 127.0.0.1 with the startup registration and answered `/api/config` with 200 and no traceback. Errno 49 itself was not reproduced on a real network change.

The full pytest suite on macOS passed on Python 3.10, 3.11 and 3.12 with 1167 passed, 11 skipped and 450 subtests each. Python 3.13 passed 1153 tests, 11 skipped and 446 subtests with `tests/test_evolution_integration.py` left out, as on 2026-11-28. ruff 0.15.11 passed, flake8 `--select=E9,F63,F7,F82` reported 0, and `node --check` accepted APP_JS and IDE_JS.

刷新闪现问题在沙箱服务器上用按脚本回复的模型和 Playwright Chromium 检查。一个含 4 条消息的会话刷新 4 次，同时用 MutationObserver 从页面开始记录欢迎页的 `hidden` 属性。修改前每次刷新欢迎页都在约 22 ms 显示，约 425 ms 后隐藏。修改后 4 次刷新中它一直保持隐藏。新建会话会显示欢迎页；在这个空会话上刷新，会话约 426 ms 恢复后欢迎页出现。暂缓卡片用页面自身的消息渲染函数绘制，分别测试了含三条暂缓调用的新记录和不含调用数据的旧记录。

网络提示用替换了地址检测的单元测试检查：地址由 192.168.1.5 变为 192.168.1.8 时，为每个登记的端口打印新 URL；一分钟内的第二次断开不打印；无地址、固定 `--host` 和只监听回环地址三种情况各自得到对应结果。沙箱服务器在 127.0.0.1 上带启动登记正常启动，`/api/config` 返回 200，无 traceback。errno 49 本身没有在真实的网络切换中复现。

macOS 上完整 pytest 套件在 Python 3.10、3.11、3.12 上各 1167 项通过、11 项跳过、450 个子测试通过。Python 3.13 在不含 `tests/test_evolution_integration.py` 时 1153 项通过、11 项跳过、446 个子测试通过，与 2026-11-28 相同。ruff 0.15.11 通过，flake8 `--select=E9,F63,F7,F82` 结果为 0，`node --check` 接受 APP_JS 与 IDE_JS。

再読み込み時の表示は、スクリプトで応答するモデルと Playwright Chromium を使い、サンドボックスサーバー上で確認しました。メッセージ 4 件のセッションを 4 回再読み込みし、ページ開始時から MutationObserver でようこそ画面の `hidden` 属性を記録しました。修正前は毎回約 22 ms で表示され、約 425 ms で消えていました。修正後は 4 回とも非表示のままでした。新しいセッションではようこそ画面が表示され、その空のセッションで再読み込みすると、約 426 ms でセッションが復元された後に表示されました。保留カードはページ自身のメッセージ描画関数で描き、保留した呼び出し 3 件を持つ新しい行と、呼び出しデータのない保存済みの行の両方を確認しました。

ネットワーク通知は、アドレス検出を置き換えた単体テストで確認しました。192.168.1.5 から 192.168.1.8 への変更では、登録した各ポートの新しい URL が表示されました。1 分以内の 2 回目の切断では何も表示されず、アドレスなし、固定の `--host`、ループバックのみの 3 つの場合もそれぞれの結果になりました。サンドボックスサーバーは起動時の登録を含めて 127.0.0.1 で起動し、`/api/config` は traceback なしで 200 を返しました。errno 49 そのものは実際のネットワーク切り替えでは再現していません。

macOS での pytest 全体は、Python 3.10・3.11・3.12 でそれぞれ 1167 件成功、11 件スキップ、サブテスト 450 件成功でした。Python 3.13 では 2026-11-28 と同じく `tests/test_evolution_integration.py` を除き、1153 件成功、11 件スキップ、サブテスト 446 件成功です。ruff 0.15.11 は通過し、flake8 `--select=E9,F63,F7,F82` は 0 件、`node --check` は APP_JS と IDE_JS を受け付けました。
