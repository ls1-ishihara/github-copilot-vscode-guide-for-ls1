# VS Code で GitHub Copilot を使う：社内共有資料

VS Code の GitHub Copilot をこれから使う人（非エンジニアを含む）に配るための資料です。チャット画面の各部品の意味、依頼の仕方、安全な使い方を説明しています。

- 版: v1.1
- 最終確認日: 2026-12-14（VS Code 1.150.0、Windows）

## 読む順番

1. [guide.md](guide.md)：本体。画面の見方から FAQ まで
2. [examples/making_this_guide.md](examples/making_this_guide.md)：実例。この資料を Copilot で作った手順

## ファイル構成

| パス | 内容 |
|---|---|
| `guide.md` | 本体 |
| `examples/` | 実際の使用例 |
| `images/chat_view_original.png` | 注釈を入れる前の公開用スクリーンショット |
| `images/chat_view_annotated.png`、`images/chat_panel_annotated.png` | 番号付きの注釈を入れた画像 |
| `tools/annotate.py` | 注釈画像を作るスクリプト |
| `sources.md` | 出典一覧、画面の表示名の確認結果、公式ドキュメントで確認できなかったこと |
| `CHANGELOG.md` | 改訂履歴 |
| `maintenance/review_checklist.md` | 次回の見直し項目 |
| `maintenance/update_procedure.md` | 更新手順 |

## 更新するとき

[maintenance/update_procedure.md](maintenance/update_procedure.md) の手順に従ってください。日本語の文章は [文書ルール](japanese_writing_rules/writing_rules.md) に沿って書きます。

公開用スクリーンショットでは、ローカルパス、ユーザー名、作業内容を伏せています。会話は操作説明用の例に差し替えています。
