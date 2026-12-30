"""September 2025: from the top of an oak, straight down. The squirrel is fine."""
import math, random
def P(d, f, more=''): return f'<path d="{d}" fill="{f}" {more}/>'
def L(d, s, w=2, more=''): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
def R(x, y, w, h, f, r=0, more=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {more}/>'
def C(x, y, r, f, more=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {more}/>'
def E(x, y, a, b, f, more=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {more}/>'
def G(t, *a, c=''):
    if t and c: return G(t, G('', *a, c=c))
    return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" transform={chr(34)}{t}{chr(34)}" if t else ""}>{"".join(a)}</g>'
LEAF = 'M0 0C-3 -8 -14 -8 -14 -16C-13 -22 -6 -20 -6 -24C-18 -26 -22 -36 -17 -42C-12 -46 -7 -40 -7 -46C-16 -52 -14 -64 -6 -66C-4 -74 4 -74 6 -66C14 -64 16 -52 7 -46C7 -40 12 -46 17 -42C22 -36 18 -26 6 -24C6 -20 13 -22 14 -16C14 -8 3 -8 0 0Z'
GREENS = ['#4F6B2C', '#6B8238', '#8A9440', '#A89A3E', '#3E5826', '#B98B35']
def leaf(x, y, s, t, f): return f'<g transform="translate({x:.0f} {y:.0f}) rotate({t:.0f}) scale({s:.2f})"><path d="{LEAF}" fill="{f}"/><path d="M0 6V-60M0 -14L-9 -18M0 -14L9 -18M0 -32L-12 -38M0 -32L12 -38M0 -50L-7 -56M0 -50L7 -56" stroke="#2E3F18" stroke-opacity=".4" stroke-width="1.600" fill="none"/></g>'
def acorn(x=0, y=0, s=1, t=0): return G(f'translate({x} {y}) rotate({t}) scale({s})', P('M-11 -2Q-12 16 0 24Q12 16 11 -2Z', '#B5762E'), P('M-6 2Q-7 12 -2 18', 'none', 'stroke="#E3B26A" stroke-width="3" stroke-linecap="round"'), P('M-14 0Q-15 -13 0 -14Q15 -13 14 0Q0 5 -14 0Z', '#6E4A28'), L('M-8 -9L-4 1M0 -13V2M8 -9L4 1M-12 -5Q0 0 12 -5', '#4B3019', 1.5), L('M0 -14Q1 -20 5 -22', '#4B3019', 3.4))

def squirrel():
    """Side on, sitting, an acorn in both paws."""
    fur, dark, pale = '#A85A2A', '#7E3F1B', '#F0D9BC'
    tail = P('M96 150C150 156 176 112 160 70C150 40 116 34 104 56C98 72 116 78 124 90C132 108 104 118 92 132Z', dark) + P('M104 142C140 142 158 108 146 74C138 54 118 50 112 62C116 74 134 80 136 98C136 118 116 128 104 142Z', '#C97B45') + L('M118 66Q148 90 122 130M130 62Q160 96 130 134', '#E0A070', 2.4, 'opacity=".6"')
    return (G('', tail, c='tl8') + P('M44 152Q34 104 62 84Q98 78 106 118Q110 146 98 154Z', fur) + P('M46 150Q42 112 58 98Q74 106 70 150Z', pale) + P('M78 154Q74 122 98 122Q116 132 106 154Z', dark) + E(70, 154, 24, 6, dark)
            + P('M26 62Q24 36 50 32Q80 32 82 60Q80 88 52 88Q30 84 26 62Z', fur) + P('M52 36Q50 14 60 6Q70 18 68 38Z', dark) + P('M64 40Q68 20 78 16Q82 30 76 46Z', fur) + P('M28 66Q34 84 54 84Q44 72 36 62Z', pale) + C(46, 54, 6, '#17110D') + C(44, 52, 2, '#fff') + E(26, 62, 4, 3, '#2A1A12') + L('M30 70Q36 74 42 70', '#5B2C12', 2) + L('M30 66L12 62M30 69L12 72', '#F0D9BC', 1.2)
            + L('M74 104Q52 100 38 108', dark, 10) + L('M66 114Q50 112 40 116', fur, 9))

def ground():
    q = random.Random(9); lawn = ''.join(E(q.randint(-300, 1900), q.randint(-300, 1200), q.randint(40, 150), q.randint(20, 70), q.choice(['#8FA452', '#7E9546', '#9DAE5E']), 'opacity=".5"') for _ in range(46))
    tree = lambda x, y, r: C(x + r * .22, y + r * .3, r, '#4E6330', 'opacity=".55"') + ''.join(C(f'{x + r * .55 * math.cos(a):.0f}', f'{y + r * .55 * math.sin(a):.0f}', f'{r * .52:.0f}', f) for a, f in zip([i * 1.047 for i in range(6)], ['#5F7F35', '#6E8E3D', '#587630', '#7C9A45', '#668638', '#5A7A33'])) + C(x - r * .1, y - r * .12, f'{r * .5:.0f}', '#86A24C')
    car = lambda x, y, t, f: G(f'translate({x} {y}) rotate({t})', R(-27, -11, 56, 26, '#2E3340', 7, 'opacity=".35"'), R(-28, -13, 56, 26, f, 8), R(-12, -10, 25, 20, '#26303A', 4), R(-8, -9, 16, 18, f, 3), R(24, -10, 4, 6, '#FFF3C4', 1), R(24, 4, 4, 6, '#FFF3C4', 1))
    path = L('M-300 760Q300 560 800 540T1900 210', '#C9BD9F', 74) + L('M-300 760Q300 560 800 540T1900 210', '#DED4B9', 66) + L('M-300 760Q300 560 800 540T1900 210', '#C2B697', 66, 'stroke-dasharray="1.500 44" style="stroke-linecap:butt"') + L('M800 540Q900 760 860 1200', '#DED4B9', 44)
    road = L('M-300 210L1900 -250', '#6C6E70', 104) + L('M-300 210L1900 -250', '#F1E2A8', 3, 'stroke-dasharray="22 20"')
    roof = G('translate(1120 660) rotate(-11)', R(8, 12, 330, 210, '#4E5A35', 2, 'opacity=".6"'), R(0, 0, 330, 210, '#B9A594', 2), R(9, 9, 312, 192, '#CDBBA9', 1), R(40, 36, 64, 44, '#97A0A3', 2), C(72, 58, 15, '#6C7578'), L('M72 44V72M58 58H86', '#97A0A3', 3), R(128, 36, 44, 44, '#97A0A3', 2), R(210, 110, 80, 60, '#8FB2BD', 1), L('M250 110V170M210 140H290', '#E6EEEE', 3))
    who = lambda x, y, f, t: G(f'translate({x} {y}) rotate({t}) scale(.8)', E(3, 4, 13, 8, '#6E6A55', 'opacity=".5"'), E(0, 0, 12, 7, f), C(0, -1, 5.5, q.choice(['#2B1D14', '#6B4524', '#1A1718'])))
    return (R(-700, -700, 3000, 2300, '#879C4C') + lawn + road + car(330, 58, -12, '#B5402E') + car(600, 34, 168, '#E9E6DC') + car(1130, -108, -12, '#3E6A8C') + path + roof
            + ''.join(tree(x, y, r) for x, y, r in ((180, 330, 58), (80, 470, 42), (1010, 330, 46), (1130, 380, 60), (1320, 460, 44), (560, 760, 56), (440, 830, 40), (690, 860, 34), (1480, 520, 58), (330, 290, 30), (950, 730, 30))) + who(230, 640, '#8E4A6A', 74) + who(1210, 432, '#3E6A8C', 66) + who(1240, 420, '#C9952E', 66) + who(868, 900, '#4B6B4F', 8))

def person():
    """Me from above: the parting in the hair is accurate."""
    return ('<g class="me9"><g class="turn9">' + E(5, 8, 25, 15, '#5E5A44', 'opacity=".55"') + '<g class="ft">' + E(-8, -13, 5, 9, '#26282E') + E(8, 13, 5, 9, '#26282E') + '</g>' + E(0, 0, 24, 13, '#5D6470') + R(-11, 4, 22, 15, '#3E2F28', 5) + '<g class="hd">' + C(0, -2, 11.5, '#1D1916') + L('M0 -12Q1 -4 0 6', '#EBC3A2', 1.8) + '</g><g class="up">' + C(0, -2, 11.5, '#1D1916') + E(0, 0, 8.5, 9, '#EBC3A2') + C(-3, -1, 1.2, '#17110D') + C(3, -1, 1.2, '#17110D') + E(0, 4, 1.8, 2.2, '#8E3B34') + '</g></g><g class="ow">' + L('M-15 -20L-22 -32M0 -24V-38M15 -20L22 -32', '#FFF3C4', 3.4) + '</g></g>')

def trunk():
    vx, vy = 846, 500; near = [(1090, 1000), (1180, 1000), (1280, 1000), (1390, 1000), (1500, 1000), (1640, 1000), (1760, 940), (1800, 850)]
    q = random.Random(5); far = lambda i: (vx - 18 + i * 5.4, vy + 6 - i * 1.6)
    out = P(f'M{far(0)[0]:.0f} {far(0)[1]:.0f}Q{960} 700 1060 1000H1900V760Q1160 600 {far(7)[0]:.0f} {far(7)[1]:.0f}Z', '#5F4630') + P(f'M{far(0)[0]:.0f} {far(0)[1]:.0f}Q960 700 1060 1000H1240Q1010 680 {far(2)[0]:.0f} {far(2)[1]:.0f}Z', '#3F2D1E')
    for i in range(64):
        k = q.random(); X, Y = 1070 + k * 760, 1000 - k * 190; a, b = sorted((q.random() ** 1.6, q.random() ** 1.6)); fx, fy = far(k * 7); pt = lambda t: (fx + (X - fx) * t + 26 * math.sin(t * 9 + i) * t * .5, fy + (Y - fy) * t ** 1.12)
        (x0, y0), (xm, ym), (x1, y1) = pt(a), pt((a + b) / 2), pt(b); w = 1 + 9 * b ** 1.6
        out += L(f'M{x0:.0f} {y0:.0f}Q{xm:.0f} {ym:.0f} {x1:.0f} {y1:.0f}', q.choice(['#3F2D1E', '#7D6045', '#8E7152', '#4B3624']), f'{w:.1f}', 'opacity=".8"')
    return E(vx + 6, vy + 6, 46, 22, '#4E5F2B') + out

def cluster(cx, cy, n, spread, s, seed, tones=GREENS):
    q = random.Random(seed); return ''.join(leaf(cx + q.gauss(0, spread), cy + q.gauss(0, spread * .7), s * q.uniform(.75, 1.25), q.uniform(0, 360), q.choice(tones)) for _ in range(n))

TITLE = (('松', 236, 350, 232, -7), ('鼠', 434, 350, 176, 4), ('不', 578, 388, 126, -5), ('会', 680, 420, 92, 6), ('恐', 752, 448, 64, -4), ('高', 799, 470, 42, 5), ('吗', 831, 488, 28, -6))
TALL = (('松', 752, 274, 150, -7), ('鼠', 922, 270, 136, 5), ('不', 972, 386, 104, -4), ('会', 872, 402, 78, 6), ('恐', 790, 412, 60, -5), ('高', 792, 468, 42, 5), ('吗', 828, 486, 28, -6))
def title(T=TITLE): return ''.join(f'<g class="ch" style="--i:{i}"><text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" transform="rotate({t} {x} {y})" fill="#FFF6DC" stroke="#33401A" stroke-width="{s * .07:.1f}" paint-order="stroke" stroke-linejoin="round">{c}</text></g>' for i, (c, x, y, s, t) in enumerate(T))

def hero():
    mid = L('M1010 620Q700 700 500 660', '#4B3624', 15) + L('M1060 700Q1010 880 900 930', '#4B3624', 20) + cluster(520, 668, 16, 62, .8, 3) + cluster(890, 926, 16, 70, .95, 4) + L('M1200 640Q1330 470 1470 440', '#4B3624', 18) + cluster(1440, 446, 20, 74, .95, 6)
    near = L('M1700 420Q1480 372 1300 384T1066 352', '#3F2D1E', 46) + L('M1700 412Q1480 362 1300 374T1066 346', '#6E5238', 26) + L('M1660 400Q1480 356 1330 366', '#97795A', 5) + L('M1310 380Q1240 440 1216 510', '#4B3624', 16) + cluster(1216, 540, 9, 44, 1.5, 11) + cluster(1560, 250, 24, 120, 2.1, 12) + cluster(1540, 520, 9, 60, 1.8, 13) + acorn(1262, 470, 2, 12) + acorn(1500, 392, 2.2, -8) + cluster(60, 850, 20, 110, 2.2, 14) + acorn(150, 770, 2.3, 20)
    return ('<svg class="down" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="deep">' + ground() + person() + '</g><g class="stem">' + trunk() + f'<g class="mid9">{mid}</g></g><g class="ttl wide">' + title() + '</g><g class="ttl tall">' + title(TALL) + '</g><g class="perch"><g class="near9">' + near + G('translate(1056 166) scale(1.24)', squirrel()) + '<g class="held">' + acorn(1092, 312, 1.35, 16) + '</g></g></g><g class="drops"></g><symbol id="acn" viewBox="-20 -26 40 54" overflow="visible">' + acorn() + '</symbol></svg>')

def bark():
    q = random.Random(2); out = ''
    for i in range(70):
        x, y, h = q.uniform(0, 200), q.uniform(0, 600), q.uniform(50, 170); f, w = q.choice(['#3F2D1E', '#7D6045', '#8E7152', '#4B3624']), q.uniform(3, 9)
        bow = q.choice((-8, 8))
        for dy in (-600, 0): out += L(f'M{x:.0f} {y + dy:.0f}q{bow} {h / 2:.0f} 0 {h:.0f}', f, f'{w:.1f}', 'opacity=".75"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 600" width="200" height="600"><rect width="200" height="600" fill="#5F4630"/>{out}<rect width="46" height="600" fill="#2E2014" opacity=".35"/></svg>'

def climber():
    """Flat on the trunk, seen from behind, going up."""
    f, d = '#A85A2A', '#7E3F1B'; paw = lambda x, y, k, c: G('', L(f'M{44 if x < 60 else 76} {y + (14 if y < 70 else -12)}L{x} {y}', d, 9), L(f'M{x} {y}l-4 -7M{x} {y}v-9M{x} {y}l4 -7', d, 2.6), c=c)
    return ('<svg class="sq9" viewBox="0 0 120 220" aria-hidden="true"><g class="flip9">' + G('', P('M60 128C38 150 22 176 40 204C54 220 82 214 88 192C92 172 76 150 60 128Z', d), P('M60 138C46 156 36 178 48 198C58 208 76 204 78 188C80 172 70 156 60 138Z', '#C97B45'), c='tl9') + paw(20, 44, 1, 'pa') + paw(100, 58, 1, 'pb') + paw(18, 118, 1, 'pb') + paw(102, 108, 1, 'pa')
            + P('M60 28C84 34 90 66 86 100Q80 136 60 138Q40 136 34 100C30 66 36 34 60 28Z', f) + L('M60 50V122', d, 5, 'opacity=".5"') + P('M60 4Q80 10 78 32Q72 46 60 46T42 32Q40 10 60 4Z', f) + P('M44 26Q34 18 38 10Q48 12 52 20ZM76 26Q86 18 82 10Q72 12 68 20Z', d) + C(47, 20, 3, '#17110D') + C(73, 20, 3, '#17110D') + '</g></svg>')

def twig(i):
    q = random.Random(i * 7 + 1); y = 60; out = L(f'M400 {y + 22}Q250 {y + 26} 70 {y - 16}', '#4B3624', 13) + L(f'M400 {y + 18}Q250 {y + 20} 80 {y - 18}', '#7D6045', 4) + L(f'M230 {y + 16}Q190 {y + 48} 150 {y + 56}', '#4B3624', 6)
    for x, yy in ((60, y - 18), (110, y - 6), (150, y + 58), (190, y + 4), (270, y + 14), (320, y + 12)): out += leaf(x + q.uniform(-8, 8), yy, q.uniform(.7, 1.1), q.uniform(-170, 40), q.choice(GREENS)) + leaf(x + q.uniform(-14, 14), yy + 4, q.uniform(.6, 1), q.uniform(100, 230), q.choice(GREENS))
    return f'<svg class="twig" viewBox="0 0 400 160" aria-hidden="true">{out}' + (G('', acorn(210, y + 40, 1.1, 6), c='sway9') if i % 2 else '') + '</svg>'

def flare():
    """Where the trunk runs out into roots. 200 wide at the top, exactly the trunk's own width (x 320 to 520), whatever that is on the page."""
    q = random.Random(14); out = ''
    for i in range(34):
        k = q.random(); x0 = 326 + 190 * k; y0 = q.uniform(-10, 250); x1 = 40 + 480 * k ** .8 + 20; y1 = q.uniform(y0 + 130, 600); t = lambda y: max(0, (y - 40) / 540) ** 2.3; at = lambda y: x0 + (x1 - x0) * t(y)
        out += L('M' + 'L'.join(f'{at(y):.0f} {y:.0f}' for y in [y0 + (y1 - y0) * n / 9 for n in range(10)]), q.choice(['#3F2D1E', '#7D6045', '#8E7152', '#4B3624']), f'{q.uniform(4, 9):.1f}', 'opacity=".8"')
    edge = lambda d: ' '.join(f'{320 + d + (30 + d * .5 - 320 - d) * max(0, (y - 40) / 540) ** 2.3:.0f} {y}' for y in range(0, 601, 30))
    return ('<svg class="flare9" viewBox="0 0 520 600" aria-hidden="true"><defs><linearGradient id="fl9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".3" stop-color="#FFF"/></linearGradient><mask id="fm9"><rect width="520" height="600" fill="url(#fl9)"/></mask><clipPath id="fc9"><path d="M' + edge(0) + 'H520V0Z"/></clipPath></defs>'
            + '<g clip-path="url(#fc9)"><path d="M' + edge(0) + 'H320V0Z" fill="#5F4630"/><g mask="url(#fm9)"><rect width="520" height="600" fill="#5F4630"/>' + out + '</g><path d="M' + edge(0) + 'L' + ' '.join(reversed([f'{a} {b}' for a, b in zip(*[iter(edge(46).split())] * 2)])) + 'Z" fill="#2E2014" opacity=".35" mask="url(#fm9)"/></g></svg>')

def foot():
    q = random.Random(6); grass = ''.join(L(f'M{x} 530q{q.randint(-6, 6)} -{q.randint(16, 30)} {q.randint(-12, 12)} -{q.randint(34, 72)}', q.choice(['#5B7A34', '#7C9A45', '#93AB54', '#6B8238']), 4) for x in range(-20, 1640, 6))
    nuts = ''.join(acorn(q.randint(60, 1560), q.randint(560, 660), q.uniform(.9, 1.5), q.randint(-100, 100)) + (leaf(q.randint(40, 1560), q.randint(560, 680), 1, q.randint(0, 360), q.choice(['#B98B35', '#8E6A2E', '#A89A3E']))) for _ in range(17))
    seed = G('translate(770 600)', acorn(0, 0, 2, 86), '<g class="grow9">' + L('M22 2Q30 -40 24 -92', '#7C9A45', 6) + leaf(24, -88, .9, -38, '#8FB04E') + leaf(24, -90, .95, 34, '#7C9A45') + leaf(25, -60, .6, 72, '#9DBB5C') + '</g>' + L('M20 6Q34 30 26 54', '#EAD9B8', 4))
    return f'<svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M-20 520Q500 490 1000 512T1620 505V720H-20Z" fill="#6B8238"/>{grass}{nuts}{seed}</svg>'

def cover():
    return ('<svg viewBox="560 120 660 880" preserveAspectRatio="xMidYMid slice">' + ground() + person() + trunk() + ''.join(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" transform="rotate({t} {x} {y})" fill="#FFF6DC" stroke="#33401A" stroke-width="{s * .07:.1f}" paint-order="stroke" class="c9">{c}</text>' for c, x, y, s, t in (('松', 670, 440, 170, -7), ('鼠', 830, 420, 140, 5), ('不', 960, 400, 112, -4), ('会', 1010, 510, 86, 6), ('恐', 940, 560, 66, -5), ('高', 884, 536, 48, 6), ('吗', 852, 500, 34, -6)))
            + L('M1240 900Q1040 872 860 890', '#3F2D1E', 40) + L('M1240 892Q1040 862 866 884', '#6E5238', 20) + cluster(1170, 940, 14, 60, 1.5, 21) + G('translate(800 700) scale(1.2)', squirrel()) + acorn(836, 842, 1.3, 16) + '</svg>')
