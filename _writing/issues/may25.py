"""May 2025. A lake, a rod, and one line that goes all the way down the page."""
import math, random
from sep25 import P, L, R, C, E, G

def crappie(k):
    # the speckled silver one in the blue tub; it faces right
    q = random.Random(4); body = 'M150 62Q128 24 78 22Q34 24 14 52Q6 60 14 70Q36 100 80 102Q128 100 150 62Z'
    spots = ''.join(E(f'{x:.0f}', f'{y:.0f}', f'{q.uniform(1.6, 4.4):.1f}', f'{q.uniform(1.4, 3):.1f}', '#2C3B33') for x, y in ((q.uniform(24, 118), 26 + abs(q.gauss(0, 26))) for _ in range(80)))
    return f'<svg class="fsh5" viewBox="-44 0 204 124"><defs><linearGradient id="cr{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E7568"/><stop offset=".4" stop-color="#C9D3BC"/><stop offset=".75" stop-color="#EEF0E2"/><stop offset="1" stop-color="#B9C6BE"/></linearGradient><clipPath id="cb{k}"><path d="{body}"/></clipPath></defs>' + G('', '<g class="tl5">' + P('M22 60Q-6 44 -38 28Q-26 60 -38 96Q-6 80 22 66Z', '#93A596') + L('M14 60L-28 42M14 62L-30 62M14 65L-28 84', '#5E7568', 1.4) + '</g>') + P('M46 32Q58 2 104 6Q112 14 104 28Z', '#7E9384') + L('M58 26L66 9M70 23L78 6M82 23L90 5M94 25L99 8', '#4E6358', 1.6) + P('M52 96Q58 122 96 118Q104 108 100 98Z', '#8CA092') + L('M64 100L70 117M76 101L82 118M88 100L92 116', '#5E7568', 1.4) + P(body, f'url(#cr{k})') + f'<g clip-path="url(#cb{k})">{spots}</g>' + L('M118 34Q104 60 120 92', '#5E7568', 2) + P('M96 64Q78 60 70 74Q84 84 98 72Z', '#A9B7A6') + C(132, 54, 7.5, '#E6DFA8') + C(133, 54, 4.6, '#12191A') + C(134.500, 52.500, 1.4, '#FFF') + L('M151 63Q142 70 134 70', '#3C4C45', 2) + '</svg>'

def bass(k):
    body = 'M190 52Q170 26 110 24Q50 26 10 48Q4 54 10 60Q50 84 112 84Q168 82 190 52Z'
    q = random.Random(8); blot = ''.join(E(x, f'{53 + q.uniform(-3, 3):.0f}', q.randint(7, 11), f'{q.uniform(4, 7):.0f}', '#22332C') for x in range(20, 150, 13))
    return f'<svg class="fsh5" viewBox="-40 0 240 110"><defs><linearGradient id="ba{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#33483A"/><stop offset=".5" stop-color="#7C8F62"/><stop offset=".75" stop-color="#D9DDC2"/><stop offset="1" stop-color="#EFEDDD"/></linearGradient></defs><g class="tl5">' + P('M18 54Q-8 40 -34 24Q-24 54 -34 86Q-8 70 18 56Z', '#4F6650') + L('M8 54L-26 38M8 55L-24 55M8 56L-26 72', '#2C3F33', 1.4) + '</g>' + P('M60 30L72 8L104 12L108 26ZM40 36Q44 20 58 18L60 32Z', '#4F6650') + P('M56 80L64 100L84 96L86 82Z', '#6D8262') + P(body, f'url(#ba{k})') + blot + L('M146 32Q134 54 146 78', '#33483A', 2) + P('M132 62Q112 60 104 74Q122 82 134 70Z', '#8A9C72') + C(162, 44, 6.500, '#D8C36A') + C(163, 44, 4, '#12191A') + C(164.400, 42.600, 1.2, '#FFF') + L('M190 53Q172 62 156 61', '#2C3F33', 2.4) + '</svg>'

def shiner(k):
    return f'<svg class="fsh5" viewBox="-24 0 124 44"><g class="tl5">' + P('M8 22L-20 6Q-12 22 -20 38Z', '#A9C2CB') + '</g>' + P('M40 9L50 0L58 9ZM44 34L52 43L58 33Z', '#93AEB9') + P('M96 22Q80 6 50 7Q22 8 2 21Q22 36 50 36Q80 36 96 22Z', '#D7E5EA') + P('M94 19Q78 6 50 7Q22 8 2 21Q40 12 94 19Z', '#6E8E9C') + L('M8 22H72', '#FFFFFF', 2) + L('M76 13Q70 22 76 32', '#8CA7B2', 1.500) + C(83, 19, 3.6, '#F4F1DA') + C(83.600, 19, 2.2, '#12191A') + '</svg>'

# ── the rest of the lake. Everything faces right; the tail beats about x = 14.
def _fish(name, k, w, vb, body, stops, tail, behind='', skin='', over='', ty=60):
    grad = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<svg class="fsh5" data-k="{name}" data-w="{w}" viewBox="{vb}"><defs><linearGradient id="{name}{k}" x1="0" y1="0" x2="0" y2="1">{grad}</linearGradient><clipPath id="{name}c{k}"><path d="{body}"/></clipPath></defs>'
            f'<g class="tl5" style="transform-origin:16px {ty}px">{tail}</g>{behind}{P(body, f"url(#{name}{k})")}<g clip-path="url(#{name}c{k})">{skin}</g>{over}</svg>')

def _eye(x, y, r, ring='#D8C36A', ink='#12191A'):
    return C(x, y, r, ring) + C(x + r * .12, y, round(r * .62, 1), ink) + C(round(x + r * .34, 1), round(y - r * .24, 1), round(r * .2, 1), '#FFF')

def _rays(pts, col, w=1.4): return L(''.join(f'M{a} {b}L{c} {d}' for a, b, c, d in pts), col, w)

def _scales(x0, x1, y0, y1, d, col, w=1.1, op=.5):
    return L(''.join(f'M{x + (d / 2 if r % 2 else 0):.1f} {y0 + r * d * .72:.1f}q{d * .62:.1f} {d * .5:.1f} 0 {d:.1f}' for r in range(int((y1 - y0) / (d * .72)) + 1) for x in range(int(x0), int(x1), int(d))), col, w, f'opacity="{op}"')

SUNFISH = 'M150 66Q142 44 120 30Q98 17 74 18Q34 22 12 58Q8 65 12 72Q36 112 80 114Q132 110 150 66Z'
def bluegill(k):
    bars = ''.join(P(f'M{x} 10Q{x - 9} 60 {x + 2} 104Q{x + 9} 60 {x + 9} 10Z', '#1E3A44', 'opacity=".34"') for x in (30, 48, 66, 84, 102))
    return _fish('bluegill', k, 185, '-34 -2 190 130', SUNFISH, ((0, '#2F5560'), (.42, '#6E9B94'), (.68, '#D7A23F'), (1, '#E8772E')),
        P('M20 62Q-4 50 -28 34Q-20 64 -28 98Q-4 82 20 68Z', '#4F7A80') + _rays([(8, 60, -20, 44), (8, 65, -21, 65), (8, 70, -20, 88)], '#2F5560'),
        P('M40 34Q44 8 60 10L70 4L82 7L94 6L104 12L112 30Z', '#3E6670') + _rays([(56, 28, 60, 11), (68, 24, 70, 6), (80, 22, 82, 8), (92, 22, 94, 8)], '#24424B') + P('M44 100Q46 126 66 122Q82 116 84 106Z', '#4F7A80') + _rays([(52, 104, 56, 120), (62, 106, 67, 119), (72, 108, 76, 116)], '#2F5560'),
        bars + _scales(20, 116, 26, 108, 9, '#1E3A44', 1, .28),
        L('M112 32Q100 62 114 96', '#24424B', 2) + E(110, 60, 7, 8.500, '#0E1A24') + L('M120 78Q134 82 146 72M118 86Q130 90 140 82', '#57C3DC', 2, 'opacity=".85"') + P('M98 72Q74 68 62 86Q82 94 100 82Z', '#A9B98A', 'opacity=".9"') + _eye(130, 54, 7.500, '#8E3B22') + L('M150 67Q143 72 138 70', '#24424B', 2.2), 65)

def pumpkinseed(k):
    q = random.Random(21); dots = ''.join(E(f'{q.uniform(16, 112):.0f}', f'{q.uniform(26, 108):.0f}', f'{q.uniform(2.4, 4.6):.1f}', f'{q.uniform(2, 3.6):.1f}', q.choice(['#E8742B', '#C95A24', '#3FA7B4'])) for _ in range(74))
    return _fish('pumpkin', k, 160, '-34 -2 190 130', SUNFISH, ((0, '#5C6B2E'), (.4, '#A9A544'), (.7, '#F0B43A'), (1, '#F28A2C')),
        P('M20 62Q-4 50 -28 34Q-20 64 -28 98Q-4 82 20 68Z', '#A9A04A') + _rays([(8, 60, -20, 44), (8, 65, -21, 65), (8, 70, -20, 88)], '#5C6B2E'),
        P('M40 34Q44 8 60 10L70 4L82 7L94 6L104 12L112 30Z', '#7E8A3C') + _rays([(56, 28, 60, 11), (68, 24, 70, 6), (80, 22, 82, 8), (92, 22, 94, 8)], '#4A5626') + P('M44 100Q46 126 66 122Q82 116 84 106Z', '#D99A38'),
        dots, L('M112 32Q100 62 114 96', '#5C5A22', 2) + E(108, 60, 7, 8, '#10191E') + E(103.500, 62, 2.8, 5.500, '#E23B25') + L('M116 74Q132 74 146 64M114 82Q130 84 144 76M116 91Q126 94 136 88', '#2FA5C0', 2.6) + P('M96 72Q72 68 60 86Q80 94 98 82Z', '#F3D27C', 'opacity=".9"') + _eye(130, 52, 7.500, '#C9452B') + L('M150 67Q143 72 138 70', '#5C5A22', 2.2), 65)

def perch(k):
    body = 'M194 58Q176 34 146 24Q112 14 78 26Q40 38 10 52Q5 57 10 62Q44 80 84 90Q150 96 194 58Z'
    bars = ''.join(P(f'M{x - 8} 8L{x + 9} 8Q{x + 5} 50 {x} {h}Q{x - 5} 50 {x - 8} 8Z', '#33421F', 'opacity=".82"') for x, h in ((34, 66), (56, 74), (79, 80), (102, 84), (125, 82), (146, 74)))
    return _fish('perch', k, 205, '-34 0 234 116', body, ((0, '#6F7A2C'), (.35, '#D9B438'), (.72, '#F2D56A'), (1, '#FBF3D6')),
        P('M18 53Q-6 42 -30 26Q-20 56 -30 88Q-6 72 18 61Z', '#C9A23A') + _rays([(8, 54, -22, 37), (8, 57, -23, 57), (8, 60, -22, 78)], '#7A6A22'),
        P('M88 24Q92 4 104 6L116 2L128 6L140 8L150 24Z', '#8F9440') + _rays([(100, 20, 104, 7), (112, 18, 116, 4), (124, 18, 128, 7), (136, 20, 139, 10)], '#4C5522') + P('M44 38Q46 20 60 17L76 24L78 30Z', '#A49C42') + P('M54 80Q58 106 76 102L80 88Z', '#EE7B25') + P('M114 90Q112 112 128 110Q138 104 138 88Z', '#EE7B25') + _rays([(120, 92, 121, 107), (128, 92, 129, 105)], '#B9541A'),
        bars, L('M152 28Q140 56 154 86', '#5E5A20', 2) + P('M140 62Q118 60 108 74Q126 82 142 72Z', '#F3C65E') + _eye(170, 48, 7) + L('M194 59Q182 66 170 65', '#5E5A20', 2.2), 57)

def trout(k):
    body = 'M206 56Q186 34 142 30Q80 28 12 48Q6 54 12 60Q70 86 136 84Q188 80 206 56Z'; q = random.Random(12)
    spots = ''.join(C(f'{q.uniform(14, 190):.0f}', f'{28 + abs(q.gauss(0, 15)):.0f}', f'{q.uniform(1.2, 2.4):.1f}', '#26352F') for _ in range(130))
    return _fish('trout', k, 235, '-38 4 250 104', body, ((0, '#4B6E5A'), (.38, '#A9BFA4'), (.6, '#DCE2D6'), (1, '#F6F3EA')),
        P('M20 49Q-8 38 -34 20Q-22 54 -34 88Q-8 72 20 60Z', '#7E9A84') + _rays([(8, 50, -26, 32), (8, 54, -26, 54), (8, 58, -26, 78)], '#4B6E5A') + ''.join(C(x, y, 1.6, '#26352F') for x, y in ((-10, 44), (-20, 38), (-18, 50), (-8, 62), (-22, 72), (-16, 64))),
        P('M96 32Q98 12 112 10L128 16L134 32Z', '#7E9A84') + _rays([(106, 28, 110, 13), (116, 28, 120, 15)], '#4B6E5A') + P('M42 40Q38 26 48 25Q54 30 52 38Z', '#7E9A84') + P('M50 74Q48 94 62 94L72 80Z', '#D98E7C') + P('M104 82Q102 100 118 98L124 82Z', '#D98E7C'),
        P('M6 50Q90 40 210 48V64Q100 68 6 60Z', '#E0607A', 'opacity=".62"') + spots, L('M168 36Q156 58 168 78', '#5E6E5E', 2) + P('M158 64Q138 64 130 78Q148 82 160 74Z', '#D9A493') + _eye(184, 50, 6.4, '#E4D9A0') + L('M206 57Q194 65 180 64', '#3E4F45', 2.2), 54)

def darter(k):
    body = 'M130 34Q118 18 92 16Q52 16 10 30Q6 34 10 38Q54 52 92 52Q120 50 130 34Z'
    bars = ''.join(P(f'M{x} 10L{x + 9} 10L{x + 4} 58L{x - 6} 58Z', c) for x, c in ((18, '#1F6FA8'), (32, '#E0662B'), (45, '#1F6FA8'), (59, '#E0662B'), (72, '#1F6FA8'), (86, '#C9A24A')))
    return _fish('darter', k, 120, '-22 -8 158 74', body, ((0, '#6E6A3A'), (.5, '#B9A35A'), (1, '#F0A04A')),
        P('M16 30Q0 26 -14 18Q-10 34 -14 50Q0 42 16 38Z', '#2F86B8') + L('M-6 26Q-3 34 -6 43', '#E0662B', 3),
        P('M62 18Q64 -4 78 -4Q94 -2 98 16Z', '#E0662B') + P('M66 6Q80 -2 94 6L92 0Q80 -8 68 0Z', '#1F6FA8') + P('M28 26Q30 6 44 6Q56 8 56 20Z', '#2F86B8') + P('M44 48Q46 62 58 60L62 50Z', '#2F86B8') + P('M88 50Q84 64 100 64Q104 58 102 50Z', '#E0662B'),
        bars, P('M104 20Q96 34 106 50Q122 46 130 34Q122 22 104 20Z', '#8E8A48') + P('M102 42Q88 38 78 52Q92 58 104 50Z', '#F0B25E') + _eye(118, 28, 5.4) + L('M130 35Q124 41 116 40', '#4A4522', 2), 34)

def walleye(k):
    body = 'M240 60Q222 38 176 32Q100 30 12 50Q6 56 12 62Q90 88 168 88Q222 84 240 60Z'
    back = ''.join(P(f'M{x} 24h26l-7 {h}q-7 6 -12 0Z', '#45431F', 'opacity=".55"') for x, h in ((26, 24), (62, 28), (98, 28), (134, 26), (168, 20)))
    return _fish('walleye', k, 270, '-38 -2 286 118', body, ((0, '#5B5727'), (.4, '#B79A3E'), (.7, '#E4D08A'), (1, '#FBF8EA')),
        P('M20 51Q-8 40 -34 20Q-22 56 -34 92Q-8 76 20 62Z', '#A08A3C') + P('M-34 92Q-28 80 -26 72L-12 80Z', '#FFF') + _rays([(8, 52, -26, 32), (8, 56, -26, 56), (8, 60, -20, 74)], '#5B5727'),
        P('M104 32L110 6L120 10L130 4L141 9L152 8L162 14L170 32Z', '#8C7B34') + _rays([(112, 30, 111, 8), (122, 30, 121, 11), (132, 30, 131, 6), (142, 30, 142, 11), (152, 30, 152, 10), (161, 30, 161, 15)], '#4A4720', 1.7) + P('M48 42Q52 18 68 16L86 24L92 36Z', '#9C8A3E') + P('M62 76Q62 98 78 98L90 84Z', '#CDB765') + P('M150 86Q148 108 166 106L174 88Z', '#CDB765'),
        back + _scales(16, 180, 34, 84, 8, '#5B5727', .9, .3), L('M192 38Q178 60 192 84', '#5B5727', 2) + P('M182 66Q158 64 148 80Q168 86 184 76Z', '#DCC677') + C(212, 50, 10, '#EDF3EC') + C(212, 50, 7.4, '#B9D3D0') + C(213, 50, 3.4, '#23302F') + C(215, 46, 2.4, '#FFF') + L('M240 61Q222 72 204 68', '#4A4720', 2.4) + P('M232 66l-2 5l-3 -4ZM222 69l-2 5l-3 -5Z', '#FFF'), 56)

def carp(k):
    body = 'M206 72Q196 44 152 28Q96 16 48 38Q24 50 10 64Q6 70 10 76Q48 112 108 116Q180 114 206 72Z'
    return _fish('carp', k, 280, '-42 -2 264 132', body, ((0, '#6B4A1E'), (.4, '#B98434'), (.75, '#E0B860'), (1, '#F3DFA6')),
        P('M20 62Q-8 44 -36 26Q-20 56 -20 70Q-20 86 -36 114Q-8 96 20 78Z', '#C2662A') + _rays([(8, 64, -28, 38), (8, 70, -18, 70), (8, 76, -28, 102)], '#7E3F1A'),
        P('M62 34Q86 10 108 4Q118 4 128 12Q144 16 156 30Z', '#8E6328') + _rays([(82, 28, 92, 14), (96, 24, 104, 8), (110, 24, 116, 8), (124, 26, 128, 14), (138, 28, 140, 18)], '#5A3C16') + P('M50 102Q50 128 68 126L78 112Z', '#C2662A') + P('M112 114Q110 134 128 128L134 114Z', '#C2662A'),
        _scales(8, 156, 22, 116, 14, '#5E3E14', 1.5, .55), P('M156 28Q142 66 160 108Q194 100 206 72Q194 42 156 28Z', '#A87430') + L('M158 32Q144 66 162 106', '#5E3E14', 2.2) + P('M146 82Q120 80 108 98Q130 108 150 96Z', '#D08A3E') + _eye(182, 58, 6.4, '#E6C46A') + L('M206 74Q200 82 190 80', '#5E3E14', 2.6) + L('M202 78Q206 90 200 98M196 81Q196 90 190 95', '#8E6328', 2.4), 70)

def musky(k):
    body = 'M300 54Q276 50 256 40Q232 32 200 34Q110 34 14 50Q8 56 14 62Q110 84 200 80Q240 80 262 68Q282 64 300 60Z'
    bars = ''.join(P(f'M{x} 26q-6 30 {3 + i % 3} {44 + i % 2 * 8}q5 -24 5 -{44 + i % 2 * 8}Z', '#2F4430', 'opacity=".62"') for i, x in enumerate(range(24, 226, 13)))
    return _fish('musky', k, 350, '-38 2 344 112', body, ((0, '#56704A'), (.4, '#9DB077'), (.72, '#D9DEBB'), (1, '#F5F2E2')),
        P('M22 50Q-6 38 -34 18Q-18 56 -34 94Q-6 78 22 62Z', '#A5633A') + _rays([(8, 52, -26, 32), (8, 56, -20, 56), (8, 60, -26, 80)], '#6A3A20') + ''.join(C(x, y, 2, '#4A2A18') for x, y in ((-8, 44), (-18, 40), (-14, 66), (-22, 76))),
        P('M40 46Q42 18 58 14Q76 16 88 40Z', '#A5633A') + _rays([(52, 40, 56, 18), (62, 38, 66, 18), (72, 38, 76, 24)], '#6A3A20') + P('M46 68Q48 96 64 96Q76 92 84 76Z', '#A5633A') + P('M132 78Q132 98 146 98L154 80Z', '#B8764A'),
        bars, L('M226 36Q214 58 226 78', '#4A5E3E', 2) + P('M218 64Q194 62 184 76Q204 84 220 74Z', '#B8764A') + _eye(248, 46, 6.4, '#E8CF5A') + L('M300 57Q272 62 246 61', '#33452E', 2.4) + P('M288 59l-2 5l-3 -4ZM278 60l-2 6l-3 -5ZM268 61l-2 5l-3 -5Z', '#FFF'), 56)

def gar(k):
    body = 'M360 37Q310 33 276 28Q200 22 120 26Q60 28 12 36Q8 41 12 46Q60 56 130 58Q220 60 276 50Q310 43 360 40Z'; q = random.Random(3)
    spots = ''.join(E(f'{q.uniform(16, 270):.0f}', f'{q.uniform(27, 46):.0f}', f'{q.uniform(2, 4):.1f}', f'{q.uniform(1.6, 2.8):.1f}', '#2E3421') for _ in range(70))
    return _fish('gar', k, 390, '-32 0 396 82', body, ((0, '#59603A'), (.5, '#A3A06A'), (1, '#EFEBD2')),
        P('M20 35Q-2 18 -18 20Q-30 30 -28 46Q-18 62 -2 60Q10 56 20 47Z', '#8E8350') + ''.join(C(x, y, 2.6, '#2E3421') for x, y in ((-6, 30), (-16, 34), (-8, 44), (-18, 48), (2, 52))),
        P('M42 34Q42 8 58 8Q76 12 84 30Z', '#8E8350') + P('M46 50Q46 74 62 74Q78 70 86 54Z', '#8E8350') + ''.join(C(x, y, 2.4, '#2E3421') for x, y in ((56, 18), (64, 24), (52, 28), (58, 62), (68, 60))) + P('M168 56Q168 74 182 72L190 56Z', '#8E8350'),
        spots + L(''.join(f'M{x} 22l12 18l-12 22' for x in range(10, 268, 9)), '#2E3421', .8, 'opacity=".32"'), L('M270 30Q262 40 270 52', '#3E4428', 1.8) + P('M262 42Q240 40 232 50Q250 58 264 50Z', '#A89A5C') + _eye(287, 35, 5, '#E3D27A') + L('M360 38.500Q316 40 288 43', '#2E3421', 1.6) + P('M350 39l-2 3l-2 -3ZM340 39l-2 4l-2 -4ZM330 40l-2 3l-2 -3ZM320 40l-2 4l-2 -4Z', '#FFF'), 41)

def catfish(k):
    body = 'M246 62Q240 42 206 34Q160 26 112 32Q56 40 12 52Q6 57 12 63Q70 88 150 94Q226 98 246 62Z'; q = random.Random(17)
    spots = ''.join(C(f'{q.uniform(30, 180):.0f}', f'{q.uniform(38, 74):.0f}', f'{q.uniform(1.4, 2.6):.1f}', '#1D2A33') for _ in range(26))
    return _fish('catfish', k, 330, '-46 0 324 142', body, ((0, '#3F505C'), (.45, '#7F93A0'), (.75, '#CBD3D3'), (1, '#F1EFE6')),
        P('M22 52Q-10 36 -40 12Q-26 40 -14 57Q-26 78 -40 106Q-10 84 22 64Z', '#5C7080') + _rays([(8, 53, -30, 24), (8, 62, -30, 94)], '#3F505C'),
        P('M150 32Q148 6 164 4Q178 14 182 32Z', '#5C7080') + _rays([(158, 30, 160, 8), (168, 30, 170, 14)], '#3F505C') + P('M54 42Q48 24 62 24Q70 30 68 40Z', '#5C7080') + P('M50 74Q54 104 92 102Q104 98 106 86Z', '#6E8290') + _rays([(62, 80, 68, 98), (74, 84, 80, 99), (86, 86, 92, 98)], '#3F505C'),
        spots, L('M190 40Q178 64 192 92', '#3F505C', 2) + P('M184 76Q160 80 150 98Q174 102 190 90Z', '#5C7080') + _eye(220, 50, 5.4, '#D9D3A2') + L('M246 66Q232 78 212 76', '#2C3942', 2.6)
        + L('M240 66Q262 92 226 124M234 72Q238 98 206 112M226 78Q222 100 196 104', '#2C3942', 2.6) + L('M242 56Q264 48 274 62M236 48Q246 32 260 34', '#2C3942', 2.2), 57)

def paddlefish(k):
    body = 'M360 44Q330 36 296 40Q262 42 240 40Q180 24 110 34Q56 42 12 52Q6 57 12 62Q64 82 140 86Q190 90 222 78Q250 66 262 54Q300 52 330 54Q356 54 360 44Z'
    return _fish('paddle', k, 400, '-46 4 412 108', body, ((0, '#4C5E6B'), (.45, '#8A9CA6'), (.8, '#CDD3D2'), (1, '#E9E6DC')),
        P('M22 52Q-10 34 -40 12Q-24 42 -14 57Q-22 74 -30 94Q-6 80 22 64Z', '#6A7E8B') + _rays([(8, 53, -30, 24), (8, 62, -22, 84)], '#43545F'),
        P('M58 44Q58 18 74 16Q88 24 96 38Z', '#6A7E8B') + P('M62 74Q62 98 78 98Q90 92 96 82Z', '#6A7E8B') + P('M120 84Q118 104 134 104L144 86Z', '#6A7E8B'),
        ''.join(C(300 + i * 13 % 56, 42 + i * 7 % 10, 1.1, '#43545F') for i in range(16)), P('M186 44Q168 66 150 82Q176 90 206 82Q214 62 212 46Z', '#7B8E99', 'opacity=".75"') + L('M212 44Q206 66 172 80', '#43545F', 2) + P('M256 56Q244 84 212 88Q222 72 226 62Z', '#33414B') + L('M258 55Q246 86 210 89', '#8A9CA6', 5) + L('M222 66Q228 74 226 82M232 62Q238 68 236 77', '#C9CFCB', 1.8) + _eye(248, 48, 3.8, '#D9D3A2') + P('M176 78Q160 82 154 98Q172 100 182 88Z', '#6A7E8B'), 57)

def doctor(k):
    # a fat blue one in a white coat and a tie: a fish on duty
    body = 'M170 74Q166 36 128 22Q84 10 46 34Q22 50 12 68Q8 74 12 80Q34 118 86 126Q146 128 164 100Q170 88 170 74Z'
    return _fish('doctor', k, 230, '-40 0 222 142', body, ((0, '#3E8FC4'), (.5, '#6CC3DE'), (1, '#BDE8EC')),
        P('M20 66Q-8 46 -30 36Q-38 56 -22 74Q-38 94 -28 114Q-6 102 20 84Z', '#3E8FC4') + _rays([(8, 70, -22, 50), (8, 78, -20, 100)], '#2A6C9C', 2),
        P('M58 30Q62 6 78 10Q88 0 98 10Q110 6 116 22Z', '#3E8FC4'),
        P('M-4 58Q50 64 108 46Q122 78 116 134L-4 134Z', '#FBFAF4') + L('M20 66Q60 72 106 56', '#D8D9D2', 2) + P('M108 44L124 52L112 82L98 60Z', '#FFFFFF') + L('M108 46L99 61L112 83', '#C9CCC6', 2) + L('M112 84Q112 108 106 130', '#C9CCC6', 2) + C(104, 98, 2.6, '#9AA3A6') + C(101, 112, 2.6, '#9AA3A6') + R(52, 82, 26, 20, '#FBFAF4', 2, 'stroke="#C9CCC6" stroke-width="2"') + L('M58 76V90', '#D2452F', 3) + L('M65 76V90', '#2C5FB0', 3),
        P('M116 66L126 62L130 70L124 78L128 104L120 114L114 102L118 78Z', '#B23A32') + P('M92 88Q66 88 58 106Q78 116 96 104Z', '#FBFAF4', 'stroke="#C9CCC6" stroke-width="2"') + P('M64 98Q50 100 46 112Q58 118 70 108Z', '#5DB4D6')
        + C(142, 52, 11, '#FFF') + C(145, 54, 5, '#12191A') + C(146.500, 52, 1.6, '#FFF') + C(162, 54, 8, '#FFF') + C(164, 56, 4, '#12191A') + P('M126 40Q138 30 156 42L154 50Q140 42 128 48Z', '#2F74B8') + P('M153 43Q163 38 171 48L169 54Q162 48 154 50Z', '#2F74B8') + L('M170 82Q158 92 144 86', '#D56A8C', 5), 74)

def school(k):
    one = shiner(k); body = one[one.index('>') + 1:-6]
    return f'<svg class="fsh5" data-k="school" data-w="250" viewBox="-26 0 262 128">' + ''.join(G(f'translate({x} {y}) scale({s})', body) for x, y, s in ((96, 0, .8), (4, 14, .74), (142, 36, .9), (48, 48, .86), (132, 80, .72), (22, 90, .78))) + '</svg>'

def shoal(k):
    """Everybody, from the surface down; the last five keep to the bottom."""
    old = lambda name, w, s: s.replace('class="fsh5"', f'class="fsh5" data-k="{name}" data-w="{w}"', 1)
    return ''.join([school(k), old('bass', 260, bass(k)), bluegill(k), old('crappie', 190, crappie(k)), perch(k), trout(k), pumpkinseed(k), walleye(k), darter(k), musky(k), carp(k), gar(k), paddlefish(k), catfish(k), doctor(k)])

def truck(i='t5'):
    star = lambda x, y, s, f: P(f'M{x} {y - s}l{s * .29:.1f} {s * .68:.1f}l{s * .72:.1f} {s * .08:.1f}l{-s * .55:.1f} {s * .5:.1f}l{s * .17:.1f} {s * .72:.1f}l{-s * .63:.1f} {-s * .38:.1f}l{-s * .63:.1f} {s * .38:.1f}l{s * .17:.1f} {-s * .72:.1f}l{-s * .55:.1f} {-s * .5:.1f}l{s * .72:.1f} {-s * .08:.1f}Z', f)
    wheel = lambda x: C(x, 108, 15, '#1B1D21') + C(x, 108, 9, '#C9CFD4') + C(x, 108, 3.4, '#5C6369') + L(f'M{x - 7} 108h14M{x} 101v14M{x - 5} 103l10 10M{x + 5} 103l-10 10', '#8B9399', 1.2)
    return f'<defs><linearGradient id="{i}"><stop offset="0" stop-color="#E977B8"/><stop offset=".45" stop-color="#F7C9E2"/><stop offset="1" stop-color="#FDF6FA"/></linearGradient></defs>' + R(8, 92, 460, 9, '#23262B') + P('M4 98V28Q4 18 14 16L62 10V98Z', '#2A3FA0') + P('M4 98V80H62V98Z', '#1F2F80') + P('M10 52V32Q11 26 18 25L40 22V52Z', '#BBD3E0') + L('M46 18V94M46 60H36', '#1A286C', 2) + R(0, 84, 12, 7, '#F6E9B4', 2) + R(70, 4, 398, 88, f'url(#{i})', 2) + L('M70 4H468V92H70Z', '#C25C97', 2) + star(94, 24, 9, '#FFF') + star(114, 46, 6, '#FFF') + star(92, 70, 12, '#FBE3EF') + star(442, 28, 8, '#F2A9CF') + star(428, 54, 6, '#F2A9CF') + star(448, 74, 10, '#F2A9CF') + '<text class="pr5" x="262" y="74" text-anchor="middle" font-size="62" fill="#D6338A" stroke="#7E1F55" stroke-width="1.4">Princess</text>' + P('M322 26L316 8L327 15L334 4L341 15L352 8L346 26Z', '#D6338A') + L('M322 30H346', '#D6338A', 3) + ''.join(map(wheel, (40, 104, 348, 386, 424)))

def lake():
    q = random.Random(21)
    wisp = '<g mask="url(#l5m)"><rect x="-10" y="0" width="1620" height="440" filter="url(#l5c)"/></g>'
    def wood(env, tones, n, lo, hi):
        """A far shore: crowns one behind another, light on top, dark at the waterline."""
        pts = []
        while len(pts) < n:
            x = q.uniform(-20, 1620); h = env(x)
            if h > 3: pts.append((x, 430 - h * q.uniform(.1, 1), q.uniform(lo, hi) * min(1, h / 26)))
        pts.sort(key=lambda t: t[1])
        top = {}; body = 'M-20 431' + ''.join(f'L{x} {431 - max(0, env(x)) * .8:.0f}' for x in range(-20, 1640, 14)) + 'V431Z'
        return P(body, tones[1]) + ''.join(E(f'{x:.0f}', f'{y:.0f}', f'{r_:.1f}', f'{r_ * .72:.1f}', tones[0] if (431 - y) > env(x) * .72 else tones[1] if (431 - y) > env(x) * .34 else tones[2]) for x, y, r_ in pts)
    hill = lambda a, b_, k: (lambda x: a + b_ * math.sin(x / 190 + k) + b_ * .5 * math.sin(x / 61 + k * 2) + 5 * math.sin(x / 17 + k))
    near = lambda x: 0 if x < 540 else min(1, (x - 540) / 260) * (44 + 15 * math.sin(x / 150) + 7 * math.sin(x / 43) + 4 * math.sin(x / 15))
    far = wood(hill(26, 6, 1), ['#7C9A7A', '#6A8A6C', '#5B7B62'], 620, 5, 10); mid = wood(near, ['#6A8F52', '#4B7347', '#365A3C'], 760, 6, 13)
    glint = ''.join(L(f'M{x} {y}h{w}', c, h, f'opacity="{o:.2f}"') for x, y, w, h, c, o in ((q.randint(-60, 1560), y, q.randint(50, 330), 1.4 + (y - 430) / 90, q.choice(['#EAF3F6', '#6D93AC', '#EAF3F6', '#4D7690']), q.uniform(.25, .75)) for y in (430 + int((i / 90) ** 1.7 * 330) for i in range(90))))
    reed = lambda x, y, h, b, f: P(f'M{x - 5} {y}Q{x - 3 + b * .2:.0f} {y - h * .6:.0f} {x + b} {y - h}Q{x + 5 + b * .3:.0f} {y - h * .5:.0f} {x + 5} {y}Z', f)
    clump = lambda x0, x1, n, y, s: ''.join(reed(q.randint(x0, x1), y + q.randint(0, 26), q.randint(90, 230) * s, q.randint(-50, 60), q.choice(['#4E7F3A', '#6BA048', '#3B6630', '#86B558'])) for _ in range(n))
    log = P('M-40 742Q180 700 420 738Q560 756 640 742L664 760Q560 792 400 780Q180 756 -40 806Z', '#8C7A66') + L('M-20 760Q180 722 420 756Q540 772 630 758M-20 784Q160 746 380 768', '#6B5B4A', 3) + L('M60 738Q200 716 330 732', '#B4A28C', 3) + E(652, 751, 12, 12, '#B4A28C') + E(652, 751, 6, 6, '#6B5B4A')
    # sitting on the log with your back half turned: black hair, sage hoodie, blue trousers
    me = G('translate(330 744)', P('M-34 -6Q-42 -92 -4 -104Q40 -106 46 -60L50 -4Z', '#A9BF94') + P('M-34 -10Q-20 10 30 4L96 0Q112 6 104 20L98 58H78L80 26L16 34Q-34 30 -34 -10Z', '#7F95BE') + P('M76 54H104Q122 58 122 68H76Z', '#F2EFE8') + P('M-6 -96Q-26 -106 -22 -132Q-18 -160 8 -160Q34 -158 32 -128Q32 -106 20 -98Z', '#E9C2A2') + P('M22 -140Q18 -112 10 -98Q8 -66 -8 -48Q-38 -50 -34 -92Q-32 -166 6 -168Q36 -168 34 -138Q30 -146 22 -140Z', '#1C191C') + P('M4 -84Q28 -80 40 -58L84 -44L80 -30L30 -40Q4 -56 4 -84Z', '#93AB7E') + C(86, -37, 8, '#E9C2A2'))
    rod = '<g class="rod5">' + L('M392 716Q580 560 800 470', '#23272C', 5) + L('M392 716L440 662', '#8A5A32', 9) + C(446, 660, 9, '#4C5358') + C(446, 660, 4, '#C9CFD4') + '</g>'
    tub = G('translate(120 706)', P('M-70 -34H70L58 40H-58Z', '#2E9BD6') + P('M-78 -44H78V-30H-78Z', '#56B8EA') + P('M-66 -44H66L60 -34H-60Z', '#1D6F86') + '<g class="flp5">' + P('M-20 -40Q-10 -66 18 -58L34 -72L32 -44Z', '#C9D3BC') + C(-10, -47, 2.4, '#12191A') + '</g>' + L('M-62 4H62', '#2587BC', 3))
    return f'<svg class="lake5" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="l5s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E9CCB"/><stop offset="1" stop-color="#DCE9F0"/></linearGradient><linearGradient id="l5w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C6DAE4"/><stop offset=".4" stop-color="#86ABC2"/><stop offset="1" stop-color="#2F7185"/></linearGradient><filter id="l5c" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0016 .011" numOctaves="5" seed="14"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  3.4 0 0 0 -1.55"/></filter><linearGradient id="l5f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF"/><stop offset=".7" stop-color="#FFF" stop-opacity=".8"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></linearGradient><mask id="l5m"><rect width="1620" height="440" x="-10" fill="url(#l5f)"/></mask></defs>{R(0, 0, 1600, 440, "url(#l5s)")}{wisp}{far}{mid}{R(0, 424, 1600, 476, "url(#l5w)")}<g transform="matrix(1 0 0 -.8 0 774)" opacity=".36">{far}{mid}</g>{glint}{clump(-10, 190, 34, 800, 1.1)}<g class="fore5">{P("M-40 770Q200 740 520 778Q650 800 700 900H-40Z", "#5C6B4A")}{P("M-40 806Q220 780 470 816Q560 836 590 900H-40Z", "#46543B")}{tub}{log}{me}{rod}{clump(-10, 90, 22, 900, .9)}{clump(520, 640, 20, 880, .62)}</g>{clump(1330, 1610, 60, 900, 1.15)}</svg>'

def bed():
    q = random.Random(30)
    rocks = ''.join(E(x, y, r_, f'{r_ * .55:.0f}', f) + E(f'{x - r_ * .2:.0f}', f'{y - r_ * .2:.0f}', f'{r_ * .6:.0f}', f'{r_ * .24:.0f}', '#FFFFFF', 'opacity=".09"') for x, y, r_, f in sorted(((q.randint(-10, 1610), q.randint(250, 400), q.randint(9, 46), q.choice(['#3C5A5C', '#4E6C66', '#62776A', '#2F4A50', '#74826E'])) for _ in range(190)), key=lambda t: t[1]))
    weed = ''.join(f'<g class="wd5" style="--w:-{q.uniform(0, 5):.1f}s">' + P(f'M{x} {y}Q{x - 22} {y - h * .4:.0f} {x + 6} {y - h * .7:.0f}T{x + 4} {y - h}Q{x + 26} {y - h * .6:.0f} {x + 10} {y - h * .35:.0f}T{x + 12} {y}Z', f) + '</g>' for x, y, h, f in ((q.choice([q.randint(0, 420), q.randint(1180, 1590)]), q.randint(270, 390), q.randint(90, 230), q.choice(['#2E6B52', '#3F8060', '#235748'])) for _ in range(26)))
    # the air hose from the tub, still blowing
    hose = L('M1040 330Q1100 260 1180 300Q1250 345 1170 362Q1080 366 1110 306Q1150 262 1230 300Q1300 340 1400 330Q1520 316 1640 350', '#CFE6E4', 9, 'opacity=".55"') + L('M1040 327Q1100 257 1180 297Q1250 342 1170 359', '#FFFFFF', 2, 'opacity=".7"')
    air = ''.join(f'<circle class="air5" style="--w:-{i * .53:.2f}s;--x:{q.randint(-26, 26)}px" cx="1038" cy="326" r="{q.randint(3, 9)}"/>' for i in range(12))
    return f'<svg class="flr5" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{P("M-10 270Q300 226 640 258T1200 246T1610 262V410H-10Z", "#2A454B")}{weed}{rocks}{hose}{air}</svg>'

def hook():
    return '<svg viewBox="-20 0 60 74">' + C(0, 8, 6, '#C9CFD4') + C(0, 8, 2.6, '#17414C') + L('M0 13V48Q0 66 16 66Q32 64 31 46L25 53', '#DDE3E6', 4.500) + '</svg>'

def cover():
    inner = lambda t, svg: G(t, svg[svg.index('>') + 1:-6])
    fish = inner('translate(30 142) scale(.5)', bluegill('c')) + inner('translate(276 150) scale(-.46 .46)', perch('c')) + inner('translate(24 214) scale(.52)', crappie('c')) + inner('translate(182 204) scale(.46)', bass('c')) + inner('translate(286 262) scale(-.3 .3)', catfish('c')) + inner('translate(18 284) scale(.34)', gar('c'))
    return f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="c5w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E8C98"/><stop offset="1" stop-color="#0C3242"/></linearGradient></defs>{R(0, 0, 300, 400, "url(#c5w)")}{L("M150 0V262", "#E8F1F2", 1.500)}{fish}{G("translate(44 318) rotate(-4) scale(.46)", truck("t5c"))}{G("translate(150 262) scale(.78)", L("M0 0V48Q0 62 14 62Q28 60 27 44L21 51", "#E3E8EA", 5))}</svg>'
