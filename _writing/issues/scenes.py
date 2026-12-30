"""Wide moving scenes (360 x 190) for posts that already hold a picture in words. Movement classes are in assets/issues/base.css."""
import math, random
from draw import *

def A(k, *a, d=4, w=0, s=''): return f'<g class="v-{k}" style="--d:{d}s;--w:{w}s;{s}">{"".join(a)}</g>'
def M(x, y, *a, d=8, w=0, fx=0, fy=0, k='mv'): return A(k, *a, d=d, w=w, s=f'--x:{x}px;--y:{y}px;--fx:{fx}px;--fy:{fy}px')
def bob(x, y, *a, d=3, w=0): return M(x, y, *a, d=d, w=w, k='bob')
def rock(q, x, y, *a, d=2, w=0): return A('rock', *a, d=d, w=w, s=f'--q:{q}deg;transform-origin:{x}px {y}px')
def spin(x, y, *a, d=20, w=0): return A('spin', *a, d=d, w=w, s=f'transform-origin:{x}px {y}px')
def along(path, *a, d=12, w=0, k='along'): return A(k, *a, d=d, w=w, s=f"offset-path:path('{path}')")
def bg(f): return r(0, 0, 360, 190, f)
def stars(n, seed, h=110, f='#fff'):
    q = random.Random(seed)
    return ''.join((A('tw', s_, d=q.uniform(1.5, 4), w=-q.uniform(0, 4)) if i % 3 == 0 else s_) for i in range(n) for s_ in [c(round(q.uniform(4, 356)), round(q.uniform(4, h)), round(q.uniform(.6, 1.7), 1), f)])
def snow(n, seed, f='#fff'):
    q = random.Random(seed)
    return ''.join(M(q.uniform(-20, 20), 200, c(round(q.uniform(0, 360)), 0, round(q.uniform(1, 2.6), 1), f), d=q.uniform(7, 14), w=-q.uniform(0, 14), fy=-8) for _ in range(n))
def cloud(x, y, s, f='#fff'): return g(f'translate({x} {y}) scale({s})', e(0, 0, 40, 11, f), c(-14, -8, 13, f), c(6, -13, 17, f), c(24, -5, 10, f))

def rent():
    # a smooth tear in the night sky; five coloured stones never quite fill it
    q = random.Random(12); tear = 'M150 -4Q132 34 162 58Q128 88 166 116Q188 126 202 98Q238 72 208 46Q230 18 214 -4Z'
    stones = [(178, 22, 13, '#C9503F', -150, 130), (184, 46, 12, '#4F8F6B', 140, 110), (170, 70, 12, '#E9B44C', -120, 90), (190, 76, 12, '#5B7FB5', 120, 70), (179, 98, 12, '#F0E9DA', 10, 80)]
    st = ''.join(A('mend', g(f'translate({x} {y}) rotate({q.randint(-40, 40)}) scale({a / 12})', p('M-13 2L-9 -9L2 -11L12 -5L11 6L1 11L-9 9Z', f), p('M-13 2L-9 -9L2 -11L-1 -1Z', '#ffffff55'), p('M11 6L1 11L-9 9L-1 -1Z', '#00000026')), d=9, w=-i * .28, s=f'--x:{X}px;--y:{Y}px;--q:{q.randint(-160, 160)}deg') for i, (x, y, a, f, X, Y) in enumerate(stones))
    rain = ''.join(M(q.uniform(-4, 4), 120, l(f'M{q.uniform(168, 198):.0f} 84v{q.randint(7, 14)}', '#BFD8E6', 1.6), d=q.uniform(1.6, 3), w=-q.uniform(0, 3)) for _ in range(20))
    hills = p('M0 190V160Q60 128 120 156Q170 136 230 160Q300 130 360 158V190Z', '#141B2E')
    me = g('translate(182 160)', p('M-8 0L-6 -20Q0 -26 7 -20L9 0Z', '#A9BF94'), c(0, -29, 7, '#EBC3A2'), p('M-8 -28Q-8 -39 1 -38Q9 -37 8 -28L10 -10L4 -12Q6 -26 0 -32L-5 -28L-6 -10L-11 -11Z', '#1D181A'), bob(0, -4, l('M5 -18L16 -34', '#EBC3A2', 4), e(18, -38, 7, 5, '#C98AB0', -14), d=1.8))
    return bg('#27335A') + stars(46, 7, 130) + p(tear, '#E8F0F4') + p('M158 0Q142 34 170 58Q138 88 170 109Q186 114 195 94Q226 70 200 46Q220 18 206 0Z', '#FFFFFF') + rain + st + hills + me
def jotted():
    q = random.Random(5); cols = ('#F6DE6E', '#F3B7B0', '#BFD9C4', '#F7F2E4')
    slip = lambda i, x, y, t, s_=1: g(f'translate({x} {y}) rotate({t}) scale({s_})', r(-15, -13, 30, 26, cols[i % 4], 1), l(('M-9 -5h18M-9 1h13M-9 7h16', 'M-9 -2l4 4l8 -9M-9 8h17', 'M-8 -6h16M-8 0h16M-8 6h7')[i % 3], '#6B5A2A', 1.6))
    fall = ''.join(M(x + q.randint(-26, 26), 210, rock(16, 0, 0, slip(i, 0, 0, q.randint(-20, 20)), d=1.6, w=-i * .3), d=8 + i % 4, w=-i * 1.3, fx=x, fy=-24) for i, x in enumerate((40, 92, 140, 268, 308, 336, 20)))
    big, small = ((60, 150, -8), (300, 146, 9), (96, 174, 5), (262, 176, -6), (24, 176, 10), (338, 178, -12)), ((150, 178, 3), (210, 180, -5))
    me = p('M136 190Q136 118 180 116Q224 118 224 190Z', '#A9BF94') + r(170, 100, 20, 22, '#EBC3A2', 6) + e(180, 82, 24, 27, '#EBC3A2') + p('M150 92Q146 48 182 48Q216 50 210 92L216 142L204 146Q206 100 196 70Q176 74 164 70Q156 92 158 146L144 142Z', '#1D181A') + A('blink', c(171, 84, 2.2, '#2A1F1A'), c(189, 84, 2.2, '#2A1F1A'), d=4, s='transform-origin:180px 84px') + l('M176 96q4 2 8 0', '#A8604E', 2) + slip(0, 181, 62, -6, .72) + slip(1, 160, 132, 8, .7) + slip(2, 201, 138, -10, .7)
    pen = g('translate(207 78) rotate(-58)', r(-14, -2.5, 34, 5, '#C5483A', 1), p('M20 -2.5L27 0L20 2.5Z', '#F0E0C4'))
    return bg('#EADFC9') + r(0, 164, 360, 26, '#A9713F') + fall + me + pen + ''.join(slip(i, *v) for i, v in enumerate(big + small)) + g('translate(286 128)', rock(4, 0, 0, r(-22, -30, 44, 56, '#2F5E6B', 3), r(-17, -30, 3, 56, '#234A55'), l('M22 -26L30 24', '#E9B44C', 4), d=2.4))
def judging():
    # half past one: a judge on the kerb
    card = lambda x, y, n, w, f: g(f'translate({x} {y})', A('peek', r(-17, -46, 34, 30, f, 3), f'<text x="0" y="-24" text-anchor="middle" font-size="19" font-weight="800" fill="#1D2233">{n}</text>', l('M0 -16V2', '#C9A24A', 4), d=6, w=-w))
    def man(x, h, f, suit): return g(f'translate({x} 0)', p(f'M-17 160Q-20 {118 - h} -10 {110 - h}H10Q20 {118 - h} 17 160Z', suit), r(-4, 98 - h, 8, 14, '#E3B592'), e(0, 90 - h, 11, 13, '#E3B592'), c(-4, 90 - h, 1.4, '#2A1F1A'), c(4, 90 - h, 1.4, '#2A1F1A'), l(f'M-3 {96.5 - h}q3 2 6 0', '#A8604E', 1.6), f, p(f'M-6 {111 - h}L0 {126 - h}L6 {111 - h}Z', '#F4F1EA'))
    hair = lambda y, k, f='#231C1E': (p(f'M-13 {y}Q-14 {y - 18} 2 {y - 18}Q15 {y - 16} 12 {y}Q6 {y - 8} -13 {y}Z', f), p(f'M-12 {y + 4}Q-16 {y - 20} 4 {y - 19}Q18 {y - 14} 12 {y + 8}L9 {y - 4}Q-4 {y - 2} -8 {y - 8}Z', f), ''.join(c(a, y - b, 6, f) for a, b in ((-9, 5), (-3, 11), (5, 11), (10, 5))))[k]
    line = M(-520, 0, man(0, 6, hair(80, 0), '#3E4C6A'), man(74, 20, hair(66, 1, '#6B4327'), '#7A2F3B'), man(148, 0, hair(86, 2), '#5C6B4E'), man(222, 14, hair(72, 0, '#C9A24A'), '#26272C'), man(296, 8, hair(78, 2, '#6B4327'), '#8A6A44'), d=17, fx=390)
    lamp = l('M330 160V30Q330 18 316 18H306', '#11131C', 5) + p('M296 18H320L324 28H292Z', '#11131C') + A('glow', p('M296 28H320L352 160H254Z', '#F9DE9A'), d=3, s='--o:.32')
    me = g('translate(52 160)', p('M-18 0Q-20 -34 0 -36Q22 -34 20 0Z', '#A9BF94'), r(-5, -44, 10, 10, '#EBC3A2'), e(0, -56, 15, 17, '#EBC3A2'), p('M-18 -52Q-20 -78 2 -77Q20 -75 17 -52L20 -24L12 -22Q14 -50 8 -64Q-6 -62 -10 -56L-12 -20L-22 -24Z', '#1D181A'), l('M3 -58h5M11 -58h2', '#2A1F1A', 2.4), l('M5 -47q4 -1 6 -3', '#A8604E', 2), l('M-6 -4H26V14', '#56688A', 13), r(16, 12, 20, 8, '#F3EFE4', 4), l('M14 -26Q26 -20 32 -26', '#A9BF94', 9), g('translate(38 -30) rotate(12)', r(-6, -12, 13, 22, '#11131C', 2), A('glow', r(-4, -10, 9, 18, '#BFE0EA', 1), d=1.4, s='--o:1')))
    return bg('#232A44') + stars(26, 3, 60) + r(0, 160, 360, 30, '#3A4058') + r(0, 158, 360, 5, '#565E7A') + line + lamp + me + card(94, 116, '9.5', 0, '#F6F1E2') + card(94, 116, '6', 2, '#F3B7B0') + card(94, 116, '10', 4, '#F6DE6E')
def noforks():
    q = random.Random(4)
    noodles = ''.join(l(f'M{x} 128q8 -12 16 0t16 0t16 0', '#F2D08A', 5) for x in (132, 146, 160, 172)) + l('M140 122q10 -9 20 0t20 0t20 0', '#E3B25C', 4)
    bowl = p('M118 126H242L226 172H134Z', '#F6F1E6') + e(180, 126, 62, 13, '#E9DDC6') + e(180, 126, 54, 9, '#B0532E') + noodles + e(206, 122, 9, 5, '#6E8F4E', -18) + e(152, 123, 8, 5, '#C5483A', 12) + '<text x="180" y="156" text-anchor="middle" font-size="9" font-weight="700" fill="#5E7E54" letter-spacing="1">SAVE THE PLANET</text>' + steam(172, 112)
    pencil = g('translate(262 70)', r(-34, -4, 60, 9, '#E9B44C', 1), p('M26 -4L38 .5L26 5Z', '#F0E0C4'), p('M34 -1L38 .5L34 2Z', '#2A1F1A'), r(-40, -4, 7, 9, '#E9A08C', 2))
    badge = g('translate(262 70)', r(-24, -17, 48, 34, '#F7F7F2', 3), r(-24, -17, 48, 10, '#2F5E6B', 3), l('M-14 3H14M-14 9H6', '#8E979A', 2.4))
    lens = g('translate(262 70) rotate(-24)', *(r(-46, y, 84, 5, '#B9835A', 2) for y in (-5, 4)))
    tries = ''.join(A('peek', M(-46, 40, x, d=1.4, k='bob'), d=9, w=-w) for x, w in ((pencil, 0), (badge, 3), (lens, 6)))
    rainy = ''.join(M(-10, 100, l(f'M{x} 6l-2 9', '#C6D8E0', 1.4), d=q.uniform(.9, 1.6), w=-q.uniform(0, 2)) for x in range(20, 112, 7))
    window = r(14, 12, 100, 92, '#8FA7B5') + p('M14 104V84L30 74L42 82L58 62L78 80L96 70L114 84V104Z', '#5F7C86') + l('M56 104V44', '#3E5964', 3) + e(56, 42, 13, 3.6, '#3E5964') + p('M48 39Q56 32 64 39Z', '#3E5964') + l('M56 34V20', '#3E5964', 1.6) + rainy + '<rect x="14" y="12" width="100" height="92" fill="none" stroke="#F6F0E2" stroke-width="7"/>' + l('M64 12V104', '#F6F0E2', 4)
    return bg('#D9CDB6') + window + r(0, 164, 360, 26, '#8E5F38') + g('translate(66 166)', p('M-26 0L-24 -42H22L26 0Z', '#A8764A'), l('M-10 -42q0 -13 10 -13t9 13', '#7E5432', 3), p('M-8 -22q8 -12 18 -2q-8 12 -18 2Z', '#5E7E54')) + bowl + tries
def hotlatte():
    # ordered iced: the cubes arrive, and do not stay
    ice = lambda t: g(f'rotate({t})', r(-10, -10, 20, 20, '#E3F3F8', 4), r(-6, -7, 7, 12, '#ffffffbb', 3))
    fall = ''.join(M(0, 72, A('swapa', ice(t), d=4.5, w=-i * 1.5), d=4.5, w=-i * 1.5, k='shed') for i, t in enumerate((12, -18, 30)))
    cup = p('M138 92H222L212 172H148Z', '#F6F1E6') + p('M141 112H219L216 142H144Z', '#7E5432') + e(180, 92, 42, 9, '#FBF8F0') + e(180, 92, 36, 6.5, '#C99A66') + e(180, 92, 16, 3, '#F4E6CC') + '<text x="180" y="131" text-anchor="middle" font-size="13" font-weight="800" fill="#F6F1E6">ICED</text>'
    st = ''.join(M(x, -84, e(150 + i * 15, 82, 9 + i % 3 * 3, 8, '#ffffff'), d=3.4, w=-i * .8, k='rise') for i, x in enumerate((-20, 8, -6, 18, 10)))
    gull = g('translate(292 148)', rock(5, 0, 14, p('M-26 6Q-10 -14 14 -6Q24 0 30 10Q8 18 -10 14Z', '#F7F7F2'), p('M-4 0Q16 -6 34 10Q12 14 -4 8Z', '#9AA8B2'), c(-20, -10, 9, '#F7F7F2'), c(-22, -12, 1.7, '#1D181A'), p('M-28 -10L-42 -6L-28 -4Z', '#F2B33D'), d=1.7), l('M-2 14V26M6 14V26', '#F2B33D', 2.4))
    shiver_ = g('translate(66 176)', l('M0 0V-128', '#7E8E96', 5), p('M-28 -128H28L24 -98H-24Z', '#2F5E6B'), '<text x="0" y="-108" text-anchor="middle" font-size="9.5" font-weight="800" fill="#F6F1E6">SEATTLE</text>')
    return bg('#B9CBD3') + p('M0 142Q50 110 98 130Q160 100 214 126Q290 96 360 130V190H0Z', '#92ABB6') + shiver_ + r(0, 172, 360, 18, '#6B5A48') + gull + cup + st + g('translate(180 14)', fall) + ''.join(M(q_, 0, l(f'M{x} 84q5 -5 0 -10', '#D9576A', 2), d=1.2, k='bob') for x, q_ in ((126, 2), (234, 2)))
def ajar():
    # push the door, see the light, back into the shell
    shell = lambda: p('M-34 18Q-38 -30 4 -34Q44 -32 42 8Q40 20 26 20Z', '#26232E') + l('M30 12Q34 -20 4 -22Q-20 -20 -16 2Q-10 16 4 10Q14 2 6 -6Q-2 -8 -4 0', '#4A4557', 4) + l('M-24 -10Q-16 -24 2 -28', '#6B647C', 2.4)
    head = p('M-26 20Q-60 22 -70 12Q-74 -2 -60 -6Q-46 -4 -30 6Z', '#D8B79C') + l('M-62 -4L-70 -22M-55 -5L-56 -24', '#D8B79C', 4) + c(-70, -23, 3, '#1D181A') + c(-56, -25, 3, '#1D181A')
    light = A('glow', p('M62 26L86 20V166L62 158Z', '#FFF3C9'), p('M62 158L86 166L300 190H40Z', '#FFE9A8'), d=4, s='--o:.85')
    dust = ''.join(A('tw', c(random.Random(i).randint(70, 200), random.Random(i + 50).randint(120, 184), 1.3, '#FFF3C9'), d=2 + i % 3, w=-i * .4) for i in range(16))
    bottle = lambda x, h, f: g(f'translate({x} 172)', p(f'M-8 0V-{h}Q-8 -{h + 6} -3 -{h + 9}V-{h + 20}H3V-{h + 9}Q8 -{h + 6} 8 -{h}V0Z', f), r(-8, -h + 6, 16, 14, '#D9CDB6'))
    creep = M(-46, 0, M(26, 0, head, d=9, k='push'), shell(), d=9, k='push')
    return bg('#16141C') + r(0, 166, 360, 24, '#201D28') + r(18, 22, 46, 140, '#2B2733') + light + g('translate(0 0)', p('M86 20L150 8V184L86 166Z', '#35303F'), c(98, 100, 4, '#C9A24A')) + dust + bottle(300, 38, '#2F5E4B') + bottle(324, 30, '#6B3E2E') + bottle(342, 44, '#3E4C6A') + g('translate(236 152)', creep)
def paperboat():
    # write it on paper and let the river take it
    boat = lambda t: p('M-26 0H26L15 14H-15Z', '#FBF7EA') + p('M0 -24L-17 0H17Z', '#FFFFFF') + p('M0 -24L17 0H6Z', '#DDD5C2') + l(t, '#8E8A7C', 1.6)
    trip = 'M96 138Q170 124 214 140T392 126'
    boats = ''.join(along(trip, rock(7, 0, 8, boat(t), d=1.6, w=-i), d=15, w=-i * 5) for i, t in enumerate(('M-12 5h14M-10 9h18', 'M-14 5l8 4l8 -4l8 4', 'M-10 5h20M-8 9h9')))
    q = random.Random(8); waves = ''.join(M(60, 0, l(f'M{x} {y}q9 -6 18 0t18 0', '#E3F0F2', 2), d=4 + y % 3, w=-q.uniform(0, 4), k='bob') for x, y in ((130, 158), (210, 170), (280, 154), (190, 148), (316, 174), (100, 178)))
    pen_ = lambda s_, scarf, *x: g(f'scale({s_})', e(0, -26, 22, 29, '#2C3444'), e(2, -22, 15, 23, '#F7F5EE'), c(0, -56, 17, '#2C3444'), e(5, -53, 11, 11, '#F7F5EE'), c(2, -57, 2.2, '#1D181A'), c(11, -57, 2.2, '#1D181A'), p('M5 -53L18 -49L6 -47Z', '#F0A93C'), l('M-10 1h9M4 1h9', '#F0A93C', 5), scarf, *x)
    kid = g('translate(66 142)', pen_(.8, l('M-14 -40Q2 -34 16 -41', '#D9576A', 7) + l('M-8 -38V-22', '#D9576A', 6), M(0, 9, e(11, -44, 2.6, 4.4, '#A9DCE6'), d=1.6, k='bob'), rock(12, 15, -34, p('M14 -36Q32 -32 34 -20Q22 -20 14 -26Z', '#2C3444'), d=1.4)))
    mum = g('translate(26 144)', pen_(1.25, '', rock(7, 14, -36, p('M14 -38Q34 -34 40 -20Q26 -18 14 -26Z', '#2C3444'), d=2.2)))
    return bg('#F3D9BC') + c(292, 42, 20, '#F7B66E') + p('M0 112Q70 84 150 106Q240 82 360 108V190H0Z', '#B9C7A2') + p('M84 190Q92 134 190 128Q290 124 360 112V190Z', '#7FB2C0') + waves + p('M0 190V132Q60 126 98 146Q104 170 92 190Z', '#EDE3CC') + boats + mum + kid + g('translate(112 178) rotate(-8)', r(-12, -8, 24, 16, '#FBF7EA', 1), l('M-7 -3h14M-7 2h9', '#8E8A7C', 1.6))
def nolanding():
    land = lambda x: g(f'translate({x} 0)', p('M0 190V150Q40 118 80 140Q120 96 170 136Q220 112 260 142Q310 120 360 150V190Z', '#5C7480'), p('M0 190V168Q60 146 120 166Q190 140 250 168Q310 152 360 168V190Z', '#3E5560'), l('M96 160V140M96 146l-9 -7M96 150l9 -8M288 164V148M288 153l8 -6', '#2A3B44', 2.4))
    wing = lambda f, w: rock(24, 0, 0, p('M-6 0Q-20 -44 -62 -52Q-44 -36 -48 -28Q-34 -28 -36 -18Q-22 -18 -22 -8Q-10 -6 8 4Z', f), d=.8, w=w)
    bird = bob(0, -12, g('translate(186 84)', g('scale(-1 1) translate(-6 0)', wing('#C8BFB0', 0)), p('M-34 8L-58 2L-52 12L-60 18L-32 14Q0 24 26 6L40 2L28 -6Q18 -14 8 -4Q-12 -4 -34 8Z', '#F4EFE4'), c(26, -3, 1.8, '#1D181A'), p('M34 -3L46 2L33 4Z', '#E9A13C'), wing('#E3DBCC', 0)), d=2.2)
    return bg('#E9B99A') + r(0, 0, 360, 60, '#D9A08C') + c(290, 66, 18, '#FBE3B8') + M(80, 0, cloud(110, 40, .7, '#F6D9C2'), d=9, k='bob') + M(-360, 0, land(0), land(360), d=11) + bird
def bothcross():
    puff = lambda x, y, s_, w: M(s_ * 26, -26, c(x, y, 7, '#FFFFFF'), c(x + s_ * 7, y - 4, 5, '#FFFFFF'), d=1.6, w=-w, k='rise')
    earth = g('translate(122 98)', A('shiver', c(0, 0, 52, '#4E8FB5'), p('M-40 -30Q-20 -52 4 -44Q10 -30 -8 -22Q-14 -6 -30 -4Q-46 -10 -40 -30Z', '#7FA65E'), p('M14 -8Q36 -20 48 -4Q46 18 26 34Q12 26 16 12Q6 2 14 -8Z', '#7FA65E'), p('M-26 18Q-12 12 -8 26Q-14 42 -24 42Q-36 30 -26 18Z', '#7FA65E'), l('M-34 -12L-18 -5M12 -12L-2 -5', '#16262C', 4), c(-22, 1, 4, '#16262C'), c(4, 1, 4, '#16262C'), l('M-18 22Q-9 14 0 22', '#16262C', 4), p('M34 -36Q46 -22 48 -6Q52 -30 40 -40Z', '#E5533A'), d=.16), l('M-20 50L-22 74M16 50L20 74', '#16262C', 5), l('M-46 14Q-22 30 6 14', '#3E7596', 9))
    me = g('translate(238 98)', A('shiver', p('M-32 78Q-32 24 0 22Q32 24 32 78Z', '#A9BF94'), r(-8, 10, 16, 18, '#EBC3A2'), e(0, -8, 25, 27, '#EBC3A2'), p('M-30 6Q-36 -42 0 -42Q36 -42 30 6L34 44L23 46Q26 10 18 -16Q0 -14 -14 -20Q-24 -8 -22 46L-34 42Z', '#1D181A'), l('M-14 -14L-3 -8M16 -14L6 -8', '#1D181A', 3.4), c(-7, -3, 2.6, '#1D181A'), c(10, -3, 2.6, '#1D181A'), l('M-4 11Q2 6 8 11', '#A8604E', 3), l('M-26 46Q0 62 26 46', '#8FA67B', 9), d=.18))
    return bg('#F2D9A8') + ''.join(l(f'M180 98L{180 + 260 * math.cos(i * math.pi / 9):.0f} {98 + 260 * math.sin(i * math.pi / 9):.0f}', '#EBCB8E', 9) for i in range(18)) + earth + me + puff(66, 54, -1, 0) + puff(176, 50, 1, .8) + puff(204, 48, -1, .4) + puff(276, 46, 1, 1.2)
def fouram():
    shop = lambda x, t, f, w=78: g(f'translate({x} 0)', r(0, 44, w, 116, '#4A4258'), r(4, 78, w - 8, 82, '#6B637A'), ''.join(l(f'M6 {y}H{w - 6}', '#5A5268', 2) for y in range(86, 158, 9)), r(2, 48, w - 4, 26, f, 2), f'<text x="{w / 2}" y="67" text-anchor="middle" font-size="16" font-weight="800" fill="#F6E9C6">{t}</text>', g(f'translate({w / 2} 112) rotate(-4)', r(-19, -11, 38, 22, '#F6F1E2', 2), f'<text y="5" text-anchor="middle" font-size="12" font-weight="700" fill="#8E2A1C">打烊</text>'))
    street = ''.join(shop(i * 84, t, f) for i, (t, f) in enumerate((('足浴', '#7A2F3B'), ('按摩', '#2F5E6B'), ('采耳', '#5E4A7A'), ('足道', '#8A5A24'), ('推拿', '#3E6A4E'), ('足疗', '#7A2F3B'), ('养生', '#2F5E6B'), ('SPA', '#5E4A7A'))))
    car = g('translate(150 156)', bob(0, -1.6, p('M-46 0Q-50 -18 -36 -20L-20 -38H20L36 -20Q50 -18 48 0Z', '#4FA37A'), p('M-15 -34H-1V-20H-29ZM4 -34H18L29 -20H4Z', '#22283C'), r(-10, -46, 20, 8, '#F6DE6E', 2), c(14, -26, 5.5, '#EBC3A2'), p('M7 -24Q7 -35 14 -34Q22 -33 21 -24Q18 -30 13 -30Q9 -29 7 -24Z', '#1D181A'), p('M46 -13L120 -22V8L46 -4Z', '#F9E7A066'), d=.4), c(-26, 1, 8, '#17181B'), c(26, 1, 8, '#17181B'), c(-26, 1, 3, '#8E9399'), c(26, 1, 3, '#8E9399'))
    clock = g('translate(326 26)', c(0, 0, 17, '#F6F1E2'), l('M0 0L6 10M0 0V-12', '#1D2233', 3))
    return bg('#1E2238') + stars(18, 6, 40) + M(-672, 0, street, g('translate(672 0)', street), d=22) + r(0, 160, 360, 30, '#343850') + M(-90, 0, *(r(x, 173, 40, 3, '#8E92A8') for x in range(0, 460, 90)), d=1.6) + car + clock
def huddle():
    def girl(x, y, hair, dress, t, k, w): return g(f'translate({x} {y})', rock(3, 0, 70, p('M-20 76Q-24 20 0 18Q24 20 20 76Z', dress), r(-5, 6, 10, 16, '#EBC3A2'), g(f'rotate({t})', e(0, -6, 16, 18, '#EBC3A2'), (p('M-19 6Q-24 -30 0 -30Q24 -30 19 6L22 30L13 30Q16 0 8 -14Q-6 -10 -12 -16L-13 30L-22 28Z', hair) if k == 0 else p('M-18 2Q-22 -28 0 -28Q22 -28 18 2Q14 -14 4 -16Q-8 -12 -18 2Z', hair) + c(-16, -24, 8, hair) + c(16, -24, 8, hair) if k == 1 else p('M-19 6Q-22 -28 0 -28Q22 -28 19 6L12 6Q14 -8 6 -14Q-8 -10 -12 6Z', hair)), l('M-9 -5q3 3 6 0M4 -5q3 3 6 0', '#2A1F1A', 2), l('M-2 5q3 2 6 0', '#A8604E', 1.8)), d=2.4, w=-w))
    arms = l('M96 128Q134 146 168 128', '#8A6FB0', 13) + l('M264 128Q226 148 196 130', '#4F8A7E', 13) + l('M128 144Q176 168 226 144', '#C9705E', 12)
    drop = lambda x, w: M(0, 26, e(x, 92, 2.6, 4.4, '#7FB8D6'), d=1.9, w=-w, k='shed')
    return bg('#F6E3CF') + e(180, 186, 160, 18, '#E5C6A6') + girl(100, 98, '#3A2822', '#8A6FB0', 12, 1, .3) + girl(262, 96, '#6B4327', '#4F8A7E', -12, 2, .9) + girl(182, 84, '#1D181A', '#E9B44C', -5, 0, .5) + girl(140, 112, '#5B3320', '#C9705E', 9, 2, 1.2) + girl(226, 114, '#231C1E', '#5B7FB5', -9, 1, 0) + arms + drop(176, 0) + drop(190, 1)
def jab():
    arm = rock(4, 176, 120, p('M176 142Q168 104 196 92Q240 74 262 96Q270 116 252 126Q220 148 176 142Z', '#D9A27E'), p('M196 92Q222 66 246 86Q262 98 250 112Q222 122 196 92Z', '#E3B592'), p('M246 106L262 40Q274 32 284 42L276 116Q262 130 246 106Z', '#D9A27E'), p('M256 44Q250 22 268 18Q290 18 288 38Q282 54 262 50Z', '#E3B592'), l('M264 22v12M272 21v12M280 24v10', '#B97F5E', 2.4), g('translate(222 98) rotate(-14)', r(-15, -6, 30, 12, '#F6E3C4', 6), r(-5, -5, 10, 10, '#F9EFDB', 1), p('M0 3Q-6 -2 -2.6 -4Q0 -4 0 -1.6Q0 -4 2.6 -4Q6 -2 0 3Z', '#D9576A')), d=1.6)
    man = p('M84 190Q80 126 118 116H168Q200 126 196 190Z', '#F6F4EE') + p('M96 122Q74 140 78 190H98Z', '#D9A27E') + r(130, 92, 24, 30, '#D9A27E', 6) + e(142, 72, 25, 30, '#E3B592') + p('M116 66Q114 38 144 38Q172 38 168 66Q162 52 142 54Q122 52 116 66Z', '#231C1E') + l('M127 66l10 2M150 68l9 -3', '#231C1E', 3.4) + A('blink', c(133, 74, 2.6, '#231C1E'), c(154, 73, 2.6, '#231C1E'), d=3, s='transform-origin:143px 74px') + l('M134 88Q144 95 154 86', '#A8604E', 3)
    spark = ''.join(A('tw', p(f'M{x} {y - 9}L{x + 2} {y - 2}L{x + 9} {y}L{x + 2} {y + 2}L{x} {y + 9}L{x - 2} {y + 2}L{x - 9} {y}L{x - 2} {y - 2}Z', '#FFFFFF'), d=1.2, w=-w) for x, y, w in ((206, 60, 0), (304, 66, .5), (300, 24, .9)))
    poster = g('translate(326 118)', r(-22, -30, 44, 58, '#F6F1E2', 2), '<text y="-10" text-anchor="middle" font-size="15" font-weight="900" fill="#2F6FB0">HPV</text>', l('M-12 2H12M-12 10H12M-12 18H4', '#8E979A', 2.4))
    return bg('#8FC1C9') + r(0, 168, 360, 22, '#6FA3AC') + poster + man + arm + spark
def ninetails():
    tail = lambda i, t, prop: rock(5, 180, 128, g(f'translate(180 128) rotate({t})', p('M-9 0Q-22 -46 -2 -92Q22 -52 9 0Z', '#E58A3C'), p('M-12 -66Q-8 -80 -2 -92Q8 -78 11 -64Q0 -56 -12 -66Z', '#FFF6E6'), g(f'translate(-2 -100) rotate({-t})', prop)), d=1.5 + i % 3 * .3, w=-i * .3)
    paper = r(-9, -12, 18, 22, '#FBF8F0', 1) + l('M-5 -6h10M-5 -1h10M-5 4h6', '#8E979A', 1.6); lap = r(-13, -13, 26, 17, '#2B3550', 2) + l('M-8 -7l4 3l-4 3M0 -1h6', '#7FD6BE', 1.8) + r(-16, 4, 32, 4, '#B9BFC4', 1); heart = p('M0 9Q-14 -2 -7 -8Q-1 -10 0 -4Q1 -10 7 -8Q14 -2 0 9Z', '#D9576A'); cap_ = p('M-16 -3L0 -10L16 -3L0 4Z', '#1D2233') + l('M12 -3V8', '#E9B44C', 2.4)
    props = (paper, lap, heart, paper, cap_, lap, heart, lap, paper); tails = ''.join(tail(i, -84 + i * 21, props[i]) for i in (0, 8, 1, 7, 2, 6, 3, 5, 4))
    fox_ = p('M136 190Q138 128 180 126Q222 128 224 190Z', '#E58A3C') + p('M160 190Q160 146 180 144Q200 146 200 190Z', '#FFF6E6') + p('M146 98L142 58L166 78H194L218 58L214 98Q212 122 180 132Q148 122 146 98Z', '#EE9A48') + p('M150 104Q166 98 180 122Q194 98 210 104Q204 124 180 132Q156 124 150 104Z', '#FFF6E6') + ''.join(c(x, 98, 11, '#FFFFFF') + f'<circle cx="{x}" cy="98" r="11" fill="none" stroke="#2A1F1A" stroke-width="2.6"/>' for x in (165, 195)) + l('M176 98H184', '#2A1F1A', 2.6) + A('blink', l('M160 99q5 -5 10 0M190 99q5 -5 10 0', '#2A1F1A', 2.6), d=3.4, s='transform-origin:180px 98px') + e(180, 119, 4, 3, '#2A1F1A') + p('M174 158H186L184 184L180 190L176 184Z', '#8E2A3C')
    return bg('#3E2A4A') + stars(14, 9, 90, '#F2C98A') + tails + fox_
def redpen():
    # three suitors, one red pen
    card = lambda x, y, w, a, b_, ok, d: g(f'translate({x} {y})', p(f'M0 0H{w}Q{w + 8} 0 {w + 8} 8V26Q{w + 8} 34 {w} 34H16L4 44L6 34H0Q-8 34 -8 26V8Q-8 0 0 0Z', '#FFFDF6'), f'<text x="{w / 2}" y="23" text-anchor="middle" font-size="17" font-weight="700" fill="#2A1F1A">{a}</text>', A('peek', b_, d=7, w=-d))
    x_ = lambda x: l(f'M{x - 9} 6L{x + 9} 28M{x + 9} 6L{x - 9} 28', '#D9342B', 4); fix = lambda x, t: f'<text x="{x}" y="-5" text-anchor="middle" font-size="16" font-weight="800" fill="#D9342B">{t}</text>'
    tick = l('M96 18l9 10l18 -24', '#2F9E62', 5)
    man = lambda x, f, hair, sad: g(f'translate({x} 190)', p('M-24 0Q-24 -40 0 -42Q24 -40 24 0Z', f), r(-6, -52, 12, 14, '#E3B592'), e(0, -66, 16, 18, '#E3B592'), p('M-18 -64Q-20 -88 2 -87Q21 -85 17 -64Q12 -76 0 -76Q-12 -76 -18 -64Z', hair), c(-6, -65, 1.9, '#2A1F1A'), c(6, -65, 1.9, '#2A1F1A'), l('M-5 -55q5 -5 10 0' if sad else 'M-5 -57q5 5 10 0', '#A8604E', 2.2))
    pen = M(14, 10, g('translate(334 34) rotate(28) scale(.8)', r(-7, -52, 14, 60, '#D9342B', 3), r(-7, -58, 14, 12, '#8E1F22', 3), p('M-6 8H6L0 22Z', '#F0E0C4'), c(0, 20, 2, '#8E1F22')), d=.5, k='bob')
    return bg('#C9D9C4') + r(0, 172, 360, 18, '#A9BFA2') + card(16, 34, 78, '跑的真快', x_(26) + fix(26, '得'), 0, 0) + card(128, 60, 78, '慢慢得吃', x_(56 - 5) + fix(51, '地'), 0, 2.3) + card(236, 58, 78, '我的猫', '', 1, 0) + g('translate(228 58)', A('peek', l('M80 16l8 9l15 -20', '#2F9E62', 5), d=7, w=-4.6)) + man(54, '#3E4C6A', '#231C1E', 1) + man(164, '#7A2F3B', '#6B4327', 1) + man(262, '#5C6B4E', '#231C1E', 0) + pen
def book():
    say = lambda x, y, s, f, t: g(f'translate({x} {y}) scale({s})', p('M-22 -14Q-22 -22 -14 -22H16Q24 -22 24 -14V2Q24 10 16 10H-4L-14 20L-12 10Q-22 10 -22 2Z', f), t)
    dots = ''.join(c(x, -6, 2.6, '#16262C') for x in (-9, 1, 11)); bang = l('M-3 -16V-4M-3 2V3M7 -16V-4M7 2V3', '#fff', 4); squig = l('M-13 -9q5 -6 9 0t9 0t9 0M-13 0q5 -6 9 0t9 0', '#16262C', 2.4)
    out = [(say(0, 0, 1, '#F4F6F2', squig)), say(0, 0, .8, '#C5483A', bang), say(0, 0, .7, '#F4F6F2', dots), say(0, 0, .9, '#E9D7A2', squig), say(0, 0, .6, '#C5483A', bang), say(0, 0, .75, '#F4F6F2', dots)]
    fly = ''.join(M(x, -190, g('translate(222 130)', b_), d=8, w=-i * 1.35, k='rise') for i, (b_, x) in enumerate(zip(out, (30, 95, -10, 70, 110, 45))))
    leafs = ''.join(l(f'M{x} {30 + (x - 170) * .05:.0f}V172', '#CFC6AE', 1.6) for x in range(174, 246, 5))
    return fly + p('M170 28L250 36V174H170Z', '#F0E8D2') + leafs + r(48, 22, 124, 156, '#7E1F24', 3) + r(48, 22, 12, 156, '#5E1418', 3) + '<rect x="72" y="36" width="88" height="128" fill="none" stroke="#E9C98B" stroke-width="2"/>' + '<g fill="#F3E3BC" text-anchor="middle" font-size="14" font-weight="700"><text x="116" y="74">被世界毁了</text><text x="116" y="98">也毁了世界的</text><text x="116" y="122">一代人</text></g>' + l('M30 180H290', K, 3)
def shards():
    leg = lambda f, s_, d, w, back: M(-460 if back else 460, 0, *(rock(9, x, -30, r(x - 9, -40, 18, 84, f), p(f'M{x - 11} 42H{x + 9}Q{x + (-24 if back else 24)} 46 {x + (-24 if back else 24)} 56H{x + (10 if back else -11)}Z', s_), d=.9, w=-w * k) for x, k in ((0, 1), (22, .5))), d=d, w=-w, fx=400 if back else -60)
    gl = lambda d_, f, w: p(d_, f) + A('tw', l(d_, '#F7E9A8', 1.6), d=2.2, w=-w)
    glint = lambda x, y, w: A('tw', p(f'M{x} {y - 12}L{x + 2} {y - 2}L{x + 12} {y}L{x + 2} {y + 2}L{x} {y + 12}L{x - 2} {y + 2}L{x - 12} {y}L{x - 2} {y - 2}Z', '#FFF3BF'), d=1.7, w=-w)
    return bg('#42474C') + ''.join(c(x, y, 1.4, '#565C62') for x, y in [(random.Random(i).randint(2, 358), random.Random(i + 99).randint(60, 188)) for i in range(90)]) + leg('#2B3550', '#17181B', 9, 2, 0) + leg('#B08A5B', '#5C3218', 12, 7, 1) + leg('#7A2F3B', '#F1ECDF', 10, 6, 0) + p('M60 136Q70 112 130 112Q200 100 258 114Q318 122 300 146Q276 176 190 172Q74 176 60 136Z', '#7FA3B8') + p('M92 140Q120 122 180 124Q250 120 268 136Q250 150 180 150Q110 156 92 140Z', '#F2C48A') + gl('M140 150L162 118L178 146Z', '#3E8E63', 0) + gl('M186 156L196 128L222 138L214 158Z', '#2F7450', 1) + gl('M112 146L120 132L134 142Z', '#5BB184', .5) + gl('M230 148L244 130L254 146Z', '#3E8E63', 1.4) + glint(160, 122, 0) + glint(218, 138, .9) + glint(244, 132, 1.4)
def pigeons():
    dome = lambda x, y, s, f, h_: g(f'translate({x} {y}) scale({s})', r(-13, 0, 26, 90, '#B9503C'), r(-13, 14, 26, 5, '#F1E4CC'), p('M-17 0Q-24 -20 0 -44Q24 -20 17 0Z', f), l('M-9 -3Q-14 -20 0 -40M9 -3Q14 -20 0 -40M0 -3V-40', h_, 2.4), l('M0 -44V-56M-4 -52H4', '#E8B93E', 2.4))
    pg = lambda x, y, s, w, f='#8E9AAA': g(f'translate({x} {y}) scale({s})', rock(26, 4, 12, p('M-30 6Q-16 -2 -8 -8Q6 -16 16 -8Q16 10 0 14Q-12 14 -30 6Z', f), p('M-22 4Q-8 -4 6 0Q-4 10 -22 4Z', '#6A7686'), p('M8 -8Q12 -22 20 -22Q28 -20 26 -12Q20 2 12 4Z', '#4D7F7A'), c(21, -15, 1.8, '#F08A24'), p('M27 -16L35 -12L26 -11Z', '#E9C98B'), d=.55 + w * .13, w=-w), l('M-2 14V21M5 14V21', '#D9576A', 2.4))
    tr = M(-620, 0, r(0, 0, 60, 18, '#2E6A4A', 3), r(64, 0, 60, 18, '#2E6A4A', 3), r(128, 0, 60, 18, '#2E6A4A', 3), ''.join(r(x, 5, 7, 6, '#FFE3A6') for x in list(range(6, 56, 11)) + list(range(70, 120, 11)) + list(range(134, 184, 11))), r(0, 13, 188, 2, '#F2C14E'), d=14, w=-3, fx=0)
    return bg('#DCE6EC') + snow(16, 5, '#fff') + dome(116, 66, 1, '#3C7A66', '#E8B93E') + dome(214, 74, .9, '#C5432F', '#F3EFE3') + dome(166, 48, 1.25, '#2B5FA8', '#F3EFE3') + dome(82, 92, .7, '#E8B93E', '#C5432F') + dome(250, 96, .66, '#3C7A66', '#F3EFE3') + g('translate(370 106)', tr) + p('M0 124H360V190H0Z', '#F6F8F8') + pg(70, 158, 1, .2) + pg(136, 144, .8, 1.1, '#A7B0BC') + pg(196, 164, 1.1, .6) + pg(262, 146, .85, 1.7, '#D9D3C8') + pg(318, 162, 1, .9) + ''.join(c(x, y, 1.6, '#C98232') for x, y in ((100, 176), (112, 170), (160, 164), (172, 172), (232, 180), (240, 174), (290, 172), (300, 178), (216, 160)))
def glassdance():
    def one(x, y, R, n, d, seed, cols):
        q = random.Random(seed)
        ps = ''.join(g(f'translate({x} {y}) rotate({i * 360 / n + q.uniform(-6, 6):.0f})', p(f'M{q.uniform(-3, 3):.0f} -{R * .24:.0f}L{q.uniform(6, 13):.0f} -{R * q.uniform(.72, 1):.0f}L-{q.uniform(6, 13):.0f} -{R * q.uniform(.7, 1):.0f}Z', cols[i % len(cols)])) for i in range(n))
        lit = ''.join(A('tw', g(f'translate({x} {y}) rotate({i * 360 / n:.0f})', p(f'M0 -{R * .3:.0f}L5 -{R * .84:.0f}L-4 -{R * .8:.0f}Z', '#FFF6DA')), d=q.uniform(1, 2.6), w=-q.uniform(0, 3)) for i in range(0, n, 2))
        return spin(x, y, ps, lit, l(f'M{x} {y}Q{x - R * .9:.0f} {y - R * .5:.0f} {x - R * .4:.0f} {y - R * 1.1:.0f}M{x} {y}Q{x + R * .9:.0f} {y + R * .5:.0f} {x + R * .4:.0f} {y + R * 1.1:.0f}', '#F0D2BE', 3.4), c(x, y, R * .16, '#2A211F'), d=d)
    ice = ['#9CC9D6', '#D7ECF2', '#6FA6BC', '#F2C48A', '#BFDDE6']
    return e(176, 100, 150, 78, '#fff').replace('/>', ' opacity=".07"/>') + bob(16, 8, one(92, 104, 48, 11, 9, 1, ice), d=5) + bob(-10, 10, one(190, 82, 62, 14, -13, 2, ['#E3192F', '#F4A6A0', '#9CC9D6', '#D7ECF2']), d=6) + bob(-14, -8, one(292, 116, 42, 10, 7, 3, ice), d=4.4)
def planet():
    at = lambda q, *a: g(f'translate(180 128) rotate({q}) translate(0 -58)', *a)
    house = p('M-10 0V-14L0 -24L10 -14V0Z', '#E9DCC4') + p('M-13 -13L0 -26L13 -13Z', '#C5483A') + r(-3, -9, 6, 9, '#5C3218')
    tower = r(-7, -38, 14, 38, '#8FA3B0') + ''.join(r(x, y, 3, 4, '#FFE3A6') for x in (-4, 1) for y in (-33, -25, -17, -9)); tree = l('M0 0V-12', '#6B4A2E', 3) + c(0, -18, 9, '#5C9A5B')
    now = ''.join(at(q, x) for q, x in ((-50, house), (-18, tower), (12, tree), (40, house), (78, tower), (112, tree), (150, house), (200, tower), (240, tree), (275, house)))
    later = ''.join(at(q, l('M0 0Q4 -10 0 -16', '#7FA66A', 2), ''.join(c(4 * math.cos(k * 1.257), -19 + 4 * math.sin(k * 1.257), 3, f) for k in range(5)), c(0, -19, 2, '#FFE27A')) for q, f in ((-36, '#F4A6B8'), (4, '#fff'), (55, '#F4A6B8'), (130, '#fff'), (190, '#F4A6B8'), (255, '#fff'), (300, '#F4A6B8')))
    return bg('#151A26') + stars(60, 12, 186) + spin(180, 128, A('swapa', now, d=14), A('swapb', later, d=14), c(180, 128, 60, '#4E6C8C'), p('M136 100Q160 84 178 104Q170 130 146 128ZM196 134Q226 118 232 146Q210 172 192 160Z', '#7FA66A'), d=42) + spin(180, 100, c(180, -8, 3, '#FFF1C2'), d=17) + M(420, 90, l('M-40 -10L0 0', '#fff', 1.6), d=9, fx=-40, fy=10)
def wall():
    rows = ''.join(l(f'M0 {y}H360', '#0C1A30', 2) + ''.join(l(f'M{x} {y}v19', '#0C1A30', 2) for x in range(12 + (y // 19 % 2) * 20, 360, 40)) for y in range(0, 190, 19))
    q = random.Random(3); tint = ''.join(r(13 + (y // 19 % 2) * 20 + 40 * q.randint(0, 7), y + 1, 38, 17, q.choice(['#2C4670', '#1E3558', '#34507C'])) for y in range(0, 190, 19) for _ in range(3))
    return bg('#263F66') + tint + rows + A('glow', p('M252 40L262 58L254 80L266 98L20 190H-60V120Z', '#FFE3A6'), d=6, s='--o:.34') + A('glow', p('M254 50L260 60L256 78L262 90L70 190H10Z', '#FFF6DA'), d=6, s='--o:.5') + p('M258 26L266 44L256 60L270 78L260 98L272 116L254 108L246 84L254 66L246 48Z', '#FFF6DA') + ''.join(bob(-14, -10, c(x, y, 1.8, '#FFF6DA'), d=4 + i, w=-i) for i, (x, y) in enumerate(((210, 84), (172, 108), (140, 118), (98, 146), (186, 126), (60, 150)))) + p('M64 190V172Q50 172 48 160Q62 158 65 168Q66 152 80 150Q82 164 68 172V190Z', '#7FB36A')
def sisyphus():
    man = p('M0 0L6 -14L16 -12L12 -2L16 12H10L5 1L-4 12H-10L-2 -2Z', '#C98645') + p('M4 -12L14 -34L24 -30L18 -11Z', '#F0D2BE') + l('M20 -28L38 -28M20 -26L38 -18', '#F0D2BE', 5) + c(24, -38, 6, '#F0D2BE') + p('M18 -39Q20 -47 28 -44Q30 -40 24 -40Z', '#3B2A20')
    rock_ = c(0, 0, 32, '#7E8794') + p('M-20 -18Q-4 -30 14 -22L4 -8L-14 -4ZM8 6L24 -2Q26 14 12 22Z', '#97A0AC') + l('M-22 8L-10 14L-6 26M2 -4L10 -10', '#5B6470', 2.4)
    return bg('#12233F') + stars(70, 21, 120, '#FFE3A6') + p('M0 190V176L330 44L360 56V190Z', '#0B1729') + l('M0 176L330 44L360 56', '#C98645', 2.4) + M(128, -51.2, g('translate(76 134) rotate(-22)', man), g('translate(124 88)', A('roll', rock_, d=11)), d=11, k='push')
def moonbathe():
    chair = lambda x, f: g(f'translate({x} 156)', l('M-22 14L14 -4M14 14L-16 2M-16 2L-26 -24', '#5C3218', 3), p('M-28 -26L-18 -28L-8 0L22 -2L22 4L-12 6Z', f), ''.join(l(f'M{a} {b_}l9 -2', '#fff', 2.4) for a, b_ in ((-24, -18), (-20, -10), (-16, -2))))
    aur = lambda d_, f, w, k: A('sway', p(d_, f).replace('/>', ' opacity=".5"/>'), d=7 + k, w=-w)
    hut = lambda x, s, f: g(f'translate({x} 134) scale({s})', r(-14, -16, 28, 18, f), p('M-18 -15L0 -30L18 -15Z', '#fff'), r(-5, -11, 9, 8, '#FFE3A6'), l('M8 -24V-32', f, 4))
    return bg('#1C2744') + stars(46, 7, 100) + aur('M-20 60Q60 0 140 44T300 30T400 60V4Q300 -20 220 4T60 -10Z', '#57C79A', 0, 1) + aur('M20 84Q110 30 190 66T380 50V26Q280 0 200 34T40 40Z', '#8A7BD8', 3, 3) + A('glow', c(262, 46, 34, '#FFF6DA'), d=6, s='--o:.3') + c(262, 46, 24, '#FFF6DA') + e(254, 40, 5, 3, '#EADFC0') + e(268, 54, 6, 4, '#EADFC0') + hut(46, 1, '#B5483C') + hut(84, .8, '#3C6E8C') + hut(326, .9, '#C98B2E') + p('M0 136Q90 124 180 134T360 130V190H0Z', '#EAF0F6') + chair(196, '#C5483A') + chair(262, '#2F6FB8') + r(222, 158, 18, 3, '#5C3218') + l('M231 160V172', '#5C3218', 3) + r(224, 149, 5, 9, '#E9B44A') + r(233, 149, 5, 9, '#E9B44A') + snow(26, 8)
def mended():
    bits = [('M92 60L150 60L140 96L112 118Q92 92 92 60Z', -44, -8), ('M150 60L206 60L196 100L140 96Z', -6, -40), ('M206 60L268 60Q268 92 246 120L196 100Z', 46, -10), ('M112 118L140 96L176 100L170 156Q134 148 112 118Z', -40, 26), ('M176 100L196 100L246 120Q222 152 170 156Z', 38, 30)]
    seams = 'M150 60L140 96L112 118M206 60L196 100L246 120M140 96L196 100M176 100L170 156'
    return e(180, 60, 88, 12, '#5B2438').replace('/>', ' opacity=".35"/>') + ''.join(A('mend', p(d_, '#F7F3EC'), l('M0 0', '#fff'), (l('M104 78Q120 84 142 80', '#1F6FD6', 3) if i == 0 else l('M146 78Q174 84 200 79', '#1F6FD6', 3) if i == 1 else l('M202 80Q230 86 258 76', '#1F6FD6', 3) if i == 2 else ''), d=9, s=f'--x:{x}px;--y:{y}px;--q:{(-14, 10, 16, -20, 22)[i]}deg') for i, (d_, x, y) in enumerate(bits)) + A('seam', l(seams, '#D9A63E', 3.4), d=9) + r(150, 154, 52, 9, '#E3DCD0', 2) + l('M60 166H300', K, 2.4)
def moonwatch():
    q = random.Random(5); who = []
    for i in range(17):
        x = 8 + i * 22; y = 176 - q.uniform(0, 14); f = q.choice(['#1E3450', '#2A4568', '#17283F'])
        person = c(x, y - 20, 8, f) + p(f'M{x - 13} 192Q{x - 13} {y - 10} {x} {y - 11}Q{x + 13} {y - 10} {x + 13} 192Z', f)
        own = (l(f'M{x + 9} {y - 4}Q{x + 16} {y - 30} {x + 11} {y - 50}', '#F6EBC4', 1.2) + bob(0, -5, c(x + 11, y - 58, 9, '#FFE9A8'), e(x + 8, y - 60, 2.4, 1.6, '#EBCB7C'), d=2.6, w=-i)) if i in (2, 6, 11, 15) else ''
        who.append(bob(q.choice([-9, 9]), 0, person, own, d=q.uniform(3, 6), w=-q.uniform(0, 5)))
    return '<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#36628F"/><stop offset="1" stop-color="#A9C7D8"/></linearGradient>' + bg('url(#dusk)') + stars(26, 9, 70) + along('M-40 120Q180 -40 400 120', c(0, 0, 25, '#FFF6DA'), e(-8, -6, 5, 3.4, '#EADFB8'), e(7, 7, 6, 4, '#EADFB8'), c(8, -10, 2.6, '#EADFB8'), d=22, w=-8) + ''.join(who)
def castle():
    t = lambda x, y, h_, w_=16: r(x, y, w_, h_, '#1D5FD1') + p(f'M{x - 3} {y}L{x + w_ / 2} {y - 18}L{x + w_ + 3} {y}Z', '#F2542D') + A('tw', r(x + w_ / 2 - 2.5, y + 9, 5, 8, '#FFD23F'), d=3, w=-x % 3)
    return p('M112 190V158Q62 138 66 82Q72 10 164 8Q246 8 250 74L270 108Q272 115 259 116L261 128L253 133L257 142Q257 158 234 158L216 160V190Z', '#FFFDF8') + p('M92 116Q96 34 164 32Q224 34 226 98Q220 132 160 134Q104 136 92 116Z', '#DCEBFA') + bob(16, 0, cloud(118, 62, .45), d=7) + bob(-14, 0, cloud(204, 58, .4), d=6) + t(124, 76, 40) + t(176, 76, 40) + r(136, 88, 46, 28, '#2F74E8') + ''.join(r(x, 83, 6, 6, '#2F74E8') for x in (136, 146, 156, 166, 176)) + t(149, 60, 30, 20) + p('M151 116V104Q159 94 167 104V116Z', '#17181B') + p('M94 116Q150 108 224 116Q214 132 160 134Q104 136 94 116Z', '#8CC36B') + l('M159 117Q150 124 166 128T150 136Q176 146 200 140T240 152T300 150T360 160', '#6FB7E8', 7) + A('flow', l('M159 117Q150 124 166 128T150 136Q176 146 200 140T240 152T300 150T360 160', '#fff', 2), d=2.4) + ''.join(M(130, 6, p('M-6 0H6L3 5H-3ZM0 -1V-10L6 -2Z', f), d=9, w=-w, fx=236, fy=148) for f, w in (('#F2542D', 0), ('#1D5FD1', 4.5)))
def camp():
    eye = lambda x, y, s, w: A('blink', e(x, y, 6 * s, 8 * s, '#FFE24A'), e(x, y, 2 * s, 6 * s, '#241038'), d=5, w=-w, s=f'transform-origin:{x}px {y}px')
    tent = lambda x, s, f: g(f'translate({x} 148) scale({s})', p('M-26 0L0 -36L26 0Z', f), p('M-7 0L0 -22L7 0Z', '#241038'), l('M0 -36V-44', '#E9C98B', 2))
    herb = lambda x, y, f: l(f'M{x} {y}v-14m0 6q-8 -2 -9 -9m9 5q8 -2 9 -9', '#5BC08A', 2.4) + A('tw', c(x, y - 17, 4, f), d=2, w=-x % 3)
    return bg('#2A1C52') + stars(40, 31, 80, '#E9DCFF') + c(300, 34, 17, '#F6D9F0') + bob(0, -12, p('M-10 150Q0 84 36 88L42 70L56 86Q92 78 104 100L118 86L122 110Q140 130 140 150Z', '#4B2D7E'), eye(58, 108, 1, 0), eye(84, 108, 1, .1), l('M52 128l6 7l6 -7l6 7l6 -7l6 7l6 -7', '#fff', 2.4), d=6) + bob(0, -9, p('M222 150Q226 104 262 104L272 88L282 104Q330 104 334 150Z', '#3D2468'), eye(270, 120, .8, 2), eye(292, 120, .8, 2.1), d=7, w=-3) + p('M0 140Q90 122 180 138T360 132V190H0Z', '#183F3A') + tent(134, 1, '#C5483A') + tent(188, .8, '#2F6FB8') + A('fog', c(330, 140, 6, '#fff'), p('M320 168Q320 147 330 147T340 168Z', '#fff'), d=5) + l('M210 188Q270 176 330 168', '#B79A6B', 4) + g('translate(82 0)', l('M-14 170L-20 180M14 170L20 180', '#17131F', 4), p('M-24 150H24Q24 176 0 176T-24 150Z', '#17131F'), e(0, 150, 24, 6, '#57D68D'), ''.join(M(0, -40, c(x, 148, q, '#8CF0B4'), d=2.6, w=-w, k='rise') for x, q, w in ((-10, 4, 0), (4, 5, .9), (12, 3, 1.7))), p('M-12 184Q-4 168 0 180Q6 166 12 184Z', '#F6A32B')) + herb(24, 180, '#FFB3F0') + herb(44, 186, '#8CD8FF') + herb(224, 178, '#FFE24A') + herb(156, 184, '#FFB3F0') + p('M250 184V168Q250 160 260 160T270 168V184Z', '#C98B3E') + r(253, 170, 14, 8, '#8E5F24', 2)
def erhu():
    note = lambda f: e(0, 0, 6, 4.4, f, -18) + l('M5.5 -2V-24Q14 -20 13 -11', f, 2.6)
    notes = ''.join(M(x, y, g(f'translate(186 128) rotate({t}) scale({s})', note(f)), d=5.5, w=-i * .7, k='rise') for i, (x, y, t, s, f) in enumerate(((120, -110, 20, 1, '#F1ECDF'), (60, -130, -30, 1.3, '#8FA5FF'), (150, -50, 90, .9, '#F1ECDF'), (-20, -130, 170, 1.1, '#D9443A'), (100, -90, 60, 1.4, '#F1ECDF'), (30, -120, -80, .9, '#8FA5FF'), (160, -84, 10, 1.1, '#D9443A'), (-70, -120, 40, 1, '#F1ECDF'))))
    return notes + g('rotate(-8 130 100)', l('M130 6V160', '#6B2A1C', 7) + p('M126 10Q112 6 116 -2Q132 -4 134 10Z', '#6B2A1C') + l('M130 28L108 24M130 42L108 40', '#3A1610', 6) + l('M126 40V150M134 40V150', '#F1ECDF', 1.2) + p('M106 138L154 138L160 172H100Z', '#8E3B24') + e(130, 154, 20, 15, '#E3D3A8') + ''.join(l(f'M{118 + i * 5} {146 + (i % 2) * 7}q4 5 8 0', '#8C7A4A', 2) for i in range(5)), bob(46, -4, l('M56 118Q110 98 176 108', '#C98B3E', 4) + l('M56 120L176 111', '#fff', 2.4), d=.9)) + A('tw', l('M70 172l-12 6M66 160h-14M176 176l12 5', '#F1ECDF', 2.6), d=.9)
def skytram():
    tw_ = lambda x, y, w_, f, s: r(x, y, w_, 200, f) + ''.join((A('tw', r(a, b_, 5, 6, '#FFF1C2'), d=4, w=-(a % 5)) if (a + b_) % 4 == 0 else r(a, b_, 5, 6, '#C7D7DE')) for a in range(x + 6, x + w_ - 6, 10) for b_ in range(y + 8, 150, 13))
    pathd = 'M-140 96Q100 40 240 84T520 92'
    car = g('translate(0 0)', r(-36, 5, 72, 24, '#D9543E', 7), r(-30, 10, 60, 9, '#FFF1C2', 2), l('M-15 10v9M0 10v9M15 10v9', '#D9543E', 2.4), l('M-18 5V0M18 5V0', '#5B6A72', 4))
    return bg('#D5E3E8') + c(312, 42, 18, '#FFF6E2') + r(0, 140, 360, 50, '#A9C6D2') + A('flow', l('M10 152H120M180 160H330M60 172H200', '#E6EFF1', 2), d=5) + tw_(36, 30, 44, '#8FA3AC', 1) + tw_(92, 62, 34, '#A5B6BD', 2) + tw_(250, 54, 40, '#97AAB3', 3) + l(pathd, '#fff', 6) + l(pathd, '#5B6A72', 2) + along(pathd, car, d=13, w=-5) + bob(26, 0, cloud(60, 146, 1.1), d=9) + bob(-30, 0, cloud(190, 158, 1.4), d=11) + bob(20, 0, cloud(310, 146, 1), d=8)
def cyborgbrain():
    fold = l('M168 36Q140 22 126 44Q100 40 102 66Q82 78 98 98Q88 124 114 130Q122 154 150 146Q162 156 172 146M126 44Q132 58 148 54M102 66Q120 64 124 80T148 78M98 98Q116 92 128 104T152 100M114 130Q124 118 140 124T168 118M148 54Q158 60 170 56', '#A8425A', 3.4)
    tr = ['M190 52H222L236 38', 'M190 72H214L228 60H256', 'M190 92H262', 'M190 112H218L230 122H254', 'M190 132H212L222 142', 'M208 92V80H240', 'M232 92V106H258']
    return p('M176 28Q144 12 122 36Q92 36 94 64Q74 78 90 100Q82 132 110 138Q124 164 154 154Q168 160 176 150Z', '#EE9FAE') + fold + p('M184 28Q216 12 238 36Q268 36 266 64Q286 78 270 100Q278 132 250 138Q236 164 206 154Q192 160 184 150Z', '#1F3A66') + ''.join(l(d_, '#5B8FD8', 2.6) + A('flow', l(d_, '#C8F2FF', 2.6), d=1.6 + i * .3) for i, d_ in enumerate(tr)) + ''.join(A('tw', c(x, y, 4, '#7CE3FF'), d=1.6, w=-i * .4) for i, (x, y) in enumerate(((236, 38), (256, 60), (262, 92), (254, 122), (222, 142), (240, 80), (258, 106)))) + ''.join(A('flow', l(f'M150 {y}Q180 {y - 10} 206 {y}', '#FFD23F', 3), d=1.2, w=-y % 1) for y in (62, 92, 122)) + l('M40 176q14 0 20 -8t18 0t18 0t18 0t18 0t18 0q16 8 34 8h16v-14h20v14h16v-14h20v14h16v-14h20v14h24', K, 2.4)
def eighthours():
    win = ''.join(A('tw', r(x, y, 3, 4, '#FFE27A'), d=5 + (x * y) % 4, w=-(x + y) % 7) for x in range(160, 200, 7) for y in range(62, 128, 8))
    return bg('#6B4420') + r(74, 12, 212, 122, '#17130F', 3) + r(80, 18, 200, 110, '#B9B4A8') + A('night', r(80, 18, 200, 110, '#101318'), d=18) + p('M80 128V112H100V104H124V114H142V128ZM280 128V108H262V100H238V116H222V128Z', '#2A2926') + p('M154 128V76H160V58H166V46H172V38H178L180 20L182 38H188V46H194V58H200V76H206V128Z', '#4A4844') + win + A('glow', p('M80 128H280L340 190H20Z', '#F6EBC4'), d=1.3, s='--o:.16') + r(66, 158, 230, 40, '#F1E3C8', 8) + e(116, 156, 28, 10, '#fff') + e(172, 156, 28, 10, '#fff') + bob(0, -3, p('M90 190Q92 162 130 164Q180 158 220 166Q290 166 292 190Z', '#1B3C8C'), d=3.4) + c(118, 152, 10, '#2B1A0D') + ''.join(M(24, -44, f'<text x="128" y="146" font-size="15" font-weight="800" font-family="Bricolage Grotesque, sans-serif" fill="#FFF6E2">z</text>', d=4.5, w=-w, k='rise') for w in (0, 1.5, 3)) + p('M322 0H360V190H336Z', '#E9C46A').replace('/>', ' opacity=".35"/>')
def puppies():
    def pup(x, y, f, ear, w, s=1):
        return g(f'translate({x} {y}) scale({s})', rock(28, 20, 0, l('M18 -2Q32 -8 32 -24', f, 7), d=.28, w=-w), bob(0, -7 if w > .3 else -2, p('M-20 8Q-22 -18 0 -18Q22 -18 20 8Z', f), c(0, -30, 18, f), p('M-16 -40Q-28 -38 -24 -18Q-14 -20 -12 -34ZM16 -40Q28 -38 24 -18Q14 -20 12 -34Z', ear), e(0, -25, 9, 7, '#FFF6E8'), e(0, -29, 4, 3, '#241812'), c(-7, -34, 2.4, '#241812'), c(7, -34, 2.4, '#241812'), p('M-3 -22H4Q5 -13 .5 -13T-3 -22Z', '#E46A72'), e(-9, 7, 6, 4, '#FFF6E8'), e(9, 7, 6, 4, '#FFF6E8'), d=.5 + w * .3, w=-w))
    return bg('#7C8C96') + r(24, 34, 312, 138, '#EFE3C6') + r(24, 34, 312, 14, '#F6C945') + r(214, 58, 96, 54, '#2F5A48', 2) + '<g fill="#fff" font-size="13" text-anchor="middle"><text x="262" y="80">坐！</text><text x="262" y="100">握手！</text></g>' + p('M24 150H336V172H24Z', '#D9B27A') + pup(84, 152, '#C98A4B', '#8C5A2C', .2) + pup(150, 154, '#F3EEE4', '#3D3B42', .7, .9) + pup(212, 154, '#3D3B42', '#26252A', .45, .86) + pup(284, 153, '#E9B56A', '#B87A34', .9) + p('M60 34H100L40 172H24V120Z', '#fff').replace('/>', ' opacity=".28"/>') + p('M116 34H128L68 172H56Z', '#fff').replace('/>', ' opacity=".28"/>') + '<rect x="24" y="34" width="312" height="138" fill="none" stroke="#3C464D" stroke-width="7"/>' + r(110, 8, 140, 30, '#F6C945', 3) + '<text x="180" y="30" font-size="17" font-weight="700" text-anchor="middle" fill="#1E272D">小狗学校</text>' + r(0, 176, 360, 14, '#5D6A73')
def driedfish():
    f_ = lambda s, w, f: g(f'scale({s})', p('M-26 0Q-8 -11 14 -5L26 -12V12L14 5Q-8 11 -26 0Z', f), l('M-12 -4V4M-5 -6V6M2 -6V6M9 -5V5', '#8A6E1F', 1.6), c(-18, -1.5, 1.8, '#14161A'))
    wave = lambda y, d, o: M(-60, 0, l(f'M-10 {y}' + 'q15 -9 30 0t30 0' * 8, '#2F55E0', 2.4).replace('/>', f' opacity="{o}"/>'), d=d)
    return wave(40, 5, .5) + wave(76, 7, .7) + wave(112, 6, .9) + wave(148, 8, .6) + ''.join(M(-460, 0, g(f'translate(400 {y})', bob(0, 9, rock(7, 0, 0, f_(s, w, f), d=.5), d=1.8, w=-w)), d=d, w=-w) for y, s, w, d, f in ((52, 1, 1, 13, '#F4CF2E'), (88, 1.3, 6, 11, '#E9DCA8'), (124, .9, 9, 14, '#F4CF2E'), (66, .8, 11, 15, '#E9DCA8'), (140, 1.1, 3, 12, '#F0C35A'), (100, .7, 7, 9, '#F4CF2E'))) + along('M330 176Q250 -70 170 176', g('rotate(180) scale(1 -1)', f_(1.2, 0, '#F4CF2E')), d=4.5, k='leap')
def morestars():
    q = random.Random(17); st = []
    for i in range(110):
        x, y, z = q.uniform(5, 355), q.uniform(5, 142), q.uniform(.8, 2.5)
        s = c(round(x), round(y), round(z, 1), q.choice(['#fff', '#FFF1C2', '#FFE0A8'])) if i % 7 else p(f'M{x:.0f} {y - 7:.0f}l1.600 5.400 5.400 1.600 -5.400 1.600 -1.600 5.400 -1.600 -5.400 -5.400 -1.600 5.400 -1.600Z', '#FFE9A8')
        st.append(A('appear', A('tw', s, d=q.uniform(2, 5), w=-q.uniform(0, 5)) if i % 4 == 0 else s, d=1.4, w=round(.3 + 13 * (i / 110) ** .6, 2)))
    return bg('#141B3C') + ''.join(st) + p('M0 164Q70 146 150 158T360 148V190H0Z', '#0A0E22') + g('translate(118 156)', c(0, -19, 5, '#0A0E22'), p('M-7 2Q-8 -13 0 -13T7 2Z', '#0A0E22')) + A('tw', r(268, 140, 6, 6, '#F7C548'), d=5) + p('M258 152V136L271 126L284 136V152Z', '#0A0E22') + A('glow', r(267, 139, 8, 8, '#F7C548'), d=5, s='--o:.95')
def uphill():
    way = 'M30 186Q150 176 210 158Q290 134 210 122Q130 110 190 92Q240 78 206 64Q186 54 204 40'
    lamp = lambda f: A('glow', c(0, -8, 17, '#FFD23F'), d=2, s='--o:.4') + c(0, -8, 4.5, '#FFE9A8') + p('M-9 4Q-9 -8 -4 -8T1 4Z', f) + c(-4, -11, 3.4, '#F0D2BE')
    pine = lambda x, y, s: g(f'translate({x} {y}) scale({s})', p('M0 -34L12 -14H6L16 2H-16L-6 -14H-12Z', '#0B3D29'), r(-2, 2, 4, 6, '#0B3D29'))
    return bg('#163A4A') + stars(50, 41, 90) + p('M0 150L70 62L120 106L204 26L280 108L320 72L360 110V190H0Z', '#1F5B4C') + p('M188 41L204 26L222 45L210 42L204 50L198 42Z', '#EAF0F2') + p('M0 178Q80 132 170 140T360 130V190H0Z', '#17493A') + l(way, '#C9B27A', 3) + along(way, lamp('#C5483A'), d=24, w=-6, k='climb') + along(way, lamp('#2F6FB8'), d=24, w=-5, k='climb') + pine(60, 150, 1) + pine(92, 164, .8) + pine(284, 150, 1.1) + pine(322, 166, .9) + pine(250, 172, .7) + pine(28, 168, .9) + bob(30, 0, cloud(110, 72, .6, '#8FB3B0').replace('/>', ' opacity=".6"/>'), d=12)
def tidalbore():
    wave = lambda y, h_, f, d, back=0: M(-80 if not back else 0, 0, p(f'M0 {y}' + f'q20 -{h_} 40 0t40 0' * 7 + 'V200H0Z', f), d=d, fx=0 if not back else -80)
    crest = lambda x, y, s: g(f'translate({x} {y}) scale({s})', p('M-10 60Q-6 6 44 -6Q92 -10 96 30Q78 14 62 24Q48 36 66 60Z', '#2F74A8'), p('M44 -6Q92 -10 96 30Q90 22 84 30Q80 18 72 26Q66 12 58 20Q52 4 40 8Q20 10 6 26Q16 2 44 -6Z', '#fff'), l('M10 54Q14 28 40 18M28 58Q30 38 48 30', '#8CC3E0', 3))
    return bg('#F9D9C2') + c(284, 42, 22, '#F2795A') + g('translate(48 118)', *(p(f'M{-22 + i * 2} {-i * 17}H{22 - i * 2}L{17 - i * 2} {-i * 17 - 5}H{-17 + i * 2}Z', '#5C3218') + r(-13 + i * 1.6, -i * 17 - 17, 26 - i * 3.2, 12, '#B5432F') for i in range(5)), l('M0 -88V-100', '#5C3218', 3)) + p('M0 118H110L130 136H0Z', '#6E8E58') + wave(136, 14, '#8CC3E0', 6, 1) + bob(0, -10, crest(176, 88, 1.1), crest(86, 104, .9), crest(272, 100, 1), d=3.2) + wave(150, 18, '#4E9AC4', 4) + bob(0, 10, g('translate(148 146)', rock(9, 0, 0, p('M-26 -2H26L16 12H-16Z', '#5C3218'), l('M0 -2V-38', '#5C3218', 3), p('M3 -36L24 -10H3Z', '#fff'), c(-10, -8, 5, '#F0D2BE'), d=1.6)), d=1.8) + wave(166, 16, '#2F74A8', 3, 1)
def entropy():
    q = random.Random(4); bits = ''
    for i in range(64):
        t = i * .7; R0, R1 = q.uniform(50, 62), q.uniform(170, 230); f = q.choice(['#D81E3A', '#1F9A5B', '#2F5BD8', '#FFC91F', '#F47A1F', '#8A3FC0'])
        s = [c(0, 0, q.uniform(2, 5), f), r(-4, -4, 8, 8, f, 0, q.randint(0, 80)), p('M0 -5L5 4H-5Z', f), l('M-6 0q3 -6 6 0t6 0', f, 2.4)][i % 4]
        bits += M(R1 * math.cos(t), R1 * .6 * math.sin(t), g('translate(180 98)', s), d=q.uniform(5, 10), w=-q.uniform(0, 10), fx=R0 * math.cos(t), fy=R0 * .8 * math.sin(t), k='scatter')
    return bits + c(180, 98, 46, '#FFF6E2') + A('breathe', c(180, 98, 46, '#FFE9EE'), p('M154 124V92L180 68L206 92V124Z', '#fff'), p('M148 94L180 64L212 94L205 98L180 76L155 98Z', '#D81E3A'), r(173, 104, 14, 20, '#A8480C', 1), r(158, 100, 10, 10, '#FFD23F'), r(192, 100, 10, 10, '#FFD23F'), e(180, 126, 38, 4, '#1F9A5B'), d=5, s='transform-origin:180px 98px') + '<circle cx="180" cy="98" r="46" fill="none" stroke="#D81E3A" stroke-width="3"/>'
def foxiron():
    fox_ = p('M34 176Q22 118 60 104L48 64L66 78Q82 70 98 78L116 64L106 106Q136 122 130 176Z', '#E8772E') + p('M60 104Q82 140 106 106Q112 150 84 172Q56 150 60 104Z', '#FFF3E2') + p('M56 90Q82 128 110 90L84 114Z', '#FFF3E2') + c(70, 92, 3, '#241812') + c(96, 92, 3, '#241812') + e(83, 110, 5, 3.6, '#241812') + p('M50 66L58 74L52 82ZM114 66L106 74L112 82Z', '#5A2A14')
    tail = rock(12, 40, 168, p('M44 176Q-4 172 6 126Q10 104 24 98Q22 126 40 134Q58 150 44 176Z', '#E8772E') + p('M6 126Q10 104 24 98Q20 114 26 124Q16 122 6 126Z', '#FFF3E2'), d=2.4)
    brain = p('M172 164Q160 128 186 116Q188 92 216 94Q236 76 260 90Q288 84 298 106Q326 116 318 142Q322 160 308 166Z', '#F4B6C2')
    folds = l('M186 116Q200 112 206 124T228 124M216 94Q222 106 236 104M260 90Q252 108 268 114T290 112M298 106Q290 122 304 130M178 144Q196 136 206 148T236 142M250 130Q262 122 270 136T298 144M226 160Q238 150 250 160', '#C9607C', 4)
    iron = g('translate(214 84)', p('M-32 14Q-24 -10 6 -10H36V14Z', '#5B7FB8'), r(-34, 13, 72, 7, '#D9E0E6', 2), l('M-4 -12Q0 -28 16 -28H30V-10', '#2C3E63', 7), c(20, 2, 4, '#FFD23F'))
    return tail + fox_ + brain + A('smooth', folds, d=9) + ''.join(M(6, -36, l(f'M{x} 92q-7 -8 0 -15t0 -15', '#fff', 3.4), d=2.8, w=-w, k='rise') for x, w in ((196, 0), (232, 1), (262, 2))) + M(56, 4, iron, l('M120 128Q160 108 226 66', '#E8772E', 11), d=2.6, k='bob') + r(156, 164, 176, 8, '#8E5F3C', 2) + l('M176 172L200 190M312 172L288 190', '#8E5F3C', 5)
def garagerain():
    q = random.Random(2)
    rain = ''.join(M(-24, 150, l(f'M{x} {q.randint(-30, 0)}l-4 22', '#A9C2D0', 1.6), d=q.uniform(.6, 1.1), w=-q.uniform(0, 1), fy=-20) for x in range(74, 316, 6))
    cig = lambda x, w, k: g(f'translate({x} 164)', r(-26, -3, 26, 6, '#F3EFE6', 1), r(-26, -3, 9, 6, '#D9A35A', 1), A(k, c(2, 0, 9, '#FF7A2E').replace('/>', ' opacity=".35"/>'), c(0, 0, 4, '#FF9A3D'), d=6, w=0), M(10, -90, l('M2 -6q-9 -12 0 -22t0 -22', '#C9D2D6', 3).replace('/>', ' opacity=".7"/>'), d=5, w=-w, k='rise'), M(-8, -90, l('M2 -6q9 -12 0 -22t0 -22', '#C9D2D6', 2.4).replace('/>', ' opacity=".5"/>'), d=5, w=-w - 2.5, k='rise'))
    return bg('#5E7482') + r(66, 118, 240, 30, '#47596A') + r(92, 60, 40, 60, '#4B6072') + r(140, 78, 60, 42, '#506676') + r(246, 48, 36, 72, '#4B6072') + A('tw', r(152, 88, 7, 8, '#FFD98A'), d=7) + r(256, 60, 7, 8, '#FFD98A') + rain + ''.join(A('drop', e(x, 142, 10, 2.6, '#8FA8B6'), d=1.1, w=-w, s=f'transform-origin:{x}px 142px') for x, w in ((100, 0), (150, .5), (204, .8), (252, .3), (286, .9))) + p('M0 0H360V190H0ZM62 34V148H308V34Z', '#1E2328').replace('/>', ' fill-rule="evenodd"/>') + ''.join(r(62, y, 246, 6, '#343C43') for y in (12, 20, 28)) + p('M62 148H308L360 190H0Z', '#2B3238') + cig(166, 0, 'ember') + cig(232, 1.6, 'gone') + e(150, 176, 14, 3, '#1E2328')
def curtain():
    veil = ''.join(p(f'M{x} 10H{x + 26}Q{x + 34} 90 {x + 22} 176H{x - 2}Q{x + 10} 90 {x} 10Z', '#FFFDF6').replace('/>', f' opacity="{o}"/>') for x, o in ((74, .85), (96, .6), (118, .8), (140, .55), (216, .6), (238, .85), (260, .6)))
    twig = l('M300 170Q262 128 220 116T130 74M262 128Q258 96 232 78M220 116Q200 128 176 126M176 94Q180 72 166 56', '#23385C', 4) + ''.join(e(x, y, 8, 4, '#23385C', t) for x, y, t in ((130, 74, 30), (144, 84, -30), (232, 78, 60), (244, 94, -20), (176, 126, 10), (194, 124, -30), (166, 56, 80), (176, 72, 20), (204, 106, 40), (254, 112, 60)))
    note = g('translate(0 0)', p('M-14 -10L12 -13L16 9L-10 13Z', '#fff'), l('M-10 -3L11 -6M-9 4L6 2M1 -12L4 11', '#8FA0C4', 1.6))
    return r(56, 6, 250, 170, '#E9E0CC') + r(66, 14, 230, 154, '#3A5686') + g('translate(66 14) scale(.64)', stars(24, 3, 170)) + A('glow', c(206, 56, 34, '#FFF6DA'), d=6, s='--o:.3') + c(206, 56, 22, '#FFF6DA') + rock(2.4, 300, 170, twig, d=3.6) + r(178, 14, 6, 154, '#E9E0CC') + r(66, 92, 230, 5, '#E9E0CC') + A('billow', veil, d=5, s='transform-origin:180px 10px') + l('M50 10H312', '#6E2F33', 6) + r(48, 172, 266, 8, '#8A6A45', 2) + along('M150 130Q190 70 250 110T330 60T420 90', note, d=8) + g('translate(92 168)', e(0, 0, 9, 4.6, '#fff'), p('M0 -4.600H4Q9 -3 9 0T4 4.600H0Z', '#D9443A')) + ''.join(M(230, y, l(f'M80 {a}q14 -8 28 0t28 0', '#fff', 2).replace('/>', ' opacity=".7"/>'), d=4, w=-w, k='rise') for a, y, w in ((60, -10, 0), (110, 8, 1.5), (140, -6, 2.6)))
def ski():
    line = 'M56 30L112 62L98 84L168 100L156 118L236 132L318 160'
    bolt = p('M8 -46L-14 -14H-2L-10 10L16 -22H4L14 -46Z', '#FFD23F') + r(-9, -30, 19, 7, '#17181B', 3) + r(-6, -29, 13, 3, '#6FD0F2', 1) + l('M-24 12H18Q24 12 26 6M-20 17H22Q28 17 30 11', '#D9443A', 3) + l('M10 -20L24 6M-10 -14L-26 8', '#5C3218', 2.4) + p('M-6 -44Q4 -56 14 -46L22 -52L18 -44Z', '#D56A27')
    return r(20, 6, 320, 178, '#6B4A33') + r(32, 18, 296, 154, '#24344E') + stars(16, 6, 160).replace('<circle', '<circle opacity=".6"') + p('M32 172L190 172Q110 120 32 110Z', '#3C5478') + p('M328 172H150Q240 126 328 134Z', '#4C6890') + l(line, '#CFE4F6', 2.4) + ''.join(l(d_, '#CFE4F6', 1.6) for d_ in ('M112 62L150 46L184 52', 'M98 84L64 98L52 126', 'M168 100L196 78L230 84L262 60', 'M236 132L228 156', 'M156 118L128 142', 'M236 132L280 116L300 122')) + A('tw', l(line, '#fff', 3.4), d=1.1) + r(176, 18, 7, 154, '#6B4A33') + along('M50 18L112 54L100 74L168 90L158 108L236 122L322 150', bolt, d=5, k='dash') + p('M60 18H96L52 172H32V120Z', '#fff').replace('/>', ' opacity=".09"/>') + snow(14, 9).replace('<circle', '<circle opacity=".8"')
def wolf():
    q = random.Random(12)
    blades = lambda y, f, n, lo, hi: ''.join(rock(6, x, y, l(f'M{x} {y}q{q.uniform(-4, 4):.0f} -{lo} {q.uniform(-9, 9):.0f} -{q.uniform(lo, hi):.0f}', f, 2.6), d=q.uniform(2, 4), w=-q.uniform(0, 4)) for x in [q.randint(0, 360) for _ in range(n)])
    eye = lambda x: A('blink', e(x, 78, 5.4, 4.6, '#F6C945'), c(x, 78, 2.2, '#17130F'), d=6, s=f'transform-origin:{x}px 78px')
    return bg('#8A4A2A') + r(0, 60, 360, 60, '#C9743A') + c(74, 74, 24, '#F9D9A4') + p('M0 104Q90 84 200 100T360 92V190H0Z', '#5C3A22') + p('M0 190V170H360V190Z', '#2C2622') + l('M10 181H54M88 181H132M166 181H210M244 181H288M322 181H360', '#E9C98B', 2.6) + blades(134, '#7A5A2C', 40, 14, 30) + g('translate(0 6)', p('M196 156Q188 112 208 98L200 46L220 62Q234 56 248 62L268 46L260 98Q280 112 272 156Z', '#8C9298') + p('M206 54L212 66L206 74ZM262 54L256 66L262 74Z', '#4B4F54') + p('M208 92Q214 78 234 84Q254 78 260 92Q256 112 234 116Q212 112 208 92Z', '#D3D6D8') + p('M220 68Q234 60 248 68L240 88H228Z', '#6B7177') + eye(221) + eye(247) + p('M227 96H241L234 104Z', '#17130F') + l('M234 104V109M234 109Q228 113 224 110M234 109Q240 113 244 110', '#17130F', 2) + p('M216 116Q234 132 252 116L248 156H220Z', '#C2C6C9') + rock(16, 270, 150, p('M268 154Q304 154 306 124Q286 122 272 140Z', '#777D83'), d=1)) + blades(172, '#C98B3E', 66, 16, 34)
def ripples():
    ring = ''.join(A('ring', '<ellipse cx="196" cy="86" rx="110" ry="74" fill="none" stroke="#F3E3C4" stroke-width="2.4"/>', d=6, w=-i * 1.2, s='transform-origin:196px 86px') for i in range(5))
    body = p('M176 34Q184 14 208 18Q226 24 222 44Q236 60 230 84Q226 104 208 114Q196 122 200 134Q208 144 216 136Q218 130 212 128Q220 122 226 130Q230 146 214 152Q190 154 186 134Q184 116 194 102Q176 92 182 68Q190 54 188 48L156 52Q152 46 158 42Z', '#D56A27')
    return bg('#1D3A4A') + ring + bob(0, 7, body, ''.join(l(f'M{x} {y}q12 5 {w_} 0', '#F6B26B', 2.4) for x, y, w_ in ((186, 62, 40), (182, 74, 46), (184, 86, 42), (192, 98, 30), (190, 112, 16))), p('M228 62Q250 62 246 86Q234 90 229 82Z', '#F6B26B'), rock(12, 230, 74, l('M232 68L245 66M232 74L246 76M231 80L244 86', '#D56A27', 1.8), d=.4), p('M192 18L196 6L204 16L212 8L214 22Z', '#F6B26B'), c(194, 34, 4, '#fff'), c(193, 34, 2, '#17130F'), d=3.4) + M(-120, 0, l('M0 172' + 'h30q3 -4 6 0q2 -22 4 0q2 20 4 0q2 -30 4 0q2 28 4 0q2 -26 4 0q2 18 4 0q3 -6 6 0h54' * 5, '#F3E3C4', 2.4), d=5) + ''.join(M(6, -190, c(x, 188, q, '#7FB3C4'), d=7, w=-w, k='rise') for x, q, w in ((60, 3, 0), (88, 5, 2), (300, 4, 4), (322, 2.6, 1), (274, 3, 5.5)))
def deeppig():
    pig = p('M-52 6Q-52 -34 0 -36Q50 -36 58 -2Q56 34 4 38Q-46 38 -52 6Z', '#F1A7B2') + p('M-34 -26L-40 -46L-20 -34Z', '#D97C8C') + p('M-10 -34L-8 -54L8 -36Z', '#D97C8C') + e(-50, 4, 11, 14, '#E58A9A') + e(-53, 0, 2.4, 4, '#A34A5E') + e(-47, 0, 2.4, 4, '#A34A5E') + c(-28, -8, 4.4, '#fff') + c(-29, -8, 2.4, '#241812') + l('M-34 18Q-26 24 -18 18', '#A34A5E', 2.4) + rock(18, 54, 0, p('M54 -2Q78 -30 90 -22Q80 0 90 22Q76 30 54 4Z', '#D97C8C'), d=.5) + rock(20, 4, 20, p('M-4 18Q12 48 32 46Q28 24 16 16Z', '#D97C8C'), d=.6) + p('M6 -36Q22 -58 36 -46Q36 -32 28 -28Z', '#D97C8C')
    teeth = rock(-13, 34, 0, p('M-26 -6Q-26 -30 4 -30Q34 -30 34 -6Z', '#C5434F') + ''.join(r(-24 + i * 9.4, -9, 8.4, 10, '#fff', 2) for i in range(6)), d=.32) + rock(13, 34, 0, p('M-26 8Q-24 28 4 28Q34 28 34 8Z', '#C5434F') + ''.join(r(-24 + i * 9.4, 1, 8.4, 10, '#fff', 2) for i in range(6)), d=.32)
    return bg('#0E2E44') + r(0, 0, 360, 60, '#164460') + p('M40 0H80L40 120H-20ZM180 0H230L210 140H140Z', '#fff').replace('/>', ' opacity=".05"/>') + p('M0 190V170Q40 158 80 172T170 168T270 176T360 164V190Z', '#0A1F2E') + ''.join(rock(8, x, 178, l(f'M{x} 178q-8 -16 0 -30t0 -30', '#1F6E5A', 5), d=3, w=-x % 3) for x in (24, 40, 318, 336)) + bob(-16, 8, g('translate(126 88)', pig), d=2.6) + bob(-26, -8, g('translate(276 92)', teeth), d=1.9) + ''.join(M(8, -190, f'<circle cx="{x}" cy="190" r="{q}" fill="none" stroke="#8CC3D8" stroke-width="1.6"/>', d=5, w=-w, k='rise') for x, q, w in ((62, 4, 0), (72, 2.6, .7), (56, 6, 1.6), (222, 3, 2.4), (230, 5, 3.6), (330, 4, 1.2)))
def orchidspine():
    vert = lambda y, s: g(f'translate({180 + 14 * math.sin(y / 34):.0f} {y}) scale({s})', p('M-12 -8H12Q9 0 12 8H-12Q-9 0 -12 -8Z', '#EDE6D6'), p('M-11 -3Q-26 -10 -34 0Q-26 4 -11 4ZM11 -3Q26 -10 34 0Q26 4 11 4Z', '#DDD3BE'), e(0, 0, 4, 3, '#B9AC92'))
    pet = lambda t, L, w_, f: g(f'rotate({t})', p(f'M0 0Q-{w_} -{L * .5:.0f} 0 -{L}Q{w_} -{L * .5:.0f} 0 0Z', f))
    orch = lambda x, y, s, t, f, w: g(f'translate({x} {y})', A('bloom', g(f'rotate({t}) scale({s})', pet(0, 30, 13, f), pet(125, 30, 13, f), pet(-125, 30, 13, f), pet(62, 27, 20, '#F7EDF4'), pet(-62, 27, 20, '#F7EDF4'), p('M-7 2Q-14 18 0 22Q14 18 7 2Z', '#B5406F'), c(0, 2, 4, '#F6C945')), d=7, w=-w))
    lf = l('M180 188Q120 186 84 150M180 188Q246 184 286 146', '#4E8F6A', 9)
    return lf + ''.join(vert(y, .78 + y * .0024) for y in range(18, 180, 20)) + l('M216 60Q252 48 268 66M150 98Q106 80 84 98M214 122Q262 108 282 124M158 40Q124 22 100 34', '#6FA688', 3.4) + orch(272, 72, 1, 14, '#E3B9D6', 0) + orch(80, 104, 1.1, -16, '#D79AC4', 2) + orch(288, 130, .8, 24, '#E3B9D6', 4) + orch(96, 38, .85, -10, '#D79AC4', 5.4)
def catbolt():
    cat_ = p('M-26 22Q-32 -4 -18 -14L-22 -34L-10 -26Q0 -29 10 -26L22 -34L18 -14Q32 -4 26 22Z', '#C98A4B') + l('M-6 -24v6M0 -26v7M6 -24v6M-26 6h8M26 6h-8M-26 14h9M26 14h-9', '#7E4E22', 2.6) + c(-8, -11, 2.8, '#17130F') + c(8, -11, 2.8, '#17130F') + p('M-3 -6H3L0 -3Z', '#D9576A') + e(0, 14, 13, 9, '#F3E1C4') + l('M24 18Q44 16 40 -4', '#C98A4B', 7)
    return A('flash', p('M196 0L150 60H176L146 112L214 48H186L222 0Z', '#FFD23F'), d=5) + r(36, 118, 288, 46, '#F6F2E8', 8) + r(28, 84, 14, 96, '#8E5F3C', 3) + r(318, 100, 14, 80, '#8E5F3C', 3) + p('M52 118Q56 96 92 98Q130 98 132 118Z', '#fff') + A('jolt', p('M98 120Q110 96 178 100Q280 92 320 122V160H98Z', '#2B8496'), l('M150 104Q146 130 160 158M220 100Q214 130 230 158M278 104Q272 130 286 158', '#1F6778', 3), d=5, s='transform-origin:200px 160px') + p('M72 104Q74 84 92 84T112 104Q92 112 72 104Z', '#2A1F1B') + A('catdrop', g('translate(108 72)', cat_), d=5) + A('puff', c(66, 92, 9, '#A9C46A'), c(54, 86, 7, '#BFD486'), c(48, 96, 6, '#A9C46A'), d=5, s='transform-origin:78px 94px') + l('M20 180H340', K, 3)
def wormmecha():
    worm = rock(7, 118, 104, l('M118 106Q106 96 116 86T114 64Q114 54 124 54', '#F4D9C6', 11) + l('M112 92h9M110 80h9M112 70h8', '#D9A58C', 1.8) + c(125, 53, 1.8, '#17130F') + r(114, 44, 18, 5, '#C5483A', 2), d=1.1)
    leg = lambda x, w: bob(0, -9, r(x, 134, 18, 30, '#7C8D96', 4) + r(x - 5, 162, 30, 11, '#4B5B64', 4), d=.8, w=-w)
    robot = leg(88, 0) + leg(132, .8) + r(68, 40, 100, 98, '#A9BAC2', 16) + r(84, 14, 68, 32, '#C3D0D6', 9) + r(92, 22, 52, 14, '#17242B', 5) + bob(24, 0, c(104, 29, 4, '#57E0C0'), d=1.6) + c(118, 82, 34, '#22333C') + worm + l('M100 108L92 96M136 108L146 94', '#F2C14E', 4) + c(92, 95, 4, '#C5483A') + c(146, 93, 4, '#C5483A') + '<circle cx="118" cy="82" r="34" fill="none" stroke="#5E7480" stroke-width="5"/>' + l('M98 66Q104 56 114 54', '#fff', 3) + rock(16, 166, 62, l('M166 62L200 78', '#7C8D96', 13) + l('M200 78L216 70M200 78L214 88', '#4B5B64', 6), d=1.2) + l('M70 62L46 92', '#7C8D96', 13) + c(44, 96, 9, '#4B5B64') + A('tw', c(78, 8, 3, '#C5483A'), d=.8) + l('M84 20L78 10', '#4B5B64', 3)
    fish = lambda x, y: g(f'translate({x} {y})', p('M-26 0Q-10 -15 12 -6L26 -15V15L12 6Q-10 15 -26 0Z', '#F0795A'), l('M-8 -7Q-4 0 -8 7M0 -8Q4 0 0 8M8 -7Q12 0 8 7', '#FBD0BE', 2.2), c(-18, -2, 2, '#17130F'))
    return bob(7, 0, robot, d=1.6) + r(236, 92, 110, 8, '#8E5F3C', 2) + r(236, 146, 110, 8, '#8E5F3C', 2) + r(236, 62, 6, 112, '#6B4526') + r(340, 62, 6, 112, '#6B4526') + fish(268, 78) + fish(314, 78) + fish(268, 132) + fish(314, 132) + r(252, 34, 78, 24, '#C5483A', 3) + '<text x="291" y="51" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">三文鱼</text>' + l('M20 175H350', K, 3)
def nodeer():
    eyes = lambda x, y, w: A('peek', c(x, y, 2.6, '#E9F2D0'), c(x + 11, y, 2.6, '#E9F2D0'), d=9, w=-w)
    hoof = lambda x, y, t: g(f'translate({x} {y}) rotate({t}) scale(.9)', p('M-1 0Q-7 -2 -6 -9Q-1 -8 -1 0ZM1 0Q7 -2 6 -9Q1 -8 1 0Z', '#9FB0BC'))
    return bg('#0F1822') + p('M0 128Q100 116 200 128T360 122V190H0Z', '#1B2733') + ''.join(p(f'M{x} {y}l16 34h-32Z M{x} {y + 18}l20 40h-40Z', '#0A1118') for x, y in ((22, 66), (58, 80), (300, 62), (338, 78), (264, 84))) + A('glow', p('M176 40L252 174Q176 190 100 174Z', '#FFE9A8'), d=5, s='--o:.34') + e(176, 168, 74, 13, '#E3DDC4') + r(174, 34, 4, 134, '#3C4B56') + l('M176 36Q176 24 192 26', '#3C4B56', 4) + p('M182 26H204L198 36H188Z', '#FFE9A8') + ''.join(hoof(x, y, t) for x, y, t in ((128, 170, 70), (146, 174, 66), (162, 168, 70), (184, 174, 74), (202, 169, 70), (220, 173, 78))) + eyes(44, 112, 0) + eyes(290, 108, 3) + eyes(320, 120, 6) + eyes(86, 120, 5) + snow(24, 14)
def lantern():
    shp = [p('M-20 14Q-22 -4 -8 -8L-10 -20L-2 -14H8L16 -20L14 -6Q22 2 18 14Z', '#5C1F16'), p('M-20 0Q-6 -13 10 -4L20 -11V11L10 4Q-6 13 -20 0Z', '#5C1F16'), l('M-8 16H12M2 16V6M-6 -14L6 4M-10 -10L-2 -18', '#5C1F16', 5), p('M-22 2L18 -10L22 -6L6 2L10 14L4 14L-4 5L-14 8Z', '#5C1F16'), p('M8 -16A16 16 0 1 0 14 10A13 13 0 1 1 8 -16Z', '#5C1F16'), p('M-15 -6Q-14 14 0 14T15 -6ZM-8 14H8V18H-8Z', '#5C1F16') + l('M-6 -10q-4 -5 0 -9M4 -10q-4 -5 0 -9', '#5C1F16', 2.4)]
    go = ''.join(g(f'translate({i * 58} 96)', s) for i, s in enumerate(shp + shp + shp[:1]))
    ring = l('M108 48H252M112 150H248', '#C98B2E', 7)
    return A('glow', e(180, 98, 150, 88, '#F6B84A'), d=4, s='--o:.3') + l('M180 0V24', '#C98B2E', 3) + p('M140 26H220L252 48H108Z', '#8E2F1C') + p('M108 48H252V150H108Z', '#FFD98A') + A('glow', e(180, 100, 50, 44, '#FFF6DA'), d=1.7, s='--o:.9') + '<clipPath id="lan"><path d="M110 50H250V148H110Z"/></clipPath><g clip-path="url(#lan)">' + M(-348, 0, go, d=22, fx=0)  + '</g>' + l('M144 50V148M216 50V148', '#8E2F1C', 4) + l('M110 50V148M250 50V148', '#8E2F1C', 6) + ring + p('M112 154H248L232 166H128Z', '#8E2F1C') + rock(6, 180, 166, l('M180 166V174M174 174V190M180 174V190M186 174V190', '#C5432F', 3), d=2.4) + ''.join(rock(8, x, 48, l(f'M{x} 48V66', '#C98B2E', 2) + c(x, 70, 4, '#C5432F'), d=2) for x in (102, 258))
def ufowhale():
    whale = p('M-66 4Q-62 -30 -14 -32Q36 -32 52 -4Q62 -2 70 -22Q74 -34 88 -34Q86 -22 78 -16Q92 -12 96 -2Q82 2 72 -2Q58 34 4 36Q-56 36 -66 4Z', '#4F7896') + p('M-64 10Q-30 24 24 20Q50 16 60 6Q46 34 4 36Q-52 36 -64 10Z', '#D7E4EA') + c(-42, 0, 3, '#17130F') + l('M-58 12Q-44 16 -34 10', '#33566F', 2.4) + p('M-14 20Q-8 44 14 44Q12 28 4 20Z', '#33566F')
    bar = lambda x, y, s=1: g(f'translate({x} {y}) scale({s})', p('M-7 5L-3 -6H3L7 5Z', '#E9E0CC'), l('M-3 -6L-4 5M3 -6L4 5', '#B5A98C', 1.4), e(0, -6, 3, 1.6, '#5C5240'))
    stay = ''.join(bar(x, y, s) for x, y, s in ((-20, -30, 1), (24, -26, .9), (46, -8, .8)))
    off = ''.join(M(x2, y2, g(f'translate({180 + x} {118 + y})', bar(0, 0, s)), d=6, w=-w, k='shed') for x, y, s, x2, y2, w in ((-36, -26, 1, -70, 60, 0), (-4, -33, 1.1, -30, 90, 1.4), (10, -31, .9, 60, 84, 2.6), (36, -18, 1, 90, 60, 3.8), (-52, -12, .8, -90, 64, 5)))
    ship = p('M136 34Q140 6 180 6T224 34Z', '#BFE8E4') + A('tw', c(168, 24, 6, '#5BBF6E'), c(192, 24, 6, '#5BBF6E'), d=6) + ''.join(c(x, 23, 1.5, '#17130F') for x in (166, 170, 190, 194)) + p('M96 40Q180 18 264 40Q240 60 180 60T96 40Z', '#8C949C') + ''.join(A('tw', c(x, y, 4, f), d=1.2, w=-i * .3) for i, (x, y, f) in enumerate(((124, 42, '#F6C945'), (152, 48, '#2BE36B'), (180, 50, '#F6C945'), (208, 48, '#2BE36B'), (236, 42, '#F6C945'))))
    arm = rock(9, 236, 50, l('M236 50L262 82L236 100', '#5E666E', 5) + r(222, 95, 22, 9, '#C98B2E', 2) + ''.join(l(f'M{x} 104v7', '#F3EEE4', 2.4) for x in range(224, 244, 4)), d=.5)
    return bg('#1A2438') + stars(50, 22, 150) + A('glow', p('M140 56H220L290 190H70Z', '#BFF5E0'), d=3, s='--o:.4') + M(0, 7, g('translate(180 118)', whale, stay), d=3, k='bob') + off + arm + bob(0, -4, ship, d=2.4) + p('M0 176Q30 168 60 176T120 176T180 176T240 176T300 176T360 176V190H0Z', '#2F5F80')
def notesheep():
    wool = ''.join(c(x, y, 14, '#F6F1E4') for x, y in ((-20, -6), (-8, -16), (8, -17), (22, -8), (24, 6), (10, 12), (-8, 12), (-22, 8), (0, 0)))
    legs = lambda xs: ''.join(rock(16, x, 16, l(f'M{x} 16V34', '#3A332E', 5), d=.7, w=-(i % 2) * .7) for i, x in enumerate(xs))
    sheep = legs((-14, -4, 10, 20)) + wool + p('M24 -26Q46 -30 50 -14Q52 0 38 2Q26 0 24 -26Z', '#3A332E') + e(24, -22, 8, 4, '#3A332E', -28) + c(40, -16, 2.2, '#fff') + r(-10, -30, 20, 5, '#D9443A', 1)
    pile_ = ''.join(r(-20 + (i % 3) * 3 - 3, -4 - i * 7, 40, 6, f, 1) for i, f in enumerate(('#F3EEE4', '#7FA6C6', '#F3EEE4', '#E9B44A', '#F3EEE4', '#C5746A', '#F3EEE4', '#8FB37A', '#F3EEE4')))
    me = legs((-7, 7)) + p('M-15 20Q-16 -22 0 -24T15 20Z', '#2F5F80') + c(0, -35, 10, '#F0D2BE') + p('M-11 -34Q-12 -48 0 -48T11 -36Q0 -42 -11 -34Z', '#2A1F1B') + g('translate(24 2)', pile_) + l('M4 -8L18 2H42', '#2F5F80', 7)
    lamp = lambda x: l(f'M{x} 150V72Q{x} 62 {x + 12} 62', '#4B4038', 4) + A('lampon', c(x + 14, 66, 22, '#FFE9A8').replace('/>', ' opacity=".35"/>'), c(x + 14, 66, 6, '#FFF1C2'), d=16)
    tree = lambda x, s: g(f'translate({x} 150) scale({s})', r(-4, -46, 8, 46, '#5C4A3A'), rock(2, 0, -40, c(0, -62, 26, '#5E8A56'), c(-18, -48, 18, '#527A4C'), c(18, -50, 19, '#6B9A60'), d=4))
    back = ''.join(g(f'translate({o} 0)', r(20, 84, 74, 66, '#B5806A'), ''.join(r(a, b_, 9, 11, '#F2DDA8') for a in (30, 48, 66, 80) for b_ in (94, 116)), tree(130, 1), r(168, 100, 60, 50, '#A8745E'), p('M184 150V122Q198 108 212 122V150Z', '#5C3A2E'), lamp(252), tree(312, .9)) for o in (0, 360))
    return bg('#F2C9A0') + c(300, 40, 17, '#F2795A') + M(-360, 0, back, d=26) + r(0, 150, 360, 40, '#8A7A6C') + A('night', r(0, 0, 360, 190, '#141C38'), d=32, s='--o:.62') + bob(0, -3, g('translate(212 146)', sheep), d=.7) + bob(0, -3, g('translate(106 146)', me), d=.7, w=-.35)

# ─── summer 2026 ───
def hedeer():
    """Stop, says the sign, and the deer has stopped; the small bird has things to do."""
    tree = r(300, 40, 16, 96, '#6B4A32') + A('nod', c(278, 40, 34, '#4E8C4A') + c(318, 30, 40, '#5C9C52') + c(346, 52, 30, '#467F44') + c(300, 60, 26, '#6BAA5C'), d=6)
    sign = r(66, 50, 6, 96, '#8C9499') + p('M52 20H86L104 38V66L86 84H52L34 66V38Z', '#fff') + p('M53 24H85L100 39V65L85 80H53L38 65V39Z', '#C9302C') + '<text x="69" y="60" font-size="20" font-weight="800" text-anchor="middle" fill="#fff" font-family="Bricolage Grotesque, Arial, sans-serif">STOP</text>'
    leg = lambda x, f: r(x, 128, 6, 38, f) + r(x, 160, 6, 6, '#3A2618')
    deer = leg(168, '#8D5C36') + leg(222, '#8D5C36') + p('M150 118Q150 98 178 98H222Q244 98 242 122Q240 138 220 136H172Q152 136 150 118Z', '#B87B4A') + p('M170 134Q196 142 226 133Q220 140 196 140Q176 140 170 134Z', '#EFD9BC') + ''.join(c(x, y, 2.4, '#F2E2C8') for x, y in ((182, 106), (194, 110), (206, 105), (218, 110), (230, 106), (200, 119), (214, 120), (188, 119))) + leg(160, '#A66C40') + leg(230, '#A66C40') + rock(10, 242, 108, p('M238 104Q252 98 252 110Q248 118 240 114Z', '#fff'), d=.5)
    head = rock(4, 158, 108, p('M150 114C146 96 146 84 152 74H168C170 88 172 98 178 106Z', '#B87B4A') + p('M168 70Q190 58 192 64Q190 76 170 78ZM150 70Q132 56 128 62Q132 76 150 78Z', '#A66C40') + p('M146 74Q146 58 159 58T172 74Q172 92 160 98Q147 92 146 74Z', '#C68A57') + p('M152 88Q159 82 167 88Q166 98 160 99Q153 98 152 88Z', '#EFD9BC') + e(160, 91, 4, 3, '#2A1A12') + A('blink', c(151, 76, 2.8, '#1C120C') + c(168, 76, 2.8, '#1C120C'), d=4.5, s='transform-origin:160px 76px'), d=3.4)
    bird = along('M330 168Q318 150 306 168Q294 150 282 168Q270 152 258 168', e(0, -6, 8, 6, '#8A5A3A') + c(-7, -12, 4.6, '#6E452B') + p('M-11 -12L-17 -10L-11 -9Z', '#E3A23B') + p('M6 -8L18 -13L10 -3Z', '#6E452B') + l('M-2 -1V4M3 -1V4', '#3A2618', 1.4) + c(-8, -13, 1, '#fff'), d=5)
    return bg('#BFE0EC') + cloud(200, 34, .6) + p('M0 118Q120 104 220 112T360 108V190H0Z', '#8DBB63') + tree + p('M0 154H360V190H0Z', '#8E9499') + r(0, 150, 360, 6, '#C9CDCF') + l('M12 176H58M92 176H138M172 176H218M252 176H298', '#EDEFF0', 3) + sign + deer + head + bird
def fishcry():
    """A fish cries on the stones until there is a sea."""
    rnd = random.Random(27); stones = ''.join(e(rnd.randint(0, 360), rnd.randint(150, 192), rnd.randint(14, 32), rnd.randint(9, 17), rnd.choice(['#8C8378', '#A79C8E', '#6F675E', '#BBB0A1'])) for _ in range(40))
    fish = p('M112 108C132 70 206 62 244 96L282 70Q288 104 284 140L244 114C206 148 136 146 112 108Z', '#E9762B') + p('M112 108C134 124 200 130 244 106L240 114C206 148 136 146 112 108Z', '#F7B074') + p('M176 74Q200 48 216 78Z', '#C9561A') + l('M190 92q8 14 0 30M208 92q7 12 0 26M174 92q9 16 0 34', '#C9561A', 2.4) + c(142, 98, 9, '#fff') + c(143, 101, 4.6, '#1B1512') + l('M131 86L149 90', '#8A3610', 3.4) + p('M113 112Q124 106 131 118Q122 128 115 120Z', '#6E1F14')
    tears = ''.join(A('shed', p(f'M{x} {y}q-6 9 0 12q6 -3 0 -12Z', '#8FD3F0'), d=1.5, w=-i * .3, s=f'--x:{dx}px;--y:{70}px') for i, (x, y, dx) in enumerate(((140, 106, -26), (147, 108, -6), (136, 104, -44), (150, 106, 14), (143, 108, -14))))
    wave = lambda y, f, o: p(f'M-60 {y}' + 'q15 -9 30 0t30 0' * 8 + 'V230H-60Z', f).replace('/>', f' opacity="{o}"/>')
    sea = M(0, -52, bob(14, 0, wave(196, '#2B7FA8', .85), d=3) + bob(-14, 0, wave(206, '#1B5F86', .9), d=4), d=9, k='push')
    return bg('#F2D9B8') + c(306, 38, 20, '#F7A35C') + p('M0 130Q90 118 180 128T360 122V190H0Z', '#C9B394') + stones + bob(0, -5, fish, d=.35) + tears + sea
def pots():
    """Five, six, seven, eight, nine pots in the cupboard, breathing."""
    def pot(x, y, w, h, f, dk, d, lid=True):
        k = w / 2
        return g(f'translate({x} {y})', A('breathe', (rock(5, k, 0, p(f'M{-k} {-h}Q0 {-h - w * .34:.0f} {k} {-h}Z', dk) + c(0, round(-h - w * .2), 4, '#1F1B19'), d=d / 2) if lid else e(0, -h, k, 5, '#1F1B19')) + p(f'M{-k} {-h}H{k}V-8Q{k} 0 {k - 9} 0H{-k + 9}Q{-k} 0 {-k} -8Z', f) + r(-k - 9, -h + 7, 9, 6, dk, 3) + r(k, -h + 7, 9, 6, dk, 3) + r(-k + 6, -h + 6, 5, h - 18, '#fff', 2.5).replace('/>', ' opacity=".35"/>') + ''.join(e(i * w * .17, -h * .52, 2.6, 3.4, '#1F1B19') for i in (-1, 1)) + e(0, -h * .26, w * .07, 3.6, '#1F1B19'), d=d, s='transform-origin:0 0'),
                 ''.join(M(q, -17, c(0, round(-h - w * .3), 3.4, '#fff', .55), d=d, w=-d * i / 2, k='rise') for i, q in enumerate((-9, 8))))
    pan = g('translate(300 168)', A('breathe', p('M-36 -16H30Q28 0 12 0H-20Q-34 0 -36 -16Z', '#2B2E33') + r(28, -17, 40, 7, '#17191C', 3) + e(-12, -9, 2.4, 3, '#E8E4DA') + e(6, -9, 2.4, 3, '#E8E4DA'), d=2.2, s='transform-origin:0 0'))
    shelf = r(0, 0, 360, 190, '#5A3D28') + r(12, 10, 336, 170, '#38251A') + r(12, 86, 336, 8, '#7A5538') + r(12, 168, 336, 12, '#7A5538')
    return shelf + pot(62, 86, 58, 34, '#C8402E', '#8E2519', 2.6) + pot(142, 86, 46, 26, '#D9D5CC', '#9B968B', 2) + pot(214, 86, 62, 40, '#3E7CA6', '#22536F', 3.1) + pot(298, 86, 50, 30, '#E3A83A', '#A87416', 2.3) + pot(70, 168, 74, 46, '#4C8A63', '#2C5E40', 3.4) + pot(160, 168, 60, 34, '#8E8B94', '#5C5963', 2.5) + pot(230, 168, 44, 40, '#D98A9A', '#A6566A', 1.9) + pan
def ashroach():
    """The open car park, no lamps, only the moon, and two very shiny guests at a cigarette end."""
    def bug(w): return A('shiver', e(0, 0, 25, 11, '#2A1610') + p('M-20 -6Q0 -14 23 -3Q6 1 -20 -6Z', '#8A5230') + l('M-22 0H22', '#120804', 1.4) + c(26, 0, 7, '#1C0E08') + c(29, -3, 1.6, '#F5E7C8') + ''.join(l(f'M{x} {8 * m}l{q} {11 * m}l{-5} {5 * m}', '#1C0E08', 2.4) for x, q in ((-13, -7), (0, -2), (12, 6)) for m in (-1, 1)) + rock(8, 30, 0, l('M31 -3Q48 -18 62 -12M31 3Q50 10 60 20', '#1C0E08', 1.8), d=.4), d=.14, w=w)
    cars = p('M8 96Q10 78 26 76L40 62H84L100 76Q120 78 120 96Z', '#22334C') + p('M44 66H82L93 76H34Z', '#3C567A') + c(34, 96, 10, '#0B1018') + c(96, 96, 10, '#0B1018') + g('translate(236 4)', p('M8 92Q10 74 26 72L40 58H84L100 72Q120 74 120 92Z', '#2C2A44') + p('M44 62H82L93 72H34Z', '#4A4870') + c(34, 92, 10, '#0B1018') + c(96, 92, 10, '#0B1018'))
    butt = r(160, 134, 26, 10, '#E8A54B', 3) + r(184, 134, 22, 10, '#F4F1EA', 2) + A('ember', c(207, 139, 5, '#FF6A2B'), d=1.4) + M(8, -46, l('M209 130q-7 -9 0 -18t0 -18', '#C9D3E0', 2.4), d=3.4, k='rise')
    return bg('#101B30') + stars(20, 5, 50) + c(182, 32, 17, '#FFF3CF') + c(182, 32, 32, '#FFF3CF', .14) + p('M0 98H360V190H0Z', '#2A3547') + p('M140 98H226L292 190H76Z', '#3C4A60') + l('M22 190L74 104M338 190L286 104', '#8D9AAF', 3) + cars + butt + bob(7, 0, g('translate(112 152) rotate(-14)', bug(0)), d=.7) + bob(-7, 0, g('translate(258 152) scale(-1 1) rotate(-14)', bug(-.1)), d=.6)
def bagshoes():
    """Zhenjiang in the snow, two plastic bags over the shoes."""
    def step(w): return A('step', p('M-22 -70H12L14 -8Q40 -8 42 8V14H-22Z', '#33415C') + p('M-28 -44Q-6 -54 18 -44L20 -10Q46 -12 50 8Q50 18 42 18H-24Q-32 18 -28 6Z', '#F7F9FA').replace('/>', ' opacity=".88"/>') + l('M-26 -40Q-4 -48 18 -40M-20 -26L-16 4M4 -30L6 0M22 0Q34 2 42 12', '#AEBBC3', 2) + p('M-10 -46L-20 -58L-4 -52L8 -60L4 -46Z', '#EAF0F2') + '<text x="-4" y="-14" font-size="13" font-weight="700" fill="#D5402F" text-anchor="middle" transform="rotate(-4)">谢谢</text>', d=1.6, w=w)
    roofs = p('M0 74L20 58H96L120 74ZM136 66L152 50H226L246 66ZM262 76L280 58H350L372 76Z', '#4C5563') + p('M0 70L20 52H96L120 70Q60 60 0 70ZM136 62L152 44H226L246 62Q190 52 136 62ZM262 72L280 52H350L372 72Q316 62 262 72Z', '#fff') + r(8, 74, 104, 60, '#C8CDD2') + r(144, 66, 94, 68, '#B9C0C7') + r(270, 76, 94, 58, '#C8CDD2') + r(174, 92, 32, 42, '#F2B354') + r(36, 88, 18, 20, '#F2C878') + r(306, 90, 18, 20, '#F2C878')
    prints = ''.join(e(x, y, 13, 4.500, '#B9C9D4') for x, y in ((24, 168), (66, 176), (104, 166)))
    return bg('#8FA2B4') + roofs + p('M0 128Q90 120 180 128T360 124V190H0Z', '#EDF3F6') + prints + g('translate(176 154)', step(0)) + g('translate(236 162)', step(-.8)) + snow(46, 12)
def halftv():
    """Black and white on the left, colour on the right, split down the middle; the ticker runs along the bottom."""
    def scene(sky, hill, sun, wall, roof, coat, skin): return r(66, 28, 228, 124, sky) + c(268, 50, 13, sun) + p('M66 116Q120 82 180 110T294 100V152H66Z', hill) + r(226, 92, 52, 44, wall) + p('M218 94L252 68L286 94Z', roof) + r(246, 110, 14, 26, roof) + bob(0, -4, g('translate(30 0)', c(150, 78, 20, skin) + p('M129 76Q130 54 150 54T171 76Q160 64 150 66Q138 64 129 76Z', '#1E1A1A') + c(143, 80, 2.4, '#1E1A1A') + c(158, 80, 2.4, '#1E1A1A') + l('M145 88q6 5 12 0', '#1E1A1A', 2) + p('M116 140Q118 102 150 102T184 140Z', coat)), d=1.2)
    grey = scene('#C9C9C9', '#7E7E7E', '#F2F2F2', '#DCDCDC', '#565656', '#3C3C3C', '#BDBDBD'); col = scene('#7CC7EE', '#5CB04E', '#FFD23F', '#FFF1D6', '#E5432D', '#E0398B', '#F2C39B')
    tick = M(-228, 0, ''.join(r(294 + i * 38, 145, 26, 5, '#fff', 2) for i in range(12)), d=7, fx=0)
    return ('<defs><clipPath id="tva"><path d="M66 28H180V152H66Z"/></clipPath><clipPath id="tvb"><path d="M180 28H294V152H180Z"/></clipPath><clipPath id="tvc"><path d="M66 28H294V152H66Z"/></clipPath></defs>' + bg('#D9C6A8') + r(0, 158, 360, 32, '#8A5F3C') + l('M150 18L122 -6M210 18L238 -6', '#2A2A2E', 3) + r(50, 14, 260, 152, '#2A2A2E', 12) + r(62, 24, 236, 132, '#0E0E10', 6)
            + f'<g clip-path="url(#tva)">{grey}' + ''.join(A('flick', r(66, y, 114, 1.6, '#fff', 0).replace('/>', ' opacity=".35"/>'), d=.5, w=-y / 90) for y in range(32, 150, 13)) + f'</g><g clip-path="url(#tvb)">{col}</g><g clip-path="url(#tvc)">{r(66, 141, 114, 11, "#2B2B2B")}{r(180, 141, 114, 11, "#D8261C")}{tick}</g>' + r(76, 34, 26, 11, '#fff', 2) + r(179, 28, 2, 124, '#0E0E10') + r(82, 166, 20, 12, '#2A2A2E') + r(258, 166, 20, 12, '#2A2A2E'))
def wheelrain():
    """High up at night: is it a cheap suitcase on the paving stones, or is it raining?"""
    q = random.Random(3); win = ''.join(r(x, y, 7, 9, '#FFD98A').replace('/>', f' opacity="{q.uniform(.4, 1):.2f}"/>') for x in range(14, 350, 15) for y in range(44, 140, 17) if q.random() < .22)
    tower = lambda x, y, w: r(x, y, w, 190 - y, '#1A2A44')
    rain = ''.join(M(-26, 210, l(f'M{x} -20l-3 22', '#9FC0E4', 1.6), d=q.uniform(.6, 1.1), w=-q.uniform(0, 1), fx=0, fy=-10) for x in range(0, 390, 11))
    case = r(-20, -58, 40, 50, '#D8513F', 6) + l('M-10 -52V-14M0 -52V-14M10 -52V-14', '#A9342A', 2.6) + l('M-8 -58V-84H8V-58', '#C9CED6', 3) + ''.join(spin(x, -4, c(x, -4, 6, '#101318') + l(f'M{x - 4} -4H{x + 4}', '#8E97A3', 2), d=.5) for x in (-13, 13))
    stones = ''.join(p(f'M{x} 168h26q3 0 3 4v5h-32v-5q0 -4 3 -4Z', f) for x, f in zip(range(0, 360, 32), ['#5C6B80', '#6B7A90'] * 6))
    return bg('#22375A') + tower(0, 60, 70) + tower(78, 34, 58) + tower(144, 74, 60) + tower(210, 24, 64) + tower(282, 52, 78) + win + rain + r(0, 160, 360, 30, '#3A475A') + stones + M(400, 0, A('shiver', g('translate(0 166) rotate(14)', case), d=.12), d=8, fx=-50) + ''.join(A('ring', f'<ellipse cx="{x}" cy="182" rx="11" ry="3" fill="none" stroke="#9FC0E4" stroke-width="1.500"/>', d=1.3, w=-x / 80, s=f'transform-origin:{x}px 182px') for x in (40, 118, 190, 262, 330))
def pingpong():
    """Half past one in the park under the lamp, four people of a certain age."""
    def man(x, m, shirt, trousers, hair, w): return g(f'translate({x} 156) scale({m} 1)', l('M-4 -34L-9 0M4 -34L11 0', trousers, 9) + l('M-12 2H-4M8 2H17', '#15171B', 5) + p('M-12 -36L-10 -70Q0 -78 11 -70L13 -36Z', shirt) + c(1, -84, 9.500, '#E2B48E') + p('M-9 -84Q-10 -96 1 -96T11 -86Q4 -91 -9 -84Z', hair) + l('M-7 -64L-16 -48', shirt, 7) + rock(26, 8, -64, l('M8 -64L25 -56', shirt, 7) + l('M25 -56L32 -62', '#E2B48E', 5) + e(39, -69, 8, 9.500, '#D8303A', 20), d=.55, w=w))
    trees = p('M22 160Q34 100 20 44L40 40Q46 100 44 160Z', '#6E5324') + p('M300 160Q312 100 340 30L356 40Q328 104 322 160Z', '#2F2716') + ''.join(c(x, y, z, f) for x, y, z, f in ((10, 22, 34, '#2C3B1E'), (52, 10, 30, '#3B4C22'), (90, 0, 26, '#26331A'), (350, 10, 40, '#1E2A17'), (300, 2, 30, '#26331A')))
    lamp = r(196, 20, 4, 90, '#8C9298') + c(198, 18, 6, '#F4FBFF') + c(198, 18, 24, '#DCEFFF', .2) + p('M198 18L64 176H332Z', '#CFE4F2').replace('/>', ' opacity=".12"/>')
    table = p('M126 108H234L258 126H102Z', '#2F6FC4') + p('M102 126H258V132H102Z', '#1D4A88') + l('M180 108V126', '#fff', 1.4) + l('M114 117H246', '#fff', 1.2) + p('M178 98H183V122H178Z', '#E8EEF2') + l('M124 132L134 164M236 132L226 164', '#8C9298', 5)
    ball = along('M104 92Q142 70 160 116Q200 62 256 92Q214 70 200 116Q160 62 104 92', c(0, 0, 4, '#fff'), d=1.9)
    return bg('#0F1310') + trees + lamp + p('M0 138H360V190H0Z', '#5F5A4C') + e(180, 168, 170, 26, '#8A8470') + l('M0 160H360M0 178H360M60 138L30 190M150 138L140 190M240 138L254 190M320 138L346 190', '#4B473B', 1.4) + man(262, -1, '#1F2430', '#2B2F3A', '#1B1B1D', -.3) + man(100, 1, '#E8788C', '#2B2F3A', '#1B1B1D', 0) + table + man(66, 1, '#7F97AC', '#262A33', '#2B2B2E', -.2) + man(298, -1, '#D8D2C2', '#E9E6DC', '#8A5A3A', -.45) + ball

def draco():
    """The fan turns its head; so does Draco, whose tail it was feared for."""
    fan = e(92, 172, 34, 8, '#23272C') + r(76, 26, 32, 142, '#E9ECEE', 14) + ''.join(r(82, 44 + i * 9, 20, 4, '#9AA5AD', 2) for i in range(12)) + c(92, 34, 3, '#48C07A')
    wind = ''.join(M(210, 0, l(f'M112 {y}q12 -8 24 0t24 0', '#fff', 3), d=1.8, w=-i * .45, k='rise') for i, y in enumerate((62, 86, 108, 78)))
    spikes = lambda y, m: ''.join(p(f'M{x} {y}l5 {8 * m}l5 {-8 * m}z', '#B8793A') for x in range(206, 288, 9))
    tail = rock(9, 292, 146, p('M286 136Q326 134 350 158Q354 166 346 164Q322 150 286 156Z', '#D39A55') + l('M304 139l-2 13M318 142l-3 12M332 149l-5 9', '#A8692F', 3), d=1.1)
    body = p('M200 134Q244 116 292 136Q298 150 288 158Q240 170 204 158Z', '#DDA861') + spikes(128, -1) + ''.join(e(x, 141, 6, 4, '#B8793A') for x in range(220, 284, 14)) + l('M222 156L208 170H198M274 156L288 170H298', '#C98F4B', 7)
    head = rock(6, 206, 146, p('M210 128Q186 122 172 138Q166 148 178 154Q196 162 212 158Z', '#E3B26C') + p('M186 155Q200 166 212 162L212 152Z', '#5A4030') + ''.join(p(f'M{x} 160l3 9l5 -8z', '#5A4030') for x in (190, 198, 206)) + A('blink', c(188, 138, 4.6, '#20150D') + c(186.6, 136.6, 1.4, '#fff'), d=3.6, s='transform-origin:188px 138px') + l('M172 149Q184 153 196 149', '#8C5A2A', 2), d=2.2)
    return bg('#F0D7A7') + r(0, 164, 360, 26, '#B98552') + r(196, 24, 130, 80, '#FFF4D8', 4) + p('M196 104L226 64L252 88L282 48L326 104Z', '#7BAA6A') + c(224, 46, 9, '#F29B38') + r(178, 164, 176, 12, '#7F8C5A', 6) + rock(5, 92, 172, fan, d=2.2) + wind + tail + body + head
def bollard():
    """One bollard, once upright. A light bump, a bow, a kind owner."""
    post = lambda x: r(x - 9, 92, 18, 62, '#F2C230', 6) + r(x - 9, 104, 18, 8, '#1E2226') + r(x - 9, 122, 18, 8, '#1E2226')
    car = M(16, 0, g('translate(-14 0)', p('M20 150V112Q22 100 38 98L58 70Q62 64 72 64H128Q140 64 146 74L160 98Q176 102 176 116V150Z', '#D8553F') + p('M48 98L64 74H94V98ZM100 74H128L142 98H100Z', '#BFE0EA') + r(166, 116, 12, 9, '#FFE9A8', 3) + c(56, 150, 16, '#1E2226') + c(56, 150, 7, '#A9B1B5') + c(142, 150, 16, '#1E2226') + c(142, 150, 7, '#A9B1B5')), d=3.2, k='push')
    hurt = A('shiver', g('translate(206 154) rotate(48)', r(-9, -62, 18, 62, '#F2C230', 6), r(-9, -50, 18, 8, '#1E2226'), r(-9, -32, 18, 8, '#1E2226'), l('M-5 -20l10 6M5 -20l-10 6', '#C9402F', 3)), d=.2) + p('M190 156l6 -10l5 6l6 -9l5 7l7 -6l3 12z', '#6A6E70')
    man = rock(3, 312, 156, l('M304 156V122M318 156V122', '#33415C', 9) + p('M292 126Q292 84 311 84T331 126Z', '#F4F1EA') + p('M296 126L299 98H324L327 126Z', '#2F6FA8') + c(311, 68, 14, '#D9A477') + p('M297 66Q296 50 311 50T325 66Q312 58 297 66Z', '#EDEAE2') + l('M306 74q5 5 10 0', '#7A4526', 2) + rock(14, 296, 96, l('M296 96Q284 104 274 96', '#D9A477', 7), d=.7), d=2.4)
    return bg('#F3CF9C') + r(208, 22, 152, 108, '#4E8A86') + p('M200 34H360V54H200Z', '#F6F0E0') + ''.join(p(f'M{x} 34h20v20q-10 8 -20 0z', '#D8553F') for x in range(200, 360, 40)) + r(226, 66, 50, 46, '#FBE2A0') + r(0, 130, 360, 60, '#8E9294') + l('M0 172H360', '#C9CDCF', 3) + post(244) + post(280) + hurt + car + man
def highfive():
    """Walking along, then suddenly up: a branch, a sign, a beam."""
    leaves = A('nod', ''.join(c(x, y, z, f) for x, y, z, f in ((52, 22, 26, '#4E8C4A'), (84, 14, 30, '#5C9C52'), (112, 30, 20, '#6BAA5C'), (28, 38, 18, '#467F44'))) + l('M0 24Q50 34 118 44', '#6B4A32', 7), d=1.9)
    beam = r(270, 0, 90, 34, '#8B5E3C') + l('M270 12H360M270 24H360', '#6E472B', 2) + r(330, 34, 14, 134, '#8B5E3C')
    sign = r(184, 44, 5, 124, '#8C9499') + rock(7, 186, 44, r(152, 24, 70, 26, '#2F7D4F', 4) + l('M164 37H204M196 30L206 37L196 44', '#fff', 4), d=.9)
    def jump(x, w): return M(0, -34, g(f'translate({x} 168)', l('M-3 -34L-14 -18L-24 -14M4 -34L10 -14L2 -2', '#2B3A55', 9) + p('M-13 -34L-11 -72Q0 -80 12 -72L14 -34Z', '#E8A33C') + l('M10 -68L16 -104', '#E8A33C', 7) + c(17, -109, 5, '#E7B996') + l('M-9 -66L-20 -46', '#E8A33C', 7) + c(0, -88, 11, '#E7B996') + p('M-12 -84Q-15 -102 0 -101T12 -90Q3 -96 -4 -91L-5 -80Z', '#1E1A1A')), d=.6, w=w, k='bob')
    dust = ''.join(A('ring', f'<ellipse cx="{x}" cy="172" rx="18" ry="4" fill="#8A7F6A" opacity=".35"/>', d=1.2, w=w, s=f'transform-origin:{x}px 172px') for x, w in ((74, 0), (170, -.3), (296, -.7)))
    return bg('#CFE6EA') + cloud(236, 60, .6) + p('M0 150H360V190H0Z', '#D9CDB4') + l('M0 172H360', '#C2B493', 2) + leaves + beam + sign + dust + jump(74, 0) + jump(170, -.3) + jump(296, -.7)
def hawstrip():
    """It was meant for the one who behaved well."""
    dog = g('translate(6 6)', p('M20 184Q14 110 62 98Q112 92 122 184Z', '#D9A24E') + p('M58 184Q54 130 84 118Q112 132 110 184Z', '#F0CB86') + g('translate(84 82)', p('M-40 -8Q-42 -46 0 -48T42 -8Q42 26 22 36Q0 46 -20 36Q-40 26 -40 -8Z', '#E3B05E') + rock(4, -30, -30, p('M-30 -36Q-56 -28 -52 16Q-46 32 -34 20Q-30 -6 -24 -28Z', '#C1843A'), d=1.7) + rock(4, 30, -30, p('M30 -36Q56 -28 52 16Q46 32 34 20Q30 -6 24 -28Z', '#C1843A'), d=1.7) + p('M-20 6Q0 -10 22 6Q26 32 0 36Q-24 32 -20 6Z', '#F6E1B4') + p('M-8 6Q0 0 10 6Q8 15 1 16Q-6 15 -8 6Z', '#2A1B12') + l('M1 16V22M1 22Q-6 29 -13 24M1 22Q8 29 15 24', '#2A1B12', 2.4) + A('blink', c(-17, -9, 5.4, '#2A1B12') + c(19, -9, 5.4, '#2A1B12') + c(-15, -11, 1.8, '#fff') + c(21, -11, 1.8, '#fff'), d=4.2, s='transform-origin:0px -9px') + l('M-24 -22Q-16 -28 -9 -23M12 -23Q20 -28 27 -22', '#A96F2C', 3)))
    strip = p('M-11 -50H11V22H-11Z', '#B3231F') + p('M-11 -50q4 -8 8 0q5 -8 9 0q3 -5 5 0V-36H-11Z', '#8E1614') + p('M-15 -14H15V46Q0 52 -15 46Z', '#F4D9A0') + p('M-15 -14l5 -6l5 6l5 -6l5 6l5 -6l5 6V-6H-15Z', '#E8BE74') + '<text y="28" text-anchor="middle" font-size="13" font-weight="800" fill="#B3231F">山楂</text>'
    hand = M(74, -34, g('translate(214 124) rotate(-16)', strip, p('M-20 26Q-24 12 -8 14L18 18Q26 24 18 30Q28 34 20 41Q26 48 14 50L-10 52Q-26 46 -20 26Z', '#E7B996'), p('M14 24L120 60L108 96L2 50Z', '#3E7F8C')), d=5, k='push')
    face = g('translate(326 58)', p('M-40 -4Q-42 -46 6 -46H60V60H-8Q-40 36 -40 -4Z', '#E7B996') + p('M-36 -14Q-40 -58 10 -58H60V-24Q16 -34 -4 -16Q-22 -20 -36 -14Z', '#1E1A1A') + c(-20, 0, 3.6, '#1E1A1A') + rock(10, -10, 26, p('M-36 20Q-24 14 -14 22Q-22 36 -34 30Z', '#7E1F24'), d=.5))
    return bg('#F4E6CE') + r(0, 0, 360, 8, '#D9C39A') + r(0, 170, 360, 20, '#C9A878') + face + hand + dog
def inkstone():
    """Grandfather's inkstone, and what the brush writes now."""
    stone = p('M196 104H336L350 158H182Z', '#2B2D33') + p('M208 112H326L336 148H196Z', '#17181C') + e(294, 128, 26, 10, '#050608') + A('tw', e(288, 125, 10, 3, '#6F7C92'), d=2.4) + p('M182 158H350V170H182Z', '#1B1C21') + bob(-26, 6, g('translate(244 118) rotate(18)', r(-10, -44, 20, 48, '#0B0B0D', 2), r(-10, -36, 20, 12, '#C9A24A')), d=.9)
    paper = p('M18 30H166L174 166H10Z', '#FBF6E8') + l('M46 32L40 164M92 32V164M138 32L144 164', '#E9B9A8', 1.4)
    wob = ''.join(A('nod', l(d_, '#17181C', w), d=q) for d_, w, q in (('M52 58q18 -6 34 4M68 46q-4 26 -14 40M60 84q18 -14 28 6', 6, 1.7), ('M106 56q20 8 30 -4M122 46q8 20 -8 42M104 90q18 -6 36 6', 6, 2.1), ('M48 118q16 -10 38 2M70 108q-10 22 4 42M50 142q20 8 36 -6', 6, 1.5)))
    brush = rock(5, 118, 122, l('M106 128q8 -10 14 6q6 12 18 0', '#17181C', 6) + g('translate(142 128) rotate(24)', p('M-6 -26Q0 6 1 12Q7 0 7 -26Z', '#17181C') + r(-6, -120, 13, 96, '#B98A4A', 5) + r(-7, -32, 15, 9, '#7A4E22', 2)), d=.7)
    return bg('#A9805A') + ''.join(l(f'M0 {y}q90 6 180 0t180 0', '#94694A', 2) for y in range(14, 190, 22)) + paper + wob + stone + brush
def crossroads():
    """Half past midnight, squatting at the crossroads, turning a ring. No ghost came; the wind was soft."""
    light = lambda x, on, w: r(x, 44, 4, 100, '#20262E') + r(x - 7, 20, 18, 46, '#12161B', 5) + ''.join(c(x + 2, 29 + i * 14, 5, f) if i == on else c(x + 2, 29 + i * 14, 5, '#2C343D') for i, f in enumerate(('#F0533F', '#F2C230', '#4CC98A')))
    cross = ''.join(p(f'M{x} 128h12l-6 8h-14z', '#7D8AA0') for x in range(120, 250, 22))
    who = g('translate(108 166)', p('M-26 2Q-34 -34 -8 -48Q14 -54 24 -30L26 2Z', '#1A2130') + p('M2 -22Q22 -34 32 -18L30 2H6Z', '#2A3550') + r(8, -2, 26, 7, '#0C0F15', 3) + c(4, -60, 14, '#C99B78') + p('M-11 -56Q-14 -78 4 -77T19 -62Q8 -68 0 -62L-3 -50Z', '#0C0F15') + l('M-8 -36Q12 -24 30 -36', '#1A2130', 9) + c(33, -38, 5, '#C99B78'))
    ring = g('translate(142 116)', c(0, 0, 26, '#FFE6A8', .16) + A('breathe', '<ellipse rx="7" ry="8" fill="none" stroke="#F4E3B0" stroke-width="3"/>', d=2, s='transform-origin:0 0'))
    wind = ''.join(M(420, -8, l(f'M-60 {y}q20 -12 40 0t40 0t40 0', '#A9C3E6', 2), d=d_, w=-i * 2.2, k='mv').replace('<path', '<path opacity=".5"') for i, (y, d_) in enumerate(((54, 9), (84, 11), (106, 8), (150, 12), (40, 13))))
    leaf = ''.join(M(400, 30, rock(40, 0, y, e(0, y, 6, 3, '#7FA36A'), d=1.1), d=10 + i, w=-i * 3.4, fx=-20) for i, y in enumerate((60, 96, 120)))
    return bg('#121B30') + ''.join(r(x, y, w, 128 - y, '#1A2742') for x, y, w in ((0, 40, 60), (66, 62, 48), (210, 50, 56), (272, 30, 50), (328, 66, 32))) + ''.join(r(x, y, 7, 9, '#F2C878') for x, y in ((14, 56), (40, 82), (84, 80), (228, 70), (286, 48), (300, 88), (340, 84))) + r(0, 118, 360, 72, '#232D42') + p('M140 118H220L330 190H30Z', '#2C3850') + p('M0 138H360V160H0Z', '#2C3850') + cross + light(306, 0, 0) + light(48, 2, 0) + wind + leaf + who + ring
def tomaine():
    """North, all the way, until the road gives up."""
    pine = lambda x, y, s, f: g(f'translate({x} {y}) scale({s})', r(-3, -8, 6, 12, '#4A3626'), p('M0 -70L16 -40H8L22 -20H-22L-8 -40H-16ZM-26 -4L0 -34L26 -4Z', f))
    going = ''.join(M(dx, 96, pine(x, 112, .5, f), d=4.2, w=-i * .7, k='rise') for i, (x, dx, f) in enumerate(((150, -170, '#2F6B52'), (212, 170, '#2F6B52'), (140, -210, '#3F8062'), (222, 210, '#3F8062'), (156, -130, '#255A45'), (206, 130, '#255A45'))))
    dash = ''.join(M(0, 80, r(177, 112, 6, 14, '#F4E3B0'), d=1.6, w=-i * .4, k='rise') for i in range(4))
    light = g('translate(180 104)', p('M-7 0L-5 -34H5L7 0Z', '#fff') + r(-6, -24, 12, 6, '#D8432F') + r(-5, -42, 10, 9, '#2B3540') + p('M-7 -42L0 -50L7 -42Z', '#D8432F') + A('sway', p('M0 -38L-120 -62V-20Z', '#FFF1B0', ) + p('M0 -38L120 -62V-20Z', '#FFF1B0'), d=5).replace('fill="#FFF1B0"', 'fill="#FFF1B0" opacity=".45"'))
    wheel = p('M96 190Q104 150 180 148T264 190Z', '#17191E') + rock(4, 180, 196, '<path d="M126 196A56 56 0 0 1 234 196" fill="none" stroke="#33373F" stroke-width="11"/>' + r(160, 172, 40, 18, '#33373F', 6), d=1.7)
    return bg('#F0B78E') + p('M0 60Q90 40 180 58T360 48V120H0Z', '#F7D3AE') + p('M0 104H360V122H0Z', '#5C93A8') + light + p('M0 112Q90 104 160 112H200Q280 104 360 112V190H0Z', '#5E9470') + p('M170 112H190L300 190H60Z', '#565B63') + dash + going + wheel + p('M0 0H360V12Q180 26 0 12Z', '#17191E')

def person(x, y, s, top, hair='#1E1A1A', skin='#E7B996', face='', arms=''):
    """Head and shoulders, seen from the front."""
    return g(f'translate({x} {y}) scale({s})', p('M-40 86Q-40 30 -14 26H14Q40 30 40 86Z', top), r(-7, 14, 14, 16, skin, 5), c(0, 0, 22, skin), p('M-23 0Q-28 -28 0 -28T23 0Q16 -14 4 -13Q-14 -12 -23 0Z', hair), face, arms)
def soaked():
    """A fifty-pound day and then the rain; the car came, the rain stopped, and by then it made no difference."""
    q = random.Random(41)
    rain = A('gone', *(M(-30, 230, l(f'M{x} -30l-3 20', '#A9C4DE', 1.5), d=q.uniform(.5, .8), w=-q.uniform(0, 1)) for x in (q.randint(0, 390) for _ in range(74))), d=12)
    drip = ''.join(M(0, 34, e(x, y, 1.7, 3, '#A9D3F0'), d=1.1 + i * .2, w=-i * .4, k='rise') for i, (x, y) in enumerate(((104, 112), (124, 118), (138, 110), (112, 134))))
    me = g('translate(120 0)', l('M-7 140V172M9 140V172', '#E7B996', 8) + p('M-16 134H18L16 154H-13Z', '#2B3550') + e(-9, 176, 11, 4, '#D9576A') + e(13, 176, 11, 4, '#D9576A') + A('shiver', p('M-20 138L-17 94Q0 84 18 94L21 138Z', '#8FA8B8') + l('M-17 98L-28 122L-12 130M18 98L29 122L14 130', '#E7B996', 7) + c(0, 74, 15, '#E7B996') + p('M-17 80Q-20 54 0 56T17 80L12 72L8 82L2 70L-4 82L-9 70Z', '#15110F') + l('M-5 84q5 -4 10 0', '#7A4526', 2), d=.22))
    car = M(-210, 0, g('translate(400 134)', p('M-78 26V8Q-76 0 -60 -2L-36 -24H26L48 -2H70Q80 0 80 12V26Z', '#E9C341') + p('M-52 -3L-32 -20H-6V-3ZM0 -20H24L40 -3H0Z', '#24405E') + r(-14, -34, 26, 10, '#fff', 3) + c(-44, 28, 13, '#15171B') + c(46, 28, 13, '#15171B') + c(-44, 28, 5, '#9AA3AD') + c(46, 28, 5, '#9AA3AD') + p('M-78 8L-170 -4V44L-78 18Z', '#FFF0B8').replace('/>', ' opacity=".35"/>')), d=12, k='push')
    lamp = r(40, 28, 5, 146, '#2C3646') + l('M42 30Q44 18 66 20', '#2C3646', 5) + p('M56 24H82L128 176H22Z', '#FFE9A8').replace('/>', ' opacity=".2"/>') + e(69, 23, 13, 5, '#FFF1C2')
    return bg('#141F34') + ''.join(r(x, y, w, 150 - y, '#1D2B45') for x, y, w in ((96, 62, 60), (164, 40, 52), (226, 74, 64), (296, 52, 64))) + ''.join(r(x, y, 7, 9, '#D9B870') for x, y in ((180, 60), (196, 84), (246, 92), (312, 74), (334, 100), (110, 82))) + r(0, 150, 360, 40, '#26344E') + e(200, 178, 90, 6, '#3E5479') + lamp + me + drip + car + rain
def blindbox():
    """The first smile in two years, and how long it lasted."""
    room = r(0, 0, 360, 190, '#E3DCC9') + r(0, 146, 360, 44, '#3A3F46') + ''.join(r(x, 20, 46, 60, '#CFC6AE', 2) + ''.join(r(x + 4 + i * 8, 28 + (i % 3) * 3, 6, 24 - (i % 3) * 3, f) for i, f in enumerate(('#17716B', '#B5301C', '#4A5A6E', '#E0B33A', '#8A7F9A'))) + r(x, 52, 46, 3, '#A99E82') for x in (14, 300))
    eyes = c(-8, 1, 2.6, '#1E1A1A') + c(8, 1, 2.6, '#1E1A1A')
    glad = A('swapa', l('M-12 -1q4 -6 8 0M4 -1q4 -6 8 0', '#1E1A1A', 2.6) + p('M-9 8Q0 20 9 8Z', '#8E2B2B') + c(-15, 8, 3.6, '#E89A8A') + c(15, 8, 3.6, '#E89A8A'), d=7)
    flat = A('swapb', eyes + l('M-6 11H7', '#7A4526', 2.6) + l('M-12 -7H-4M4 -7H12', '#1E1A1A', 2), d=7)
    he = person(256, 82, 1.1, '#4A5A6E', skin='#C99A78', face=c(-12, 2, 8, 'none') + glad + flat)
    me = person(96, 86, 1.05, '#8E5A7A', face=p('M-24 0Q-28 26 -20 34L-14 10ZM24 0Q28 26 20 34L14 10Z', '#1E1A1A') + eyes + l('M-5 10q5 5 10 0', '#7A4526', 2.4))
    toy = r(-26, -24, 52, 50, '#E05A86', 3) + p('M-26 -24L-18 -34H34L26 -24Z', '#F48BAB') + p('M26 -24L34 -34V16L26 26Z', '#B83C66') + r(-17, -15, 34, 30, '#FBE9D2', 3) + c(0, -1, 10, '#F6C945') + c(-4, -2, 1.6, '#1E1A1A') + c(4, -2, 1.6, '#1E1A1A') + p('M-9 -7L-7 -17L-1 -10ZM9 -7L7 -17L1 -10Z', '#F6C945')
    give = M(44, -5, g('translate(158 134)', toy, c(-28, 14, 7, '#E7B996'), c(28, 14, 7, '#E7B996')), d=7, k='push')
    spark = A('swapa', ''.join(p(f'M{x} {y - 9}l3 6l6 3l-6 3l-3 6l-3 -6l-6 -3l6 -3Z', '#F6C945') for x, y in ((214, 46), (302, 58), (296, 30))), d=7)
    return room + he + me + r(0, 158, 360, 32, '#24282E') + give + spark
def zhonghua():
    """Everyone in the country should be called the same thing."""
    tag = lambda y=44: r(-19, y, 38, 15, '#fff', 2) + f'<text y="{y + 11.500}" text-anchor="middle" font-size="10.500" font-weight="700" fill="#A3211B">张中华</text>'
    face = c(-7, 1, 2.3, '#1E1A1A') + c(7, 1, 2.3, '#1E1A1A') + l('M-5 9q5 5 10 0', '#7A4526', 2.2)
    long = p('M-23 -2Q-28 26 -19 32L-14 6ZM23 -2Q28 26 19 32L14 6Z', '#1E1A1A'); hue = ['#2F6FA8', '#D8553F', '#3E8E63', '#E0A33A', '#6A5878', '#3E7F8C', '#B9476A', '#4A5A6E']
    rows = ''
    for k, (y, s_, n, off) in enumerate(((38, .6, 8, 22), (76, .76, 6, 34), (124, .94, 4, 52))):
        rows += ''.join(bob(0, -5, person(off + i * (360 - off * 2) / (n - 1), y, s_, hue[(i * 3 + k) % 8], hair=['#1E1A1A', '#3A2A20', '#EDEAE2'][(i + k * 2) % 5 % 3], face=(long if (i + k) % 2 else '') + face + tag()), d=.7 + ((i * 5 + k) % 4) * .16, w=-i * .3) for i in range(n))
    return bg('#F2D9A6') + ''.join(p(f'M180 200L{180 + 420 * math.cos(a):.0f} {200 - 420 * math.sin(a):.0f}L{180 + 420 * math.cos(a + .13):.0f} {200 - 420 * math.sin(a + .13):.0f}Z', '#EDC77F') for a in [i * .26 for i in range(12)]) + rows
def burdock():
    """Sixteen, no Japanese, and a stranger to order the noodles."""
    noren = ''.join(rock(2.4, 64 + i * 58, 14, p(f'M{36 + i * 58} 14h54v40q-27 5 -54 0z', '#23406E'), d=2.6 + i * .3, w=-i * .5) for i in range(5)) + l('M20 14H340', '#5B3A22', 5) + g('translate(180 34)', c(0, 0, 11, '#F3EBDD'))
    gran = g('translate(92 0)', person(0, 92, .92, '#7B8A6A', hair='#D9D5CC', face=c(0, -28, 9, '#D9D5CC') + l('M-11 1q4 -4 8 0M3 1q4 -4 8 0M-6 10q6 5 12 0', '#5A3A2A', 2.2) + p('M-20 40H20V86H-20Z', '#F3EBDD')))
    aunt = person(310, 98, .95, '#B9476A', hair='#2A1E17', face=c(-7, 1, 2.3, '#1E1A1A') + c(7, 1, 2.3, '#1E1A1A') + p('M-5 8Q0 16 6 8Z', '#8E2B2B'))
    kid = g('translate(222 14)', p('M-26 190Q-28 146 0 142T28 190Z', '#33415C') + c(0, 126, 19, '#1E1A1A') + p('M-19 126Q-20 146 -12 148H12Q20 146 19 126Z', '#1E1A1A') + rock(5, 20, 160, r(12, 148, 34, 38, '#D9803A', 8), d=2.8))
    say = lambda x, y, f, t, w: A('swapa' if w else 'swapb', g(f'translate({x} {y})', p('M-28 -15Q-28 -21 -22 -21H22Q28 -21 28 -15V3Q28 9 22 9H4L-5 18L-6 9H-22Q-28 9 -28 3Z', '#FFFDF4'), t), d=6)
    bowl_ = g('translate(160 118)', p('M-34 0H34Q32 24 14 28H-14Q-32 24 -34 0Z', '#A3352B') + e(0, 0, 34, 8, '#F1DDB0') + l('M-24 1q8 -5 14 0t14 0t16 0', '#FFF6DF', 3.4) + l('M-14 -4l12 5M-2 -6l12 5M8 -5l10 5M-8 0l10 -6', '#7A5230', 3.4) + c(16, 2, 3, '#6BAA5C') + c(-18, 3, 3, '#6BAA5C') + r(-10, 28, 20, 4, '#7E241D'))
    steam = ''.join(M(6, -34, l(f'M{146 + i * 14} 108q-6 -8 0 -16t0 -14', '#fff', 3), d=3, w=-i, k='rise') for i in range(3))
    return bg('#D7A867') + r(0, 60, 360, 80, '#C08A4C') + ''.join(r(x, 62, 4, 78, '#A87439') for x in range(10, 360, 34)) + gran + aunt + r(0, 142, 360, 14, '#6B4226') + r(0, 156, 360, 34, '#8A5A33') + bowl_ + steam + kid + noren + say(134, 84, 0, l('M-18 -10q5 -5 9 0t9 0t9 0M-14 0q5 -5 9 0t9 0', '#7B5A3C', 2.4), 1) + say(258, 74, 0, l('M-16 -8H14M-16 1H6', '#B9476A', 3), 0)
def nightbus():
    """The driver of the last bus out of the haunted campus turns out to be the postdoc."""
    q = random.Random(52)
    school = p('M96 92V40L124 22L152 40V92Z', '#1B1530') + p('M206 92V30L236 8L268 30V92Z', '#1B1530') + r(150, 50, 60, 42, '#1B1530') + ''.join(A('tw', r(x, y, 8, 12, '#B8E05A'), d=q.uniform(.6, 2)) for x, y in ((112, 48), (130, 48), (164, 60), (186, 60), (222, 42), (244, 42), (232, 64)))
    ghosts = ''.join(M(dx, 120, g(f'translate({x} 78) scale(.4)', p('M-20 40V-6Q-20 -30 0 -30T20 -6V40L10 30L0 40L-10 30Z', '#DDE6F4') + c(-7, -6, 4, '#1B1530') + c(7, -6, 4, '#1B1530')), d=3.4, w=-i * .85, k='rise') for i, (x, dx) in enumerate(((150, -150), (212, 150), (164, -100), (200, 110))))
    dash = ''.join(M(0, 90, p('M176 92H184L190 112H170Z', '#E9C341'), d=.9, w=-i * .3, k='rise') for i in range(3))
    view = rock(4, 180, 120, r(-30, -20, 420, 230, '#3A2B62') + c(292, 30, 17, '#F3E9C4') + school + r(-30, 90, 420, 120, '#241B40') + p('M166 90H194L330 200H30Z', '#3C3658') + dash + ghosts, d=1.6)
    curls = ''.join(c(x, y, z, '#1E1512') for x, y, z in ((-22, -12, 13), (-26, 8, 13), (-25, 28, 12), (22, -12, 13), (26, 8, 13), (25, 28, 12), (-10, -24, 14), (10, -24, 14), (0, -14, 20), (-14, 34, 11), (14, 34, 11), (0, 16, 21)))
    he = g('translate(116 112)', p('M-44 90Q-46 36 -14 32H16Q46 36 46 90Z', '#4A5A6E') + bob(1, 2, curls, d=.4) + l('M36 48Q62 52 64 70', '#4A5A6E', 15) + c(66, 72, 8, '#C99A78'))
    me = A('shiver', g('translate(60 126)', p('M-40 80Q-40 28 -10 24Q24 30 26 80Z', '#8E5A7A') + c(8, 0, 19, '#1E1A1A') + l('M-6 34Q36 26 66 40', '#8E5A7A', 15) + c(70, 41, 7, '#E7B996')), d=.24)
    tears = ''.join(M(-26 - i * 6, -22, e(52, 124, 2.6, 4, '#8FD0F0'), d=1, w=-i * .33, k='rise') for i in range(3))
    wheel = rock(38, 206, 178, '<circle cx="206" cy="178" r="44" fill="none" stroke="#14121C" stroke-width="9"/>' + l('M206 178V220M206 178L168 160M206 178L244 160', '#14121C', 7), d=.8)
    return view + p('M0 0H360V190H0ZM22 16V146Q180 158 338 146V16Q180 6 22 16Z', '#C9A33C').replace('/>', ' fill-rule="evenodd"/>') + p('M0 142Q180 160 360 142V190H0Z', '#5B4B22') + wheel + he + me + tears + rock(14, 300, 16, l('M300 16V40', '#7A6328', 2) + c(300, 46, 7, '#D8553F'), d=.8)
def payphone():
    """A payphone that is still calling, and the sea opening behind it."""
    wave = lambda side, y, f, d_, w: M(side * 26, 0, p('M0 0Q-14 -34 -44 -30T-96 -44T-200 -40V120H0Q-16 60 0 0Z', f).replace('<path', f'<path transform="translate(166 {y})"') if side < 0 else p('M0 0Q-14 -34 -44 -30T-96 -44T-200 -40V120H0Q-16 60 0 0Z', f).replace('<path', f'<path transform="translate(194 {y}) scale(-1 1)"'), d=d_, w=w, k='bob')
    deep = p('M180 60L236 190H124Z', '#F2C48A').replace('/>', ' opacity=".55"/>') + A('glow', c(180, 66, 34, '#FFF0C4'), d=2.6, s='--o:.8') + c(180, 66, 10, '#FFFBEA')
    sea = ''.join(wave(s_, y, f, d_, w) for y, f, d_, w in ((92, '#1D4E68', 5, 0), (118, '#2A6C86', 4.2, -1.4), (146, '#3E8DA3', 3.6, -.7)) for s_ in (-1, 1))
    rings = ''.join(A('ring', f'<circle cx="{x}" cy="58" r="30" fill="none" stroke="#F2A03A" stroke-width="2.500"/>', d=2.4, w=-w, s=f'transform-origin:{x}px 58px') for x, w in ((72, 0), (72, 1.2)))
    box = g('translate(72 0)', r(-4, 100, 8, 90, '#39424C') + r(-34, 22, 68, 88, '#2B333C', 6) + r(-29, 27, 58, 78, '#D8713A', 4) + r(-6, 34, 30, 14, '#1D242B', 2) + A('blink', r(-3, 38, 14, 5, '#B8E05A'), d=2) + ''.join(c(-1 + i * 10, 57 + j * 10, 3.4, '#F4EAD6') for i in range(3) for j in range(4)) + r(-24, 34, 11, 6, '#1D242B', 2) + r(-24, 76, 11, 6, '#1D242B', 2))
    hang = rock(9, 50, 104, l('M50 104Q36 128 50 146', '#A9B0B8', 3) + g('translate(50 158) rotate(8)', p('M-7 -14H5V-6Q12 6 5 20V28H-7V18Q0 6 -7 -4Z', '#14181D')), d=2.4)
    hum = ''.join(M(40, -10, l(f'M{70} {150 + i * 6}q6 -7 12 0t12 0t12 0', '#F4EAD6', 2), d=3, w=-i, k='rise') for i in range(3))
    return bg('#22304A') + stars(26, 9, 60) + deep + sea + r(0, 172, 360, 18, '#151C2A') + rings + box + hang + hum
def ballooning():
    """A spider going by on its own thread."""
    grass_ = ''.join(rock(5, x, 192, l(f'M{x} 192Q{x + 3} {176 - h_ / 2:.0f} {x + 8} {186 - h_}', f, 3.4), d=2 + x % 5 * .2, w=-x * .02) for x, h_, f in ((x, 14 + (x * 7) % 26, ['#4F8F5A', '#6BAA5C', '#3F7A4E'][x % 3]) for x in range(4, 360, 9)))
    sp = g('', l('M0 0Q26 -34 78 -44T170 -84', '#fff', 1.6) + rock(8, 0, 0, l('M-3 2L-15 -6L-20 4M-3 5L-16 6L-20 15M-2 8L-10 16L-10 25M3 2L15 -6L20 4M3 5L16 6L20 15M2 8L10 16L10 25', '#2A211F', 2) + e(0, 10, 8, 9.500, '#6B4A32') + c(0, 0, 5, '#2A211F') + l('M-4 9h8M-3 13h6', '#D9B98A', 1.6), d=1.1))
    wind = ''.join(M(460, -14, l(f'M-80 {y}q22 -10 44 0t44 0', '#fff', 2), d=6 + i, w=-i * 2.1).replace('<path', '<path opacity=".6"') for i, y in enumerate((40, 78, 118, 150)))
    return bg('#F6C48C') + c(286, 92, 28, '#FBE7B4') + p('M0 128Q60 112 130 124T270 116T360 126V190H0Z', '#E39A6A') + p('M0 152Q90 136 180 150T360 146V190H0Z', '#8FA765') + wind + along('M-30 142C50 60 110 150 190 96S320 40 420 66', sp, d=11, w=-4.4) + grass_

# ── winter 2026 ──
def frozenpipe():
    ice = lambda x, h_, w: A('tw', p(f'M{x - 5} 118L{x} {118 + h_}L{x + 5} 118Z', '#DDF1FA'), d=2.6, w=-w)
    pipe = l('M22 178V112H150V60H206V112H338V178', '#7D5532', 20).replace('/>', ' stroke-linejoin="round"/>') + l('M22 178V112H150V60H206V112H338V178', '#C98A52', 14).replace('/>', ' stroke-linejoin="round"/>') + l('M18 176V108H146V56H202', '#F0C08E', 3)
    frost = p('M60 100Q76 94 92 101T124 99V122Q108 128 92 122T60 123ZM232 100Q250 94 268 101T312 99V122Q290 128 270 122T232 123Z', '#EAF6FB') + ice(72, 26, 0) + ice(90, 40, .7) + ice(108, 22, 1.4) + ice(246, 30, .4) + ice(268, 44, 1.1) + ice(290, 24, 1.8)
    tap_ = c(178, 60, 17, '#B5392A') + ''.join(g(f'translate(178 60) rotate({k * 60})', r(-3, -22, 6, 12, '#B5392A', 3)) for k in range(6)) + c(178, 60, 6, '#7F2A20')
    plane = lambda f: g(f'scale({f} 1)', p('M-24 0Q-8 -7 18 -5Q26 -2 18 3H-24L-32 -10H-26Z', '#fff'), p('M-4 0L-14 14H-6L8 1Z', '#C9D6E0'), l('M-8 -2H14', '#7E93A6', 1.6))
    return bg('#54708F') + snow(26, 14) + M(520, 0, g('translate(-70 26)', plane(1)), d=7) + M(-520, 0, g('translate(430 40)', plane(-1)), d=7, w=-3.5) + A('shiver', pipe, frost, tap_, d=.16)
def doors():
    def door(x, f, d_, w, op=''):
        inner = r(x, 34, 58, 126, '#FFE7AE') if op else r(x, 34, 58, 126, '#1B2230')
        leaf = r(x, 34, 58, 126, f) + r(x + 9, 46, 40, 42, d_, 2) + r(x + 9, 98, 40, 50, d_, 2) + c(x + 50, 96, 3, '#E9C98B')
        return r(x - 6, 26, 70, 134, '#2C3344') + inner + (A('nod', leaf, d=6, s=f'transform-origin:{x}px 90px') if False else (g(f'translate({x} 0) scale(.34 1) translate({-x} 0)', leaf) if op else leaf)) + (A('glow', p(f'M{x} 160H{x + 58}L{x + 96} 190H{x - 38}Z', '#FFE7AE'), d=4, s='--o:.75') if op else '')
    man = g('translate(134 176)', p('M-15 0Q-18 -34 0 -38Q18 -34 15 0Z', '#5A6B8A'), c(0, -47, 10, '#E2B08C'), p('M-11 -46Q-12 -60 0 -60T11 -46Q4 -52 -11 -46Z', '#1E1A1A'), p('M-15 0Q0 -12 24 -3L22 3H-15Z', '#2B3038'))
    axe = l('M168 176L176 118', '#B9793C', 5) + p('M170 118Q180 108 194 112Q192 124 194 134Q182 130 172 130Z', '#C5392A') + p('M194 112Q198 122 194 134L190 132Q192 122 190 113Z', '#E9EDEF'); picks = l('M100 176l-20 -8M98 180l-22 -2', '#C9CED4', 2.4)
    return bg('#3B465C') + r(0, 160, 360, 30, '#2A3142') + door(20, '#8E4A38', '#7A3D2D', 0) + door(108, '#3E6B63', '#325951', 0) + door(196, '#B98A3C', '#A07530', 0) + door(284, '#54628A', '#465378', 0, 'open') + picks + bob(0, 1.5, man, d=4) + axe
def leafhead():
    leaf = lambda x, y, t, s_, f, w: g(f'translate({x} {y}) rotate({t}) scale({s_})', rock(5, 0, 0, p('M0 0Q-17 -18 0 -46Q17 -18 0 0Z', f), l('M0 0V-36M0 -12L-6 -19M0 -12L6 -19M0 -22L-5 -28M0 -22L5 -28', '#2F5E33', 1.4), d=3, w=-w))
    head = p('M112 190Q116 160 104 142Q88 116 100 84Q116 46 164 44Q214 46 224 90Q226 100 236 116Q240 124 228 126Q230 136 224 140Q226 150 218 156Q206 160 192 158V190Z', '#E9BE9C')
    greens = ['#5C9A5B', '#7FB267', '#3F7F4C', '#94C47A']; pts = [(118, 96, -64), (124, 80, -44), (138, 70, -26), (154, 64, -10), (170, 64, 8), (186, 70, 26), (198, 82, 46), (146, 92, -30), (166, 90, 4), (184, 98, 34), (132, 108, -58), (204, 100, 66)]
    return bg('#F4DFA8') + head + ''.join(leaf(x, y, t, 1.05 + (i % 3) * .16, greens[i % 4], i * .4) for i, (x, y, t) in enumerate(pts)) + l('M206 112Q212 108 218 112', '#3B2A20', 3) + M(90, 130, leaf(222, 60, 80, .7, '#94C47A', 1), d=8, fy=-10) + M(-120, 150, leaf(98, 60, -80, .6, '#5C9A5B', 2), d=10, w=-5, fy=-10)
def icehair():
    back = p('M118 190Q92 120 112 74Q130 30 180 30Q232 32 248 76Q264 124 242 190Z', '#17181D'); face = p('M136 96Q136 60 180 60Q224 60 224 98Q222 146 180 152Q138 146 136 96Z', '#F2CDB2') + p('M134 100Q136 52 182 52Q228 54 226 100Q214 78 180 76Q146 78 134 100Z', '#17181D')
    ic = lambda x, y, h_, w: g(f'translate({x} {y})', A('swing', p(f'M-5 -34Q0 -42 5 -34L3 {h_}Q0 {h_ + 8} -3 {h_}Z', '#CFEAF6'), l(f'M-1.500 -28V{h_ - 8}', '#fff', 1.6), d=1.4, w=-w, s='transform-origin:0px -36px'))
    glint = lambda x, y, w: A('tw', p(f'M{x} {y - 9}L{x + 2} {y - 2}L{x + 9} {y}L{x + 2} {y + 2}L{x} {y + 9}L{x - 2} {y + 2}L{x - 9} {y}L{x - 2} {y - 2}Z', '#fff'), d=1.4, w=-w)
    return bg('#86AFC9') + snow(20, 9) + back + face + ''.join(ic(x, y, h_, i * .3) for i, (x, y, h_) in enumerate(((112, 138, 34), (124, 150, 26), (104, 112, 30), (236, 150, 28), (248, 134, 36), (258, 110, 30)))) + e(162, 106, 5, 6, '#17181D') + e(200, 106, 5, 6, '#17181D') + e(180, 130, 6, 7, '#8E3B34') + e(150, 122, 9, 5, '#EE9A8C') + e(212, 122, 9, 5, '#EE9A8C') + bob(10, -8, c(180, 162, 11, '#EAF4F9'), c(194, 160, 8, '#EAF4F9'), d=2) + glint(116, 92, 0) + glint(250, 92, .6) + glint(236, 176, 1)
def crabstance():
    # he is very tall and very thin, so the bench is at his knees unless he does this
    leg = l('M158 106L82 74L64 176L46 178M172 106L248 74L266 176L284 178', '#2E3440', 9).replace('/>', ' stroke-linejoin="round"/>')
    man = p('M154 110Q148 40 156 34Q165 30 174 34Q182 40 176 110Z', '#5A7A8E') + r(162, 24, 6, 12, '#E2B08C') + e(165, 17, 9, 11.5, '#E2B08C') + p('M155 17Q154 3 165 3T175 17Q170 11 164 11T155 17Z', '#1E1A1A') + l('M157 40L112 62L136 90M173 40L218 62L196 90', '#5A7A8E', 6).replace('/>', ' stroke-linejoin="round"/>') + c(137, 91, 4, '#E2B08C') + c(195, 91, 4, '#E2B08C')
    crab = g('translate(318 156) scale(.8)', e(0, 0, 22, 14, '#D9532F'), l('M-18 6L-32 12M-16 10L-26 20M18 6L32 12M16 10L26 20', '#B5401F', 4), l('M-18 -6L-30 -18M18 -6L30 -18', '#D9532F', 5), p('M-30 -18L-40 -30L-28 -28L-22 -32Z', '#D9532F'), p('M30 -18L40 -30L28 -28L22 -32Z', '#D9532F'), l('M-6 -12V-20M6 -12V-20', '#B5401F', 2.4), c(-6, -21, 3, '#17181D'), c(6, -21, 3, '#17181D'))
    bench = r(0, 92, 360, 11, '#3A3F47') + r(20, 48, 78, 44, '#C9CED4', 4) + r(28, 56, 62, 28, '#22303C', 2) + A('patrol', r(56, 57, 5, 11, '#E9EDEF'), d=3, s='--x:22px') + A('blink', c(60, 80, 3.4, '#FF4A2E'), d=.7) + r(250, 74, 62, 18, '#F4F1E8', 2) + l('M258 80h40M258 86h26', '#A9A294', 2)
    return bg('#E3E8E6') + r(0, 178, 360, 12, '#B9C2BF') + bench + M(9, 0, leg, man, d=1.6, k='bob') + M(-14, 0, crab, d=1.6, k='bob')
def earphone():
    ear = lambda s_, f: g(f'scale({s_})', p('M-10 -16Q4 -26 14 -12Q20 2 10 10Q6 24 -4 22Q-12 18 -10 8Z', f), l('M-3 -10Q6 -14 9 -5Q10 3 3 6Q-1 9 1 14', '#A8674C', 2.6))
    cells = ''.join(g(f'translate({x} {y})', r(-15, -15, 30, 30, f, 8), rock(9, 0, 0, ear(.6, '#F2C9AE'), d=1.3 + (i % 4) * .3, w=-i * .23)) for i, ((x, y), f) in enumerate(zip([(x, y) for y in (40, 78, 116, 154) for x in (143, 180, 217)], ['#4C6FA8', '#D9532F', '#3E8A6A', '#17181D', '#E0A92E', '#8A5BA8', '#2B8496', '#C5485E', '#5A6B8A', '#7FA66A', '#B5742C', '#D9789A'])))
    waves = ''.join(A('ring', f'<circle cx="{x}" cy="96" r="30" fill="none" stroke="#F4E2A8" stroke-width="2.500"/>', d=3, w=-w, s=f'transform-origin:{x}px 96px') for x, w in ((56, 0), (56, 1.5)))
    say = p('M18 70Q18 56 32 56H80Q94 56 94 70V104Q94 118 80 118H66L74 134L52 118H32Q18 118 18 104Z', '#F4F1E8') + l('M32 78h48M32 92h34', '#5B6470', 5)
    return bg('#26314A') + waves + r(116, 10, 128, 176, '#0E1118', 18) + r(122, 18, 116, 160, '#DCE4EE', 11) + cells + bob(0, 5, g('translate(276 74)', ear(1.5, '#F2C9AE')), d=2.4) + bob(0, 5, g('translate(320 128)', ear(1.1, '#E2B08C')), d=2, w=-1) + say
def mercury():
    q = random.Random(4)
    drop = lambda x, y, a, b_: e(x + 3, y + b_ * .7, a * 1.02, b_ * .5, '#7C8088') + e(x, y, a, b_, '#C6CCD4') + e(x + a * .12, y + b_ * .2, a * .76, b_ * .62, '#6E7681') + e(x - a * .1, y - b_ * .12, a * .7, b_ * .56, '#AEB6C0') + e(x - a * .34, y - b_ * .42, a * .24, b_ * .2, '#fff')
    boards = ''.join(l(f'M0 {y}H360', '#8E8478', 1.6) for y in (92, 112, 136, 164))
    roll = ''.join(M(dx, dy, drop(196, 122, a, a * .7), d=d_, w=-q.uniform(0, 5), k='shed') for dx, dy, a, d_ in ((-170, 40, 9, 5), (-120, 56, 7, 4.2), (150, 50, 10, 5.4), (120, 20, 6, 4), (-60, 60, 8, 4.6), (60, 62, 6, 3.8), (-190, 6, 5, 4.4), (160, 4, 7, 5)))
    still_ = ''.join(drop(x, y, a, a * .66) for x, y, a in ((44, 160, 13), (84, 176, 7), (300, 170, 16), (334, 146, 8), (110, 132, 9), (262, 178, 7), (20, 126, 6), (286, 118, 5)))
    tube = g('translate(196 60) rotate(24)', r(-7, -92, 14, 82, '#E8F1F5', 7), l('M0 -84V-18', '#AEB6C0', 4), ''.join(l(f'M-7 {y}h6', '#6E7681', 1.4) for y in range(-82, -18, 9)), p('M-7 -14L-3 -2L0 -12L4 0L7 -14Z', '#E8F1F5'))
    return bg('#B5A999') + r(0, 0, 360, 74, '#D5CBBB') + r(0, 74, 360, 6, '#9A8F80') + boards + tube + l('M194 60Q198 84 196 116', '#AEB6C0', 7) + l('M193 60Q196 84 194 112', '#fff', 1.8) + roll + drop(196, 124, 46, 19) + still_

def midnightcook():
    """A drink, then noodles, then an egg, then the meat."""
    steam = lambda x, w: M(0, -44, l(f'M{x} 78q-7 -9 0 -18t0 -18', '#F3E7D2', 3), d=3.4, w=-w, k='rise')
    shaker = rock(16, 58, 110, p('M42 76H74L70 134H46Z', '#C9D0D4'), p('M45 76L50 56H66L71 76Z', '#E6EAEC'), r(52, 46, 12, 11, '#C9D0D4', 3), l('M50 84L53 126', '#fff', 3), d=.34)
    pot = r(104, 98, 82, 40, '#B5442F', 8) + r(96, 102, 98, 7, '#8E3324', 3) + e(145, 98, 41, 8, '#F1D9A0') + ''.join(l(f'M{x} 98q5 -7 10 0t10 0', '#E0B45C', 2.4) for x in (112, 126, 142, 158)) + M(0, -5, r(140, 74, 3, 26, '#7A4A2A'), r(147, 72, 3, 28, '#7A4A2A'), d=.8, k='bob') + steam(126, 0) + steam(164, 1.6)
    pan = r(284, 112, 60, 8, '#2B2A2C', 4) + p('M204 108H288Q284 132 266 134H226Q208 132 204 108Z', '#38373A') + M(0, -46, e(246, 104, 27, 7, '#FFFDF4'), e(248, 101, 10, 6, '#F5A623'), d=1.1, k='bob') + ''.join(M(q_, -20, c(x, 104, 2, '#D8412F'), d=1, w=-w, k='rise') for x, q_, w in ((222, -6, 0), (236, 3, .4), (262, 5, .7), (274, 8, .2)))
    bowl = p('M296 60H346Q344 84 326 86H316Q298 84 296 60Z', '#F0E8D6') + e(321, 60, 25, 7, '#6E2E1C') + ''.join(r(x, y, 9, 7, f, 2) for x, y, f in ((303, 54, '#9A4A2C'), (314, 57, '#C98250'), (325, 53, '#9A4A2C'), (333, 58, '#C98250')))
    return bg('#2A2F45') + r(20, 14, 58, 26, '#3A415E', 2) + stars(8, 3, 36) + r(280, 86, 80, 5, '#8A6A4A') + bowl + r(0, 138, 360, 52, '#8A6A4A') + r(0, 138, 360, 5, '#A98661') + ''.join(e(x, 141, 34, 5, '#3E7FD0') for x in (145, 246)) + shaker + pot + pan
def market():
    """Off to the supermarket."""
    q = random.Random(12); cols = ['#D5503A', '#F0B53A', '#3E8E63', '#4C7FC0', '#E98AA0', '#F3EFE3']
    shelf = ''.join(r(0, y + 34, 760, 5, '#A9907A') + ''.join(r(x, y + 34 - h, 15, h, q.choice(cols), 2) for x in range(4, 750, 19) for h in [q.randint(16, 30)]) for y in (6, 48, 90))
    kid = lambda x, coat, hair, w: g(f'translate({x} 0)', M(0, -4, c(0, 74, 12, '#EBC3A2'), p(hair, '#221A1C'), p('M-13 88Q0 82 13 88L16 132H-15Z', coat), l('M8 96L34 108', coat, 8), d=.32, w=-w, k='bob'), rock(24, 0, 128, l('M0 128L-6 164', '#2F3A55', 9), d=.32, w=-w), rock(-24, 0, 128, l('M2 128L8 164', '#3D4A6A', 9), d=.32, w=-w))
    cart = l('M196 100H212L224 148H290', '#8A9298', 4) + p('M208 108H298L288 142H218Z', '#C9D0D4') + l('M216 114L224 140M232 110L236 141M250 110V141M268 110L265 141M286 110L278 141M212 124H292', '#8A9298', 2) + ''.join(p(f'M{x} 110Q{x - 12} 84 {x + 2} 74Q{x + 16} 84 {x + 8} 110Z', f) + r(x - 1, 94, 9, 16, '#F6F7EC', 4) for x, f in ((224, '#4E9A4A'), (242, '#69B356'))) + r(260, 80, 18, 29, '#F0B53A', 2) + c(286, 101, 8, '#D5503A') + ''.join(spin(x, 160, c(x, 160, 7, '#23272B'), l(f'M{x} 155v10', '#8A9298', 2), d=.6) for x in (232, 284))
    return bg('#F3E3C3') + M(-380, 0, shelf, d=7) + r(0, 134, 360, 56, '#D9C6A4') + kid(150, '#D5503A', 'M-13 76Q-16 58 0 58Q15 58 13 72L6 66Q-6 66 -8 86Z', 0) + kid(182, '#3E6FA8', 'M-12 72Q-13 59 0 59Q13 59 12 70Q0 64 -12 72Z', .16) + cart
def burningglass():
    """Every lighter in the house is dead."""
    ray = p('M212 74L122 156L130 160L262 116Z', '#FFE58A').replace('/>', ' opacity=".55"/>') + p('M300 -10L210 74L264 116L372 20Z', '#FFF1B8').replace('/>', ' opacity=".5"/>')
    glass = rock(3, 330, 150, c(238, 94, 38, '#C3E2E4').replace('/>', ' opacity=".55"/>'), '<circle cx="238" cy="94" r="38" fill="none" stroke="#3A2A22" stroke-width="8"/>', l('M214 84Q220 68 236 66', '#fff', 4), l('M268 118L316 156', '#8A4A2A', 14), l('M268 118L316 156', '#B0683C', 6), d=2.4)
    cig = g('translate(60 152) rotate(6)', r(0, -5, 70, 11, '#F7F4EA', 2), r(0, -5, 22, 11, '#D99A55', 2), c(9, 0, 3, '#3E8E63')) + A('ember', c(129, 160, 6, '#FF6A2B'), d=.7)
    smoke = ''.join(M(14 - i * 9, -96, l('M130 150q-9 -10 0 -20t0 -20', '#7F8B8C', 4), d=4.5, w=-i * 1.5, k='rise') for i in range(3))
    dead = g('translate(36 96) rotate(-24)', r(-9, -14, 18, 40, '#D5503A', 4), r(-9, -22, 18, 9, '#B8BFC2', 2), c(4, -24, 4, '#6E7679')) + ''.join(M(x, y, l(f'M{28 + x / 3:.0f} 66l{x / 3:.0f} {y / 3:.0f}', '#F0A32B', 2.4), d=.9, w=-w, k='rise') for x, y, w in ((-14, -14, 0), (2, -20, .3), (14, -12, .6)))
    return bg('#BFE0E6') + g('translate(330 18)', spin(0, 0, ''.join(l(f'M0 -38V-50', '#F2B22E', 5).replace('/>', f' transform="rotate({a})"/>') for a in range(0, 360, 30)), d=24), c(0, 0, 30, '#F9CF45')) + r(0, 158, 360, 32, '#B98A5A') + l('M0 170H360M40 180H300', '#9C7146', 2) + ray + smoke + cig + dead + glass
def threewishes():
    """The Arctic Circle, a volcano, and a meat roll in pizza dough."""
    aurora = ''.join(A('sway', p(f'M{x} 70Q{x + 12} 26 {x + 6} 0H{x + 24}Q{x + 34} 30 {x + 22} 72Z', f).replace('/>', ' opacity=".6"/>'), d=4 + i, w=-i) for i, (x, f) in enumerate(((8, '#5BE0A5'), (36, '#7BD5E8'), (70, '#5BE0A5'), (92, '#B79CF0'))))
    north = r(0, 0, 120, 190, '#16284F') + stars(12, 8, 90).replace('cx="2', 'cx="0').replace('cx="3', 'cx="0').replace('cx="1', 'cx="') + aurora + p('M0 190V136L22 112L44 132L66 104L96 134L120 122V190Z', '#DCEBF3') + p('M66 104L80 118L70 130L58 126Z', '#fff')
    kick = M(18, -14, l('M-16 196L38 158', '#2F3A55', 20), g('translate(42 154) rotate(-38)', p('M-10 -12H10V6H34Q38 16 34 20H-10Z', '#C4533F'), r(-12, 18, 48, 6, '#F3EFE3', 2)), d=.9, k='bob')
    fire = ''.join(M(x, y, c(180, 74, s_, f), d=2.2, w=-w, k='rise') for x, y, s_, f, w in ((-34, -44, 5, '#FFB43A', 0), (30, -52, 4, '#FF6A2B', .5), (-12, -64, 6, '#FF6A2B', 1), (16, -40, 4, '#FFD96A', 1.4), (40, -20, 3, '#FFB43A', 1.8)))
    volcano = r(120, 0, 120, 190, '#F0A27A') + fire + p('M120 190L166 78Q180 70 194 78L240 190Z', '#4A3038') + p('M168 76Q180 84 192 76Q196 100 188 116Q192 140 184 172Q176 140 178 118Q166 96 168 76Z', '#FF6A2B') + r(120, 166, 120, 24, '#2E7C93') + A('flow', l('M124 176H236M130 184H230', '#8FD3DE', 2), d=2)
    roll = r(240, 0, 120, 190, '#F6E3B0') + p('M240 140H360V190H240Z', '#C98250') + e(300, 146, 54, 10, '#F3EFE3') + r(254, 100, 92, 42, '#F2D9A0', 21) + r(254, 100, 92, 18, '#FBEBC4', 9) + ''.join(l(f'M{x} 102Q{x + 9} 121 {x} 140', '#C98250', 3) for x in (272, 290, 308)) + e(338, 121, 12, 20, '#F7E4B8') + l('M338 106Q347 121 338 136Q330 122 338 114Q343 122 338 128', '#9A4A2C', 4) + ''.join(M(0, -34, l(f'M{x} 92q-6 -8 0 -16t0 -16', '#fff', 3.4), d=3, w=-w, k='rise') for x, w in ((276, 0), (300, 1), (324, 2)))
    return north + kick + volcano + roll + l('M120 0V190M240 0V190', '#F7F4EA', 5)


def fourtimes():
    """Four pours by eye, four times 225 ml."""
    def flask(x, w):
        lines = l(''.join(f'M{x - 26} {y}h{11 if y % 24 else 17}' for y in range(76, 148, 12)), '#7F96A0', 1.6)
        return p(f'M{x - 30} 54H{x + 30}V152Q{x + 30} 160 {x + 22} 160H{x - 22}Q{x - 30} 160 {x - 30} 152Z', '#EAF3F5') + g('', p(f'M{x - 28} 100Q{x - 14} 96 {x} 100T{x + 28} 100V150Q{x + 28} 158 {x + 20} 158H{x - 20}Q{x - 28} 158 {x - 28} 150Z', '#59B6C9')) + lines + l(f'M{x - 30} 54V152Q{x - 30} 160 {x - 22} 160H{x + 22}Q{x + 30} 160 {x + 30} 152V54M{x - 36} 52H{x + 34}', '#8CA5AE', 2.6) + A('blink', c(x + 16, 112, 3, '#C9EDF2'), d=3, w=-w)
    pour = M(252, 0, g('translate(54 26) rotate(20)', p('M-26 -20H24L30 14Q28 22 18 22H-20Q-30 22 -30 12Z', '#C5DBE1'), p('M-28 4H29L30 14Q28 22 18 22H-20Q-30 22 -30 12Z', '#59B6C9'), l('M-28 -14Q-48 -10 -40 10', '#8CA5AE', 5)), d=8, k='push')
    return bg('#F4E9CF') + r(0, 160, 360, 30, '#4B5B63') + r(0, 160, 360, 4, '#6B7D86') + ''.join(flask(x, i * .7) for i, x in enumerate((54, 138, 222, 306))) + l('M10 100H350', '#D5503A', 2).replace('/>', ' stroke-dasharray="7 6"/>') + f'<text x="180" y="184" text-anchor="middle" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="19" fill="#F4E9CF">225 = 225 = 225 = 225</text>' + pour
def nomovement():
    """Nobody has moved for so long that the light gave up."""
    who = lambda x, coat, hair: g(f'translate({x} 0)', c(0, 74, 14, '#E9C2A2'), p(hair, '#1F1A1D'), p('M-22 130Q-22 94 0 92Q22 94 22 130Z', coat))
    room = r(0, 0, 360, 190, '#DDE8E4') + r(110, 0, 140, 12, '#FFFFFF') + r(16, 30, 74, 46, '#B9CDC9', 2) + ''.join(r(x, 34, 12, h, f, 2) for x, h, f in ((22, 38, '#D5503A'), (40, 38, '#F0B53A'), (58, 38, '#4C7FC0'), (72, 38, '#59B6C9'))) + r(286, 22, 54, 64, '#F4F1E6', 2) + l('M296 36H330M296 48H326M296 60H330M296 72H318', '#A8B4B0', 2.4)
    folk = who(92, '#F7F6F0', 'M-14 74Q-16 56 0 56Q17 56 14 72Q8 62 -4 64Q-12 64 -14 90Z') + who(180, '#7F95BE', 'M-14 72Q-15 57 0 57Q15 57 14 71Q0 64 -14 72Z') + who(268, '#F7F6F0', 'M-14 74Q-14 58 0 58Q15 58 14 74L16 96H8L9 72Q0 64 -9 72L-8 96H-16Z')
    bench = r(0, 128, 360, 8, '#5C6B70') + r(0, 136, 360, 54, '#8FA3A3') + r(136, 104, 20, 24, '#59B6C9', 3) + r(206, 96, 34, 32, '#3A444B', 3) + r(211, 101, 24, 14, '#9FE3B4', 1)
    eyes = ''.join(A('blink', c(x - 5, 75, 3.2, '#FFF'), c(x + 5, 75, 3.2, '#FFF'), c(x - 5, 75.5, 1.5, '#111'), c(x + 5, 75.5, 1.5, '#111'), d=2.2, w=-w) for x, w in ((92, 0), (180, .8), (268, 1.5)))
    return room + folk + bench + A('swapb', r(0, 0, 360, 190, '#0D1420').replace('/>', ' opacity=".93"/>'), eyes, r(212, 102, 22, 12, '#9FE3B4', 1), d=7)
def heels():
    """Two men in high heels, walking as if on wheels. Behind them, flat shoes."""
    q = random.Random(5); shops = M(-360, 0, ''.join(r(x, 0, 84, 128, f) + r(x + 8, 40, 68, 88, '#2E3A44') + p(f'M{x + 4} 40H{x + 80}L{x + 86} 54H{x - 2}Z', t) + r(x + 14, 62, 26, 50, '#FFE0A0', 1) for x, f, t in ((i * 90, *q.choice([('#A8563E', '#F3EFE3'), ('#8E4A38', '#5E9A7A'), ('#B8705A', '#E3B74E')])) if i < 4 else ((i) * 90, *[('#A8563E', '#F3EFE3'), ('#8E4A38', '#5E9A7A'), ('#B8705A', '#E3B74E'), ('#A8563E', '#5E9A7A')][i - 4]) for i in range(8))), d=5)
    boot = lambda f, sole: p('M-9 0H9L11 34Q30 40 32 48H8L-2 36L-6 48H-10Z', f) + l('M-8 40V49', sole, 3)
    leg = lambda x, y, w, *k: rock(27, x, y, *k, d=.3, w=-w)
    one = leg(250, 60, 0, r(244, 60, 12, 58, '#E9C2A2'), g('translate(250 112)', boot('#1F1B1E', '#000'))) + leg(262, 60, .3, r(256, 60, 12, 58, '#DDB08E'), g('translate(262 112)', boot('#2B262A', '#000'))) + rock(4, 256, -10, p('M232 -10H280L300 122Q256 134 222 120Z', '#E9DFC8'), l('M244 10L234 118M258 10V126M270 10L284 120', '#CFC2A4', 2), d=.3)
    tabi = p('M-9 0H9L11 34Q24 38 31 47H20Q17 42 15 48H6L-2 36L-6 48H-10Z', '#8E1F2B') + l('M-8 40V49', '#5E1019', 5)
    two = leg(160, 70, .1, r(154, 70, 12, 48, '#E9C2A2'), g('translate(160 112)', tabi)) + leg(172, 70, .4, r(166, 70, 12, 48, '#DDB08E'), g('translate(172 112)', tabi)) + leg(160, 20, .1, p('M142 -10H178L182 84H138Z', '#33415C')) + leg(174, 20, .4, p('M158 -10H194L198 84H156Z', '#3E4E6E'))
    me = M(7, 0, *[leg(x, 92, w, l(f'M{x} 92V142', '#7F95BE', 13), p(f'M{x - 8} 140H{x + 8}Q{x + 20} 146 {x + 20} 153H{x - 8}Z', '#F2EFE8')) for x, w in ((50, 0), (58, .3))], r(36, 30, 36, 66, '#A9BF94', 12), c(56, 18, 14, '#E9C2A2'), p('M42 20Q40 0 58 2Q72 4 70 16L60 10Q50 14 52 40L38 42Z', '#1F1A1D'), M(0, 14, l('M76 6q5 6 0 9q-5 -3 0 -9', '#6FB7D6', 3), d=.9, k='rise'), l('M62 44L84 54', '#93AB7E', 8), d=.6, k='bob')
    return bg('#D9E6EA') + shops + r(0, 128, 360, 62, '#B9A999') + M(-120, 0, l(''.join(f'M{x} 128L{x - 24} 190' for x in range(0, 560, 40)), '#A39382', 2), d=1.67) + r(0, 158, 360, 3, '#A39382') + two + one + me
def crisp():
    """The brittle leaves of the plane tree, underfoot, for years."""
    q = random.Random(9); LEAFP = 'M0 14L-2 4Q-10 10 -14 6L-11 0L-20 -4L-12 -9L-14 -18L-5 -13L0 -24L5 -13L14 -18L12 -9L20 -4L11 0L14 6Q10 10 2 4L0 14Z'
    one = lambda x, y, s, t, f: g(f'translate({x} {y}) rotate({t}) scale({s})', p(LEAFP, f), l('M0 16V-18M0 -2L-13 -5M0 -2L13 -5M0 2L-9 5M0 2L9 5', '#6E4420', 1))
    tone = ['#C98A3C', '#B8742E', '#D9A24E', '#9C6128', '#C67B34']
    ground = M(-360, 0, *[g(f'translate({k} 0)', *[one(x, y, s, t, f) for x, y, s, t, f in LV]) for LV in [[(q.randint(0, 356), q.randint(150, 184), q.uniform(.6, 1.05), q.randint(0, 360), q.choice(tone)) for _ in range(34)]] for k in (0, 360)], d=9)
    trunks = M(-360, 0, *[r(x, 0, 22, 146, '#B9B39A') + ''.join(e(x + 4 + (j * 7) % 15, 10 + j * 19, 5, 8, '#8F8C70' if j % 2 else '#DAD6C0') for j in range(8)) for x in (40, 160, 280, 400, 520, 640)], d=9)
    foot = lambda x, w, f: rock(20, x, 20, l(f'M{x} -10V126', f, 24), p(f'M{x - 14} 118H{x + 13}Q{x + 20} 132 {x + 42} 137Q{x + 46} 146 {x + 42} 150H{x - 14}Z', '#5A3A2A'), r(x - 15, 147, 58, 5, '#2B1D17', 2), d=1.1, w=-w)
    bits = ''.join(M(x, y, p(f'M{px} 152l6 -4l3 6Z', f), d=1.1, w=-w, k='rise') for px, x, y, w, f in ((190, -26, -30, 0, tone[0]), (204, 14, -40, .1, tone[2]), (222, 30, -24, 0, tone[1]), (150, -20, -34, .55, tone[2]), (170, 18, -30, .6, tone[4])))
    fall = ''.join(M(dx, 170, spin(x, -10, one(x, -10, .8, 20, f), d=4), d=7, w=-w, k='shed') for x, dx, f, w in ((60, -40, tone[2], 0), (300, -70, tone[0], 3), (230, -30, tone[4], 5)))
    return bg('#E8E2D2') + r(0, 140, 360, 50, '#A99A86') + trunks + ground + foot(166, 0, '#33405A') + foot(190, .55, '#3F4E6C') + bits + fall
def farshow():
    """Two hours in a taxi to hear a band."""
    hills = M(-360, 0, *[p(f'M{k} 130Q{k + 60} 92 {k + 130} 118T{k + 250} 104T{k + 360} 130Z', '#25224A') for k in (0, 360, 720)], d=20)
    post = M(-120, 0, *[r(x, 112, 4, 26, '#4C4776') + c(x + 2, 112, 3, '#F0B53A') for x in range(0, 600, 60)], d=1)
    beam = ''.join(rock(14, 306, 96, p(f'M304 98L{x} -10H{x + 22}L308 98Z', f).replace('/>', ' opacity=".5"/>'), d=1.6 + i * .5, w=-i * .4) for i, (x, f) in enumerate(((236, '#E98AA0'), (280, '#F0B53A'), (322, '#6FD0E0'))))
    stage = beam + p('M276 118V84L306 72L336 84V118Z', '#0E0C22') + r(282, 90, 48, 24, '#D5503A') + A('tw', r(288, 95, 36, 14, '#FFE0A0'), d=.4) + ''.join(M(0, -4, c(x, 121, 3.4, '#0E0C22'), d=.3, w=-w, k='bob') for x, w in zip(range(262, 352, 8), [0, .1, .25, .15, .3, .05, .2, .1, .28, .02, .18, .3]))
    note = lambda x, y, w: M(-34, -30, g(f'translate({x} {y})', e(0, 0, 4.4, 3.4, '#FFE0A0'), l('M4 0V-15L12 -12', '#FFE0A0', 2.4)), d=3, w=-w, k='rise')
    taxi = M(0, -2, p('M40 146V130Q42 124 54 122L70 104Q74 100 82 100H122Q130 100 136 106L150 122L170 126Q178 128 178 136V146Z', '#F0B53A'), p('M74 120L84 107H100V120ZM106 107H122Q127 107 130 110L138 120H106Z', '#1C1A3A'), c(90, 115, 5, '#E9C2A2'), c(114, 115, 5, '#E9C2A2'), p('M84 116Q84 107 91 108Q97 109 96 113Q90 111 88 120Z', '#1F1A1D'), p('M108 114Q109 107 115 108Q121 109 120 114Q114 111 108 114Z', '#5A3A2A'), r(94, 92, 22, 8, '#FFF6D8', 2), r(172, 130, 6, 6, '#FFF6D8', 2), d=.24, k='bob') + p('M178 130L262 118V150L178 138Z', '#FFF1B8').replace('/>', ' opacity=".22"/>') + ''.join(spin(x, 146, c(x, 146, 11, '#0E0C22'), c(x, 146, 5, '#C9CFD4'), l(f'M{x} 137v18', '#5C6369', 2), d=.5) for x in (70, 148))
    return bg('#1A1838') + stars(26, 7, 84) + hills + stage + r(0, 130, 360, 60, '#322E58') + post + r(0, 134, 360, 56, '#2A2748') + M(-60, 0, l(''.join(f'M{x} 172h30' for x in range(0, 480, 60)), '#F0B53A', 3), d=.5) + taxi + note(96, 92, 0) + note(120, 92, 1.4) + note(80, 96, 2.2)

def whales():
    """A fin whale strains, a sperm whale bites."""
    bubbles = ''.join(M(0, -60, c(x, y, r_, '#BFE3EC'), d=4, w=-w, k='rise') for x, y, r_, w in ((40, 150, 3, 0), (330, 120, 2.4, 1.2), (190, 170, 3.4, 2.3), (260, 60, 2, 3)))
    krill = M(-46, 6, ''.join(p(f'M{x} {y}q4 -4 9 -1q-4 4 -9 1Z', '#F0907A') for x, y in ((232, 44), (246, 58), (258, 40), (268, 66), (282, 50), (240, 74), (296, 62), (276, 34))), d=4)
    fin = M(0, 5, p('M18 48C60 24 140 20 184 30C200 34 206 42 204 48L150 60C110 72 60 70 24 58Z', '#4B6B82'), p('M204 60C200 78 168 92 128 88C90 86 56 74 40 62L150 60Z', '#C9D9DE'), l('M196 66C170 80 130 80 92 72M184 74C160 84 130 86 104 80M202 58C170 70 120 72 74 66', '#8FAAB6', 1.6), l(''.join(f'M{x} {52 - (x - 150) * .08:.0f}V{62 - (x - 150) * .02:.0f}' for x in range(150, 204, 4)), '#F1E3C0', 2), p('M20 48L-14 30C-10 44 -6 50 0 54C-8 60 -12 68 -12 78L24 58Z', '#3E5A70'), p('M70 34L58 16L86 30Z', '#3E5A70'), c(140, 48, 3, '#14202A'), d=3.4, k='bob')
    sperm = M(0, 5, p('M344 116C300 92 236 84 190 88C164 90 156 104 158 124C160 138 172 142 190 142L262 150C300 152 330 140 346 128Z', '#6E6470'), rock(-9, 246, 146, p('M176 146L250 146C258 150 254 158 244 158L182 153C172 152 170 147 176 146Z', '#8B7F8C'), l('M184 146v-5M194 146v-5M204 147v-5M214 147v-5M224 147v-5M234 147v-5', '#F6EFDC', 3.4), d=2.4), p('M340 118L372 100C368 114 366 120 360 124C368 130 372 138 372 148L342 130Z', '#5B525E'), l('M176 108C186 104 196 108 204 104M182 120C194 116 200 120 212 116', '#857986', 2), c(252, 132, 3, '#14202A'), d=4, w=-1.5, k='bob')
    return bg('#1F5872') + r(0, 0, 360, 70, '#2A6C86') + r(0, 140, 360, 50, '#18465C') + krill + fin + sperm + bubbles
def findshoes():
    """They walked into the sea. Then they had to look for the shoes."""
    sea = r(0, 60, 360, 66, '#1D3A5C') + M(-60, 0, l(''.join(f'M{x} 76q15 -5 30 0t30 0' for x in range(-60, 420, 60)), '#4C76A0', 2), d=6) + M(-60, 0, l(''.join(f'M{x} 96q15 -6 30 0t30 0' for x in range(-90, 420, 60)), '#6F9BC0', 2.4), d=4) + M(0, 5, p('M-5 120Q40 112 90 121T190 120T290 121T365 118V130H-5Z', '#DCE9EE'), d=3, k='bob')
    pier = p('M250 126V84H330V126Z', '#4C5564') + p('M246 78H336V88H246Z', '#5E6878') + ''.join(c(x, y, 3, '#39414E') for x, y in ((262, 98), (278, 108), (300, 96), (318, 112), (290, 118)))
    who = lambda x, top, low, hair, w: M(10, 0, rock(5, x, 150, c(x, 92, 9, '#D9B59A'), p(hair, '#14141C'), p(f'M{x - 10} 104Q{x} 98 {x + 10} 104L{x + 12} 128H{x - 12}Z', top), p(f'M{x - 12} 126H{x + 12}L{x + 15} 146H{x - 15}Z', low), l(f'M{x - 5} 146V162M{x + 5} 146V162', '#D9B59A', 5), l(f'M{x + 8} 108L{x + 20} 124', top, 5), d=1.2, w=-w), d=5, w=-w, k='bob')
    a = who(118, '#A9BF94', '#E6E0D2', 'M108 104Q104 82 118 82Q132 82 128 98L122 90Q112 92 113 106Z', 0); b = who(166, '#C96B7C', '#33405A', 'M157 92Q156 82 166 82Q176 82 175 92Q166 86 157 92Z', .5)
    steps = ''.join(e(x, y, 3.4, 1.8, '#8F8368') for x, y in ((60, 172), (74, 178), (88, 171), (102, 177), (196, 176), (210, 170), (224, 177), (238, 171)))
    shoe = lambda x, y, t: g(f'translate({x} {y}) rotate({t})', p('M-12 -5Q-4 -3 0 -8L8 -3Q14 -2 14 3H-12Z', '#F4F0E6'), r(-12, 2, 26, 3, '#C9A46E', 1))
    return bg('#101B33') + stars(30, 21, 52) + c(300, 26, 11, '#F3E9C6') + sea + pier + r(0, 124, 360, 66, '#B5A583') + p('M0 124Q90 132 180 125T360 126V136H0Z', '#8F8368') + steps + shoe(300, 164, -12) + shoe(330, 174, 24) + A('tw', l('M300 150v-6M290 153l-4 -4M310 153l4 -4', '#FFF3C4', 2), d=2) + a + b
def emptyseat():
    """Three thousand kilometres, a back brace, and nobody in the next seat."""
    screen = r(60, 10, 240, 78, '#F2E9D2') + A('blink', r(60, 10, 240, 78, '#C9D7E4'), d=3) + M(20, 0, c(130, 46, 16, '#E3A62B'), d=7, k='bob') + p('M60 70Q120 56 180 72T300 64V88H60Z', '#7E8FA8')
    beam = p('M180 190L62 12H298Z', '#FFF6D8').replace('/>', ' opacity=".07"/>')
    seat = lambda x, y, f, k=1: g(f'translate({x} {y}) scale({k})', r(-24, -34, 48, 60, f, 9), r(-19, -29, 38, 40, '#C24A56' if f == '#A53A46' else '#6E2731', 7), r(-30, 2, 8, 30, '#3A1A20', 3), r(22, 2, 8, 30, '#3A1A20', 3))
    row = ''.join(seat(x, 122, '#5A2029', .72) for x in range(24, 360, 44))
    me = M(0, 2, c(150, 116, 13, '#E9C2A2'), p('M136 122Q132 100 150 100Q168 100 164 122L166 142H134Z', '#1F1A1D'), d=3, k='bob') + p('M124 190Q124 146 150 146Q176 146 176 190Z', '#A9BF94') + r(124, 166, 52, 18, '#D9D3C4', 3) + l('M130 166V184M170 166V184M124 175H176', '#9F9886', 2)
    pop = g('translate(214 158)', p('M-14 0H14L10 26H-10Z', '#F4F0E6'), l('M-7 0L-5 26M0 0V26M7 0L5 26', '#D5503A', 4), ''.join(c(x, y, 5, '#FFE9A8') for x, y in ((-9, -2), (-2, -6), (6, -4), (11, 0), (2, 0))))
    phone = r(176, 164, 11, 19, '#14141C', 2) + A('blink', r(178, 166, 7, 14, '#9FD3E6', 1), d=2.4)
    return bg('#1B1420') + screen + beam + row + seat(150, 164, '#A53A46', 1.15) + seat(214, 164, '#A53A46', 1.15) + seat(86, 164, '#5A2029', 1.15) + seat(278, 164, '#5A2029', 1.15) + me + pop + phone
def quantumthree():
    """A drunk friend, a listener, three hours."""
    waves = M(-80, 0, l('M150 ' + '48' + ''.join('q10 -22 20 0t20 0' for _ in range(9)), '#E98AA0', 3), d=2.6) + M(-80, 0, l('M150 78' + ''.join('q20 -14 40 0t40 0' for _ in range(5)), '#6FB3CF', 3), d=4)
    board = '<g transform="translate(150 14)"><svg width="196" height="86" viewBox="0 0 196 86" overflow="hidden"><g transform="translate(-150 -14)">' + r(150, 14, 196, 86, '#20352F') + waves + '</g></svg></g>' + r(150, 14, 196, 86, 'none', 3).replace('/>', ' stroke="#9A7146" stroke-width="5"/>')
    clock = c(44, 36, 20, '#F7F1E2') + spin(44, 36, l('M44 36V22', '#1F1A1D', 2.6), d=2) + spin(44, 36, l('M44 36H53', '#D5503A', 3), d=24)
    bottle = lambda x, f, h=30: r(x - 6, 152 - h, 12, h, f, 3) + r(x - 2.5, 143 - h, 5, 11, f, 1) + r(x - 6, 152 - h * .6, 12, 9, '#F4EBD3')
    him = rock(6, 236, 160, c(236, 104, 15, '#F0B8A0'), p('M221 104Q219 86 236 87Q253 86 251 102Q240 94 221 104Z', '#2E2320'), c(228, 109, 3.6, '#E37F74'), c(245, 109, 3.6, '#E37F74'), e(236, 113, 4, 3, '#7A2E2A'), p('M212 160Q212 122 236 121Q260 122 260 160Z', '#5E7FB0'), rock(26, 256, 130, l('M256 132L284 108', '#5E7FB0', 9), c(286, 106, 5, '#F0B8A0'), d=.8), l('M216 134L200 148', '#5E7FB0', 9), d=1.8)
    me = c(104, 110, 15, '#E9C2A2') + p('M89 112Q86 92 104 92Q122 92 119 112L122 136H112L111 106Q102 98 96 106L97 136H86Z', '#1F1A1D') + A('blink', l('M99 111h4M108 111h4', '#1F1A1D', 2), d=4) + p('M80 160Q80 128 104 127Q128 128 128 160Z', '#A9BF94') + l('M122 146L112 126', '#A9BF94', 8) + c(112, 125, 5, '#E9C2A2')
    return bg('#E9CFA6') + clock + board + him + me + r(0, 152, 360, 38, '#8A5A3A') + r(0, 152, 360, 5, '#A87048') + bottle(164, '#3E7A54') + bottle(182, '#7A4C2A', 24) + bottle(146, '#3E7A54', 26) + bottle(316, '#B8862E') + p('M196 152V138H210V152Z', '#F3D27A') + r(196, 136, 14, 4, '#FFF7DE', 1)
def onlylaugh():
    """The old man makes a joke. One person laughs."""
    chalk = r(20, 8, 320, 84, '#2C4A3E') + l('M44 34q8 -14 14 0t14 0M80 30h14M80 38h14M104 24l10 20M118 24l-10 20M128 34h14M135 27v14M152 44c10 0 4 -24 14 -24M180 24v22M172 34h16M200 40q10 -26 18 -2t18 -8M250 34h14M276 22q-10 12 0 24M286 28l10 12M296 28l-10 12M306 22q10 12 0 24', '#F1EEE2', 2.6) + r(20, 92, 320, 6, '#9A7146')
    old = M(6, 0, c(300, 72, 12, '#EBC4A8'), p('M288 72Q286 62 292 60L290 72ZM312 72Q314 62 308 60L310 72Z', '#F4F2EC'), l('M293 73h5M302 73h5M298 73h4', '#3A3A3A', 1.6), l('M295 79Q300 83 305 79', '#8A4A3A', 2), p('M280 128Q280 86 300 86Q320 86 320 128Z', '#7A6A54'), rock(12, 284, 96, l('M284 98L266 80', '#7A6A54', 7), r(262, 74, 8, 3, '#FFF', 1), d=1.4), d=3, k='bob')
    q = random.Random(8); heads = ''
    for i, x in enumerate(range(22, 350, 45)):
        f = q.choice(['#5E6F8E', '#7D6E8C', '#6E8C7D', '#8C7D6E']); hr = q.choice(['#2A2220', '#5A3A2A', '#8A6A3E', '#1F1A1D'])
        if i != 3: heads += p(f'M{x - 20} 190Q{x - 20} 150 {x} 149Q{x + 20} 150 {x + 20} 190Z', f) + c(x, 136, 13, hr)
    x = 157; me = M(0, -8, c(x, 130, 14, '#E9C2A2'), p(f'M{x - 14} 134Q{x - 17} 112 {x} 113Q{x + 17} 112 {x + 14} 134L{x + 17} 154H{x - 17}Z', '#1F1A1D'), p(f'M{x - 21} 194Q{x - 21} 146 {x} 145Q{x + 21} 146 {x + 21} 194Z', '#A9BF94'), d=.5, k='bob')
    ha = ''.join(M(dx, -34, f'<text x="{x + a}" y="112" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="{z}" fill="#FFF3C4" text-anchor="middle">HA</text>', d=2, w=-w, k='rise') for a, dx, z, w in ((-26, -14, 17, 0), (0, 0, 24, .7), (28, 14, 15, 1.3)))
    return bg('#D9C9A8') + chalk + old + r(0, 160, 360, 30, '#B49A70') + heads + me + ha

def cleancat():
    """Six hours of cleaning: what any cat can do."""
    me = p('M96 150Q98 104 124 100Q152 104 154 150Z', '#A9BF94') + c(125, 82, 16, '#E9C2A2') + p('M108 84Q106 62 126 62Q146 62 143 84L147 112H133L132 78Q122 70 116 78L116 112H104Z', '#1F1A1D') + rock(9, 128, 112, l('M146 114L184 96', '#A9BF94', 9), l('M186 40L176 160', '#B98046', 4), p('M164 158H190L194 172H158Z', '#E2B04A'), d=1)
    cat = p('M262 164Q256 122 282 114Q312 114 316 164Z', '#26262A') + p('M274 164Q268 136 282 124Q296 132 294 164Z', '#F6F3EA') + rock(12, 282, 118, p('M262 104L262 82L274 92H290L302 82L302 104Q300 122 282 122Q264 120 262 104Z', '#26262A') + p('M276 108Q282 96 288 108Q292 120 282 121Q272 120 276 108Z', '#F6F3EA') + l('M269 102q4 3 7 0M289 102q4 3 7 0', '#E8D36A', 2), d=1.4) + rock(26, 270, 134, l('M268 138Q256 122 272 114', '#F6F3EA', 8), d=.7) + l('M314 158Q338 160 334 136', '#26262A', 8)
    shine = ''.join(A('tw', p(f'M{x} {y - 9}L{x + 2} {y - 2}L{x + 9} {y}L{x + 2} {y + 2}L{x} {y + 9}L{x - 2} {y + 2}L{x - 9} {y}L{x - 2} {y - 2}Z', '#FFF'), d=1.8, w=-w) for x, y, w in ((48, 166, 0), (222, 172, .6), (240, 60, 1.1), (338, 176, .3), (70, 60, 1.4)))
    return bg('#E6D9C4') + r(24, 26, 74, 62, '#B9D5E0', 3) + r(59, 26, 4, 62, '#FFF') + r(24, 54, 74, 4, '#FFF') + r(0, 150, 360, 40, '#C99A66') + p('M150 150H260L300 190H110Z', '#FFF', ).replace('/>', ' opacity=".22"/>') + r(216, 70, 26, 80, '#8A6A4A', 2) + r(220, 76, 18, 30, '#A58460', 1) + me + cat + shine
def callname():
    """Saturday afternoon means Saturday afternoon."""
    wins = ''.join(r(x, y, 26, 26, '#F6D88F' if (x, y) == (196, 40) else '#5E7C8C', 2) + r(x + 12, y, 2, 26, '#D9CDB5') for x in (106, 151, 196, 241) for y in (8, 40, 72, 104))
    top_ = M(0, 12, c(209, 58, 8, '#E9C2A2'), p('M200 58Q199 47 209 47Q219 47 218 58Q210 52 200 58Z', '#1F1A1D'), l('M218 62L230 52', '#E9C2A2', 4), d=1.2, k='bob')
    kid = lambda x, f, h, w, arm: M(0, -9, p(f'M{x - 11} 176Q{x - 12} 146 {x} 144Q{x + 12} 146 {x + 11} 176Z', f), l(f'M{x - 5} 176V186M{x + 5} 176V186', '#3B4450', 5), c(x, 134, 10, '#E9C2A2'), p(f'M{x - 11} 134Q{x - 11} 121 {x} 121Q{x + 11} 121 {x + 11} 134Q{x} 126 {x - 11} 134Z', h), l(f'M{x - 7} 150L{x - 9} 138M{x + 7} 150L{x + 9} 138', f, 5) if arm else '', c(x, 139, 2.6, '#7A2E2A'), d=.8, w=-w, k='bob')
    call = ''.join(M(6, -56, l(f'M{x} 116q8 -8 16 0M{x - 5} 108q13 -13 26 0', '#FFF6DC', 3), d=2.2, w=-w, k='rise') for x, w in ((60, 0), (292, .8), (96, 1.4)))
    ball = M(0, -34, c(318, 176, 8, '#D8562F'), d=.7, k='bob')
    return bg('#E9B77A') + c(322, 34, 16, '#FFF0C4') + r(92, 0, 190, 172, '#C98F68') + ''.join(r(92, y, 190, 2, '#B57C56') for y in (36, 68, 100, 132)) + wins + top_ + r(174, 138, 30, 34, '#4A3A30', 2) + r(0, 170, 360, 20, '#9C8B6E') + l('M20 172V96', '#6B4A2E', 8) + c(20, 84, 26, '#7C9A54') + c(38, 98, 16, '#6B8748') + kid(66, '#5E7FB0', '#2A1D18', 0, 1) + kid(300, '#B5423A', '#1F1A1D', .3, 1) + kid(100, '#E2B04A', '#3A2A20', .5, 0) + call + ball
def racedonkey():
    """Donkeys should run free as well."""
    def ass(x, y, k, f, w): 
        lg = lambda a, w_: rock(24, a, 0, l(f'M{a} -2V26', f, 6), d=.42, w=-w_)
        return bob(0, -8, g(f'translate({x} {y}) scale({k})', lg(-22, 0), lg(-14, .21), lg(18, .1), lg(26, .3), e(0, -10, 34, 15, f), l('M-32 -14Q-46 -10 -46 6', f, 4), p('M20 -14L40 -44L56 -34L36 -2Z', f), e(56, -36, 15, 9, f, ), p('M44 -44L36 -70L48 -66ZM50 -46L52 -72L60 -60Z', f), e(66, -34, 7, 6, '#F1EADA'), c(54, -40, 1.8, '#17130F'), l('M22 -22L38 -46', '#3A342F', 5)), d=.42, w=-w)
    rail = l('M0 118H360', '#FFF', 5) + M(-60, 0, ''.join(r(x, 118, 5, 24, '#FFF') for x in range(0, 480, 60)), d=.8)
    grass_ = M(-60, 0, ''.join(l(f'M{x} {y}h22', '#6E9A4C', 3) for x, y in [(i * 30, 160 + i * 7 % 24) for i in range(17)]), d=.6)
    flags = ''.join(l(f'M{x} 60V26', '#8A9696', 2) + rock(8, x, 28, p(f'M{x} 26L{x + 20} 32L{x} 40Z', f), d=.6, w=-x / 90) for x, f in ((40, '#C9473A'), (120, '#E2B04A'), (200, '#2F66A3'), (280, '#C9473A')))
    q = random.Random(5); crowd = ''.join(M(0, -4, c(x, 78 + x * 7 % 9, 5, q.choice(['#8A5A3C', '#E9C2A2', '#5E6F8E', '#B5423A', '#E2B04A'])), d=.5, w=-q.random(), k='bob') for x in range(8, 360, 11))
    return bg('#BFE0EA') + cloud(300, 26, .6) + p('M0 60H360V96H0Z', '#7E8E92') + flags + crowd + r(0, 90, 360, 100, '#86B35E') + rail + grass_ + ass(64, 158, .92, '#8A8D9B', 0) + ass(168, 150, .84, '#A08A76', .2) + ass(272, 162, 1, '#6E7182', .1)
def onlinemeeting():
    """Frame by frame. The one on trial was born well before 2013."""
    face = lambda x, y, sk, h, w: g(f'translate({x} {y})', c(0, 0, 12, sk), p('M-13 0Q-13 -15 0 -15Q13 -15 13 0Q0 -8 -13 0Z', h), l('M-9 -4L-3 -2M9 -4L3 -2', '#20160F', 2), c(-5, 1, 1.6, '#20160F'), c(5, 1, 1.6, '#20160F'), A('blink', e(0, 7, 4, 3, '#7A2E2A'), d=.6, w=-w), p('M-18 24Q-16 13 0 13Q16 13 18 24Z', ['#5E7FB0', '#C9573E', '#5C8A52', '#E2B04A'][int(w * 10) % 4]))
    cells = ''.join(r(x, y, 62, 46, '#33404B', 3) + face(x + 31, y + 22, s_, h, w) for x, y, s_, h, w in ((92, 22, '#F0D0B4', '#2A1D18', 0), (158, 22, '#E9C2A2', '#1F1A1D', .1), (92, 72, '#E0B08C', '#3A2A20', .2), (158, 72, '#F0D0B4', '#17120F', .3)))
    replay = r(226, 22, 58, 96, '#1A2530', 3) + M(0, -8, c(255, 56, 6, '#E9C2A2'), p('M246 82Q246 64 255 63Q264 64 264 82Z', '#C9573E'), d=.5, k='bob') + l('M236 50L274 88M274 50L236 88', '#F0564A', 3) + r(232, 106, 46, 3, '#5E6F7C', 1) + M(40, 0, c(234, 107.5, 3.4, '#FFF'), d=3)
    dish = e(66, 164, 34, 8, '#FFF') + e(66, 161, 24, 5, '#C9573E') + ''.join(M(0, -30, l(f'M{x} 152q5 -7 0 -14', '#FFF', 2.6), d=3, w=-i, k='rise') for i, x in enumerate((56, 68, 78)))
    cmh = p('M150 190Q152 146 186 144Q220 146 222 190Z', '#4E5560') + c(186, 134, 17, '#1F1A1D') + A('tw', p('M212 122Q219 132 213 137Q206 133 212 122Z', '#9CD0E6'), d=1.4)
    return bg('#7A4E3A') + ''.join(r(x, 0, 2, 190, '#6B4230') for x in range(20, 360, 40)) + r(82, 12, 212, 116, '#11181E', 7) + cells + replay + r(0, 152, 360, 38, '#B98046') + dish + l('M300 158L346 146M302 164L348 154', '#7A4C2A', 3) + e(312, 170, 26, 7, '#F4F1E8') + e(312, 168, 17, 4, '#6E9A4C') + cmh
def twominutes():
    """An hour of them, two minutes of me."""
    guy = lambda x, sk, h, f, w: M(0, 5, c(x, 84, 14, sk), p(f'M{x - 15} 84Q{x - 16} 66 {x} 66Q{x + 16} 66 {x + 15} 84Q{x} 74 {x - 15} 84Z', h), l(f'M{x - 8} 80L{x - 3} 82M{x + 8} 80L{x + 3} 82', '#3A2A20', 2), c(x - 5, 86, 1.6, '#20160F'), c(x + 5, 86, 1.6, '#20160F'), l(f'M{x - 4} 92q4 -3 8 0', '#7A3A30', 2), p(f'M{x - 22} 150Q{x - 22} 102 {x} 100Q{x + 22} 102 {x + 22} 150Z', f), d=2.4, w=-w, k='bob') + M(0, -18, l(f'M{x + 14} 56q6 -8 10 -2q3 6 -5 9M{x + 19} 70v1', '#FFF3C4', 3), d=2.6, w=-w, k='rise')
    board_ = r(196, 128, 74, 30, '#1F7A80', 3) + r(204, 134, 20, 12, '#17262B', 1) + ''.join(r(230 + i * 5, 131, 3, 4, '#E2B632') + r(230 + i * 5, 151, 3, 4, '#E2B632') for i in range(7)) + r(190, 136, 10, 12, '#C9CED0', 1) + A('blink', c(262, 143, 11, '#9CF0A8').replace('/>', ' opacity=".5"/>') + c(262, 143, 4.5, '#5CE07A'), d=.7) + l('M196 150Q168 162 150 150M270 138Q300 128 312 142', '#C9473A', 3) + l('M196 154Q170 174 146 158', '#26262A', 3)
    me = p('M286 160Q288 98 318 96Q350 98 352 160Z', '#A9BF94') + c(318, 74, 16, '#E9C2A2') + p('M301 76Q299 54 319 54Q339 54 336 76L340 108H327L325 70Q315 62 308 70L309 108H297Z', '#1F1A1D') + l('M308 77h5M319 77h5', '#1F1A1D', 2) + l('M311 85q4 2 8 0', '#8A4A3A', 2) + M(5, -5, l('M296 120L274 126', '#A9BF94', 8), c(270, 127, 5, '#E9C2A2'), d=.24, k='bob')
    clock = c(332, 26, 16, '#FBF8EE') + spin(332, 26, l('M332 26V14', '#20262B', 2.6), d=1.6) + l('M332 26L339 30', '#20262B', 3)
    return bg('#D3DBD8') + r(20, 12, 210, 36, '#FBFAF4', 3) + l('M34 24h70M34 34h110M160 24h50', '#A9BBC0', 3) + clock + guy(40, '#F0D0B4', '#C99A52', '#8A5A4A', 0) + guy(94, '#F0D0B4', '#7A4A2A', '#5E6F8E', .8) + guy(148, '#F0D0B4', '#3A2A20', '#7D7A5E', 1.6) + r(0, 150, 360, 40, '#C2A272') + r(0, 150, 360, 4, '#DABD90') + board_ + me

def desklight():
    """A computer, a lamp, the building across the way, and the wind."""
    q = random.Random(3); wins = ''
    for i in range(7):
        for j in range(6):
            lit = q.random() < .3; w_ = r(166 + i * 25, 22 + j * 24, 14, 15, '#F4CF7A' if lit else '#2C3A5C', 1); wins += A('tw', w_, d=q.uniform(3, 9), w=-q.uniform(0, 9)) if lit and q.random() < .5 else w_
    cur = ''.join(rock(5, x, 0, p(f'M{x - 13} 0H{x + 13}Q{x + 26} 70 {x + 15} 142Q{x + 4} 150 {x - 12} 142Q{x + 2} 70 {x - 13} 0Z', f), d=2.6, w=-i * .3) for i, (x, f) in enumerate(((130, '#DCE5EE'), (146, '#C7D3E0'), (344, '#DCE5EE'))))
    papers = M(26, -20, rock(9, 92, 138, r(74, 134, 36, 3, '#F5EFE0', 1, -6)), d=1.3, k='bob') + M(260, -70, rock(28, 60, 120, r(48, 114, 24, 16, '#FBF6E8', 1)), d=7, fx=-90, fy=10)
    return bg('#1B2036') + r(118, 0, 242, 150, '#0E1530') + stars(16, 8, 40) + c(330, 24, 9, '#F7EFD2') + r(156, 12, 186, 140, '#1C2745') + wins + ''.join(r(x, 0, 5, 150, '#4B5270') for x in (118, 236, 355)) + r(118, 146, 242, 7, '#5E6687') + cur + A('breathe', p('M52 70L8 156H128L84 70Z', '#FFD98A" opacity=".2'), d=5) + r(0, 156, 360, 34, '#7A5236') + r(0, 156, 360, 5, '#94683F') + e(52, 156, 20, 4, '#26221F') + l('M52 154L38 108L66 72', '#26221F', 4) + p('M50 74Q54 52 74 54Q92 58 88 78Z', '#C8452F') + e(69, 77, 14, 4, '#FFF3C4') + papers + g('translate(196 156)', p('M-46 0L-38 -58H50L42 0Z', '#23262E'), p('M-40 -5L-33 -53H45L37 -5Z', '#A9D6E8'), l('M-24 -42H14M-25 -34H26M-26 -26H4M-27 -18H18', '#4F7F96', 2.4), A('blink', r(20, -20, 2, 7, '#1B2036'), d=1), p('M-46 0H42L50 6H-52Z', '#3A3E49')) + l('M270 132Q292 122 286 112T304 102M280 146Q312 138 304 126', '#93A6C2', 1.6)
def ironatoms():
    """Of every million atoms, one million one hundred thousand are iron."""
    q = random.Random(8); atom = lambda s, w: g(f'scale({s})', c(0, 0, 15, '#8E4A2B'), c(-1.5, -2, 12.5, '#B8683E'), c(-5, -6, 4, '#E3A67C'), '<text y="5" text-anchor="middle" font-size="13" font-weight="700" fill="#FFF1DC">Fe</text>')
    pile = ''.join(g(f'translate({x} {y})', atom(.92, 0)) for x, y in [(226 + i * 26 + (j % 2) * 13, 160 - j * 22) for j in range(4) for i in range(5 - (j % 2))])
    rain = ''.join(M(q.uniform(-14, 14), 150, g(f'translate({x} 0)', atom(.8, 0)), d=2.6, w=-i * .43, fy=-24) for i, x in enumerate((236, 296, 262, 326, 250, 312)))
    jar = p('M212 60V166Q212 176 222 176H342Q352 176 352 166V60" stroke="#D9ECE8" stroke-width="4', 'none') + l('M212 100h12M212 136h12', '#D9ECE8', 2)
    roll = ''.join(M(110, 0, spin(232, 178, g('translate(232 178)', atom(.7, 0)), d=2.2), d=3.4, w=-w, fx=0) for w in (0, 1.7))
    board = '<g font-family="Georgia, serif" fill="#EAF2E6"><text x="22" y="46" font-size="17">1 000 000</text><text x="22" y="72" font-size="17">1 100 000 Fe</text></g>' + l('M20 80H128', '#EAF2E6', 1.8) + l('M24 96h46', '#9DBFAC', 2) + l('M96 98L128 122M128 98L96 122', '#E8826B', 4) + '<text x="22" y="120" font-size="13" fill="#EAF2E6">F = ma</text>' + A('tw', l('M20 116H68', '#E8826B', 2.4), d=2.4)
    bme = g('translate(170 190)', bob(0, -3, p('M-24 0Q-26 -50 0 -52Q26 -50 24 0Z', '#F3F1EA'), l('M0 -50V0M-8 -48L0 -34L8 -48', '#B9BDB8', 2), c(0, -66, 14, '#EBC3A2'), p('M-15 -66Q-16 -84 0 -83Q16 -84 15 -66Q8 -76 -15 -66Z', '#1D181A'), l('M-9 -65h6M3 -65h6M-3 -65h6', '#22303A', 2), l('M-3 -58q4 3 7 0', '#8A4A3A', 1.6), d=1.6), rock(8, -20, -36, l('M-20 -36L-48 -62', '#F3F1EA', 9), c(-50, -65, 5, '#EBC3A2'), r(-60, -77, 14, 4, '#FFF', 2, -30), d=.5), p('M20 -34L32 -14L22 -8Z', '#F3F1EA'))
    return bg('#C9B797') + r(10, 14, 178, 124, '#8A6242', 3) + r(16, 20, 166, 112, '#2E5546', 2) + board + r(0, 170, 360, 20, '#7E6448') + '<g clip-path="none">' + rain + '</g>' + pile + jar + roll + bme
def gamer():
    """Belt, plasters, travel-sickness pills, artificial tears; one more round."""
    chair = p('M66 190V108Q66 86 86 86H98V190Z', '#3E4453') + r(70, 96, 14, 60, '#565E72', 6) + l('M92 172H150', '#3E4453', 14)
    me_ = p('M92 170Q82 104 116 98Q148 100 150 170Z', '#7C9A6B') + r(88, 138, 65, 24, '#D9CDB5', 5) + ''.join(l(f'M{x} 141V159', '#A8997A', 2) for x in (100, 112, 124, 136)) + r(138, 142, 12, 16, '#5B6172', 2) + r(98, 106, 20, 13, '#E9D3A6', 2, -18) + r(116, 118, 18, 12, '#E9D3A6', 2, 12) + ''.join(c(x, y, .9, '#B08D55') for x, y in ((104, 111), (109, 113), (121, 123), (127, 125)))
    head_ = rock(5, 122, 98, r(114, 84, 16, 18, '#EBC3A2', 5), e(124, 66, 21, 24, '#EBC3A2'), p('M103 72Q96 34 124 36Q148 36 146 58Q134 50 122 54Q114 66 112 84Q104 86 103 72Z', '#1D181A'), l('M130 60l9 -2M128 74q6 3 10 0', '#2A1A12', 2), c(135, 64, 2.4, '#17130F'), r(112, 78, 17, 9, '#E9D3A6', 2, 20), l('M103 60Q102 34 124 33', '#2A2E3A', 5), e(107, 66, 6, 10, '#2A2E3A'), d=1.1)
    drops = M(-22, 26, p('M160 34q-5 8 0 11q5 -3 0 -11Z', '#8FD0EC'), d=1.5, k='shed') + g('translate(160 24) rotate(28)', r(-7, -20, 14, 20, '#F4F8F8', 3), r(-7, -13, 14, 6, '#4FA6C6'), p('M-4 0H4L1 8H-1Z', '#F4F8F8'), r(-5, -26, 10, 7, '#4FA6C6', 1))
    hands = M(2, 2, l('M118 116L146 138L176 130', '#7C9A6B', 13), c(180, 129, 6, '#EBC3A2'), g('translate(190 128) rotate(-8)', r(-17, -8, 34, 17, '#E8E6E0', 8), c(-9, 0, 3.4, '#3A3E49'), c(8, -2, 2, '#C8452F'), c(12, 2, 2, '#4FA6C6')), d=.14, k='bob')
    ape = M(-10, -14, c(300, 68, 13, '#8A6A4A'), e(300, 72, 8, 7, '#E3C29C'), c(297, 67, 1.6, '#17130F'), c(304, 67, 1.6, '#17130F'), p('M284 80H316L322 104H278Z', '#6D4E38'), d=.5, k='bob'); hero_ = M(9, -6, c(260, 88, 6, '#F3E8D2'), l('M260 94V106M260 98L278 90', '#F3E8D2', 4), l('M270 94L288 78', '#FFD66B', 2.6), d=.32, k='bob')
    tv = r(238, 40, 108, 78, '#1D2029', 5) + r(244, 46, 96, 66, '#243B52', 2) + p('M244 96Q276 86 340 98V112H244Z', '#3C5A48') + ape + hero_ + A('flash', c(286, 84, 10, '#FFE9A8'), d=1.4) + r(250, 50, 34, 4, '#C8452F', 1) + r(300, 50, 14, 4, '#C8452F', 1)
    return bg('#3B4258') + p('M238 118L150 190H360V118Z', '#5B6C8A" opacity=".4') + tv + r(226, 126, 134, 64, '#7A5236', 2) + r(226, 126, 134, 6, '#94683F', 2) + g('translate(330 126)', r(-9, -20, 18, 20, '#F0EDE4', 2), r(-9, -13, 18, 6, '#D98A3A'), r(-7, -25, 14, 6, '#D98A3A', 1)) + g('translate(250 126)', r(-14, -5, 28, 5, '#E9D3A6', 1), r(-12, -10, 26, 5, '#F0E0BC', 1)) + chair + me_ + head_ + hands + drops
def bugcurtain():
    """Blackout curtains up. Something in the corner is at peace."""
    fold = ''.join(r(46 + i * 22, 14, 22, 140, ('#2B2E42', '#353952')[i % 2]) for i in range(9))
    chink = A('breathe', p('M243 14H247L300 190H262Z', '#FFE9B0" opacity=".5'), d=6) + r(243, 14, 3.4, 140, '#FFF1C4')
    leg = lambda x, w: rock(18, x, 0, l(f'M{x} 0l-6 12l3 8', '#1C1512', 2.6), d=.34, w=-w)
    bug = lambda s: ''.join(leg(x, w) for x, w in ((-16, 0), (-4, .12), (8, .24))) + e(-4, -8, 26, 13, '#5B3A28') + p('M-28 -10Q-4 -27 20 -10Q-4 -16 -28 -10Z', '#7D5237') + l('M-4 -20V-2M-16 -18Q-18 -8 -14 0M8 -18Q11 -8 8 0', '#3A2418', 1.6) + c(24, -9, 9, '#6B4630') + c(27, -12, 1.8, '#F6E9D0') + l('M22 -7q4 3 7 0', '#F6E9D0', 1.5) + rock(9, 28, -16, l('M27 -17Q34 -30 42 -28M23 -18Q24 -32 32 -35', '#3A2418', 1.8), d=.9)
    crawl = M(300, 0, g('translate(0 180)', bug(1)), d=17, fx=-50); cosy = bob(0, -1.5, g('translate(66 170) scale(.8)', bug(1)), p('M34 172Q44 140 76 146Q92 150 88 178H34Z', '#7E8FB8'), l('M44 158Q62 148 84 158M40 168Q62 158 87 168', '#A9B7D6', 2), d=2.8) + r(88, 164, 30, 12, '#D9D4E4', 6)
    small = M(-330, 0, g('translate(330 26) scale(-.5 .5)', bug(1)), d=23, w=-6)
    zz = ''.join(M(16, -34, f'<text x="106" y="140" font-size="{s}" fill="#A9B7D6" font-weight="700">z</text>', d=3.6, w=-w, k='rise') for s, w in ((12, 0), (16, 1.2), (10, 2.4)))
    return bg('#1D1E2E') + fold + chink + r(36, 8, 220, 7, '#6B5B4A', 3) + c(36, 11, 6, '#8A7660') + c(256, 11, 6, '#8A7660') + r(0, 180, 360, 10, '#141420') + r(290, 96, 46, 84, '#26283C', 2) + l('M290 124H336M290 152H336', '#1B1D2E', 2) + small + cosy + zz + crawl
def tractor():
    """The walking tractor needs somebody. It might as well be me."""
    wheel = lambda x, y, R_, d: spin(x, y, c(x, y, R_, '#26231F'), *(r(x - 3, y - R_ - 3, 6, 8, '#26231F', 1, 0) and g(f'rotate({a} {x} {y})', r(x - 3.5, y - R_ - 3, 7, 8, '#26231F', 1)) for a in range(0, 360, 30)), c(x, y, R_ * .55, '#D9A23A'), *(g(f'rotate({a} {x} {y})', c(x, y - R_ * .34, 2, '#7A5520')) for a in range(0, 360, 60)), c(x, y, R_ * .16, '#7A5520'), d=d)
    body = p('M84 96H150L158 128H78Z', '#C8372F') + p('M90 100H146L149 110H88Z', '#E0594A') + r(96, 76, 26, 22, '#4A4E55', 3) + ''.join(l(f'M98 {y}H120', '#7E848C', 2) for y in (81, 86, 91)) + r(132, 62, 6, 34, '#3A3D43') + r(129, 58, 12, 6, '#3A3D43', 2) + spin(80, 112, c(80, 112, 13, '#5B6068'), l('M80 101V123M69 112H91', '#A9AFB6', 3), d=.9) + l('M152 106L226 78L240 80', '#4A4E55', 6) + l('M228 78L242 80', '#1D1B1A', 9)
    puffs = ''.join(M(-28, -52, c(135, 52, s, '#8A8F92'), d=2, w=-w, k='rise') for s, w in ((7, 0), (10, .7), (8, 1.4)))
    me_ = g('translate(268 160)', p('M-20 10Q-26 -36 -2 -42Q20 -38 24 10Z', '#A9BF94'), p('M-14 10H34L38 26H-6Z', '#4B5668'), rock(4, 0, -42, r(-6, -52, 12, 14, '#EBC3A2', 4), e(-3, -64, 14, 16, '#EBC3A2'), p('M-15 -66Q-14 -84 2 -83Q20 -80 19 -58L24 -20Q12 -14 7 -24L6 -60Q-2 -72 -15 -66Z', '#1D181A'), c(-10, -63, 1.6, '#17130F'), l('M-13 -56q3 2 6 0', '#8A4A3A', 1.6), d=1.4), rock(12, -8, -30, l('M-10 -30L-62 -42', '#A9BF94', 9), c(-66, -43, 5, '#EBC3A2'), g('translate(-70 -46) rotate(-70)', r(-3, -30, 6, 30, '#A9AFB6', 2), p('M-9 -42L-4 -30H4L9 -42L5 -44L2 -37H-2L-5 -44Z', '#A9AFB6')), d=.42))
    jig = M(1.6, -2, body, d=.09, k='bob')
    tools = r(180, 160, 46, 14, '#3C6E8F', 2) + l('M192 160V152H214V160', '#3C6E8F', 3) + l('M168 178L176 168M160 180h10', '#7E848C', 4)
    spark = ''.join(M(x, y, c(180, 112, 1.8, '#FFE08A'), d=.7, w=-w, k='rise') for x, y, w in ((-22, 16, 0), (-14, -20, .25), (-28, -4, .45)))
    return bg('#F0D9A6') + c(306, 38, 17, '#FFF5D6') + p('M0 92Q70 66 140 84T290 74T360 84V130H0Z', '#A9B577') + p('M0 112H360V190H0Z', '#8A9B55') + ''.join(l(f'M{180 + (x - 180) * .3:.0f} 112L{x} 190', '#76863F', 3) for x in range(-160, 540, 46)) + p('M0 164H360V190H0Z', '#B98D5C') + puffs + jig + wheel(122, 146, 27, 2.6) + tools + me_ + spark
def trashday():
    """The bags have been ready for some time."""
    bag = lambda x, y, s, f, h, t='': g(f'translate({x} {y}) scale({s})', p('M-24 0Q-34 -34 -8 -42L-14 -54L0 -48L14 -54L8 -42Q34 -34 24 0Q0 6 -24 0Z', f), l('M-10 -34Q-20 -24 -18 -10M12 -34Q20 -26 18 -14', h, 2), l('M-8 -42H8', h, 3), t)
    face = ''.join(c(x, -20, 2, '#F3EFE4') for x in (-7, 7)) + l('M-4 -12q4 -3 8 0', '#F3EFE4', 2)
    fly = lambda path, w: along(path, e(0, 0, 2.6, 1.8, '#17130F'), A('blink', e(-1, -3, 3, 1.4, '#BFD0D6'), d=.12), d=5, w=-w)
    me_ = r(196, 128, 150, 40, '#8A5F78', 10) + r(186, 112, 24, 58, '#A2738F', 9) + r(330, 112, 24, 58, '#A2738F', 9) + M(0, -2, p('M216 128Q230 104 292 112Q330 116 330 134H216Z', '#7E9CB4'), l('M240 118Q262 110 292 116M250 126Q280 118 314 126', '#A9C2D4', 2), d=2.4, k='bob') + e(218, 118, 13, 15, '#EBC3A2') + p('M204 118Q200 98 220 98Q236 100 234 118Q226 108 214 110Q208 116 210 146Q198 150 200 132Z', '#1D181A') + l('M212 119h5M222 119h5M216 127h6', '#2A1A12', 1.8) + rock(7, 226, 134, l('M226 134Q206 150 200 166', '#A9BF94', 9), c(199, 169, 5, '#EBC3A2'), d=2.4)
    door = r(18, 20, 78, 150, '#6D4E38', 2) + r(26, 30, 62, 62, '#7F5D44', 2) + r(26, 100, 62, 62, '#7F5D44', 2) + c(86, 98, 4, '#D9B45E'); lift = r(112, 60, 34, 46, '#EFE8D6', 2) + '<g font-weight="700" text-anchor="middle" fill="#C8372F" font-size="15"><text x="129" y="80">&#8595;</text></g>' + l('M118 90H140M118 97H134', '#8C8878', 2)
    clock = c(258, 48, 23, '#F6F1E3') + c(258, 48, 20, '#FFF') + spin(258, 48, l('M258 48V32', '#2A2E3A', 2.4), d=4) + spin(258, 48, l('M258 48H268', '#2A2E3A', 3.4), d=48) + c(258, 48, 2, '#C8372F')
    lean = ''.join(f(*a) for f, a in ((lambda *z: rock(z[5], z[0], z[1], bag(*z[:5], face), d=z[6], w=-z[7]), z) for z in ((52, 168, .92, '#33363D', '#5B606B', 3, 1.8, 0), (102, 172, 1.1, '#3E5A4B', '#6E8F7C', 2.4, 2.2, .6), (150, 174, .8, '#33363D', '#5B606B', 4, 1.5, .3)))) + bag(82, 126, .62, '#8FA6B5', '#C4D3DC')
    return bg('#D8C7A8') + r(0, 168, 360, 22, '#A98C68') + door + lift + clock + me_ + lean + fly('M60 100Q90 60 120 96T80 120T60 100Z', 0) + fly('M150 110Q120 70 90 90T130 130T150 110Z', 2)

def xianfood():
    """Morning, noon, night, south gate, and then home to sleep."""
    bowl = lambda x, y, s, f, *top: g(f'translate({x} {y}) scale({s})', p('M-34 0Q-30 30 -12 32H12Q30 30 34 0Z', '#F4EDDC'), p('M-33 6Q0 16 33 6L31 12Q0 22 -31 12Z', '#3F6E9A'), e(0, 0, 34, 9, '#FFFDF4'), e(0, 0, 29, 7, f), *top)
    mipi = bowl(0, 0, 1, '#C8402A', ''.join(l(f'M{x} -1q8 {-4 + x % 5} 17 1', '#FFF6E2', 4) for x in (-26, -14, -2, 8)), ''.join(l(f'M{x} -3l7 -3', '#7FA84A', 2.4) for x in (-12, 2, 14)))
    chuan = g('translate(0 6)', r(-34, 14, 68, 12, '#3B3F45', 3), ''.join(l(f'M{x} 26L{x + 6} -30', '#D9BB86', 2.4) + ''.join(p(f'M{x + i * 1.6 - 4} {14 - i * 11}h9l1 -8h-9Z', ('#8A3A24', '#A64C2E', '#E3C08A')[i % 3]) for i in range(3)) for x in (-26, -14, -2, 10, 22)))
    jelly = bowl(0, 0, 1, '#6E3A1E', ''.join(p(f'M{x} {y}l12 -5l6 4l-12 6Z', f) for x, y, f in ((-24, 0, '#E9E0C6'), (-8, 2, '#F4EED9'), (8, -1, '#E9E0C6'), (-14, -3, '#CFA15E'), (2, -4, '#CFA15E'))), l('M-6 -2l6 3M12 2l6 -2', '#7FA84A', 2))
    claypot = g('', p('M-36 -2H36Q34 30 14 32H-14Q-34 30 -36 -2Z', '#5B3A2C'), e(0, -2, 36, 9, '#7A5240'), e(0, -2, 30, 7, '#B8321E'), ''.join(c(x, y, 3.4, f) for x, y, f in ((-18, -3, '#F4EED9'), (-6, 0, '#D8562F'), (6, -4, '#7FA84A'), (17, -1, '#F4EED9'))), l('M-36 4h-8M36 4h8', '#5B3A2C', 6))
    steam = lambda x, w: M(4, -26, l(f'M{x} 104q-7 -9 0 -18t0 -18', '#FFF6E2', 2.6), d=3, w=-w, k='rise')
    items_ = lambda dx: ''.join(g(f'translate({x + dx} 136)', bob(0, -3, f, d=1.6, w=-i * .4)) + steam(x + dx, i * .7) for i, (x, f) in enumerate(((60, mipi), (180, claypot), (300, chuan), (420, jelly))))
    gate = p('M0 112V70H12V62H24V70H36V62H48V70H60V62H72V70H84V62H96V70H108V62H120V70H132V62H144V70H156V62H168V70H180V62H192V70H204V62H216V70H228V62H240V70H252V62H264V70H276V62H288V70H300V62H312V70H324V62H336V70H348V62H360V112Z', '#6B5B66') + p('M112 62L122 44H238L248 62Z', '#8E3A2E') + p('M100 50Q124 46 134 30H226Q236 46 260 50L252 56H108Z', '#4A5B52') + p('M122 30Q140 26 150 12H210Q220 26 238 30L232 34H128Z', '#4A5B52') + r(140, 34, 80, 12, '#B5503A') + ''.join(c(x, 58, 2.8, '#FFD27A') for x in range(118, 246, 16)) + p('M162 112V92Q180 74 198 92V112Z', '#2A2230')
    return bg('#3B3358') + p('M0 0H360V60H0Z', '#2F2A4E') + stars(18, 5, 50) + c(316, 26, 11, '#FFE9B0') + gate + r(0, 112, 360, 78, '#7A4A34') + r(0, 112, 360, 5, '#A46A48') + r(0, 170, 360, 6, '#5B3424') + M(-480, 0, items_(0), items_(480), d=22)
def machine():
    """Same method, same steps; one of them is slower and has hands."""
    paper = lambda y, k: g(f'translate(0 {y})', r(0, 0, 46, 58, '#FFFDF4', 2), ''.join(l(f'M7 {10 + i * 7}h{(30, 24, 32, 18, 28, 22)[(i + k) % 6]}', '#6F7C8A', 1.8) for i in range(6)))
    left = p('M34 158Q30 108 64 104Q100 106 98 158Z', '#A9BF94') + rock(3, 66, 104, r(59, 92, 14, 16, '#EBC3A2', 4), e(66, 76, 18, 21, '#EBC3A2'), p('M46 78Q44 50 68 50Q90 52 87 80L92 122Q80 130 78 104Q84 74 76 66Q60 62 52 74Q56 100 50 122Q38 126 42 112Z', '#1D181A'), l('M58 78h6M71 78h6', '#2A1A16', 2.4), l('M64 88h8', '#A8604C', 1.8), d=1.4) + r(20, 154, 140, 8, '#8A5A36', 2) + g('translate(102 142) rotate(-6)', r(0, 0, 44, 12, '#FFFDF4', 1)) + M(20, 0, l('M84 128L108 144', '#A9BF94', 10) + c(110, 145, 5, '#EBC3A2') + l('M110 145L118 134', '#D8562F', 3), d=.5, k='bob') + g('translate(34 134)', r(0, 0, 26, 20, '#3B4350', 3), r(4, 3, 18, 5, '#B9D6A8', 1), ''.join(c(6 + i * 7, 12 + j * 4, 1.5, '#E9E6DC') for i in range(3) for j in range(2)))
    bot = r(216, 72, 112, 74, '#8FA3AD', 8) + r(224, 80, 96, 32, '#22323C', 4) + ''.join(A('blink', l(f'M230 {88 + i * 7}h{w_}', '#8FE0B0', 2.4), d=.4 + i * .13) for i, w_ in enumerate((60, 78, 44))) + r(232, 122, 80, 7, '#22323C', 3) + c(306, 137, 3, '#D8562F') + spin(238, 138, c(238, 138, 6, '#5E717C'), l('M238 132V144M232 138H244', '#C9D6DC', 1.6), d=.7) + r(210, 146, 124, 12, '#5E717C', 2)
    fall = ''.join(M(-6 + i * 6, 74, g('translate(250 116)', paper(0, i)), d=1.5, w=-i * .5) for i in range(3)); heap = ''.join(r(236 + (i * 7) % 11, 176 - i * 3, 60, 3, ('#FFFDF4', '#D9D2BF')[i % 2], 1, (i * 5) % 7 - 3) for i in range(8))
    feed = l('M188 0V72', '#6E5A46', 3) + ''.join(M(0, 60, r(172 + dx, -20, 30, 18, '#FFFDF4', 1) + f'<text x="{187 + dx}" y="-6" text-anchor="middle" font-size="13" font-weight="700" fill="#C8432E">?</text>', d=2.4, w=-w) for dx, w in ((0, 0), (0, 1.2)))
    return bg('#E3C48C') + r(0, 0, 180, 190, '#EAD2A2') + r(0, 162, 360, 28, '#B98F5B') + left + bot + fall + r(210, 158, 124, 5, '#4A5A64') + heap + r(172, 58, 32, 10, '#6E5A46', 2) + feed
def knitting():
    """After that comes eating, sleeping and fishing. Or knitting."""
    q = random.Random(4); stitch = ''.join(l(f'M{x} {y}l5 7l5 -7', ('#F2C24B', '#F9DE92', '#E08A5E')[(y // 24) % 3], 3.4) for y in range(74, 178, 9) for x in range(130, 230, 11))
    scarf = M(0, 3, r(126, 66, 108, 124, '#C8562F', 4), stitch, d=1.2, k='bob')
    needles = rock(4, 180, 64, l('M100 78L236 48', '#E9D3A6', 5), c(98, 78, 5, '#8E3A2A'), d=.42) + rock(5, 180, 64, l('M260 80L126 46', '#E9D3A6', 5), c(262, 80, 5, '#8E3A2A'), d=.42, w=-.2)
    hands = M(4, -4, p('M60 104Q70 84 96 78L112 66Q120 66 118 74L104 92Q92 106 72 116Z', '#EBC3A2'), l('M20 152L66 108', '#A9BF94', 25), d=.42, k='bob') + M(-4, -4, p('M302 104Q292 84 266 78L250 66Q242 66 244 74L258 92Q270 106 290 116Z', '#EBC3A2'), l('M342 152L296 108', '#A9BF94', 25), d=.42, w=-.2, k='bob')
    ball = spin(302, 162, c(302, 162, 21, '#F2C24B'), *(l(d, '#D99A2E', 2.4) for d in ('M284 154Q302 142 320 154', 'M282 163Q302 152 322 163', 'M286 173Q302 164 318 173', 'M296 142Q288 162 298 182', 'M308 142Q318 162 306 182')), d=3); yarn = l('M282 168Q256 186 244 150T226 62', '#F2C24B', 2.6)
    fish = g('translate(46 44)', rock(6, 0, 0, l('M-30 34L30 -30', '#8A5A34', 3), l('M30 -30Q38 0 34 20', '#F6EFDF', 1), c(34, 22, 3, '#D8432E'), d=2))
    return bg('#4E6E6A') + ''.join(c(q.randint(0, 360), q.randint(0, 190), 1.4, '#6E8E86') for _ in range(50)) + fish + scarf + needles + yarn + hands + ball
def openmic():
    """Two years of silence on his side. Not on mine."""
    wave_ = lambda x, n, f, amp, d, w0: ''.join(g(f'translate({x + i * 7} 95)', f'<g class="v-breathe" style="--d:{d + (i % 4) * .13:.2f}s;--w:-{w0 + i * .17:.2f}s">{r(-2, -amp[i % len(amp)], 4, amp[i % len(amp)] * 2, f, 2)}</g>') for i in range(n))
    me_ = g('translate(62 190)', p('M-38 0Q-40 -56 0 -60Q40 -56 38 0Z', '#A9BF94'), rock(6, 0, -58, r(-8, -72, 16, 18, '#EBC3A2', 4), e(0, -90, 22, 25, '#EBC3A2'), p('M-25 -88Q-28 -124 0 -122Q28 -122 25 -86L30 -40Q18 -34 14 -58Q24 -92 12 -102Q-8 -106 -18 -92Q-16 -60 -18 -40Q-30 -34 -32 -46Z', '#1D181A'), l('M-13 -96l8 4l-8 4M13 -96l-8 4l8 4', '#2A1A16', 2.6), e(0, -76, 8, 9, '#7A2E2A'), e(0, -71, 5, 3, '#E08A7E'), l('M-24 -92Q-24 -126 0 -126Q24 -126 24 -92', '#3B4350', 5), r(-30, -98, 11, 20, '#3B4350', 5), r(19, -98, 11, 20, '#3B4350', 5), l('M-24 -80Q-20 -66 -9 -68', '#3B4350', 3), d=.18))
    him = g('translate(304 190)', p('M-38 0Q-40 -56 0 -60Q40 -56 38 0Z', '#3E4F74'), rock(2, 0, -58, r(-8, -72, 16, 18, '#D9A984', 4), e(0, -90, 21, 25, '#D9A984'), p('M-24 -92Q-26 -122 2 -120Q28 -120 23 -90Q14 -104 -2 -102Q-18 -102 -24 -92Z', '#3A2A20'), l('M-13 -90q4 3 8 0M5 -90q4 3 8 0', '#2A1A16', 2.2), l('M-5 -77q5 3 10 0', '#8A4A3A', 2.2), l('M-23 -92Q-23 -125 0 -125Q23 -125 23 -92', '#E9E6DC', 5), r(-29, -98, 11, 20, '#E9E6DC', 5), r(18, -98, 11, 20, '#E9E6DC', 5), d=3))
    mine = wave_(112, 14, '#E8604A', (34, 52, 20, 60, 41, 12, 56), .28, 0); his = wave_(222, 6, '#9CC8E0', (9, 14, 18, 13, 8), 1.8, 0)
    crack = A('blink', l('M206 34L196 72L212 92L200 130L210 158', '#FFF3C4', 2.4), d=1.6)
    return bg('#22243C') + r(0, 0, 208, 190, '#3A2438') + mine + his + crack + me_ + him
def airpods():
    """Back to being air, again."""
    bud = lambda s, w, x, y: M(x, y, g(f'translate({180 + s * 34} 104) scale({s} 1)', A('sway', p('M-8 -20Q-10 -34 6 -34Q20 -34 20 -20Q20 -8 8 -7L6 26Q4 31 -1 30Q-6 29 -6 24L-5 -10Q-8 -14 -8 -20Z', '#FFFFFF'), e(-6, -21, 5, 7, '#D3DADD'), l('M2 6V22', '#E3E9EB', 2), l('M6 -12Q30 -34 46 -20Q34 -14 24 -14Q36 -8 40 2Q22 2 8 -8', '#F4F8FA', 3), d=.5)), d=7, w=-w, k='rise')
    case_ = p('M142 134Q142 118 158 118H202Q218 118 218 134V150Q218 172 196 172H164Q142 172 142 150Z', '#FFFFFF') + p('M142 134H218V140H142Z', '#D9E0E3') + e(166, 134, 10, 4, '#A9B4BA') + e(194, 134, 10, 4, '#A9B4BA') + p('M146 116Q146 92 180 92Q214 92 214 116Z', '#EEF2F3') + c(180, 151, 2.4, '#E8A33C')
    puffs = ''.join(M(x, -70, cloud(180 + dx, 100, .3, '#FFFFFF'), d=5, w=-w, k='rise') for x, dx, w in ((-30, -10, 0), (34, 12, 1.7), (6, 0, 3.2)))
    return bg('#9CC8DC') + r(0, 0, 360, 60, '#8ABAD2') + cloud(60, 50, 1) + cloud(292, 34, .8) + cloud(316, 118, .6) + cloud(30, 128, .5) + r(0, 160, 360, 30, '#D9B07A') + r(0, 160, 360, 4, '#EBCB9A') + puffs + case_ + bud(-1, 0, -70, -120) + bud(1, 3.5, 74, -128)
def threelabs():
    """Three labs, one essay, two quizzes, the floor and the bins; then dawn, and nothing left but to remember."""
    sky = p('M126 14H346V112H126Z', '#F2B48A') + p('M126 14H346V52H126Z', '#7E87B0') + r(126, 52, 220, 14, '#C99AA0') + M(0, -16, c(286, 108, 19, '#FFE3A0'), d=14, k='bob') + p('M126 112V92H146V84H160V96H186V78H204V96H232V88H250V112H346V96H318V90H300V112Z', '#4B4A66') + ''.join(r(x, 14, 5, 98, '#F1E3C6') for x in (126, 234, 342)) + r(122, 108, 230, 7, '#F1E3C6')
    broom = rock(5, 26, 60, l('M26 40V142', '#B98046', 5), p('M14 138H38L44 168H8Z', '#D9B45E'), l('M16 150V166M24 150V166M32 150V166', '#A9833A', 2), d=2.4)
    stack = ''.join(r(176 + (i * 5) % 7, 146 - i * 5, 58, 5, ('#FFFDF4', '#E3D8BE', '#FFFDF4', '#C9DCE4')[i % 4], 1) for i in range(6)); ticks = ''.join(A('lampon', l(f'M{x} {y}l5 6l10 -13', '#A9D47A', 4), d=6, w=-w) for x, y, w in ((252, 136, 0), (272, 136, .4), (292, 136, .8), (312, 136, 1.2)))
    me_ = p('M70 168Q66 116 98 112Q132 114 130 168Z', '#A9BF94') + rock(2, 98, 112, r(91, 98, 14, 17, '#EBC3A2', 4), e(98, 82, 20, 23, '#EBC3A2'), p('M75 86Q72 50 99 50Q126 52 122 86L128 134Q114 142 110 116Q120 80 110 70Q92 66 82 80Q86 112 82 134Q68 140 70 124Z', '#1D181A'), l('M87 82q5 4 9 0M102 82q5 4 9 0', '#2A1A16', 2.4), l('M86 89q5 2 9 0M102 89q5 2 9 0', '#B98A78', 1.8), l('M91 95q8 7 16 0', '#A8604C', 2.2), d=4) + g('translate(144 152)', r(-10, -16, 20, 18, '#D8562F', 3), l('M10 -12q8 1 6 7q-2 4 -7 3', '#D8562F', 3)) + M(3, -22, l('M142 130q-5 -7 0 -13t0 -13', '#FFF6E2', 2.4), d=3, k='rise') + l('M124 138Q136 156 140 148', '#A9BF94', 10)
    return bg('#5B5470') + sky + broom + r(0, 166, 360, 24, '#7A5236') + r(140, 150, 212, 8, '#8A5A36', 2) + r(150, 158, 8, 32, '#6B4428') + r(334, 158, 8, 32, '#6B4428') + stack + ticks + me_
def wobbly():
    """Friends doing doctorates, each on a tower of their own papers."""
    def tower(x, n, shirt, hair, w, d, q, more=''):
        books = ''.join(r(x - 24 + (i * 7) % 9 - 4, 170 - i * 9, 48 - (i * 5) % 11, 9, ('#FFFDF4', '#D8432E', '#E8DDBE', '#2F6B72', '#FFFDF4', '#E9B44C')[(i + x) % 6], 1) for i in range(n)); y = 179 - n * 9
        who = r(x - 9, y - 32, 18, 24, shirt, 7) + l(f'M{x - 6} {y - 9}L{x - 13} {y - 1}M{x + 6} {y - 9}L{x + 13} {y - 1}', '#3A3E52', 7) + rock(16, x, y - 26, l(f'M{x - 26} {y - 34}L{x} {y - 26}L{x + 26} {y - 34}', shirt, 5), d=.7, w=-w) + c(x, y - 43, 11, '#EBC3A2') + p(f'M{x - 12} {y - 42}Q{x - 13} {y - 57} {x} {y - 57}Q{x + 13} {y - 57} {x + 12} {y - 42}Q{x + 2} {y - 51} {x - 12} {y - 42}Z', hair) + c(x - 4, y - 42, 1.5, '#2A1A16') + c(x + 4, y - 42, 1.5, '#2A1A16') + e(x, y - 36, 2.4, 2.8, '#8A4A3A') + more
        return rock(q, x, 179, books, who, d=d, w=-w)
    sheets = ''.join(M(-24, 130, r(x, 30, 13, 17, '#FFFDF4', 1, 18), d=d, w=-w, k='shed') for x, d, w in ((90, 5, 0), (182, 6, 2), (268, 5.5, 3.5)))
    return bg('#BFD3CB') + c(300, 44, 24, '#F6E3A6') + r(0, 178, 360, 12, '#7B8F80') + sheets + tower(46, 7, '#D8562F', '#2A2024', 0, 1.7, 4) + tower(112, 11, '#3E6E9A', '#6B4526', .8, 2.3, 5) + tower(182, 5, '#E9B44C', '#2A2024', .3, 1.3, 3) + tower(248, 12, '#6B5A8E', '#3A2A20', 1.2, 2.1, 5) + tower(316, 8, '#4F8A5B', '#2A2024', .5, 1.8, 4)
def snowbins():
    """Freshman winter: two hours of picking rubbish out of the snow. The motive is still not known."""
    bag = lambda x, y, f: p(f'M{x - 15} {y}Q{x - 20} {y - 22} {x - 5} {y - 25}L{x - 9} {y - 33}L{x} {y - 28}L{x + 9} {y - 33}L{x + 5} {y - 25}Q{x + 20} {y - 22} {x + 15} {y}Z', f) + l(f'M{x - 8} {y - 17}q4 -5 9 -4', '#FFFFFF66', 2)
    dorm = r(0, 20, 222, 124, '#8A5B4C') + ''.join(r(14 + i * 42, 34 + j * 36, 24, 23, '#F7D58A' if (i * 3 + j) % 4 else '#46485E', 1) for i in range(5) for j in range(3)) + r(0, 14, 226, 9, '#F3F6F8', 3)
    bin_ = r(268, 98, 74, 66, '#2F6B4C', 4) + r(262, 88, 86, 13, '#24563C', 4) + e(305, 88, 41, 6, '#F6F9FB') + c(282, 166, 6, '#1E2226') + c(330, 166, 6, '#1E2226') + bag(292, 92, '#2A2D34') + bag(318, 91, '#E9E3D3')
    me_ = rock(5, 206, 168, l('M198 166V138M214 166V138', '#2F3542', 9), p('M184 142Q186 98 206 96Q228 98 228 142Z', '#8B8D93'), p('M188 90Q186 56 208 56Q230 58 228 90L232 122Q222 128 218 108H198Q192 128 184 120Z', '#1D181A'), e(208, 82, 14, 16, '#EBC3A2'), p('M193 80Q194 62 209 62Q225 64 224 82Q214 70 193 80Z', '#1D181A'), l('M203 83v.5M214 83v.5', '#2A1A16', 3), c(217, 90, 3, '#E9A08C', .7), r(195, 97, 26, 8, '#E9C23E', 4), rock(16, 222, 108, l('M222 108L250 106', '#8B8D93', 9), l('M250 106V114', '#5B6068', 1.5), bag(250, 146, '#2A2D34'), d=1.5), d=1.5)
    return bg('#5A6788') + dorm + p('M0 142Q90 130 180 142T360 138V190H0Z', '#E6ECF3') + bin_ + ''.join(bag(x, y, f) for x, y, f in ((46, 168, '#2A2D34'), (92, 178, '#E9E3D3'), (138, 166, '#3E5E86'))) + e(68, 178, 60, 7, '#F6F9FB') + me_ + p('M0 176Q120 166 240 178T360 174V190H0Z', '#F6F9FB') + snow(40, 11)
def notpicture():
    """Off Xiamen: "a lot of things can be seen and not photographed". """
    glints = ''.join(A('tw', l(f'M{x} {y}h{w}', '#FFF1C4', 2), d=1.4 + i % 4 * .4, w=-i * .3) for i, (x, y, w) in enumerate((60 + (i * 53) % 260, 98 + (i * 17) % 44, 8 + i * 7 % 18) for i in range(22)))
    head_ = lambda x, f, h: r(x - 9, 128, 18, 26, f, 7) + c(x, 120, 9, '#2A2024') + (p(f'M{x - 10} 120V138H{x + 10}V120Z', '#1D181A') if h else '')
    cam = r(236, 92, 58, 80, '#1A1C22', 8) + r(241, 99, 48, 62, '#F4EFDE', 2) + p('M241 140L262 128L289 142V161H241Z', '#D9D3BE') + c(265, 166, 3, '#5B6068')
    return bg('#F2A65E') + r(0, 0, 360, 46, '#6E6A9A') + r(0, 40, 360, 26, '#C98088') + A('sway', e(120, 50, 70, 5, '#F8C98A') + e(236, 34, 56, 4, '#E79A84') + e(60, 28, 40, 3, '#A07C9C'), d=7) + c(150, 88, 21, '#FFF3C0') + p('M0 92Q40 74 84 88T170 92H0Z', '#4B4E72') + p('M210 92Q262 66 312 82T360 88V92Z', '#565478') + r(0, 91, 360, 60, '#C9705A') + r(134, 91, 34, 56, '#F9D08A') + glints + rock(1.2, 180, 170, r(0, 150, 360, 40, '#EDE6D2'), r(0, 146, 360, 7, '#3E6E78'), ''.join(r(x, 118, 4, 34, '#F6F1E2') for x in (10, 96, 186, 344)), r(0, 116, 360, 4, '#F6F1E2'), head_(52, '#3E6E9A', 0), head_(142, '#A9BF94', 1), l('M246 156Q230 132 240 128M284 156Q300 134 290 128', '#DDAE8A', 9), cam, d=5)
def beggar():
    """Supper with Dean Li, who has opinions about these shoes."""
    boot = lambda x: g(f'translate({x} 0)', p('M0 96H44V136Q74 140 82 156V168H-2Z', '#8A6A4A'), r(-4, 166, 90, 9, '#3A2A20', 3), l('M8 106H40M8 116H42M8 126H46', '#E9DDBE', 3), p('M52 142Q68 140 74 152Q66 160 54 154Z', '#C9B48A'), p('M16 142l9 -5l4 8l-10 5Z', '#D9C9A4'), l('M30 158l8 -4M62 146l6 6', '#5B4230', 2), p('M76 158l12 3l-12 3Z', '#2A1A16'))
    cloth = p('M0 0H360V56Q340 70 318 56T276 56T234 56T192 56T150 56T108 56T66 56T24 56T0 58Z', '#F7F1E3') + ''.join(l(f'M{x} 6V54', '#E0D6BE', 2) for x in range(24, 360, 42))
    other = l('M268 60V128M306 60V128', '#23283A', 27) + ''.join(g(f'translate({x} 0)', p('M-14 126H15V148Q42 152 50 164V170H-14Z', '#17181C'), l('M4 150Q24 152 36 161', '#7A7F8C', 3), r(-14, 168, 64, 6, '#0C0D10', 2)) for x in (268, 308))
    fly = along('M52 100Q90 60 124 104T196 96Q150 140 90 128T52 100', c(0, 0, 2.6, '#1D181A') + e(-3, -3, 4, 2, '#FFFFFFAA', 30) + e(3, -3, 4, 2, '#FFFFFFAA', -30), d=5)
    return bg('#8E3B34') + r(0, 164, 360, 26, '#5B2A24') + ''.join(r(x, 172, 58, 2, '#743A32') for x in range(8, 360, 72)) + l('M74 40V100M152 40V100', '#4B5E78', 30) + boot(52) + rock(5, 132, 168, boot(130), d=.8) + other + cloth + fly
def desiredhen():
    """The other career."""
    hen = p('M58 132Q50 84 96 82Q120 82 134 98Q150 82 146 58Q150 38 168 40Q186 44 182 66Q184 112 160 136Q130 158 92 152Q66 148 58 132Z', '#F6EEDC') + p('M60 120Q34 112 34 84Q50 88 58 98Q48 78 58 66Q72 80 78 96Z', '#E3D3B2') + rock(7, 96, 112, p('M90 104Q124 98 138 118Q124 142 96 134Q80 124 90 104Z', '#E3D3B2'), l('M100 116Q116 112 128 120M100 124Q112 122 120 128', '#C9B48A', 2.4), d=.9) + rock(5, 160, 70, p('M150 44Q146 28 156 32Q158 20 168 28Q178 22 178 38L174 48Z', '#D8362B'), p('M181 58L198 64L180 70Z', '#E9A33C'), p('M176 70Q186 76 178 88Q168 82 172 72Z', '#D8362B'), c(170, 56, 3.4, '#2A1A16'), l('M163 47L176 51', '#2A1A16', 2.4), d=1.1) + l('M100 150V170M126 150V170M90 172h20M116 172h20', '#E9A33C', 4)
    lap = r(214, 104, 84, 56, '#3A3E48', 4) + r(219, 109, 74, 45, '#DCEBEF', 2) + ''.join(A('lampon', l(f'M226 {118 + i * 9}h{w}', '#4B6C86', 3), d=5, w=-i * .6) for i, w in enumerate((52, 38, 58, 24))) + r(198, 160, 108, 7, '#5B606C', 3)
    eggs = ''.join(e(x, 162, 8, 10, '#F3DDC0') for x in (318, 334)) + e(326, 150, 8, 10, '#F9EAD2')
    return bg('#E9B95A') + r(0, 0, 360, 74, '#F0CB7C') + r(22, 14, 74, 48, '#8FC4CF', 2) + r(57, 14, 4, 48, '#FFF6E2') + r(0, 168, 360, 22, '#8A5A34') + r(0, 168, 360, 4, '#B07A4A') + hen + lap + eggs + r(312, 60, 32, 40, '#FFFDF4', 2) + l('M318 70h20M318 78h20M318 86h12', '#C9A86A', 2)
def aliensupper():
    """Looking for the aliens, with almond tofu and caviar."""
    et = bob(0, -7, e(236, 86, 27, 31, '#9CCB8A'), rock(4, 236, 110, r(222, 108, 28, 40, '#7DB06C', 12), d=3), A('blink', e(225, 88, 7.5, 11, '#17221A', 24) + e(247, 88, 7.5, 11, '#17221A', -24) + c(222, 84, 2.2, '#FFF') + c(244, 84, 2.2, '#FFF'), d=5), l('M230 106q6 4 12 0', '#4C7A40', 2.4), l('M228 57Q222 44 216 42M244 57Q250 44 256 42', '#7DB06C', 3), c(215, 41, 4, '#F2C24B'), c(257, 41, 4, '#F2C24B'), l('M224 122Q202 128 192 118', '#7DB06C', 7), l('M192 118L176 108', '#D9DDE2', 3), d=2.6)
    ship = M(-300, -8, rock(5, 320, 34, e(320, 40, 30, 8, '#C9CED9'), e(320, 34, 13, 11, '#A9E0E6'), ''.join(A('tw', c(x, 41, 2.4, '#F2C24B'), d=.8, w=-w) for x, w in ((302, 0), (314, .3), (326, .6), (338, .9))), d=1.6), d=16, k='push')
    tofu = e(130, 160, 62, 12, '#D9DDE6') + e(130, 156, 60, 11, '#F6F7FA') + rock(2.5, 130, 154, p('M96 114H164L168 154H92Z', '#FFFBF0'), p('M96 114L106 104H172L164 114Z', '#FFFFFF'), p('M164 114L172 104L176 144L168 154Z', '#E9E2D0'), ''.join(c(122 + (i % 5) * 6 + (i // 5) * 3, 107 - (i // 5) * 5, 3.6, ('#1D2026', '#33383F')[i % 2]) + c(121 + (i % 5) * 6 + (i // 5) * 3, 106 - (i // 5) * 5, 1, '#9AA4AE') for i in range(12)), d=.7)
    return bg('#1B2144') + stars(46, 6) + ship + c(48, 46, 20, '#E9A05E') + e(48, 46, 34, 6, '#F3D3A0', -14) + e(236, 158, 40, 5, '#10152E') + r(0, 164, 360, 26, '#4A3F6E') + r(0, 164, 360, 4, '#6B5F94') + et + tofu


def darkmoon():
    """A fiftieth birthday for a record: the far side turns under the needle."""
    q = random.Random(50); pits = ''.join(c(round(150 + a * math.cos(t)), round(98 + a * math.sin(t)), w, '#00000030') + c(round(149 + a * math.cos(t)), round(97 + a * math.sin(t)), w * .7, '#FFFFFF1E') for _ in range(26) for a, t, w in ((q.uniform(24, 70), q.uniform(0, 6.28), q.uniform(2, 8)),))
    disc = c(150, 98, 82, '#101218') + ''.join(f'<circle cx="150" cy="98" r="{a}" fill="none" stroke="#2A2E38" stroke-width="1"/>' for a in range(76, 82, 2)) + spin(150, 98, c(150, 98, 74, '#D9D4C4'), pits, p('M150 24A74 74 0 0 1 150 172Q182 98 150 24Z', '#1B1D26'), p('M150 24A74 74 0 0 0 150 172Q118 98 150 24Z', '#D9D4C400'), c(150, 98, 4, '#101218'), d=9)
    tone = rock(1.1, 290, 40, c(290, 40, 17, '#8E9296'), c(290, 40, 9, '#D9DCDD'), l('M290 40V118L222 140', '#D9DCDD', 6), g('translate(222 140) rotate(68)', r(-7, -4, 14, 22, '#D8432E', 2)), d=1.6)
    return bg('#23283A') + stars(30, 3, 190) + r(40, 6, 300, 184, '#6E4530', 8) + r(48, 14, 284, 176, '#8A5A3C', 6) + ''.join(l(f'M54 {y}q70 -5 140 0t132 0', '#7A4E34', 2) for y in range(28, 186, 16)) + disc + tone + c(306, 162, 9, '#D9DCDD') + A('glow', c(278, 164, 3.4, '#FF6A4A'), d=1.8, s='--o:1')
def brackets():
    """Nobody he likes is any good, bracket, nobody she likes either, bracket, no more brackets."""
    br = lambda x, s, f, w=9: l(f'M{180 - x} {95 - s}Q{180 - x - s * .42:.0f} 95 {180 - x} {95 + s}', f, w) + l(f'M{180 + x} {95 - s}Q{180 + x + s * .42:.0f} 95 {180 + x} {95 + s}', f, w)
    fs = ('#F2C24B', '#4FB3C8', '#D9576A', '#A9BF94', '#F2F1EA'); out = ''.join(A('swapb', br(30 + i * 27, 30 + i * 13, f), d=7, w=-1.6 + i * .34) for i, f in enumerate(fs))
    heart = rock(7, 180, 116, p('M180 122Q146 98 150 78Q158 60 180 76Q202 60 210 78Q214 98 180 122Z', '#E5483E'), p('M158 82Q162 72 172 76Q160 80 162 94Q156 90 158 82Z', '#FFFFFF66'), l('M170 90l-4 -5M170 90l4 -5M190 90l-4 -5M190 90l4 -5M172 102q8 6 16 0', '#5B1418', 2.6), d=.5)
    walls = rock(5, 20, 190, l('M20 190V40', '#8E9296', 6), l('M20 60L64 52', '#8E9296', 6), d=1.6) + g('translate(360 0) scale(-1 1)', rock(5, 20, 190, l('M20 190V40', '#8E9296', 6), l('M20 60L64 52', '#8E9296', 6), d=1.6, w=-.8))
    return bg('#2B2F5B') + r(0, 170, 360, 20, '#1F2247') + out + heart + walls
def sofaday():
    """Yesterday the bed, today the sofa, from four o'clock the wine."""
    win = r(26, 14, 108, 82, '#F6EBD2', 3) + r(33, 21, 94, 68, '#8FC4DC') + M(82, 0, c(38, 40, 10, '#FFE08A'), d=14, k='push') + A('night', r(33, 21, 94, 68, '#1D2350'), d=14, s='--o:.9') + r(77, 21, 6, 68, '#F6EBD2')
    dial = c(306, 44, 26, '#F6EBD2') + c(306, 44, 22, '#FFFDF6') + ''.join(c(round(306 + 18 * math.cos(i * math.pi / 6)), round(44 + 18 * math.sin(i * math.pi / 6)), 1.3, '#8A5A3C') for i in range(12)) + spin(306, 44, l('M306 44V28', '#2A2024', 2.4), d=3) + spin(306, 44, l('M306 44H317', '#2A2024', 3.2), d=36)
    couch = r(56, 92, 236, 62, '#3E7A70', 16) + r(66, 128, 216, 34, '#4F9084', 8) + r(40, 108, 34, 58, '#356A62', 13) + r(274, 108, 34, 58, '#356A62', 13) + r(62, 164, 10, 14, '#5B3A28') + r(276, 164, 10, 14, '#5B3A28')
    me_ = p('M124 134Q170 108 206 122L258 128Q268 134 260 142L196 144L126 146Z', '#26272C') + p('M118 146Q110 116 140 114Q176 112 188 126L186 146Z', '#A9BF94') + p('M88 116Q70 118 66 136Q64 158 76 164Q88 156 92 144Q116 146 122 132Q122 112 104 108Q92 108 88 116Z', '#1D181A') + e(106, 124, 14, 15, '#EBC3A2', -20) + p('M90 118Q96 104 112 108Q120 112 120 120Q108 114 98 122L92 136Z', '#1D181A') + l('M106 126h5M115 123h4', '#2A1A16', 2.2) + bob(0, -2, l('M150 126Q152 104 136 98', '#A9BF94', 11), g('translate(134 94) rotate(-24)', r(-8, -15, 17, 28, '#17181C', 3), A('blink', r(-6, -12, 13, 22, '#BFE6FF', 1), d=1.7)), d=1.3)
    wine = r(300, 160, 60, 8, '#8A5A3C', 2) + l('M330 168V190', '#6E4530', 6) + p('M312 160V134Q312 128 316 124V108H324V124Q328 128 328 134V160Z', '#26503E') + r(312, 138, 16, 13, '#F2E9D0') + g('translate(344 160)', l('M0 0V-14M-7 0H7', '#E9F0F0', 2), p('M-9 -32H9Q10 -14 0 -13Q-10 -14 -9 -32Z', '#E9F0F0'), p('M-8 -24H8Q7 -15 0 -14Q-7 -15 -8 -24Z', '#A3213A'))
    return bg('#E3A877') + r(0, 166, 360, 24, '#B97A4E') + win + dial + e(174, 178, 130, 7, '#9A6240') + couch + me_ + wine
def threedoors():
    """Three things, not one: each opens by itself."""
    def door(x, f, dk, inside, w): return r(x - 41, 26, 82, 140, '#F4EAD4', 2) + r(x - 34, 33, 68, 133, inside[0]) + inside[1] + f'<g class="v-ajar3" style="transform-origin:{x - 34}px 100px;animation-delay:{w}s">' + r(x - 34, 33, 68, 133, f) + r(x - 25, 44, 50, 46, dk, 2) + r(x - 25, 102, 50, 50, dk, 2) + c(x + 24, 98, 4, '#F2C24B') + '</g>'
    sky = p('M46 120Q70 104 94 118V166H46Z', '#4F8A5B') + c(78, 66, 9, '#FFF3C0') + p('M66 166L72 118H78L88 166Z', '#E3D2A8')
    book_ = r(152, 112, 56, 5, '#8A5A3C') + ''.join(r(154 + i * 10, 112 - h, 9, h, f, 1) for i, (h, f) in enumerate(((36, '#D8432E'), (42, '#F2E9D0'), (32, '#4FB3C8'), (40, '#E9B44C'), (35, '#7A5A8E')))) + r(152, 158, 56, 5, '#8A5A3C') + ''.join(r(154 + i * 11, 158 - h, 9, h, f, 1) for i, (h, f) in enumerate(((30, '#4F8A5B'), (37, '#E9B44C'), (33, '#D9576A'), (28, '#F2E9D0'))))
    seat = l('M262 166V128H304V166', '#8A5A3C', 6) + r(258, 122, 50, 9, '#B9713A', 3) + rock(2, 283, 122, p('M266 122Q264 98 283 96Q302 98 300 122Z', '#F2F1EA'), c(283, 90, 10, '#F2F1EA'), p('M275 84L273 72L281 80ZM291 84L293 72L285 80Z', '#F2F1EA'), l('M279 90v1M287 90v1', '#2A1A16', 2.6), d=2)
    return '<style>.v-ajar3{animation:v-ajar3 9s infinite}@keyframes v-ajar3{0%,12%,88%,100%{transform:none}34%,66%{transform:scaleX(.16) skewY(-9deg)}}</style>' + bg('#6E8FA0') + r(0, 166, 360, 24, '#4E6B7A') + door(76, '#D8562F', '#B9421F', ('#9CCBE0', sky), 0) + door(180, '#E9B44C', '#C9922E', ('#3A2A40', book_), -7) + door(284, '#4F8A5B', '#3B6E48', ('#F6DDB0', seat), -4.6)
def crackle():
    """Cracked under the glaze, and people queue to look; cracked right through, and they walk round it."""
    vase = p('M88 50H112Q110 66 122 78Q138 96 128 122Q122 136 100 136Q78 136 72 122Q62 96 78 78Q90 66 88 50Z', '#A9D0C2'); net = l('M90 62L98 74L112 66M98 74L92 90L78 92M92 90L106 102L126 92M106 102L100 118L82 116M100 118L112 132M106 102L118 112L128 110M72 104L82 116L78 126M98 74L116 84L124 82', '#4F7A6E', 1.6)
    case_ = p('M100 0L48 146H152Z', '#FFF3C033') + r(58, 146, 84, 34, '#F2EADA', 2) + e(100, 146, 34, 5, '#D9CDB4') + vase + p('M84 84Q76 98 80 112Q74 98 84 84Z', '#FFFFFF88') + net + r(44, 34, 112, 112, '#FFFFFF18') + l('M44 146V34H156V146', '#FFFFFF77', 2)
    look = lambda x, f, h, w: bob(0, -3, p(f'M{x - 16} 190Q{x - 17} 152 {x} 150Q{x + 17} 152 {x + 16} 190Z', f) + c(x, 140, 12, h), d=2.2, w=-w)
    shard = ''.join(g(f'translate({x} {y}) rotate({t})', p(d, f), l(d, '#7FA89C', 1)) for x, y, t, d, f in ((262, 172, 10, 'M-20 4L-8 -14L10 -10L16 5Z', '#A9D0C2'), (290, 176, -20, 'M-12 3L-3 -9L11 2Z', '#8FBBAC'), (240, 178, 40, 'M-9 2L3 -8L9 4Z', '#A9D0C2'), (278, 164, 60, 'M-10 0Q0 -10 12 -2L4 6Z', '#C3E0D5'), (306, 180, 0, 'M-6 2L2 -6L7 2Z', '#8FBBAC'), (226, 184, 15, 'M-5 1L1 -5L6 2Z', '#C3E0D5')))
    walker = along('M182 176Q214 178 234 158T300 156T384 176', g('translate(0 -2) scale(.74)', rock(13, 0, -52, l('M0 -52L-3 -4H8', '#3E4166', 13), d=.5), rock(13, 0, -52, l('M0 -52L3 -4H14', '#5B5E86', 13), d=.5, w=-.5), p('M-17 -48Q-19 -100 0 -104Q19 -100 17 -48Z', '#7FA37A'), rock(12, 0, -92, l('M0 -92L4 -54', '#6B8E68', 9), d=.5), r(-5, -112, 10, 14, '#D9A984', 4), c(2, -122, 13, '#E2B794'), p('M-13 -118Q-15 -138 1 -138Q15 -138 14 -126Q4 -130 -2 -122L-4 -112Q-12 -112 -13 -118Z', '#2A2024')), d=8)
    return bg('#3A3550') + r(0, 164, 360, 26, '#5B4E66') + r(196, 0, 5, 164, '#2C2840') + case_ + look(50, '#D8562F', '#2A2024', 0) + look(100, '#4FB3C8', '#1D181A', .8) + look(152, '#E9B44C', '#5B3A28', 1.5) + walker + e(264, 180, 56, 7, '#4A3F58') + shard
def fallslamp():
    """Starting over: a lamp with a waterfall on it, going round."""
    q = random.Random(30); strip = lambda dx: g(f'translate({dx} 0)', r(0, 44, 200, 84, '#2F7FA8'), p('M0 44H200V66Q170 58 140 68T80 62T30 70T0 64Z', '#8FD0E0'), p('M0 74Q20 66 40 74V128H0ZM160 70Q180 64 200 74V128H160Z', '#2F6B4C'), ''.join(r(44 + i * 9, 66 + (i * 7) % 9, 7, 62, ('#F4FBFF', '#CFEBF4', '#E3F5FA')[i % 3], 3) for i in range(13)), e(102, 126, 66, 9, '#FFFFFFBB'), ''.join(c(q.randint(46, 158), q.randint(108, 122), q.randint(3, 7), '#FFFFFF88') for _ in range(9)))
    shade = '<clipPath id="flamp"><path d="M112 44H248L262 128H98Z"/></clipPath>' + '<g clip-path="url(#flamp)">' + g('translate(98 0)', M(-200, 0, strip(0), strip(200), strip(400), d=13)) + ''.join(M(0, 60, l(f'M{x} 70v18', '#FFFFFFAA', 2), d=1.1, w=-w) for x, w in ((140, 0), (162, .4), (188, .7), (206, .2), (226, .9))) + p('M98 40H134L122 130H92Z', '#0000002E') + p('M226 40H262V130H242Z', '#0000002E') + '</g>'
    glow_ = '<radialGradient id="flampg"><stop offset=".25" stop-color="#FFC46A" stop-opacity=".55"/><stop offset="1" stop-color="#FFC46A" stop-opacity="0"/></radialGradient>' + A('glow', e(180, 88, 190, 120, 'url(#flampg)'), d=3, s='--o:.95')
    base = r(108, 38, 144, 8, '#C9973E', 3) + r(92, 126, 176, 9, '#C9973E', 3) + p('M160 135H200L206 160H154Z', '#8A5A34') + r(136, 158, 88, 9, '#C9973E', 3)
    mate = g('translate(292 166)', p('M-9 0L-7 -20H7L9 0Z', '#F2E9D0'), e(0, -20, 7, 2.4, '#D9CDB4')) + g('translate(318 166)', p('M-9 0L-7 -20H7L9 0Z', '#F2E9D0'), e(0, -20, 7, 2.4, '#D9CDB4'))
    return bg('#4A2430') + ''.join(r(x, 0, 14, 166, '#57303A') for x in range(6, 360, 40)) + glow_ + r(0, 166, 360, 24, '#7A3E2C') + r(0, 166, 360, 4, '#A85E3E') + shade + base + mate

SCENES = {
    '2023-0301-0010': darkmoon, '2023-0517-2323': brackets, '2023-0521-2218': sofaday, '2023-0526-1356': threedoors, '2023-0529-0558': crackle, '2023-0530-0025': fallslamp,
    '2023-1225-1228': wobbly, '2024-0127-1401': snowbins, '2024-0108-2028': notpicture, '2024-0117-1932': beggar, '2024-0217-2125': desiredhen, '2024-0223-0115': aliensupper,
    '2024-0317-0701': xianfood, '2024-0320-1331': machine, '2024-0324-1907': knitting, '2024-0427-1326': openmic, '2024-0503-0511': airpods, '2024-0523-0722': threelabs,
    '2024-0706-0309': desklight, '2024-0807-2250': ironatoms, '2024-0821-1058': gamer, '2024-0825-1324': bugcurtain, '2024-0623-1921': tractor, '2024-0605-1305': trashday,
    '2024-0908-1824': onlinemeeting, '2024-1013-0037': cleancat, '2024-1014-1843': twominutes, '2024-1111-0318': callname, '2024-1126-2203': racedonkey,
    '2025-1214-0724': frozenpipe, '2026-0106-0852': doors, '2026-0122-1400': leafhead, '2026-0123-1224': icehair, '2026-0205-0142': crabstance, '2026-0205-1132': earphone, '2026-0211-1307': mercury,
    '2021-0213-1956': book, '2021-0325-2248': shards, '2021-0325-2230': pigeons, '2021-0729-0207': glassdance, '2021-0817-1947': planet,
    '2021-0916-0011': wall, '2021-1113-2206': sisyphus, '2021-1209-0111': moonbathe, '2022-0128-0428': mended, '2022-0516-2315': moonwatch,
    '2022-0605-2315': castle, '2022-1107-0107': camp, '2022-1129-1143': erhu, '2022-1217-0106': skytram, '2023-0325-0545': cyborgbrain,
    '2023-0903-1524': rent, '2023-0924-1610': jotted, '2023-1012-0829': noforks, '2023-1012-1234': hotlatte, '2023-1015-0620': judging, '2023-1016-1323': ajar, '2023-1108-1846': paperboat,
    '2023-0601-1944': nolanding, '2023-0609-0924': bothcross, '2023-0615-0506': fouram, '2023-0617-2153': huddle, '2023-0626-0043': jab, '2023-0714-1244': ninetails, '2023-0726-1330': redpen,
    '2023-0731-1329': eighthours, '2023-1013-0108': puppies, '2024-0114-0100': driedfish, '2024-0301-0209': morestars, '2024-0708-0522': uphill,
    '2024-1025-1834': tidalbore, '2024-1106-1420': entropy, '2025-0218-2027': foxiron, '2025-0320-0018': garagerain, '2025-0721-0158': curtain,
    '2024-1205-2106': whales, '2024-1223-0256': findshoes, '2025-0122-2215': emptyseat, '2025-0209-0149': quantumthree, '2025-0224-1631': onlylaugh,
    '2025-0301-1931': fourtimes, '2025-0307-1330': nomovement, '2025-0411-2352': crisp, '2025-0419-1559': heels, '2025-0511-0250': farshow,
    '2025-0605-0538': midnightcook, '2025-0629-0743': market, '2025-0830-1053': burningglass, '2025-0831-0748': threewishes,
    '2025-1110-2127': ski, '2025-1019-0004': wolf, '2025-1116-0116': ripples, '2025-1108-1419': deeppig,
    '2026-0102-2215': orchidspine, '2026-0115-0723': catbolt, '2025-1223-0424': wormmecha, '2026-0115-1913': nodeer,
    '2026-0603-1259': draco, '2026-0620-2023': bollard, '2026-0629-2047': highfive, '2026-0806-1443': hawstrip, '2026-0821-2138': inkstone, '2026-0828-0022': crossroads, '2026-0828-1052': tomaine,
    '2026-0624-1604': hedeer, '2026-0627-1319': fishcry, '2026-0630-0611': pots, '2026-0701-0112': ashroach, '2026-0708-0015': bagshoes,
    '2026-0716-2256': halftv, '2026-0803-0559': wheelrain, '2026-0818-0157': pingpong,
    '2026-0321-2247': lantern, '2026-0318-0326': ufowhale, '2026-0531-1828': notesheep,
    '2026-0401-2203': soaked, '2026-0411-0733': blindbox, '2026-0427-1228': zhonghua, '2026-0501-1547': burdock, '2026-0527-1629': nightbus, '2026-0527-2007': payphone, '2026-0523-2137': ballooning,
}
