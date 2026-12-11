"""Original explanatory diagrams for Music Turning Points.

Every figure here is drawn in code on a 750 by 500 canvas, so no photograph, scan,
sleeve or third party image is used. Each diagram shows only facts that appear in
the case's cited sources. Text is large so that it stays legible at phone width.
Usage: python tools/art/diagrams.py edition_02 assets
"""
import sys
from html import escape
from pathlib import Path

INK, PANEL, PAPER, GOLD, COPPER, MUTED, LINE = '#19121d', '#2c202e', '#faf0dd', '#f3ba82', '#d9a06c', '#c8b8b8', '#574253'
SERIF = "Georgia,'Times New Roman',serif"
SANS = "system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


def t(x, y, s, size=26, fill=PAPER, anchor='start', font=SANS, weight=400, style='normal'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-family="{font}" '
            f'font-weight="{weight}" font-style="{style}">{escape(s)}</text>')


def lines(x, y, rows, size=26, gap=34, **kw):
    return ''.join(t(x, y + i * gap, r, size, **kw) for i, r in enumerate(rows))


def box(x, y, w, h, fill=PANEL, stroke=LINE, dash=None, r=4):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"{d}/>'


def arrow(x1, y1, x2, y2, color=COPPER):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 12 * math.cos(a), y2 - 12 * math.sin(a)
    p1 = (hx + 9 * math.cos(a + 1.57), hy + 9 * math.sin(a + 1.57))
    p2 = (hx + 9 * math.cos(a - 1.57), hy + 9 * math.sin(a - 1.57))
    return (f'<line x1="{x1}" y1="{y1}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{color}" stroke-width="3"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')


def frame(title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 750 500" width="750" height="500" role="img">'
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>'
            f'<defs><radialGradient id="g" cx="15%" cy="0%" r="90%"><stop offset="0" stop-color="#3a2339"/><stop offset="1" stop-color="{INK}"/></radialGradient></defs>'
            f'<rect width="750" height="500" fill="url(#g)"/>{body}</svg>')


# ---------------------------------------------------------------- Edition 02

def mus014():
    rows = [('NPR: first month', 75000, '75,000'), ('Henry Ford Museum: first month', 70000, '70,000+'), ('Library of Congress: "reputedly"', 250000, '250,000+')]
    scale = 500 / 250000
    b = t(40, 58, 'Reported sales of Crazy Blues', 30, GOLD, font=SERIF, style='italic')
    for i, (label, n, shown) in enumerate(rows):
        y = 100 + i * 113
        w = n * scale
        b += t(40, y, label, 26, MUTED)
        b += f'<rect x="40" y="{y + 14}" width="{w:.0f}" height="46" fill="{COPPER}" fill-opacity=".85" stroke="{GOLD}" stroke-width="2" stroke-dasharray="7 5"/>'
        b += t(40 + w + 16, y + 50, shown, 40, PAPER, font=SERIF)
    b += t(40, 468, 'Dashed bars: reported figures, none audited', 24, GOLD, style='italic')
    return frame('Three reported sales figures for Crazy Blues', 'Bar chart of three unaudited sales claims.', b)


def mus015():
    steps = [('Returns phoned in', 'Harding v Cox, 2 Nov 1920'), ('Read at a microphone', 'records played between'),
             ('100 watt transmitter', 'shed atop the East Pittsburgh plant'), ('About 18 hours on air', 'estimated audience: 1,000')]
    b = ''
    for i, (a, c) in enumerate(steps):
        y = 36 + i * 112
        b += box(40, y, 670, 84, PANEL, COPPER if i == 2 else LINE)
        b += t(66, y + 40, a, 32, PAPER, font=SERIF) + t(66, y + 72, c, 25, MUTED)
        b += t(676, y + 56, str(i + 1), 44, GOLD, 'end', SERIF, style='italic')
        if i < 3:
            b += arrow(375, y + 86, 375, y + 110)
    return frame('The KDKA signal path', 'Four stages from phoned returns to an estimated audience.', b)


def mus016():
    b = t(40, 52, 'Acoustic, until about 1925', 28, GOLD, font=SERIF, style='italic')
    x = 40
    for i, s in enumerate(['Voice', 'Horn', 'Cutting stylus']):
        b += box(x, 70, 200, 72, PANEL) + t(x + 100, 116, s, 27, PAPER, 'middle')
        if i < 2:
            b += arrow(x + 204, 106, x + 231, 106)
        x += 235
    b += t(40, 232, 'Electrical, from 1925', 28, GOLD, font=SERIF, style='italic')
    x = 40
    for i, s in enumerate(['Voice', 'Microphone', 'Amplifier', 'Stylus']):
        b += box(x, 250, 148, 72, PANEL, COPPER) + t(x + 74, 296, s, 24, PAPER, 'middle')
        if i < 3:
            b += arrow(x + 151, 286, x + 173, 286)
        x += 174
    b += t(40, 392, '9 Feb 1925', 30, GOLD, font=SERIF) + t(40, 424, "Victor's first electrical test", 25, MUTED)
    b += t(400, 392, '18 Mar 1925', 30, GOLD, font=SERIF) + t(400, 424, 'Victor contracts to use it', 25, MUTED)
    return frame('Acoustic and electrical recording compared', 'Two signal paths, then two 1925 dates.', b)


def mus017():
    b = t(60, 150, '76', 130, GOLD, font=SERIF, style='italic') + t(60, 196, 'performances', 30, PAPER)
    b += t(420, 150, '19', 130, GOLD, font=SERIF, style='italic') + t(420, 196, 'acts', 30, PAPER)
    b += f'<line x1="60" y1="285" x2="690" y2="285" stroke="{LINE}" stroke-width="3"/>'
    for x, d, s, a in [(80, '22 Jul', 'studio set up', 'start'), (375, '25 Jul', 'first session', 'middle'), (670, '5 Aug', 'Peer leaves', 'end')]:
        b += f'<circle cx="{x}" cy="285" r="9" fill="{COPPER}"/>' + t(x, 250, d, 30, GOLD, a, SERIF) + t(x, 334, s, 25, MUTED, a)
    b += box(40, 372, 310, 92, PANEL, COPPER) + t(195, 412, 'One payment', 30, PAPER, 'middle', SERIF) + t(195, 446, 'to record', 25, MUTED, 'middle')
    b += t(375, 428, '+', 48, GOLD, 'middle', SERIF)
    b += box(400, 372, 310, 92, PANEL, COPPER) + t(555, 412, 'Profit share', 30, PAPER, 'middle', SERIF) + t(555, 446, 'on copyrighted songs', 25, MUTED, 'middle')
    return frame('How the Bristol sessions worked', 'Counts, dates and the payment model.', b)


def mus018():
    items = [('1934 to 35', ["Let's Dance,", 'weekly on radio']), ('21 Aug 1935', ['Palomar Ballroom,', 'broadcast nationally']),
             ('1935 to 39', ['Wilson, Hampton and', 'Christian join']), ('16 Jan 1938', ['Carnegie Hall', 'concert'])]
    b = f'<line x1="206" y1="40" x2="206" y2="460" stroke="{LINE}" stroke-width="3"/>'
    for i, (d, rows) in enumerate(items):
        y = 78 + i * 112
        hot = i == 1
        b += f'<circle cx="206" cy="{y}" r="{13 if hot else 9}" fill="{GOLD if hot else COPPER}"/>'
        b += t(176, y + 10, d, 30, GOLD if hot else PAPER, 'end', SERIF, style='italic')
        b += lines(240, y + 2, rows, 27, 34, fill=PAPER if hot else MUTED)
    return frame('Goodman from radio to Carnegie Hall', 'Dated spine of the Goodman story.', b)


def mus019():
    b = box(40, 40, 300, 130, PANEL, COPPER) + t(190, 96, 'Tape master', 36, PAPER, 'middle', SERIF) + t(190, 140, 'Magnetophon K1, 1935', 25, MUTED, 'middle')
    b += arrow(345, 105, 405, 105)
    b += box(410, 40, 300, 130, PANEL, COPPER) + t(560, 96, 'Disc', 36, PAPER, 'middle', SERIF) + t(560, 140, '"Voices of Spring"', 25, MUTED, 'middle')
    b += t(40, 238, 'Same year, 1935: a German record company', 25, GOLD, style='italic')
    b += t(40, 270, 'releases its first disc struck from a tape master', 25, GOLD, style='italic')
    for i, (d, s) in enumerate([('1941', 'Weber adds AC bias'), ('1947 to 48', 'Mullin machines on Philco Radio Time'), ('Then', 'Crosby helps fund ten Ampex 200A')]):
        y = 340 + i * 58
        b += t(40, y, d, 32, GOLD, font=SERIF, style='italic') + t(230, y, s, 26, PAPER)
    return frame('From the German tape master to Ampex', 'Master-and-copy pairing and the postwar chain.', b)


def mus020():
    x = lambda yr: 60 + (yr - 1936) * (630 / 54)
    b = f'<line x1="60" y1="250" x2="690" y2="250" stroke="{LINE}" stroke-width="4"/>'
    pts = [(1936, '1936', 'San Antonio', 'start', 150), (1961, '1961', 'LP of 16 takes', 'middle', 150), (1990, '1990', 'Box set', 'end', 150)]
    for yr, d, s, a, _ in pts:
        px = x(yr)
        b += f'<circle cx="{px:.0f}" cy="250" r="14" fill="{GOLD}"/>' + t(px, 190, d, 44, GOLD, a, SERIF, style='italic') + t(px, 312, s, 27, PAPER, a)
    b += t(x(1990), 354, '29 songs, 41 takes', 25, MUTED, 'end') + t(x(1990), 388, 'about 600,000 buyers', 25, MUTED, 'end') + t(x(1990), 422, 'in the first year', 25, MUTED, 'end')
    b += t(375, 100, '54 years from session to box set', 28, MUTED, 'middle', SERIF, style='italic')
    return frame('Robert Johnson, 1936 to 1990', 'Three dates on a proportional timeline.', b)


def mus021():
    rows = [('Dec 1938', '', ['Holiday books nine months', 'at Café Society']), ('Late 1938', 'or early 1939', ['Meeropol brings her', 'the poem']),
            ('20 Apr 1939', '', ['She records it for', 'the Commodore label']), ('Charts', '', ['Number 16, the best', 'seller of her career'])]
    b = ''
    for i, (d, d2, txt) in enumerate(rows):
        y = 40 + i * 78
        hot = i == 2
        b += box(40, y, 670, 68, PANEL, COPPER if hot else LINE)
        b += t(60, y + (34 if d2 else 44), d, 29, GOLD, font=SERIF, style='italic')
        if d2:
            b += t(60, y + 60, d2, 22, MUTED)
        b += lines(300, y + 29, txt, 25, 30, fill=PAPER)
    b += box(40, 372, 670, 92, INK, MUTED, dash='9 7') + t(375, 412, 'Not in the cited record:', 27, GOLD, 'middle', SERIF, style='italic') + t(375, 448, 'where she first sang it', 28, PAPER, 'middle')
    return frame('Strange Fruit, the documented path', 'Four documented steps and one stated gap.', b)


def mus022():
    x = lambda m: 60 + m * (630 / 36)   # months from Aug 1942, axis to Aug 1945
    b = f'<line x1="60" y1="330" x2="690" y2="330" stroke="{LINE}" stroke-width="3"/>'
    for m, lab in [(5, '1943'), (17, '1944'), (29, '1945')]:
        b += f'<line x1="{x(m):.0f}" y1="322" x2="{x(m):.0f}" y2="338" stroke="{MUTED}" stroke-width="3"/>' + t(x(m), 372, lab, 25, MUTED, 'middle')
    b += f'<rect x="{x(0):.0f}" y="200" width="{x(27.3) - x(0):.0f}" height="64" fill="{COPPER}" fill-opacity=".85" stroke="{GOLD}" stroke-width="2"/>'
    b += t(x(13.6), 242, 'No recording sessions', 30, INK, 'middle', SERIF, 600)
    b += t(60, 118, '27', 96, GOLD, font=SERIF, style='italic') + t(176, 118, 'months', 34, PAPER)
    b += t(x(0), 184, '1 Aug 1942', 26, PAPER) + t(x(27.3), 184, 'Nov 1944', 26, PAPER, 'end')
    b += t(60, 428, '1943: Decca and Capitol settle', 26, MUTED)
    b += t(60, 464, 'Victor and Columbia hold out', 26, MUTED)
    return frame('The 1942 recording ban', 'Bar spanning August 1942 to November 1944.', b)


def mus096():
    days = ['M', 'T', 'W', 'T', 'F', 'S', 'S']
    b = t(40, 56, 'Every month', 30, GOLD, font=SERIF, style='italic')
    for i, d in enumerate(days):
        cx = 40 + i * 48
        b += t(cx + 21, 106, d, 24, MUTED, 'middle')
        for r in range(4):
            hot = (i == 3 and r == 0)
            b += f'<rect x="{cx}" y="{122 + r * 48}" width="42" height="42" rx="3" fill="{COPPER if hot else PANEL}" stroke="{GOLD if hot else LINE}" stroke-width="2"/>'
    b += t(40, 350, 'First Thursday,', 30, PAPER, font=SERIF) + t(40, 388, 'live from Cairo', 30, PAPER, font=SERIF)
    b += t(400, 150, '4 to 6', 96, GOLD, font=SERIF, style='italic') + t(400, 196, 'hours of listening', 28, PAPER)
    b += t(400, 270, '1930s', 56, GOLD, font=SERIF, style='italic') + t(400, 312, 'to the early 1970s', 28, PAPER)
    b += t(400, 408, 'Shops closed across the', 25, MUTED) + t(400, 440, 'Arab world, as reported', 25, MUTED)
    return frame('The monthly Umm Kulthum broadcast', 'Calendar with first Thursday marked.', b)


SETS = {'edition_02': {'mus-014': mus014, 'mus-015': mus015, 'mus-016': mus016, 'mus-017': mus017, 'mus-018': mus018,
                       'mus-019': mus019, 'mus-020': mus020, 'mus-021': mus021, 'mus-022': mus022, 'mus-096': mus096}}

if __name__ == '__main__':
    out = Path(sys.argv[2])
    for name, fn in SETS[sys.argv[1]].items():
        (out / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
