"""August 2024: the cheapest seat in the ballpark, which is also the highest. From here the band is about four millimetres tall."""
import math, random
from sep25 import P, L, R, C, E, G
SKIN = ['#EBC3A2', '#C99070', '#8A5A3C', '#F0CFB4']
def seat(n=''):
    """One folded red seat from behind, 200 wide, its feet at y = 230."""
    return (R(-6, 96, 20, 134, '#2C2A30', 4) + R(186, 96, 20, 134, '#2C2A30', 4) + P('M16 40Q18 8 54 4Q100 -2 146 4Q182 8 184 40L190 176Q188 204 160 206H40Q12 204 10 176Z', '#7C1328') + P('M18 38Q20 10 54 6Q100 0 146 6Q180 10 182 38L187 168Q184 194 158 196H42Q16 194 13 168Z', '#A92340')
            + P('M20 36Q24 12 56 9Q100 3 144 9Q176 12 180 36Q176 20 144 17Q100 11 56 17Q24 20 20 36Z', '#D8566C') + P('M32 52Q36 36 60 34H140Q164 36 168 52L172 150Q168 170 146 172H54Q32 170 28 150Z', '#96193400') + P('M34 60Q38 46 60 44H140Q162 46 166 60L170 146Q166 164 146 166H54Q34 164 30 146Z', '#9B1C38')
            + ''.join(C(x, y, 5, '#C9CBD0') + C(x - 1, y - 1, 2, '#FFF') for x, y in ((52, 184), (148, 184))) + (R(80, 62, 40, 24, '#EFE3C8', 4) + f'<text x="100" y="80" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="19" text-anchor="middle" fill="#5B0F20">{n}</text>' if n else ''))
def head(q):
    """The back of somebody who is not afraid of heights."""
    hair = q.choice(['#231A17', '#4A2E1E', '#8A5B34', '#C9A062', '#15151A', '#A9A6A0']); top = q.choice(['#26262C', '#3B4A5E', '#F1EBDD', '#5F7A4F', '#1E1E22', '#B8453A']); sk = q.choice(SKIN); kind = q.randint(0, 3)
    s = P('M30 40Q34 -14 76 -20H124Q166 -14 170 40Z', top) + R(84, -42, 32, 34, sk, 10) + E(100, -66, 31, 37, sk)
    if kind == 0: s += P('M67 -58Q62 -108 100 -110Q138 -108 133 -58Q128 -34 100 -32Q72 -34 67 -58Z', hair)
    elif kind == 1: s += P('M66 -66Q64 -110 100 -110Q136 -110 134 -66L142 4Q100 18 58 4Z', hair)
    elif kind == 2: s += P('M66 -62Q64 -108 100 -108Q136 -108 134 -62Q100 -52 66 -62Z', top) + P('M68 -62Q100 -52 132 -62L128 -40Q100 -30 72 -40Z', hair) + P('M86 -62Q100 -74 114 -62Z', hair)
    else: s += P('M68 -62Q66 -108 100 -108Q134 -108 132 -62Q126 -42 100 -40Q74 -42 68 -62Z', hair) + C(100, -112, 17, hair)
    return s
def tiles():
    """Six seats at a time; four different sixes. 1200 x 400, seat tops at y = 170."""
    out = ''
    for v, who in enumerate(((), (1,), (3, 4), (0, 5))):
        q = random.Random(30 + v); out += f'<svg class="k-tile">' + R(-4, 340, 1208, 60, '#6D6A6C') + R(-4, 340, 1208, 8, '#8E8B8C') + ''.join(G(f'translate({i * 200} 170)', head(q) if i in who else '', seat()) for i in range(6)) + '</svg>'
    return out

def ballpark(night=False):
    """1600 x 1000, the horizon at 330."""
    q = random.Random(14); D = lambda a, b_: b_ if night else a; n = 'n' if night else 'd'
    out = f'<defs><linearGradient id="k{n}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{D("#5FA3DC", "#0B0E24")}"/><stop offset="1" stop-color="{D("#D6E9F2", "#33305C")}"/></linearGradient><linearGradient id="k{n}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{D("#9CC3D8", "#2A2C56")}"/><stop offset="1" stop-color="{D("#5E93B4", "#14183A")}"/></linearGradient></defs>'
    out += R(-400, -500, 2400, 840, f'url(#k{n}s)')
    if night: out += ''.join(C(q.randint(-300, 1900), q.randint(-300, 250), q.uniform(.7, 1.9), '#FFF', f'opacity="{q.uniform(.3, .9):.2f}"') for _ in range(90))
    hill = lambda y, h, k, f: P('M-400 420' + ''.join(f'L{x} {y - h * (.5 + .3 * math.sin(x * .0031 + k) + .16 * math.sin(x * .0087 + k * 2.3) + .05 * math.sin(x * .029 + k)):.1f}' for x in range(-400, 2010, 18)) + 'V420Z', f)
    out += hill(334, 58, 1.4, D('#8FAFB6', '#1B1D3E')) + hill(346, 40, 4.1, D('#6C937C', '#15172F'))
    town = ''.join(R(x, 344 - h, w, h, D(q.choice(['#C9C3B6', '#A9B4BC', '#B8896E', '#D9D2C3']), '#1F2044')) + ''.join(R(x + 4 + i * 8, 350 - h + j * 9, 3.4, 4.4, D('#7F8E98', q.choice(['#FFD98A', '#FFE9BC', '#2A2B52']))) for i in range(int(w // 8)) for j in range(int(h // 10))) for x, w, h in ((-60, 44, 40), (30, 30, 62), (70, 54, 34), (520, 40, 46), (575, 60, 28), (1420, 44, 66), (1470, 64, 44), (1545, 40, 84), (1600, 70, 38)))
    out += town + P('M1330 344L1346 276Q1370 268 1386 282L1400 344Z', D('#8FB9C9', '#2B3A66')) + R(-400, 344, 2400, 140, f'url(#k{n}w)') + ''.join(L(f'M{x} {y}h{w}', D('#DCEEF4', q.choice(['#FFD98A', '#8C8FD0'])), 1.6, f'opacity="{D(.6, .5)}"') for x, y, w in ((q.randint(-350, 1900), q.randint(352, 428), q.randint(12, 60)) for _ in range(90)))
    trees = ''.join(E(x, 344 + q.randint(-3, 3), q.randint(12, 40), q.randint(6, 16), D(q.choice(['#54784A', '#628757', '#4A6C44']), '#101226')) for x in [q.randint(-390, 1990) for _ in range(110)]); out += trees
    # the bowl
    out += P('M-400 470L420 424H1200L2000 470V1100H-400Z', D('#C9C4BC', '#24203C')) + P('M-400 520L380 452H1240L2000 520V1100H-400Z', D('#E9E5DC', '#2C2748'))
    st = lambda pts, f: P('M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z', f)
    for i in range(13):  # the stand across, left
        a = i / 13; y0, y1 = 372 + a * 330, 420 + a * 78; out += P(f'M-400 {y0:.0f}L{330 - a * 70:.0f} {y1:.0f}V{y1 + 7:.0f}L-400 {y0 + 28:.0f}Z', D('#A5283F' if i % 2 else '#8D1B33', '#3A1530' if i % 2 else '#2C1028'))
    out += P('M-400 520L292 458V470L-400 548Z', D('#EDE8DC', '#4A4270')) + P('M-400 366L336 414V424L-400 384Z', D('#F1EDE4', '#3D3866'))
    out += P('M120 640Q150 520 420 500Q640 492 690 600Q700 700 470 740Q180 750 120 640Z', D('#6FA653', '#1F3A35')) + ''.join(P(f'M{150 + i * 74} {640 - i * 16}Q{230 + i * 68} {520 - i * 3} {420 + i * 34} {504 + i * 6}L{452 + i * 32} {508 + i * 6}Q{276 + i * 66} {530} {186 + i * 74} {650 - i * 16}Z', D('#83B865', '#28473D'), 'opacity=".7"') for i in range(0, 6)) + E(440, 646, 74, 26, D('#C98A5C', '#4A3340')) + E(440, 646, 6, 3, '#F4EEE0') + P('M380 730L440 660L560 718L470 744Z', D('#C98A5C', '#4A3340')) + P('M412 716L444 678L512 712L462 730Z', D('#83B865', '#28473D'))
    # the floor and the crowd standing on it
    out += P('M610 620Q700 500 900 482H1420Q1560 520 1600 700L1500 1000H560Q520 760 610 620Z', D('#F4F1EA', '#342C56'))
    for _ in range(1500):
        t, u = q.random(), q.random(); y = 520 + (t ** 1.3) * 420; x = 900 - (y - 500) * .62 + u * (560 + (y - 500) * .62)
        if ((x - 900) * .9 + (y - 500) * .3) % 150 > 16: s = 1 + (y - 500) / 190; out += E(f'{x:.0f}', f'{y:.0f}', f'{2.4 * s:.1f}', f'{3 * s:.1f}', D(q.choice(['#2A2A30', '#5B4A44', '#9B8F86', '#B8453A', '#3B4A5E', '#D8CDBE']), q.choice(['#120E26', '#1C1536', '#251B42'])))
    # the stage
    fr = D('#55595F', '#1A1730'); out += P('M1040 512L1076 390H1396L1432 512Z', D('#3A3D44', '#120E22')) + P('M1024 400L1062 352H1410L1448 400Z', D('#C5C9CC', '#2B2748')) + P('M1062 352L1090 334H1382L1410 352Z', D('#E1E4E6', '#38325A')) + ''.join(L(f'M{x} 400V516', fr, 7) + ''.join(L(f'M{x - 3} {y}L{x + 3} {y + 9}', D('#8A8F96', '#4A4470'), 1.4) for y in range(404, 510, 10)) for x in (1034, 1438))
    out += P('M1030 508H1442L1462 540H1010Z', D('#26282E', '#0C0918')) + ''.join(R(x, 436, 18, 74, D('#17181C', '#080612'), 3) for x in (1050, 1404)) + (E(1236, 500, 150, 30, '#FF7A3C', 'opacity=".5"') + E(1236, 500, 90, 18, '#FFE3A0', 'opacity=".7"') if night else '')
    out += ''.join(G(f'translate({x} 506) scale({s})', P('M-5 0L-3 -14H3L5 0Z', '#0C0B10'), P('M-5 -14Q-6 -28 0 -29Q6 -28 5 -14Z', '#0C0B10'), C(0, -33, 4, '#E8C2A2'), P('M-4 -34Q-3 -40 1 -39Q5 -38 4 -34Z', '#0C0B10'), L('M4 -24L10 -34' if x == 1236 else 'M4 -22L11 -16', '#0C0B10', 2.4), P('M0 -26L-1.500 -15L0 -13L1.500 -15Z', '#D8283A') if x == 1236 else L('M-8 -14L11 -20', '#C98A3F', 3)) for x, s in ((1180, .9), (1236, 1.1), (1296, .9))) + G('translate(1240 486)', R(-13, -9, 26, 11, '#8E1B32', 3), C(-15, -13, 5, '#D9B45E'), C(15, -13, 5, '#D9B45E'), C(0, -18, 4, '#E8C2A2'))
    for x in (930, 1484):  # screens
        out += R(x - 6, 388, 76, 100, D('#26282E', '#0B0916'), 3) + R(x, 394, 64, 88, D('#3F5668', '#C85A35'), 1) + (P(f'M{x + 14} 482Q{x + 12} 446 {x + 32} 444Q{x + 52} 446 {x + 50} 482Z', '#100C14') + C(x + 32, 428, 12, '#F0C3A0') + P(f'M{x + 19} 428Q{x + 18} 410 {x + 34} 410Q{x + 47} 412 {x + 45} 426L{x + 36} 420Z', '#100C14') + P(f'M{x + 30} 446L{x + 27} 474L{x + 32} 480L{x + 36} 474L{x + 34} 446Z', '#D8283A') + L(f'M{x + 48} 456L{x + 56} 428', '#100C14', 7) + C(x + 56, 424, 5.5, '#F0C3A0') if night else '')
    for x in (742, 838):  # light towers
        out += L(f'M{x - 7} 470L{x - 5} 196M{x + 7} 470L{x + 5} 196', D('#EDEFF0', '#4A4678'), 3) + ''.join(L(f'M{x - 6} {y}L{x + 6} {y + 16}M{x + 6} {y}L{x - 6} {y + 16}', D('#D5DADC', '#3D3968'), 1.4) for y in range(204, 460, 16)) + R(x - 22, 132, 44, 66, D('#C9CED2', '#2B2850'), 3) + ''.join(C(x - 15 + i * 10, 141 + j * 12, 4.2, D('#F9FBFB', '#5A568A')) for i in range(4) for j in range(5))
    return f'<svg class="k-park-{n}">{out}</svg>'

CUP = P('M-30 -58H30L20 46Q0 54 -20 46Z', '#F6F0E2') + P('M-27.500 -30H27.500L23 14H-23Z', '#C8372F') + P('M-30 -58H-18L-12 48Q-17 47 -20 46Z', '#D9CFBA', 'opacity=".55"') + R(-34, -68, 68, 13, '#FFFDF6', 6) + R(-34, -58, 68, 3, '#CFC5B0') + L('M8 -66L18 -108L34 -114', '#C8372F', 6)
def lap():
    """Both hands on the seat in front, and they are staying there. The drink is on its own."""
    def hand(s):
        fingers = ''.join(P(f'M{x - 9} {y + 34}L{x - 10} {y + 4}Q{x - 10} {y - 13} {x} {y - 13}Q{x + 10} {y - 13} {x + 10} {y + 4}L{x + 9} {y + 34}Z', '#EBC3A2') + L(f'M{x - 5} {y + 13}q5 3 10 0', '#C9977A', 1.8) + (L(f'M{x + 10.5} {y + 6}V{y + 32}', '#D3A483', 1.8) if n < 3 else '') for n, (x, y) in enumerate(((-32, 7), (-11, 0), (10, 0), (31, 8))))
        thumb = P('M36 66Q60 56 66 38Q70 24 60 21Q50 20 46 34Q42 46 30 50Z', '#E6BB98') + P('M57 24q8 1 6 11q-7 3 -10 -2Z', '#F6DCC8')
        return thumb + fingers + P('M-42 38Q-42 26 -30 26H32Q42 28 41 42Q42 78 30 104H-26Q-42 78 -42 38Z', '#EBC3A2') + ''.join(E(x, 34, 7, 5, '#D9AA8A', 'opacity=".55"') for x in (-31, -11, 10, 30)) + L('M-20 50L-12 88M0 48V88M20 50L13 88', '#DDB292', 2.4) + P('M-36 96Q0 86 38 96L62 260H-58Z', '#A9BF94') + P('M-36 96Q0 86 38 96L40 112Q0 100 -38 112Z', '#93AB7E') + L('M-24 130L-34 240M18 128L34 240M-2 122L-2 200', '#93AB7E', 3)
    big = P('M-292 420L-300 96Q-298 24 -214 14Q0 -6 214 14Q298 24 300 96L292 420Z', '#7C1328') + P('M-284 420L-292 98Q-288 30 -210 20Q0 0 210 20Q288 30 292 98L284 420Z', '#A92340') + P('M-290 92Q-284 34 -208 24Q0 4 208 24Q284 34 290 92Q276 50 206 42Q0 24 -206 42Q-276 50 -290 92Z', '#DB5C72') + P('M-240 420L-246 128Q-242 82 -192 76Q0 62 192 76Q242 82 246 128L240 420Z', '#96193A') + P('M-246 128Q-242 82 -192 76Q0 62 192 76Q242 82 246 128Q230 96 190 92Q0 78 -190 92Q-230 96 -246 128Z', '#7A1129')
    return ('<svg class="k-lap" viewBox="-330 -130 660 450" aria-hidden="true">' + big + '<g class="k-slip">' + G('translate(0 -2) scale(.95)', E(0, 48, 30, 6, '#5B0F20', 'opacity=".5"'), CUP) + '</g><g class="k-grip">' + G('translate(-176 6) rotate(7) scale(1.12)', hand(-1)) + '</g><g class="k-grip k-g2">' + G('translate(176 6) rotate(-7) scale(-1.12 1.12)', hand(1)) + '</g></svg>')
def slipper(): return '<svg class="k-one">' + CUP + '</svg>'

def below():
    """Afterwards, from the grass: everybody has gone home and one person has not found a way down yet."""
    q = random.Random(4); out = '<defs><linearGradient id="kbs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A0D22"/><stop offset="1" stop-color="#2D2B55"/></linearGradient><radialGradient id="kbl"><stop offset="0" stop-color="#FFF6D8" stop-opacity=".75"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></radialGradient></defs>' + R(0, 0, 1600, 900, 'url(#kbs)') + ''.join(C(q.randint(0, 1600), q.randint(0, 260), q.uniform(.7, 2), '#FFF', f'opacity="{q.uniform(.3, .9):.2f}"') for _ in range(110)) + C(1270, 104, 40, '#FFF1C9') + C(1286, 94, 36, '#10132B')
    n = 17
    for i in range(n):
        a = i / (n - 1); y = 236 + 470 * a ** 1.35; h = 15 + 33 * a; w = h * .94; half = 560 + 330 * a; step = w * 1.12; m_ = int(half / step)
        out += P(f'M{800 - half - 30:.0f} {y + h * .5:.0f}Q800 {y + h * .5 + 44 * (1 - a) + 26:.0f} {800 + half + 30:.0f} {y + h * .5:.0f}V{y + h * 1.7:.0f}Q800 {y + h * 1.7 + 44 * (1 - a) + 26:.0f} {800 - half - 30:.0f} {y + h * 1.7:.0f}Z', ['#4B4668', '#433E60'][i % 2])
        d = dl = ''
        for j in range(-m_, m_ + 1):
            if abs(abs(j) - round(m_ * .46)) < 1: continue
            x = 800 + j * step; yy = y + (1 - (j / m_) ** 2) * (22 * (1 - a) + 13); d += f'M{x - w * .44:.1f} {yy + h:.1f}V{yy + h * .3:.1f}q0 {-h * .3:.1f} {w * .3:.1f} {-h * .3:.1f}h{w * .28:.1f}q{w * .3:.1f} 0 {w * .3:.1f} {h * .3:.1f}V{yy + h:.1f}Z'; dl += f'M{x - w * .26:.1f} {yy + h * .1:.1f}h{w * .52:.1f}'
        out += P(d, '#8E1B36' if i % 2 else '#A02541') + L(dl, '#D35A72', max(1.2, h * .06))
        if i == 0:
            x, yy = 800 + 7 * step, y + 24; out += '<g class="k-tiny">' + G(f'translate({x:.0f} {yy:.0f}) scale(1.500)', P('M-7 6Q-9 -8 0 -9Q9 -8 7 6Z', '#A9BF94'), C(0, -14, 5, '#EBC3A2'), P('M-6 -10Q-8 -21 0 -21Q8 -21 6 -10L7 -2H4L4 -14Q0 -18 -4 -14L-4 -2H-7Z', '#15121A'), L('M-6 -4L-15 0M6 -4L15 0', '#EBC3A2', 2.6), C(-1.8, -13, .8, '#15121A'), C(1.8, -13, .8, '#15121A')) + '</g>'
    lamp = lambda x: L(f'M{x} 250V96', '#3B3866', 7) + R(x - 54, 44, 108, 56, '#26244C', 4) + ''.join(C(x - 40 + i * 20, 58 + j * 26, 8, '#FFF9E2') for i in range(5) for j in range(2)) + C(x, 72, 190, 'url(#kbl)')
    cups = ''.join(G(f'translate({x} {y}) rotate({t})', P('M-9 -13H9L6 12H-6Z', '#F1EADB'), R(-8.500, -6, 17, 7, '#C8372F')) for x, y, t in ((240, 826, 84), (410, 850, 12), (690, 838, -80), (1120, 846, 96), (1390, 822, 8), (930, 868, 70)))
    papers = ''.join(R(q.randint(20, 1580), q.randint(780, 890), q.randint(8, 20), q.randint(5, 10), q.choice(['#E9E2D0', '#8FC36B', '#F2C94C', '#C8372F']), 1, f'transform="rotate({q.randint(-14, 14)} 800 850)"') for _ in range(46))
    sweeper = '<g class="k-sweep">' + G('translate(470 780)', E(0, 66, 40, 8, '#12241F', 'opacity=".6"'), P('M-15 64L-11 12H11L15 64H4L0 28L-4 64Z', '#2B3352'), P('M-16 18Q-18 -28 0 -30Q18 -28 16 18Z', '#E07B2A'), R(-16, -4, 32, 6, '#F6E8A0'), C(0, -42, 12, '#C99070'), P('M-13 -44Q-12 -58 2 -56Q15 -54 13 -44H20V-40H-13Z', '#2B3352'), '<g class="k-broom">' + L('M16 -22L62 58', '#B98046', 5) + P('M52 52L72 48L84 70H50Z', '#D9B45E') + '</g>', L('M12 -20L30 2', '#E07B2A', 9)) + '</g>'
    slip = G('translate(1010 822) rotate(82) scale(.42)', CUP) + E(1046, 846, 34, 6, '#2C5338')
    return '<svg class="k-below" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">' + out + lamp(240) + lamp(1400) + P('M0 760Q800 726 1600 760V776Q800 742 0 776Z', '#E9E2D0') + P('M0 772Q800 740 1600 772V900H0Z', '#3F7048') + ''.join(P(f'M{x} 756L{x - 130 + (x - 800) * .3:.0f} 900H{x + (x - 800) * .3:.0f}L{x + 90} 756Z', '#4B8054') for x in range(-60, 1700, 210)) + papers + cups + slip + sweeper + '</svg>'

def cover():
    q = random.Random(3); rows = ''
    for i in range(8):
        a = i / 7; s = .1 + .27 * a ** 1.5; y = 272 + 104 * a ** 1.35; n = math.ceil(320 / (200 * s)) + 1; x0 = 150 - n * 100 * s
        rows += R(-5, y + 150 * s, 310, 90 * s, '#5C5A62') + ''.join(G(f'translate({x0 + j * 200 * s:.1f} {y:.1f}) scale({s:.3f})', head(q) if q.random() < .16 and i < 7 else '', seat()) for j in range(n))
    return '<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><svg x="-90" y="-20" width="480" height="420" viewBox="560 90 900 787" preserveAspectRatio="xMidYMid slice">' + ballpark().split('>', 1)[1].rsplit('</svg>', 1)[0].replace('kds', 'kcs').replace('kdw', 'kcw') + '</svg>' + rows + '</svg>'
