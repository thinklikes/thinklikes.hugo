"""系列封面產生器（白底極簡、固定版型，每篇只換標題、主色、圖示；預設「AI 省時小工具」，用 --series 換系列標籤）。

用法：
  python3 scripts/make_cover.py --num 2 --title "註冊 GitHub" --title "開啟兩步驟驗證" \
      --color 1f883d --icon lock --out content/posts/ai-tools/<slug>/feature.png

輸出 1200x630 PNG，檔名須為 feature.png，Congo 才會當成封面。
"""
import argparse
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
# 思源黑體 Bold（Noto Sans TC），SIL Open Font License 1.1
FONT = os.path.join(os.path.dirname(__file__), "fonts", "NotoSansTC-Bold.otf")
AVATAR = os.path.join(os.path.dirname(__file__), "cover-avatar.png")
SERIES = "AI 省時小工具"
SITE = "中年碼農的職場奇妙冒險"
INK = (31, 35, 40)
MUTED = (101, 109, 118)
LINE = (216, 222, 228)


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tint(c, a):
    """主色與白色混合，a=0 為白、a=1 為主色。"""
    return tuple(round(255 + (x - 255) * a) for x in c)


def icon_lock(d, cx, cy, c):
    d.rounded_rectangle([cx - 52, cy - 105, cx + 52, cy + 10], 52, outline=c, width=26)
    d.rounded_rectangle([cx - 85, cy - 30, cx + 85, cy + 110], 22, fill=c)
    d.ellipse([cx - 17, cy + 10, cx + 17, cy + 44], fill="white")
    d.rectangle([cx - 7, cy + 30, cx + 7, cy + 75], fill="white")


def icon_sticker(d, cx, cy, c):
    d.rounded_rectangle([cx - 95, cy - 95, cx + 95, cy + 95], 36, fill=c)
    d.polygon([(cx + 95, cy + 25), (cx + 25, cy + 95), (cx + 95, cy + 95)], fill="white")
    d.polygon([(cx + 95, cy + 25), (cx + 25, cy + 95), (cx + 45, cy + 45)], fill=tint(c, 0.45))
    d.ellipse([cx - 50, cy - 40, cx - 22, cy - 12], fill="white")
    d.ellipse([cx + 10, cy - 40, cx + 38, cy - 12], fill="white")
    d.arc([cx - 55, cy - 20, cx + 45, cy + 50], 20, 160, fill="white", width=12)


def icon_web(d, cx, cy, c):
    """瀏覽器視窗，裡面是 </>。"""
    d.rounded_rectangle([cx - 110, cy - 85, cx + 110, cy + 85], 22, fill=c)
    d.rounded_rectangle([cx - 92, cy - 42, cx + 92, cy + 67], 10, fill="white")
    for i in range(3):
        x = cx - 88 + i * 26
        d.ellipse([x, cy - 72, x + 15, cy - 57], fill="white")
    w = 14
    d.line([(cx - 30, cy - 12), (cx - 60, cy + 13), (cx - 30, cy + 38)], fill=c, width=w, joint="curve")
    d.line([(cx + 30, cy - 12), (cx + 60, cy + 13), (cx + 30, cy + 38)], fill=c, width=w, joint="curve")
    d.line([(cx + 12, cy - 22), (cx - 12, cy + 48)], fill=c, width=w)


def icon_menu(d, cx, cy, c):
    """圖文選單：兩列兩欄的格子。"""
    d.rounded_rectangle([cx - 105, cy - 80, cx + 105, cy + 80], 26, fill=c)
    w, h, g = 82, 56, 14
    x0 = cx - (2 * w + g) // 2
    y0 = cy - (2 * h + g) // 2
    for r in range(2):
        for k in range(2):
            x = x0 + k * (w + g)
            y = y0 + r * (h + g)
            d.rounded_rectangle([x, y, x + w, y + h], 10, fill="white")


def icon_chat(d, cx, cy, c):
    """聊天機器人：對話框加三個點。"""
    d.rounded_rectangle([cx - 110, cy - 85, cx + 110, cy + 65], 40, fill=c)
    d.polygon([(cx - 60, cy + 55), (cx - 20, cy + 55), (cx - 70, cy + 110)], fill=c)
    for dx in (-55, 0, 55):
        d.ellipse([cx + dx - 16, cy - 26, cx + dx + 16, cy + 6], fill="white")


def icon_shop(d, cx, cy, c):
    """購物袋，代表販售商品。"""
    d.arc([cx - 55, cy - 120, cx + 55, cy - 10], 180, 360, fill=c, width=22)
    d.rounded_rectangle([cx - 100, cy - 60, cx + 100, cy + 110], 24, fill=c)
    d.ellipse([cx - 66, cy - 42, cx - 44, cy - 20], fill="white")
    d.ellipse([cx + 44, cy - 42, cx + 66, cy - 20], fill="white")
    d.arc([cx - 50, cy - 10, cx + 50, cy + 70], 20, 160, fill="white", width=14)


def icon_book(d, cx, cy, c):
    """打開的書，代表繪本、電子書。"""
    d.polygon([(cx - 115, cy - 80), (cx - 8, cy - 55), (cx - 8, cy + 105), (cx - 115, cy + 80)], fill=c)
    d.polygon([(cx + 115, cy - 80), (cx + 8, cy - 55), (cx + 8, cy + 105), (cx + 115, cy + 80)], fill=c)
    for i in range(3):
        y = cy - 30 + i * 32
        d.line([(cx - 92, y), (cx - 32, y + 12)], fill="white", width=10)
        d.line([(cx + 92, y), (cx + 32, y + 12)], fill="white", width=10)


def icon_relay(d, cx, cy, c):
    """交接本：一頁筆記加上循環箭頭，代表多個 AI 輪流接手同一頁。"""
    d.rounded_rectangle([cx - 80, cy - 105, cx + 80, cy + 105], 20, fill=c)
    for i in range(4):
        y = cy - 60 + i * 34
        d.line([(cx - 50, y), (cx + (50 if i < 3 else 10), y)], fill="white", width=12)
    # 右下角的循環箭頭徽章
    bx, by = cx + 80, cy + 85
    d.ellipse([bx - 52, by - 52, bx + 52, by + 52], fill="white")
    d.arc([bx - 34, by - 34, bx + 34, by + 34], 200, 340, fill=c, width=12)
    d.arc([bx - 34, by - 34, bx + 34, by + 34], 20, 160, fill=c, width=12)
    d.polygon([(bx + 26, by - 34), (bx + 46, by - 6), (bx + 14, by - 4)], fill=c)
    d.polygon([(bx - 26, by + 34), (bx - 46, by + 6), (bx - 14, by + 4)], fill=c)


def icon_route(d, cx, cy, c):
    """分岔路線：左邊一個點分成三條線，代表依關鍵字走不同路。"""
    x0, x1 = cx - 85, cx + 70
    d.ellipse([x0 - 30, cy - 30, x0 + 30, cy + 30], fill=c)
    for dy in (-80, 0, 80):
        d.line([(x0, cy), (x0 + 60, cy), (x1 - 40, cy + dy), (x1, cy + dy)], fill=c, width=16, joint="curve")
        d.rounded_rectangle([x1, cy + dy - 24, x1 + 48, cy + dy + 24], 12, fill=c)


def icon_shield(d, cx, cy, c):
    """盾牌加勾勾：代表資安與隱私檢查。"""
    d.polygon([(cx, cy - 110), (cx + 95, cy - 75), (cx + 90, cy + 10), (cx + 55, cy + 70),
               (cx, cy + 110), (cx - 55, cy + 70), (cx - 90, cy + 10), (cx - 95, cy - 75)], fill=c)
    d.line([(cx - 42, cy + 2), (cx - 10, cy + 36), (cx + 48, cy - 30)], fill="white", width=22, joint="curve")


def icon_news(d, cx, cy, c):
    """報紙：代表每日新聞推播。"""
    d.rounded_rectangle([cx - 100, cy - 90, cx + 100, cy + 90], radius=18, fill=c)
    d.rectangle([cx - 72, cy - 62, cx - 6, cy - 6], fill="white")
    for y in (cy - 58, cy - 34, cy - 10):
        d.line([(cx + 14, y), (cx + 72, y)], fill="white", width=12)
    for y in (cy + 20, cy + 44, cy + 66):
        d.line([(cx - 72, y), (cx + 72, y)], fill="white", width=12)


def icon_phone(d, cx, cy, c):
    """手機加星光：代表第一次上手一個 App。"""
    d.rounded_rectangle([cx - 62, cy - 110, cx + 62, cy + 110], 24, fill=c)
    d.rounded_rectangle([cx - 46, cy - 82, cx + 46, cy + 72], 8, fill="white")
    d.ellipse([cx - 9, cy + 82, cx + 9, cy + 100], fill="white")
    s = 34
    d.polygon([(cx, cy - 5 - s), (cx + 9, cy - 14), (cx + s, cy - 5), (cx + 9, cy + 4),
               (cx, cy - 5 + s), (cx - 9, cy + 4), (cx - s, cy - 5), (cx - 9, cy - 14)], fill=c)


def icon_calendar(d, cx, cy, c):
    """行事曆：上方兩個環扣、日期格，其中一格打勾，代表把信件內容排進行程。"""
    d.rounded_rectangle([cx - 100, cy - 80, cx + 100, cy + 100], radius=20, fill=c)
    d.rectangle([cx - 100, cy - 30, cx + 100, cy - 18], fill="white")
    for x in (cx - 55, cx + 55):
        d.rounded_rectangle([x - 11, cy - 108, x + 11, cy - 52], radius=11, fill=c, outline="white", width=6)
    for i, x in enumerate((cx - 62, cx, cx + 62)):
        for j, y in enumerate((cy + 14, cy + 66)):
            if (i, j) != (2, 1):
                d.rounded_rectangle([x - 18, y - 16, x + 18, y + 16], radius=5, fill="white")
    d.line([(cx + 44, cy + 66), (cx + 58, cy + 80), (cx + 84, cy + 50)], fill="white", width=10, joint="curve")


def icon_memory(d, cx, cy, c):
    """記事本加橡皮擦：代表查看與刪除記憶。"""
    d.rounded_rectangle([cx - 90, cy - 105, cx + 60, cy + 95], radius=16, fill=c)
    for y in (cy - 60, cy - 25, cy + 10):
        d.line([(cx - 60, y), (cx + 30, y)], fill="white", width=12)
    d.line([(cx - 60, cy + 45), (cx - 5, cy + 45)], fill="white", width=12)
    d.polygon([(cx + 30, cy + 40), (cx + 75, cy - 5), (cx + 115, cy + 35), (cx + 70, cy + 80)], fill="white")
    d.polygon([(cx + 45, cy + 40), (cx + 75, cy + 10), (cx + 100, cy + 35), (cx + 70, cy + 65)], fill=c)


def icon_database(d, cx, cy, c):
    """資料庫圓柱加鎖頭：代表資料庫的鎖。"""
    d.rectangle([cx - 95, cy - 70, cx + 55, cy + 70], fill=c)
    d.ellipse([cx - 95, cy + 40, cx + 55, cy + 100], fill=c)
    d.ellipse([cx - 95, cy - 100, cx + 55, cy - 40], fill=c)
    d.ellipse([cx - 80, cy - 90, cx + 40, cy - 50], fill="white")
    for y in (cy - 10, cy + 40):
        d.arc([cx - 95, y - 30, cx + 55, y + 30], 0, 180, fill="white", width=8)
    d.arc([cx + 40, cy - 45, cx + 100, cy + 25], 180, 360, fill="white", width=26)
    d.arc([cx + 40, cy - 45, cx + 100, cy + 25], 180, 360, fill=c, width=12)
    d.line([(cx + 46, cy - 10), (cx + 46, cy + 10)], fill=c, width=12)
    d.line([(cx + 94, cy - 10), (cx + 94, cy + 10)], fill=c, width=12)
    d.rounded_rectangle([cx + 25, cy + 2, cx + 115, cy + 82], radius=12, fill=c, outline="white", width=8)
    d.ellipse([cx + 61, cy + 30, cx + 79, cy + 48], fill="white")
    d.rectangle([cx + 66, cy + 44, cx + 74, cy + 62], fill="white")


ICONS = {"database": icon_database, "memory": icon_memory, "phone": icon_phone, "news": icon_news, "lock": icon_lock, "sticker": icon_sticker, "web": icon_web, "menu": icon_menu, "chat": icon_chat, "shop": icon_shop, "book": icon_book, "relay": icon_relay, "route": icon_route, "shield": icon_shield, "calendar": icon_calendar}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--series", default=SERIES, help="系列標籤，預設「AI 省時小工具」")
    p.add_argument("--num", required=True)
    p.add_argument("--title", action="append", required=True, help="標題，一行一個，最多兩行")
    p.add_argument("--color", required=True, help="主色 hex，例如 1f883d")
    p.add_argument("--icon", choices=ICONS, required=True)
    p.add_argument("--icon-color", help="圖示顏色 hex，預設同主色")
    p.add_argument("--gradient", action="store_true", help="圖示帶由上往下的白色漸層")
    p.add_argument("--gray-circle", action="store_true", help="圖示背後的圓用淺灰，不用主色")
    p.add_argument("--no-bar", action="store_true", help="不畫左側色條")
    p.add_argument("--font", default=FONT, help="標題與標籤的字型檔路徑")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    c = hex2rgb(a.color)

    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = lambda s: ImageFont.truetype(a.font, s)

    # 左側主色條
    if not a.no_bar:
        d.rectangle([0, 0, 16, H], fill=c)

    # 系列標籤
    label = f"{a.series}（{a.num}）"
    lf = f(30)
    lw = d.textlength(label, font=lf)
    d.rounded_rectangle([80, 90, 80 + lw + 44, 90 + 56], 28, fill=tint(c, 0.12))
    d.text((102, 118), label, font=lf, fill=c, anchor="lm")

    # 標題（字級依最長一行自動縮小）
    size = 84
    while max(d.textlength(t, font=f(size)) for t in a.title) > 640 and size > 48:
        size -= 2
    tf = f(size)
    y = 200
    for t in a.title:
        d.text((80, y), t, font=tf, fill=INK)
        y += int(size * 1.3)

    # 右側圖示：先畫純色，再把純色部分換成「上淺下深」的白色漸層
    ic = hex2rgb(a.icon_color) if a.icon_color else c
    cx, cy = 960, 290
    d.ellipse([cx - 160, cy - 160, cx + 160, cy + 160], fill=(242, 244, 246) if a.gray_circle else tint(ic, 0.1))
    box = (cx - 120, cy - 120, cx + 120, cy + 120)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ICONS[a.icon](ImageDraw.Draw(layer), cx, cy, ic)
    img.paste(layer, (0, 0), layer)
    mask = Image.new("L", (box[2] - box[0], box[3] - box[1]), 0)
    px, mp = layer.crop(box).load(), mask.load()
    bw, bh = box[2] - box[0], box[3] - box[1]
    grad = Image.new("RGB", (bw, bh))
    gp = grad.load()
    top = tint(ic, 0.45) if a.gradient else ic
    for yy in range(bh):
        t = yy / (bh - 1)
        col = tuple(round(top[i] + (ic[i] - top[i]) * t) for i in range(3))
        for xx in range(bw):
            gp[xx, yy] = col
            mp[xx, yy] = 255 if px[xx, yy] == ic + (255,) else 0
    img.paste(grad, box[:2], mask)

    # 底部：分隔線＋頭像＋站名
    d.line([80, 500, W - 80, 500], fill=LINE, width=2)
    av = Image.open(AVATAR).convert("RGBA")
    av = av.crop(av.getbbox()).resize((72, 72), Image.LANCZOS)  # 頭像為透明底，直接疊上，不裁圓
    img.paste(av, (80, 530), av)
    d.text((172, 566), SITE, font=f(28), fill=MUTED, anchor="lm")

    img.save(a.out, optimize=True)


if __name__ == "__main__":
    main()
