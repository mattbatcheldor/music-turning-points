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



# ---------------------------------------------------------------- Edition 05

def mus003():
    b = box(20, 90, 200, 150, PANEL, LINE) + t(120, 140, 'Pressman', 30, GOLD, 'middle', weight=700) + t(120, 178, 'mono recorder', 24, PAPER, 'middle') + t(120, 210, 'plays and records', 23, MUTED, 'middle')
    b += arrow(226, 165, 276, 165)
    b += box(282, 90, 190, 150, PANEL, LINE, dash='6 5') + t(377, 140, 'Remove', 28, GOLD, 'middle', weight=700) + t(377, 178, 'recording', 28, PAPER, 'middle') + t(377, 212, 'add stereo', 24, MUTED, 'middle')
    b += arrow(478, 165, 528, 165)
    b += box(534, 90, 196, 150, PANEL, COPPER) + t(632, 140, 'TPS-L2', 32, GOLD, 'middle', weight=700) + t(632, 178, 'stereo player', 24, PAPER, 'middle') + t(632, 210, 'with headphones', 23, MUTED, 'middle')
    b += f'<rect x="270" y="296" width="210" height="130" rx="14" fill="#2f5a7a" stroke="{PAPER}" stroke-width="3"/><rect x="290" y="316" width="170" height="52" rx="6" fill="#c9d2d8"/><circle cx="330" cy="342" r="14" fill="{INK}"/><circle cx="420" cy="342" r="14" fill="{INK}"/>'
    b += f'<path d="M 240 400 C 190 400 190 300 250 300" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M 510 400 C 560 400 560 300 500 300" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    b += t(375, 468, '1 July 1979, Japan', 28, PAPER, 'middle', SERIF, style='italic')
    return frame('From recorder to player', 'A mono recorder, the removal of recording and the addition of stereo, and the resulting player with headphones.', b)


def mus008():
    b = ''
    for cx, lab in ((190, 'Copy 1'), (560, 'Copy 2')):
        b += f'<rect x="{cx - 150}" y="100" width="300" height="250" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>'
        b += disc(cx, 225, 100, 6, 30, 4) + t(cx, 392, lab, 28, PAPER, 'middle', weight=600)
        b += f'<path d="M {cx + 86} 130 L {cx + 38} 214" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<path d="M 340 190 L 410 190" stroke="{COPPER}" stroke-width="4"/>{arrow(340, 262, 410, 262)}{arrow(410, 226, 340, 226)}'
    b += t(375, 62, 'The same record, twice', 30, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 452, 'Switch between them to extend the break', 27, PAPER, 'middle')
    return frame('Extending the break', 'Two turntables each holding a copy of the same record, with arrows passing back and forth between them.', b)


def mus043():
    b = t(375, 56, 'Wholy Holy: Gaye layered twice', 30, GOLD, 'middle', weight=700)
    for i, (y, lab, col) in enumerate(((110, 'First vocal', COPPER), (250, 'Second vocal, overdubbed', GOLD))):
        b += box(30, y, 690, 110, PANEL, LINE) + t(50, y + 36, lab, 26, PAPER, weight=600)
        pts = ' '.join(f'{60 + k * 8},{y + 74 + math.sin(k * (0.5 + 0.12 * i)) * (22 - i * 6):.1f}' for k in range(80))
        b += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="4"/>'
    b += arrow(375, 366, 375, 398)
    b += box(190, 404, 370, 70, PANEL, COPPER) + t(375, 450, 'One voice, two parts', 30, PAPER, 'middle', weight=700)
    return frame('Layering one voice', 'Two wave lines, one above the other, labelled first vocal and second vocal, combining into one voice with two parts.', b)


def mus044():
    b = t(375, 54, 'Madison Square Garden, 1 August 1971', 28, PAPER, 'middle', weight=600)
    items = [('Two shows', '2.30 pm and 8 pm'), ('Album', 'a three LP set'), ('Film', 'of the concerts'), ('UNICEF', 'received the funds')]
    for i, (a, c) in enumerate(items):
        x = 20 + i * 180
        b += box(x, 130, 160, 180, PANEL, COPPER if i == 3 else LINE)
        b += t(x + 80, 200, a, 25, GOLD, 'middle', weight=700) + t(x + 80, 248, c.split(' ', 1)[0], 24, PAPER, 'middle') + t(x + 80, 278, c.split(' ', 1)[1], 24, PAPER, 'middle')
        if i < 3:
            b += arrow(x + 164, 220, x + 176, 220)
    b += t(375, 400, 'The page gives no exact total raised', 27, MUTED, 'middle')
    b += t(375, 450, 'Millions of dollars, it says', 27, PAPER, 'middle')
    return frame('From one night to a fund', 'Four boxes: two shows, an album, a film, and UNICEF receiving the funds.', b)


def mus045():
    b = f'<rect x="45" y="85" width="430" height="340" rx="26" fill="#3a2a40" stroke="{COPPER}" stroke-width="4"/>'
    b += disc(260, 250, 138, 8, 0, 6, '#1d1620') + f'<circle cx="260" cy="250" r="38" fill="{COPPER}"/><circle cx="260" cy="250" r="6" fill="{INKB}"/>'
    b += f'<line x1="445" y1="100" x2="330" y2="230" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/><circle cx="455" cy="92" r="16" fill="{GOLD}"/>'
    b += f'<rect x="505" y="120" width="40" height="250" rx="8" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/><rect x="498" y="190" width="54" height="30" rx="6" fill="{COPPER}"/>'
    b += t(525, 410, 'Pitch', 28, GOLD, 'middle', weight=700) + t(525, 442, 'control', 28, GOLD, 'middle', weight=700)
    b += box(580, 120, 150, 120, PANEL, COPPER) + t(655, 168, 'Direct', 28, PAPER, 'middle', weight=700) + t(655, 202, 'drive', 28, PAPER, 'middle', weight=700) + t(655, 230, '1972', 24, MUTED, 'middle')
    b += t(40, 478, 'Reaches speed in half a turn', 25, PAPER)
    return frame('A direct drive turntable', 'A turntable seen from above with its platter, tonearm and a pitch control slider.', b)


def mus046():
    b = t(375, 160, '937', 150, GOLD, 'middle', SERIF, style='italic') + t(375, 210, 'weeks on the Billboard 200', 30, PAPER, 'middle')
    b += f'<line x1="50" y1="300" x2="700" y2="300" stroke="{COPPER}" stroke-width="6"/>'
    b += f'<circle cx="50" cy="300" r="11" fill="{GOLD}"/><circle cx="700" cy="300" r="11" fill="{GOLD}"/>'
    b += t(50, 348, '17 Mar 1973', 25, PAPER) + t(50, 378, 'entered at 95', 24, MUTED)
    b += t(700, 348, '24 Mar 2018', 25, PAPER, 'end') + t(700, 378, 'total counted', 24, MUTED, 'end')
    b += f'<circle cx="62" cy="300" r="8" fill="#a8392f"/>' + t(120, 266, 'No. 1 for one week, 28 April 1973', 24, PAPER)
    b += t(375, 440, 'Catalog chart weeks are not counted', 26, MUTED, 'middle')
    return frame('A very long stay', 'A line from the entry date in March 1973 to the count date in March 2018 with a note that the album reached number one for one week.', b)


def mus047():
    b = t(375, 60, 'Autobahn, 1974', 34, GOLD, 'middle', SERIF, style='italic')
    b += box(30, 110, 690, 90, PANEL, COPPER) + f'<rect x="38" y="118" width="674" height="74" rx="6" fill="{COPPER}" fill-opacity=".75"/>' + t(375, 166, 'Album side: about 22 minutes', 31, INK, 'middle', weight=700)
    b += box(30, 250, 690, 90, PANEL, LINE) + f'<rect x="38" y="258" width="92" height="74" rx="6" fill="{GOLD}"/>' + t(150, 306, 'Radio edit: about 3 minutes', 29, PAPER)
    b += t(375, 410, 'A whole side of vinyl for one track', 27, PAPER, 'middle')
    b += t(375, 450, 'A short edit reached the US top 30', 27, MUTED, 'middle')
    return frame('A long track and its short edit', 'Two horizontal bars: a long one for the 22 minute album track and a short one for the 3 minute radio edit.', b)


def mus048():
    b = f'<line x1="60" y1="240" x2="690" y2="240" stroke="{COPPER}" stroke-width="5"/>'
    for x, a, c, d, e in ((110, '1976', 'Zombie', 'released', ''), (365, '18 Feb 1977', 'Raid on', 'Kalakuta', ''), (610, '13 Apr 1978', 'Funmilayo', 'Ransome-Kuti', 'dies')):
        b += f'<circle cx="{x}" cy="240" r="14" fill="{GOLD}"/>' + t(x, 196, a, 29, GOLD, 'middle', weight=700) + t(x, 300, c, 27, PAPER, 'middle') + t(x, 332, d, 27, PAPER, 'middle') + (t(x, 364, e, 27, PAPER, 'middle') if e else '')
    b += t(375, 76, 'Three dates in the sources', 32, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 440, 'The sources do not agree on every detail', 26, MUTED, 'middle')
    return frame('Three dates', 'A timeline with three points: Zombie released in 1976, the raid on 18 February 1977, and Funmilayo Ransome-Kuti dying on 13 April 1978.', b)


def mus049():
    b = t(375, 56, 'Reported chart, Jubilee week 1977', 28, PAPER, 'middle', weight=600)
    b += box(60, 100, 630, 90, PANEL, LINE) + t(90, 158, '1', 40, GOLD, font=SERIF, weight=700) + t(160, 156, 'I Don’t Want to Talk About It', 29, PAPER)
    b += box(60, 210, 630, 90, PANEL, COPPER, dash='8 6') + t(90, 268, '2', 40, GOLD, font=SERIF, weight=700) + t(160, 266, '(a blank entry, as reported)', 29, GOLD, style='italic')
    b += t(375, 372, 'BBC ban: 31 May 1977', 30, PAPER, 'middle', weight=600)
    b += t(375, 424, 'History.com says the chart story is unresolved', 25, MUTED, 'middle')
    return frame('The blank on the chart', 'A chart with Rod Stewart at number one and a blank dashed entry at number two.', b)


def mus050():
    b = t(375, 50, 'A synthesiser locked to tape', 30, GOLD, 'middle', weight=700)
    for i in range(8):
        y = 86 + i * 44
        sync = i == 7
        b += f'<rect x="40" y="{y}" width="440" height="32" rx="4" fill="{GOLD if sync else PANEL}" stroke="{LINE}" stroke-width="2"/>'
        b += t(58, y + 24, 'Track 16' if sync else f'Track {i + 1}', 21, INK if sync else MUTED, weight=700 if sync else 400)
    b += t(500, 360, 'Pulse on track 16', 25, PAPER) + t(500, 392, 'keeps the Moog', 25, PAPER) + t(500, 424, 'and tape in step', 25, PAPER)
    b += box(500, 100, 220, 120, PANEL, COPPER) + t(610, 150, 'Moog', 32, GOLD, 'middle', weight=700) + t(610, 188, 'rhythm and bass', 24, PAPER, 'middle')
    b += box(500, 232, 220, 70, PANEL, LINE) + t(610, 276, 'Vocal: live', 28, PAPER, 'middle', weight=600)
    return frame('Sync pulse and sequenced bass', 'A tape track list with track 16 highlighted for the sync pulse, beside labels for the Moog rhythm and bass and a live vocal.', b)


def mus051():
    b = ''
    steps = [('Friday', 'trio recruited', 20), ('Monday', 'studio booked', 235), ('5 Jan 1980', 'No. 37', 450)]
    for i, (a, c, x) in enumerate(steps):
        w = 200 if i < 2 else 280
        b += box(x, 130, w, 160, PANEL, COPPER if i == 2 else LINE)
        b += t(x + w // 2, 196, a, 32, GOLD, 'middle', weight=700) + t(x + w // 2, 242, c, 25, PAPER, 'middle')
        if i < 2:
            b += arrow(x + w + 4, 210, x + w + 26, 210)
    b += t(375, 70, 'Backing track: Chic, Good Times', 29, PAPER, 'middle')
    b += t(375, 372, 'First hip hop single in the US top 40', 30, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 424, 'Billboard chart, as History.com reports', 25, MUTED, 'middle')
    return frame('A fast recording', 'Three boxes: a Friday when the trio was recruited, a Monday when studio time was booked, and number 37 on 5 January 1980.', b)


def mus052():
    b = f'<path d="M 375 485 L 60 270 A 420 420 0 0 1 690 270 Z" fill="#2f4a2a" fill-opacity=".8" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<polygon points="375,430 300,350 375,270 450,350" fill="#6b4a2a" stroke="{PAPER}" stroke-width="3"/>'
    b += f'<circle cx="375" cy="190" r="38" fill="#e0662c" stroke="{GOLD}" stroke-width="4"/><circle cx="375" cy="190" r="20" fill="{INKB}"/>'
    for i in range(70):
        a = i * 0.7
        x = 375 + math.cos(a) * (60 + (i * 17) % 220)
        y = 300 + math.sin(a) * (30 + (i * 13) % 110)
        b += f'<circle cx="{x:.0f}" cy="{min(max(y + 20, 225), 450):.0f}" r="5" fill="{PAPER}" fill-opacity=".85"/>'
    b += t(30, 56, '12 July 1979', 34, GOLD, font=SERIF, style='italic')
    b += t(30, 96, 'Comiskey Park, Chicago', 25, PAPER)
    return frame('A baseball field, illustrated', 'A baseball field seen from above with a burning crater in the outfield and white dots for fans crossing the grass.', b)


def mus097():
    b = box(20, 110, 210, 190, PANEL, LINE) + t(125, 160, 'Kingston', 30, GOLD, 'middle', weight=700) + t(125, 200, 'three eight', 24, PAPER, 'middle') + t(125, 230, 'track studios', 24, PAPER, 'middle') + t(125, 270, 'The Wailers', 24, MUTED, 'middle')
    b += arrow(236, 205, 278, 205)
    b += box(284, 110, 210, 190, PANEL, COPPER) + t(389, 160, 'London', 30, GOLD, 'middle', weight=700) + t(389, 200, 'Blackwell takes', 24, PAPER, 'middle') + t(389, 230, 'over; guitar', 24, PAPER, 'middle') + t(389, 260, 'overdubs added', 24, PAPER, 'middle')
    b += arrow(500, 205, 542, 205)
    b += box(548, 110, 182, 190, PANEL, LINE) + t(639, 160, 'Island', 30, GOLD, 'middle', weight=700) + t(639, 200, 'April 1973', 26, PAPER, 'middle') + t(639, 244, 'Catch a Fire', 24, MUTED, 'middle')
    b += t(375, 392, 'Made in two places for two audiences', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 440, 'One feature is the only source', 25, MUTED, 'middle')
    return frame('Two cities', 'Three boxes: recording in Kingston, overdubs and production in London, release on Island Records in April 1973.', b)


def edition05_cover():
    b = disc(220, 250, 190, 9, 60, 5)
    b += f'<line x1="400" y1="60" x2="280" y2="230" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/><circle cx="412" cy="50" r="18" fill="{GOLD}"/>'
    b += f'<rect x="470" y="230" width="150" height="200" rx="16" fill="#2f5a7a" stroke="{PAPER}" stroke-width="3"/><rect x="490" y="255" width="110" height="60" rx="6" fill="#c9d2d8"/><circle cx="520" cy="285" r="14" fill="{INK}"/><circle cx="572" cy="285" r="14" fill="{INK}"/>'
    b += f'<path d="M 470 400 C 420 400 420 300 480 300" fill="none" stroke="{GOLD}" stroke-width="6"/>'
    b += f'<rect x="590" y="110" width="110" height="80" rx="8" fill="#a8392f" stroke="{GOLD}" stroke-width="3"/>' + t(645, 164, '45', 44, PAPER, 'middle', SERIF, style='italic')
    b += t(710, 56, '1979', 52, GOLD, 'end', SERIF, style='italic') + t(40, 478, '1971', 52, GOLD, font=SERIF, style='italic')
    return frame('Records, rooms and rebels, 1971 to 1979', 'A turntable, a pocket cassette player and a record sleeve.', b)



# ---------------------------------------------------------------- Edition 06

def _steps(b, items, y=130, h=170, widths=None, size=29, sub=24, arrows=True):
    n = len(items)
    gap = 28
    w = (710 - gap * (n - 1)) // n
    for i, (a, c, d) in enumerate(items):
        x = 20 + i * (w + gap)
        b += box(x, y, w, h, PANEL, COPPER if i == n - 1 else LINE)
        b += t(x + w // 2, y + 52, a, size, GOLD, 'middle', weight=700)
        b += t(x + w // 2, y + 96, c, sub, PAPER, 'middle')
        if d:
            b += t(x + w // 2, y + 130, d, sub - 2, MUTED, 'middle')
        if i < n - 1 and arrows:
            b += arrow(x + w + 3, y + h // 2, x + w + gap - 3, y + h // 2)
    return b


def mus004():
    b = _steps('', [('17 Aug 1982', 'first CD made', 'Hanover plant'), ('1 Oct 1982', 'player on sale', 'Japan, Sony CDP-101'), ('March 1983', 'other markets', 'per Time')], size=26, sub=22)
    b += disc(150, 400, 52, 3, 14, 3, '#2a2a3a') + t(250, 396, 'About US$750 for the player', 26, PAPER) + t(250, 430, 'in Japan, Global News says', 24, MUTED)
    b += t(375, 70, 'First pressed, then first sold', 32, PAPER, 'middle', SERIF, style='italic')
    return frame('Pressed, then sold', 'Three steps: first CD made in August 1982, first player on sale in Japan in October 1982, and other markets in March 1983.', b)


def mus009():
    b = box(20, 150, 250, 150, PANEL, LINE) + t(145, 210, 'Wembley', 32, GOLD, 'middle', weight=700) + t(145, 250, 'London', 27, PAPER, 'middle')
    b += box(480, 150, 250, 150, PANEL, LINE) + t(605, 210, 'JFK Stadium', 32, GOLD, 'middle', weight=700) + t(605, 250, 'Philadelphia', 27, PAPER, 'middle')
    b += f'<path d="M 145 148 Q 375 -20 605 148" fill="none" stroke="{COPPER}" stroke-width="4" stroke-dasharray="10 8"/>'
    b += f'<rect x="345" y="50" width="60" height="30" rx="4" fill="{COPPER}"/><rect x="310" y="56" width="30" height="18" fill="{GOLD}"/><rect x="410" y="56" width="30" height="18" fill="{GOLD}"/>'
    b += t(375, 372, '13 July 1985, one broadcast', 31, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'Thirteen satellites, the Smithsonian says', 25, MUTED, 'middle')
    return frame('Two stadiums, one broadcast', 'Two boxes for Wembley and the JFK Stadium joined by a dashed line through a satellite at the top.', b)


def mus053():
    items = [('$1,200', 'launch price', 'Smithsonian'), ('12,000', 'about this many sold', 'then production ended'), ('$100', 'or less, used', 'by the mid 1980s')]
    b = ''
    for i, (a, c, d) in enumerate(items):
        h = 250 - i * 70
        x = 30 + i * 240
        b += f'<rect x="{x}" y="{360 - h}" width="210" height="{h}" rx="6" fill="{COPPER if i == 0 else PANEL}" stroke="{LINE}" stroke-width="2"/>'
        b += t(x + 105, 360 - h + 70, a, 46, INK if i == 0 else GOLD, 'middle', SERIF, weight=700)
        b += t(x + 105, 396, c, 24, PAPER, 'middle') + t(x + 105, 428, d, 22, MUTED, 'middle')
    b += t(375, 56, 'A drum machine that fell in price', 30, PAPER, 'middle', SERIF, style='italic')
    return frame('A price that fell', 'Three falling bars: 1,200 dollars at launch, about 12,000 sold, and 100 dollars or less second hand by the mid 1980s.', b)


def mus054():
    b = box(30, 90, 320, 190, PANEL, LINE, dash='7 6') + t(190, 150, 'Upscale', 30, MUTED, 'middle', weight=700) + t(190, 190, 'record stores', 28, MUTED, 'middle') + t(190, 236, 'before', 24, MUTED, 'middle')
    b += arrow(358, 185, 402, 185)
    b += box(408, 90, 312, 190, PANEL, COPPER) + t(564, 140, 'Paan stalls and', 28, GOLD, 'middle', weight=700) + t(564, 176, 'neighbourhood', 28, GOLD, 'middle', weight=700) + t(564, 212, 'grocers', 28, GOLD, 'middle', weight=700) + t(564, 256, 'cheap cassettes', 24, PAPER, 'middle')
    b += t(375, 350, 'Super Cassettes Industries, 1983', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 400, 'later T-Series', 27, MUTED, 'middle')
    b += t(375, 450, 'Where the cassettes were sold changed', 25, PAPER, 'middle')
    return frame('A new place to buy', 'Upscale record stores in a dashed box, an arrow, and paan stalls and neighbourhood grocers where cheap cassettes were sold.', b)


def mus055():
    b = _steps('', [('Warehouse', 'after hours club', 'Frankie Knuckles'), ('Basements', 'drum machine and', 'cassettes, about $2'), ('1984, 1986', 'On & On, then a', 'UK top 10 hit')], size=27, sub=22)
    b += t(375, 76, 'Chicago, late 1970s to 1986', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 390, 'Trax Records pressed many early house records', 26, GOLD, 'middle')
    b += t(375, 430, 'DJ Mag, with disputes over who was paid', 24, MUTED, 'middle')
    return frame('From club to record', 'Three steps: the Warehouse club, basement parties with drum machine and cassettes, and the 1984 and 1986 records.', b)


def mus056():
    b = f'<rect x="130" y="60" width="490" height="330" rx="40" fill="#3a2418" stroke="{COPPER}" stroke-width="5"/>'
    b += f'<rect x="170" y="100" width="410" height="250" rx="24" fill="#12202e" stroke="{LINE}" stroke-width="3"/>'
    b += t(375, 188, 'MTV', 70, '#e8503a', 'middle', SERIF, weight=700)
    b += t(375, 250, 'Video Killed the', 28, PAPER, 'middle') + t(375, 284, 'Radio Star', 28, PAPER, 'middle')
    b += t(375, 330, '1 August 1981', 24, GOLD, 'middle')
    b += f'<rect x="250" y="390" width="250" height="24" fill="#3a2418" stroke="{COPPER}" stroke-width="3"/>'
    b += t(375, 462, 'The first video shown, by The Buggles', 26, PAPER, 'middle')
    return frame('A television, illustrated', 'A television screen with the letters MTV and the title of the first video shown, dated 1 August 1981.', b)


def mus057():
    items = [('8', 'Grammys', 'record setting'), ('40 million', 'copies sold', 'more than'), ('2 years', 'on the charts', 'more than')]
    b = t(375, 62, 'Britannica’s figures, unsourced', 28, PAPER, 'middle', SERIF, style='italic')
    for i, (a, c, d) in enumerate(items):
        x = 30 + i * 240
        b += box(x, 110, 210, 250, PANEL, COPPER if i == 1 else LINE)
        b += t(x + 105, 168, d, 23, MUTED, 'middle') + t(x + 105, 244, a, 42 if len(a) > 2 else 90, GOLD, 'middle', SERIF, style='italic') + t(x + 105, 322, c, 26, PAPER, 'middle')
    b += t(375, 430, 'Thriller, 1982', 34, PAPER, 'middle', SERIF)
    return frame('Three claims', 'Three tiles giving the claims Britannica makes for Thriller: eight Grammys, more than 40 million copies sold and more than two years on the charts.', b)


def mus058():
    b = box(20, 90, 340, 270, PANEL, LINE) + t(190, 136, 'Yamaha GS1', 30, GOLD, 'middle', weight=700) + t(190, 170, 'April 1981', 24, MUTED, 'middle')
    for i in range(4):
        b += f'<circle cx="{86 + i * 70}" cy="248" r="26" fill="{COPPER}" stroke="{PAPER}" stroke-width="2"/>'
    b += t(190, 330, 'four operators', 26, PAPER, 'middle')
    b += arrow(366, 225, 398, 225)
    b += box(404, 90, 326, 270, PANEL, COPPER) + t(567, 136, 'Yamaha DX7', 30, GOLD, 'middle', weight=700) + t(567, 170, 'two years later', 24, MUTED, 'middle')
    for i in range(6):
        b += f'<circle cx="{454 + (i % 3) * 70}" cy="{222 + (i // 3) * 58}" r="24" fill="{COPPER}" stroke="{PAPER}" stroke-width="2"/>'
    b += t(567, 336, 'six operators', 26, PAPER, 'middle')
    b += t(375, 430, 'About a tenth of the GS1’s cost', 29, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 470, 'Yamaha’s own comparison', 24, MUTED, 'middle')
    return frame('Four operators to six', 'Two panels: the GS1 with four operator circles and the DX7 with six, with a note that the DX7 cost about a tenth as much.', b)


def mus059():
    def keys(x, y, lab):
        d = box(x, y, 300, 140, PANEL, LINE) + t(x + 150, y + 38, lab, 26, GOLD, 'middle', weight=700)
        for i in range(11):
            d += f'<rect x="{x + 18 + i * 24}" y="{y + 58}" width="22" height="64" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
        for i in (0, 1, 3, 4, 5, 7, 8):
            d += f'<rect x="{x + 30 + i * 24}" y="{y + 58}" width="14" height="38" fill="{INK}"/>'
        return d
    b = t(375, 54, 'NAMM show, Los Angeles, 1983', 30, PAPER, 'middle', SERIF, style='italic')
    b += keys(30, 90, 'Prophet-600') + keys(420, 90, 'A Roland keyboard')
    b += f'<path d="M 330 190 C 360 300 390 300 420 190" fill="none" stroke="{COPPER}" stroke-width="6"/>'
    b += box(260, 300, 230, 60, PANEL, COPPER) + t(375, 340, 'a 5 pin cable', 28, GOLD, 'middle', weight=700)
    b += t(375, 420, 'One maker’s keyboard played another’s', 27, PAPER, 'middle')
    b += t(375, 458, 'Driven principally by Roland’s Kakehashi', 23, MUTED, 'middle')
    return frame('Two makers, one cable', 'Two keyboards labelled Sequential Prophet-600 and a Roland keyboard joined by a curved cable labelled a 5 pin cable.', b)


def mus060():
    b = box(20, 100, 210, 140, PANEL, LINE) + t(125, 150, 'Rubin and', 27, GOLD, 'middle', weight=700) + t(125, 184, 'Simmons', 27, GOLD, 'middle', weight=700) + t(125, 218, 'managers of rap acts', 20, MUTED, 'middle')
    b += arrow(236, 170, 272, 170)
    b += box(278, 100, 200, 140, PANEL, COPPER) + t(378, 160, 'Def Jam', 34, GOLD, 'middle', weight=700) + t(378, 204, '1984', 28, PAPER, 'middle')
    b += arrow(484, 170, 520, 170)
    b += box(526, 100, 204, 140, PANEL, LINE) + t(628, 150, 'Columbia', 28, GOLD, 'middle', weight=700) + t(628, 190, 'distribution', 25, PAPER, 'middle') + t(628, 222, 'deal', 25, PAPER, 'middle')
    b += t(375, 330, 'First success: LL Cool J', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 380, 'then the Beastie Boys and Public Enemy', 26, PAPER, 'middle')
    b += t(375, 440, 'Britannica names no first release', 24, MUTED, 'middle')
    return frame('A label and its distributor', 'Three boxes: Rubin and Simmons, Def Jam founded in 1984, and a Columbia distribution deal.', b)


def mus061():
    b = f'<circle cx="270" cy="230" r="150" fill="{COPPER}" fill-opacity=".28" stroke="{COPPER}" stroke-width="4"/><circle cx="480" cy="230" r="150" fill="{GOLD}" fill-opacity=".22" stroke="{GOLD}" stroke-width="4"/>'
    b += t(215, 220, 'Run-D.M.C.', 28, PAPER, 'middle', weight=700) + t(215, 256, '1986', 24, MUTED, 'middle')
    b += t(540, 220, 'Aerosmith', 28, PAPER, 'middle', weight=700) + t(540, 256, 'song from 1975', 22, MUTED, 'middle')
    b += t(375, 214, 'Walk', 30, GOLD, 'middle', SERIF, style='italic') + t(375, 250, 'This', 30, GOLD, 'middle', SERIF, style='italic') + t(375, 286, 'Way', 30, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 430, 'Released July 1986, reached No. 4', 28, PAPER, 'middle')
    b += t(375, 470, 'Billboard, as Ultimate Classic Rock says', 23, MUTED, 'middle')
    return frame('A song shared', 'Two overlapping circles for Run-D.M.C. and Aerosmith with the words Walk This Way in the overlap.', b)


def mus062():
    b = t(40, 70, '1989', 40, GOLD, font=SERIF, style='italic') + t(40, 104, 'about 150 people', 25, PAPER)
    for i in range(30):
        b += f'<circle cx="{60 + (i * 23) % 200}" cy="{150 + (i * 11) % 44}" r="5" fill="{PAPER}"/>'
    b += f'<rect x="270" y="150" width="70" height="40" rx="6" fill="{COPPER}"/><circle cx="288" cy="196" r="8" fill="{INKB}"/><circle cx="322" cy="196" r="8" fill="{INKB}"/>'
    b += t(40, 262, '1999', 40, GOLD, font=SERIF, style='italic') + t(40, 296, 'over 1.5 million at its height', 25, PAPER)
    import random
    rnd = random.Random(7)
    for i in range(420):
        b += f'<circle cx="{rnd.randint(40, 710)}" cy="{rnd.randint(320, 450)}" r="3.5" fill="{PAPER}" fill-opacity=".8"/>'
    b += t(710, 480, 'not to scale', 22, MUTED, 'end')
    return frame('From a van to a million', 'Above, a small group of dots with a van for 1989. Below, a huge crowd of dots for 1999.', b)


def mus063():
    b = t(375, 56, 'Skits as glue', 32, GOLD, 'middle', SERIF, style='italic')
    xs = 30
    for i in range(9):
        skit = i % 2 == 1
        w = 40 if skit else 80
        b += f'<rect x="{xs}" y="120" width="{w}" height="86" rx="6" fill="{GOLD if skit else PANEL}" stroke="{LINE}" stroke-width="2"/>'
        xs += w + 6
    b += t(40, 252, 'Songs', 25, PAPER) + t(40, 286, 'in dark boxes', 22, MUTED) + t(400, 252, 'Skits', 25, GOLD) + t(400, 286, 'in gold, shorter', 22, MUTED)
    b += box(30, 330, 330, 120, PANEL, COPPER) + t(195, 380, '$13,000', 44, GOLD, 'middle', SERIF, weight=700) + t(195, 420, 'cost, per Posdnuos', 24, PAPER, 'middle')
    b += box(390, 330, 330, 120, PANEL, LINE) + t(555, 378, 'Unlicensed sample', 26, PAPER, 'middle') + t(555, 414, 'led to a lawsuit', 26, PAPER, 'middle')
    return frame('Songs and skits', 'A strip of alternating long and short blocks for songs and skits, with notes on the $13,000 cost and a lawsuit over an unlicensed sample.', b)


def edition06_cover():
    b = disc(215, 250, 170, 5, 40, 12, '#20243a')
    b += f'<path d="M 120 140 A 130 130 0 0 1 200 98" fill="none" stroke="#9fb4ff" stroke-width="5" stroke-opacity=".6"/>'
    b += f'<rect x="440" y="110" width="250" height="180" rx="26" fill="#3a2418" stroke="{COPPER}" stroke-width="4"/><rect x="465" y="135" width="200" height="130" rx="14" fill="#12202e"/>' + t(565, 214, 'MTV', 54, '#e8503a', 'middle', SERIF, weight=700)
    for i in range(14):
        b += f'<rect x="{430 + i * 20}" y="340" width="18" height="80" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
    for i in (0, 1, 3, 4, 5, 7, 8, 10, 11, 12):
        b += f'<rect x="{442 + i * 20}" y="340" width="12" height="48" fill="{INK}"/>'
    b += t(40, 478, '1980', 52, GOLD, font=SERIF, style='italic') + t(710, 56, '1989', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Digital sound and the music video, 1980 to 1989', 'A compact disc, a television showing MTV and a synthesiser keyboard.', b)


# ---------------------------------------------------------------- Edition 07
def mus064():
    b = box(20, 110, 330, 150, PANEL, LINE) + t(185, 160, 'Alone Again', 31, GOLD, 'middle', weight=700) + t(185, 198, 'sampled from', 24, MUTED, 'middle') + t(185, 232, 'Alone Again (Naturally)', 25, PAPER, 'middle')
    b += arrow(356, 185, 394, 185)
    b += box(400, 110, 330, 150, PANEL, COPPER) + t(565, 160, 'Injunction', 33, GOLD, 'middle', weight=700) + t(565, 198, '17 December 1991', 26, PAPER, 'middle') + t(565, 232, 'Judge Duffy', 24, MUTED, 'middle')
    b += t(375, 340, 'A licence was sought and not granted', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 390, 'The album was released anyway', 26, PAPER, 'middle')
    b += t(375, 450, 'Quimbee and Wikipedia, as opened', 23, MUTED, 'middle')
    return frame('A sample goes to court', 'Two boxes: a song sampled from Alone Again Naturally, then an injunction granted on 17 December 1991.', b)


def mus065():
    b = box(20, 90, 340, 250, PANEL, LINE, dash='8 6') + t(190, 140, 'Before', 32, MUTED, 'middle', weight=700) + t(190, 190, 'Staff phoned', 27, PAPER, 'middle') + t(190, 226, 'record stores', 27, PAPER, 'middle') + t(190, 282, 'and took the', 24, MUTED, 'middle') + t(190, 312, 'manager’s word', 24, MUTED, 'middle')
    b += arrow(366, 215, 394, 215)
    b += box(400, 90, 330, 250, PANEL, COPPER)
    b += t(565, 140, 'After', 32, GOLD, 'middle', weight=700) + t(565, 190, 'Tills scanned', 27, PAPER, 'middle') + t(565, 226, 'bar codes', 27, PAPER, 'middle') + t(565, 282, 'a computer', 24, MUTED, 'middle') + t(565, 312, 'counted sales', 24, MUTED, 'middle')
    for i in range(18):
        b += f'<rect x="{440 + i * 6}" y="{342}" width="{2 + (i * 7) % 3}" height="0" fill="{PAPER}"/>'
    b += t(375, 412, 'First SoundScan charts: 25 May 1991', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 458, 'As Ultimate Classic Rock describes it', 23, MUTED, 'middle')
    return frame('From a phone call to a bar code', 'Two boxes: before, staff phoned stores for sales; after, tills scanned bar codes. First SoundScan charts 25 May 1991.', b)


def mus066():
    b = _steps('', [('May to June', 'Sound City', 'Van Nuys, California'), ('Six weeks', 'not three', 'Butch Vig produced'), ('Andy Wallace', 'mixed it', 'Geffen released it')], y=110, h=180, size=26, sub=22)
    b += t(375, 360, 'Recorded in 1991, over 10 million sold', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'MusicRadar gives no release date or chart week', 23, MUTED, 'middle')
    return frame('Making Nevermind', 'Three steps: recorded at Sound City in May and June 1991, six weeks against three planned, mixed by Andy Wallace.', b)


def mus010():
    b = box(150, 70, 450, 150, '#12202e', COPPER) + t(375, 135, 'Nan Arayo', 40, GOLD, 'middle', SERIF, weight=700) + t(375, 180, '(I Know)', 28, PAPER, 'middle')
    b += t(375, 270, '11 April 1992, MBC television', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 322, 'The jury and critics panned it', 27, PAPER, 'middle')
    b += t(375, 372, 'Hip hop, dance and rock on a TV contest', 24, MUTED, 'middle')
    b += t(375, 440, '17 weeks at number one, Splice says', 26, GOLD, 'middle')
    return frame('A debut on television', 'A screen showing the song Nan Arayo, with the date 11 April 1992 and notes that the jury panned it.', b)


def mus067():
    b = t(375, 56, 'Released 15 December 1992', 30, PAPER, 'middle', SERIF, style='italic')
    rows = [('Album', 'No. 3', 'Billboard 200 peak'), ('Nuthin’ But a “G” Thang', 'No. 2', 'Hot 100 peak'), ('Let Me Ride', 'No. 34', 'chart not named')]
    for i, (a, c, d) in enumerate(rows):
        x = 20 + i * 245
        b += box(x, 100, 225, 210, PANEL, COPPER if i == 0 else LINE)
        b += t(x + 112, 150, a if i != 1 else 'G Thang', 25, GOLD, 'middle', weight=700) + t(x + 112, 218, c, 50, PAPER, 'middle', SERIF) + t(x + 112, 268, d, 21, MUTED, 'middle')
    b += t(375, 380, 'About three million sold in the US', 29, PAPER, 'middle')
    b += t(375, 424, 'uDiscover gives no certifying body', 23, MUTED, 'middle')
    return frame('Chart peaks for The Chronic', 'Three tiles: the album at number 3, one single at number 2 and another at number 34.', b)


def mus068():
    b = _steps('', [('1986', 'a challenge', 'compress music'), ('Nov 1992', 'MPEG meeting', 'London'), ('14 July 1995', '.mp3 chosen', 'file extension')], y=110, h=180, size=26, sub=22)
    b += t(375, 360, 'About a tenth of the size of a CD song', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'Computer History Museum, Heise and NPR', 23, MUTED, 'middle')
    return frame('Making the MP3', 'Three steps: a challenge in 1986, an MPEG meeting in London in November 1992, and the mp3 extension chosen on 14 July 1995.', b)


def mus098():
    b = _steps('', [('Dec 1992', 'Protect Ya Neck', 'independent single'), ('3 May 1993', 'reissued', 'by Loud Records'), ('9 Nov 1993', 'the album', 'Enter the Wu-Tang')], y=110, h=180, size=26, sub=22)
    b += t(375, 360, 'Sold from car trunks and pushed to radio', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'Rock the Bells gives no sales figures', 23, MUTED, 'middle')
    return frame('From a single to an album', 'Three steps: an independent single in December 1992, a reissue by Loud Records in May 1993 and the album in November 1993.', b)


def mus069():
    labels = [('maracatu', 120), ('rock', 240), ('hip hop', 360), ('electronic', 480)]
    b = ''
    for name, x in labels:
        b += box(x - 55, 70, 110, 60, PANEL, LINE) + t(x, 108, name, 22, PAPER, 'middle')
        b += arrow(x, 134, 330 + (x - 300) * 0.12, 214)
    b += box(190, 220, 280, 110, PANEL, COPPER) + t(330, 270, 'Manguebeat', 36, GOLD, 'middle', weight=700) + t(330, 308, 'Recife, 1994', 25, PAPER, 'middle')
    b += t(375, 400, 'The O Povo article names these four', 25, PAPER, 'middle')
    b += t(375, 444, 'The article names no record label', 23, MUTED, 'middle')
    return frame('A mixture named after a swamp', 'Four boxes labelled maracatu, rock, hip hop and electronic with arrows into a box labelled Manguebeat, Recife, 1994.', b)


def mus070():
    b = t(375, 56, 'Signed 8 February 1996', 32, PAPER, 'middle', SERIF, style='italic')
    b += box(60, 110, 630, 70, PANEL, LINE) + f'<rect x="60" y="110" width="420" height="70" rx="4" fill="{COPPER}"/>'
    b += t(270, 156, 'Ten companies', 29, INK, 'middle', weight=700) + t(585, 156, 'the rest', 27, PAPER, 'middle')
    b += t(375, 236, 'about two thirds of the radio audience by 2002', 26, PAPER, 'middle')
    b += t(375, 300, 'The act removed the national cap on station ownership', 25, GOLD, 'middle')
    b += t(375, 366, 'EBSCO does not describe the local limits', 24, MUTED, 'middle')
    b += t(375, 414, 'Clear Channel is named, with no station counts', 24, MUTED, 'middle')
    return frame('Radio after the Telecommunications Act', 'A bar with about two thirds filled for ten companies, with notes on the 1996 act removing the national ownership cap.', b)


def mus071():
    b = box(20, 90, 330, 130, PANEL, LINE) + t(185, 140, 'Nick Gold', 30, GOLD, 'middle', weight=700) + t(185, 180, 'World Circuit Records', 23, PAPER, 'middle')
    b += box(400, 90, 330, 130, PANEL, LINE) + t(565, 140, 'Ry Cooder', 30, GOLD, 'middle', weight=700) + t(565, 180, 'guitarist', 24, PAPER, 'middle')
    b += arrow(185, 226, 340, 288) + arrow(565, 226, 410, 288)
    b += box(230, 290, 290, 90, PANEL, COPPER) + t(375, 332, 'Havana', 34, GOLD, 'middle', weight=700) + t(375, 364, 'recording sessions', 22, PAPER, 'middle')
    b += t(375, 428, 'Malian guests did not arrive; Cuban players were found', 23, PAPER, 'middle')
    b += t(375, 464, 'Juan de Marcos González recruited them (NPR)', 22, MUTED, 'middle')
    return frame('A record made in Havana', 'Nick Gold and Ry Cooder with arrows to a box labelled Havana, recording sessions.', b)


def mus072():
    import math
    b = t(375, 50, 'The same melody, two ways', 30, PAPER, 'middle', SERIF, style='italic')
    pts = [(40 + i * 8, 170 - 40 * math.sin(i / 7.5) - 10 * math.sin(i / 2.1)) for i in range(86)]
    b += '<polyline points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f'" fill="none" stroke="{MUTED}" stroke-width="4"/>'
    d = f'M 40 {pts[0][1]:.0f}'
    levels = [200, 170, 140, 110]
    cur = None
    for x, y in pts:
        lv = min(levels, key=lambda v: abs(v - y))
        d += f' L {x:.0f} {lv if cur is None else lv}'
    b += f'<path d="M 40 300 ' + ' '.join(f'L {x:.0f} {300 + (min(levels, key=lambda v: abs(v - y)) - 170)}' for x, y in pts) + f'" fill="none" stroke="{GOLD}" stroke-width="4"/>'
    b += t(40, 112, 'Natural pitch drifts', 23, MUTED) + t(40, 252, 'Flicks between notes', 23, GOLD)
    b += t(375, 410, 'Believe, 1998', 32, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 452, 'Seven weeks at UK number one, MusicRadar says', 23, MUTED, 'middle')
    return frame('Smooth pitch and stepped pitch', 'Two lines: a smooth drifting pitch line above and a stepped line below that flicks between notes.', b)


def mus005():
    b = _steps('', [('1999', 'a student', 'Shawn Fanning'), ('12 Feb 2001', 'appeal court', 'rules for the RIAA'), ('5 Mar 2001', 'injunction', 'songs removed')], y=100, h=170, size=26, sub=22)
    b += t(375, 340, 'The service shut about three months later', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 392, 'Peak: 1.5 million sharing at once, Britannica', 23, GOLD, 'middle')
    b += t(375, 430, 'or some 60 million users, History.com', 23, GOLD, 'middle')
    b += t(375, 472, 'The sources do not reconcile the two figures', 21, MUTED, 'middle')
    return frame('The rise and fall of Napster', 'Three steps: a student in 1999, an appeal court ruling in February 2001 and an injunction in March 2001.', b)


def edition07_cover():
    b = ''
    nodes = [(120, 130), (260, 90), (380, 170), (230, 250), (100, 300), (340, 330)]
    for i, (x, y) in enumerate(nodes):
        for j, (x2, y2) in enumerate(nodes):
            if j > i and (i + j) % 2 == 1:
                b += f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{LINE}" stroke-width="3"/>'
    for x, y in nodes:
        b += f'<circle cx="{x}" cy="{y}" r="16" fill="{COPPER}"/>'
    for i in range(30):
        b += f'<rect x="{470 + i * 9}" y="90" width="{3 + (i * 5) % 4}" height="140" fill="{PAPER}"/>'
    b += f'<path d="M 470 400 ' + ' '.join(f'L {470 + k * 20} {400 - (k % 3) * 22}' for k in range(1, 14)) + f'" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    b += t(40, 478, '1991', 52, GOLD, font=SERIF, style='italic') + t(710, 56, '2001', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Alternative, sampling and the file, 1991 to 2001', 'A network of linked dots, a bar code and a stepped pitch line.', b)


# ---------------------------------------------------------------- Edition 08
def _tiles(items, y=100, h=200, size=46, label=24, sub=21, top=24):
    n = len(items)
    gap = 18
    w = (710 - gap * (n - 1)) // n
    b = ''
    for i, (a, c, d) in enumerate(items):
        x = 20 + i * (w + gap)
        b += box(x, y, w, h, PANEL, COPPER if i == 0 else LINE)
        b += t(x + w // 2, y + 50, a, label, GOLD, 'middle', weight=700) if top else ''
        b += t(x + w // 2, y + 118, c, size, PAPER, 'middle', SERIF)
        b += t(x + w // 2, y + 168, d, sub, MUTED, 'middle')
    return b


def mus073():
    b = _tiles([('Price', '$399', 'suggested, US'), ('Storage', '5 GB', 'up to 1,000 songs'), ('Weight', '6.5 oz', 'about 185 grams'), ('Battery', '10 hrs', 'continuous music')], size=40, label=24, sub=19)
    b += t(375, 372, 'Announced 23 October 2001', 31, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'On sale from 10 November', 26, PAPER, 'middle')
    b += t(375, 462, 'Apple’s own press release', 22, MUTED, 'middle')
    return frame('The first iPod on paper', 'Four tiles: price 399 dollars, 5 gigabytes, 6.5 ounces and 10 hours of battery.', b)


def mus006():
    b = _steps('', [('28 Apr 2003', 'store opens', '99 cents a song'), ('Over 200,000', 'songs offered', 'five major labels'), ('5 May 2003', 'over 1 million', 'songs in a week')], y=100, h=180, size=24, sub=21)
    b += t(375, 350, 'Over half of those sales were albums', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 400, 'At launch it needed a Mac and a US card', 25, GOLD, 'middle')
    b += t(375, 448, 'Apple press releases, as opened', 22, MUTED, 'middle')
    return frame('A store for 99 cents', 'Three steps: the store opens on 28 April 2003, over 200,000 songs from five labels, and over a million songs sold in the first week.', b)


def mus074():
    b = box(150, 40, 450, 300, PANEL, COPPER)
    b += f'<circle cx="215" cy="105" r="30" fill="{LINE}"/>' + t(265, 100, 'Band page', 28, GOLD, weight=700) + t(265, 132, 'free to set up', 21, MUTED)
    for i, w in enumerate(['music', 'photos', 'show dates', 'blog', 'bulletins']):
        b += box(180 + (i % 3) * 140, 170 + (i // 3) * 70, 130, 54, INKB, LINE) + t(245 + (i % 3) * 140, 205 + (i // 3) * 70, w, 21, PAPER, 'middle')
    b += t(375, 392, 'About 49 million members in January 2006', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 434, 'growing by about 4 million a month', 25, PAPER, 'middle')
    b += t(375, 474, 'Post-Gazette; no launch year given', 22, MUTED, 'middle')
    return frame('A page for every band', 'A band page with five labelled boxes for music, photos, show dates, blog and bulletins.', b)


def mus075():
    b = _steps('', [('14 Feb 2005', 'founded', 'Chen, Hurley, Karim'), ('23 April', 'first upload', '“me at the zoo”'), ('2006', 'Google deal', '$1.65 billion')], y=110, h=180, size=26, sub=22)
    b += t(375, 362, 'Three former PayPal employees', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'The upload year is implied, not stated', 23, MUTED, 'middle')
    b += t(375, 450, 'Tubefilter, which cites NBC News for the price', 22, MUTED, 'middle')
    return frame('Founding YouTube', 'Three steps: founded on 14 February 2005, first video uploaded on 23 April, and a Google deal that closed in 2006.', b)


def mus076():
    b = _tiles([('Released', '8 Nov', '2005'), ('Tracks', '47', 'five decades'), ('Cost', '~$1m', 'per Rob Kay'), ('Sales', '$45m+', 'in 2005')], size=38, label=22, sub=19)
    b += t(375, 372, 'The songs were cover versions', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'MTV bought Harmonix for $175 million in 2006', 24, PAPER, 'middle')
    b += t(375, 462, 'Ultimate Classic Rock', 22, MUTED, 'middle')
    return frame('Guitar Hero in numbers', 'Four tiles: released 8 November 2005, 47 tracks, about 1 million dollars to make and over 45 million dollars in sales in 2005.', b)


def mus077():
    b = _steps('', [('2004', '18 demos', 'handed out free'), ('Shared online', 'by fans', 'per Far Out'), ('23 Jan 2006', 'the album', '363,735 first week')], y=110, h=180, size=25, sub=21, arrows=False)
    b += t(375, 362, 'Called the fastest selling British debut', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'Paste and Far Out do not mention MySpace', 24, GOLD, 'middle')
    b += t(375, 452, 'Sales source is not named', 22, MUTED, 'middle')
    return frame('From demos to a debut', 'Three steps: 18 demos handed out in 2004, fans sharing the music online, and the album released on 23 January 2006.', b)


def mus078():
    b = t(375, 70, 'Pay what you like', 44, GOLD, 'middle', SERIF, style='italic')
    b += f'<line x1="90" y1="170" x2="660" y2="170" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
    b += f'<circle cx="150" cy="170" r="22" fill="{COPPER}"/>' + t(90, 230, 'including nothing', 24, PAPER) + t(660, 230, 'whatever they chose', 24, PAPER, 'end')
    b += t(375, 310, '10 October 2007, on the band’s own site', 28, PAPER, 'middle')
    b += t(375, 358, 'More than 2 million unauthorised downloads in a month', 25, PAPER, 'middle')
    b += t(375, 406, 'A CD followed a few months later', 25, PAPER, 'middle')
    b += t(375, 458, 'No average price or buyer count is published in the NPR page', 21, MUTED, 'middle')
    return frame('Pay what you like', 'A slider labelled pay what you like, from nothing to whatever the fan chose, with the release date 10 October 2007.', b)


def mus079():
    b = _steps('', [('2001', 'the iPod', 'came first'), ('29 June 2007', 'released', 'per American Songwriter'), ('Two months', 'over a million', 'Apple’s claim')], y=110, h=180, size=24, sub=20, arrows=False)
    b += t(375, 362, 'Music, calls, web and a touch screen in one', 27, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'The source gives no data on listening', 24, GOLD, 'middle')
    b += t(375, 452, 'Sales claim is Apple’s own', 21, MUTED, 'middle')
    return frame('The iPhone and music', 'Three steps: the iPhone released on 29 June 2007 and sold over a million in just over two months by Apple’s claim.', b)


def mus099():
    b = _steps('', [('2003', 'Vocaloid', 'software on sale'), ('31 Aug 2007', 'Hatsune Miku', 'Crypton Future Media'), ('Fans', 'make songs', 'shared on Niconico')], y=110, h=180, size=25, sub=21)
    b += t(375, 362, 'The software sold few copies before Miku', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'Yamaha made the voice software', 25, PAPER, 'middle')
    b += t(375, 452, 'Japan Times gives no sales totals', 22, MUTED, 'middle')
    return frame('A singer made of software', 'Three steps: Vocaloid on sale in 2003, Hatsune Miku on 31 August 2007, and fans making songs shared on Niconico.', b)


def mus007():
    b = box(20, 70, 340, 190, PANEL, COPPER) + t(190, 120, 'Launch', 28, GOLD, 'middle', weight=700) + t(190, 172, '7 Oct 2008', 40, PAPER, 'middle', SERIF) + t(190, 222, 'a handful of EU regions', 21, MUTED, 'middle')
    b += box(380, 70, 350, 190, PANEL, LINE) + t(555, 120, 'Paying users', 28, GOLD, 'middle', weight=700) + t(555, 172, '8m to 83m', 40, PAPER, 'middle', SERIF) + t(555, 222, 'Premium 2013, paid June 2018', 21, MUTED, 'middle')
    b += t(375, 328, 'Streaming: about 1% of global revenue in 2007', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 372, 'nearly 40% in 2017, Silicon Republic says', 25, PAPER, 'middle')
    b += t(375, 440, 'Figures are for different measures and years', 23, MUTED, 'middle')
    return frame('Spotify in figures', 'Two boxes: launch on 7 October 2008 and paying users growing from 8 million in 2013 to 83 million in June 2018.', b)


def mus080():
    b = t(375, 80, 'Bandcamp, 2008', 40, GOLD, 'middle', SERIF, style='italic')
    b += box(60, 120, 270, 130, PANEL, LINE) + t(195, 175, 'Fan pays', 30, PAPER, 'middle', weight=700) + t(195, 215, 'name your price', 22, MUTED, 'middle')
    b += arrow(336, 185, 414, 185)
    b += box(420, 120, 270, 130, PANEL, COPPER) + t(555, 175, 'Artist or label', 30, GOLD, 'middle', weight=700) + t(555, 215, 'paid directly, NPR says', 21, MUTED, 'middle')
    b += t(375, 320, 'Over $425 million paid out', 34, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 366, 'NPR does not say as of when', 25, GOLD, 'middle')
    b += t(375, 440, 'The revenue share is not stated', 23, MUTED, 'middle')
    return frame('Paying the artist directly', 'A fan box and an artist box joined by an arrow, with the figure over 425 million dollars paid out.', b)


def mus100():
    import math
    b = ''
    for i in range(60):
        h = 20 + 70 * abs(math.sin(i / 5.3) * math.cos(i / 11))
        b += f'<rect x="{50 + i * 11}" y="{170 - h / 2:.0f}" width="6" height="{h:.0f}" fill="{COPPER}"/>'
    b += box(250, 70, 130, 36, INKB, LINE) + t(315, 95, 'comment', 19, PAPER, 'middle')
    b += t(375, 270, 'Upload, share and comment on sound', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 322, 'Launched 2008 by Alexander Ljung and Eric Wahlforss', 24, GOLD, 'middle')
    b += t(375, 372, '175 million users as of 2023, Britannica says', 26, PAPER, 'middle')
    b += t(375, 424, 'Label licensing talks reported from 2014', 24, PAPER, 'middle')
    b += t(375, 466, 'Berlin headquarters', 22, MUTED, 'middle')
    return frame('A waveform with comments', 'A row of waveform bars with a comment box above, and notes on SoundCloud’s 2008 launch.', b)


def edition08_cover():
    b = f'<rect x="60" y="90" width="190" height="320" rx="28" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/><circle cx="155" cy="300" r="62" fill="{INKB}" stroke="{COPPER}" stroke-width="4"/><circle cx="155" cy="300" r="20" fill="{COPPER}"/><rect x="85" y="115" width="140" height="100" rx="8" fill="#12202e"/>'
    b += f'<polygon points="130,140 130,190 175,165" fill="{GOLD}"/>'
    b += f'<path d="M 330 250 q 30 -70 90 -30 q 40 -60 100 -10 q 70 0 70 50 q 0 50 -70 50 h -170 q -50 0 -50 -30 q 0 -30 30 -30" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/>'
    pts = ' '.join(f'{340 + k * 4},{380 + 26 * math.sin(k / 5):.0f}' for k in range(88))
    b += f'<polyline points="{pts}" fill="none" stroke="{PAPER}" stroke-width="5" stroke-linecap="round" stroke-opacity=".85"/>'
    b += t(40, 478, '2001', 52, GOLD, font=SERIF, style='italic') + t(710, 56, '2008', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Downloads to streaming, 2001 to 2008', 'A portable player at left, a cloud shape above a sound wave at right.', b)


# ---------------------------------------------------------------- Edition 09
def mus081():
    b = f'<line x1="60" y1="170" x2="690" y2="170" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/><line x1="60" y1="170" x2="640" y2="170" stroke="{COPPER}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<circle cx="60" cy="170" r="16" fill="{GOLD}"/><circle cx="640" cy="170" r="16" fill="{GOLD}"/>'
    b += t(60, 120, '15 July 2012', 29, PAPER) + t(640, 120, '21 December 2012', 29, PAPER, 'end') + t(60, 228, 'first posted', 23, MUTED) + t(640, 228, 'one billion views', 23, MUTED, 'end')
    b += t(375, 318, 'Less than six months', 38, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 372, 'YouTube calls it the first music video to reach a billion', 23, PAPER, 'middle')
    b += t(375, 420, 'Over 4.4 billion views by July 2022, YouTube says', 25, PAPER, 'middle')
    b += t(375, 464, 'The counts are YouTube’s own', 22, MUTED, 'middle')
    return frame('A billion views', 'A line from 15 July 2012 to 21 December 2012, the date Gangnam Style reached one billion views.', b)


def mus082():
    b = _tiles([('Released', '13 Dec', '2013, midnight'), ('Songs', '14', 'new, per Apple'), ('Videos', '17', 'per Apple'), ('Three days', '828,773', 'iTunes, worldwide')], size=36, label=22, sub=19)
    b += t(375, 372, 'Sold only on iTunes at first', 31, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 418, 'NPR says over 617,000 in three days; Apple gives 617,213', 22, GOLD, 'middle')
    b += t(375, 450, 'as US first week sales. The periods are described differently.', 22, GOLD, 'middle')
    return frame('A surprise album in numbers', 'Four tiles: released 13 December 2013, 14 songs, 17 videos and 828,773 albums sold in three days.', b)


def mus083():
    b = _steps('', [('2014', 'music leaves', 'Spotify'), ('7 Nov 2014', 'Swift explains', '“a grand experiment”'), ('9 June 2017', 'catalogue', 'returns')], y=110, h=180, size=26, sub=22)
    b += t(375, 362, 'Reason given for the return: sales milestones', 28, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, '1989 over 10 million; a 100 million song award', 24, PAPER, 'middle')
    b += t(375, 452, 'No licensing terms are stated', 22, MUTED, 'middle')
    return frame('Out and back again', 'Three steps: music leaves Spotify in 2014, Swift explains in an interview on 7 November 2014, and the catalogue returns on 9 June 2017.', b)


def mus084():
    b = _tiles([('Price', '$9.99', 'a month, US'), ('Free trial', '3 months', 'from 30 June'), ('Family', '$14.99', 'up to six people'), ('Radio', 'Beats 1', '24 hours a day')], size=34, label=22, sub=19)
    b += t(375, 372, 'Announced 8 June 2015, live on 30 June', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'On iPhone, iPad, Mac and PC; Android came later', 24, PAPER, 'middle')
    b += t(375, 462, 'Apple’s own press release', 22, MUTED, 'middle')
    return frame('Apple Music at launch', 'Four tiles: 9.99 dollars a month, a three month free trial, a 14.99 dollar family plan and the radio station Beats 1.', b)


def mus085():
    b = t(375, 56, '30 March 2015, press conference', 28, PAPER, 'middle', SERIF, style='italic')
    names = ['Usher', 'Rihanna', 'Nicki Minaj', 'Madonna', 'Kanye West', 'Daft Punk', 'Beyoncé', 'Jack White']
    for i, n in enumerate(names):
        x = 20 + (i % 4) * 183; y = 100 + (i // 4) * 70
        b += box(x, y, 168, 54, PANEL, LINE) + t(x + 84, y + 35, n, 22, PAPER, 'middle')
    b += t(375, 290, 'Named as co owners, with Jay-Z', 28, GOLD, 'middle')
    b += t(375, 346, 'Exclusives included Lemonade and The Life of Pablo', 25, PAPER, 'middle')
    b += t(375, 396, 'No subscriber numbers are published', 25, PAPER, 'middle')
    b += t(375, 450, 'Counterpoint estimates under 5% of subscribers', 22, MUTED, 'middle')
    return frame('Artists as owners', 'Eight artist names in boxes under a heading for the 30 March 2015 press conference, with notes on exclusives.', b)


def mus086():
    b = _steps('', [('2015', 'Year in Music', 'the first round up'), ('Winter 2016', 'Wrapped', 'the current name'), ('2019', '60 million', 'viewed it in a week')], y=110, h=180, size=26, sub=22)
    b += t(375, 362, 'Spotify has said it creates fear of missing out', 27, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, '1.2 million mentions on Twitter, per the Scotsman', 24, PAPER, 'middle')
    b += t(375, 452, 'Dates and figures are second hand, via HighTouch and Forbes', 21, MUTED, 'middle')
    return frame('From round up to ritual', 'Three steps: Year in Music in 2015, Wrapped in winter 2016, and 60 million people engaging with it in a week in 2019.', b)


def mus087():
    rows = [('Both versions, 6 months', 4.6, GOLD), ('Original video on YouTube', 2.6, COPPER), ('Spotify, both versions', 1.1, COPPER), ('Remix audio on YouTube', 0.425, COPPER)]
    b = ''
    for i, (n, v, col) in enumerate(rows):
        y = 70 + i * 82
        b += t(30, y, n, 22, PAPER) + f'<rect x="30" y="{y + 12}" width="{v / 4.6 * 560:.0f}" height="30" rx="3" fill="{col}"/>' + t(30 + v / 4.6 * 560 + 12, y + 36, f'{v} billion' if v >= 1 else '425 million', 22, PAPER)
    b += t(375, 430, 'Figures announced by Universal Music', 27, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 470, 'No independent audit is stated', 22, MUTED, 'middle')
    return frame('Plays of Despacito', 'Four horizontal bars: 4.6 billion plays in six months, 2.6 billion on the original video, 1.1 billion on Spotify and 425 million for the remix audio.', b)


def mus088():
    b = _steps('', [('Dec 2018', 'uploaded', 'beat bought for $30'), ('March 2019', 'Columbia deal', 'and chart removal'), ('13 Apr 2019', 'No. 1', 'Hot 100 chart date')], y=100, h=180, size=26, sub=21)
    b += t(375, 350, '19 weeks at number one', 40, GOLD, 'middle', SERIF, style='italic')
    b += t(375, 400, 'Removed from Hot Country Songs in March', 26, PAPER, 'middle')
    b += t(375, 442, 'Remix with Billy Ray Cyrus extended the run, Billboard says', 22, PAPER, 'middle')
    b += t(375, 478, 'The article gives no stream totals', 20, MUTED, 'middle')
    return frame('A viral song and a chart decision', 'Three steps: the song uploaded in December 2018, a label deal and chart removal in March 2019, and number one on 13 April 2019.', b)


def edition09_cover():
    b = f'<rect x="80" y="70" width="190" height="360" rx="30" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/><rect x="100" y="110" width="150" height="250" rx="8" fill="#12202e"/>'
    b += f'<polygon points="150,170 150,290 220,230" fill="{GOLD}"/><circle cx="175" cy="395" r="12" fill="{LINE}"/>'
    pts = ' '.join(f'{340 + k * 4},{380 + 30 * math.sin(k / 4):.0f}' for k in range(90))
    b += f'<polyline points="{pts}" fill="none" stroke="{COPPER}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<path d="M 520 150 c -30 -45 -90 -10 -60 30 c 20 25 60 45 60 45 c 0 0 40 -20 60 -45 c 30 -40 -30 -75 -60 -30 z" fill="none" stroke="{GOLD}" stroke-width="4"/>'
    b += t(40, 478, '2012', 52, GOLD, font=SERIF, style='italic') + t(710, 56, '2019', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Platforms, fans and viral music, 2012 to 2019', 'A phone with a play button at left and a sound wave with a heart outline at right.', b)


# ---------------------------------------------------------------- Edition 10
def mus089():
    b = _tiles([('Original video', '35m+', 'views, per NPR'), ('Tributes', '134,000', 'per TikTok'), ('Tribute views', '~0.5bn', 'combined'), ('Dreams', 'x3', 'sales, per NPR')], size=36, label=21, sub=19)
    b += t(375, 372, 'A 1977 single returns to the charts', 31, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'NPR gives no chart positions or sales totals', 25, GOLD, 'middle')
    b += t(375, 462, 'Figures are TikTok’s and NPR’s, October 2020', 22, MUTED, 'middle')
    return frame('Dreams on TikTok', 'Four tiles: over 35 million views, 134,000 tribute videos, about half a billion combined tribute views and sales tripled.', b)


def mus090():
    b = _tiles([('Epic’s record', '12.3m', 'players'), ('Set length', '~10 min', 'plus encores'), ('Year before', '10m+', 'Marshmello set'), ('Five events', '27.7m', 'unique players')], size=34, label=21, sub=19)
    b += t(375, 372, 'Every figure comes from Epic Games', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'How concurrency was measured is not stated', 25, GOLD, 'middle')
    b += t(375, 462, 'NPR and Game Developer, April 2020', 22, MUTED, 'middle')
    return frame('A concert inside a game', 'Four tiles: 12.3 million players, a set of about ten minutes, over 10 million for the previous year and 27.7 million unique players across five events.', b)


def mus091():
    b = _steps('', [('2018', 'contract ends', 'Universal deal'), ('2019', 'label sold', 'to Braun'), ('2021', 'first redo', 'Fearless'), ('2025', 'masters back', 'a Friday')], y=110, h=190, size=24, sub=19)
    b += t(375, 372, 'Swift called the 2019 sale her worst case scenario', 27, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'No prices are given for any of the sales', 24, GOLD, 'middle')
    b += t(375, 462, 'NPR, 30 May 2025', 22, MUTED, 'middle')
    return frame('Owning the master', 'Four steps: contract ends in 2018, label sold in 2019, first re-recording in 2021 and masters regained in 2025.', b)


def mus092():
    b = _tiles([('First week', '356.66m', 'streams'), ('Billboard 200', '13 weeks', 'at number one'), ('Hot 100', '22 songs', 'from the album'), ('Spotify', '#1', 'most streamed')], size=32, label=21, sub=18)
    b += t(375, 372, 'Sung in Spanish by a Puerto Rican artist', 30, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 420, 'It replaced Divide as the most streamed on Spotify', 25, PAPER, 'middle')
    b += t(375, 462, 'Digital Music News, July 2023; counter not named', 22, MUTED, 'middle')
    return frame('Un Verano Sin Ti in numbers', 'Four tiles: 356.66 million first week streams, 13 weeks at number one, 22 Hot 100 songs and top of Spotify.', b)


def mus093():
    b = _steps('', [('April 2023', 'shared', 'first on TikTok'), ('Days later', 'removal sought', 'by Universal Music'), ('Statement', '“deep fakes, fraud”', 'urged stakeholders')], y=110, h=180, size=24, sub=20)
    b += t(375, 362, 'The maker is known only as Ghostwriter', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'How the voices were made is not explained', 24, GOLD, 'middle')
    b += t(375, 452, 'No play counts in The Ringer’s piece', 22, MUTED, 'middle')
    return frame('A song with borrowed voices', 'Three steps: shared in April 2023 on TikTok, removal sought by Universal Music, and a statement about deep fakes and fraud.', b)


def mus094():
    b = _steps('', [('Late 1970s', 'home demo', 'recorded on a boombox'), ('Mid 1990s', 'tried and shelved', 'hiss and background TV'), ('2023', 'released', 'voice split out')], y=110, h=180, size=26, sub=20)
    b += t(375, 362, 'Billed as the last Beatles single', 29, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 410, 'The tool and the team are not named', 24, GOLD, 'middle')
    b += t(375, 452, 'NPR review; no release date on the page', 22, MUTED, 'middle')
    return frame('Rescuing a demo', 'Three steps: a home demo in the late 1970s, a shelved attempt in the mid 1990s and a 2023 release with the voice separated by software.', b)


def mus095():
    b = box(20, 80, 330, 170, PANEL, LINE) + t(185, 130, 'Plaintiffs', 28, GOLD, 'middle', weight=700) + t(185, 172, 'Universal, Sony, Warner', 24, PAPER, 'middle') + t(185, 208, 'with the RIAA', 22, MUTED, 'middle')
    b += box(400, 80, 330, 170, PANEL, COPPER) + t(565, 130, 'Defendants', 28, GOLD, 'middle', weight=700) + t(565, 172, 'Suno and Udio', 26, PAPER, 'middle') + t(565, 208, 'AI music generators', 22, MUTED, 'middle')
    b += arrow(356, 165, 394, 165)
    b += t(375, 316, 'Alleged: copying recordings at scale to train models', 26, PAPER, 'middle', SERIF, style='italic')
    b += t(375, 366, 'Damages sought: up to $150,000 per work', 25, PAPER, 'middle')
    b += t(375, 414, 'Everything shown is an allegation', 28, GOLD, 'middle')
    b += t(375, 458, 'Engadget reports no ruling', 22, MUTED, 'middle')
    return frame('Labels sue AI generators', 'Two boxes: three major labels with the RIAA on one side and Suno and Udio on the other, with a note that everything is alleged.', b)


def edition10_cover():
    import math
    b = ''
    for i in range(40):
        h = 18 + 90 * abs(math.sin(i / 4.0) * math.cos(i / 9.0))
        b += f'<rect x="{40 + i * 17}" y="{170 - h / 2:.0f}" width="9" height="{h:.0f}" fill="{COPPER}"/>'
    b += f'<circle cx="150" cy="340" r="90" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/><circle cx="150" cy="340" r="26" fill="{INKB}" stroke="{COPPER}" stroke-width="3"/><circle cx="150" cy="340" r="60" fill="none" stroke="{LINE}" stroke-width="2"/>'
    b += f'<rect x="330" y="270" width="150" height="150" rx="18" fill="{PANEL}" stroke="{GOLD}" stroke-width="4"/><polygon points="380,300 380,390 450,345" fill="{GOLD}"/>'
    b += f'<path d="M 560 300 q 30 -60 60 0 q 30 60 60 0" fill="none" stroke="{PAPER}" stroke-width="5"/><path d="M 560 380 q 30 -60 60 0 q 30 60 60 0" fill="none" stroke="{MUTED}" stroke-width="5" stroke-dasharray="10 8"/>'
    b += t(40, 478, '2020', 52, GOLD, font=SERIF, style='italic') + t(710, 56, '2024', 52, GOLD, 'end', SERIF, style='italic')
    return frame('Pandemic, short form video and AI, 2020 to 2024', 'A row of sound bars above a vinyl master disc, a video play button and two wave lines, one dashed.', b)


SETS = {'edition_02': {'mus-014': mus014, 'mus-015': mus015, 'mus-016': mus016, 'mus-017': mus017, 'mus-018': mus018,
                       'mus-019': mus019, 'mus-020': mus020, 'mus-021': mus021, 'mus-022': mus022, 'mus-096': mus096, 'edition-02': edition02_cover},
        'edition_03': {'mus-002': mus002, 'mus-023': mus023, 'mus-024': mus024, 'mus-025': mus025, 'mus-026': mus026,
                       'mus-027': mus027, 'mus-028': mus028, 'edition-03': edition03_cover},
        'edition_04': {'mus-029': mus029, 'mus-030': mus030, 'mus-031': mus031, 'mus-032': mus032, 'mus-033': mus033, 'mus-034': mus034,
                       'mus-035': mus035, 'mus-036': mus036, 'mus-037': mus037, 'mus-038': mus038, 'mus-039': mus039, 'mus-040': mus040,
                       'mus-041': mus041, 'mus-042': mus042, 'edition-04': edition04_cover},
        'edition_05': {'mus-003': mus003, 'mus-008': mus008, 'mus-043': mus043, 'mus-044': mus044, 'mus-045': mus045, 'mus-046': mus046, 'mus-047': mus047, 'mus-048': mus048, 'mus-049': mus049, 'mus-050': mus050, 'mus-051': mus051, 'mus-052': mus052, 'mus-097': mus097, 'edition-05': edition05_cover},
        'edition_06': {'mus-004': mus004, 'mus-009': mus009, 'mus-053': mus053, 'mus-054': mus054, 'mus-055': mus055, 'mus-056': mus056, 'mus-057': mus057, 'mus-058': mus058, 'mus-059': mus059, 'mus-060': mus060, 'mus-061': mus061, 'mus-062': mus062, 'mus-063': mus063, 'edition-06': edition06_cover},
        'edition_07': {'mus-064': mus064, 'mus-065': mus065, 'mus-066': mus066, 'mus-010': mus010, 'mus-067': mus067, 'mus-068': mus068, 'mus-098': mus098, 'mus-069': mus069, 'mus-070': mus070, 'mus-071': mus071, 'mus-072': mus072, 'mus-005': mus005, 'edition-07': edition07_cover},
        'edition_08': {'mus-073': mus073, 'mus-006': mus006, 'mus-074': mus074, 'mus-075': mus075, 'mus-076': mus076, 'mus-077': mus077, 'mus-078': mus078, 'mus-079': mus079, 'mus-099': mus099, 'mus-007': mus007, 'mus-080': mus080, 'mus-100': mus100, 'edition-08': edition08_cover},
        'edition_09': {'mus-081': mus081, 'mus-082': mus082, 'mus-083': mus083, 'mus-084': mus084, 'mus-085': mus085, 'mus-086': mus086, 'mus-087': mus087, 'mus-088': mus088, 'edition-09': edition09_cover},
        'edition_10': {'mus-089': mus089, 'mus-090': mus090, 'mus-091': mus091, 'mus-092': mus092, 'mus-093': mus093, 'mus-094': mus094, 'mus-095': mus095, 'edition-10': edition10_cover}}

if __name__ == '__main__':
    out = Path(sys.argv[2])
    for name, fn in SETS[sys.argv[1]].items():
        (out / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
