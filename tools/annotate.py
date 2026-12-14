"""添付スクリーンショットに番号付きの注釈を描き込む。

使い方（リポジトリ直下で実行）:
    .venv\\Scripts\\python.exe tools\\annotate.py

画面が変わったときは images/chat_view_original.png を差し替え、MARKS の座標を直して再実行する。
番号は guide.md の「画面の見方」の表と対応している。番号を変えたら表も直すこと。
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent / "images"
SRC = BASE / "chat_view_original.png"
OUT_FULL = BASE / "chat_view_annotated.png"
OUT_PANEL = BASE / "chat_panel_annotated.png"

# 番号: (左, 上, 右, 下)  元画像（1381x768）の座標
MARKS = {
    1: (930, 9, 975, 30),        # タイトルバーのチャット切り替え
    2: (1258, 37, 1290, 58),     # 新しいチャット（＋）
    3: (1295, 37, 1315, 58),     # その他の操作（…）
    4: (1326, 37, 1346, 58),     # 最大化
    5: (660, 66, 880, 87),       # 戻る / セッション名
    6: (1350, 66, 1370, 87),     # セッション一覧の表示切り替え
    7: (730, 160, 1355, 225),    # 送った依頼
    8: (676, 262, 935, 281),     # 実行の要約（時間、ステップ数、変更行数）
    9: (676, 295, 1362, 470),    # 応答本文
    10: (668, 618, 766, 639),    # 成果物
    11: (668, 645, 1362, 712),   # チャット入力欄
    12: (674, 686, 694, 706),    # コンテキストの追加（＋）
    13: (700, 686, 815, 706),    # モデルの選択
    14: (1289, 686, 1309, 706),  # カスタマイズを開く（オレンジの点は注意が必要な項目）
    15: (1314, 686, 1333, 706),  # 音声入力
    16: (1338, 686, 1357, 706),  # 送信
    17: (673, 716, 722, 736),    # 対話型 / Autopilot
    18: (733, 716, 782, 736),    # 権限レベル
    19: (1338, 716, 1357, 736),  # 処理中の表示
    20: (1217, 742, 1238, 762),  # ステータスバーの Copilot
    21: (784, 716, 803, 736),    # リモート接続を許可する
}
# 中に別の番号を含む領域は細い線で描く
CONTAINERS = {7, 9, 11}
PANEL_BOX = (655, 0, 1381, 768)
COLOR = (220, 30, 30)


def load_font(size):
    for name in ("arialbd.ttf", "seguisb.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_marks(im, scale):
    d = ImageDraw.Draw(im)
    r = int(9 * scale)
    font = load_font(int(12 * scale))
    for n, (x0, y0, x1, y1) in MARKS.items():
        box = [v * scale for v in (x0, y0, x1, y1)]
        width = max(1, int((1 if n in CONTAINERS else 2) * scale))
        d.rectangle(box, outline=COLOR, width=width)
    # 枠を描き終えてから番号を重ねる（番号が枠で隠れないように）
    for n, (x0, y0, _, _) in MARKS.items():
        cx, cy = x0 * scale, y0 * scale
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COLOR, outline="white")
        d.text((cx, cy), str(n), fill="white", font=font, anchor="mm")
    return im


def main():
    src = Image.open(SRC).convert("RGB")
    draw_marks(src.copy(), 1).save(OUT_FULL)
    scale = 2
    big = src.resize((src.width * scale, src.height * scale), Image.LANCZOS)
    draw_marks(big, scale)
    panel = big.crop([v * scale for v in PANEL_BOX])
    panel.save(OUT_PANEL)
    print(f"saved: {OUT_FULL.name}, {OUT_PANEL.name}")


if __name__ == "__main__":
    main()
