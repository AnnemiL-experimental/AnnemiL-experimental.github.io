"""May 2022: a place that is open at four in the morning, by a petrol station and a field of corn. One post to a table; it gets light."""
import math, random
from sep25 import P, L, R, C, E, G
INK, RED, CREAM, CHROME, YOLK = '#1B2238', '#C8402F', '#F6EFE0', '#C6CDD3', '#F4B93E'
HAIR, SKIN, GREEN, GREEN2 = '#1D181A', '#EBC3A2', '#A9BF94', '#8CA277'

def corn(x, y, h, q, dark=0):
    a, z, ear = (('#4F7A4A', '#3B6140', '#E2B64A'), ('#1D3A3C', '#16302F', '#5C5A35'))[dark]; s = L(f'M{x:.0f} {y}Q{x + q.uniform(-4, 4):.0f} {y - h / 2:.0f} {x:.0f} {y - h:.0f}', z, h * .035)
    for i in range(6):
        k = -1 if i % 2 else 1; yy = y - h * (.12 + i * .13); w = h * q.uniform(.2, .3) * k
        s += P(f'M{x:.0f} {yy:.0f}Q{x + w * .55:.0f} {yy - h * .2:.0f} {x + w:.0f} {yy - h * .02:.0f}Q{x + w * .5:.0f} {yy - h * .1:.0f} {x:.0f} {yy + h * .035:.0f}Z', a if i % 3 else z)
    s += E(x + h * .035, y - h * .5, h * .032, h * .085, ear, f'transform="rotate(12 {x:.0f} {y - h * .5:.0f})"')
    return s + ''.join(L(f'M{x:.0f} {y - h:.0f}q{d * h * .5:.1f} {-h * .06:.1f} {d * h:.1f} {-h * .1:.1f}', ear, 1.6) for d in (-.07, 0, .07))
def field(x0, x1, y, h, step, seed, dark=1):
    q = random.Random(seed); s = ''; x = x0
    while x < x1: s += corn(x, y + q.uniform(-3, 5), h * q.uniform(.82, 1.12), q, dark); x += step * q.uniform(.7, 1.3)
    return s
def waffle(x, y, w=1, butter=True):
    """Seen a little from above, so the squares show."""
    s = E(0, 0, 78, 21, '#fff') + E(0, -2, 66, 16, '#DDE1DF') + P('M-54 -14A54 19 0 0 0 54 -14V-25H-54Z', '#A9682A') + ''.join(R(-49 + i * 14, -17 + 13 * (1 - (abs(i - 3.5) / 4.2) ** 2), 5, 8, '#8A5220', 1) for i in range(8))
    s += E(0, -25, 54, 19, '#EDB761') + E(0, -25, 49, 16.5, '#D9964A')
    for r in range(-2, 3):
        for c in range(-4, 5):
            cx, cy = c * 11 + r * 2.2, -25 + r * 6.4
            if (cx / 49) ** 2 + ((cy + 25) / 16.5) ** 2 < .92: s += P(f'M{cx - 4.6:.1f} {cy - 2.4:.1f}h8.6l1 4.800h-8.6z', '#A9682A') + P(f'M{cx - 3.4:.1f} {cy:.1f}h8l.6 2.400h-8.2z', '#7A4015' if (r * 3 + c) % 4 == 0 else '#C07D35')
    if butter: s += P('M-17 -30Q-25 -20 -16 -17Q-14 -10 -8 -14Q4 -10 10 -14Q14 -4 18 -14Q27 -20 17 -30Q0 -38 -17 -30Z', '#7A3A10', 'opacity=".62"') + P('M-12 -34L2 -39L14 -34L0 -28Z', '#FFF3B5') + P('M-12 -34L0 -28V-21L-12 -27Z', '#F2D56B') + P('M14 -34L0 -28V-21L14 -27Z', '#E2C257')
    return G(f'translate({x} {y}) scale({w})', s)
steam = lambda x, y: ''.join(f'<path class="stm8" style="--w:{-i * .9}s" d="M{x + i * 11 - 11} {y}q8 -11 0 -21t0 -21" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" opacity=".6"/>' for i in range(3))
cup = lambda x, c='#fff', band=RED: P(f'M{x - 24} 104H{x + 24}L{x + 20} 146Q{x} 151 {x - 20} 146Z', c) + P(f'M{x + 22} 112q17 1 13 16q-4 11 -16 9', 'none', f'stroke="{c}" stroke-width="6"') + E(x, 104, 24, 5.5, '#E3E6E4') + E(x, 105, 20, 4, '#5A3320') + L(f'M{x - 22.5} 118H{x + 22.5}', band, 3)

# ─── on the tables: 360 wide, the table top at 150 ───
def bricks():
    cloche = P('M34 146V104A56 56 0 0 1 146 104V146Z', '#fff', 'opacity=".2"') + L('M34 146V104A56 56 0 0 1 146 104V146', '#fff', 2.4) + C(90, 43, 6, '#fff') + L('M48 100A42 42 0 0 1 76 64', '#fff', 4, 'opacity=".8"')
    pud = P('M66 146L72 110H108L114 146Z', '#FBE3D3') + P('M71 112Q90 122 109 112L107 104H73Z', '#D98B6A') + P('M90 104l-13 -10v14zM90 104l13 -10v14z', '#E58A98') + C(90, 104, 4, '#C75D70') + C(82, 126, 1.8, INK) + C(98, 126, 1.8, INK) + C(77, 131, 3.4, '#F2A9A0') + C(103, 131, 3.4, '#F2A9A0') + L('M88 131q2 2 4 0', INK, 1.4)
    b = lambda x, y: R(x, y, 62, 24, '#B5533B', 2) + R(x, y, 62, 6, '#CB6C50', 2) + ''.join(C(x + 15 + i * 16, y + 15, 3.4, '#8C3B29') for i in range(3))
    return E(90, 148, 66, 6, '#fff') + pud + cloche + b(212, 124) + b(278, 124) + b(244, 99) + P('M240 98Q238 64 276 62Q314 64 312 98Z', YOLK) + R(232, 94, 88, 7, '#D99B22', 3) + P('M268 63H284V96H268Z', '#FFD877')
def pot():
    return G('', f'<g class="lid8">{P("M126 62Q176 42 226 62Z", "#8E99A2")}{C(176, 47, 6, INK)}</g>') + P('M124 64H228L238 138Q176 156 114 138Z', CHROME) + P('M196 64H228L238 138Q216 146 200 147Z', '#98A3AC') + P('M126 74L92 60L84 70L120 100Z', '#98A3AC') + P('M228 76Q272 72 266 108Q262 130 236 128', 'none', f'stroke="{INK}" stroke-width="9"') + L('M136 78L130 130', '#fff', 5, 'opacity=".8"') + C(168, 106, 17, '#fff') + L('M156 112A13 13 0 0 1 180 112', '#98A3AC', 2) + L('M168 108L180 99', RED, 3) + steam(150, 40) + steam(206, 40) + cup(310)
def week():
    g = lambda x, last: (L(f'M{x} 146V116M{x - 16} 148H{x + 16}', '#EAF0F2', 3.4) + P(f'M{x - 25} 72H{x + 25}L{x} 118Z', '#EAF0F2', 'opacity=".45"') + P(f'M{x - 18} 81H{x + 18}L{x} 116Z', '#E8604A') + L(f'M{x - 25} 72H{x + 25}L{x} 118Z', '#fff', 2) + L(f'M{x + 4} 104L{x + 27} 54', '#6B8F4E', 3) + C(x + 15, 80, 8, '#6B8F4E') + C(x + 15, 80, 3, RED)) if last else R(x - 15, 96, 30, 51, '#EAF0F2', 4, 'opacity=".38"') + R(x - 13, 112, 26, 33, '#A9C9D6', 3, 'opacity=".8"') + L(f'M{x - 15} 97V146H{x + 15}V97', '#fff', 2)
    return ''.join(g(44 + i * 66, i == 4) for i in range(5))
def purse():
    return P('M28 66H154V146H28Z', CREAM) + P('M28 66L91 112L154 66Z', '#E2D5B8') + L('M28 146L78 102M154 146L104 102', '#D2C3A2', 1.6) + R(124, 74, 22, 24, RED, 1) + R(127, 77, 16, 18, '#F0A08F') + P('M196 146Q188 98 206 92H300Q318 98 310 146Z', '#7A4A2E') + P('M206 92Q253 78 300 92Q254 104 206 92Z', '#3A2216') + L('M206 92Q253 104 300 92', '#D9B36A', 4) + C(250, 84, 5, '#D9B36A') + C(257, 84, 5, '#D9B36A') + ''.join(E(x, 145, 9, 3.5, '#D9B36A') for x in (326, 338)) + f'<g class="moth8">{P("M262 62q-15 -14 -15 1q0 9 15 6q15 3 15 -6q0 -15 -15 -1z", "#E3E6E4")}</g>'
def lesson():
    h = 'M0 14C-26 -6 -14 -24 0 -12C14 -24 26 -6 0 14Z'
    return R(36, 30, 196, 116, '#8A5A36', 4) + R(45, 39, 178, 98, '#2F5145', 2) + G('translate(80 88)', P(h, 'none', 'stroke="#fff" stroke-width="2.600"')) + G('translate(134 88)', P('M0 14C-26 -6 -14 -24 0 -12', 'none', 'stroke="#fff" stroke-width="2.600"') + P('M0 -12C14 -24 26 -6 0 14', 'none', 'stroke="#fff" stroke-width="2.600" stroke-dasharray="3 6"')) + G('translate(188 88)', P(h, 'none', 'stroke="#fff" stroke-width="2.200" stroke-dasharray="3 6"')) + L('M58 118H210', '#fff', 1.6, 'opacity=".5" stroke-dasharray="4 5"') + R(52, 132, 26, 5, '#fff', 2) + R(256, 126, 82, 20, '#3E6FA0', 2) + R(262, 130, 76, 12, CREAM) + R(262, 108, 74, 18, RED, 2) + R(268, 111, 68, 12, CREAM) + P('M298 106Q278 104 280 88Q284 76 298 82Q312 76 316 88Q318 104 298 106Z', '#D2453A') + L('M298 82q1 -9 8 -12', '#5A3A22', 2.6)
def eyes():
    eye = lambda x: P(f'M{x - 21} 100Q{x} 78 {x + 21} 100Q{x} 120 {x - 21} 100Z', '#fff') + f'<g class="eye8">{C(x, 100, 10, "#6B4A2E")}{C(x, 100, 5, INK)}{C(x + 3, 96, 2.4, "#fff")}</g>'
    gl = lambda x: P(f'M{x - 32} 58H{x + 32}L{x + 26} 146H{x - 26}Z', '#EAF0F2', 'opacity=".3"') + P(f'M{x - 30} 76H{x + 30}L{x + 25} 143H{x - 25}Z', '#E0A03C', 'opacity=".75"') + eye(x) + L(f'M{x - 32} 58L{x - 26} 146H{x + 26}L{x + 32} 58', '#fff', 2.6) + R(x - 20, 64, 15, 15, '#fff', 3, f'opacity=".55" transform="rotate(14 {x - 12} 70)"')
    return gl(86) + gl(172) + P('M250 146V88Q250 76 260 70V38H282V70Q292 76 292 88V146Z', '#3F6B4C') + R(258, 34, 26, 9, YOLK, 2) + R(250, 96, 42, 32, CREAM) + L('M258 108H284M258 116H276', '#A8553B', 2) + L('M258 82V92', '#9CC0A3', 4)
def tower():
    s = E(180, 146, 86, 7, '#fff'); q = random.Random(5)
    for i in range(9): x = 180 + q.uniform(-5, 5); y = 141 - i * 12; s += R(f'{x - 58:.0f}', y - 11, 116, 11.5, '#D9964A', 5.5) + R(f'{x - 56:.0f}', y - 11, 112, 4, '#F0BE74', 2)
    return s + P('M124 30Q180 16 236 30Q240 40 230 42Q228 66 220 66Q214 66 213 44Q190 50 166 45Q164 90 155 90Q147 90 147 43Q124 42 124 30Z', '#8E4A17', 'opacity=".85"') + P('M162 24L182 16L202 24L182 32Z', '#FFF0A8') + P('M162 24L182 32V41L162 33Z', '#F2D56B') + P('M202 24L182 32V41L202 33Z', '#E2C257') + ''.join(C(x, 142, 6, RED) for x in (112, 250, 262)) + L('M296 60V146M288 60V84Q288 92 296 92Q304 92 304 84V60', CHROME, 4)
def whale():
    return E(180, 147, 132, 6, '#fff') + P('M92 140Q92 82 158 80Q212 80 236 116Q252 124 262 104Q252 88 266 78Q274 84 276 92Q286 82 298 86Q298 102 278 108Q272 138 236 142Z', '#46658A') + P('M94 128Q140 142 214 142H104Q94 142 94 128Z', '#DCE5EA') + C(122, 112, 3.4, INK) + L('M96 126Q108 130 118 124', INK, 2) + P('M158 126Q172 146 192 138Q182 120 158 126Z', '#35506F') + ''.join(E(x, 144, 3, 2, '#EBD9AE') for x in range(74, 296, 9)) + P('M306 148Q318 136 338 140T360 148Z', '#A9C9D6')
def plate():
    return waffle(140, 146, 1.35) + P('M236 146Q240 122 270 124Q300 118 304 146Z', '#C98B3A') + L('M246 140l8 -10M258 142l7 -12M270 138l9 -9M284 142l6 -10', '#F0C173', 3) + R(320, 74, 24, 73, '#6E3514', 6) + R(325, 58, 14, 18, CHROME, 3) + R(320, 96, 24, 26, CREAM)
def egg():
    return E(170, 146, 104, 8, '#fff') + P('M84 138Q78 118 118 118Q134 102 170 108Q214 98 226 116Q262 116 258 136Q238 146 200 142Q150 150 118 142Q90 146 84 138Z', '#FFFDF5') + P('M140 126A32 25 0 0 1 204 126Q172 140 140 126Z', YOLK) + P('M150 118Q156 106 170 105', 'none', 'stroke="#FFE9A8" stroke-width="5" stroke-linecap="round"') + ''.join(C(x, 137, 1.6, INK) for x in (112, 124, 220, 236)) + L('M294 62V146M286 62V84Q286 92 294 92Q302 92 302 84V62', CHROME, 4)
def tea():
    return E(116, 147, 40, 5, '#E3E6E4') + P('M88 98H144L139 140Q116 150 93 140Z', '#EAF0F2') + E(116, 98, 28, 6, '#fff') + E(116, 100, 24, 4.4, '#8C6A32') + L('M104 100q6 -2 11 0', '#5E6B34', 3) + E(240, 147, 40, 5, '#E3E6E4') + P('M212 98H268L263 140Q240 150 217 140Z', '#EAF0F2') + E(240, 98, 28, 6, '#fff') + E(240, 99, 24, 4.4, '#C9CED0') + P('M286 146L300 122L314 128L304 147Z', '#fff')
def box():
    return P('M70 146V72H188V146Z', '#E8604A') + P('M188 72L214 60V134L188 146Z', '#B9402F') + P('M70 72L52 52L166 52L188 72Z', '#F28A72') + P('M96 86H162V130H96Z', '#7A2A20') + P('M110 130V112Q110 98 129 98Q148 98 148 112V130Z', 'none', 'stroke="#F3B9A8" stroke-width="2.400" stroke-dasharray="4 5"') + R(244, 108, 74, 38, '#8FB4C4', 4) + P('M264 108Q260 82 276 74Q282 88 294 80Q300 94 296 108Z', '#fff') + ''.join(P(f'M{x} 146q-11 -10 -1 -17q12 4 9 13q-1 5 -8 4z', '#fff') for x in (226, 336)) + ''.join(f'<path class="drop8" style="--w:-{i * .8}s" d="M{x} 84q-5 9 0 12q6 -3 0 -12z" fill="#A9D4E6"/>' for i, x in enumerate((226, 238)))
def mirror():
    face = lambda x, c, smile: P(f'M{x - 19} 92Q{x - 20} 60 {x} 60Q{x + 20} 60 {x + 19} 92L{x + 25} 124H{x - 25}Z', HAIR) + E(x, 87, 13, 16, SKIN) + P(f'M{x - 14} 84Q{x - 10} 68 {x} 68Q{x + 11} 68 {x + 14} 84Q{x + 4} 80 {x} 74Q{x - 5} 81 {x - 14} 84Z', HAIR) + R(x - 5, 100, 10, 12, SKIN) + P(f'M{x - 25} 134Q{x - 22} 111 {x} 111Q{x + 22} 111 {x + 25} 134Z', c) + (L(f'M{x - 8} 88q3 -4 6 0M{x + 2} 88q3 -4 6 0M{x - 5} 95q5 5 10 0', INK, 1.8) + C(x - 9, 93, 2.6, '#E89B8A') + C(x + 9, 93, 2.6, '#E89B8A') if smile else C(x - 5, 88, 1.6, INK) + C(x + 5, 88, 1.6, INK) + L(f'M{x - 3} 97h6', INK, 1.6))
    return R(118, 48, 120, 98, '#8E99A2', 8) + R(126, 54, 104, 84, '#DCE4E8', 4) + face(178, YOLK, True) + L('M136 62L152 60M136 74L144 73', '#fff', 5) + R(118, 40, 120, 14, CHROME, 5) + P('M150 42Q178 18 208 42Z', '#fff') + R(268, 100, 26, 47, RED, 5) + P('M274 100L281 82L288 100Z', RED) + R(304, 104, 24, 43, YOLK, 5) + P('M309 104L316 87L323 104Z', YOLK)
def cream(): return cup(180)

THINGS = {'t0502-2201': bricks, 't0505-1326': pot, 't0505-1522': week, 't0507-0127': purse, 't0507-1225': lesson, 't0507-1520': eyes, 't0507-2058': tower, 't0510-0120': whale, 't0516-0255': plate, 't0516-2315': egg, 't0519-0219': tea, 't0523-1822': box, 't0525-0105': mirror}
def on_table(pid): return f'<svg class="set8" viewBox="0 0 360 152" aria-hidden="true">{THINGS[pid]()}</svg>' if pid in THINGS else ''
def outside(i, day=False):
    """What stands under each window: the same field, further along."""
    far = ''
    if i % 5 == 1: far = G('translate(262 2)', R(190, 62, 90, 7, '#B9402F'), R(198, 69, 4, 40, '#6B7686'), R(268, 69, 4, 40, '#6B7686'), R(196, 69, 78, 3, '#FFF3C4'))
    if i % 5 == 3: far = P('M430 112V74L458 56L486 74V112Z', '#26344A') + R(496, 50, 22, 62, '#2C3C54') + P('M496 50Q507 38 518 50Z', '#3A4C66')
    return f'<svg class="out8" viewBox="0 0 600 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{R(-600, 110, 1800, 40, "#5E7F4C" if day else "#14232F")}{far}<g class="lorry8" style="--w:{(i % 2) * 3 - i * 2.3:.1f}s">{R(0, 88, 62, 24, "#3B4A63", 2)}{P("M64 112V92H76L84 101V112Z", "#54657F")}{R(83, 103, 4, 4, "#FFF3C4")}{P("M87 103L190 94V116L87 108Z", "#FFF3C4", "opacity=\'.28\'".replace(chr(39), chr(34)))}{C(14, 113, 5, "#0C141E")}{C(50, 113, 5, "#0C141E")}{C(74, 113, 5, "#0C141E")}</g></svg><i class="corn8" style="--x:{-i * 173}px"></i>'

def me():
    """Me, at the window, with everything I ordered."""
    h = P('M-66 -150Q-74 -236 0 -240Q74 -236 66 -150Q70 -80 88 -26Q70 -30 64 -44Q66 -22 52 -8L30 -70H-30L-50 -4Q-64 -20 -62 -46Q-70 -28 -88 -26Q-70 -80 -66 -150Z', HAIR)
    body = P('M-104 0Q-104 -76 -42 -86L-20 -92H20L42 -86Q104 -76 104 0Z', GREEN) + P('M-24 -92Q0 -70 24 -92L20 -98H-20Z', GREEN2) + P('M-17 -124H17V-92Q0 -78 -17 -92Z', '#DDB08D')
    face = P('M-46 -168Q-46 -214 0 -216Q46 -214 46 -168Q44 -118 0 -108Q-44 -118 -46 -168Z', SKIN) + P('M-50 -156Q-54 -224 0 -226Q54 -224 50 -156Q42 -172 38 -190Q18 -180 2 -200Q-14 -180 -36 -188Q-42 -172 -50 -156Z', HAIR) + L('M-29 -160q9 -8 18 0M11 -160q9 -8 18 0', HAIR, 3.4) + L('M-30 -176q9 -5 18 -1M12 -177q9 -4 18 1', HAIR, 2.6) + L('M-2 -150q-4 8 3 10', '#C99776', 2.4) + L('M-13 -132Q0 -120 13 -132', '#A8473B', 3.4) + E(-31, -144, 9, 5.5, '#E89B8A', 'opacity=".6"') + E(31, -144, 9, 5.5, '#E89B8A', 'opacity=".6"')
    locks = P('M-46 -170Q-60 -110 -52 -52Q-66 -90 -62 -160Z', '#322A2D') + P('M47 -170Q60 -110 54 -50Q66 -92 62 -160Z', '#322A2D')
    arms = P('M-100 -8Q-116 -50 -82 -64Q-62 -40 -42 -22L-46 0H-96Z', GREEN2) + E(-40, -10, 14, 11, SKIN) + P('M100 -8Q122 -46 90 -66Q66 -62 52 -34L62 0H98Z', GREEN2) + E(54, -34, 12, 13, SKIN) + L('M54 -26L40 -78', CHROME, 5) + L('M33 -92L36 -78Q40 -72 46 -80L44 -94M38 -93L41 -78', CHROME, 3)
    return h + body + face + locks + arms
def dawn():
    q = random.Random(2)
    table = R(-400, 560, 2400, 16, CREAM) + R(-400, 576, 2400, 9, CHROME) + R(-400, 585, 2400, 160, '#A93325') + ''.join(R(-400 + i * 100, 585, 3, 160, '#8C281C') for i in range(24))
    fl = lambda x, y, c: ''.join(E(x + 8 * math.cos(a), y + 8 * math.sin(a), 6.5, 6.5, c) for a in (k * 1.257 for k in range(5))) + C(x, y, 5, '#F4B93E')
    food = waffle(800, 556, 1.3) + G('translate(790 406)', cup(180)) + steam(970, 498) + L('M604 520Q602 480 586 458M606 520Q608 470 622 444M602 520Q600 490 612 480', '#4F7A4A', 3) + fl(584, 452, '#fff') + fl(624, 438, '#F2A08C') + fl(613, 476, '#fff') + P('M588 508H620L624 558H584Z', '#3E6FA0') + R(585, 504, 38, 7, '#5E8DBB', 3)
    rays = ''.join(P(f'M0 0L{900 * math.cos(a):.0f} {900 * math.sin(a):.0f}L{900 * math.cos(a + .09):.0f} {900 * math.sin(a + .09):.0f}Z', '#FFF3C4', 'opacity=".28"') for a in (math.pi + i * .19 for i in range(17)))
    return f'<svg class="dawn8" viewBox="0 0 1600 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g transform="translate(800 400)"><g class="rays8">{rays}</g>{C(0, 0, 150, "#FFE08A")}{C(0, 0, 122, "#FFD25A")}</g>{P("M-400 420Q300 384 800 404T2000 396V700H-400Z", "#7E9A5A")}{field(-60, 1660, 566, 150, 34, 77, 0)}<g transform="translate(800 562) scale(1.12)">{me()}</g>{table}{food}</svg>'

def diner(bugs=True):
    q = random.Random(404); s = ''
    # the field, both sides, and the road
    s += P('M-600 640Q200 596 800 618T2200 604V760H-600Z', '#14283A') + field(-380, 470, 690, 104, 23, 1) + field(1130, 1990, 690, 104, 23, 2) + field(-380, 40, 716, 150, 32, 3) + field(1270, 1990, 716, 158, 32, 4)
    # petrol
    s += P('M60 560H420L400 700H80Z', '#FFF3C4', 'opacity=".13"') + R(50, 522, 380, 38, '#EDEBE2', 3) + R(50, 536, 380, 10, RED) + R(66, 560, 348, 5, '#FFF9DE') + R(98, 560, 11, 142, '#B9C0C6') + R(370, 560, 11, 142, '#B9C0C6')
    for x in (176, 262): s += R(x - 6, 694, 52, 9, '#8E99A2', 2) + R(x, 616, 40, 80, '#EDEBE2', 4) + R(x, 616, 40, 16, RED, 4) + R(x + 7, 638, 26, 16, '#2B3B4E', 2) + L(f'M{x + 12} 643h15M{x + 12} 649h10', '#9FE0B8', 2) + P(f'M{x + 40} 640Q{x + 58} 650 {x + 52} 676T{x + 44} 690', 'none', f'stroke="{INK}" stroke-width="3.500"')
    # the diner
    s += P('M470 700L420 800H1180L1130 700Z', '#FFD98A', 'opacity=".22"') + R(480, 500, 640, 202, '#E9DDC4') + R(480, 646, 640, 56, RED) + ''.join(L(f'M{x} 650V702', '#A93325', 2) for x in range(500, 1120, 20)) + R(480, 640, 640, 8, CHROME) + R(464, 484, 672, 26, CHROME, 5) + R(464, 492, 672, 5, RED) + R(464, 500, 672, 3, '#8E99A2')
    s += R(500, 526, 470, 112, '#FFE3A0') + P('M500 526H970V552H500Z', '#FFD07A') + ''.join(R(x, 556, 74, 5, '#B98B4E') + ''.join(R(x + 6 + i * 13, 545, 8, 11, c, 2) for i, c in enumerate(('#fff', '#6B8F4E', '#fff', RED, '#fff'))) for x in (524, 704)) + R(500, 612, 470, 7, '#8A5A36') + R(500, 619, 470, 19, '#B9402F')
    s += ''.join(L(f'M{x} 526V546', INK, 2) + P(f'M{x - 15} 560Q{x} 536 {x + 15} 560Z', RED) + E(x, 561, 9, 3.4, '#FFFBE8') + C(x, 566, 26, '#FFF6CF', 'opacity=".35"') for x in (560, 660, 760, 860, 930))
    s += G('translate(840 612)', P('M-15 0V-26Q-14 -36 0 -36Q14 -36 15 -26V0Z', '#fff'), E(0, -45, 8, 9.5, '#C98F66'), P('M-9 -51V-60Q0 -68 9 -60V-51Z', '#fff')) + G('translate(604 638)', P('M-14 0V-26Q-13 -37 0 -37Q13 -37 14 -26V0Z', GREEN), E(0, -47, 8, 10, SKIN), P('M-10 -44Q-12 -61 0 -61Q12 -61 10 -44L15 -13L9 -17L6 -9L1 -16L-5 -9L-8 -17L-15 -13Z', HAIR))
    s += ''.join(R(x, 526, 6, 112, CHROME) for x in (500, 616, 733, 850, 964)) + R(990, 528, 74, 174, CHROME, 3) + R(998, 536, 58, 116, '#FFE3A0', 2) + R(998, 662, 58, 32, '#98A3AC') + L('M1048 600V640', INK, 4) + R(1008, 552, 38, 20, INK, 3) + f'<g class="open8">{L("M1014 562h26", "#FF8A73", 4)}</g>'
    # tall sign
    s += '<g id="pole8">' + R(1186, 250, 13, 452, '#8E99A2') + R(1226, 250, 13, 452, '#8E99A2') + R(1130, 176, 166, 116, RED, 14) + R(1138, 184, 150, 100, 'none', 10, 'stroke="#FFD98A" stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"') + G('translate(1213 252) scale(.82)', waffle(0, 0)) + R(1146, 304, 134, 34, CREAM, 5) + '<text x="1213" y="328" text-anchor="middle" font-family="Bricolage Grotesque,Helvetica,sans-serif" font-weight="800" font-size="20" fill="#1B2238">24 HOURS</text></g>'
    # ground, a car
    s += P('M-600 700H2200V960H-600Z', '#1C2433') + P('M-600 700H2200V706H-600Z', '#38445A') + P('M430 706H1170L1290 900H310Z', '#FFD98A', 'opacity=".1"') + ''.join(R(x, 830, 90, 7, '#D9B75A', 2) for x in range(-500, 2200, 170))
    s += G('translate(1010 722)', E(80, 32, 96, 7, '#0F1624'), P('M-10 28V4Q-8 -6 10 -8L34 -30Q38 -34 48 -34H104Q112 -34 118 -28L136 -8Q164 -6 170 8V28Z', '#4F86A6'), P('M42 -8L54 -26H76V-8ZM84 -8V-26H104L120 -8Z', '#CFE3EA'), R(-12, 14, 184, 5, CHROME), C(28, 28, 13, INK), C(132, 28, 13, INK), C(28, 28, 6, CHROME), C(132, 28, 6, CHROME), R(162, 4, 9, 7, '#FFF3C4', 2), R(-11, 4, 7, 8, '#FF7A62', 2))
    # bugs round the light
    return s + ''.join(f'<circle class="bug8" style="--w:-{i * .7:.1f}s" cx="{q.uniform(1120, 1310):.0f}" cy="{q.uniform(160, 300):.0f}" r="2" fill="#FFF3C4"/>' for i in range(9 if bugs else 0))
def night(box, ratio='xMidYMax slice', words=True):
    q = random.Random(12); star = ''.join(C(f'{q.uniform(-500, 2100):.0f}', f'{q.uniform(-500, 520):.0f}', q.choice((1, 1.3, 1.9)), '#fff', f'opacity="{q.uniform(.25, .9):.2f}"') for _ in range(210))
    sign = R(560, 470, 8, 18, '#8E99A2') + R(1032, 470, 8, 18, '#8E99A2') + R(500, 466, 600, 7, '#8E99A2')
    t = '<text class="sign8" x="800" y="452" text-anchor="middle" font-size="132" textLength="560">凌晨四点</text>' if words else ''
    return f'<svg class="night8" viewBox="{box}" preserveAspectRatio="{ratio}" aria-hidden="true">{star}{sign}{t}{diner(words)}</svg>'
def write(root):
    """The cover for the shelf, baked: written only if it is missing."""
    import re, subprocess, tempfile, pathlib
    out = pathlib.Path(root) / 'four' / 'cover.jpg'
    out.parent.mkdir(exist_ok=True)
    for name, dark in (('field', 1), ('day', 0)):
        g = field(-900, -430, 102, 78, 17, 5, dark); (out.parent / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 470 100" width="470" height="100">' + ''.join(f'<g transform="translate({x} 0)">{g}</g>' for x in (430, 900, 1370)) + '</svg>')
    if out.exists(): return
    out.parent.mkdir(exist_ok=True); tmp = pathlib.Path(tempfile.mkdtemp()) / 'c.svg'; svg = night('430 -120 740 987', words=False); svg = re.sub(r'<g id="pole8">.*?24 HOURS</text></g>', '', svg, flags=re.S); i = svg.index('>') + 1
    svg = svg[:i] + '<defs><linearGradient id="nsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1430"/><stop offset=".7" stop-color="#24375F"/><stop offset="1" stop-color="#4A5478"/></linearGradient></defs><rect x="0" y="-200" width="1700" height="900" fill="url(#nsk)"/>' + svg[i:]
    tmp.write_text(svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1200" ', 1))
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '84', str(tmp), '--out', str(out)], check=True, capture_output=True)
