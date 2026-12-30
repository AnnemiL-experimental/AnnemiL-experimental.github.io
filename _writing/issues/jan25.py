"""January 2025: a very small cult in a dark wood. At the end the locked yellow door opens and its leader climbs out."""
import math, random
from sep25 import P, L, R, C, E, G
INK, RED, WINE, CREAM, GOLD = '#170D1B', '#D92B34', '#8E1626', '#F7EAD3', '#F2B33D'
def Q(d, f, w=6, more=''): return f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {more}/>'
def I(d, w=5, c=INK): return L(d, c, w)
def O(x, y, a, b, f, w=6): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{INK}" stroke-width="{w}"/>'
def badge(y, k=1):
    """The sign of the order: a taro milk tea."""
    return G(f'translate(0 {y}) scale({k})', I('M1 -12L5 -24', 4.5), Q('M-10 -12H10L7 11H-7Z', GOLD, 4), C(-3, 6, 1.9, INK), C(3, 6, 1.9, INK), C(0, 1, 1.9, INK))
def eyes(x, y, a=8, b=11):
    return G('', *[E(s * x, y, a, b, INK) + C(s * x + 2.5, y - 4, 3, '#FFF') for s in (-1, 1)], c='open1') + G('', *[I(f'M{s * x - a} {y}Q{s * x} {y + 8} {s * x + a} {y}', 5) for s in (-1, 1)], c='shut1')
def robe(f=RED, d=WINE):
    """Everybody wears the same one."""
    return (Q('M-40 -72C-54 -44 -62 -16 -60 0Q-30 8 0 6T60 0C62 -16 54 -44 40 -72Z', f) + P('M-57 -14Q-30 -6 0 -8T57 -14L57 -3Q30 4 0 3T-57 -3Z', d) + Q('M-40 -72Q0 -50 40 -72L30 -84H-30Z', CREAM, 5)
            + badge(-38, .95) + G('', Q('M-42 -52Q-58 -36 -40 -26Q-24 -26 -18 -36Z', f, 5), Q('M42 -52Q58 -36 40 -26Q24 -26 18 -36Z', f, 5), c='arms1'))
def who(head): return f'<svg class="fol1" viewBox="-86 -214 172 226" aria-hidden="true">{E(0, 4, 66, 9, "#000", chr(111) + "pacity=" + chr(34) + ".38" + chr(34))}<g class="sq1">{robe()}<g class="hd1">{head}</g></g></svg>'
def horse():
    return who(Q('M-34 -166L-46 -198L-16 -182ZM34 -166L46 -198L16 -182Z', '#A4552B') + Q('M0 -184C38 -184 50 -158 48 -130C47 -108 44 -72 0 -72S-47 -108 -48 -130C-50 -158 -38 -184 0 -184Z', '#B9652F') + P('M-11 -180Q0 -184 11 -180L15 -104H-15Z', '#FBF3E3') + Q('M0 -110C30 -110 40 -98 38 -86C36 -70 18 -66 0 -66S-36 -70 -38 -86C-40 -98 -30 -110 0 -110Z', '#F0D3B4', 5) + E(-13, -90, 4, 5.5, INK) + E(13, -90, 4, 5.5, INK) + I('M-9 -77Q0 -72 9 -77', 4) + eyes(31, -134) + Q('M-20 -190C-6 -204 18 -202 24 -186C24 -172 14 -156 6 -148C6 -160 0 -168 -4 -164C-6 -154 -14 -148 -20 -146C-18 -158 -26 -176 -20 -190Z', '#F3DFB4', 5))
def donkey():
    ear = lambda s_: G('', Q(f'M{s_ * 14} -160C{s_ * 10} -190 {s_ * 26} -212 {s_ * 40} -208C{s_ * 54} -196 {s_ * 48} -168 {s_ * 36} -154Z', '#8D90A6') + P(f'M{s_ * 24} -166C{s_ * 22} -186 {s_ * 32} -198 {s_ * 38} -198C{s_ * 44} -188 {s_ * 40} -170 {s_ * 34} -160Z', '#E7A7A7'), c='ear1')
    return who(ear(-1) + ear(1) + Q('M0 -172C38 -172 48 -150 46 -126C45 -102 40 -72 0 -72S-45 -102 -46 -126C-48 -150 -38 -172 0 -172Z', '#9A9DB2') + Q('M0 -112C28 -112 38 -98 36 -86C34 -70 18 -66 0 -66S-34 -70 -36 -86C-38 -98 -28 -112 0 -112Z', '#F4ECDC', 5) + E(-12, -90, 4, 5, INK) + E(12, -90, 4, 5, INK) + I('M-10 -76H10', 4) + eyes(27, -130) + Q('M-12 -174Q-14 -192 0 -196Q14 -192 12 -174Q6 -156 0 -152Q-6 -156 -12 -174Z', '#4B4A60', 5))
def goose():
    return who(Q('M-22 -70C-26 -100 -26 -120 -34 -136C-46 -166 -26 -196 0 -196S46 -166 34 -136C26 -120 26 -100 22 -70Q0 -60 -22 -70Z', '#FDF9EE') + eyes(24, -160, 7, 10) + Q('M0 -156C16 -156 30 -146 30 -138C26 -128 12 -126 0 -126S-26 -128 -30 -138C-30 -146 -16 -156 0 -156Z', '#F39A2B', 5) + I('M-28 -139Q0 -130 28 -139', 4) + C(-6, -147, 2.2, INK) + C(6, -147, 2.2, INK) + I('M-6 -196Q-10 -206 -2 -210M4 -196Q8 -204 14 -204', 4))
def porcupine():
    q = random.Random(3); sp = ''.join(P(f'M{46 * math.cos(a) - 7 * math.sin(a):.0f} {-116 + 46 * math.sin(a) + 7 * math.cos(a):.0f}L{(k := q.uniform(76, 88)) * math.cos(a):.0f} {-112 + k * math.sin(a):.0f}L{46 * math.cos(a) + 7 * math.sin(a):.0f} {-116 + 46 * math.sin(a) - 7 * math.cos(a):.0f}Z', CREAM if i % 2 else '#5B4053', f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"') for i, a in enumerate(math.radians(t) for t in range(-196, 18, 11)))
    return who(sp + Q('M0 -166C36 -166 52 -142 50 -116C48 -88 30 -72 0 -72S-48 -88 -50 -116C-52 -142 -36 -166 0 -166Z', '#8A6467') + Q('M0 -124C22 -124 32 -108 28 -94C22 -80 10 -78 0 -78S-22 -80 -28 -94C-32 -108 -22 -124 0 -124Z', '#D9B7A8', 5) + O(0, -110, 10, 7, INK, 0) + C(-3, -112, 2, '#FFF') + I('M0 -103V-96M-8 -92Q0 -86 8 -92', 4) + eyes(30, -128))
def cockatoo():
    return ('<svg class="fol1" viewBox="-60 -196 120 202" aria-hidden="true"><g class="sq1">' + Q('M-12 -8L-18 34L0 26L18 34L12 -8Z', '#E9E2D2', 5, 'transform="translate(0 -28)"') + G('', *[Q(f'M{x} -122Q{x + t * .5:.0f} -150 {x + t} {y}Q{x + t + 12:.0f} -146 {x + 13} -120Z', '#FFCB3C', 5) for x, t, y in ((-22, -20, -160), (-12, -8, -176), (0, 8, -178), (8, 24, -160))], c='crest1') + Q('M0 -132C34 -132 42 -106 40 -76C40 -40 26 -14 0 -14S-40 -40 -40 -76C-42 -106 -34 -132 0 -132Z', '#FDF9EE') + Q('M-38 -74C-52 -56 -48 -30 -34 -20C-26 -34 -26 -58 -38 -74ZM38 -74C52 -56 48 -30 34 -20C26 -34 26 -58 38 -74Z', '#E9E2D2', 5) + eyes(21, -98, 7, 9) + Q('M-10 -94Q0 -102 10 -94Q12 -80 0 -70Q-12 -80 -10 -94Z', '#4B4A60', 4.5) + C(-26, -84, 5, '#F2A7A0') + C(26, -84, 5, '#F2A7A0') + I('M-10 -14V-2M10 -14V-2', 6, '#4B4A60') + '</g></svg>')
CULT = {'horse': horse, 'donkey': donkey, 'goose': goose, 'porcupine': porcupine, 'cockatoo': cockatoo}

def tea(): return Q('M-19 -26H19L14 22H-14Z', '#C9A6DE', 5) + P('M-16 -22H16L15 -10H-15Z', '#F1E4F7') + ''.join(C(x, y, 3.6, '#3E2949') for x, y in ((-8, 15), (0, 16), (8, 15), (-4, 8), (5, 8))) + Q('M-23 -34H23V-26H-23Z', '#FFF8EA', 5) + I('M4 -34L10 -58', 11) + I('M4 -34L10 -58', 5, '#7F4AA6')
def halo(k=1):
    pts = ''.join(f'M{70 * math.cos(a):.0f} {70 * math.sin(a):.0f}L{(98 if i % 2 else 86) * math.cos(a + .1):.0f} {(98 if i % 2 else 86) * math.sin(a + .1):.0f}L{70 * math.cos(a + .2):.0f} {70 * math.sin(a + .2):.0f}Z' for i, a in enumerate(n * math.tau / 20 for n in range(20)))
    return G('', Q(pts, GOLD, 5), c='rays1') + f'<circle r="70" fill="#FFDD7F" stroke="{INK}" stroke-width="6"/><circle r="56" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
def leader(front=True):
    """Same big head as everyone, more hair."""
    hair, skin = '#241A2C', '#F6D3B4'
    if not front: # from behind, on the ladder
        return ('<svg class="up1" viewBox="-110 -230 220 260" aria-hidden="true">' + G('', Q('M-26 -6L-30 24H-6L-6 -6Z', '#6E86B8', 5), c='lgl1') + G('', Q('M26 -6L30 24H6L6 -6Z', '#6E86B8', 5), c='lgr1') + G('', Q('M-40 -72Q-72 -96 -66 -126L-46 -126Q-46 -104 -24 -86Z', RED, 5), O(-56, -132, 11, 11, skin, 5), c='lgr1') + G('', Q('M40 -72Q72 -96 66 -126L46 -126Q46 -104 24 -86Z', RED, 5), O(56, -132, 11, 11, skin, 5), c='lgl1')
                + G('', Q('M-38 -80C-58 -50 -72 -18 -64 4Q-30 -4 0 6T64 4C72 -18 58 -50 38 -80Z', RED) + P('M-64 -10Q-30 -18 0 -8T64 -10L64 2Q30 -6 0 4T-64 2Z', WINE), c='cape1') + Q('M0 -204C52 -204 66 -166 62 -128C62 -98 66 -72 56 -52Q28 -40 0 -46T-56 -52C-66 -72 -62 -98 -62 -128C-66 -166 -52 -204 0 -204Z', hair) + I('M-24 -160Q-30 -110 -22 -62M8 -170Q4 -110 10 -58M34 -150Q38 -110 30 -66', 4, '#4B3A58') + '</svg>')
    return ('<svg class="ldr1" viewBox="-190 -330 380 372" aria-hidden="true">'
            + Q('M-112 30V-196Q-112 -286 0 -302Q112 -286 112 -196V30Z', '#54425F') + Q('M-90 30V-190Q-90 -262 0 -276Q90 -262 90 -190V30Z', WINE) + ''.join(O(x, y, 13, 13, GOLD, 5) for x, y in ((-112, -196), (112, -196))) + I('M-112 -140H-92M-112 -84H-92M92 -110H112M92 -50H112M-108 -30H-92', 4) + Q('M-150 34V-34H-96V34ZM150 34V-34H96V34Z', '#6A5677') + Q('M-158 -46H-90V-30H-158ZM158 -46H90V-30H158Z', '#87719A', 5)
            + G('translate(0 -168)', G('', halo(), c='halo1')) + G('', Q('M0 -240C56 -240 72 -200 68 -156C68 -120 80 -84 68 -52Q34 -36 0 -44T-68 -52C-80 -84 -68 -120 -68 -156C-72 -200 -56 -240 0 -240Z', hair)
            + Q('M-46 -92C-74 -54 -88 -12 -86 22Q-44 34 0 30T86 22C88 -12 74 -54 46 -92Z', RED) + P('M-82 4Q-44 14 0 10T82 4L83 18Q44 28 0 24T-83 18Z', WINE) + Q('M-16 -70L-26 28Q0 32 26 28L16 -70Z', CREAM, 5) + badge(-14, 1.15)
            + Q('M-13 -118H13V-84H-13Z', '#E8BC9A', 4) + Q('M-46 -98C-60 -84 -52 -66 -38 -70C-32 -56 -14 -56 -8 -66C0 -54 14 -56 20 -68C32 -58 52 -66 46 -98Q24 -86 0 -86T-46 -98Z', '#FFF8EA', 5) + Q('M-60 -150C-72 -116 -66 -78 -76 -40Q-58 -36 -46 -48C-40 -84 -46 -112 -42 -140ZM60 -150C72 -116 66 -78 76 -40Q58 -36 46 -48C40 -84 46 -112 42 -140Z', hair, 5) + I('M-58 -118Q-54 -84 -60 -56M58 -118Q54 -84 60 -56', 3.5, '#5A466B')
            + Q('M-46 -74C-78 -78 -96 -104 -92 -128L-70 -128C-70 -112 -58 -104 -38 -100Z', RED, 5) + G('', O(-81, -138, 13, 13, skin, 5) + Q('M-90 -146V-164Q-86 -170 -82 -164V-148V-166Q-78 -172 -73 -166V-146Z', skin, 4.5), c='bless1')
            + Q('M46 -72C74 -64 88 -44 80 -24L58 -18C56 -34 46 -42 32 -46Z', RED, 5) + G('translate(72 -40) rotate(6)', tea()) + O(64, -26, 13, 11, skin, 5)
            + Q('M0 -214C38 -214 56 -190 54 -158C52 -124 30 -104 0 -104S-52 -124 -54 -158C-56 -190 -38 -214 0 -214Z', skin) + Q('M-57 -146C-64 -200 -40 -230 0 -230S64 -200 57 -146C52 -160 46 -170 36 -180Q38 -168 34 -162Q24 -182 8 -192Q8 -176 -2 -166Q-8 -178 -10 -186Q-22 -170 -34 -164Q-34 -172 -32 -178Q-48 -168 -57 -146Z', hair, 5) + I('M-34 -206Q-14 -220 10 -218', 4.5, '#5A466B')
            + G('', *[E(s_ * 25, -150, 9.5, 12, INK) + C(s_ * 25 + 3, -155, 3.4, '#FFF') + P(f'M{s_ * 25 - 13} -167H{s_ * 25 + 13}V-153H{s_ * 25 - 13}Z', skin) + I(f'M{s_ * 25 - 12} -153H{s_ * 25 + 12}', 5) for s_ in (-1, 1)], c='open1') + G('', I('M-36 -150Q-25 -140 -14 -150M14 -150Q25 -140 36 -150', 5), c='shut1') + I('M-9 -127Q0 -120 11 -129', 4.5) + C(-39, -134, 6, '#F0A08E') + C(39, -134, 6, '#F0A08E'), c='sq1') + '</svg>')

def flame(x, y, k=1):
    return G(f'translate({x} {y}) scale({k})', C(0, -44, 46, 'url(#glo1)') + Q('M-10 0V-34H10V0Z', CREAM, 5) + Q('M-10 -26Q-4 -18 -2 -26T6 -22L10 -30V-36H-10Z', '#FFFBEF', 4) + G('', P('M0 -70C10 -56 10 -44 0 -38C-10 -44 -10 -56 0 -70Z', '#FF7A2B') + P('M0 -58C5 -50 5 -44 0 -41C-5 -44 -5 -50 0 -58Z', '#FFE27A'), c='fl1'))
def shroom(x, y, k=1): return G(f'translate({x} {y}) scale({k})', Q('M-8 0Q-6 -18 -8 -26H8Q6 -18 8 0Z', CREAM, 5) + Q('M-28 -22C-28 -48 28 -48 28 -22Q0 -14 -28 -22Z', RED, 5) + C(-10, -32, 4, CREAM) + C(8, -36, 5, CREAM) + C(17, -26, 3, CREAM))
def tuft(x, y, k, f): return G(f'translate({x} {y}) scale({k})', Q('M-26 0Q-30 -20 -36 -28Q-18 -20 -14 -8Q-14 -30 -6 -44Q4 -28 4 -10Q12 -26 28 -30Q18 -14 20 0Z', f, 5))
def tree(x, y, k, f, lf):
    blob = 'M-150 -330C-196 -350 -190 -420 -140 -424C-146 -480 -80 -510 -46 -478C-20 -524 60 -520 74 -474C124 -492 176 -446 152 -400C196 -380 178 -320 132 -326C104 -286 40 -292 20 -316C-20 -284 -90 -290 -108 -322Z'
    return G(f'translate({x} {y}) scale({k})', Q('M-34 0C-20 -60 -28 -150 -20 -320H26C22 -160 26 -70 46 0Q22 -14 6 0Q-10 -14 -34 0Z', f) + I('M-22 -200Q-60 -220 -72 -270M22 -170Q62 -200 70 -262', 16) + I('M-22 -200Q-60 -220 -72 -270M22 -170Q62 -200 70 -262', 6, f) + I('M-6 -40V-90M8 -120V-170M-8 -210V-250', 4) + G('', Q(blob, lf) + I('M-90 -400Q-76 -418 -58 -406M10 -440Q26 -458 46 -444M60 -370Q78 -388 96 -372M-40 -350Q-24 -366 -8 -352', 5), c='lv1'))

def wood():
    """The clearing: trees behind trees, a red circle on the ground."""
    q = random.Random(17); far = ''.join(R(x, 120, q.randint(16, 40), 460, '#2A1530') for x in range(-20, 1640, 52)); mid = ''.join(tree(x, y, k, '#2C1A35', f) for x, y, k, f in ((90, 560, .86, '#5A1730'), (330, 520, .7, '#471530'), (1270, 520, .7, '#471530'), (1510, 560, .86, '#5A1730'), (560, 498, .54, '#3A1430'), (1050, 498, .54, '#3A1430')))
    ring = G('translate(800 690) scale(1 .3)', C(0, 0, 560, '#5B1530'), f'<circle r="540" fill="none" stroke="{RED}" stroke-width="16"/><circle r="452" fill="none" stroke="{RED}" stroke-width="9"/>', G('', *[G(f'rotate({a})', P('M0 -528L20 -472H-20Z' if i % 2 else 'M-16 -520H16L11 -472H-11ZM-19 -530H19V-522H-19Z', RED)) for i, a in enumerate(range(0, 360, 20))], L(''.join(f'M{446 * math.cos(math.radians(a)):.0f} {446 * math.sin(math.radians(a)):.0f}L{446 * math.cos(math.radians(a + 135)):.0f} {446 * math.sin(math.radians(a + 135)):.0f}' for a in range(0, 360, 45)), RED, 9), c='ring1'))
    grass = ''.join(tuft(x, y, k, f) for x, y, k, f in ((60, 900, 1.5, '#3B2146'), (210, 868, 1, '#4A2852'), (430, 900, 1.2, '#3B2146'), (1190, 896, 1.2, '#3B2146'), (1400, 870, 1, '#4A2852'), (1550, 900, 1.5, '#3B2146'), (150, 640, .7, '#4A2852'), (1440, 640, .7, '#4A2852'), (420, 580, .5, '#4A2852'), (1190, 580, .5, '#4A2852')))
    emb = ''.join(f'<circle class="em1" cx="{q.randint(120, 1480)}" cy="{q.randint(420, 860)}" r="{q.choice([3, 4, 5])}" fill="{q.choice(["#FF6B3A", "#FFB04A", RED])}" style="--w:-{q.uniform(0, 9):.1f}s;--x:{q.randint(-60, 60)}px"/>' for _ in range(34))
    return ('<svg class="wood1" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><radialGradient id="glo1"><stop offset="0" stop-color="#FFB04A" stop-opacity=".6"/><stop offset="1" stop-color="#FFB04A" stop-opacity="0"/></radialGradient><linearGradient id="w1s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#190B1E"/><stop offset=".6" stop-color="#7A1830"/></linearGradient><linearGradient id="w1l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF5A4A" stop-opacity=".38"/><stop offset="1" stop-color="#FF5A4A" stop-opacity="0"/></linearGradient></defs>' + R(0, 0, 1600, 900, 'url(#w1s)') + far + mid + Q('M-20 560Q200 506 520 520T1100 520T1620 560V920H-20Z', '#2E1838') + P('M640 -20H960L1240 740H360Z', 'url(#w1l)', 'class="lit1"') + ring + grass + ''.join(flame(x, y, k) for x, y, k in ((286, 700, 1), (1314, 700, 1), (470, 596, .72), (1130, 596, .72), (620, 552, .56), (980, 552, .56))) + ''.join(shroom(*a) for a in ((60, 740, 1), (110, 762, .7), (1530, 740, 1.1), (1484, 770, .7))) + emb + tree(-10, 960, 1.5, '#0F0813', '#240B1C') + tree(1620, 960, 1.5, '#0F0813', '#240B1C') + '</svg>')

def gifts():
    bowl = lambda x: G(f'translate({x} 0)', Q('M-46 -20H46Q42 14 0 14T-46 -20Z', '#54425F', 5) + Q('M-52 -28H52V-16H-52Z', '#87719A', 5))
    beef = Q('M-36 -30C-42 -58 -10 -66 6 -58C34 -62 44 -44 36 -30Z', RED, 5) + I('M-24 -40Q-14 -52 -4 -42T18 -46M-8 -32Q8 -40 24 -34', 4, '#FBD8CF')
    nig = lambda x, f: Q(f'M{x - 17} -30V-42H{x + 17}V-30Z', '#FFF8EA', 4.5) + Q(f'M{x - 22} -40Q{x - 18} -58 {x} -58T{x + 22} -40Z', f, 4.5)
    brisket = Q('M-34 -30Q-36 -54 -6 -60Q32 -62 34 -30Z', '#D88A43', 5) + I('M-20 -34L-12 -52M-2 -34L6 -54M16 -34L22 -48', 4, '#FFDDA0')
    return '<svg class="gift1" viewBox="-190 -70 380 90" aria-hidden="true">' + G('translate(-126 0)', beef) + nig(-22, '#F58A4B') + nig(24, '#E8505B') + G('translate(126 0)', brisket) + bowl(-126) + bowl(0) + bowl(126) + '</svg>'
def congregation():
    b = lambda k, name: f'<button type="button" class="sup1 s1-{k}" aria-label="{name}">{CULT[k]()}<b lang="zh" aria-hidden="true">对不起。</b></button>'
    return f'<div class="cult1"><div class="god1">{leader()}<b lang="zh" aria-hidden="true">没关系。</b>{gifts()}{b("cockatoo", "Cockatoo")}</div>' + b('horse', 'Draught horse') + b('donkey', 'Donkey') + b('goose', 'Goose') + b('porcupine', 'Porcupine') + '</div>'
def peeker(i):
    """Now and then somebody is standing on a post."""
    k = [None, 'goose', None, 'donkey', 'porcupine', None, 'horse', None, 'cockatoo'][i % 9]; return f'<div class="pk1{" l" if i % 2 else ""}" aria-hidden="true">{CULT[k]()}</div>' if k else ''

def outside():
    q = random.Random(4); tiles = ''; y, h, j = 452, 26, 0
    while y < 900:
        w = h * 2.5; x = -60 - (w / 2 if j % 2 else 0)
        while x < 1640: ww = w * q.uniform(.75, 1.25); tiles += Q(f'M{x:.0f} {y:.0f}H{x + ww:.0f}V{y + h * .8:.0f}Q{x + ww / 2:.0f} {y + h * 1.25:.0f} {x:.0f} {y + h * .8:.0f}Z', q.choice(['#7D5A66', '#6E4D5B', '#8A6570', '#754F5E']), 4); x += ww
        y += h * .92; h *= 1.17; j += 1
    cloud = lambda x, y, k: G(f'translate({x} {y}) scale({k})', Q('M-90 20C-120 16 -116 -22 -84 -20C-80 -54 -30 -58 -18 -34C0 -62 50 -52 52 -22C86 -34 112 6 84 20Z', '#FFF8EA'))
    lad = Q('M684 910L738 146H758L706 910ZM916 910L862 146H842L894 910Z', '#C9D3DA') + ''.join(Q(f'M{704 + (900 - y) * .064:.0f} {y}H{896 - (900 - y) * .064:.0f}V{y + 17}H{704 + (900 - y) * .064:.0f}Z', '#E9EEF0', 5) for y in range(196, 900, 78))
    crowd = ''.join(f'<div class="bye1 y1-{k}">{CULT[k]()}</div>' for k in ('horse', 'donkey', 'goose', 'porcupine'))
    return '<svg class="out1" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="o1s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E9BD6"/><stop offset=".55" stop-color="#C9ECF2"/></linearGradient></defs>' + R(0, 0, 1600, 900, 'url(#o1s)') + G('', cloud(260, 200, 1.4), cloud(1280, 270, 1.7), cloud(1060, 110, .8), c='cl1') + tiles[:0] + Q('M604 460V100Q604 78 580 78H566V96H584V460Z', '#6B747A', 5) + Q('M526 62H568V112H526Q512 88 526 62Z', '#FFE27A', 5) + G('', R(-10, 440, 1620, 470, INK), tiles) + Q('M-10 436H1610V460H-10Z', '#A98290') + Q('M-10 852Q200 826 420 848T900 842T1610 850V910H-10Z', '#FFFFFF') + lad + '</svg>' + f'<div class="climb1">{leader(False)}</div>' + crowd
def leaf(right):
    """One half of the yellow door in the lab, eight panes."""
    bars = [(168, 0, 14, 900)] + [(0, y, 400, 12) for y in (142, 350, 560, 768)] + [(0, 0, 400, 16), (0, 884, 400, 16)] + ([(360, 0, 40, 900), (0, 0, 16, 900)] if not right else [(0, 0, 40, 900), (384, 0, 16, 900)])
    under = ''.join(R(x - 4, y - 4, w + 8, h + 8, INK) for x, y, w, h in bars); top = ''.join(R(x, y, w, h, '#E9BE55') for x, y, w, h in bars) + ''.join(R(x, y, 4 if h > w else w, h if h > w else 4, '#FFDF8E') for x, y, w, h in bars)
    push = Q(f'M{120 if not right else 40} 452H{360 if not right else 280}V464H{120 if not right else 40}Z', '#D2A23C', 5) + Q(f'M{160 if not right else 112} 436H{288 if not right else 240}V482H{160 if not right else 112}Z', '#FFDF8E', 5)
    lock = G('translate(380 382)', G('', C(0, 0, 16, INK), C(0, 0, 12, '#C9D3DA'), R(-2, -7, 4, 14, INK), c='lock1')) if not right else ''
    return f'<svg viewBox="0 0 400 900" preserveAspectRatio="none" aria-hidden="true">{P("M40 0L190 0L0 420V90Z", "#FFF", chr(111) + "pacity=" + chr(34) + ".16" + chr(34))}{under}{top}{push}{lock}</svg>'

def cover():
    ring = G('translate(150 330) scale(.29 .1)', C(0, 0, 560, '#5B1530'), f'<circle r="540" fill="none" stroke="{RED}" stroke-width="22"/><circle r="430" fill="none" stroke="{RED}" stroke-width="14"/>', L(''.join(f'M{430 * math.cos(math.radians(a)):.0f} {430 * math.sin(math.radians(a)):.0f}L{430 * math.cos(math.radians(a + 135)):.0f} {430 * math.sin(math.radians(a + 135)):.0f}' for a in range(0, 360, 45)), RED, 14))
    put = lambda svg, x, y, w, h: svg.replace('<svg class="ldr1"', f'<svg x="{x}" y="{y}" width="{w}" height="{h}"').replace('<svg class="fol1"', f'<svg x="{x}" y="{y}" width="{w}" height="{h}"')
    return '<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="c1s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#190B1E"/><stop offset=".75" stop-color="#9A1B32"/></linearGradient></defs>' + R(0, 0, 300, 400, 'url(#c1s)') + tree(20, 330, .5, '#2C1A35', '#5A1730') + tree(284, 330, .5, '#2C1A35', '#5A1730') + R(0, 306, 300, 100, '#2E1838') + ring + put(leader(), 60, 152, 180, 176) + put(horse(), 8, 262, 72, 95) + put(goose(), 220, 262, 72, 95) + '</svg>'
