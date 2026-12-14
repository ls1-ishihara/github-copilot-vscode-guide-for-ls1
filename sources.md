# 出典一覧

[guide.md](guide.md) の説明の根拠にした公式ドキュメントです。確認日はすべて 2026-12-14 です。見直しのときは、各ページの記述と guide.md の該当章を照合してください。

## VS Code（code.visualstudio.com）

| ページ | 主な内容 | guide.md の章 |
|---|---|---|
| [Work with chat messages and responses](https://code.visualstudio.com/docs/chat/chat-overview) | 送信、実行中の追加指示（Add to Queue、Steer with Message、Stop and Send）、`#`、`/`、`!`、画像の添付 | 2、4 |
| [Use the Chat view](https://code.visualstudio.com/docs/agents/run/chat-view) | チャットビューの構成、Session Target・Agent・Language model・Permissions、レイアウト、ショートカット | 2、10 |
| [Choose an agent harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses) | Copilot、Local（2027 年 2 月に削除予定）、Claude、Codex、Cloud。Ask、Agent、Plan | 2 |
| [Manage approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals) | 手動、支援、すべて許可。Allow Once、In this Session、Always Allow。Autopilot、サンドボックス | 2、8 |
| [Automatic model selection](https://code.visualstudio.com/docs/agent-customization/automatic-model-selection) | Auto、Copilot Fusion（Standard、High、Max） | 2 |
| [AI settings reference](https://code.visualstudio.com/docs/agents/reference/ai-settings) | `chat.defaultConfiguration` の mode（interactive、plan、autopilot）と approvals | 2 |
| [Planning](https://code.visualstudio.com/docs/agents/run/planning) | `/plan`、計画の承認 | 3 |
| [Add context to chat](https://code.visualstudio.com/docs/chat/copilot-chat-context) | Add Context（＋）の項目、Screenshot Window | 2、4 |
| [Review and revert agent changes](https://code.visualstudio.com/docs/agents/run/review-code-edits) | Keep、Undo、Restore Checkpoint | 5 |
| [Manage agent sessions](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions) | セッション一覧、Archive、Delete、`/compact`、`/clear` | 5 |
| [Inline chat](https://code.visualstudio.com/docs/chat/inline-chat) | Ctrl+I、ターミナルのインラインチャット、Quick Chat | 6 |
| [AI-powered suggestions](https://code.visualstudio.com/docs/editing/ai-powered-suggestions) | 入力中の提案、次の編集の提案、オフにする方法 | 6 |
| [Agent tools](https://code.visualstudio.com/docs/agents/run/tools) | Configure Tools は Local のみ。Copilot では Chat: Open Customizations の Tools | 2 |
| [Voice](https://code.visualstudio.com/docs/configure/accessibility/voice) | 音声入力（ディクテーション）、Voice Mode | 2 |
| [Agent customization](https://code.visualstudio.com/docs/agent-customization/overview) | カスタム指示、スキル、カスタムエージェント、MCP。Agent Customizations エディター（Open Customizations） | 2、7 |
| [Run and manage remote agent sessions](https://code.visualstudio.com/docs/agents/run/remote-agent-sessions) | Remote Connections（アンテナのアイコン）、GitHub Environments、Dev Tunnels、Off で停止、共有される範囲と注意 | 2、8 |
| [Agent sandboxing](https://code.visualstudio.com/docs/agents/run/agent-sandboxing) | サンドボックス | 8 |
| [Troubleshooting FAQ](https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq) | サインイン、応答しないときの確認、ログ | 9 |
| [Manage AI settings (enterprise)](https://code.visualstudio.com/docs/enterprise/manage-ai-settings) | 管理者による制限 | 1、9 |
| [Default keyboard shortcuts](https://code.visualstudio.com/docs/reference/default-keybindings) | Windows のキー割り当て | 10 |

## GitHub（docs.github.com）

| ページ | 主な内容 | guide.md の章 |
|---|---|---|
| [Content exclusion](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion) | 特定ファイルを Copilot から除外する設定と、その限界 | 8 |
| [Finding public code that matches suggestions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/find-matching-code) | 公開コードと一致する提案 | （未使用。次回検討） |
| [Billing for individuals](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing) | AI クレジット、月ごとのリセット | 1、9 |
| [GitHub Trust Center](https://github.com/trust-center) | データの扱い | 8 |

## 画面の表示名の確認

公式ドキュメントに画面の表示名が載っていない部品は、VS Code 1.150.0 本体と日本語言語パックに含まれる表示文字列で確認しました（2026-12-14）。

| 部品 | 英語の表示名 | 日本語の表示名 | 補足 |
|---|---|---|---|
| ⑭ 格子のアイコン | Open Customizations | カスタマイズを開く | 設定 `chat.customizations.showInChatInput`（既定はオン）で入力欄に表示される。オレンジの点は、移行が必要なカスタマイズ（Migrations Available／移行可能）か、サインインが必要な MCP サーバーがあるときに付く |
| ㉑ 電波塔のアイコン | Allow Remote Connections | リモート接続を許可する | オフのときのホバーは「他のマシンおよび vscode.dev/agents からの接続を許可する」。Agent Host で動くセッションでだけ表示される |

## 公式ドキュメントで確認できなかったこと

| 項目 | 状況 | guide.md での扱い |
|---|---|---|
| ⑰ の日本語表示「対話型」 | 設定値 `interactive` と対応すると判断。画面上の英語名は未確認 | 「対話型（Interactive）」と記載 |
| ⑩「N 件の成果物」の表示 | Artifacts の説明はあるが、この表示そのものの説明は見つからない | 画面から読み取れる範囲で説明 |
| `#codebase`、`#fetch` | Copilot ハーネスでの名前が未確認 | `#` を入力して候補を見るよう案内 |
