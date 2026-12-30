"""June 2026: South Point at two in the morning, and the black lane with a white cat on it (gallery 2026-06-21_0339)."""
import random
from things import P, L, R, C, G, lg

DOWN = 'x2="0" y2="1"'
STARS = [(0, .30), (.2, .06), (.385, .17), (.56, .33), (.60, .66), (.925, .70), (1, .33)]  # handle first, then round the bowl

def grass(w, base, n, seed, tall, f):
    q = random.Random(seed); d = ''
    for _ in range(n):
        x = q.uniform(-10, w + 10); h = q.uniform(.4, 1) * tall; k = q.uniform(6, 26); y = base(x)
        d += f'M{x - 2:.0f} {y + 6:.0f}Q{x + k * .25:.0f} {y - h * .6:.0f} {x + k:.0f} {y - h:.0f}Q{x + k * .5 + 3:.0f} {y - h * .5:.0f} {x + 3:.0f} {y + 6:.0f}Z'
    return P(d, f)

def point():
    """The last of the land, dry grass, and the car that brought them there."""
    top = lambda x: 226 - 92 * max(0, min(1, (x - 640) / 620)) ** .8 + 6 * ((x // 90) % 2)
    land = 'M0 400V232C260 214 470 232 660 222C860 206 1010 150 1230 138C1390 128 1500 134 1600 126V400Z'
    near = 'M0 400V300C300 276 620 300 900 282C1180 262 1400 226 1600 214V400Z'
    car = G('translate(1312 58)', P('M-150 78L-560 46V128L-150 90Z', 'url(#jbeam)'), P('M-160 86C-158 62-140 56-112 54L-78 28C-70 22-60 20-48 20H20C36 20 44 26 54 34L78 54C94 56 100 64 100 86Z', '#1B2C4C'), P('M-98 52L-70 31Q-64 27-54 27H-22V52ZM-14 27H16Q30 28 38 36L56 52H-14Z', '#33507E'), L('M-158 70H98', '#0B1526', 2, .6), C(-104, 88, 16, '#070C16'), C(-104, 88, 7, '#4E617F'), C(52, 88, 16, '#070C16'), C(52, 88, 7, '#4E617F'), P('M-159 66L-144 64L-146 74L-159 76Z', '#FFF3C4'), P('M99 64L90 62L90 73L100 75Z', '#E5402C'), '<path class="cabin" d="M-14 27H16Q30 28 38 36L56 52H-14Z" fill="#FFD27A" opacity=".55"/>')
    return (f'<svg class="point" viewBox="0 0 1600 400" preserveAspectRatio="xMaxYMax slice" aria-hidden="true"><defs><linearGradient id="jbeam" x1="1" x2="0"><stop stop-color="#FFEDB0" stop-opacity=".5"/><stop offset="1" stop-color="#FFEDB0" stop-opacity="0"/></linearGradient>{lg("jl", (0, "#1B2F50"), (1, "#0A1426"), d=DOWN)}</defs>'
            + car + P(land, 'url(#jl)') + '<g class="gr g1">' + grass(1600, lambda x: 230 if x < 660 else 230 - (x - 660) * .108, 420, 3, 42, '#223A5E') + '</g>' + P(near, '#0A1528') + '<g class="gr g2">' + grass(1600, lambda x: 296 if x < 800 else 296 - (x - 800) * .1, 520, 8, 74, '#0E1C35') + '</g></svg>')

def lane():
    """Too dark to see: move the lamp. Something white is sitting in the middle of it."""
    q = random.Random(339)
    leaf = lambda x, y, r, s, f: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.0f}" ry="{s * .34:.0f}" fill="{f}" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>'
    bush = ''.join(leaf(x, y, q.uniform(-70, 70), q.uniform(16, 40), q.choice(['#2E4B34', '#3C6040', '#24402E', '#4C7449', '#5C8450'])) for _ in range(430) for x in [q.choice((q.uniform(-20, 560), q.uniform(1040, 1620)))] for y in [q.uniform(230, 560) + abs(x - 800) * -.1])
    stones = ''.join(f'<ellipse cx="{q.gauss(800, 330):.0f}" cy="{y:.0f}" rx="{(y - 480) * .12 + 3:.0f}" ry="{(y - 480) * .035 + 1.5:.0f}" fill="{q.choice(["#6E6A62", "#57544E", "#827C70", "#48463F"])}"/>' for y in sorted(q.uniform(500, 800) for _ in range(230)))
    cat = (P('M798 604C770 606 764 580 772 548C778 522 788 512 800 510C814 512 824 524 829 550C836 582 828 606 798 604Z', '#F4F1EA') + P('M826 590C858 592 872 574 864 552C860 542 850 546 853 556C858 572 842 578 822 574Z', '#E5E0D5')
           + P('M776 604Q774 594 784 594H794L796 606H778ZM804 606L806 594H816Q826 594 824 604Z', '#FFFFFF') + L('M800 566V594', '#CFC8BA', 2)
           + '<g class="nod">' + P('M776 496L772 462L790 476Q800 472 811 476L828 462L825 496C827 516 814 526 800 526C787 526 774 516 776 496Z', '#FBF9F4') + P('M777 484L776 470L786 478ZM824 484L825 470L815 478Z', '#E9B9AE') + '<g class="eyes"><ellipse cx="789" cy="497" rx="5.500" ry="5" fill="#CFF29A"/><ellipse cx="812" cy="497" rx="5.500" ry="5" fill="#CFF29A"/><ellipse cx="789" cy="497" rx="2.200" ry="4.200" fill="#10180E"/><ellipse cx="812" cy="497" rx="2.200" ry="4.200" fill="#10180E"/></g>' + P('M797 507H804L800.500 511Z', '#D98C86') + '</g>')
    lamp = G('translate(330 0)', L('M0 0V92', '#8A6A3C', 3), '<g class="lamp">', P('M-40 118L0 90L40 118Z', '#7A4E22'), R(-28, 118, 56, 60, '#FFC766', 2), L('M-28 118V178M-9 118V178M9 118V178M28 118V178M-28 148H28', '#5E3A17', 4), P('M-36 178H36L28 190H-28Z', '#7A4E22'), '</g>')
    body = lambda k: f'<g>{P("M0 520Q800 430 1600 520V800H0Z", "#3A3833")}{P("M640 486H960L1420 800H180Z", "#4B4841")}{stones}{bush}{P("M0 0H620L380 92L0 176Z", "#4A3018")}{L("M0 176L380 92L620 0", "#8A5E30", 6)}</g>'
    return (f'<svg viewBox="0 0 1600 800" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A lane with no lights, a small lantern under the eaves, and a white cat sitting in the middle."><defs><radialGradient id="jlamp"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#999"/><stop offset="1" stop-color="#000"/></radialGradient><radialGradient id="jwarm"><stop offset="0" stop-color="#FFC05A" stop-opacity=".5"/><stop offset="1" stop-color="#FFC05A" stop-opacity="0"/></radialGradient>'
            f'<mask id="jm" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="800"><rect width="1600" height="800" fill="#0B0B0B"/><circle cx="330" cy="150" r="300" fill="url(#jlamp)" opacity=".7"/><circle class="torch" cx="800" cy="560" r="330" fill="url(#jlamp)"/></mask></defs><rect width="1600" height="800" fill="#02040B"/><g mask="url(#jm)">{body(0)}</g><circle cx="330" cy="150" r="230" fill="url(#jwarm)"/>{lamp}<g class="wcat">{cat}</g></svg>')

def cover():
    q = random.Random(6)
    at = [(30 + x * 236, 168 + y * 150) for x, y in STARS]
    sky = ''.join(C(f'{q.uniform(0, 300):.0f}', f'{q.uniform(0, 340):.0f}', f'{q.uniform(.4, 1.3):.1f}', '#fff', f'{q.uniform(.3, .9):.2f}') for _ in range(130))
    link = L('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in at) + f'L{at[3][0]:.0f} {at[3][1]:.0f}', '#8FB0E8', 1.2, .8)
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMax slice"><defs><linearGradient id="jcv" x2="0" y2="1"><stop stop-color="#0A1836"/><stop offset=".8" stop-color="#2A4C84"/></linearGradient></defs><rect width="300" height="400" fill="url(#jcv)"/>' + sky + link + ''.join(C(f'{x:.0f}', f'{y:.0f}', 11, '#BFD3FF', .22) + C(f'{x:.0f}', f'{y:.0f}', 4.2, '#FFF6D2') for x, y in at)
            + P('M0 400V346Q90 330 170 338T300 322V400Z', '#0A1528') + grass(300, lambda x: 344 - x * .05, 150, 4, 26, '#0A1528') + '</svg>')
