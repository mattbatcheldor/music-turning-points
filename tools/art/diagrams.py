"""Original explanatory diagrams for Music Turning Points.

Every figure here is drawn in code on a 750 by 500 canvas, so no photograph, scan,
sleeve or third party image is used. Each diagram shows only facts that appear in
the case's cited sources. Text is large so that it stays legible at phone width.
Usage: python tools/art/diagrams.py edition_02 assets
"""
import math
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
    """Illustrative 1920 recording session. A silhouette, not a portrait of any real person."""
    b = ('<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ba82" stop-opacity=".34"/>'
         '<stop offset="1" stop-color="#f3ba82" stop-opacity=".03"/></linearGradient>'
         '<linearGradient id="horn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a3a"/><stop offset="1" stop-color="#e9b27a"/></linearGradient></defs>')
    b += '<polygon points="300,0 450,0 640,500 120,500" fill="url(#beam)"/>'
    b += '<rect x="0" y="446" width="750" height="54" fill="#120c16"/>'
    b += f'<line x1="0" y1="446" x2="750" y2="446" stroke="{LINE}" stroke-width="2"/>'
    # horn on a stand, mouth facing the singer
    b += f'<line x1="600" y1="318" x2="600" y2="446" stroke="{COPPER}" stroke-width="7"/><line x1="560" y1="446" x2="640" y2="446" stroke="{COPPER}" stroke-width="9"/>'
    b += '<path d="M 612 292 L 462 196 L 462 392 L 612 322 Z" fill="url(#horn)" stroke="#f3ba82" stroke-width="2"/>'
    b += f'<ellipse cx="462" cy="294" rx="20" ry="98" fill="#1b1220" stroke="{GOLD}" stroke-width="3"/>'
    # sound arcs between singer and horn
    cx, cy = 392, 300
    for r, o in [(34, .8), (58, .6), (82, .4)]:
        b += f'<path d="M {cx + r * .64:.0f} {cy - r * .77:.0f} A {r} {r} 0 0 1 {cx + r * .64:.0f} {cy + r * .77:.0f}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-opacity="{o}" stroke-linecap="round"/>'
    # singer silhouette in a cloche hat and dropped waist dress
    ink = '#0b070d'
    b += f'<path d="M 286 446 L 304 300 Q 322 276 346 296 L 372 446 Z" fill="{ink}"/>'
    b += f'<circle cx="326" cy="262" r="25" fill="{ink}"/>'
    b += f'<path d="M 298 262 Q 296 226 326 224 Q 356 226 352 258 Q 330 248 298 262 Z" fill="{ink}"/>'
    b += f'<path d="M 346 306 L 392 322" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    b += f'<path d="M 352 232 Q 356 262 348 288 L 372 446" fill="none" stroke="{GOLD}" stroke-width="2.5" stroke-opacity=".55"/>'
    # a disc in the foreground
    ox, oy = 138, 430
    b += f'<circle cx="{ox}" cy="{oy}" r="84" fill="{ink}" stroke="{COPPER}" stroke-width="3"/>'
    for r in (72, 62, 52, 42):
        b += f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="#3b2a3f" stroke-width="2"/>'
    b += f'<circle cx="{ox}" cy="{oy}" r="26" fill="{COPPER}"/><circle cx="{ox}" cy="{oy}" r="4" fill="{ink}"/>'
    return frame('A 1920 recording session, illustrated', 'Silhouette of a singer facing a recording horn, with a disc in the foreground.', b)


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


def edition02_cover():
    ink = '#0b070d'
    b = ('<defs><linearGradient id="horn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a3a"/><stop offset="1" stop-color="#e9b27a"/></linearGradient>'
         '<linearGradient id="mic" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfd2d8"/><stop offset="1" stop-color="#6f7480"/></linearGradient></defs>')
    b += f'<circle cx="375" cy="560" r="300" fill="{ink}" stroke="{LINE}" stroke-width="3"/>'
    for r in (270, 240, 210, 180):
        b += f'<circle cx="375" cy="560" r="{r}" fill="none" stroke="#2f2132" stroke-width="2"/>'
    # acoustic horn, left
    b += f'<line x1="120" y1="252" x2="120" y2="410" stroke="{COPPER}" stroke-width="8"/><line x1="84" y1="410" x2="156" y2="410" stroke="{COPPER}" stroke-width="10"/>'
    b += '<path d="M 40 196 L 232 96 L 232 292 L 40 216 Z" fill="url(#horn)" stroke="#f3ba82" stroke-width="2"/>'
    b += f'<ellipse cx="232" cy="194" rx="22" ry="98" fill="#1b1220" stroke="{GOLD}" stroke-width="3"/>'
    # one wave that gathers strength on its way to the microphone
    pts = []
    for i in range(0, 241, 4):
        x = 276 + i
        amp = 6 + 44 * (i / 240)
        pts.append(f'{x},{194 + amp * math.sin(i / 13):.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    # microphone on a stand, right
    b += f'<line x1="620" y1="262" x2="620" y2="410" stroke="{COPPER}" stroke-width="8"/><line x1="580" y1="410" x2="660" y2="410" stroke="{COPPER}" stroke-width="10"/>'
    b += f'<path d="M 584 168 Q 584 262 620 262 Q 656 262 656 168" fill="none" stroke="{COPPER}" stroke-width="6"/>'
    b += '<rect x="590" y="104" width="60" height="148" rx="30" fill="url(#mic)" stroke="#faf0dd" stroke-width="2"/>'
    for y in range(124, 240, 16):
        b += f'<line x1="596" y1="{y}" x2="644" y2="{y}" stroke="#3b3f48" stroke-width="3"/>'
    b += t(40, 474, '1920', 56, GOLD, font=SERIF, style='italic') + t(710, 474, '1942', 56, GOLD, 'end', SERIF, style='italic')
    b += f'<line x1="190" y1="456" x2="560" y2="456" stroke="{COPPER}" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>'
    return frame('From horn to microphone', 'Acoustic horn on the left, a microphone on the right, a sound wave growing between them.', b)



# ---------------------------------------------------------------- Edition 03
INKB = '#0b070d'


def disc(cx, cy, r, grooves=5, label=None, hole=4, fill=INKB):
    d = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{COPPER}" stroke-width="3"/>'
    for i in range(grooves):
        gr = r * (0.94 - i * (0.5 / max(grooves, 1)))
        d += f'<circle cx="{cx}" cy="{cy}" r="{gr:.1f}" fill="none" stroke="#3b2a3f" stroke-width="2"/>'
    if label:
        d += f'<circle cx="{cx}" cy="{cy}" r="{label}" fill="{COPPER}"/>'
    d += f'<circle cx="{cx}" cy="{cy}" r="{hole}" fill="{INKB}"/>'
    return d


def mus002():
    b = ''
    for i in range(8):
        y = 48 + i * 36
        b += f'<rect x="40" y="{y}" width="670" height="26" rx="3" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
        w = 120 + (i * 83) % 300 if i < 7 else 0
        if i < 7:
            b += f'<rect x="40" y="{y}" width="{min(w + 150, 430)}" height="26" rx="3" fill="{COPPER}" fill-opacity="{0.9 - i * 0.07:.2f}"/>'
    b += f'<rect x="44" y="{48 + 7 * 36}" width="0" height="26"/>'
    b += f'<line x1="470" y1="30" x2="470" y2="336" stroke="{GOLD}" stroke-width="5"/>'
    b += f'<circle cx="470" cy="{48 + 7 * 36 + 13}" r="12" fill="{GOLD}"/>'
    b += t(40, 400, '8', 80, GOLD, font=SERIF, style='italic') + t(110, 400, 'tracks on one inch tape', 27, PAPER)
    b += t(40, 452, '$10,000', 46, PAPER, font=SERIF) + t(300, 452, 'around 1955', 27, MUTED)
    return frame('Layered recording', 'Eight tape tracks, built up in layers.', b)


def mus023():
    b = disc(190, 250, 165, 9, 52, 6)
    b += t(400, 150, '33\u2153', 120, GOLD, font=SERIF, style='italic') + t(400, 196, 'rpm', 30, PAPER)
    b += t(400, 310, '23', 96, GOLD, font=SERIF, style='italic') + t(400, 356, 'minutes a side', 30, PAPER)
    b += t(400, 432, 'Waldorf Astoria, June 1948', 25, MUTED)
    return frame('The long playing record', 'A twelve inch disc with speed and playing time.', b)


def mus024():
    k = 165 / 6   # pixels per inch: 12 in disc has radius 6 in
    b = disc(200, 240, 6 * k, 8, 30, 5)
    b += disc(555, 240, 3.5 * k, 5, 22, 0) + f'<circle cx="555" cy="240" r="{0.75 * k:.1f}" fill="{INK}" stroke="{GOLD}" stroke-width="3"/>'
    b += t(200, 468, '12 inch, 33\u2153', 30, PAPER, 'middle') + t(555, 468, '7 inch, 45', 30, PAPER, 'middle')
    return frame('The 45 beside the LP, drawn to scale', 'A seven inch disc beside a twelve inch disc.', b)


def mus025():
    b = ''
    pts = []
    for i in range(0, 671, 5):
        v = 52 * math.sin(i / 21)
        v = max(-30, min(30, v * 1.0)) if i > 335 else v * (0.55 + i / 700)
        pts.append(f'{40 + i},{92 + v:.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<rect x="215" y="170" width="320" height="285" rx="14" fill="#2a1d2c" stroke="{COPPER}" stroke-width="4"/>'
    for y in range(190, 440, 22):
        b += f'<line x1="232" y1="{y}" x2="518" y2="{y}" stroke="#3a2a3d" stroke-width="2"/>'
    b += f'<circle cx="375" cy="318" r="104" fill="{INKB}" stroke="{COPPER}" stroke-width="5"/>'
    for r in (88, 72, 56, 40):
        b += f'<circle cx="375" cy="318" r="{r}" fill="none" stroke="#3f2d42" stroke-width="3"/>'
    b += '<path d="M 330 262 L 372 300 L 360 330 L 396 352 L 380 392 L 340 366 L 322 326 Z" fill="#faf0dd" fill-opacity=".92" stroke="#c8b8b8" stroke-width="2"/>'
    b += f'<path d="M 300 272 L 322 300 M 438 284 L 410 306 M 430 372 L 400 352" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
    return frame('A damaged amplifier, illustrated', 'A guitar amplifier with a stuffed speaker cone and a distorted wave above it.', b)


def figure(cx, base, h, w, hat=False):
    top = base - h
    d = f'<path d="M {cx - w} {base} L {cx - w * .7} {top + h * .3} Q {cx} {top + h * .2} {cx + w * .7} {top + h * .3} L {cx + w} {base} Z" fill="{INKB}"/>'
    d += f'<circle cx="{cx}" cy="{top + h * .13}" r="{h * .085:.1f}" fill="{INKB}"/>'
    if hat:
        d += f'<path d="M {cx - h * .09:.0f} {top + h * .09:.0f} Q {cx} {top - h * .04:.0f} {cx + h * .09:.0f} {top + h * .09:.0f} Z" fill="{INKB}"/>'
    return d


def mus026():
    b = '<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ba82" stop-opacity=".3"/><stop offset="1" stop-color="#f3ba82" stop-opacity=".03"/></linearGradient></defs>'
    b += '<polygon points="290,0 460,0 650,500 100,500" fill="url(#beam)"/>'
    b += f'<rect x="0" y="448" width="750" height="52" fill="#120c16"/><line x1="0" y1="448" x2="750" y2="448" stroke="{LINE}" stroke-width="2"/>'
    # upright bass player (left), singer with guitar (centre), guitarist (right)
    b += figure(190, 448, 250, 42)
    b += f'<ellipse cx="236" cy="372" rx="34" ry="52" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/><line x1="236" y1="320" x2="244" y2="196" stroke="{COPPER}" stroke-width="6"/>'
    b += figure(375, 448, 275, 46, hat=False)
    b += f'<ellipse cx="408" cy="330" rx="28" ry="22" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/><line x1="428" y1="322" x2="480" y2="290" stroke="{COPPER}" stroke-width="6"/>'
    b += figure(560, 448, 262, 44)
    b += f'<rect x="522" y="318" width="64" height="24" rx="10" fill="#3a2418" stroke="{COPPER}" stroke-width="3" transform="rotate(-18 554 330)"/>'
    b += f'<line x1="375" y1="300" x2="375" y2="448" stroke="{COPPER}" stroke-width="4"/><circle cx="375" cy="284" r="14" fill="{GOLD}"/>'
    return frame('A 1954 studio session, illustrated', 'Three silhouettes around a single microphone.', b)


def mus027():
    b = f'<rect x="90" y="60" width="230" height="380" rx="34" fill="#a8392f" stroke="{GOLD}" stroke-width="4"/>'
    b += f'<circle cx="205" cy="165" r="60" fill="#7e2a22" stroke="#e9c9a0" stroke-width="4"/>'
    for r in (46, 32, 18):
        b += f'<circle cx="205" cy="165" r="{r}" fill="none" stroke="#e9c9a0" stroke-width="2" stroke-opacity=".6"/>'
    for y in range(262, 410, 18):
        b += f'<line x1="124" y1="{y}" x2="286" y2="{y}" stroke="#e9c9a0" stroke-width="5" stroke-linecap="round" stroke-opacity=".75"/>'
    b += f'<circle cx="150" cy="104" r="12" fill="#e9c9a0"/><circle cx="260" cy="104" r="8" fill="#e9c9a0"/>'
    b += t(400, 170, '$49.95', 96, GOLD, font=SERIF, style='italic') + t(400, 214, 'launch price', 28, PAPER)
    b += t(400, 320, '4', 90, GOLD, font=SERIF, style='italic') + t(470, 320, 'transistors', 30, PAPER)
    b += t(400, 420, '100,000+ in a year', 30, PAPER)
    return frame('The Regency TR-1, illustrated', 'A pocket radio with price and transistor count.', b)


def mus028():
    b = f'<g transform="rotate(-8 375 250)"><rect x="20" y="150" width="710" height="200" fill="{INKB}" stroke="{COPPER}" stroke-width="3"/>'
    for x in range(34, 720, 34):
        b += f'<rect x="{x}" y="160" width="16" height="22" rx="3" fill="{PANEL}"/><rect x="{x}" y="318" width="16" height="22" rx="3" fill="{PANEL}"/>'
    for i, x in enumerate((60, 270, 480)):
        b += f'<rect x="{x}" y="196" width="190" height="108" fill="#2a1d2c" stroke="{LINE}" stroke-width="2"/>'
    b += f'<polygon points="125,224 125,276 170,250" fill="{GOLD}"/></g>'
    b += disc(110, 90, 56, 3, 18, 3)
    b += t(190, 78, '1954', 40, GOLD, font=SERIF, style='italic') + t(190, 112, 'B-side', 28, PAPER)
    b += t(600, 460, '1', 130, GOLD, 'end', SERIF, style='italic') + t(690, 460, 'in 1955', 30, PAPER, 'end')
    return frame('From B-side to number one', 'A record, a film strip and a number one.', b)


def edition03_cover():
    b = disc(250, 290, 205, 10, 66, 6) + disc(520, 200, 118, 6, 40, 4) + f'<circle cx="520" cy="200" r="19" fill="{INK}" stroke="{GOLD}" stroke-width="3"/>'
    b += f'<rect x="590" y="262" width="110" height="190" rx="24" fill="#a8392f" stroke="{GOLD}" stroke-width="3"/>'
    b += f'<circle cx="645" cy="320" r="34" fill="#7e2a22" stroke="#e9c9a0" stroke-width="3"/>'
    for y in range(378, 440, 14):
        b += f'<line x1="610" y1="{y}" x2="680" y2="{y}" stroke="#e9c9a0" stroke-width="4" stroke-linecap="round" stroke-opacity=".75"/>'
    b += t(40, 478, '1948', 56, GOLD, font=SERIF, style='italic') + t(710, 56, '1957', 56, GOLD, 'end', SERIF, style='italic')
    return frame('Formats and sounds, 1948 to 1957', 'A long playing disc, a 45, and a pocket radio.', b)


SETS = {'edition_02': {'mus-014': mus014, 'mus-015': mus015, 'mus-016': mus016, 'mus-017': mus017, 'mus-018': mus018,
                       'mus-019': mus019, 'mus-020': mus020, 'mus-021': mus021, 'mus-022': mus022, 'mus-096': mus096, 'edition-02': edition02_cover},
        'edition_03': {'mus-002': mus002, 'mus-023': mus023, 'mus-024': mus024, 'mus-025': mus025, 'mus-026': mus026,
                       'mus-027': mus027, 'mus-028': mus028, 'edition-03': edition03_cover}}

if __name__ == '__main__':
    out = Path(sys.argv[2])
    for name, fn in SETS[sys.argv[1]].items():
        (out / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
