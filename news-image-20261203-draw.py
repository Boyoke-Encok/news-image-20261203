#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page.

Build-time script only (not part of the entry program): uses Pillow with
the Liberation fonts installed on this machine to draw a newspaper-style
1024x1024 poster, then saves it as entry.png. Run from the repository
directory so entry.png lands beside main.ts.

Stories are the news of the 3 December 2026 cycle, each re-verified
against live reporting before drawing:
  1. Warren Buffett dies aged 96 (Berkshire statement, 1 Dec; CNN/WSJ/AP)
  2. Michael Caine dies aged 93 at home in London (family statement, 1 Dec)
  3. Kim Jong Un's first state visit to China, Xi welcome in Beijing (1-2 Dec)
  4. UN rights office: Israel committed war crimes in Lebanon (OHCHR, 1 Dec)
  5. Lok Sabha passes Delimitation Bill 363-166, ceiling to 850 seats,
     33% women's quota (1 Dec)
  6. Brent tops $96 after Iran says tankers hit mines in Hormuz (2 Dec)
  7. Migrant boat capsizes off Mauritania: 224 dead, 171 survive (1 Dec)
  8. US House passes Epstein Files Transparency Act II 419-4 (1 Dec)
  Ticker: Pentagon confirms China tested a space weapon in orbit (Reuters,
  1 Dec; test itself late October); 'slopaganda' is Oxford Word of the
  Year 2026 (OUP, 1 Dec); Pantone names 'Aqua Splash' Colour of the
  Year 2027 (1 Dec); India-New Zealand Test series ends 0-0 (1 Dec).
Dropped after verification: a standalone Alaska/Mexico quake item (both
struck 29-30 Nov, already covered in the 1 Dec cycle) and any invented
detail — every number above is as reported.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 16  # outer margin

PAPER = (247, 242, 230)
INK = (22, 22, 26)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
GOLD = (176, 132, 8)
GOLD_LT = (212, 175, 55)
RED = (168, 32, 32)
GREY = (90, 90, 92)
RULE = (190, 182, 164)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def draw_lines_center(draw, cx, y, lines, fnt, fill, leading):
    for ln in lines:
        draw_center(draw, cx, y, ln, fnt, fill)
        y += leading
    return y


# ---------------- pictograms (simple flat shapes, kept inside their box) ----------------

def pic_chart(d, cx, cy):
    bx, by = cx - 52, cy + 18
    for i, h in enumerate((26, 40, 56, 74)):
        d.rectangle([bx + i * 20, by - h, bx + i * 20 + 14, by], fill=NAVY2)
    d.rectangle([bx - 4, by + 2, bx + 78, by + 6], fill=INK)
    d.ellipse([cx + 34, cy - 52, cx + 92, cy + 6], fill=GOLD)
    d.ellipse([cx + 34, cy - 52, cx + 92, cy + 6], outline=INK, width=2)
    d.text((cx + 63, cy - 23), "$", font=font(SERIF_B, 40),
           fill=WHITE, anchor="mm")


def pic_camera(d, cx, cy):
    d.rectangle([cx - 52, cy - 14, cx + 52, cy + 32], fill=INK)
    d.ellipse([cx - 22, cy - 6, cx + 22, cy + 32], fill=PAPER)
    d.ellipse([cx - 13, cy + 3, cx + 13, cy + 23], fill=NAVY2)
    d.rectangle([cx - 52, cy - 34, cx - 20, cy - 14], fill=INK)
    d.rectangle([cx + 20, cy - 34, cx + 52, cy - 14], fill=INK)
    d.ellipse([cx - 48, cy - 48, cx - 24, cy - 26], fill=INK)
    d.ellipse([cx + 24, cy - 48, cx + 48, cy - 26], fill=INK)
    d.rectangle([cx + 52, cy - 4, cx + 64, cy + 10], fill=GOLD)


def pic_train(d, cx, cy):
    d.rectangle([cx - 66, cy - 26, cx + 66, cy + 22], fill=RED)
    d.rectangle([cx - 66, cy - 26, cx + 66, cy - 12], fill=NAVY)
    for wx in (-48, -14, 20, 54):
        d.rectangle([cx + wx - 11, cy - 6, cx + wx + 11, cy + 12],
                    fill=(255, 236, 170))
    d.rectangle([cx - 66, cy + 22, cx + 66, cy + 28], fill=INK)
    for wx in (-48, 0, 48):
        d.ellipse([cx + wx - 9, cy + 28, cx + wx + 9, cy + 46], fill=INK)
    d.ellipse([cx + 54, cy - 40, cx + 66, cy - 28], fill=GREY)
    d.ellipse([cx + 66, cy - 46, cx + 80, cy - 32], fill=GREY)


def pic_scales(d, cx, cy):
    d.line([cx, cy - 44, cx, cy + 38], fill=INK, width=4)
    d.line([cx - 44, cy - 38, cx + 44, cy - 38], fill=INK, width=4)
    d.line([cx - 44, cy - 38, cx - 58, cy - 6], fill=INK, width=2)
    d.line([cx - 44, cy - 38, cx - 30, cy - 6], fill=INK, width=2)
    d.line([cx + 44, cy - 38, cx + 30, cy - 6], fill=INK, width=2)
    d.line([cx + 44, cy - 38, cx + 58, cy - 6], fill=INK, width=2)
    d.polygon([(cx - 62, cy - 6), (cx - 26, cy - 6), (cx - 44, cy + 14)],
              fill=GOLD)
    d.polygon([(cx + 26, cy - 6), (cx + 62, cy - 6), (cx + 44, cy + 14)],
              fill=GOLD)
    d.ellipse([cx - 7, cy - 46, cx + 7, cy - 32], fill=GOLD)
    d.rectangle([cx - 30, cy + 34, cx + 30, cy + 40], fill=INK)


def pic_parliament(d, cx, cy):
    d.polygon([(cx - 62, cy - 6), (cx + 62, cy - 6), (cx, cy - 42)],
              fill=NAVY2)
    d.ellipse([cx - 18, cy - 48, cx + 18, cy - 24], fill=GOLD)
    for ox in (-48, -24, 0, 24, 48):
        d.rectangle([cx + ox - 7, cy - 6, cx + ox + 7, cy + 26], fill=INK)
    d.rectangle([cx - 66, cy + 26, cx + 66, cy + 32], fill=INK)
    d.rectangle([cx - 70, cy + 32, cx + 70, cy + 38], fill=NAVY2)


def pic_barrel(d, cx, cy):
    d.rectangle([cx - 34, cy - 26, cx + 34, cy + 38], fill=INK)
    d.rectangle([cx - 34, cy - 26, cx + 34, cy + 38], outline=GOLD, width=3)
    d.line([cx - 34, cy - 10, cx + 34, cy - 10], fill=GOLD, width=3)
    d.line([cx - 34, cy + 20, cx + 34, cy + 20], fill=GOLD, width=3)
    d.polygon([(cx, cy - 48), (cx - 12, cy - 26), (cx + 12, cy - 26)],
              fill=(228, 84, 0))
    d.text((cx, cy + 5), "$96", font=font(SANS_B, 22), fill=WHITE,
           anchor="mm")


def pic_boat(d, cx, cy):
    d.polygon([(cx - 56, cy - 6), (cx + 56, cy - 6), (cx + 40, cy + 26),
               (cx - 40, cy + 26)], fill=NAVY2)
    d.rectangle([cx - 4, cy - 50, cx + 4, cy - 6], fill=INK)
    d.polygon([(cx + 4, cy - 50), (cx + 4, cy - 10), (cx + 44, cy - 10)],
              fill=RED)
    for i, yy in enumerate((34, 44, 54)):
        d.arc([cx - 64 + i * 6, cy + yy - 8, cx - 24 + i * 6, cy + yy + 8],
              200, 340, fill=NAVY2, width=3)
        d.arc([cx + 8 + i * 4, cy + yy - 8, cx + 48 + i * 4, cy + yy + 8],
              200, 340, fill=NAVY2, width=3)


def pic_capitol(d, cx, cy):
    d.pieslice([cx - 34, cy - 56, cx + 34, cy + 6], 180, 360, fill=NAVY2)
    d.rectangle([cx - 4, cy - 56, cx + 4, cy - 44], fill=NAVY2)
    d.ellipse([cx - 7, cy - 62, cx + 7, cy - 48], fill=GOLD)
    d.rectangle([cx - 44, cy + 2, cx + 44, cy + 10], fill=INK)
    for ox in (-34, -12, 12, 34):
        d.rectangle([cx + ox - 6, cy + 10, cx + ox + 6, cy + 42], fill=INK)
    d.rectangle([cx - 50, cy + 42, cx + 50, cy + 50], fill=INK)


# ---------------- layout ----------------
# Vertical budget (1024): masthead 0-174, lead 182-358, row2 368-592,
# row3 602-810, row4 820-944, footer rule 954, ticker 960, sources 980.

def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=GOLD)
    draw_center(d, W // 2, 16, "THE WORLD TODAY", font(SERIF_B, 62), WHITE)
    draw_center(d, W // 2, 84, "THURSDAY, 3 DECEMBER 2026",
                font(SERIF_B, 44), GOLD_LT)
    draw_center(d, W // 2, 138, "THE DAY'S NEWS — IN ONE PAGE",
                font(SANS_B, 16), (200, 208, 224))

    # ---- lead: Buffett ----
    ly = 182
    d.rectangle([M, ly, W - M, ly + 176], fill=WHITE)
    d.rectangle([M, ly, W - M, ly + 176], outline=INK, width=2)
    d.rectangle([M, ly, W - M, ly + 6], fill=GOLD)
    draw_center(d, W // 2, ly + 12, "OBITUARY  ·  UNITED STATES",
                font(SANS_B, 19), RED)
    draw_center(d, W // 2, ly + 36, "BUFFETT DIES AT 96",
                font(SERIF_B, 66), INK)
    pic_chart(d, 120, ly + 130)
    deck = wrap(d, "The \u2018Oracle of Omaha\u2019 built Berkshire Hathaway "
                "into a $1.2 trillion empire. Tributes pour in from leaders "
                "and investors worldwide.", font(SERIF, 23), 700)
    y = ly + 108
    for ln in deck:
        draw_center(d, 560, y, ln, font(SERIF, 23), (48, 48, 52))
        y += 30

    # ---- row 2: two stories ----
    row2 = [
        dict(x=M, w=488, tag="OBITUARY  ·  BRITAIN", accent=NAVY2,
             title="MICHAEL CAINE DIES AT 93",
             deck="Two-time Oscar winner, star of \u2018Alfie\u2019 and "
                  "\u2018The Dark Knight\u2019, dies peacefully at home "
                  "in London.", pic=pic_camera),
        dict(x=520, w=488, tag="ASIA  ·  DIPLOMACY", accent=RED,
             title="KIM\u2019S FIRST STATE VISIT TO CHINA",
             deck="Xi gives the North Korean leader a lavish Beijing "
                  "welcome \u2014 the first state visit of his 15 years "
                  "in power.", pic=pic_train),
    ]
    ry, rh = 368, 224
    for p in row2:
        x, w = p["x"], p["w"]
        d.rectangle([x, ry, x + w, ry + rh], fill=WHITE)
        d.rectangle([x, ry, x + w, ry + rh], outline=INK, width=2)
        d.rectangle([x, ry, x + w, ry + 5], fill=p["accent"])
        cx = x + w // 2
        p["pic"](d, cx, ry + 52)
        y = ry + 100
        draw_center(d, cx, y, p["tag"], font(SANS_B, 15), p["accent"])
        y += 22
        lines = wrap(d, p["title"], font(SERIF_B, 27), w - 28)
        y = draw_lines_center(d, cx, y, lines, font(SERIF_B, 27), INK, 30)
        y += 4
        deck = wrap(d, p["deck"], font(SANS, 15), w - 36)
        draw_lines_center(d, cx, y, deck, font(SANS, 15), (58, 58, 62), 19)

    # ---- row 3: three stories ----
    row3 = [
        dict(tag="MIDDLE EAST  ·  UNITED NATIONS", accent=NAVY2,
             title="UN: WAR CRIMES IN LEBANON",
             deck="UN: Israel committed war crimes in Lebanon.", pic=pic_scales),
        dict(tag="INDIA  ·  POLITICS", accent=RED,
             title="INDIA VOTES TO ENLARGE PARLIAMENT",
             deck="House to 850 seats; 33% reserved for women.", pic=pic_parliament),
        dict(tag="ENERGY  ·  MARKETS", accent=(140, 90, 0),
             title="BRENT TOPS $96 AFTER HORMUZ ATTACKS",
             deck="Oil jumps as Iran says tankers hit mines.", pic=pic_barrel),
    ]
    ry3, rh3 = 602, 208
    xs3 = [M, 352, 688]
    for i, p in enumerate(row3):
        x, w = xs3[i], 320
        d.rectangle([x, ry3, x + w, ry3 + rh3], fill=WHITE)
        d.rectangle([x, ry3, x + w, ry3 + rh3], outline=INK, width=2)
        d.rectangle([x, ry3, x + w, ry3 + 5], fill=p["accent"])
        cx = x + w // 2
        p["pic"](d, cx, ry3 + 52)
        y = ry3 + 96
        draw_center(d, cx, y, p["tag"], font(SANS_B, 13), p["accent"])
        y += 20
        lines = wrap(d, p["title"], font(SERIF_B, 24), w - 24)
        y = draw_lines_center(d, cx, y, lines, font(SERIF_B, 24), INK, 28)
        y += 4
        deck = wrap(d, p["deck"], font(SANS, 14), w - 28)
        draw_lines_center(d, cx, y, deck, font(SANS, 14), (58, 58, 62), 18)

    # ---- row 4: two stories, icon left, text right ----
    row4 = [
        dict(x=M, w=488, tag="AFRICA  ·  TRAGEDY", accent=NAVY2,
             title="224 DEAD AS MIGRANT BOAT CAPSIZES",
             deck="Boat from Senegal sinks off Mauritania; 171 of 395 "
                  "aboard survive.", pic=pic_boat),
        dict(x=520, w=488, tag="UNITED STATES  ·  CONGRESS", accent=RED,
             title="HOUSE VOTES 419\u20134 FOR EPSTEIN FILES BILL",
             deck="Lets survivors sue the Justice Dept. over withheld "
                  "files; Senate passes it.", pic=pic_capitol),
    ]
    ry4, rh4 = 820, 124
    for p in row4:
        x, w = p["x"], p["w"]
        d.rectangle([x, ry4, x + w, ry4 + rh4], fill=WHITE)
        d.rectangle([x, ry4, x + w, ry4 + rh4], outline=INK, width=2)
        d.rectangle([x, ry4, x + w, ry4 + 5], fill=p["accent"])
        p["pic"](d, x + 62, ry4 + 58)
        tx = x + 132
        y = ry4 + 14
        d.text((tx, y), p["tag"], font=font(SANS_B, 14), fill=p["accent"])
        y += 20
        lines = wrap(d, p["title"], font(SERIF_B, 22), w - 150)
        for ln in lines:
            d.text((tx, y), ln, font=font(SERIF_B, 22), fill=INK)
            y += 26
        y += 2
        deck = wrap(d, p["deck"], font(SANS, 15), w - 150)
        for ln in deck:
            d.text((tx, y), ln, font=font(SANS, 15), fill=(58, 58, 62))
            y += 19

    # ---- footer ticker + sources ----
    d.line([M, 954, W - M, 954], fill=RULE, width=2)
    ticker = ("ALSO:  Pentagon confirms China space weapon test  \u00b7  "
              "\u2018Slopaganda\u2019 is Oxford\u2019s Word of the Year  "
              "\u00b7  Pantone names \u2018Aqua Splash\u2019 its 2027 colour  "
              "\u00b7  India\u2013NZ Tests end 0\u20130")
    tf = font(SANS_B, 12)
    assert d.textlength(ticker, font=tf) <= W - 2 * M, "ticker too wide"
    draw_center(d, W // 2, 960, ticker, tf, INK)
    draw_center(d, W // 2, 980,
                "SOURCES: REUTERS \u00b7 AP \u00b7 CNN \u00b7 BBC \u00b7 "
                "OHCHR \u00b7 OXFORD UNIVERSITY PRESS \u00b7 PANTONE",
                font(SANS, 12), GREY)
    return img


if __name__ == "__main__":
    img = draw()
    img.save("entry.png", optimize=True)
    import os
    print("wrote entry.png", os.path.getsize("entry.png"), "bytes",
          img.size)
