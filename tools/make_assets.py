#!/usr/bin/env python3
"""Generate assets/logo.svg, assets/print.png and assets/demo.gif (PIL).

Reflects the real amber-on-deep-green cozy-house UI, large text.
Deterministic.
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "assets")
BG = (20, 35, 26)
CARD = (29, 43, 31)
AMBER = (245, 176, 76)
ORANGE = (232, 131, 58)
GREEN = (127, 176, 105)
TEXT = (253, 246, 233)
MUTED = (183, 201, 174)

ITEMS = [("07:00", "Wake up, open the curtains"),
         ("07:30", "Breakfast + medication reminder"),
         ("09:30", "Gentle walk in the garden"),
         ("11:00", "Call a family member"),
         ("12:30", "Lunch"),
         ("14:00", "Rest / nap"),
         ("19:00", "Dinner + medication reminder")]


def font(size, bold=False):
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        path = os.path.join(base, "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf")
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def logo_svg():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">\n'
        '<rect width="256" height="256" rx="56" fill="#14231a"/>\n'
        '<polygon points="128,34 226,116 30,116" fill="#bc6c25"/>\n'
        '<rect x="176" y="52" width="24" height="46" rx="5" fill="#8a4b16"/>\n'
        '<rect x="56" y="116" width="144" height="96" rx="10" fill="#2f5d3a" stroke="#f5b04c" stroke-width="3"/>\n'
        '<rect x="72" y="136" width="34" height="34" rx="8" fill="#f5b04c"/>\n'
        '<rect x="150" y="136" width="34" height="34" rx="8" fill="#f5b04c"/>\n'
        '<path d="M112 212 v-44 a16 16 0 0 1 32 0 v44 z" fill="#7a4416" stroke="#f5b04c" stroke-width="3"/>\n'
        '<text x="128" y="242" text-anchor="middle" font-family="sans-serif" font-size="21" '
        'font-weight="700" fill="#fdf6e9">ARA 1150</text>\n</svg>\n')


def draw_house(d, cx, top, glow=1.0):
    d.polygon([(cx, top), (cx + 150, top + 96), (cx - 150, top + 96)], fill=(188, 108, 37))
    d.rectangle([cx + 74, top + 22, cx + 104, top + 84], fill=(138, 75, 22))
    d.rounded_rectangle([cx - 118, top + 96, cx + 118, top + 252], 16,
                        fill=(47, 93, 58), outline=AMBER, width=3)
    win = tuple(int(120 + (245 - 120) * glow) if i == 0 else int(80 + (176 - 80) * glow)
                for i in range(2)) + (76,)
    for x in (cx - 92, cx + 48):
        d.rounded_rectangle([x, top + 128, x + 44, top + 172], 10, fill=win)
    d.rounded_rectangle([cx - 24, top + 150, cx + 24, top + 252], 22,
                        fill=(122, 68, 22), outline=AMBER, width=3)


def draw_scene(active=2, glow=1.0):
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([920, -260, 1560, 380], fill=(245, 176, 76, 42))
    d.ellipse([-220, 520, 420, 1080], fill=(47, 93, 58, 90))
    d.rounded_rectangle([48, 40, 250, 76], 18, outline=AMBER, width=2)
    d.text((149, 58), "ARA 1150 · 11XX", font=font(17, True), fill=AMBER, anchor="mm")
    d.text((48, 92), "Elder Companion", font=font(54, True), fill=TEXT)
    d.text((50, 160), "A cozy home for the day — big, friendly letters.", font=font(24), fill=MUTED)
    # left: house + next up
    d.rounded_rectangle([48, 216, 520, 752], 28, fill=CARD, outline=(255, 255, 255, 40))
    draw_house(d, 284, 248, glow)
    d.rounded_rectangle([84, 540, 484, 712], 22, fill=(245, 176, 76, 34), outline=AMBER, width=2)
    d.text((112, 562), "NEXT UP", font=font(19, True), fill=MUTED)
    time, title = ITEMS[min(active, len(ITEMS) - 1)]
    d.text((112, 592), time, font=font(52, True), fill=AMBER)
    d.text((112, 660), title[:34], font=font(23), fill=TEXT)
    # right: timeline, large text
    y = 216
    for i, (time, title) in enumerate(ITEMS):
        hot = i == active
        d.rounded_rectangle([560, y, 1232, y + 66], 18,
                            fill=(245, 176, 76, 46) if hot else (255, 255, 255, 12),
                            outline=AMBER if hot else (255, 255, 255, 34), width=2 if hot else 1)
        d.text((592, y + 33), time, font=font(27, True), fill=AMBER, anchor="lm")
        d.text((712, y + 33), title, font=font(25), fill=TEXT, anchor="lm")
        if i < active:
            d.line([(1184, y + 33), (1193, y + 43), (1208, y + 22)], fill=GREEN, width=5)
        y += 78
    return img


def main():
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, "logo.svg"), "w", encoding="utf-8") as fh:
        fh.write(logo_svg())
    draw_scene().save(os.path.join(ASSETS, "print.png"))
    frames = [draw_scene(active=i % len(ITEMS), glow=0.55 + 0.45 * ((i % 4) / 3)).resize((960, 600))
              for i in range(14)]
    frames[0].save(os.path.join(ASSETS, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=220, loop=0)
    print("assets written: logo.svg print.png demo.gif")


if __name__ == "__main__":
    main()
