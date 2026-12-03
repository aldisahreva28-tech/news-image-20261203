#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Written from scratch in this session with Pillow and DejaVu fonts.
All six stories happened or were first reported on Thursday
3 December 2026, sourced from Reuters, AP, BBC and other wire
round-ups published that day.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (110, 110, 110)
RULE = (150, 150, 150)
PAPER = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit inside max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill=INK, spacing=4):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    y = 26

    # ---- top dateline bar ----
    f_small = font(SANS_B, 17)
    d.text((x0, y), "THURSDAY, 3 DECEMBER 2026", font=f_small, fill=INK)
    tag = "WORLD EDITION  \u2022  SIX STORIES, ONE PAGE"
    d.text((x1 - d.textlength(tag, font=f_small), y), tag,
           font=f_small, fill=RED)
    y += 30
    d.line([(x0, y), (x1, y)], fill=INK, width=3)
    y += 14

    # ---- masthead, auto-fit so it never clips ----
    title = "THE WORLD TODAY"
    mast_size = 96
    while mast_size > 40:
        f_mast = font(SERIF_B, mast_size)
        if d.textlength(title, font=f_mast) <= x1 - x0:
            break
        mast_size -= 2
    d.text(((W - d.textlength(title, font=f_mast)) / 2, y), title,
           font=f_mast, fill=INK)
    y += mast_size + 16
    f_sub = font(SANS, 19)
    sub = "The day's world news, summed up in a single page"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub,
           font=f_sub, fill=GREY)
    y += 30
    d.line([(x0, y), (x1, y)], fill=INK, width=2)
    y += 16

    # ---- LEAD STORY: Warren Buffett dies (full width) ----
    f_kick = font(SANS_B, 20)
    d.text((x0, y), "THE ORACLE OF OMAHA", font=f_kick, fill=RED)
    y += 30
    f_lead = font(SERIF_B, 46)
    y = draw_wrapped(
        d, "Warren Buffett, the world's most famous investor, dies at 96",
        f_lead, x0, y, x1 - x0, spacing=2)
    y += 4
    f_body = font(SERIF, 22)
    y = draw_wrapped(
        d,
        "Warren Buffett, the billionaire chairman of Berkshire Hathaway "
        "whose plain-spoken investing wisdom made him one of the most "
        "admired businessmen alive, has died aged 96. Former US "
        "presidents Barack Obama and Bill Clinton led the tributes to a "
        "man who avoided luxury and gave away most of his fortune.",
        f_body, x0, y, x1 - x0, spacing=3)
    y += 8
    # thin gold accent bar under the lead story
    d.rectangle([x0, y, x1, y + 8], fill=(184, 134, 11))
    y += 20
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 12

    # ---- 2x2 grid: stories 2-5 ----
    col_w = (x1 - x0 - 28) // 2
    grid_top = y
    stories = [
        ("UKRAINE", "Russian strikes kill at least 17; Kyiv embassy hit",
         "Russian strikes killed at least 17 people across Ukraine, "
         "hitting a bus station in Kharkiv and damaging Germany's "
         "embassy in Kyiv. At NATO talks, Marco Rubio warned of "
         "spillover."),
        ("BEIJING", "Kim meets Xi on first state visit to China",
         "North Korea's Kim Jong Un met China's Xi Jinping in Beijing "
         "on his first state visit to China, with the two leaders "
         "pledging closer ties and cooperation on sovereignty and "
         "security."),
        ("STRAIT OF HORMUZ", "Tanker hit as Trump drops Iran deal bid",
         "An LNG carrier was hit by a projectile in the Strait of "
         "Hormuz. President Trump said the US is no longer seeking a "
         "deal with Iran, as Saudi Arabia and Qatar sealed a defence "
         "pact."),
        ("ISRAEL", "Eisenkot nears power; settler outposts razed",
         "Gadi Eisenkot sealed coalition deals and moved closer to "
         "replacing Benjamin Netanyahu. Israel demolished six West "
         "Bank settler outposts after church arson drew the Pope's "
         "condemnation."),
    ]
    f_k = font(SANS_B, 17)
    f_h = font(SERIF_B, 27)
    f_b = font(SERIF, 19)
    cell_h = 184
    for i, (kick, head, body) in enumerate(stories):
        cx = x0 + (i % 2) * (col_w + 28)
        cy = grid_top + (i // 2) * (cell_h + 14)
        d.text((cx, cy), kick, font=f_k, fill=RED)
        hy = draw_wrapped(d, head, f_h, cx, cy + 26, col_w, spacing=1)
        draw_wrapped(d, body, f_b, cx, hy + 4, col_w, spacing=2)
        if i % 2 == 0:
            d.line([(cx + col_w + 14, cy),
                    (cx + col_w + 14, cy + cell_h - 8)],
                   fill=RULE, width=1)
    y = grid_top + 2 * cell_h + 14
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 16

    # ---- bottom band: story 6, Mauritania boat disaster ----
    d.text((x0, y), "OFF MAURITANIA", font=f_k, fill=RED)
    y += 26
    y = draw_wrapped(
        d, "At least 224 dead as migrant boat capsizes off Mauritania",
        f_h, x0, y, x1 - x0, spacing=1)
    y = draw_wrapped(
        d,
        "No fewer than 224 people died after a boat carrying about 300 "
        "migrants capsized off the coast of Mauritania, in one of the "
        "deadliest disasters at sea this year.",
        f_b, x0, y + 4, x1 - x0, spacing=2)
    y += 10

    # ---- footer ----
    d.line([(x0, y), (x1, y)], fill=INK, width=2)
    y += 10
    f_f = font(SANS, 16)
    foot = ("Sources: Reuters  \u2022  AP  \u2022  BBC  \u2022  All stories "
            "first reported 3 Dec 2026")
    d.text((x0, y), foot, font=f_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
