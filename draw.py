"""Draw the front page of "The World Today" for Thursday, 3 December 2026.

A single 1024x1024 PNG that sums up the day's world news: one lead story,
four stories in a two-by-two grid, and one closing story in a dark band.
Everything is drawn with Pillow and the DejaVu fonts shipped with the system.
No clock, no randomness, no network: the same input always yields the same
pixels, so the output is byte-for-byte reproducible.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
CONTENT = PAGE - 2 * MARGIN

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RULE = (18, 18, 18)
ACCENT = (122, 20, 20)
MUTED = (90, 86, 78)
BAND = (24, 38, 58)
BAND_TEXT = (245, 243, 235)
BAND_KICKER = (214, 178, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


MASTHEAD = load("DejaVuSerif-Bold.ttf", 58)
KICKER = load("DejaVuSans-Bold.ttf", 16)
HEADLINE_BIG = load("DejaVuSerif-Bold.ttf", 40)
HEADLINE_SMALL = load("DejaVuSerif-Bold.ttf", 26)
BODY = load("DejaVuSans.ttf", 19)
BODY_SMALL = load("DejaVuSans.ttf", 18)
SOURCE = load("DejaVuSans.ttf", 14)
DATELINE = load("DejaVuSans-Bold.ttf", 18)
FOOTER = load("DejaVuSans.ttf", 14)


def wrap_text(text, font, width):
    """Split text into lines that fit inside width pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if font.getlength(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, font, fill, spacing):
    """Draw each line and return the y coordinate below the last one."""
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += spacing
    return y


def rule(draw, y, weight=2):
    draw.rectangle([MARGIN, y, PAGE - MARGIN, y + weight - 1], fill=RULE)
    return y + weight


def story_block(draw, x, y, width, kicker, headline, body, source,
                head_font, head_spacing, body_font, body_spacing):
    """Draw one story (kicker, headline, body, source) and return bottom y."""
    draw.text((x, y), kicker, font=KICKER, fill=ACCENT)
    y += 20
    lines = wrap_text(headline, head_font, width)
    y = draw_lines(draw, lines, x, y, head_font, INK, head_spacing)
    y += 4
    lines = wrap_text(body, body_font, width)
    y = draw_lines(draw, lines, x, y, body_font, INK, body_spacing)
    y += 4
    draw.text((x, y), source, font=SOURCE, fill=MUTED)
    return y + 18


def build_page():
    image = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(image)

    # --- Masthead -------------------------------------------------------
    title = "THE WORLD TODAY"
    title_w = MASTHEAD.getlength(title)
    draw.text(((PAGE - title_w) / 2, 22), title, font=MASTHEAD, fill=INK)
    y = 104
    y = rule(draw, y, 5)
    y = rule(draw, y + 4, 2)

    # --- Dateline -------------------------------------------------------
    left = "Thursday, 3 December 2026"
    right = "WORLD NEWS IN ONE PAGE"
    draw.text((MARGIN, y + 10), left, font=DATELINE, fill=INK)
    right_w = DATELINE.getlength(right)
    draw.text((PAGE - MARGIN - right_w, y + 10), right, font=DATELINE, fill=MUTED)
    y += 40
    y = rule(draw, y, 2)
    y += 12

    # --- Lead story: Warren Buffett -------------------------------------
    y = story_block(
        draw, MARGIN, y, CONTENT,
        "OBITUARY  ·  OMAHA, NEBRASKA",
        "Buffett, the Oracle of Omaha, dies at 96",
        "Warren Buffett, the investor who turned Berkshire Hathaway from a "
        "struggling textile mill into one of the world's largest companies, "
        "died peacefully on Tuesday, the company said. He was 96. Buffett "
        "stepped down as chief executive at the end of 2025; his son "
        "Howard took over as chairman in September.",
        "Sources: Berkshire Hathaway  ·  Reuters  ·  CNN",
        HEADLINE_BIG, 46, BODY, 25,
    )
    y = rule(draw, y + 2, 2)
    y += 12

    # --- Grid row one: Ukraine, then China-North Korea ------------------
    half = (CONTENT - 24) // 2
    row_top = y
    left_bottom = story_block(
        draw, MARGIN, y, half,
        "WAR IN UKRAINE",
        "Russian strike hits crowded Kharkiv bus station",
        "At least six people were killed and more than a dozen wounded when "
        "a Russian missile hit a bus station in Kharkiv. Drone attacks "
        "across Ukraine killed at least 17 people and damaged Germany's "
        "embassy in Kyiv.",
        "Sources: Reuters  ·  AP  ·  BBC",
        HEADLINE_SMALL, 29, BODY_SMALL, 23,
    )
    right_bottom = story_block(
        draw, MARGIN + half + 24, y, half,
        "ASIA  ·  BEIJING",
        "Kim and Xi hail closer ties on state visit",
        "North Korea's Kim Jong Un made his first state visit to China in "
        "15 years, holding talks with President Xi Jinping in Beijing and "
        "tea at Zhongnanhai. The leaders agreed to deepen cooperation.",
        "Sources: Reuters  ·  AP  ·  Xinhua",
        HEADLINE_SMALL, 29, BODY_SMALL, 23,
    )
    row_bottom = max(left_bottom, right_bottom)
    draw.line([MARGIN + half + 12, row_top + 4, MARGIN + half + 12, row_bottom - 8],
              fill=MUTED, width=1)
    y = rule(draw, row_bottom + 2, 2)
    y += 12

    # --- Grid row two: Strait of Hormuz, then Israel --------------------
    row_top = y
    left_bottom = story_block(
        draw, MARGIN, y, half,
        "MIDDLE EAST  ·  STRAIT OF HORMUZ",
        "LNG tanker hit by projectile in Hormuz",
        "The Liberian-flagged LNG carrier Glasgow was struck by an "
        "unidentified projectile while leaving the Strait of Hormuz, UK "
        "maritime authorities said. All crew were reported safe, including "
        "two Indian seafarers.",
        "Sources: Reuters  ·  UKMTO",
        HEADLINE_SMALL, 29, BODY_SMALL, 23,
    )
    right_bottom = story_block(
        draw, MARGIN + half + 24, y, half,
        "ISRAEL  ·  JERUSALEM",
        "Eisenkot's path to oust Netanyahu narrows",
        "Former military chief Gadi Eisenkot's bid to form a government and "
        "unseat Benjamin Netanyahu hit a snag after ally Naftali Bennett "
        "ruled out a minority government relying on Arab parties. Eisenkot "
        "faces a Sunday deadline.",
        "Sources: Reuters  ·  AFP",
        HEADLINE_SMALL, 29, BODY_SMALL, 23,
    )
    row_bottom = max(left_bottom, right_bottom)
    draw.line([MARGIN + half + 12, row_top + 4, MARGIN + half + 12, row_bottom - 8],
              fill=MUTED, width=1)
    y = rule(draw, row_bottom + 2, 2)
    y += 12

    # --- Closing story: Mauritania, in a dark band ----------------------
    # Measure the band's text first so the rectangle can be sized to fit.
    band_head = wrap_text("224 feared dead as migrant boat sinks off Mauritania",
                          HEADLINE_SMALL, CONTENT - 36)
    band_body = wrap_text(
        "At least 224 people died when an overcrowded boat carrying 395 "
        "migrants from Senegal to Spain capsized near Nouadhibou, local "
        "officials said. Only 171 survived, in one of the deadliest "
        "disasters on the Atlantic route to Europe.",
        BODY_SMALL, CONTENT - 36)
    band_top = y
    band_bottom = (band_top + 14 + 20 + len(band_head) * 29 + 4
                   + len(band_body) * 23 + 12)
    draw.rectangle([MARGIN, band_top, PAGE - MARGIN, band_bottom], fill=BAND)
    inner = band_top + 14
    draw.text((MARGIN + 18, inner), "TRAGEDY AT SEA  ·  MAURITANIA",
              font=KICKER, fill=BAND_KICKER)
    inner += 20
    inner = draw_lines(draw, band_head, MARGIN + 18, inner, HEADLINE_SMALL,
                       BAND_TEXT, 29)
    inner += 4
    draw_lines(draw, band_body, MARGIN + 18, inner, BODY_SMALL, BAND_TEXT, 23)
    y = band_bottom + 10

    # --- Footer ---------------------------------------------------------
    footer = ("Compiled from Reuters, AP, BBC, Berkshire Hathaway and UKMTO  ·  "
              "The World Today  ·  3 December 2026")
    footer_w = FOOTER.getlength(footer)
    draw.text(((PAGE - footer_w) / 2, y), footer, font=FOOTER, fill=MUTED)
    print("footer y:", y, "page height:", PAGE)
    if y + 16 > PAGE:
        raise SystemExit("layout overflow: footer does not fit on the page")
    return image


def main():
    page = build_page()
    page.save("entry.png", format="PNG")
    print("Wrote entry.png:", page.size)


if __name__ == "__main__":
    main()
