"""December 2022: the black pyjamas with little bears on them, page-sized, and what the bears in the print get up to."""
import math, random
from sep25 import P, L, R, C, E, G
CLOTH, DARK, LINE, B, BD, BL, K, CREAM, RED = '#1A191F', '#121116', '#F1E9D8', '#B77F4F', '#7F5333', '#EBD2A9', '#2A1A14', '#F3EBDA', '#D8362B'

# ─── one bear ───
def head(eye='o', t=0, x=0, y=0, f=B, d=BD):
    ey = {'o': C(-12, -4, 2.8, K) + C(12, -4, 2.8, K), 'z': L('M-17 -3q5 4 10 0M7 -3q5 4 10 0', K, 2.6), 'x': L('M-17 -6h10M7 -6h10', K, 2.8) + L('M-16 1h7M8 1h7', d, 1.6), 'l': C(-15, -4, 2.8, K) + C(9, -4, 2.8, K), 'r': C(-9, -4, 2.8, K) + C(15, -4, 2.8, K), 'u': C(-12, -8, 2.8, K) + C(12, -8, 2.8, K)}[eye]
    return G(f'translate({x} {y}) rotate({t})', C(-25, -22, 12, f), C(25, -22, 12, f), C(-25, -21, 6.4, d), C(25, -21, 6.4, d), E(0, 0, 35, 30, f), P('M-31 -13Q-14 -31 8 -29Q-16 -22 -31 -13Z', BL, 'opacity=".28"'), E(0, 11, 16, 12, BL), E(0, 5, 5.6, 4, K), L('M0 9V13M-6 15Q-3 18 0 14Q3 18 6 15', K, 1.9), ey)
def body(f=B, d=BD, feet=True): return P('M-27 -34Q-38 -4 -32 20Q-20 36 0 36T32 20Q38 -4 27 -34Q0 -46 -27 -34Z', f) + E(0, 6, 18, 22, BL, 'opacity=".9"') + (E(-24, 32, 14, 11, f) + E(24, 32, 14, 11, f) + E(-25, 33, 7, 5.6, d) + E(25, 33, 7, 5.6, d) if feet else '')
def limb(d, f=B, w=16): return L(d, f, w)
def bear(x, y, s=1, eye='o', t=0, a='M-24 -22Q-36 -6 -26 8', b='M24 -22Q36 -6 26 8', front='', hat='', f=B, d=BD, r=0): return G(f'translate({x} {y}) rotate({r}) scale({s})', body(f, d), limb(a, f), limb(b, f), head(eye, t, 0, -58, f, d), G('translate(0 -58)', hat) if hat else '', front)
NIGHTCAP = P('M-27 -20Q-14 -50 18 -48Q44 -42 46 -16Q34 -30 22 -24Q-2 -34 -27 -20Z', '#5B7FA8') + L('M-29 -17Q-4 -32 24 -22', CREAM, 8) + C(47, -12, 7, CREAM)
def star(x, y, r=7, f=LINE): return P('M' + 'L'.join(f'{x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5):.1f} {y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5):.1f}' for i in range(10)) + 'Z', f)
def lying(x, y, s=1, eye='z', r=0): return G(f'translate({x} {y}) rotate({r}) scale({s})', P('M-6 14Q-4 -20 40 -22Q92 -22 96 6Q98 24 70 26H4Z', B), E(92, 20, 13, 9, B), E(94, 21, 6.5, 4.6, BD), E(74, 25, 12, 8, B), limb('M10 12Q-2 24 -18 25'), head(eye, -8, -14, 2))

def tile():
    """The print."""
    s = R(0, 0, 520, 520, CLOTH) + ''.join(L(f'M{x} 0l-520 520', '#FFFFFF', 1, 'opacity=".022"') for x in range(0, 1041, 8))
    s += bear(92, 118, .62, 'o', -6) + bear(352, 82, .56, 'z', 9, hat=NIGHTCAP) + lying(216, 262, .62) + bear(442, 316, .6, 'r', 8, b='M24 -22Q44 -34 40 -56', front=star(43, -68, 11, '#F2C24B')) + bear(96, 408, .56, 'l', -8, a='M-24 -22Q-40 -20 -34 -2', front=G('translate(-34 8)', P('M-13 -11H13L10 12H-10Z', '#D98E32'), P('M-13 -11H13L12 -4Q0 2 -12 -4Z', '#F2C24B')), r=-4) + bear(312, 452, .55, 'u', 0)
    return s + ''.join(star(x, y, r) for x, y, r in ((222, 76, 6), (26, 256, 6), (380, 208, 7), (206, 360, 5), (468, 158, 5), (24, 22, 5), (400, 408, 5), (206, 478, 7), (502, 470, 5), (258, 156, 4))) + ''.join(C(x, y, 2, '#B9AF9C') for x, y in ((160, 30), (280, 200), (60, 306), (500, 60), (330, 330), (180, 420), (420, 480), (24, 480), (468, 226), (150, 176)))

# ─── the shirt ───
def button(x, y, r=21): return C(x + 2, y + 5, r, '#000', 'opacity=".45"') + C(x, y, r, '#EDE5D3') + C(x, y, r - 5, 'none', 'stroke="#CBBFA6" stroke-width="2.4"') + ''.join(C(x + a, y + b, 2.7, '#6E6250') for a in (-5, 5) for b in (-5, 5)) + L(f'M{x - 5} {y - 5}L{x + 5} {y + 5}M{x + 5} {y - 5}L{x - 5} {y + 5}', RED, 2.4)
def collar():
    lining = P('M548 0L800 398L1052 0Z', '#33313A') + ''.join(L(f'M{x} 0L{800 + (x - 800) * .2:.0f} 398', '#000', 1.4, 'opacity=".14"') for x in range(560, 1050, 26)) + P('M548 0Q800 112 1052 0Z', '#26242C') + L('M560 12Q800 124 1040 12', LINE, 3, 'stroke-dasharray="11 8" opacity=".55"')
    tag = L('M772 66Q800 100 828 66', '#5E5866', 7) + R(746, 92, 108, 74, CREAM, 3) + L('M752 98H848V160H752Z', RED, 1.6, 'stroke-dasharray="6 4"') + G('translate(800 136) scale(.62)', head('z'))
    lap = lambda s: G(f'translate(800 0) scale({s} 1)', P('M-252 0L0 398L-92 436L-318 322L-268 266L-430 206L-394 0Z', '#000', 'opacity=".4" transform="translate(-4 12)"'), P('M-252 0L0 398L-88 428L-312 312L-262 256L-424 196L-390 0Z', CLOTH), P('M-252 0L0 398L-88 428L-300 306Q-224 120 -252 0Z', '#25232B'), L('M-390 -4L-424 196L-262 256L-312 312L-88 428L0 398', LINE, 6), L('M-262 256L-222 214', '#0B0A0E', 3))
    small = ''.join(bear(800 + s * x, y, .4, e_, t) for s, x, y, e_, t in ((-1, 336, 104, 'o', -8), (1, 336, 104, 'z', 8), (-1, 178, 310, 'r', 6), (1, 178, 310, 'l', -6)))
    return f'<svg class="collar" viewBox="0 0 1600 470" preserveAspectRatio="xMidYMin slice" aria-hidden="true">{lining}{tag}{lap(-1)}{lap(1)}{small}</svg>'
def pocket():
    peek = G('translate(150 66)', limb('M-44 20V-6', w=20), limb('M44 20V-6', w=20), G('scale(1.55)', head('o', 0, 0, -12)))
    return f'<svg class="pocket" viewBox="-6 -40 312 380" role="img" aria-label="A chest pocket with a bear looking out of it"><g class="peek">{peek}</g>{P("M6 74H294V268L150 326L6 268Z", "#000", "opacity=.4 transform=translate(3,9)".replace("=.4", "=" + chr(34) + ".4" + chr(34)).replace("=translate(3,9)", "=" + chr(34) + "translate(3,9)" + chr(34)))}{P("M6 70H294V264L150 322L6 264Z", CLOTH)}{L("M6 70H294M6 104H294", LINE, 6)}{L("M14 116V258L150 312L286 258V116", LINE, 2.4, "stroke-dasharray=" + chr(34) + "10 7" + chr(34) + " opacity=" + chr(34) + ".6" + chr(34))}{bear(84, 204, .5, "z", 6)}{bear(214, 216, .5, "o", -6)}{star(150, 160)}{star(148, 268, 6)}</svg>'

# ─── what they are doing beside the posts, 420 x 340 ───
def A(k, *a, d=3, w=0, s=''): return f'<g class="v-{k}" style="--d:{d}s;--w:{w}s;{s}">{"".join(a)}</g>'
def nod(x, y, q, *a, d=2, w=0): return A('rock', *a, d=d, w=w, s=f'--q:{q}deg;transform-origin:{x}px {y}px')
def up(x, y, *a, d=2, w=0, k='bob'): return A(k, *a, d=d, w=w, s=f'--x:{x}px;--y:{y}px')
def shade(x, y, a): return E(x, y, a, 9, '#000', 'opacity=".45"')
def wall():
    q = random.Random(3); f = ['#D8432E', '#E9B44C', '#4F7FA8', '#F3EBDA', '#5F8F6B', '#8E6AA8']; s = ''
    for j in range(7):
        x = 34 + (j % 2) * 18
        while x < 366:
            w = q.randint(46, 78)
            if j > 4 and 150 < x + w / 2 < 290: x += w + 3; continue
            s += R(x, 288 - j * 27, w, 25, q.choice(f), 3) + L(f'M{x + 8} {300 - j * 27}h{w - 16}', '#1A191F', 2, 'opacity=".3"'); x += w + 3
    return shade(210, 318, 180) + G('translate(220 176)', head('u', 0, 0, -20)) + limb('M196 180Q178 150 176 118') + limb('M246 180Q264 150 262 118') + nod(219, 176, 2, R(172, 86, 96, 25, '#F2C24B', 3), L('M184 98H256', K, 2, 'opacity=".35"'), d=1.4) + s
def gadgets():
    dev = lambda x, y, w, h, t, scr, bez='#2F2D36': G(f'translate({x} {y}) rotate({t})', R(-w / 2, -h / 2, w, h, bez, 7), R(-w / 2 + 6, -h / 2 + 7, w - 12, h - 14, scr, 2), P(f'M{-w / 2 + 6} {-h / 2 + 7}H{w * .1:.0f}L{-w * .2:.0f} {h / 2 - 7}H{-w / 2 + 6}Z', '#FFFFFF', 'opacity=".12"'))
    pile = dev(92, 262, 92, 122, -16, '#8FB3C8') + dev(330, 262, 96, 130, 14, '#C9B8D8') + dev(140, 290, 74, 98, 72, '#E3DCC8', '#4A4854') + dev(284, 292, 82, 108, -78, '#A9C7A4') + R(196, 280, 96, 30, '#17161B', 5) + C(278, 295, 5, '#6FBF6A') + G('translate(74 304)', L('M-26 6Q-28 -26 0 -26T26 6', '#4A4854', 9), R(-35, -4, 17, 25, '#D9CDB4', 7), R(18, -4, 17, 25, '#D9CDB4', 7))
    dust = ''.join(up(8, -26, C(x, y, r, '#D9CDB4', 'opacity=".6"'), d=4 + i % 3, w=-i, k='rise') for i, (x, y, r) in enumerate(((90, 200, 4), (330, 190, 5), (140, 236, 3), (290, 230, 4), (60, 260, 3), (360, 250, 4))))
    return shade(210, 326, 180) + bear(210, 214, 1.15, 'r', 6, b='M24 -22Q46 -20 50 -34', a='M-24 -22Q-46 -20 -50 -34') + nod(270, 172, 4, dev(270, 160, 58, 78, 8, '#F3EBDA', '#D9CDB4'), L('M254 142H286M254 152H284M254 162H288M254 172H278', '#8E8675', 2.4), d=2.6) + nod(150, 172, 4, dev(150, 160, 58, 78, -8, '#F3EBDA'), d=2.6, w=-1.3) + pile + dust
def bluesky():
    sky = '<clipPath id="dwsky"><path d="M66 40H354V216H66Z"/></clipPath>' + G('', R(60, 34, 300, 188, '#8FC8E8'), *(A('along', G(f'scale({s})', E(0, 0, 44, 13, '#FFFFFF'), C(-14, -10, 15, '#FFFFFF'), C(10, -15, 20, '#FFFFFF')), d=26, w=-w, s=f"offset-path:path('M-40 {y}H420')") for y, s, w in ((86, .9, 4), (142, .7, 14), (74, .6, 21)))).replace('<g>', '<g clip-path="url(#dwsky)">', 1) + L('M60 34H360V222H60Z', LINE, 9) + L('M210 34V222', LINE, 7) + R(46, 220, 328, 14, LINE, 3)
    vio = G('translate(300 250) rotate(18)', P('M-17 10Q-30 24 -22 46Q-12 62 0 60Q12 62 22 46Q30 24 17 10Q22 -8 12 -18H-12Q-22 -8 -17 10Z', '#A8522E'), L('M0 50V-62', '#3A2418', 6), L('M-3 46V-56M3 46V-56', CREAM, 1), P('M-9 -62H9L6 -74H-6Z', '#3A2418'))
    sheet = G('translate(112 292) rotate(-9)', R(-44, -26, 88, 52, CREAM, 2), P('M-24 14L4 -16L28 14Z', 'none', f'stroke="{K}" stroke-width="2.4"'), C(4, 4, 8.6, 'none', f'stroke="{RED}" stroke-width="2.2"'))
    return shade(210, 328, 170) + sky + bear(208, 266, 1.12, 'z', -5, hat=L('M-37 0Q-39 -40 0 -40T37 0', '#D8432E', 6) + R(-44, -8, 14, 24, '#D8432E', 6) + R(30, -8, 14, 24, '#D8432E', 6)) + vio + sheet
def scarf(): return shade(210, 318, 160) + nod(110, 290, 2, bear(110, 264, 1.12, 'r', 5), d=2.4) + nod(310, 290, 2, bear(310, 264, 1.12, 'l', -5, f='#8C6A54', d='#5E4436'), d=2.4, w=-1.2) + P('M74 218Q110 244 148 220Q210 262 272 220Q310 244 346 218L348 238Q310 266 270 242Q210 288 150 242Q110 266 72 238Z', '#D8432E') + ''.join(L(f'M{x} {y}l3 19', '#F2C24B', 4) for x, y in ((92, 230), (124, 230), (160, 232), (186, 246), (210, 252), (234, 246), (260, 232), (296, 230), (328, 230)))
def cheers():
    boba = nod(180, 180, 6, P('M160 142H200L194 200H166Z', '#D9B48A'), R(156, 134, 48, 10, CREAM, 4), L('M184 134L192 104', '#D9576A', 7), ''.join(C(x, y, 4.4, '#3A2418') for x, y in ((172, 190), (182, 193), (190, 186), (177, 180), (187, 176))), d=1.3)
    can = nod(240, 180, 6, R(222, 138, 38, 64, '#D9DCDD', 5), R(222, 148, 38, 42, '#B0282E'), P('M226 182Q241 150 256 158V170Q240 168 232 186Z', '#F3EBDA'), E(241, 138, 19, 4, '#AEB4B6'), d=1.3)
    return shade(210, 322, 160) + bear(112, 268, 1.12, 'o', 4, b='M24 -22Q48 -30 54 -62') + bear(310, 268, 1.12, 'z', -4, a='M-24 -22Q-48 -30 -54 -62') + boba + can + ''.join(up(x, -34, C(212 + x, 130, 3.4, '#F2C24B'), d=1.3, w=-i * .3, k='rise') for i, x in enumerate((-18, 0, 18)))
def flyingcar():
    car = P('M52 214Q48 176 96 170L132 128Q148 112 178 112H246Q274 112 292 130L322 168Q374 172 372 214Q370 230 350 230H76Q54 230 52 214Z', '#4F8FA8') + P('M146 168L166 134Q172 126 184 126H206V168ZM218 126H244Q262 126 272 138L294 168H218Z', '#CFE6EE') + G('translate(188 152) scale(.62)', head('o')) + G('translate(252 154) scale(.56)', head('u', 0, 0, 0, '#8C6A54', '#5E4436')) + R(52, 196, 320, 9, '#F3EBDA') + C(356, 190, 8, '#FFF1B8') + R(50, 184, 14, 15, RED, 3) + P('M70 168Q30 150 12 172Q42 176 60 190Z', '#D8432E') + ''.join(E(x, 238, 30, 10, '#2F2D36') + A('blink', P(f'M{x - 18} 246L{x} 284L{x + 18} 246Z', '#F2C24B'), P(f'M{x - 9} 246L{x} 268L{x + 9} 246Z', '#FFF6D8'), d=.7, w=-w, s='transform-box:fill-box;transform-origin:50% 0') for x, w in ((120, 0), (300, .3)))
    return up(0, -14, nod(210, 200, 2, car, d=2.6), d=1.7) + ''.join(star(x, y, r) for x, y, r in ((40, 60, 8), (330, 44, 9), (110, 84, 5), (386, 116, 6), (210, 50, 6))) + E(206, 318, 118, 8, '#000', 'opacity=".4"')
def vacuum():
    sofa = R(46, 150, 300, 104, '#5F8F6B', 24) + R(60, 210, 272, 56, '#73A47E', 10) + R(26, 178, 46, 92, '#4F7A5A', 18) + R(320, 178, 46, 92, '#4F7A5A', 18)
    bot = G('translate(0 306)', E(0, 5, 46, 7, '#000', 'opacity=".4"'), P('M-42 -6Q-42 -20 0 -20T42 -6V2Q0 12 -42 2Z', '#D9DCDD'), E(0, -13, 38, 8, '#F3EBDA'), C(0, -14, 5, '#6FBF6A'))
    return shade(200, 286, 170) + sofa + lying(120, 192, 1.35, 'x') + nod(150, 120, 12, *(star(130 + 40 * math.cos(i * 2.1), 116 + 11 * math.sin(i * 2.1), 9, '#F2C24B') for i in range(3)), d=1.2) + up(236, 0, G('translate(86 0)', bot), d=5)
def sewing():
    cloth = P('M96 236Q150 214 206 240T330 228L346 312Q280 326 210 312T84 318Z', '#D9576A') + ''.join(L(f'M{100 + i * 22} {270 + 5 * math.sin(i):.0f}h13', CREAM, 3.6) for i in range(5))
    return shade(210, 326, 160) + bear(210, 232, 1.25, 'l', 5, a='M-24 -22Q-44 -12 -34 10', b='M24 -22Q50 -20 48 -52') + cloth + up(6, 62, L('M272 150L236 252', '#D9DCDD', 5), L('M271 155L268 163', '#1A191F', 2), L('M270 156Q330 120 318 196T372 226', RED, 3), d=1.1) + G('translate(372 250)', R(-15, -26, 30, 52, RED, 4), R(-20, -32, 40, 9, '#D9B07A', 3), R(-20, 23, 40, 9, '#D9B07A', 3), L('M-15 -14H15M-15 -3H15M-15 8H15', '#A8241C', 2.4))
def shopwindow():
    curtain = ''.join(P(f'M{x} 26q12 130 0 262h24q-10 -130 0 -262Z', '#7A1E30') for x in (24, 46, 212, 234))
    doll = G('translate(142 0)', E(0, 282, 40, 8, '#5E1624'), L('M0 280V214', '#C9B8A0', 6), P('M-20 150Q-34 184 -25 214H25Q34 184 20 150Q12 136 16 112Q26 104 25 92Q0 102 -25 92Q-26 104 -16 112Q-12 136 -20 150Z', '#E6D3BE'), P('M-23 100Q-10 108 0 98Q10 108 23 100Q23 112 15 118Q12 136 20 152Q30 172 25 186Q6 192 0 212Q-6 192 -25 186Q-30 172 -20 152Q-12 136 -15 118Q-23 112 -23 100Z', '#D8202E'), E(0, 66, 13, 17, '#E6D3BE'), R(-5, 80, 10, 14, '#E6D3BE'), P('M-11 52Q-26 14 -14 8Q-4 10 -4 50Z', '#D8202E'), P('M11 52Q26 14 14 8Q4 10 4 50Z', '#D8202E'), L('M-13 56Q0 46 13 56', '#D8202E', 5), L('M-24 96Q-44 122 -36 154M24 96Q44 122 36 154', '#E6D3BE', 8))
    pj = G('translate(332 252) scale(1.14)', P('M-30 -34Q-44 0 -36 40H36Q44 0 30 -34Q0 -46 -30 -34Z', '#26242C'), P('M-34 38H-3L-5 62H-33ZM34 38H3L5 62H33Z', '#26242C'), E(-19, 64, 15, 8, B), E(19, 64, 15, 8, B), limb('M-26 -24Q-44 -4 -38 16', '#26242C', 18), limb('M26 -24Q44 -4 38 16', '#26242C', 18), C(-38, 21, 8, B), C(38, 21, 8, B), L('M-12 -38L0 -20L12 -38M0 -20V38', LINE, 2.6), *(G(f'translate({x} {y}) scale(.17)', head('o')) for x, y in ((-20, -10), (18, -6), (-18, 18), (20, 22), (-36, -4), (36, 0), (-19, 48), (20, 50))), *(C(0, y, 2.4, CREAM) for y in (-8, 8, 24)), head('l', -7, 0, -60))
    return shade(334, 332, 60) + R(6, 6, 270, 312, '#3A2A2E', 4) + R(18, 18, 246, 272, '#F2B7B0') + P('M60 18H224L262 290H22Z', '#FFE3D6', 'opacity=".7"') + curtain + nod(142, 282, 1.4, doll, d=5) + P('M196 18L110 290H70L156 18Z', '#FFFFFF', 'opacity=".16"') + R(6, 288, 270, 30, '#5E1624') + pj
def exam():
    return shade(210, 322, 180) + R(24, 232, 372, 15, '#D9B07A', 3) + L('M56 246V322M364 246V322', '#8A5A34', 11) + lying(150, 206, 1.25, 'z') + up(14, -40, G('', P('M0 0h16l-16 18h16', 'none', f'stroke="{CREAM}" stroke-width="4"')).replace('<g>', '<g transform="translate(110 130)">'), d=3, k='rise') + G('translate(330 232)', P('M-10 -84V-52L-38 -6Q-40 0 -32 0H32Q40 0 38 -6L10 -52V-84Z', '#CFE6EE', 'opacity=".55"'), P('M-24 -28L-38 -6Q-40 0 -32 0H32Q40 0 38 -6L24 -28Z', '#6FBF6A'), R(-14, -90, 28, 8, '#CFE6EE', 3), *(up(0, -26, C(x, -14, r, '#C9F0B8'), d=1.6, w=-w, k='rise') for x, r, w in ((-12, 4, 0), (6, 5, .5), (16, 3, 1)))) + nod(84, 150, 5, G('translate(76 166) rotate(-10)', R(-38, -52, 76, 100, CREAM, 2), L('M-16 -34V22M-16 -34H2Q18 -34 18 -20T2 -7H-16M2 -7Q22 -7 22 8T2 22H-16', RED, 7), L('M-26 36H26', '#B9AF9C', 3)), d=3)
def dinner():
    cand = lambda x: R(x - 5, 164, 10, 34, CREAM, 2) + A('flick', P(f'M{x} 138Q{x + 9} 152 {x} 164Q{x - 9} 152 {x} 138Z', '#F2C24B'), d=.5, s=f'transform-origin:{x}px 164px')
    left = bear(66, 214, .86, 'r', 6) + bear(198, 214, .86, 'l', -6, f='#8C6A54', d='#5E4436') + P('M44 206H222L212 250H54Z', '#D8432E') + ''.join(R(x, 208 + j * 14, 14, 12, CREAM, 0, 'opacity=".5"') for j in range(3) for x in range(56 + j % 2 * 14, 204, 28)) + L('M132 250V318M104 320H160', '#8A5A34', 8) + cand(132) + ''.join(E(x, 204, 22, 5, CREAM) + L(f'M{x - 12} 201q6 -9 12 0t12 0', '#F2C24B', 3) for x in (88, 176))
    talk = ''.join(up(x, -20, G(f'translate({X} {Y})', P('M-24 -14H24Q30 -14 30 -8V8Q30 14 24 14H0L-8 24V14H-24Q-30 14 -30 8V-8Q-30 -14 -24 -14Z', CREAM), *(C(i, 0, 3, K) for i in (-12, 0, 12))), d=3.4, w=-w, k='rise') for x, X, Y, w in ((-8, 78, 116, 0), (8, 190, 104, 1.7)))
    me_ = G('translate(332 230)', body(), limb('M24 -22Q38 -4 22 6'), limb('M-24 -22Q-52 -34 -40 -62'), head('l', -9, 0, -58), nod(-28, -80, 9, G('translate(-30 -80)', C(0, 0, 18, B), C(0, 0, 10, BD)), d=.8))
    return shade(132, 324, 70) + shade(334, 326, 70) + left + talk + me_ + E(334, 252, 52, 13, '#D9B07A') + L('M334 262V318M310 320H358', '#8A5A34', 7) + E(334, 246, 26, 7, CREAM) + ''.join(L(f'M{x} 243q6 -10 12 0t12 0', '#F2C24B', 3) for x in (318, 326))
def redpacket():
    pk = nod(110, 190, 7, G('translate(110 180) rotate(-6)', R(-30, -42, 60, 84, '#D8202E', 5), P('M-30 -42H30V-26Q0 -4 -30 -26Z', '#A8161F'), C(0, -13, 10, '#F2C24B'), R(-4, -17, 8, 8, '#A8161F')), d=1.6)
    ma = bear(96, 270, 1.15, 'z', 5, a='M-24 -22Q-30 -44 -12 -58', b='M24 -22Q36 -44 30 -58', f='#C99263', hat=''.join(C(x, y, 12, '#5E4436') for x, y in ((-22, -24), (-7, -32), (9, -32), (23, -24))))
    ba = bear(308, 270, 1.15, 'o', -3, a='M-24 -22Q-44 -40 -40 -70', f='#8C6A54', d='#5E4436', hat=C(-12, -4, 9, 'none', f'stroke="{CREAM}" stroke-width="2.6"') + C(12, -4, 9, 'none', f'stroke="{CREAM}" stroke-width="2.6"') + L('M-3 -4H3', CREAM, 2.6) + L('M-19 -17l11 3M19 -17l-11 3', K, 3), front=nod(-40, -70, 14, L('M-40 -70V-90', '#8C6A54', 8), d=.6))
    return shade(96, 324, 60) + shade(308, 324, 60) + ma + G('translate(-6 -6)', pk) + ba + G('translate(330 96)', P('M-62 -34H62Q70 -34 70 -26V22Q70 30 62 30H-14L-30 50V30H-62Q-70 30 -70 22V-26Q-70 -34 -62 -34Z', CREAM), *(L(f'M-52 {y}H{w}', '#8E8675', 4) for y, w in ((-18, 50), (-3, 38), (12, 46))))
TOYS = {'t1206-0121': wall, 't1206-0148': gadgets, 't1207-1425': bluesky, 't1207-1440': scarf, 't1207-1645': cheers, 't1208-1501': flyingcar, 't1209-1710': vacuum, 't1210-2149': sewing, 't1212-0044': shopwindow, 't1212-2214': exam, 't1219-1950': dinner, 't1219-2231': redpacket}
def toy(k): return f'<svg class="toy decor" viewBox="0 0 420 340" aria-hidden="true">{TOYS[k]()}</svg>'
def loose(x, y, s, k=0):
    kinds = [bear(0, 0, 1, 'o', -6), bear(0, 0, 1, 'z', 9, hat=NIGHTCAP), lying(-30, 0, 1), bear(0, 0, 1, 'r', 8, b='M24 -22Q44 -34 40 -56', front=star(43, -68, 11, '#F2C24B')), bear(0, 0, 1, 'u', 0)]
    return f'<svg class="loose" viewBox="-110 -110 220 160" style="left:{x}%;top:{y}%;width:{s}rem" aria-hidden="true">{kinds[k]}</svg>'
def scatter(): return ''.join(loose(*z) for z in ((5, 9, 9, 0), (17, 27, 8, 1), (86, 8, 9, 3), (76, 28, 8, 4), (3, 32, 7.4, 2), (91, 41, 8, 0), (33, 74, 7.4, 3), (22, 86, 8, 1), (62, 92, 7.4, 2), (91, 78, 9, 1)))
def placket(): return "url(&quot;data:image/svg+xml," + __import__('urllib.parse').parse.quote(f'<svg xmlns="http://www.w3.org/2000/svg" width="112" height="360" viewBox="0 0 112 360">{R(4, 0, 104, 360, "#16151A")}{L("M4 0V360M108 0V360", LINE, 4)}{L("M16 0V360M96 0V360", LINE, 1.6, "stroke-dasharray=" + chr(34) + "9 7" + chr(34) + " opacity=" + chr(34) + ".5" + chr(34))}{L("M56 146V214", LINE, 3)}{button(56, 180, 23)}</svg>') + "&quot;)"
def hem():
    slip = lambda x, t: G(f'translate({x} 250) rotate({t})', E(4, 40, 66, 13, '#000', 'opacity=".35"'), P('M-52 30Q-60 -20 -30 -46Q0 -62 30 -46Q60 -20 52 30Q0 46 -52 30Z', '#8A5A38'), P('M-40 -34Q0 -50 40 -34Q50 -8 46 6Q0 -10 -46 6Q-50 -8 -40 -34Z', '#3A2418'), G('translate(0 14) scale(1.5)', head('z')))
    return f'<svg class="hem" viewBox="0 0 1600 420" preserveAspectRatio="xMidYMin slice" role="img" aria-label="The hem of the pyjamas, and a pair of bear slippers on the floor">{R(0, 20, 1600, 400, "#8A5F3E")}{"".join(L(f"M0 {y}H1600", "#6E4830", 3) for y in range(110, 420, 62))}{"".join(L(f"M{x} {y}v62", "#6E4830", 3) for j, y in enumerate(range(48, 420, 62)) for x in range(90 + j % 2 * 170, 1600, 340))}{E(800, 262, 470, 120, "#D8432E")}{E(800, 262, 440, 106, "#E9DDC4")}{E(800, 262, 330, 74, "none", "stroke=" + chr(34) + "#D8432E" + chr(34) + " stroke-width=" + chr(34) + "7" + chr(34))}{P("M0 0H1600V66Q1200 92 800 70T0 78Z", "#000", "opacity=" + chr(34) + ".35" + chr(34))}{slip(722, -8)}{slip(882, 9)}{P("M0 0H1600V48Q1200 74 800 52T0 60Z", CLOTH)}{L("M0 58Q400 30 800 50T1600 46", LINE, 6)}</svg>'
def cover():
    """The left half of the shirt, with the pocket."""
    q = [(80, 610, .8, 'o', -6), (200, 690, .8, 'z', 8)]
    lap = lambda s: G(f'translate(300 0) scale({s} 1)', P('M-150 0L0 236L-54 256L-190 186L-160 152L-256 116L-236 0Z', CLOTH), P('M-150 0L0 236L-54 256L-184 183Q-134 80 -150 0Z', '#25232B'), L('M-236 -4L-256 116L-160 152L-190 186L-54 256L0 236', '#8E8776', 5))
    return f'<svg viewBox="0 0 600 800" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{R(0, 0, 600, 800, CLOTH)}{"".join(bear(*z) for z in q)}{"".join(star(x, y, r) for x, y, r in ((190, 570, 8), (404, 276, 7), (150, 520, 6), (400, 770, 7), (30, 660, 7), (576, 500, 7)))}{P("M262 236H338V800H262Z", "#16151A")}{L("M262 232V800M338 232V800", LINE, 5)}{"".join(button(300, y, 19) for y in (330, 520, 710))}{P("M150 0L300 236L450 0Z", "#33313A")}{lap(-1)}{lap(1)}{G("translate(362 528) scale(.7)", G("translate(150 66)", limb("M-44 20V-6", w=20), limb("M44 20V-6", w=20), G("scale(1.55)", head("o", 0, 0, -12))), P("M6 70H294V264L150 322L6 264Z", CLOTH), L("M6 70H294V264L150 322L6 264Z", LINE, 6), L("M6 104H294", LINE, 5), bear(84, 204, .5, "z", 6), bear(214, 216, .5, "o", -6))}</svg>'
def write(root):
    import os
    p = os.path.join(root, 'assets/issues/bears.svg'); s = f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="520" viewBox="0 0 520 520">{tile()}</svg>'
    if not os.path.exists(p) or open(p).read() != s: open(p, 'w').write(s)
