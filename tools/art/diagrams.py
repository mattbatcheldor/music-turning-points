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



# ---------------------------------------------------------------- Edition 04

def mus029():
    b = ''
    old = ['Sales in stores', 'Jukebox plays', 'Radio plays', 'Sheet music', 'Honor roll']
    for i, r in enumerate(old):
        y = 40 + i * 78
        b += box(30, y, 270, 58, PANEL, LINE, dash='6 5') + t(165, y + 39, r, 27, MUTED, 'middle')
    b += t(165, 30, 'Earlier charts', 24, GOLD, 'middle', weight=600)
    b += arrow(312, 245, 392, 245)
    b += box(410, 40, 310, 392, PANEL, COPPER)
    b += t(565, 92, 'Hot 100', 40, GOLD, 'middle', SERIF, style='italic') + t(565, 126, '4 August 1958', 24, MUTED, 'middle')
    for i in range(7):
        y = 160 + i * 38
        b += f'<rect x="440" y="{y}" width="250" height="26" rx="4" fill="{"#a8392f" if i == 0 else LINE}"/>'
        b += t(452, y + 20, str(i + 1), 20, PAPER, weight=700)
    b += t(565, 472, 'one list, 100 titles', 26, PAPER, 'middle')
    return frame('One chart replaces several', 'Five earlier Billboard charts in dashed boxes and a single numbered list headed Hot 100.', b)


def mus030():
    b = f'<ellipse cx="330" cy="310" rx="130" ry="108" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<circle cx="330" cy="300" r="34" fill="{INKB}" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<rect x="318" y="30" width="26" height="250" rx="6" fill="#2a1a12" stroke="{COPPER}" stroke-width="3"/>'
    for x in (322, 328, 334, 340):
        b += f'<line x1="{x}" y1="40" x2="{x}" y2="395" stroke="{PAPER}" stroke-width="1.5" stroke-opacity=".7"/>'
    b += arrow(540, 150, 358, 322)
    b += box(520, 70, 210, 76, PANEL, COPPER) + t(625, 104, 'Thumb', 28, GOLD, 'middle', weight=700) + t(625, 134, 'the bass drum', 24, PAPER, 'middle')
    b += arrow(540, 400, 392, 330)
    b += box(520, 372, 210, 76, PANEL, COPPER) + t(625, 406, 'Fingers', 28, GOLD, 'middle', weight=700) + t(625, 436, 'the other drums', 24, PAPER, 'middle')
    b += t(30, 476, 'Oscar Castro-Neves on Gilberto', 24, MUTED)
    return frame('A samba ensemble on one guitar', 'A nylon string guitar with two labels: thumb for the bass drum, fingers for the other percussion.', b)


def mus031():
    b = ''
    steps = [('Record company', 20), ('Payment', 205), ('Disc jockey', 390), ('Airplay', 575)]
    for i, (n, x) in enumerate(steps):
        b += box(x, 150, 155, 100, PANEL, COPPER if i == 1 else LINE)
        for j, w in enumerate(n.split(' ')):
            b += t(x + 77, 196 + j * 32 if ' ' in n else 208, w, 26, PAPER, 'middle', weight=600)
        if i < 3:
            b += arrow(x + 160, 200, x + 200, 200)
    b += f'<path d="M 652 262 L 652 330 L 98 330 L 98 262" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="8 6"/>'
    b += arrow(98, 296, 98, 264)
    b += t(375, 372, 'a record that sounds popular', 28, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 70, 'How payola worked, as History.com defines it', 26, PAPER, 'middle')
    b += t(375, 440, 'Congressional hearings: February to May 1960', 25, MUTED, 'middle')
    return frame('Payment for airplay', 'Four boxes in a row: record company, payment, disc jockey, airplay, with a loop back to the record company.', b)


def mus032():
    b = f'<rect x="0" y="420" width="750" height="80" fill="#120c16"/><line x1="0" y1="420" x2="750" y2="420" stroke="{LINE}" stroke-width="2"/>'
    b += f'<rect x="150" y="190" width="450" height="230" fill="#3a2a40" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<polygon points="130,194 375,70 620,194" fill="#4a2f3a" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<rect x="195" y="130" width="360" height="62" fill="{INK}" stroke="{GOLD}" stroke-width="3"/>' + t(375, 174, 'HITSVILLE U.S.A.', 38, GOLD, 'middle', SERIF, weight=700)
    b += f'<rect x="335" y="300" width="80" height="120" fill="{INK}" stroke="{COPPER}" stroke-width="3"/>'
    for x in (200, 470):
        b += f'<rect x="{x}" y="250" width="80" height="70" fill="#e9c9a0" fill-opacity=".85" stroke="{COPPER}" stroke-width="3"/>'
    b += t(375, 468, '2648 West Grand Boulevard, Detroit', 25, PAPER, 'middle')
    b += t(40, 60, '1959', 44, GOLD, font=SERIF, style='italic')
    return frame('A house used as a studio, illustrated', 'A two storey house with a sign reading Hitsville U.S.A.', b)


def mus033():
    b = box(30, 40, 330, 250, PANEL, LINE)
    b += t(195, 74, 'Mixing desk', 25, GOLD, 'middle', weight=600)
    for i in range(5):
        x = 62 + i * 60
        b += f'<line x1="{x}" y1="104" x2="{x}" y2="262" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
        b += f'<rect x="{x - 15}" y="{130 + (i * 37) % 90}" width="30" height="20" rx="3" fill="{COPPER}"/>'
    b += arrow(195, 296, 195, 346)
    b += box(30, 352, 330, 90, PANEL, COPPER) + t(195, 388, 'One rhythm track', 28, PAPER, 'middle', weight=600) + t(195, 421, 'reused', 24, MUTED, 'middle')
    b += disc(560, 150, 108, 6, 30, 4)
    b += t(560, 156, 'A', 30, INK, 'middle', weight=700)
    b += t(560, 284, 'Side A: vocal', 27, PAPER, 'middle')
    b += disc(560, 370, 70, 4, 22, 3)
    b += t(560, 378, 'B', 26, INK, 'middle', weight=700)
    b += t(560, 470, 'Side B: the version', 27, GOLD, 'middle')
    b += arrow(366, 396, 468, 376)
    return frame('Vocal and version', 'A mixing desk feeding one rhythm track to two seven inch sides, a vocal on side A and a version on side B.', b)


def mus034():
    b = f'<polygon points="40,150 710,190 710,420 40,420" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
    b += f'<polygon points="40,330 710,420 40,420" fill="#3a2a40" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<line x1="40" y1="330" x2="710" y2="420" stroke="{GOLD}" stroke-width="5"/>'
    b += f'<rect x="40" y="120" width="30" height="210" fill="{INK}" stroke="{LINE}" stroke-width="2"/>'
    b += t(75, 110, 'former cinema, McLemore Avenue', 24, MUTED)
    b += f'<line x1="480" y1="360" x2="480" y2="402" stroke="{COPPER}" stroke-width="4"/><circle cx="480" cy="352" r="12" fill="{GOLD}"/>'
    b += arrow(300, 250, 300, 316) + t(300, 236, 'sloped floor', 27, GOLD, 'middle', weight=600)
    b += f'<rect x="590" y="248" width="120" height="110" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/>' + t(650, 292, 'Record', 24, PAPER, 'middle') + t(650, 322, 'shop', 24, PAPER, 'middle')
    b += t(375, 470, 'Stax, renamed in 1960', 27, PAPER, 'middle')
    return frame('A cinema becomes a studio', 'A side view of a building with a sloping floor, a microphone, and a record shop at the entrance.', b)


def mus035():
    b = f'<rect x="130" y="110" width="490" height="300" rx="22" fill="#3a2a40" stroke="{COPPER}" stroke-width="4"/>'
    b += f'<rect x="170" y="150" width="410" height="120" rx="10" fill="{PAPER}"/><rect x="200" y="176" width="350" height="70" rx="8" fill="{INK}"/>'
    for cx in (270, 480):
        b += f'<circle cx="{cx}" cy="211" r="30" fill="{PAPER}"/><circle cx="{cx}" cy="211" r="12" fill="{INK}"/>'
    b += f'<polygon points="200,410 230,330 520,330 550,410" fill="{INK}" stroke="{COPPER}" stroke-width="3"/>'
    b += t(375, 316, 'tape, 3.81 mm wide', 26, GOLD, 'middle', weight=600)
    b += t(375, 462, 'Compact Cassette, shown at Berlin, 1963', 26, PAPER, 'middle')
    b += t(375, 68, 'Pocket size was the aim', 30, PAPER, 'middle', SERIF, style='italic')
    return frame('A cassette, drawn', 'A compact cassette with two reels and a note that the tape is 3.81 millimetres wide.', b)


def mus036():
    b = f'<rect x="150" y="60" width="450" height="340" rx="40" fill="#3a2418" stroke="{COPPER}" stroke-width="5"/>'
    b += f'<rect x="185" y="95" width="380" height="270" rx="26" fill="#17202a" stroke="{LINE}" stroke-width="3"/>'
    b += f'<polygon points="375,60 300,10 320,6 375,48 430,6 450,10" fill="none" stroke="{COPPER}" stroke-width="4"/>'
    for i, x in enumerate((250, 320, 430, 500)):
        b += figure(x, 365, 190, 30)
    b += f'<rect x="215" y="330" width="320" height="8" fill="{GOLD}" fill-opacity=".5"/>'
    b += f'<rect x="250" y="400" width="250" height="26" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/>'
    b += t(375, 476, 'Reported audience: 73 million', 28, GOLD, 'middle', weight=600)
    return frame('A television audience, illustrated', 'A television set showing four silhouettes on a stage.', b)


def mus037():
    b = ''
    b += box(20, 60, 330, 160, PANEL, COPPER) + t(185, 112, 'Keyboard', 30, GOLD, 'middle', weight=700) + t(185, 146, '36.75 in wide', 24, PAPER, 'middle')
    for i in range(14):
        x = 40 + i * 22
        b += f'<rect x="{x}" y="164" width="20" height="46" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
        if i % 7 not in (2, 6):
            b += f'<rect x="{x + 14}" y="164" width="12" height="28" fill="{INK}"/>'
    b += arrow(356, 140, 410, 140)
    b += box(414, 60, 316, 160, PANEL, LINE) + t(572, 112, 'Generator and', 27, GOLD, 'middle', weight=700) + t(572, 146, 'amplifier', 27, GOLD, 'middle', weight=700) + t(572, 188, '19 by 10 by 7 in', 23, PAPER, 'middle')
    b += arrow(572, 226, 572, 296)
    b += box(414, 300, 316, 120, PANEL, LINE) + t(572, 352, 'Power supply', 27, GOLD, 'middle', weight=700) + t(572, 390, '19 by 10.1 by 10 in', 23, PAPER, 'middle')
    b += t(185, 330, 'The Henry Ford', 28, PAPER, 'middle') + t(185, 364, 'prototype, 1964 to 1965', 25, MUTED, 'middle')
    b += t(375, 470, 'Solid state, lighter than valve systems', 26, GOLD, 'middle')
    return frame('The parts of the prototype', 'Three blocks: a keyboard, a generator and amplifier, and a power supply, with measurements from the museum record.', b)


def mus038():
    b = t(375, 52, 'Newport, 25 July 1965: why the booing?', 28, PAPER, 'middle', weight=600)
    items = [('Poor sound mix', 'Eric von Schmidt'), ('A very short set', 'Al Kooper'), ('Electric guitars', 'Other accounts')]
    for i, (a, w) in enumerate(items):
        x = 30 + i * 235
        b += box(x, 100, 215, 230, PANEL, COPPER if i == 2 else LINE)
        b += t(x + 107, 190, a.split(' ', 1)[0], 29, GOLD, 'middle', weight=700) + t(x + 107, 228, a.split(' ', 1)[1], 29, GOLD, 'middle', weight=700)
        b += t(x + 107, 288, w, 23, MUTED, 'middle')
    b += t(375, 392, 'Three songs rehearsed. Accounts differ.', 27, PAPER, 'middle')
    b += t(375, 440, 'Dylan then played two acoustic songs', 25, MUTED, 'middle')
    return frame('Rival explanations', 'Three boxes: poor sound mix, a very short set, electric guitars, each linked to who offered the explanation.', b)


def mus039():
    b = box(30, 70, 320, 300, PANEL, LINE)
    b += t(190, 120, 'Otis Redding', 30, GOLD, 'middle', weight=700) + t(190, 156, '1965, Stax', 25, MUTED, 'middle')
    b += t(190, 276, '#35', 90, PAPER, 'middle', SERIF, style='italic')
    b += arrow(358, 220, 394, 220)
    b += box(400, 70, 320, 300, PANEL, COPPER)
    b += t(560, 120, 'Aretha Franklin', 30, GOLD, 'middle', weight=700) + t(560, 156, '1967', 25, MUTED, 'middle')
    b += lines(560, 214, ['a new bridge', 'the spelling', 'the TCB line'], 26, 38, anchor='middle')
    b += t(560, 346, 'reached #1', 30, GOLD, 'middle', weight=700)
    b += t(375, 440, 'The Library of Congress does not name the chart', 24, MUTED, 'middle')
    return frame('One song, two versions', 'Two panels comparing Otis Redding in 1965 at number 35 with Aretha Franklin in 1967 at number one, with her additions listed.', b)


def mus040():
    b = ''
    def tape(x, y, name, fills):
        d = box(x, y, 300, 250, PANEL, LINE) + t(x + 150, y + 38, name, 26, GOLD, 'middle', weight=700)
        for i in range(4):
            yy = y + 66 + i * 44
            d += f'<rect x="{x + 24}" y="{yy}" width="252" height="30" rx="4" fill="{COPPER if fills[i] else INKB}" stroke="{LINE}" stroke-width="2"/>'
            d += t(x + 40, yy + 23, str(i + 1), 21, PAPER if fills[i] else MUTED, weight=700)
        return d
    b += tape(30, 70, 'Machine 1', [1, 1, 1, 1])
    b += tape(420, 70, 'Machine 2', [1, 0, 0, 0])
    b += arrow(336, 170, 414, 170) + t(375, 146, 'bounce', 23, GOLD, 'middle', weight=700)
    b += t(375, 372, '"4 to 4"', 34, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 412, 'Four tracks became one, leaving three free', 25, MUTED, 'middle')
    b += t(375, 462, 'Each bounce cost some sound quality', 25, PAPER, 'middle')
    return frame('Bouncing on four tracks', 'Two tape machines drawn as four lanes each: a full machine feeding one track of a second machine.', b)


def mus041():
    b = '<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ba82" stop-opacity=".3"/><stop offset="1" stop-color="#f3ba82" stop-opacity=".03"/></linearGradient></defs>'
    b += '<polygon points="250,0 500,0 700,440 60,440" fill="url(#beam)"/>'
    b += f'<rect x="0" y="420" width="750" height="80" fill="#120c16"/><line x1="0" y1="420" x2="750" y2="420" stroke="{LINE}" stroke-width="2"/>'
    b += f'<path d="M 120 420 L 120 300 Q 375 190 630 300 L 630 420 Z" fill="#2c202e" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<rect x="300" y="290" width="14" height="86" fill="{COPPER}"/>'
    b += f'<ellipse cx="307" cy="392" rx="46" ry="30" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/><circle cx="307" cy="392" r="9" fill="{INKB}"/>'
    b += f'<path d="M 307 296 C 270 260 300 220 330 180 C 336 220 360 230 350 270 C 372 246 372 214 358 190 C 400 220 400 270 360 300 Z" fill="#e0662c" stroke="{GOLD}" stroke-width="3" transform="translate(-26 4)"/>'
    for i in range(30):
        b += f'<circle cx="{40 + (i * 53) % 680}" cy="{448 + (i * 7) % 40}" r="{8 + i % 3}" fill="{INKB}"/>'
    b += t(375, 70, 'June 1967', 44, GOLD, 'middle', SERIF, style='italic')
    return frame('A festival stage, illustrated', 'A curved stage under lights with a burning guitar in the centre and the audience in silhouette at the bottom.', b)


def mus042():
    b = f'<rect x="0" y="0" width="750" height="500" fill="#23301f" fill-opacity=".35"/>'
    b += f'<path d="M 0 360 Q 190 300 375 340 T 750 320 L 750 500 L 0 500 Z" fill="#2e3a24" fill-opacity=".7"/>'
    b += f'<rect x="300" y="60" width="150" height="70" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/>' + t(375, 105, 'Stage', 28, PAPER, 'middle', weight=700)
    for i in range(260):
        x = 40 + (i * 97) % 670
        y = 150 + (i * 53) % 280
        if abs(x - 375) < 90 and y < 190:
            continue
        b += f'<circle cx="{x}" cy="{y}" r="4" fill="{GOLD}" fill-opacity=".75"/>'
    b += t(30, 60, '15 to 18', 34, GOLD, font=SERIF, style='italic') + t(30, 94, 'August 1969', 28, PAPER)
    b += box(480, 380, 250, 90, PANEL, COPPER) + t(605, 418, 'About 450,000', 28, GOLD, 'middle', weight=700) + t(605, 452, '(an estimate)', 24, PAPER, 'middle')
    return frame('A field and a stage, illustrated', 'A rural field with a stage at the top and dots for an estimated crowd of 450,000.', b)


def edition04_cover():
    b = f'<rect x="40" y="250" width="120" height="200" rx="10" fill="#a8392f" stroke="{GOLD}" stroke-width="3"/>' + t(100, 322, '1', 100, GOLD, 'middle', SERIF, style='italic')
    for i, h in enumerate((200, 150, 110, 80, 60)):
        b += f'<rect x="{190 + i * 52}" y="{450 - h}" width="42" height="{h}" fill="{COPPER if i else GOLD}"/>'
    b += disc(500, 140, 110, 6, 36, 4)
    b += f'<rect x="560" y="300" width="150" height="100" rx="14" fill="#3a2a40" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<circle cx="610" cy="350" r="18" fill="{PAPER}"/><circle cx="660" cy="350" r="18" fill="{PAPER}"/>'
    b += t(40, 60, '1958', 52, GOLD, font=SERIF, style='italic') + t(710, 478, '1969', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Charts, labels and festivals, 1958 to 1969', 'A chart topper, a seven inch disc, a cassette and a rising list.', b)


SETS = {'edition_02': {'mus-014': mus014, 'mus-015': mus015, 'mus-016': mus016, 'mus-017': mus017, 'mus-018': mus018,
                       'mus-019': mus019, 'mus-020': mus020, 'mus-021': mus021, 'mus-022': mus022, 'mus-096': mus096, 'edition-02': edition02_cover},
        'edition_03': {'mus-002': mus002, 'mus-023': mus023, 'mus-024': mus024, 'mus-025': mus025, 'mus-026': mus026,
                       'mus-027': mus027, 'mus-028': mus028, 'edition-03': edition03_cover},
        'edition_04': {'mus-029': mus029, 'mus-030': mus030, 'mus-031': mus031, 'mus-032': mus032, 'mus-033': mus033, 'mus-034': mus034,
                       'mus-035': mus035, 'mus-036': mus036, 'mus-037': mus037, 'mus-038': mus038, 'mus-039': mus039, 'mus-040': mus040,
                       'mus-041': mus041, 'mus-042': mus042, 'edition-04': edition04_cover}}

if __name__ == '__main__':
    out = Path(sys.argv[2])
    for name, fn in SETS[sys.argv[1]].items():
        (out / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
