"""Render the front page for Saturday 28 November 2026 as a single PNG.

The picture is a broadsheet-style newspaper front page drawn with Pillow:
a masthead, one main story (the Zelenskyy BBC interview), three short
stories (Taiwan, Hormuz, Gaza) and a news ticker along the bottom.
Everything is drawn from the constants below, with fixed fonts and no
randomness or timestamps, so two runs produce byte-identical output.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 48
CONTENT_W = SIZE - 2 * MARGIN

IVORY = (246, 241, 229)
INK = (20, 22, 26)
NAVY = (27, 42, 74)
DARK_RED = (140, 43, 35)
GRAY = (96, 94, 88)
RULE = (52, 52, 48)
PANEL_TEXT = (240, 235, 220)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER_NAME = "THE WORLD DAILY"
DATE_LINE = "Saturday, 28 November 2026"
EDITION_LINE = "INTERNATIONAL EDITION"
NUMBER_LINE = "No. 28,114"

MAIN_KICKER = "UKRAINE  —  THE BBC INTERVIEW"
MAIN_HEADLINE = ["ZELENSKYY:", "\u201cHE CAN'T BE", "A FRIEND\u201d"]
MAIN_BODY = (
    "President Volodymyr Zelenskyy used a BBC interview to reject "
    "Donald Trump's description of Vladimir Putin as \u201cmy friend\u201d, "
    "likening it to calling Hitler a friend in the Second World War. "
    "He also accused Washington of delaying Patriot missile deliveries."
)
QUOTE_TEXT = "\u201cHe is an invader and a murderer. He can't be a friend.\u201d"
QUOTE_BY = "PRESIDENT ZELENSKYY, TO THE BBC"

STORIES = [
    (
        "TAIWAN",
        "KMT HOLDS TAIPEI, LOSES TAICHUNG",
        "The KMT held Taipei and New Taipei, but the DPP upset "
        "Taichung. Voters backed nuclear restarts.",
    ),
    (
        "STRAIT OF HORMUZ",
        "U.S. DISABLES SHIP IN IRAN BLOCKADE",
        "CENTCOM said U.S. fire disabled the Pacific Archer in the "
        "Gulf of Oman — the 15th ship stopped. Iran vows Hormuz "
        "stays shut.",
    ),
    (
        "GAZA",
        "MSF: 2 STAFF KILLED IN GAZA STRIKE",
        "An Israeli strike on Gaza City killed two guards at an MSF "
        "clinic Friday night — MSF's 17th staffer killed.",
    ),
]

TICKER_LINES = [
    "KUNAR SCHOOL BLAST: 7 STUDENTS KILLED  •  VICTORIA: LABOR WIPED OUT AFTER 12 YEARS",
    "RUSSIA CLAIMS 1,246 DRONES DOWNED  •  SPAIN VOTES SUNDAY  •  PERU HELICOPTER CRASH: 8 DEAD",
]

_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if text_w(draw, trial, fnt) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, fnt, leading, fill):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, text, y, fnt, fill):
    w = text_w(draw, text, fnt)
    draw.text(((SIZE - w) / 2, y), text, font=fnt, fill=fill)


def rule(draw, y, weight=3, fill=RULE):
    draw.rectangle([MARGIN, y, SIZE - MARGIN, y + weight - 1], fill=fill)


def fit_size(draw, text, path, start, max_w, floor=12):
    """Largest font size at or below start that keeps text within max_w."""
    size = start
    while size > floor and text_w(draw, text, font(path, size)) > max_w:
        size -= 1
    return size


def draw_masthead(draw):
    rule(draw, 32, 7)
    rule(draw, 45, 2)
    centered(draw, PAPER_NAME, 54, font(SERIF_BOLD, 80), INK)
    info = font(SANS, 18)
    draw.text((MARGIN, 148), DATE_LINE, font=info, fill=INK)
    centered(draw, EDITION_LINE, 148, info, INK)
    w = text_w(draw, NUMBER_LINE, info)
    draw.text((SIZE - MARGIN - w, 148), NUMBER_LINE, font=info, fill=INK)
    rule(draw, 178, 2)
    rule(draw, 185, 5)


def draw_main(draw):
    draw.text((MARGIN, 204), MAIN_KICKER, font=font(SANS_BOLD, 22), fill=DARK_RED)
    draw_lines(draw, MAIN_HEADLINE, MARGIN, 228, font(SERIF_BOLD, 88), 100, INK)
    body = wrap_text(draw, MAIN_BODY, font(SERIF, 21), 536)
    draw_lines(draw, body, MARGIN, 538, font(SERIF, 21), 30, INK)
    draw.rectangle([604, 538, 605, 734], fill=RULE)
    draw.rectangle([624, 538, 976, 734], fill=NAVY)
    quote = wrap_text(draw, QUOTE_TEXT, font(SERIF, 29), 976 - 624 - 48)
    draw_lines(draw, quote, 648, 562, font(SERIF, 29), 39, PANEL_TEXT)
    by_size = fit_size(draw, QUOTE_BY, SANS_BOLD, 14, 976 - 648 - 24)
    draw.text((648, 692), QUOTE_BY, font=font(SANS_BOLD, by_size), fill=PANEL_TEXT)


def draw_stories(draw):
    rule(draw, 750, 3)
    col_w = (CONTENT_W - 2 * 20) // 3
    head_f = font(SERIF_BOLD, 22)
    body_f = font(SERIF, 17)
    for i, (label, headline, body) in enumerate(STORIES):
        x = MARGIN + i * (col_w + 20)
        draw.text((x, 766), label, font=font(SANS_BOLD, 19), fill=NAVY)
        head_lines = wrap_text(draw, headline, head_f, col_w)
        y = draw_lines(draw, head_lines, x, 790, head_f, 26, INK)
        body_lines = wrap_text(draw, body, body_f, col_w)
        draw_lines(draw, body_lines, x, y + 4, body_f, 23, INK)


def draw_ticker(draw):
    draw.rectangle([0, 960, SIZE, SIZE], fill=INK)
    for i, line in enumerate(TICKER_LINES):
        size = fit_size(draw, line, SANS_BOLD, 21, 968)
        centered(draw, line, 968 + i * 28, font(SANS_BOLD, size), PANEL_TEXT)


def build():
    img = Image.new("RGB", (SIZE, SIZE), IVORY)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_main(draw)
    draw_stories(draw)
    draw_ticker(draw)
    return img


if __name__ == "__main__":
    build().save("entry.png", format="PNG")
