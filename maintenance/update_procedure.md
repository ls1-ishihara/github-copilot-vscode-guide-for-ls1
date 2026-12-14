# 更新手順

この資料を見直して更新するときの手順です。Copilot に任せる場合は、この手順をそのまま依頼文に貼り付けて使えます。

## 依頼例

```text
maintenance/update_procedure.md の手順に従って、資料を更新してください。
最新のスクリーンショットを添付します。
```

## 手順

1. 情報を集める。
   - [review_checklist.md](review_checklist.md) の「未解決の項目」を読む。
   - [sources.md](../sources.md) の各ページを開き、guide.md の該当章と記述が合っているかを確かめる。
   - VS Code の更新情報（[リリースノート](https://code.visualstudio.com/updates)）で、チャットに関する変更を探す。
2. 画面を確認する。
   - 新しいスクリーンショットを撮り、元の画像と部品の位置や名前が違うかを見る。
   - 名前の分からない部品は、マウスを重ねて表示される名前を記録する。ホバーで分からないときは、VS Code 本体と日本語言語パックに含まれる表示文字列を Copilot に調べさせる（[sources.md](../sources.md) の「画面の表示名の確認」）。
3. 画面が変わっていたら、注釈画像を作り直す。
   1. ローカルパス、ユーザー名、公開できない作業内容が写っていないか確認する。写っていれば、画像自体を不透明な塗りつぶしで加工してから、公開用の画像を `images/chat_view_original.png` に上書きする。加工前の画像は Git に追加しない。
   2. [tools/annotate.py](../tools/annotate.py) の `MARKS` の座標を直す。番号を増やしたり減らしたりした場合は、guide.md の「2. 画面の見方」の表も直す。
   3. リポジトリ直下で次のコマンドを実行する。

      初回は、Python が使える環境で `.venv` を作り、画像処理に使う Pillow を入れます。

      ```powershell
      py -m venv .venv
      .venv\Scripts\python.exe -m pip install Pillow
      ```

      ```powershell
      .venv\Scripts\python.exe tools\annotate.py
      ```

   4. 生成された 2 枚の画像を開き、番号の位置がずれていないか確かめる。
4. 本文を直す。
   - [文書ルール](../japanese_writing_rules/writing_rules.md) を読んでから書く。
   - 公式ドキュメントで確認できない内容は、推測で書かずに「未確認」と書き、review_checklist.md に足す。
   - 文体だけの修正と、事実の訂正を分けて記録する。
5. 記録を更新する。
   - guide.md と README.md の「最終確認日」と確認環境を更新する。
   - sources.md の確認日と、確認できなかったことの表を更新する。
   - review_checklist.md の状況を更新する。
   - [CHANGELOG.md](../CHANGELOG.md) に新しい版を書く。事実の訂正は、文体の修正と分けて書く。
6. 仕上げを確認する。
   - Markdown のプレビュー（Ctrl+Shift+V）で、画像とリンクが表示されるかを確かめる。
   - 文書ルールの「渡す前に」に沿って読み返す。

## 版の付け方

| 変更 | 版の上げ方 | 例 |
|---|---|---|
| 章の追加、画面の作り直しなど大きな変更 | 小数点の左を上げる | v1.0 → v2.0 |
| 説明の追加や訂正、リンクの修正 | 小数点の右を上げる | v1.0 → v1.1 |
