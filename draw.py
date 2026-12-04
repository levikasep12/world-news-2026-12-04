"""Render the 4 December 2026 world-news front page to entry.png.

Local build tool only: the graded entrypoint (main.py) copies the
finished PNG and needs no third-party packages. Run: python3 draw.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
PAPER = (247, 243, 234)
CARD = (255, 253, 247)
INK = (20, 24, 31)
MUTED = (84, 90, 102)
RED = (179, 35, 42)
NAVY = (29, 58, 110)
GOLD = (176, 132, 0)
RULE = (196, 188, 168)
SKY = (38, 48, 74)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def skyline(draw, x, y, w, h):
    """Half-mast flag over a dark city silhouette, drawn with shapes."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    ground = y + h - 26
    draw.rectangle([x, ground, x + w, y + h], fill=(16, 20, 32))
    blocks = [(0.04, 0.52), (0.16, 0.38), (0.30, 0.62), (0.46, 0.44),
              (0.60, 0.56), (0.74, 0.40), (0.86, 0.50)]
    for fx, fh in blocks:
        bx = x + int(fx * w)
        bw = int(0.10 * w)
        top = ground - int(fh * h)
        draw.rectangle([bx, top, bx + bw, ground], fill=(24, 30, 48))
        for wy in range(top + 10, ground - 8, 16):
            for wx in range(bx + 5, bx + bw - 6, 11):
                if (wx * 7 + wy * 3) % 5 in (0, 2):
                    draw.rectangle([wx, wy, wx + 4, wy + 6],
                                   fill=(240, 205, 110))
    pole_x = x + int(0.52 * w)
    draw.line([pole_x, y + 14, pole_x, ground], fill=(225, 228, 235), width=4)
    flag_y = y + int(0.34 * h)
    draw.rectangle([pole_x, flag_y, pole_x + 62, flag_y + 21],
                   fill=(0, 91, 187))
    draw.rectangle([pole_x, flag_y + 21, pole_x + 62, flag_y + 42],
                   fill=(255, 213, 0))
    draw.ellipse([x + w - 74, y + 16, x + w - 26, y + 64],
                 fill=(214, 84, 64))


def panel(draw, x, y, w, h, dateline, headline, body):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    draw.rectangle([x, y, x + w, y + 6], fill=NAVY)
    pad = 15
    ty = y + 11
    draw.text((x + pad, ty), dateline, font=font(SANS_B, 15), fill=RED)
    ty += 20
    ty = text_block(draw, x + pad, ty, headline, font(SERIF_B, 21),
                    w - 2 * pad, INK, 24)
    ty += 2
    text_block(draw, x + pad, ty, body, font(SANS, 16.5),
               w - 2 * pad, (42, 47, 58), 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 34

    centred(d, W / 2, 12, "THE WORLD TODAY", font(SERIF_B, 48), INK)
    centred(d, W / 2, 70, "Friday, 4 December 2026  ·  World news in one page",
            font(SANS_B, 20), NAVY)
    d.line([m, 102, W - m, 102], fill=INK, width=3)
    d.line([m, 108, W - m, 108], fill=INK, width=1)

    # Lead story: Kyiv.
    ly = 118
    d.rectangle([m, ly, W - m, ly + 292], fill=CARD, outline=RULE, width=2)
    d.rectangle([m, ly, W - m, ly + 8], fill=RED)
    tx = m + 20
    tw = 598
    d.text((tx, ly + 20), "KYIV — DAY OF MOURNING", font=font(SANS_B, 18),
           fill=RED)
    y = text_block(d, tx, ly + 46, "Kyiv mourns as mall strike kills four",
                   font(SERIF_B, 37), tw, INK, 43)
    y = text_block(
        d, tx, y + 4,
        "A Russian strike hit the Oazis shopping centre above Heroiv "
        "Dnipra metro on Thursday, killing four in a third straight day "
        "of daylight attacks. Kyiv's two-day toll is 13 dead; Friday is "
        "a day of mourning, flags at half-mast.",
        font(SANS, 19), tw, (42, 47, 58), 24)
    text_block(
        d, tx, y + 5,
        "Zelenskyy: Ukraine still waits for Pentagon sign-off on Patriot "
        "interceptors — “our lives depend on this.”",
        font(SERIF, 19), tw, NAVY, 24)
    skyline(d, m + 646, ly + 24, 278, 244)

    # Six panels, two columns by three rows.
    panels = [
        ("WASHINGTON — ECONOMY", "Jobs report Friday, last test before Fed",
         "Payrolls due 08:30 ET; about 90,000 jobs expected after "
         "October's 165,000, unemployment 4.1%. Markets price a 92% "
         "chance of a Fed rise on Dec 9. Claims: 181,000, lowest since "
         "1969."),
        ("THE HAGUE — JUSTICE", "Ressa ends testimony in Duterte trial",
         "Maria Ressa finished testifying Thursday as first prosecution "
         "witness; the judge said her integrity was never challenged. "
         "Rodrigo Duterte denies three murder counts. Witness two is "
         "due Friday."),
        ("LONDON — GAZA", "80 MPs demand urgent Gaza aid",
         "Eighty MPs signed a motion urging urgent action to get aid "
         "into Gaza. Richard Burgon, who tabled it, said UK sanctions "
         "should extend to the Israeli government."),
        ("NYALA — SUDAN", "Drone hits aid guesthouse",
         "A drone hit a humanitarian guesthouse at 2 a.m. Thursday with "
         "UN and aid staff inside; nobody was physically harmed. “We "
         "are not a legitimate target,” said UN coordinator Denise "
         "Brown."),
        ("PLANET — CLIMATE", "Record El Niño to peak Dec–Jan",
         "WMO: the strongest El Niño since 1950 will persist into "
         "2027, Pacific waters 3.6°C above normal. It warns 49 million "
         "more people could face acute food insecurity by late 2027."),
        ("OSLO — NOBEL ROW", "Nobel chair ouster row deepens",
         "Labour dropped chair Jørgen Watne Frydnes, first not renewed "
         "in 125 years. Trump called the committee “politically "
         "controlled”. Frydnes presides at the Dec 10 ceremony for "
         "Navi Pillay."),
    ]
    gx, gy = m, ly + 296
    pw = (W - 2 * m - 14) // 2
    ph = 168
    for i, (dateline, headline, body) in enumerate(panels):
        px = gx + (i % 2) * (pw + 14)
        py = gy + (i // 2) * (ph + 10)
        panel(d, px, py, pw, ph, dateline, headline, body)

    # Bottom strip: sport and diplomacy.
    sy = gy + 3 * (ph + 10) + 2
    d.rectangle([m, sy, W - m, sy + 56], fill=NAVY)
    text_block(
        d, m + 18, sy + 8,
        "GENEVA — Sindarov holds Gukesh, leads the world chess title "
        "match 5–3; Game 9 on Friday.  MOSCOW — Russia summons UK and "
        "French envoys over a “fake” transcript.",
        font(SANS_B, 16.5), W - 2 * m - 36, (245, 246, 250), 21)
    centred(d, W / 2, sy + 60,
            "Friday morning edition · Sources: Reuters, AP, AFP, "
            "Al Jazeera, BBC, UN News, WMO",
            font(SANS, 11), MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
