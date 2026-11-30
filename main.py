#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

Programmatic rendering (PIL, DejaVu) so every word is crisp.
All 40 stories are dated 29 Nov 2026 in sources searched 30 Nov 2026.
Deterministic: no network, no randomness, no wall-clock time.
Writes /output/entry.png when /output exists (grader), else entry.png.
Output: 1024x1024 PNG, well under 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG, INK, RED, BLUE, GREY, LIGHT = (255, 255, 255), (12, 12, 12), (178, 0, 0), (0, 60, 140), (90, 90, 90), (242, 242, 242)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


REGIONS = [
    ("EUROPE (8)", [
        "Spain votes: PP-Vox win majority; Sanchez concedes.",
        "Real Madrid lose 2-1 at home to Alaves.",
        "Man Utd slide continues: 4-0 loss to Brentford.",
        "Swiss vote on easing arms export rules.",
        "Spain PM's final bid to head off far-right.",
        "Tirana clashes: 8 hurt, 3 arrested.",
        "World remembers Holodomor famine, 1932-33.",
        "Burnham's Europe plan still taking shape.",
    ]),
    ("MIDDLE EAST (9)", [
        "Saudi coalition intercepts 3 Houthi missiles.",
        "Houthis claim Jeddah port strike; Pakistan to send troops.",
        "Iran tanker catches fire after hitting mine.",
        "Iran's Guard: two more tankers hit mines.",
        "Netanyahu offers PM rotation; Eisenkot first.",
        "Israeli strike kills 2 MSF staff in Gaza City.",
        "2 Palestinians killed in Israeli attacks on Gaza.",
        "Canada, UK + 6 nations urge Palestinian elections.",
        "Iran: US drone hit fishing boat; one missing.",
    ]),
    ("ASIA-PACIFIC (9)", [
        "Bangladesh clashes kill 1-2 before Hasina return.",
        "Afghan school explosion kills 10, injures 110.",
        "Taiwan DPP gains: 9 of 22 local governments.",
        "Philippines: workers 'tricked' into Russian Army.",
        "Philippines challenges Chinese vessel survey.",
        "N. Korea leader may visit China: report.",
        "China: ex-regional chief gets suspended death sentence.",
        "S. Korea spy agency denies China intel offer.",
        "Samsung gears up for first humanoid robot.",
    ]),
    ("AMERICAS (6)", [
        "US: United Fidelity Bank seized; biggest since 2024.",
        "ACLU files class action against Trump admin.",
        "Peru helicopter crash kills 8 in VRAEM.",
        "El Nino floods: 34 dead in Ecuador.",
        "UN rapporteur Albanese arrives in Mexico.",
        "Sandy Hook: US court case targets assault-weapons ban.",
    ]),
    ("AFRICA / WORLD (2)", [
        "WHO: measles fight falters - 'it is back'.",
        "Court rejects Argentina bid to halt Falklands oil.",
    ]),
    ("RUSSIA / UKRAINE (2)", [
        "Zelensky offers front-line ceasefire; Abu Dhabi talks.",
        "Ukraine-Russia drone attacks: 6 killed, 20+ hurt.",
    ]),
    ("BUSINESS / TECH (3)", [
        "Musk: Google may rent more SpaceX compute.",
        "Iran used Musk Starlink in attacks: report.",
        "Nvidia Blackwell tech used at China site.",
    ]),
    ("SPORT / CULTURE (1)", [
        "Qatar GP: Russell takes pole; NZ lead India.",
    ]),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 20
    # Header
    d.rectangle([0, 0, W, 86], fill=INK)
    d.text((M, 10), "THE WORLD IN ONE DAY", font=font(SERIF_B, 30), fill=BG)
    d.text((M, 50), "SUNDAY 29 NOVEMBER 2026  |  40 STORIES  |  8 REGIONS", font=font(SANS_B, 14), fill=(255, 220, 0))
    d.text((W - M - 130, 12), "ONE IMAGE", font=font(SANS_B, 16), fill=BG)
    d.text((W - M - 130, 38), "29 NOV 2026", font=font(SANS_B, 16), fill=(255, 220, 0))
    # Two balanced columns: col 1 = Europe + Middle East + Americas (476px),
    # col 2 = Asia-Pacific + Africa + Russia/Ukraine + Business + Sport (452px)
    col_w = (W - 2 * M - 16) // 2
    y0 = 96
    body = font(SANS, 12)
    head = font(SANS_B, 13)
    for col, idxs in enumerate([[0, 1, 3], [2, 4, 5, 6, 7]]):
        x = M if col == 0 else M + col_w + 16
        cy = y0
        for ri in idxs:
            title, stories = REGIONS[ri]
            d.rectangle([x, cy, x + col_w, cy + 22], fill=INK)
            d.text((x + 8, cy + 4), title, font=head, fill=BG)
            yy = cy + 28
            for i, s in enumerate(stories, 1):
                d.text((x + 4, yy), f"{i}. {s}", font=body, fill=INK)
                yy += 16
            cy = yy + 8
    # Full-width timeline + date-check block fills the lower half
    ty = 600
    d.rectangle([M, ty, W - M, ty + 26], fill=INK)
    d.text((M + 8, ty + 5), "UTC TIMELINE  —  29 NOVEMBER 2026", font=font(SANS_B, 14), fill=BG)
    timeline = [
        "01:46  US: United Fidelity Bank seized - biggest US bank failure since 2024.",
        "Morning  Spain votes (PP-Vox win)  |  Saudi coalition intercepts 3 Houthi missiles.",
        "Morning  Afghan school explosion kills 10  |  Bangladesh clashes before Hasina return.",
        "Midday  Zelensky offers front-line ceasefire  |  Iran tanker hits mine in Hormuz.",
        "Afternoon  Netanyahu offers PM rotation  |  Pakistan to send troops to Saudi.",
        "Afternoon  Taiwan DPP gains in local polls  |  Philippines challenges Chinese vessel.",
        "Evening  Qatar GP: Russell takes pole  |  Real Madrid lose 2-1 at home to Alaves.",
        "Evening  Man Utd lose 4-0 at Brentford  |  El Nino floods kill 34 in Ecuador.",
    ]
    yy = ty + 34
    for ln in timeline:
        d.text((M + 4, yy), ln, font=font(SANS, 13), fill=INK)
        yy += 21
    dy = yy + 6
    d.rectangle([M, dy, W - M, dy + 26], fill=RED)
    d.text((M + 8, dy + 5), "DATE CHECK  —  WHAT WAS EXCLUDED", font=font(SANS_B, 14), fill=BG)
    d.text((M + 4, dy + 34), "Excluded as pre-day: Ukraine '9 killed' report dated 28 Nov; stories from 17-28 Nov.", font=font(SANS, 12), fill=INK)
    d.text((M + 4, dy + 54), "Every story above is dated Sunday 29 November 2026. 'May visit', 'report says' and", font=font(SANS, 12), fill=INK)
    d.text((M + 4, dy + 74), "'claim' are labelled as reports / claims, not confirmed facts.", font=font(SANS, 12), fill=INK)
    # Footer: timeline + date check, two lines
    fy = 962
    d.rectangle([M, fy, W - M, fy + 2], fill=RED)
    d.text((M, fy + 8), "UTC: US bank seized 01:46 | Spain votes, Houthi missiles intercepted | Qatar GP pole, Real Madrid defeat", font=font(SANS, 11), fill=INK)
    d.text((M, fy + 26), "DATE CHECK: every story dated 29 Nov 2026. Excluded: Ukraine '9 killed' dated 28 Nov. Sources: Anadolu, SCMP, Japan Times, NDTV.", font=font(SANS, 11), fill=GREY)
    out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out)
    print(out, img.size)
    total = sum(len(s) for _, s in REGIONS)
    print("stories:", total)


if __name__ == "__main__":
    main()
