"""September and October 2022: the terrace in the country. Words come up from behind the hill; the year goes; one tree does not."""
import math, random
from datetime import datetime, timezone
from sep25 import P, L, R, C, E, G

# ─── what grows ───
def conifer(x, y, h, seed=3):
    """The evergreen: tier over tier of drooping boughs, each with its own fringe of needles."""
    q = random.Random(seed); s = P(f'M{x - h * .024:.0f} {y}L{x - 2} {y - h * .9:.0f}H{x + 2}L{x + h * .024:.0f} {y}Z', '#3A2C22'); n = 17
    for i in range(n):
        t = i / (n - 1); top = y - h * .12 - t * h * .84; w = h * (.022 + .27 * (1 - t) ** .86) * q.uniform(.86, 1.12); fall = h * (.03 + .075 * (1 - t)); m = 9 if t < .75 else 5
        for a in sorted((-82 + 164 * k / (m - 1) + q.uniform(-7, 7) for k in range(m)), key=lambda v: -abs(v)):
            th = math.radians(a); tx = x + w * math.sin(th) * q.uniform(.9, 1.08); ty = top + fall * (.75 + .75 * math.cos(th)) * q.uniform(.9, 1.12); half = max(3.5, w * .2) * (.5 + .6 * math.cos(th)); lit = -math.sin(th) * .5 + .5
            tone = q.choice(('#1F4A3A', '#265643') if lit < .4 else ('#2B6049', '#336C50') if lit < .75 else ('#3B7858', '#357052')); r = max(4, int(half / 1.7)); fringe = ''
            for k in range(r + 1):
                u = k / r; fx = tx + half * (1 - 2 * u); fy = ty - half * .5 * (2 * u - 1) ** 2; fringe += f'L{fx:.1f} {fy + q.uniform(3, 8) * h / 400:.1f}L{fx - half / r:.1f} {fy - 1:.1f}'
            s += P(f'M{x} {top - h * .025:.1f}Q{(x + tx) / 2 + half:.1f} {top + fall * .2:.1f} {tx + half:.1f} {ty - 2:.1f}{fringe}Q{(x + tx) / 2 - half:.1f} {top + fall * .2:.1f} {x} {top - h * .025:.1f}Z', tone, 'stroke="#10291F" stroke-width=".9" stroke-opacity=".55"') + L(f'M{x + (tx - x) * .3:.1f} {top + fall * .22:.1f}Q{(x + tx) / 2:.1f} {top + fall * .34:.1f} {tx:.1f} {ty - 1:.1f}', '#6FA682' if lit > .5 else '#3F7A5E', 1.1, 'opacity=".55"')
    return s

def bare(x, y, h, seed, tone='#4A3B31'):
    """A tree that loses its leaves. Returns the branches and where the leaves were."""
    q = random.Random(seed); lines, tips = [], []
    def grow(px, py, a, ln, w):
        ex, ey = px + math.cos(a) * ln, py + math.sin(a) * ln; bend = q.uniform(-.12, .12) * ln
        lines.append(L(f'M{px:.1f} {py:.1f}Q{(px + ex) / 2 + bend:.1f} {(py + ey) / 2:.1f} {ex:.1f} {ey:.1f}', tone, f'{w:.1f}'))
        if ln < h * .19: tips.append((ex, ey)); tips.append(((px + ex) / 2, (py + ey) / 2))
        if ln < h * .055: return
        for d in ((-.5, .06, .52) if ln > h * .16 else (-.44, .4)): grow(ex, ey, (a + d + q.uniform(-.14, .14)) * .93 - math.pi / 2 * .07, ln * q.uniform(.62, .76) * (1.12 if d == .06 else 1), max(w * .62, .8))
    grow(x, y, -math.pi / 2 + q.uniform(-.05, .05), h * .29, h * .042)
    return ''.join(lines), tips

TREES = ((178, 352, 150, 1), (402, 338, 112, 2), (1236, 344, 168, 5), (1470, 362, 210, 8), (742, 318, 74, 4), (1118, 322, 86, 6))
def leaves(tone, seed):
    """In eight handfuls, so that they can go a handful at a time."""
    q = random.Random(seed); hands = [''] * 8
    for x, y, h, sd in TREES:
        for tx, ty in bare(x, y, h, sd)[1]:
            for _ in range(1):
                r = h * q.uniform(.026, .046); hands[q.randrange(8)] += E(f'{tx + q.gauss(0, h * .035):.0f}', f'{ty + q.gauss(0, h * .032):.0f}', f'{r:.1f}', f'{r * .72:.1f}', q.choice(tone))
    return ''.join(f'<g class="h{i}">{g}</g>' for i, g in enumerate(hands))

HILL = 'M-200 372Q60 306 330 330T820 312T1290 330T1800 318V640H-200Z'
NEAR = 'M-200 452Q160 392 520 420T1160 404T1800 440V640H-200Z'
def grass(tones, seed):
    q = random.Random(seed); s = P(HILL, tones[0]) + ''.join(P(f'M{x} {y}Q{x + 150} {y - 14} {x + 330} {y + 4}T{x + 620} {y - 2}L{x + 610} {y + 13}Q{x + 300} {y + 8} {x} {y + 15}Z', tones[1], 'opacity=".5"') for x, y in ((-60, 366), (420, 350), (980, 356), (210, 392), (1240, 384)))
    corn = ''.join(L(f'M{x + q.uniform(-2, 2):.0f} {y:.0f}l{q.uniform(-2, 2):.0f} -{h:.0f}m0 {h * .45:.0f}l{q.choice((-6, 6))} -{h * .3:.0f}', q.choice(tones[2:4]), 1.8) for y, h in ((372, 22), (384, 26), (398, 31)) for x in range(1290, 1720, 7))
    s += corn + P(NEAR, tones[1]) + ''.join(L(f'M{x:.0f} {y:.0f}q{q.uniform(-3, 3):.0f} -{h * .6:.0f} {q.uniform(-7, 7):.0f} -{h:.0f}', q.choice(tones[2:]), q.choice((1.3, 1.8, 2.3)), f'opacity="{q.uniform(.4, .95):.2f}"') for x, y, h in sorted(((q.uniform(-100, 1700), q.uniform(436, 640), q.uniform(9, 26)) for _ in range(760)), key=lambda t: t[1]))
    return s

def farm():
    barn = G('translate(1352 268)', P('M0 74V30L16 8L52 -8L88 8L104 30V74Z', '#8A3328'), P('M52 -8L88 8L104 30L168 26L150 2L112 -14Z', '#4C4A50'), P('M104 30L168 26V70L104 74Z', '#6E271F'), P('M-4 32L14 6L52 -11L90 6L108 32', 'none', 'stroke="#D9CFC0" stroke-width="3.500"'), R(34, 38, 36, 36, '#E4D9C6'), R(37, 41, 30, 33, '#74291F'), L('M37 41L67 74M67 41L37 74', '#E4D9C6', 2.5), R(44, 12, 16, 13, '#F6C667', 1), L('M52 12V25M44 18H60', '#74291F', 1.6), ''.join(L(f'M{x} {34 - abs(52 - x) * .1:.0f}V74', '#6E271F', 1) for x in (8, 16, 24, 80, 88, 96)))
    silo = G('translate(1322 238)', R(0, 14, 26, 90, '#A7ABB0'), P('M0 14Q13 -8 26 14Z', '#D3D6D8'), ''.join(L(f'M0 {y}H26', '#7F858B', 1.4) for y in range(26, 104, 12)), R(18, 14, 8, 90, '#7F858B', 0, 'opacity=".55"'))
    house = G('translate(40 296)', R(0, 22, 70, 36, '#C9C4BA'), P('M-6 24L35 -4L76 24Z', '#45464F'), R(12, 34, 12, 14, '#F9CE73', 1), R(44, 34, 12, 14, '#F9CE73', 1), R(52, -2, 8, 16, '#7B4A3C'))
    fence = ''.join(R(x, 398 + 6 * math.sin(x / 260), 5, 34, '#6B5A4C') for x in range(-100, 1720, 62)) + ''.join(L('M' + ' '.join(f'{x} {dy + 398 + 6 * math.sin(x / 260):.0f}' for x in range(-100, 1720, 31)), '#7B6858', 3) for dy in (8, 20))
    return silo + barn + house, fence

def ground():
    far, fence = farm(); wood = ''.join(bare(*t)[0] for t in TREES)
    return (f'<svg class="land" viewBox="0 0 1600 620" aria-hidden="true"><g>{P("M-200 330Q100 262 420 296T1010 280T1800 286V500H-200Z", "#4D6270")}{far}<g class="green9">{grass(("#5F7D45", "#4F7038", "#86A352", "#3E5C2E", "#A9BE68"), 4)}</g><g class="straw9">{grass(("#B39A5C", "#9A8148", "#D0B56F", "#7C6636", "#E3CC8C"), 4)}</g>{wood}'
            f'<g class="rust9">{leaves(("#C8702B", "#E09A3A", "#B04A24", "#E8B84D"), 7)}</g><g class="lush9">{leaves(("#4C7336", "#6A9142", "#3B5E2D", "#87A94E"), 7)}</g>{fence}</g></svg>')

# ─── who is out there ───
def cow(x, y, s, flip=1, seed=1, eat=True):
    q = random.Random(seed); W, B, SH = '#F3EEE4', '#25211F', '#C9C2B6'
    body = 'M22 42Q24 26 46 25Q92 20 128 25Q146 27 148 44Q152 66 142 80Q120 92 88 90Q52 92 36 82Q20 66 22 42Z'
    spots = {1: 'M52 23Q86 18 84 40Q78 62 58 54Q44 40 52 23ZM112 22Q150 22 150 56Q130 66 116 52Q104 36 112 22ZM36 70Q56 64 62 80L58 92H38Z', 2: 'M30 28Q64 18 72 34Q70 60 44 62Q22 56 30 28ZM96 24Q122 22 126 40Q118 60 100 52Q88 38 96 24ZM118 72Q138 66 144 82L120 92Z', 3: 'M70 20Q122 18 124 48Q112 74 84 66Q62 50 70 20ZM22 46Q38 44 40 62Q34 74 26 70Z'}[seed % 3 + 1]
    leg = lambda a, f, d=0: P(f'M{a} 74L{a + 1 + d} 104L{a + d} 126H{a + 9 + d}L{a + 10 + d} 104L{a + 14} 76Z', f) + R(a - 1 + d, 122, 11, 6, B, 2)
    head = P('M34 34Q22 30 10 40L-4 66Q-8 78 2 82Q12 82 16 72L36 58Z', W) + P('M30 32Q18 32 9 42L4 56Q18 56 24 46L36 46Z', B) + E(0, 77, 8, 6, '#DDA79B') + C(-3, 76, 1.4, '#7A4A42') + C(10, 52, 2.2, '#0E0C0B') + P('M26 32Q36 20 46 26Q42 38 30 38Z', B) + L('M20 32Q16 24 20 19', '#D9CDB4', 3)
    neck = P('M22 74Q24 46 40 28L62 30L54 72Q40 84 30 96L8 92Z', W) + P('M30 96Q40 84 54 72L50 80L34 100Z', SH) if eat else P('M18 24Q34 16 54 26L50 74Q32 70 22 50Z', W)
    return G(f'translate({x} {y}) scale({s * flip} {s})', E(86, 127, 78, 5, '#17230F', 'opacity=".35"'), leg(52, SH, 4), leg(122, SH, -3), P(body, W), f'<clipPath id="cw{seed}"><path d="{body}"/></clipPath><g clip-path="url(#cw{seed})">{P(spots, B)}{P("M20 74Q80 96 150 72V96H20Z", "#8D8576", "opacity=" + chr(34) + ".35" + chr(34))}</g>', E(112, 90, 13, 7, '#DDA79B'), leg(38, W), leg(132, W), G('', L('M147 36Q160 56 154 84', W, 3.5), P('M151 82Q148 96 153 104Q160 96 158 82Z', B), c='tail9'), neck, G('translate(30 40) rotate(-34) translate(-34 -40)', head) if False else G('translate(-6 42)', head) if eat else G('translate(0 -14)', head))

def deer(x, y, s, flip=1, buck=False, down=False):
    F, D, W = '#A87B4F', '#7E5836', '#EFE3CE'
    body = P('M30 58Q34 42 54 42Q86 46 104 42Q120 44 120 60Q118 76 104 78Q76 74 50 80Q32 76 30 58Z', F) + P('M44 74Q74 72 104 77Q76 82 50 80Z', W) + P('M116 46Q126 50 122 64Q116 66 114 56Z', W) + ''.join(L(d, c, w) for d, c, w in (('M42 74L44 100L42 128', D, 5), ('M108 72L104 100L108 128', D, 5), ('M50 74L54 102L52 128', F, 5.5), ('M114 66L116 98L114 128', F, 5.5))) + ''.join(C(px, py, 1.6, W, 'opacity=".7"') for px, py in ((60, 50), (72, 53), (84, 51), (96, 53), (66, 60), (80, 61), (92, 62)))
    head = P('M34 68Q24 44 20 24L32 18Q44 34 54 46Z', F) + P('M36 12Q22 8 14 20L0 30Q-2 36 6 36L26 34Q36 28 36 12Z', F) + P('M0 30Q-2 36 6 36L14 35L10 28Z', W) + C(20, 22, 2.2, '#17100A') + C(0, 31, 2.2, '#17100A') + P('M30 14Q38 -2 46 2Q44 14 34 18Z', D) + P('M26 13Q24 -2 18 -4Q16 8 24 14Z', F) + (L('M28 12Q28 -10 14 -22M28 4Q38 -12 34 -30M24 -8L10 -8M32 -10L46 -18M20 -16L22 -28', '#D8C49E', 3) if buck else '')
    return G(f'translate({x} {y}) scale({s * flip} {s})', E(78, 128, 52, 4, '#17230F', 'opacity=".35"'), body, G('rotate(-76 40 60)' if down else '', head))

def me():
    """On the terrace, back to us, hair down."""
    H, HL, S, SD, SK = '#1D181A', '#3B3236', '#A9BF94', '#869C72', '#EBC3A2'
    chair = L('M-62 -6L-70 86M62 -6L70 86M-46 0L-52 78M46 0L52 78', '#7A4F33', 8) + R(-66, -4, 132, 12, '#94623F', 4) + ''.join(R(x, -98, 13, 96, c, 3) for x, c in ((-52, '#8A5A3A'), (-32, '#9C6A46'), (19, '#9C6A46'), (39, '#8A5A3A'))) + R(-58, -104, 116, 12, '#A8744E', 5)
    legs = P('M-44 -2Q-46 30 -30 38H30Q46 30 44 -2Z', '#3A4256')
    body = P('M-50 0Q-60 -62 -44 -92Q-30 -108 0 -108Q30 -108 44 -92Q60 -62 50 0Z', S) + L('M-40 -84Q-46 -40 -40 -4M40 -84Q46 -40 40 -4M-22 -20Q-24 -8 -22 0M20 -26Q24 -12 22 0', SD, 3) + R(-50, -8, 100, 10, SD, 4)
    arm = P('M36 -94Q64 -86 74 -50Q80 -26 96 -40L112 -66L122 -58Q112 -22 90 -14Q66 -12 54 -44Z', S) + P('M108 -70Q112 -82 122 -80Q130 -74 126 -62L118 -56Z', SK) + G('translate(118 -98)', P('M-9 0H11L8 26Q1 30 -6 26Z', '#E8F0F2', 'opacity=".5"'), P('M-7 12H9L7 25Q1 29 -5 25Z', '#D98B2B'), L('M-9 0H11', '#fff', 1.6, 'opacity=".9"'))
    q = random.Random(12); hair = P('M-15 -118H15V-96H-15Z', SK) + P('M0 -172C-28 -172 -36 -150 -34 -128C-36 -100 -46 -70 -40 -40Q-30 -24 -20 -34Q-10 -18 2 -30Q12 -18 22 -34Q34 -26 40 -42C46 -72 36 -100 34 -128C36 -150 28 -172 0 -172Z', H)
    hair += ''.join(L(f'M{x * .5:.0f} -168Q{x * 1.1:.0f} -130 {x:.0f} -96T{x * 1.1 + q.uniform(-4, 4):.0f} {-34 + q.uniform(-10, 4):.0f}', HL, q.choice((1.4, 2, 2.6)), f'opacity="{q.uniform(.5, .95):.2f}"') for x in (-30, -24, -17, -10, -4, 3, 9, 16, 23, 30)) + G('', L('M34 -120Q48 -96 42 -66', H, 5), L('M-34 -118Q-46 -98 -42 -74', H, 4), c='lock9')
    return legs + body + arm + hair + chair

def terrace():
    wood = R(-300, 584, 2300, 60, '#5C3F2D') + ''.join(R(-300, y, 2300, 2.4, '#3B271B') for y in (584, 597, 612)) + ''.join(R(x, 585, 2, 40, '#3B271B') for x in range(-250, 2000, 173))
    rail = R(-300, 474, 1130, 10, '#8B6146', 2) + R(-300, 471, 1130, 4, '#C08D68', 2) + R(-300, 566, 1130, 7, '#6E4A34') + ''.join(R(x, 484, 5, 84, '#7A5440') for x in range(-296, 822, 22)) + R(822, 462, 15, 130, '#8B6146', 2) + R(818, 456, 23, 9, '#C08D68', 2)
    table = G('translate(706 588)', E(0, -58, 46, 8, '#A8744E'), L('M-28 -54L-36 0M28 -54L36 0', '#7A4F33', 6), P('M-22 -62V-104Q-22 -112 -16 -116V-138H-6V-116Q0 -112 0 -104V-62Z', '#4B6B3A'), R(-22, -96, 22, 22, '#EFE4C8'), R(-17, -142, 12, 8, '#B8872F', 1), P('M12 -84H30L28 -62H14Z', '#E8F0F2', 'opacity=".55"'), P('M13 -74H29L28 -62H14Z', '#D98B2B'), E(30, -58, 0, 0, '#000'))
    lamp = G('translate(828 456)', '<circle r="86" cy="-22" fill="url(#lamp9)"/>', R(-10, -40, 20, 32, '#FFE2A0', 2), P('M-14 -40H14L6 -52H-6Z', '#26282C'), R(-13, -10, 26, 5, '#26282C'), L('M-10 -40V-8M10 -40V-8M0 -52V-60', '#26282C', 2.6))
    bag = G('translate(438 588)', P('M-28 0Q-42 -30 -12 -44L-20 -58Q-8 -52 0 -60Q8 -52 20 -58L12 -44Q42 -30 28 0Q0 5 -28 0Z', '#2A2E36'), L('M-14 -38Q-24 -24 -20 -8M8 -38Q18 -24 14 -8M-2 -36Q-4 -20 0 -6', '#5B616D', 2.4), L('M-13 -44Q0 -39 13 -44M4 -42Q18 -46 22 -34M4 -42Q14 -30 10 -24', '#D8443A', 3.4))
    return rail + wood + table + bag + G('translate(572 548) scale(.98)', me()) + lamp

def front():
    return ('<svg class="land near9" viewBox="0 0 1600 620" aria-hidden="true"><defs><radialGradient id="lamp9"><stop offset="0" stop-color="#FFD98A" stop-opacity=".75"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs>'
            + conifer(986, 432, 372) + '<g class="herd9">' + cow(1104, 392, .5, 1, 1) + cow(1330, 424, .74, -1, 2) + cow(884, 414, .56, 1, 3, False) + cow(236, 398, .5, -1, 4) + '</g><g class="deers9">' + deer(702, 372, .56, -1, True) + deer(770, 382, .46, -1, False, True) + deer(1210, 372, .5, 1) + '</g>' + terrace() + '</svg>')

# ─── the sky ───
def phase(day):
    """0 new, .5 full, from the new moon of 27 August 2022, 08:17 UTC."""
    return ((datetime(day.year, day.month, day.day, 23, tzinfo=timezone.utc) - datetime(2022, 8, 27, 8, 17, tzinfo=timezone.utc)).total_seconds() / 86400 / 29.530588) % 1

def moon():
    seas = ''.join(E(x, y, a, b, '#C9BD9C', f'opacity="{o}"') for x, y, a, b, o in ((-22, -24, 20, 16, .55), (8, -30, 14, 11, .5), (24, -12, 13, 14, .5), (30, 10, 10, 12, .4), (-34, 6, 14, 24, .5), (-10, 14, 13, 10, .35), (-20, 34, 12, 8, .3)))
    return f'<svg class="moon9" viewBox="-60 -60 120 120" aria-hidden="true"><defs><clipPath id="lit9"><path d="M0 -50A50 50 0 0 1 0 50A50 50 0 0 1 0 -50Z"/></clipPath></defs>{C(0, 0, 50, "#FFFFFF", "opacity=" + chr(34) + ".05" + chr(34))}<g clip-path="url(#lit9)">{C(0, 0, 50, "#F7EFD6")}{seas}</g></svg>'

SHAPES = {
    't0907-1415': (['20,70 80,52 146,82 212,50 276,66 282,186 214,172 150,204 84,174 26,190 20,70', '146,82 150,204', '44,92 118,98', '46,120 120,126', '176,98 252,88', '178,126 254,116'], 14),
    't0910-0706': (['86,214 78,92 196,84 206,206 86,214', '104,176 142,132', '104,134 144,176', '78,92 62,62 84,72 88,28 116,62 136,10 156,58 184,30 182,66 206,56 196,84', '160,112 184,110', '160,132 186,130'], -4),
    't0913-1552': (['24,196 34,216 214,164 206,142 24,196', '156,157 164,178', '216,146 228,132 230,116 220,102 212,88 216,72 230,60 240,46 238,30 226,18', '230,140 248,128 256,112 250,96 252,82 264,72 274,58'], 0),
    't0917-0305': (['88,176 62,122 92,76 138,66 126,36 148,50 172,32 164,64 210,82 234,130 206,176 88,176', '112,176 104,224 84,226', '184,176 192,222 214,222', '116,112 124,114', '166,110 174,108', '122,142 146,150 172,138'], 4),
    't0917-1829': (['36,40 58,16 128,70 156,76 176,96 170,112 146,104 122,96 36,40', '176,104 184,150', '146,146 222,146 212,222 158,222 146,146', '150,178 218,178'], 0),
    't0918-1133': (['30,40 60,92 120,116 180,92 210,40', '70,140 92,162 122,170 152,162 174,140', '98,198 122,202 146,198', '118,226 126,226'], 0),
    't1005-1002': (['146,228 144,150 150,84 184,46 222,60 226,96', '226,96 196,108 206,138 236,132 254,154 270,124 298,122 280,98 290,72 260,76 240,60 226,96', '144,164 108,150 88,172 120,182 144,164', '146,196 178,186 196,204 168,214 146,196'], 0),
    't1005-1138': (['90,222 214,222', '110,222 112,204 196,204 206,222', '178,204 206,170 200,120 168,84', '118,170 186,170', '132,30 158,16 196,96 170,110 132,30', '176,108 184,132 170,138 162,114', '128,24 122,12 146,2 154,14', '136,158 158,158'], 0),
    't1007-0259': (['28,190 70,196 112,176 168,118 214,58 246,70 250,106 238,214 230,214 226,128 186,152 136,198 28,206 28,190', '168,118 194,120 226,92', '112,176 98,152 134,140'], 0)}
def stars(pid):
    lines, tilt = SHAPES[pid]; q = random.Random(pid); seen = {}
    for ln in lines:
        for a in ln.split(): seen.setdefault(a, q.choice((2, 2.4, 2.8, 3.6, 4.6)))
    star = lambda x, y, r: P(f'M{x} {y - r * 2.1:.1f}Q{x} {y} {x + r * 2.1:.1f} {y}Q{x} {y} {x} {y + r * 2.1:.1f}Q{x} {y} {x - r * 2.1:.1f} {y}Q{x} {y} {x} {y - r * 2.1:.1f}Z', '#FFF6D8') + C(x, y, f'{r * .62:.1f}', '#FFFDF2')
    return f'<svg class="sign9" viewBox="0 -6 310 250" aria-hidden="true"><g transform="rotate({tilt} 150 120)">' + ''.join(f'<path class="ln9" pathLength="1" style="--i:{i}" d="M{ln.replace(" ", "L")}"/>' for i, ln in enumerate(lines)) + ''.join(f'<g style="--t:{q.uniform(0, 4):.1f}s">{star(*map(int, a.split(",")), r)}</g>' for a, r in seen.items()) + '</g></svg>'

def cover():
    q = random.Random(40); sky = ''.join(C(q.randint(180, 1080), q.randint(-560, 250), q.choice((1, 1.4, 1.8, 2.6)), '#FFF6D8', f'opacity="{q.uniform(.4, 1):.2f}"') for _ in range(150))
    f9 = front().replace('id="lamp9"', 'id="lampc"').replace('url(#lamp9)', 'url(#lampc)')
    for i in range(1, 5): f9 = f9.replace(f'cw{i}"', f'cwc{i}"').replace(f'#cw{i})', f'#cwc{i})')
    inner = f9[f9.index('>') + 1:-6]; g = ground(); g = g[g.index('>') + 1:-6]
    g = g.replace('class="straw9"', 'opacity=".55"').replace('class="lush9"', 'display="none"')
    return f'<svg viewBox="462 -392 750 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="skc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1738"/><stop offset=".62" stop-color="#2E4478"/><stop offset=".86" stop-color="#C98A7A"/></linearGradient></defs>{R(200, -700, 1200, 1100, "url(#skc)")}{sky}{G("translate(1096 -160) scale(.92)", C(0, 0, 50, "#F7EFD6"), E(-20, -20, 18, 14, "#D8CCA9"), E(22, -8, 12, 13, "#D8CCA9"), E(-28, 12, 12, 18, "#D8CCA9"))}{G("", g)}{R(200, 250, 1200, 330, "#101A3C", 0, "opacity=" + chr(34) + "0" + chr(34))}{inner}</svg>'

def write(root):
    """The cover for the shelf, baked: written only if it is missing."""
    import subprocess, tempfile, pathlib
    out = pathlib.Path(root) / 'field' / 'cover.jpg'
    if out.exists(): return
    out.parent.mkdir(exist_ok=True); tmp = pathlib.Path(tempfile.mkdtemp()) / 'c.svg'
    tmp.write_text(cover().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1200" ', 1))
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '84', str(tmp), '--out', str(out)], check=True, capture_output=True)
