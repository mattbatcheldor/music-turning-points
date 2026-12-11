"""Original editorial illustrations for Music Turning Points.

Scenes are drawn in code on a 750 by 500 canvas. They use generic silhouettes and
generic instruments, never a portrait of a real person and never a drawing of a
specific product, sleeve or logo. Each scene is labelled in the archive as an
illustration or an illustrative reconstruction, not as a photograph.
Usage: python tools/art/scenes.py assets
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from diagrams import (INK, INKB, PANEL, PAPER, GOLD, COPPER, MUTED, LINE, SERIF, t, box, frame, arrow, disc)  # noqa: E402

DEF = ('<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ba82" stop-opacity=".34"/>'
       '<stop offset="1" stop-color="#f3ba82" stop-opacity=".02"/></linearGradient>'
       '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f3ba82" stop-opacity=".55"/>'
       '<stop offset="1" stop-color="#f3ba82" stop-opacity="0"/></radialGradient></defs>')
WOOD = '#4a2f22'
WOODL = '#8a5a3a'


def floor(y=446):
    return f'<rect x="0" y="{y}" width="750" height="{500 - y}" fill="#120c16"/><line x1="0" y1="{y}" x2="750" y2="{y}" stroke="{LINE}" stroke-width="2"/>'


def beam(x1, x2, bx1, bx2, y0=0, y1=500, o=1):
    return f'<polygon points="{x1},{y0} {x2},{y0} {bx2},{y1} {bx1},{y1}" fill="url(#beam)" opacity="{o}"/>'


def glow(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#glow)"/>'


def person(cx, base, h, w=None, col=INKB, hat=False, arm=None):
    """Plain silhouette. arm=(dx, dy) draws one raised or reaching arm."""
    w = w or h * .17
    top = base - h
    d = f'<path d="M {cx - w:.0f} {base} L {cx - w * .72:.0f} {top + h * .3:.0f} Q {cx} {top + h * .2:.0f} {cx + w * .72:.0f} {top + h * .3:.0f} L {cx + w:.0f} {base} Z" fill="{col}"/>'
    d += f'<circle cx="{cx}" cy="{top + h * .13:.0f}" r="{h * .085:.1f}" fill="{col}"/>'
    if hat:
        d += f'<path d="M {cx - h * .1:.0f} {top + h * .1:.0f} Q {cx} {top - h * .03:.0f} {cx + h * .1:.0f} {top + h * .1:.0f} Z" fill="{col}"/>'
    if arm:
        d += f'<path d="M {cx + w * .6:.0f} {top + h * .34:.0f} L {cx + w * .6 + arm[0]:.0f} {top + h * .34 + arm[1]:.0f}" stroke="{col}" stroke-width="{h * .05:.0f}" stroke-linecap="round"/>'
    return d


def crowd(y, n, x0=-10, x1=760, hmin=70, hmax=110, seed=3, col=INKB):
    d = ''
    step = (x1 - x0) / n
    for i in range(n):
        s = (i * 37 + seed * 17) % 7
        h = hmin + (hmax - hmin) * s / 6
        cx = x0 + step * (i + .5) + ((i * 13) % 9 - 4)
        d += person(cx, y + 60, h, h * .3, col)
    return d


def mic(x, top, base, col=COPPER):
    d = f'<line x1="{x}" y1="{top + 22}" x2="{x}" y2="{base}" stroke="{col}" stroke-width="5"/>'
    d += f'<line x1="{x - 28}" y1="{base}" x2="{x + 28}" y2="{base}" stroke="{col}" stroke-width="7"/>'
    d += f'<ellipse cx="{x}" cy="{top}" rx="12" ry="20" fill="#cfd2d8" stroke="{col}" stroke-width="3"/>'
    return d


def acoustic(cx, cy, s=1.0, rot=0):
    g = f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">'
    g += f'<rect x="-8" y="-170" width="16" height="130" fill="#2a1a14" stroke="{COPPER}" stroke-width="2"/>'
    g += f'<rect x="-13" y="-184" width="26" height="22" rx="4" fill="{COPPER}"/>'
    g += f'<circle cx="0" cy="-18" r="34" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/><circle cx="0" cy="34" r="46" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/>'
    g += f'<circle cx="0" cy="6" r="11" fill="{INKB}"/><rect x="-18" y="48" width="36" height="5" fill="{INKB}"/></g>'
    return g


def electric(cx, cy, s=1.0, rot=0, body=COPPER):
    g = f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">'
    g += f'<rect x="-7" y="-190" width="14" height="150" fill="#2a1a14" stroke="{GOLD}" stroke-width="2"/><rect x="-12" y="-206" width="24" height="22" rx="4" fill="{GOLD}"/>'
    g += f'<path d="M -34 -36 Q -48 -4 -40 22 Q -52 52 -24 62 Q 0 74 28 58 Q 48 40 36 12 Q 44 -14 30 -36 Z" fill="{body}" stroke="{PAPER}" stroke-width="2"/>'
    g += f'<rect x="-14" y="6" width="28" height="9" fill="{INKB}"/><rect x="-14" y="26" width="28" height="9" fill="{INKB}"/></g>'
    return g


def radio(x, y, w, h):
    d = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{WOOD}" stroke="{COPPER}" stroke-width="4"/>'
    d += f'<rect x="{x + w * .1}" y="{y + h * .14}" width="{w * .5}" height="{h * .72}" rx="8" fill="#1a1019" stroke="{LINE}" stroke-width="2"/>'
    for i in range(5):
        d += f'<line x1="{x + w * .14}" y1="{y + h * (.26 + i * .12)}" x2="{x + w * .56}" y2="{y + h * (.26 + i * .12)}" stroke="#3b2a3f" stroke-width="3"/>'
    d += f'<circle cx="{x + w * .8}" cy="{y + h * .32}" r="{h * .13}" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/><circle cx="{x + w * .8}" cy="{y + h * .7}" r="{h * .13}" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/>'
    return d


def waves(cx, cy, r0=30, n=3, gap=26, a0=-.9, a1=.9, o=.9, col=GOLD, sw=4):
    d = ''
    for i in range(n):
        r = r0 + i * gap
        d += f'<path d="M {cx + r * math.cos(a0):.0f} {cy + r * math.sin(a0):.0f} A {r} {r} 0 0 1 {cx + r * math.cos(a1):.0f} {cy + r * math.sin(a1):.0f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{o - i * .2:.2f}" stroke-linecap="round"/>'
    return d


def string_lights(y0, y1, n=11, x0=20, x1=730):
    d = f'<path d="M {x0} {y0} Q {(x0 + x1) / 2} {y1} {x1} {y0}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    for i in range(n):
        u = i / (n - 1)
        x = x0 + (x1 - x0) * u
        y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * y1 + u * u * y0
        d += f'<circle cx="{x:.0f}" cy="{y + 8:.0f}" r="6" fill="{GOLD}"/>' + glow(round(x), round(y + 8), 22)
    return d


# ------------------------------------------------------------------ Edition 02

def s018():
    """A ballroom bandstand and dancers."""
    b = DEF + f'<rect width="750" height="500" fill="#1e1322"/>'
    b += f'<path d="M 120 330 L 120 140 Q 375 20 630 140 L 630 330 Z" fill="#2b1c2e" stroke="{COPPER}" stroke-width="3"/>'
    b += glow(375, 200, 220) + string_lights(60, 130)
    b += f'<rect x="170" y="318" width="410" height="26" fill="{WOOD}" stroke="{COPPER}" stroke-width="2"/>'
    # band: clarinet, trombone, drummer, bass
    b += person(250, 318, 140, 28) + f'<line x1="268" y1="236" x2="300" y2="190" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>'
    b += person(330, 318, 150, 30) + f'<line x1="350" y1="240" x2="420" y2="244" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<circle cx="440" cy="284" r="30" fill="{WOOD}" stroke="{GOLD}" stroke-width="3"/><circle cx="440" cy="284" r="14" fill="none" stroke="{COPPER}" stroke-width="2"/>'
    b += person(440, 318, 150, 30)
    b += f'<ellipse cx="520" cy="278" rx="26" ry="38" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/>' + person(520, 318, 150, 30) + mic(375, 262, 318)
    b += floor(344).replace('#120c16', '#241628')
    # dancers
    for cx, y, h in [(150, 470, 170), (300, 480, 190), (470, 478, 185), (610, 472, 172)]:
        b += person(cx - 20, y, h, h * .16) + person(cx + 22, y, h * .94, h * .15)
    return frame('A ballroom dance floor, illustrated', 'Silhouettes of a dance band on a ballroom bandstand with couples dancing in front.', b)


def s020():
    """A bare room with one microphone and a seated guitarist."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>'
    b += f'<rect x="470" y="70" width="190" height="230" fill="#2b1c2e" stroke="{COPPER}" stroke-width="4"/><line x1="565" y1="70" x2="565" y2="300" stroke="{COPPER}" stroke-width="3"/><line x1="470" y1="185" x2="660" y2="185" stroke="{COPPER}" stroke-width="3"/>'
    b += '<polygon points="470,300 660,300 540,500 330,500" fill="url(#beam)"/>'
    b += floor(430)
    # chair and seated figure
    b += f'<rect x="206" y="330" width="96" height="14" fill="{WOOD}"/><line x1="212" y1="344" x2="206" y2="430" stroke="{WOOD}" stroke-width="8"/><line x1="296" y1="344" x2="302" y2="430" stroke="{WOOD}" stroke-width="8"/>'
    b += f'<line x1="206" y1="330" x2="200" y2="236" stroke="{WOOD}" stroke-width="8"/>'
    b += f'<path d="M 214 330 L 222 250 Q 252 226 282 250 L 300 330 Z" fill="{INKB}"/><circle cx="252" cy="214" r="23" fill="{INKB}"/>'
    b += f'<path d="M 232 330 L 224 430 L 246 430 L 270 346 L 330 430 L 350 424 L 290 330 Z" fill="{INKB}"/>'
    b += acoustic(306, 326, .62, 68)
    b += mic(402, 270, 430) + f'<path d="M 402 430 Q 440 470 520 466" fill="none" stroke="{MUTED}" stroke-width="3"/>'
    b += waves(380, 322, 26, 3, 24, -1.2, 1.2)
    return frame('A one microphone session, illustrated', 'A seated guitarist facing a single microphone in a bare room with a window.', b)


def s021():
    """A club singer in a spotlight."""
    b = DEF + '<rect width="750" height="500" fill="#150e1a"/>' + beam(300, 450, 190, 560) + floor(430)
    b += f'<rect x="230" y="408" width="290" height="22" fill="{WOOD}" stroke="{COPPER}" stroke-width="2"/>'
    b += person(375, 408, 268, 44) + mic(375, 214, 408)
    for cx, cy in [(120, 440), (630, 450), (250, 480), (500, 486)]:
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="78" ry="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>' + glow(cx, cy - 18, 34) + f'<circle cx="{cx}" cy="{cy - 14}" r="6" fill="{GOLD}"/>'
    b += crowd(350, 9, 0, 750, 52, 70, 1, '#241628')
    return frame('A club singer in the spotlight, illustrated', 'A singer in silhouette at a standing microphone in a spotlight, with candlelit tables in front.', b)


def s096():
    """A radio at the centre of a listening room."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>'
    b += f'<path d="M 520 60 L 520 190 Q 520 120 600 120 Q 680 120 680 190 L 680 60 Z" fill="#12202e" stroke="{COPPER}" stroke-width="3"/><circle cx="600" cy="110" r="22" fill="{PAPER}" fill-opacity=".85"/>'
    for sx, sy in [(560, 70), (640, 80), (620, 150)]:
        b += f'<circle cx="{sx}" cy="{sy}" r="3" fill="{PAPER}"/>'
    b += floor(430)
    b += f'<rect x="250" y="300" width="250" height="14" fill="{WOOD}"/><line x1="268" y1="314" x2="262" y2="430" stroke="{WOOD}" stroke-width="8"/><line x1="482" y1="314" x2="488" y2="430" stroke="{WOOD}" stroke-width="8"/>'
    b += radio(290, 198, 170, 102) + waves(375, 250, 120, 3, 28, -2.5, -.64, .8)
    for cx, h in [(130, 210), (205, 190)]:
        b += person(cx, 430, h, h * .2)
    for cx, h in [(550, 200), (630, 180), (700, 150)]:
        b += person(cx, 430, h, h * .2)
    for x in (340, 410):
        b += f'<path d="M {x} 286 h 22 l -3 14 h -16 z" fill="{GOLD}" fill-opacity=".8"/>'
    return frame('Listening together, illustrated', 'A radio set on a table with listeners in silhouette gathered around it at night.', b)


# ------------------------------------------------------------------ Edition 04

def s030():
    """A seated guitarist, one voice and one guitar."""
    b = DEF + '<rect width="750" height="500" fill="#1d1321"/>' + glow(375, 250, 300) + floor(440)
    b += f'<rect x="262" y="344" width="150" height="14" fill="{WOOD}"/><line x1="270" y1="358" x2="262" y2="440" stroke="{WOOD}" stroke-width="8"/><line x1="404" y1="358" x2="412" y2="440" stroke="{WOOD}" stroke-width="8"/>'
    b += f'<path d="M 290 344 L 300 252 Q 336 226 372 252 L 388 344 Z" fill="{INKB}"/><circle cx="338" cy="212" r="26" fill="{INKB}"/>'
    b += f'<path d="M 300 344 L 290 440 L 316 440 L 340 360 L 396 440 L 420 432 L 372 344 Z" fill="{INKB}"/>'
    b += acoustic(344, 316, .78, 78)
    b += mic(250, 198, 440) + waves(470, 280, 30, 4, 28, -.9, .9)
    return frame('One voice and one guitar, illustrated', 'A seated guitarist in silhouette with a nylon string guitar and a microphone, in a softly lit room.', b)


def s037():
    """A generic modular synthesizer cabinet with patch cords."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>'
    b += f'<rect x="70" y="50" width="610" height="262" rx="10" fill="{WOOD}" stroke="{COPPER}" stroke-width="4"/>'
    for i in range(4):
        x = 90 + i * 148
        b += f'<rect x="{x}" y="70" width="140" height="222" rx="4" fill="#2a1d2c" stroke="{LINE}" stroke-width="2"/>'
        for r in range(3):
            for c in range(2):
                cx, cy = x + 40 + c * 60, 112 + r * 66
                b += f'<circle cx="{cx}" cy="{cy}" r="19" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/><line x1="{cx}" y1="{cy}" x2="{cx + 11 * math.cos(r + c * 2):.0f}" y2="{cy - 11 * math.sin(r + c * 2 + 1):.0f}" stroke="{PAPER}" stroke-width="3"/>'
    for (x1, y1, x2, y2, col) in [(150, 130, 420, 196, GOLD), (210, 262, 540, 130, COPPER), (300, 130, 600, 262, PAPER), (450, 262, 160, 196, GOLD)]:
        mx, my = (x1 + x2) / 2, max(y1, y2) + 70
        b += f'<path d="M {x1} {y1} Q {mx} {my} {x2} {y2}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/><circle cx="{x1}" cy="{y1}" r="7" fill="{col}"/><circle cx="{x2}" cy="{y2}" r="7" fill="{col}"/>'
    b += f'<rect x="130" y="330" width="490" height="96" rx="8" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/>'
    for i in range(18):
        x = 140 + i * 26.5
        b += f'<rect x="{x:.0f}" y="338" width="24" height="80" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>'
    for i in (0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15):
        b += f'<rect x="{140 + i * 26.5 + 17:.0f}" y="338" width="16" height="50" fill="{INKB}"/>'
    return frame('A modular synthesiser, illustrated', 'A generic modular synthesiser: panels of knobs joined by looping patch cords, above a keyboard.', b)


def s038():
    """An outdoor festival stage at dusk with an electric guitar and a crowd."""
    b = DEF + '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2339"/><stop offset="1" stop-color="#7a4a3a"/></linearGradient></defs>'
    b += '<rect width="750" height="500" fill="url(#sky)"/>'
    b += f'<rect x="80" y="170" width="590" height="190" fill="#1a1019" stroke="{COPPER}" stroke-width="3"/><rect x="60" y="150" width="630" height="24" fill="{INKB}"/>'
    for x in (150, 300, 450, 600):
        b += f'<circle cx="{x}" cy="190" r="7" fill="{GOLD}"/><polygon points="{x - 6},196 {x + 6},196 {x + 40},360 {x - 40},360" fill="url(#beam)"/>'
    b += f'<rect x="440" y="260" width="64" height="96" fill="{PANEL}" stroke="{COPPER}" stroke-width="3"/><circle cx="472" cy="308" r="22" fill="{INKB}" stroke="{LINE}" stroke-width="2"/>'
    b += f'<rect x="510" y="290" width="54" height="66" fill="{PANEL}" stroke="{COPPER}" stroke-width="3"/><circle cx="537" cy="323" r="16" fill="{INKB}" stroke="{LINE}" stroke-width="2"/>'
    b += person(340, 360, 175, 32) + electric(370, 270, .52, 62) + mic(290, 214, 360)
    b += person(210, 360, 150, 28) + person(560, 360, 150, 28) + f'<ellipse cx="620" cy="320" rx="26" ry="38" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<rect x="0" y="360" width="750" height="140" fill="#120c16"/>'
    b += crowd(380, 11, 0, 750, 90, 130, 5) + crowd(420, 8, 20, 740, 100, 150, 2)
    return frame('A festival stage at dusk, illustrated', 'A stage with an electric guitarist, amplifiers and a band in silhouette, with a crowd in front.', b)


def s039():
    """A studio: piano, singer and microphone."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>'
    for i in range(5):
        b += f'<rect x="{30 + i * 70}" y="40" width="54" height="170" rx="4" fill="#2a1d2c" stroke="{LINE}" stroke-width="2"/>'
    b += f'<rect x="440" y="40" width="270" height="170" rx="4" fill="#12202e" stroke="{LINE}" stroke-width="2"/><circle cx="575" cy="126" r="26" fill="none" stroke="{GOLD}" stroke-width="3"/><circle cx="575" cy="126" r="8" fill="{GOLD}"/>'
    b += beam(300, 420, 240, 520) + floor(430)
    # piano
    b += f'<rect x="60" y="300" width="300" height="130" rx="8" fill="{INKB}" stroke="{COPPER}" stroke-width="3"/>'
    b += f'<rect x="60" y="300" width="300" height="26" fill="{PAPER}"/>'
    for i in range(15):
        b += f'<line x1="{60 + i * 20}" y1="300" x2="{60 + i * 20}" y2="326" stroke="{LINE}" stroke-width="1.5"/>'
    for i in (0, 1, 3, 4, 5, 7, 8, 10, 11, 12):
        b += f'<rect x="{74 + i * 20}" y="300" width="12" height="16" fill="{INKB}"/>'
    b += person(150, 430, 170, 30) + f'<rect x="124" y="372" width="62" height="12" fill="{INKB}"/>'
    b += person(480, 430, 280, 44, arm=(-30, 20)) + mic(425, 208, 430)
    b += waves(510, 230, 40, 3, 26, -.2, 1.0, .8)
    return frame('A recording studio session, illustrated', 'A pianist at an upright piano and a singer at a microphone in a studio with padded wall panels.', b)


# ------------------------------------------------------------------ Edition 05

def s008():
    """A block party: DJ, two turntables, a crowd and a speaker."""
    b = DEF + '<rect width="750" height="500" fill="#1a1019"/>' + string_lights(40, 100, 12) + floor(440)
    b += f'<rect x="40" y="190" width="110" height="250" rx="6" fill="{PANEL}" stroke="{COPPER}" stroke-width="3"/><circle cx="95" cy="250" r="32" fill="{INKB}" stroke="{LINE}" stroke-width="3"/><circle cx="95" cy="360" r="42" fill="{INKB}" stroke="{LINE}" stroke-width="3"/>'
    b += person(375, 330, 200, 36, col='#4a3550')
    b += f'<rect x="170" y="300" width="410" height="14" fill="{WOOD}"/><rect x="190" y="314" width="14" height="126" fill="{WOOD}"/><rect x="546" y="314" width="14" height="126" fill="{WOOD}"/>'
    for cx in (240, 510):
        b += f'<rect x="{cx - 70}" y="262" width="140" height="40" rx="5" fill="{PANEL}" stroke="{COPPER}" stroke-width="3"/>' + disc(cx, 282, 32, 3, 8, 2).replace('r="32"', 'r="30"')
        b += f'<line x1="{cx + 54}" y1="268" x2="{cx + 24}" y2="280" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="338" y="266" width="74" height="34" rx="4" fill="{INKB}" stroke="{COPPER}" stroke-width="3"/><line x1="375" y1="270" x2="375" y2="296" stroke="{GOLD}" stroke-width="4"/>'
    b += crowd(380, 12, 0, 750, 100, 150, 4) + glow(375, 200, 150)
    return frame('A block party, illustrated', 'A DJ in silhouette behind two turntables and a mixer, with a speaker stack and a dancing crowd.', b)


def s044():
    """An indoor arena with a large stage and a packed floor."""
    b = DEF + '<rect width="750" height="500" fill="#150e1a"/>'
    b += f'<path d="M -20 250 Q 375 -40 770 250" fill="none" stroke="{LINE}" stroke-width="3"/><path d="M 0 300 Q 375 20 750 300" fill="none" stroke="{LINE}" stroke-width="3"/>'
    for i in range(24):
        x = 40 + i * 28
        y = 250 - 170 * math.sin(math.pi * (x / 750)) + 90
        b += f'<circle cx="{x}" cy="{y:.0f}" r="5" fill="{PANEL}"/><circle cx="{x}" cy="{y + 24:.0f}" r="5" fill="{PANEL}"/>'
    b += f'<rect x="150" y="220" width="450" height="120" fill="#1f1424" stroke="{COPPER}" stroke-width="3"/>'
    for x in (200, 300, 375, 450, 550):
        b += f'<circle cx="{x}" cy="150" r="8" fill="{GOLD}"/><polygon points="{x - 7},156 {x + 7},156 {x + 60},330 {x - 60},330" fill="url(#beam)"/>'
    for cx, h in [(220, 100), (290, 106), (350, 110), (410, 112), (470, 104), (530, 100)]:
        b += person(cx, 340, h, h * .2)
    b += mic(375, 244, 340) + electric(300, 300, .3, 30) + f'<rect x="470" y="286" width="62" height="48" fill="{PANEL}" stroke="{COPPER}" stroke-width="2"/>'
    b += f'<rect x="0" y="340" width="750" height="160" fill="#120c16"/>' + crowd(350, 16, 0, 750, 90, 130, 2) + crowd(400, 12, 20, 740, 100, 150, 6)
    return frame('An arena concert, illustrated', 'A band in silhouette on a large indoor arena stage with beams of light, in front of a packed floor.', b)


# ------------------------------------------------------------------ Edition 06

def s053():
    """A generic step sequencer drum machine, with three separate facts."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>'
    b += f'<rect x="60" y="20" width="630" height="140" rx="12" fill="#2f2230" stroke="{COPPER}" stroke-width="4"/>'
    for i in range(8):
        cx = 108 + i * 78
        b += f'<circle cx="{cx}" cy="62" r="17" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/><line x1="{cx}" y1="62" x2="{cx + 9 * math.cos(i * .9):.0f}" y2="{62 - 9 * math.sin(i * .9 + 1):.0f}" stroke="{PAPER}" stroke-width="3"/>'
    for i in range(16):
        x = 82 + i * 38
        col = COPPER if (i // 4) % 2 == 0 else GOLD
        b += f'<rect x="{x}" y="100" width="30" height="42" rx="5" fill="{col}" stroke="{INKB}" stroke-width="2"/>'
    cards = [('$1,200', 'price new', 'date not given', 'Smithsonian'), ('12,000', 'units sold', 'about, undated', 'Smithsonian, RNZ'), ('$100', 'or less, used', 'mid 1980s', 'Smithsonian')]
    for i, (a, c, w, d) in enumerate(cards):
        x = 20 + i * 245
        b += box(x, 184, 230, 270, PANEL, COPPER if i == 0 else LINE)
        b += t(x + 115, 256, a, 50, GOLD, 'middle', SERIF, weight=700) + t(x + 115, 304, c, 28, PAPER, 'middle') + t(x + 115, 354, w, 27, PAPER, 'middle') + t(x + 115, 420, d, 24, MUTED, 'middle')
    b += t(375, 486, 'Three separate facts, not one scale', 24, MUTED, 'middle')
    return frame('A drum machine and three separate facts', 'A generic step sequencer drum machine with sixteen step buttons, above three labelled cards: 1,200 dollars when new, about 12,000 sold, and 100 dollars or less second hand by the mid 1980s.', b)


def s058():
    """A generic digital keyboard synthesizer."""
    b = DEF + '<rect width="750" height="500" fill="#1b1220"/>' + glow(375, 300, 300)
    b += f'<rect x="30" y="120" width="690" height="290" rx="14" fill="#2f2230" stroke="{COPPER}" stroke-width="4"/>'
    b += f'<rect x="60" y="145" width="250" height="90" rx="6" fill="#12202e" stroke="{LINE}" stroke-width="2"/>'
    for i in range(6):
        cx = 92 + i * 38
        b += f'<circle cx="{cx}" cy="190" r="13" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    for r in range(2):
        for i in range(8):
            b += f'<rect x="{350 + i * 44}" y="{150 + r * 44}" width="34" height="30" rx="4" fill="{PANEL}" stroke="{COPPER}" stroke-width="2"/>'
    for i in range(3):
        b += f'<rect x="{60 + i * 60}" y="262" width="30" height="44" rx="4" fill="{INKB}" stroke="{GOLD}" stroke-width="2"/>'
    b += f'<rect x="30" y="316" width="690" height="94" rx="6" fill="{INKB}"/>'
    for i in range(23):
        b += f'<rect x="{34 + i * 29.8:.0f}" y="320" width="27" height="86" fill="{PAPER}"/>'
    for i in (0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21):
        b += f'<rect x="{34 + i * 29.8 + 19:.0f}" y="320" width="20" height="54" fill="{INKB}" stroke="{LINE}" stroke-width="1"/>'
    b += t(375, 462, 'A generic keyboard synthesiser. The screen shows six circles for six operators.', 19, MUTED, 'middle')
    return frame('A digital keyboard synthesiser, illustrated', 'A generic keyboard synthesiser with a small screen showing six circles, rows of buttons and a keyboard.', b)


def s009():
    """Two stadiums joined by a satellite."""
    b = DEF + '<rect width="750" height="500" fill="#14101c"/>'
    for x, y in [(60, 60), (150, 110), (300, 40), (460, 90), (600, 50), (700, 120), (230, 150)]:
        b += f'<circle cx="{x}" cy="{y}" r="2.5" fill="{PAPER}" fill-opacity=".7"/>'
    b += f'<rect x="335" y="64" width="80" height="42" rx="6" fill="{PANEL}" stroke="{GOLD}" stroke-width="3"/><rect x="300" y="72" width="30" height="26" fill="#12202e" stroke="{GOLD}" stroke-width="2"/><rect x="420" y="72" width="30" height="26" fill="#12202e" stroke="{GOLD}" stroke-width="2"/><circle cx="375" cy="85" r="9" fill="{COPPER}"/>'
    b += f'<path d="M 150 300 L 345 108" stroke="{COPPER}" stroke-width="4" stroke-dasharray="10 8"/><path d="M 605 300 L 405 108" stroke="{COPPER}" stroke-width="4" stroke-dasharray="10 8"/>'
    for cx in (150, 605):
        b += f'<ellipse cx="{cx}" cy="360" rx="130" ry="70" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/><ellipse cx="{cx}" cy="360" rx="84" ry="38" fill="#1b1220" stroke="{LINE}" stroke-width="3"/>'
        b += f'<rect x="{cx - 30}" y="344" width="60" height="22" fill="{WOOD}"/>'
        for k in range(14):
            a = k / 14 * math.pi * 2
            b += f'<circle cx="{cx + 108 * math.cos(a):.0f}" cy="{360 + 54 * math.sin(a):.0f}" r="5" fill="{GOLD}" fill-opacity=".75"/>'
    b += t(150, 462, 'London', 28, PAPER, 'middle', weight=700) + t(605, 462, 'Philadelphia', 28, PAPER, 'middle', weight=700)
    return frame('Two stadiums on one broadcast, illustrated', 'Two stadiums, one in London and one in Philadelphia, each with a stage and a crowd, joined by dashed lines to a satellite above.', b)


# ------------------------------------------------------------------ Edition 07

def s071():
    """A small band under street lamps, with arches and palms."""
    b = DEF + '<rect width="750" height="500" fill="#1a1220"/>'
    for i in range(5):
        x = 20 + i * 150
        b += f'<path d="M {x} 330 L {x} 190 Q {x + 65} 110 {x + 130} 190 L {x + 130} 330 Z" fill="#2b1c2e" stroke="{LINE}" stroke-width="2"/>'
    for x in (60, 690):
        b += f'<line x1="{x}" y1="440" x2="{x + 10}" y2="190" stroke="{INKB}" stroke-width="9"/>'
        for a in (-70, -35, 0, 35, 70, 105):
            ax = x + 10 + 70 * math.cos(math.radians(a - 90))
            ay = 190 + 40 * math.sin(math.radians(a - 90)) + 30
            b += f'<path d="M {x + 10} 190 Q {(x + 10 + ax) / 2} {ay - 50:.0f} {ax:.0f} {ay:.0f}" fill="none" stroke="{INKB}" stroke-width="7" stroke-linecap="round"/>'
    b += glow(375, 230, 240) + floor(440)
    b += person(190, 440, 210, 36) + f'<line x1="210" y1="320" x2="250" y2="270" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>'
    b += person(310, 440, 220, 36) + acoustic(334, 400, .46, 56)
    b += f'<path d="M 440 350 h 46 l -6 90 h -34 z" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/>' + person(470, 400, 190, 32)
    b += f'<ellipse cx="560" cy="330" rx="34" ry="54" fill="{WOOD}" stroke="{COPPER}" stroke-width="3" transform="rotate(8 560 330)"/><line x1="560" y1="384" x2="560" y2="440" stroke="{COPPER}" stroke-width="5"/>'
    b += person(585, 440, 200, 34, arm=(-26, 40))
    return frame('A Havana street band, illustrated', 'A small band in silhouette with a trumpet, guitar, drum and bass beneath arches and palm trees at night.', b)


def s010():
    """A television contest stage with a jury table and camera."""
    b = DEF + '<rect width="750" height="500" fill="#150e1a"/>'
    b += f'<rect x="120" y="60" width="510" height="270" fill="#1f1424" stroke="{COPPER}" stroke-width="4"/>'
    for i in range(7):
        x = 150 + i * 70
        b += f'<line x1="{x}" y1="70" x2="{x}" y2="320" stroke="#3b2a3f" stroke-width="2"/>'
    for x, col in [(180, GOLD), (375, PAPER), (570, COPPER)]:
        b += f'<circle cx="{x}" cy="40" r="9" fill="{col}"/><polygon points="{x - 8},46 {x + 8},46 {x + 80},330 {x - 80},330" fill="url(#beam)"/>'
    b += floor(330).replace('#120c16', '#241628')
    b += person(280, 326, 160, 28, arm=(-20, -36)) + person(375, 326, 176, 28, arm=(26, -40)) + person(470, 326, 160, 28, arm=(20, 30))
    b += f'<rect x="40" y="380" width="250" height="40" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/>'
    for cx in (90, 165, 240):
        b += person(cx, 380, 110, 22)
    b += f'<rect x="520" y="360" width="90" height="56" rx="6" fill="{PANEL}" stroke="{COPPER}" stroke-width="3"/><circle cx="596" cy="372" r="5" fill="#c33"/><polygon points="610,376 650,360 650,416 610,400" fill="{INKB}" stroke="{COPPER}" stroke-width="2"/>'
    b += f'<line x1="565" y1="416" x2="540" y2="480" stroke="{COPPER}" stroke-width="5"/><line x1="565" y1="416" x2="590" y2="480" stroke="{COPPER}" stroke-width="5"/><line x1="565" y1="416" x2="565" y2="490" stroke="{COPPER}" stroke-width="5"/>'
    return frame('A television talent contest, illustrated', 'Three dancers in silhouette on a studio stage, a judges table at the left and a television camera at the right.', b)


# ------------------------------------------------------------------ Edition 08

def s076():
    """A generic plastic guitar controller and falling notes."""
    b = DEF + '<rect width="750" height="500" fill="#14101c"/>'
    b += f'<polygon points="470,30 690,30 740,470 420,470" fill="#1f1424" stroke="{LINE}" stroke-width="2"/>'
    for i in range(1, 5):
        x1, x2 = 470 + i * 44, 420 + i * 64
        b += f'<line x1="{x1}" y1="30" x2="{x2}" y2="470" stroke="{LINE}" stroke-width="2"/>'
    cols = ['#6bbf59', '#d9534f', '#f0c84a', '#5b8dd9', '#e8924a']
    for (lane, yy) in [(0, 110), (2, 190), (4, 270), (1, 330), (3, 394), (2, 440)]:
        u = (yy - 30) / 440
        cx = (470 + (lane + .5) * 44) * (1 - u) + (420 + (lane + .5) * 64) * u
        r = 8 + 16 * u
        b += f'<circle cx="{cx:.0f}" cy="{yy}" r="{r:.0f}" fill="{cols[lane]}" stroke="{INKB}" stroke-width="3"/>'
    b += f'<g transform="translate(200,300) rotate(-58)">' + f'<rect x="-8" y="-210" width="16" height="190" fill="#2a1a14" stroke="{COPPER}" stroke-width="2"/>'
    for i, c in enumerate(cols):
        b += f'<circle cx="0" cy="{-190 + i * 28}" r="9" fill="{c}" stroke="{INKB}" stroke-width="2"/>'
    b += f'<path d="M -50 -20 Q -78 10 -56 44 Q -70 84 -26 90 Q 14 94 40 62 Q 66 30 44 -4 Q 40 -30 -10 -24 Z" fill="{PANEL}" stroke="{GOLD}" stroke-width="3"/><rect x="-18" y="30" width="36" height="10" fill="{GOLD}"/></g>'
    b += t(40, 472, 'A generic plastic guitar, for illustration', 19, MUTED)
    return frame('A plastic guitar game, illustrated', 'A generic plastic guitar controller with five coloured buttons, beside a lane of falling coloured notes on a screen.', b)


# ------------------------------------------------------------------ Edition 10

def s089():
    """A longboard on an evening road."""
    b = DEF + '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2339"/><stop offset="1" stop-color="#b5714e"/></linearGradient></defs>'
    b += '<rect width="750" height="500" fill="url(#dusk)"/>'
    b += f'<path d="M 0 300 L 90 230 L 170 290 L 280 200 L 400 300 L 520 220 L 640 290 L 750 240 L 750 330 L 0 330 Z" fill="#241628"/>'
    b += f'<rect x="0" y="330" width="750" height="170" fill="#161019"/><polygon points="330,330 420,330 700,500 -40,500" fill="#221826"/>'
    for k in range(5):
        b += f'<line x1="{375}" y1="{340 + k * 36}" x2="{375}" y2="{352 + k * 36 + 8}" stroke="{GOLD}" stroke-width="{3 + k}" stroke-linecap="round"/>'
    # skater
    b += f'<path d="M 120 420 L 600 420" stroke="{LINE}" stroke-width="1"/>'
    b += f'<rect x="250" y="418" width="250" height="14" rx="7" fill="{WOOD}" stroke="{COPPER}" stroke-width="3"/><circle cx="290" cy="446" r="13" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/><circle cx="460" cy="446" r="13" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/>'
    b += f'<path d="M 340 418 L 360 330 L 400 330 L 416 418 Z" fill="{INKB}"/><path d="M 350 340 L 330 250 Q 372 226 414 250 L 404 340 Z" fill="{INKB}"/><circle cx="372" cy="214" r="24" fill="{INKB}"/>'
    b += f'<path d="M 408 262 L 470 232" stroke="{INKB}" stroke-width="14" stroke-linecap="round"/><rect x="466" y="198" width="22" height="46" rx="6" fill="#a8325a" stroke="{INKB}" stroke-width="3"/><path d="M 340 262 L 300 300" stroke="{INKB}" stroke-width="14" stroke-linecap="round"/>'
    b += f'<rect x="590" y="70" width="110" height="190" rx="16" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/><polygon points="627,130 627,190 677,160" fill="{GOLD}"/>'
    for i in range(3):
        b += f'<circle cx="{560 - i * 34}" cy="{110 + i * 16}" r="{7 - i}" fill="{GOLD}" fill-opacity="{.9 - i * .25}"/>'
    return frame('A skateboard ride, illustrated', 'A rider in silhouette on a longboard along an evening road, holding a bottle, with a phone showing a play button in the sky.', b)


def s090():
    """A giant avatar silhouette above a crowd of tiny players, in a made up game world."""
    b = DEF + '<defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1230"/><stop offset="1" stop-color="#5b3a6b"/></linearGradient></defs>'
    b += '<rect width="750" height="500" fill="url(#gsky)"/>'
    for x, y in [(60, 50), (200, 90), (330, 40), (560, 60), (690, 100), (460, 120), (120, 160)]:
        b += f'<circle cx="{x}" cy="{y}" r="2.5" fill="{PAPER}"/>'
    b += glow(375, 200, 260)
    b += f'<path d="M 0 400 Q 150 340 300 390 Q 450 340 600 380 Q 700 360 750 390 L 750 500 L 0 500 Z" fill="#241628"/>'
    # giant avatar
    b += f'<path d="M 300 420 L 330 230 L 420 230 L 450 420 Z" fill="#150d1b" stroke="{GOLD}" stroke-width="3" stroke-opacity=".7"/>'
    b += f'<circle cx="375" cy="180" r="48" fill="#150d1b" stroke="{GOLD}" stroke-width="3" stroke-opacity=".7"/>'
    b += f'<path d="M 330 250 L 220 150" stroke="#150d1b" stroke-width="34" stroke-linecap="round"/><path d="M 420 250 L 540 140" stroke="#150d1b" stroke-width="34" stroke-linecap="round"/>'
    b += f'<path d="M 330 250 L 220 150 M 420 250 L 540 140" stroke="{GOLD}" stroke-width="3" stroke-opacity=".7" fill="none"/>'
    b += f'<circle cx="375" cy="180" r="74" fill="none" stroke="{GOLD}" stroke-width="3" stroke-opacity=".35"/>'
    # tiny players
    for row, (y, n, sz) in enumerate([(440, 13, 20), (472, 14, 24)]):
        for i in range(n):
            x = 30 + i * (690 / (n - 1)) + (row * 20 % 14)
            b += f'<circle cx="{x:.0f}" cy="{y - sz * .6:.0f}" r="{sz * .3:.0f}" fill="{INKB}"/><path d="M {x - sz * .4:.0f} {y + 12} L {x - sz * .25:.0f} {y - sz * .3:.0f} L {x + sz * .25:.0f} {y - sz * .3:.0f} L {x + sz * .4:.0f} {y + 12} Z" fill="{INKB}"/>'
    b += t(375, 54, 'A made up game world, not a screenshot', 20, MUTED, 'middle')
    return frame('A concert inside a game, illustrated', 'A towering glowing figure in a made up game world, with rows of tiny player figures below.', b)


def s094():
    """A boombox cassette recorder with a television glowing behind."""
    b = DEF + '<rect width="750" height="500" fill="#1a1220"/>'
    b += f'<rect x="440" y="60" width="240" height="190" rx="10" fill="{INKB}" stroke="{COPPER}" stroke-width="4"/><rect x="456" y="76" width="208" height="150" rx="6" fill="#16283a"/>'
    for i in range(6):
        b += f'<line x1="456" y1="{90 + i * 24}" x2="664" y2="{90 + i * 24}" stroke="#2c4a66" stroke-width="3" stroke-dasharray="{12 + i * 4} 9"/>'
    b += glow(560, 150, 200) + floor(420)
    b += f'<rect x="90" y="300" width="560" height="14" fill="{WOOD}"/>'
    b += f'<rect x="130" y="206" width="400" height="94" rx="10" fill="{PANEL}" stroke="{COPPER}" stroke-width="4"/>'
    for cx in (196, 466):
        b += f'<circle cx="{cx}" cy="253" r="32" fill="{INKB}" stroke="{GOLD}" stroke-width="3"/><circle cx="{cx}" cy="253" r="20" fill="none" stroke="{LINE}" stroke-width="2"/><circle cx="{cx}" cy="253" r="6" fill="{GOLD}"/>'
    b += f'<rect x="262" y="228" width="136" height="50" rx="4" fill="#12202e" stroke="{LINE}" stroke-width="2"/><circle cx="296" cy="253" r="12" fill="none" stroke="{PAPER}" stroke-width="2"/><circle cx="364" cy="253" r="12" fill="none" stroke="{PAPER}" stroke-width="2"/>'
    b += f'<path d="M 190 206 Q 330 150 470 206" fill="none" stroke="{COPPER}" stroke-width="8" stroke-linecap="round"/>'
    b += waves(330, 250, 220, 3, 22, -2.0, -1.1, .7)
    return frame('A home recording on a boombox, illustrated', 'A generic boombox cassette recorder on a shelf, with a television glowing behind it.', b)


SETS = {
    'mus-018': s018, 'mus-020': s020, 'mus-021': s021, 'mus-096': s096,
    'mus-030': s030, 'mus-037': s037, 'mus-038': s038, 'mus-039': s039,
    'mus-008': s008, 'mus-044': s044,
    'mus-053': s053, 'mus-058': s058, 'mus-009': s009,
    'mus-071': s071, 'mus-010': s010,
    'mus-076': s076,
    'mus-089': s089, 'mus-090': s090, 'mus-094': s094,
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    for name, fn in SETS.items():
        (out / f'{name}.svg').write_text(fn(), encoding='utf-8')
        print('wrote', name)
