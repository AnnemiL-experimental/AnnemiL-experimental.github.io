"""May 2023: the dream of the 28th. A school band seen from behind, playing one place after another; the microphone in the middle stands empty until the last one."""
import json, math, os, random, re, subprocess, tempfile
from sep25 import P, L, R, C, E, G
SKIN, HAIR, BLUE, DEEP, WHITE, SHADE, RED = '#EBC3A2', '#1D181A', '#2F5FA8', '#234A86', '#F2F1EA', '#CFD2CF', '#C8383A'
W, H, EDGE = 1600, 900, 694

# ─── the band, from behind. Feet at 0 0, about 330 tall ───
def leg(s, foot): return P(f'M{4 * s} -172L{44 * s} -168Q{52 * s} -90 {(foot + 15) * s} -14H{(foot - 19) * s}Q{14 * s} -90 {2 * s} -150Z', BLUE if s > 0 else DEEP) + L(f'M{44 * s} -166Q{51 * s} -90 {(foot + 13) * s} -18', WHITE, 5) + P(f'M{(foot - 20) * s} -14H{(foot + 17) * s}L{(foot + 19) * s} 0H{(foot - 22) * s}Z', WHITE) + P(f'M{(foot - 22) * s} -3H{(foot + 19) * s}V2H{(foot - 22) * s}Z', SHADE)
def jacket(): return (P('M-50 -266Q-28 -280 0 -280T50 -266Q56 -210 47 -148Q0 -140 -47 -148Q-56 -210 -50 -266Z', BLUE) + P('M-50 -266Q-28 -280 0 -280T50 -266L51 -226Q0 -208 -51 -226Z', WHITE) + L('M-51 -224Q0 -206 51 -224', RED, 4) + P('M12 -207Q34 -212 51 -221Q55 -190 47 -148Q30 -144 14 -144Q24 -176 12 -207Z', DEEP) + P('M-48 -158Q0 -149 48 -158L47 -146Q0 -137 -47 -146Z', '#1D3D70') + P('M-17 -290H17L20 -272Q0 -264 -20 -272Z', WHITE) + L('M-19 -273Q0 -266 19 -273', SHADE, 2.5))
def sleeve(d, hand=None, w=25):
    s = L(d, WHITE, w) + L(d, RED, 3, 'opacity=".9"')
    return s + (E(*hand, 9, 11, SKIN) if hand else '')
def neck(): return P('M-11 -300H11V-276Q0 -270 -11 -276Z', '#D9AC88')
def short(f, seed=1):
    q = random.Random(seed); s = E(0, -316, 24, 27, f) + P('M-24 -318Q-26 -300 -18 -288Q-10 -294 0 -290T18 -288Q26 -300 24 -318Z', f) + E(-24, -309, 5, 8, SKIN) + E(24, -309, 5, 8, SKIN)
    return s + ''.join(L(f'M{x} {-340 + abs(x) * .3:.0f}q{q.randint(-8, 8)} {q.randint(12, 20)} {q.randint(-5, 5)} {q.randint(26, 36)}', '#FFFFFF', 1.6, 'opacity=".12"') for x in range(-16, 18, 6))
def bun(f): return short(f, 4) + C(0, -346, 12, f) + L('M-8 -337Q0 -333 8 -337', '#E9B44C', 4)
def bob_(f): return E(-24, -306, 4, 7, SKIN) + P('M-27 -312Q-28 -344 0 -345Q28 -344 27 -312L29 -280Q14 -272 0 -275T-29 -280Z', f) + ''.join(L(f'M{x} -340Q{x * 1.5:.0f} -310 {x * 1.55:.0f} -283', '#FFFFFF', 1.6, 'opacity=".12"') for x in (-14, -7, 0, 7, 14))
def tail(f): return short(f, 9) + P('M-8 -330Q0 -338 8 -330Q20 -300 14 -262Q8 -236 -2 -230Q-12 -250 -13 -276Q-14 -306 -8 -330Z', f) + L('M-8 -327Q0 -323 8 -327', '#D9576A', 5) + ''.join(L(f'M{x} -324Q{x * 2} -290 {x * 1.3:.0f} -250', '#FFFFFF', 1.6, 'opacity=".13"') for x in (-5, 0, 6))

def guitarist():
    neck_ = L('M-20 -196L-168 -262', '#8A5A34', 9) + L('M-20 -198L-166 -264', '#D9C9A0', 2) + P('M-160 -268L-196 -286L-200 -272L-166 -256Z', '#8A5A34') + ''.join(C(-172 - i * 8, -281 - i * 3, 3, '#D9DCDD') for i in range(3))
    body = P('M34 -206Q70 -204 84 -182Q92 -150 66 -138Q40 -132 24 -150Z', '#C8442E') + P('M66 -198Q86 -190 88 -172L74 -160Z', '#8E2A1C')
    return neck_ + body + leg(-1, 40) + leg(1, 40) + sleeve('M-46 -252Q-76 -232 -96 -228', (-104, -232)) + jacket() + L('M-34 -273L46 -162', '#26272C', 8) + sleeve('M46 -252Q74 -222 62 -176') + E(56, -168, 9, 10, SKIN) + neck() + short('#2A2024')
def bassist():
    neck_ = L('M-10 -186L-196 -236', '#3A2A20', 10) + L('M-10 -189L-194 -239', '#D9C9A0', 2) + P('M-188 -242L-232 -260L-238 -244L-192 -228Z', '#E9D9B4') + ''.join(C(-204 - i * 9, -254 - i * 3, 3.6, '#A9AEB0') for i in range(3))
    body = P('M30 -196Q68 -200 88 -176Q96 -140 66 -128Q36 -124 22 -142Z', '#E9D9B4') + P('M70 -192Q92 -178 91 -158L76 -148Z', '#C9B27E')
    return neck_ + body + leg(-1, 34) + leg(1, 46) + sleeve('M-46 -252Q-84 -226 -112 -214', (-120, -216)) + jacket() + L('M-34 -273L46 -156', '#7A2E2A', 9) + sleeve('M46 -252Q78 -216 64 -168') + E(58, -160, 9, 10, SKIN) + neck() + tail('#1F1B22')
def keys():
    stand = L('M-120 0L110 -160M-110 -160L120 0', '#3A3D44', 8) + L('M-136 0H-104M104 0H136', '#3A3D44', 8)
    board = P('M-182 -176H182L190 -150H-190Z', '#23252B') + P('M-190 -150H190V-134H-190Z', '#15161A') + ''.join(R(x, -172, 9, 15, '#F4F1E6', 1) for x in range(-172, 172, 11)) + ''.join(R(x + 7, -172, 6, 9, '#1A1B20') for i, x in enumerate(range(-172, 168, 11)) if i % 7 not in (2, 6)) + ''.join(C(x, -142, 3, f) for x, f in ((-168, '#E5483E'), (-154, '#F2C24B'), (150, '#4FB37A'), (166, '#E5483E')))
    return stand + board + leg(-1, 32) + leg(1, 32) + jacket() + sleeve('M-46 -252Q-78 -214 -88 -178', (-90, -168)) + sleeve('M46 -252Q78 -214 88 -178', (90, -168)) + neck() + bob_('#2B2126')
def drummer():
    cym = lambda x, y, a, t: L(f'M{x} {y}V60', '#8E9296', 4) + E(x, y, a, a * .17, '#B98A2E', f'transform="rotate({t} {x} {y})"') + E(x, y - 2, a * .96, a * .13, '#E6BE5A', f'transform="rotate({t} {x} {y})"') + E(x, y - 5, a * .2, a * .07, '#F6DE98', f'transform="rotate({t} {x} {y})"')
    tom = lambda x, y, a, h, f='#B02A34', d='#7E1B26': P(f'M{x - a} {y}V{y + h}A{a} {a * .28:.0f} 0 0 0 {x + a} {y + h}V{y}Z', f) + P(f'M{x + a * .5:.0f} {y}V{y + h + 6}L{x + a} {y + h}V{y}Z', d) + E(x, y, a, a * .28, '#D9DCDD') + E(x, y - 2, a * .92, a * .23, '#F6F4EC') + ''.join(L(f'M{x + u * a:.0f} {y + 12}V{y + h - 4}', '#D9DCDD', 3) for u in (-.8, -.3, .3, .8))
    back = cym(-190, -196, 74, -8) + cym(176, -214, 82, 9) + tom(-66, -120, 46, 50) + tom(48, -124, 48, 52) + cym(-150, -112, 52, 0) + L('M-150 -106V60', '#8E9296', 4) + tom(150, -56, 62, 110) + tom(-130, -40, 48, 34, '#D9DCDD', '#A9AEB2')
    man = P('M-60 70Q-66 -40 -48 -92Q-26 -106 0 -106T48 -92Q66 -40 60 70Z', BLUE) + P('M-48 -92Q-26 -106 0 -106T48 -92L56 -48Q0 -30 -56 -48Z', WHITE) + L('M-56 -46Q0 -28 56 -46', RED, 4) + P('M20 -34Q42 -38 56 -44L62 70H22Q34 10 20 -34Z', DEEP)
    return back + man + G('translate(0 174)', neck(), short('#30241F', 6))
def stick(): return L('M0 0L-54 -74', '#E9D3A6', 5) + C(-55, -76, 4.5, '#E9D3A6')
def drumarm(s): return sleeve(f'M{46 * s} -82Q{88 * s} -56 {92 * s} -92', (92 * s, -102))

def me(arm=False):
    """Long black hair to the waist; the same school tracksuit as everybody."""
    q = random.Random(28)
    locks = (P('M-28 -308Q-33 -350 0 -350Q33 -350 28 -308Q30 -284 39 -256Q46 -222 38 -190Q36 -174 28 -164Q27 -178 24 -186Q22 -164 10 -150Q8 -166 5 -174Q0 -154 -10 -146Q-12 -162 -14 -172Q-20 -158 -30 -154Q-30 -170 -33 -180Q-45 -206 -40 -248Q-31 -282 -28 -308Z', HAIR)
             + L('M37 -236Q48 -214 45 -186M-39 -230Q-48 -206 -44 -180', HAIR, 2.6) + L('M-3 -349Q-1 -330 -4 -300', '#0F0C0E', 2))
    shine = ''.join(L(f'M{x * .4:.0f} -346Q{x * 1.02:.0f} -318 {x * .98:.0f} -284T{x * 1.22 + q.uniform(-2, 2):.0f} {-190 + q.uniform(-10, 16):.0f}', c_, w_, f'opacity="{o}"') for x, c_, w_, o in ((-26, '#4A3F46', 1.6, .8), (-20, '#5B4E56', 1.4, .6), (-15, '#4A3F46', 2.2, .9), (-9, '#5B4E56', 1.2, .7), (6, '#4A3F46', 1.4, .7), (12, '#5B4E56', 2, .8), (17, '#4A3F46', 1.4, .8), (24, '#5B4E56', 1.6, .6)))
    return G('scale(.93 1)', leg(-1, 32), leg(1, 36)) + sleeve('M-40 -250Q-68 -226 -74 -204Q-62 -200 -40 -218', None, 22) + G('scale(.87 1)', jacket()) + neck() + locks + shine
def arm(): return E(0, 0, 13, 13, WHITE) + sleeve('M0 0Q13 42 5 86', None, 22) + P('M-5 94Q-6 112 0 122Q3 126 5 122L8 124Q12 124 12 118Q17 108 15 94Z', SKIN)
def mic(): return E(0, 0, 34, 8, '#101114') + E(0, -3, 32, 7, '#33363D') + L('M0 -4V-262', '#8E9296', 5) + L('M-1.500 -4V-262', '#D9DCDD', 1.500) + R(-6, -140, 12, 22, '#26272C', 3) + L('M0 -262L-4 -276', '#26272C', 9) + P('M-10 -276L-2 -274L-2 -300L-14 -300Z', '#1A1B20') + C(-9, -306, 11, '#A9AEB2') + ''.join(L(f'M{-18 + i * 4} -314V-298', '#6E7378', 1) for i in range(5)) + L('M-19 -304H1', '#5B6068', 3)
def lamp(): return E(0, 0, 40, 9, '#0C0D10') + L('M0 -2V-196', '#6E7378', 5) + R(-8, -214, 16, 20, '#3A3D44', 3) + ''.join(L(f'M{x} -212Q{x * 2.3:.0f} -238 {x * .9:.0f} -262', '#8E9296', 2) for x in (-9, 0, 9)) + E(0, -236, 12, 15, '#FFF1C0') + E(0, -236, 7, 9, '#FFFFFF')

def floor(more=True):
    s = R(0, EDGE, W, H - EDGE, '#25222A') + R(0, EDGE, W, 9, '#5A535E') + R(0, EDGE + 9, W, 5, '#17151B')
    s += ''.join(L(f'M{800 + (x - 800) * .62:.0f} {EDGE + 14}L{800 + (x - 800) * 1.25:.0f} 900', '#19171D', 2.4) for x in range(-560, 2200, 92))
    q = random.Random(3); s += ''.join(L(f'M{x} {y}h{w}', '#3A3540', 1.6, 'opacity=".7"') for _ in range(120) for x, y, w in ((q.randint(0, 1580), q.randint(716, 896), q.randint(8, 60)),))
    s += L('M620 900Q700 820 860 846T1090 790Q1130 764 1046 748', '#0E0D11', 6) + L('M1500 900Q1430 780 1300 800T1160 742', '#0E0D11', 5) + L('M760 760Q860 730 930 742', '#0E0D11', 5)
    cross = lambda x, y, f: G(f'translate({x} {y})', L('M-15 -5L15 5M-17 5L17 -5', f, 5)); s += cross(1040, 772, '#F2E24B') + cross(804, 806, '#4FB3C8') + cross(1300, 806, '#E5577A')
    wedge = lambda x, f: G(f'translate({x} {EDGE + 34}) scale({f} 1)', P('M-62 0L-46 -40H52L64 0Z', '#17161A'), P('M-54 -4L-40 -35H46L56 -4Z', '#35323B'), ''.join(L(f'M{-48 + i * 12} -6L{-37 + i * 10} -33', '#211F26', 3) for i in range(9)))
    s += wedge(930, 1) + wedge(1168, -1) + wedge(712, 1) + wedge(1420, -1)
    pedals = R(760, 826, 112, 26, '#121115', 3) + ''.join(R(766 + i * 27, 819, 21, 24, f, 3) + C(776 + i * 27, 825, 3, '#F4F1E6') for i, f in enumerate(('#D8562F', '#3E8A7A', '#E9B44C', '#5B6FB5')))
    return s + (pedals if more else '')
def truss():
    s = L('M0 -26H1600M0 14H1600', '#4A4D55', 7) + ''.join(L(f'M{x} -26L{x + 40} 14L{x + 80} -26', '#3A3D44', 4) for x in range(0, 1600, 80))
    return s + ''.join(G(f'translate({x} 20)', L('M0 -6V10', '#26272C', 6), P('M-17 8H17L22 46H-22Z', '#17181C'), E(0, 46, 22, 6, '#3A3D44'), E(0, 46, 17, 4, f)) for x, f in ((120, '#8A7F5C'), (330, '#8A7F5C'), (560, '#8A7F5C'), (800, '#8A7F5C'), (1040, '#D9CB96'), (1280, '#8A7F5C'), (1500, '#8A7F5C')))

# ─── who is watching ───
def heads(seed, y0, y1, n, tones, s0=1, s1=1.6, up=.25, sk=None):
    """Front-facing people cut off by the stage, drawn from the back row to the front."""
    q = random.Random(seed); ps = sorted(((q.uniform(y0, y1), q.uniform(-20, 1620)) for _ in range(n))); out = ''
    for y, x in ps:
        s = s0 + (s1 - s0) * (y - y0) / max(1, y1 - y0); t = q.choice(tones); f = sk or q.choice(('#E2B794', '#D9A984', '#EBC3A2')); h = q.choice(('#1D181A', '#2A2024', '#3A2A24', '#221C22'))
        a = ''
        if q.random() < up: d = q.choice((-1, 1)); a = L(f'M{13 * d} 8Q{25 * d} -8 {22 * d + q.randint(-6, 6)} -36', t, 9) + C(22 * d, -40, 5.5, f)
        long_ = q.random() < .45
        out += G(f'translate({x:.0f} {y:.0f}) scale({s:.2f})', P('M-24 60Q-26 14 -10 11H10Q26 14 24 60Z', t), a, P('M-14 -6V18H14V-6Z', h) if long_ else '', R(-5, 2, 10, 12, f, 4), E(0, -5, 11, 13, f), P('M-12 -4Q-14 -21 0 -21Q14 -21 12 -4Q7 -14 -1 -13Q-8 -12 -12 -4Z', h))
    return out
def crowd_dark(): return heads(5, 640, 712, 86, ('#2A1418', '#35181C', '#240F16', '#3E1C20'), 1.5, 2.2, .5, '#5E2A2A')
def crowd_dusk(): return heads(9, 636, 706, 74, ('#5B4A66', '#7A4A54', '#3E4A66', '#8A5A4A', '#4A3E5A'), 1.1, 1.8, .4, '#C98E74')
def crowd_gala(): return heads(12, 650, 712, 92, ('#1E2246', '#2A2450', '#34203F', '#191C3A'), 1.4, 2, .5, '#8A6A7E')
def brollies():
    q = random.Random(21); out = ''; fs = ['#D8432E', '#E9B44C', '#3E8A9A', '#5B6FB5', '#D9576A', '#4F8A5B', '#F2EFE4', '#26304A', '#8E6AA8']
    for y, x in sorted((q.uniform(590, 706), q.uniform(-20, 1620)) for _ in range(74)):
        s = .8 + (y - 590) / 116 * .9; f = q.choice(fs); t = q.randint(-9, 9)
        out += G(f'translate({x:.0f} {y:.0f}) scale({s:.2f}) rotate({t})', P('M-22 70Q-24 24 -9 20H9Q24 24 22 70Z', '#2C4A7E'), E(0, 8, 10, 12, '#C99A7C'), P('M-11 8Q-12 -7 0 -7Q12 -7 11 8Q0 -2 -11 8Z', '#17141A'), L('M9 26V-26', '#A9AEB2', 2), P('M-46 -16Q-40 -54 2 -56Q44 -54 50 -16Q42 -24 34 -16Q26 -24 18 -16Q10 -24 2 -16Q-6 -24 -14 -16Q-22 -24 -30 -16Q-38 -24 -46 -16Z', f), P('M2 -56Q44 -54 50 -16Q42 -24 34 -16Q30 -44 2 -56Z', '#000', 'opacity=".18"'), L('M2 -56Q-12 -40 -14 -17M2 -56Q-26 -46 -30 -17M2 -56Q14 -40 18 -17', '#000', 1.2, 'opacity=".25"'))
    return out

# ─── the places, painted on cloth ───
def grad(i, *st): return f'<linearGradient id="{i}" x2="0" y2="1">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</linearGradient>'
def school():
    """The back wall of a classroom after the last lesson: the other blackboard, the one the pupils draw."""
    q = random.Random(17); s = R(0, 0, W, 760, '#F0E2BF') + R(0, 430, W, 330, '#8FB59A') + R(0, 424, W, 8, '#5E8A72')
    s += R(0, 0, W, 66, '#E3D2A8') + ''.join(R(x, 40, 210, 11, '#FFFBEA', 4) + R(x + 6, 32, 198, 9, '#B9AE8E') for x in (330, 860, 1330))
    fan = lambda x: L(f'M{x} 0V92', '#8E9296', 5) + E(x, 98, 20, 9, '#D9DCDD') + ''.join(P(f'M{x} 96L{x + a} {96 + b}L{x + a * 1.02:.0f} {106 + b}L{x} 103Z', '#C3C8C6') for a, b in ((-104, -9), (98, -14), (18, 16)))
    # windows and the low sun
    win = lambda x: R(x - 8, 92, 226, 300, '#C99A5A') + R(x, 100, 210, 284, 'url(#evening)') + C(x + 130, 268, 24, '#FFF3C4') + P(f'M{x} 330Q{x + 60} 300 {x + 110} 318T{x + 210} 306V384H{x}Z', '#8E7A5E') + ''.join(R(x + 14 + i * 34, 330 - (i * 23) % 40, 26, 70, '#7A6652') for i in range(6)) + R(x + 100, 100, 9, 284, '#C99A5A') + R(x, 196, 210, 8, '#C99A5A') + P(f'M{x - 14} 84h64q-10 130 -30 306h-34Z', '#E9F0DC', 'opacity=".9"') + P(f'M{x + 224} 84h-50q8 130 26 306h24Z', '#E9F0DC', 'opacity=".9"')
    s += win(40) + win(312)
    # the board
    bx, by, bw, bh = 640, 128, 690, 270
    s += R(bx - 12, by - 12, bw + 24, bh + 24, '#A8743C', 3) + R(bx, by, bw, bh, '#2F5A48') + ''.join(E(q.randint(bx + 60, bx + bw - 60), q.randint(by + 40, by + bh - 40), q.randint(40, 90), q.randint(8, 20), '#FFFFFF', 'opacity=".045"') for _ in range(14))
    chalk = lambda d, f, w=2.6: L(d, f, w, 'opacity=".9"')
    s += ''.join(chalk(f'M{bx + 14 + i * 24} {y}q6 -9 12 0t12 0', f, 3) for i in range(27) for y, f in ((by + 16, '#F3B7C6'), (by + bh - 12, '#F6DE8E')))
    fl = lambda x, y, r_, f: ''.join(chalk(f'M{x} {y}Q{x + r_ * math.cos(a - .5):.0f} {y + r_ * math.sin(a - .5):.0f} {x + r_ * 1.2 * math.cos(a):.0f} {y + r_ * 1.2 * math.sin(a):.0f}Q{x + r_ * math.cos(a + .5):.0f} {y + r_ * math.sin(a + .5):.0f} {x} {y}', f) for a in [i * math.pi / 3 for i in range(6)]) + C(x, y, 5, '#F6DE8E')
    s += fl(690, 190, 26, '#F3B7C6') + fl(736, 238, 18, '#F7F5EA') + chalk('M690 206Q696 290 722 366M734 256Q730 310 722 366M706 290Q680 280 672 262M720 320Q744 312 752 292', '#A9D9A0', 3) + fl(1282, 348, 22, '#F6DE8E')
    s += ''.join(chalk(f'M{x} {y}' + ''.join(f'q{q.randint(3, 6)} {q.choice((-6, 6, -4))} {q.randint(8, 12)} 0' for _ in range(n)), '#EDEFE2', 2) for x, y0, n, m in ((790, 180, 15, 9), (1130, 180, 11, 6)) for y in range(y0, y0 + m * 21, 21))
    # chalk guitar and a sun, by whoever had the coloured box
    s += G('translate(1040 268) rotate(-32)', chalk('M-18 0Q-46 6 -40 34Q-34 60 0 58Q34 60 40 34Q46 6 18 0Q26 -20 12 -30H-12Q-26 -20 -18 0Z', '#F2A65E', 3.4), chalk('M0 20m-10 0a10 10 0 1 0 20 0a10 10 0 1 0 -20 0', '#F7F5EA'), chalk('M-5 -30V-96H5V-30M-8 -96H8V-114H-8Z', '#F2A65E', 3), chalk('M-2 46V-96M2 46V-96', '#F7F5EA', 1.3)) + G('translate(1220 210)', C(0, 0, 19, 'none', 'stroke="#F6DE8E" stroke-width="3"'), ''.join(chalk(f'M{27 * math.cos(a):.0f} {27 * math.sin(a):.0f}L{39 * math.cos(a):.0f} {39 * math.sin(a):.0f}', '#F6DE8E', 3) for a in [i * math.pi / 5 for i in range(10)]))
    # door, brooms, the water cooler
    s += R(1408, 150, 150, 610, '#9A6A3A') + R(1418, 160, 130, 600, '#B9824A') + R(1436, 190, 94, 130, '#D9E6DC') + C(1430, 450, 7, '#E9DDBE') + G('translate(1366 430)', L('M0 0L10 230', '#C99A5A', 6), P('M-6 210H28L36 276H-10Z', '#E3C06E'))
    s += fan(560) + fan(1380)
    s += P('M0 432L620 432L980 760H120Z', '#FFE9A8', 'opacity=".2"')
    # desks, book towers, classmates sitting on them
    for row, (y, k_) in enumerate(((520, .8), (596, 1.05), (690, 1.4))):
        for i in range(9):
            x = 40 + i * 200 * k_ + (row % 2) * 60 - row * 120
            if x > 1700: break
            t = G(f'translate({x:.0f} {y}) scale({k_})', R(-66, 0, 132, 13, '#D9A864', 2), R(-66, 11, 132, 5, '#A8743C'), R(-60, 16, 120, 32, '#B9824A'), L('M-58 20V96M58 20V96', '#5E6E72', 6), ''.join(R(-54 + (j * 7) % 5, -9 - j * 9, 50, 9, f, 1) for j, f in enumerate(q.sample(['#D8432E', '#3E6E9A', '#F2EFE4', '#E9B44C', '#4F8A5B', '#7A5A8E', '#F2EFE4'], q.randint(2, 6)))))
            s += t
            if q.random() < .62: s += G(f'translate({x + 34 * k_:.0f} {y + 6}) scale({k_ * 1.05:.2f})', pupil(q))
    return grad('evening', (0, '#F6C98A'), (.6, '#F9DDA4'), (1, '#F2B07A')) + s
def pupil(q):
    h = q.choice(('#1D181A', '#2A2024', '#3A2A24')); up = q.random() < .5; d = q.choice((-1, 1)); lg = q.random() < .5
    return P('M-24 4Q-26 -48 -11 -52H11Q26 -48 24 4Z', BLUE) + P('M-23 -34Q-20 -50 -11 -52H11Q20 -50 23 -34Q0 -26 -23 -34Z', WHITE) + (L(f'M{17 * d} -42Q{34 * d} -58 {30 * d} -88', WHITE, 11) + C(30 * d, -94, 7, SKIN) if up else L(f'M{17 * d} -42Q{30 * d} -20 {14 * d} -4', WHITE, 11)) + (P('M-16 -72V-38H16V-72Z', h) if lg else '') + R(-6, -62, 12, 14, '#D9AC88', 5) + E(0, -72, 14, 16, SKIN) + P('M-15 -70Q-17 -92 0 -92Q17 -92 15 -70Q8 -82 -1 -82Q-10 -80 -15 -70Z', h) + L('M-7 -71v1M6 -71v1', '#2A1A16', 3) + L('M-5 -64Q0 -60 5 -64', '#A8604C', 2)

def ground():
    """The sports ground in a downpour, and everybody still there."""
    q = random.Random(6); s = R(0, 0, W, 760, 'url(#wet)')
    s += ''.join(E(x, y, a, b_, f, 'opacity=".5"') for x, y, a, b_, f in ((300, 60, 420, 60, '#2A3658'), (980, 30, 520, 66, '#222C4C'), (1460, 100, 360, 50, '#2E3B60')))
    b1 = R(560, 210, 860, 330, '#3E4668') + R(544, 196, 892, 18, '#57608A') + R(940, 130, 110, 80, '#3E4668') + C(995, 168, 25, '#F3E9C4') + L('M995 168V152M995 168L1007 174', '#26304A', 3) + ''.join(R(560, 262 + i * 66, 860, 11, '#57608A') for i in range(5))
    s += b1 + ''.join(R(584 + i * 58, 222 + j * 66, 40, 34, q.choice(('#FFD98A', '#FFE9B8', '#59628A', '#59628A', '#4C557C')), 1) for i in range(14) for j in range(5))
    s += R(0, 300, 500, 240, '#333B5C') + ''.join(R(20 + i * 60, 322 + j * 60, 36, 32, q.choice(('#FFD98A', '#4C557C', '#4C557C')), 1) for i in range(8) for j in range(4))
    tree = lambda x, y, r_: ''.join(C(x + dx * r_, y + dy * r_, r_ * .62, f) for dx, dy, f in ((-.6, .1, '#1F3A3E'), (.6, .1, '#1B3338'), (0, -.4, '#27484A'), (0, .2, '#1F3A3E'))) + R(x - 5, y + r_ * .5, 10, 70, '#1A2230')
    s += ''.join(tree(x, 500 + (i % 3) * 8, 46 + (i * 13) % 18) for i, x in enumerate(range(20, 1640, 92)))
    s += R(0, 556, W, 210, '#7A3440') + ''.join(L(f'M0 {y}H1600', '#D9C4C4', 2.4, 'opacity=".6"') for y in (572, 592, 618, 652)) + P('M200 700Q800 610 1500 690V760H200Z', '#2F5A48')
    hoop = lambda x, k_: G(f'translate({x} 556) scale({k_})', L('M0 0V-150L36 -168', '#C9CED6', 8), R(22, -216, 74, 52, '#F2F1EA', 2), L('M22 -216H96V-164H22Z', RED, 4), E(60, -160, 17, 5, 'none', 'stroke="#E5703A" stroke-width="4"'), L('M46 -158L52 -134M60 -156V-134M74 -158L68 -134', '#F2F1EA', 1.6))
    s += hoop(1440, 1) + hoop(210, .9)
    tower = lambda x: L(f'M{x} 560V110', '#8E96A8', 8) + R(x - 50, 74, 100, 46, '#4A5268', 4) + ''.join(E(x - 32 + i * 21, 86 + j * 20, 8, 7, '#FFFBE6') for i in range(4) for j in range(2))
    s += tower(486) + tower(1500) + ''.join(P(f'M{x - 44} 118L{x - d} 700H{x + e_}L{x + 44} 118Z', '#EAF2FF', 'opacity=".09"') for x, d, e_ in ((486, 260, 640), (1500, 760, 200)))
    return grad('wet', (0, '#141B34'), (.7, '#33406A')) + s

def basement():
    """A small place with a low ceiling. Bottles at the back, everything red."""
    q = random.Random(8); s = R(0, 0, W, 760, '#4A151C')
    for j in range(18): s += ''.join(R(x + (j % 2) * 34 - 34, 60 + j * 27, 64, 23, q.choice(('#5E1C22', '#67212A', '#551820', '#702A2C')), 2) for x in range(0, 1660, 68))
    s += R(0, 0, W, 66, '#1E0B10') + L('M0 44H1600', '#5B2A2A', 15) + L('M0 40H1600', '#7E3F38', 3) + L('M0 78H700Q720 78 720 98V230', '#3E1A1C', 9) + ''.join(R(x, 34, 12, 22, '#3A1518') for x in range(80, 1600, 210))
    # the bar
    s += R(840, 190, 560, 300, '#2A0E12') + ''.join(R(852, y, 536, 8, '#9A5A34') + P(f'M852 {y}H1388V{y - 70}H852Z', '#FFB25E', 'opacity=".2"') for y in (270, 352, 434))
    for y in (270, 352, 434):
        x = 864
        while x < 1370:
            w = q.choice((14, 17, 20)); h_ = q.randint(38, 60); f = q.choice(('#4F8A5B', '#C98A2E', '#D8562F', '#E9D9B4', '#3E6E7A', '#8E2A3C')); s += P(f'M{x} {y}V{y - h_ * .62:.0f}Q{x} {y - h_ * .72:.0f} {x + w * .33:.0f} {y - h_ * .78:.0f}V{y - h_}H{x + w * .67:.0f}V{y - h_ * .78:.0f}Q{x + w} {y - h_ * .72:.0f} {x + w} {y - h_ * .62:.0f}V{y}Z', f) + R(x + 2, y - h_ * .42, w - 4, 11, '#F6EBD0', 0, 'opacity=".75"'); x += w + q.randint(4, 12)
    s += R(780, 500, 700, 20, '#B9713A') + R(790, 520, 680, 200, '#4A1E18') + ''.join(L(f'M{x} 380V{400}', '#1A0A0C', 3) for x in ()) + G('translate(1006 500)', P('M-34 0Q-36 -66 -14 -72H14Q36 -66 34 0Z', '#F2EFE4'), P('M-14 -72H14L10 0H-10Z', '#26272C'), R(-7, -88, 14, 20, '#D9A984', 5), E(0, -102, 17, 20, '#E2B794'), P('M-18 -100Q-20 -126 0 -126Q20 -126 18 -100Q10 -114 -2 -113Q-12 -112 -18 -100Z', '#2A2024'), L('M30 -52Q48 -34 40 -14', '#F2EFE4', 13), P('M32 -34H52L49 -6H35Z', '#F6D98A'))
    s += ''.join(L(f'M{x} 0V{y}', '#1A0A0C', 3) + P(f'M{x - 26} {y + 20}Q{x - 24} {y - 6} {x} {y - 8}Q{x + 24} {y - 6} {x + 26} {y + 20}Z', '#E9B44C') + E(x, y + 21, 14, 7, '#FFF3C4') + P(f'M{x - 26} {y + 22}L{x - 110} {y + 260}H{x + 110}L{x + 26} {y + 22}Z', '#FFD98A', 'opacity=".1"') for x, y in ((900, 118), (1120, 132), (1340, 116)))
    # papered wall by the stairs
    s += ''.join(G(f'translate({x} {y}) rotate({t})', R(-w / 2, -h_ / 2, w, h_, f, 1), sh) for x, y, w, h_, t, f, sh in ((110, 210, 110, 150, -3, '#E9D9B4', C(0, -16, 32, '#D8432E') + L('M-38 50H38M-30 60H30', '#2A1A16', 4)), (240, 226, 104, 140, 2, '#26304A', P('M-34 40L0 -44L34 40Z', '#F2C24B') + L('M-30 54H30', '#F2EFE4', 4)), (364, 196, 90, 120, -2, '#D9576A', ''.join(L(f'M-30 {y_}H30', '#F6E9E2', 6) for y_ in range(-36, 40, 18))), (150, 392, 124, 90, 1, '#3E6E7A', E(0, 0, 40, 24, '#F2EFE4') + C(0, 0, 13, '#26272C')), (300, 384, 96, 128, -4, '#F2EFE4', L('M-24 -36Q40 -10 -10 10T24 46', '#26272C', 7)), (640, 300, 92, 126, 3, '#C98A2E', L('M-24 40V-30M0 40V-46M24 40V-18', '#4A151C', 10))))
    return s + R(0, 560, W, 200, '#1A070B', 0, 'opacity=".55"')

def field():
    """Somewhere with nothing round it. People came in their own cars."""
    q = random.Random(4); s = R(0, 0, W, 760, 'url(#dusk)') + C(1230, 468, 58, '#FFF1C0') + C(1230, 468, 92, '#FFE3A0', 'opacity=".28"')
    s += ''.join(E(x, y, a, b_, f, f'opacity="{o}"') for x, y, a, b_, f, o in ((300, 150, 330, 17, '#F2A07A', .7), (820, 210, 420, 14, '#F9C08A', .7), (1300, 130, 300, 18, '#D9788A', .55), (1080, 300, 340, 10, '#FFE0A4', .8), (420, 320, 280, 10, '#F9C08A', .7), (1500, 262, 220, 9, '#FFD9A0', .7)))
    s += P('M0 520Q180 430 380 486T800 470T1200 500T1600 452V600H0Z', '#8A5A78') + P('M0 548Q260 480 520 530T1040 520T1600 516V640H0Z', '#6B4A68')
    mill = lambda x, y, k_, a: G(f'translate({x} {y}) scale({k_})', P('M-5 0L-2 -190H2L5 0Z', '#F6E3D0'), G(f'translate(0 -190) rotate({a})', *(G(f'rotate({t})', P('M-3 0Q-9 -40 0 -104Q5 -40 3 0Z', '#FFF3E2')) for t in (0, 120, 240))), C(0, -190, 6, '#E9CDB4'))
    s += mill(140, 500, 1, 14) + mill(300, 484, .8, 50) + mill(590, 486, 1.15, 80) + mill(900, 476, .7, 33) + mill(1420, 486, 1.1, 100) + mill(1540, 470, .75, 5)
    s += P('M0 566Q400 540 800 562T1600 552V760H0Z', '#5B5A3E') + ''.join(L(f'M{x} {y}l{q.randint(-5, 5)} -{q.randint(8, 20)}', q.choice(('#7E7A4A', '#8E8A52', '#4A4A34')), 2) for _ in range(420) for x, y in ((q.randint(0, 1600), q.randint(568, 700)),))
    car = lambda x, k_, f, d: G(f'translate({x} 596) scale({k_})', E(0, 3, 74, 7, '#2E2A2A', 'opacity=".5"'), P('M-66 -8Q-70 -34 -46 -36L-34 -58Q-30 -64 -20 -64H20Q30 -64 34 -58L46 -36Q70 -34 66 -8Z', f), P('M-38 -38L-28 -56H28L38 -38Z', '#33304A'), P('M-66 -12H66V-2H-66Z', d), C(-46, -22, 10, '#FFF6D0'), C(46, -22, 10, '#FFF6D0'), R(-22, -24, 44, 9, d, 3), R(-60, -4, 20, 12, '#17161A', 3), R(40, -4, 20, 12, '#17161A', 3))
    s += ''.join(car(x, k_, f, d) for x, k_, f, d in ((90, .9, '#4F7A8A', '#345666'), (270, .82, '#E9DDBE', '#B9AE8E'), (450, .92, '#A83A34', '#74231F'), (640, .84, '#3E4A66', '#262F46'), (830, .95, '#E9B44C', '#A87A24'), (1020, .84, '#F2EFE4', '#C3BFB0'), (1210, .92, '#5B7A5A', '#3E5640'), (1390, .86, '#7A5A8E', '#54406A'), (1560, .9, '#D8743E', '#9A4A24')))
    s += ''.join(E(x + dx, 574, 40, 15, '#FFF3C4', 'opacity=".3"') for x in (90, 270, 450, 640, 830, 1020, 1210, 1390, 1560) for dx in (-41, 41))
    fl = ['#D8432E', '#F2C24B', '#F2EFE4', '#3E8A9A', '#D9576A']
    for a, c_, b_, dip in (((-20, 130), (420, 230), (800, 96), 90), ((800, 96), (1240, 236), (1620, 120), 90)):
        pt = lambda t: tuple((1 - t) ** 2 * a[i] + 2 * t * (1 - t) * c_[i] + t * t * b_[i] for i in (0, 1)); s += L(f'M{a[0]} {a[1]}Q{c_[0]} {c_[1]} {b_[0]} {b_[1]}', '#5B3A4A', 3)
        for i in range(1, 22): x, y = pt(i / 22); s += P(f'M{x - 14:.0f} {y:.0f}H{x + 14:.0f}L{x:.0f} {y + 32:.0f}Z', fl[i % 5])
    return grad('dusk', (0, '#5A4A86'), (.35, '#C46A7E'), (.62, '#F6A66E'), (1, '#FFD9A0')) + s

def house():
    """An old hall with everybody gone home."""
    s = R(0, 0, W, 760, '#0D0E16') + P('M0 250Q800 330 1600 250V318Q800 398 0 318Z', '#1C1B26') + P('M0 250Q800 330 1600 250V260Q800 340 0 260Z', '#34303E') + ''.join(R(x, 288 + 26 * math.sin(math.pi * x / 1600), 28, 24, '#17161F', 3) for x in range(30, 1600, 64))
    s += ''.join(P(f'M{x} 60V240Q{x + 40} 262 {x + 80} 240V60Q{x + 40} 34 {x} 60Z', '#12131D') for x in range(60, 1600, 210)) + R(1010, 420, 62, 96, '#17161F') + R(1000, 402, 82, 16, '#1E2A26', 2)
    for j in range(8):
        y, k_ = 470 + j * 31 + j * j * 1.6, .62 + j * .15
        for i in range(-15, 16):
            x = 800 + i * 84 * k_; yy = y - 22 * (1 - (i / 15) ** 2)
            if -60 < x < 1660: s += P(f'M{x - 33 * k_:.0f} {yy + 60 * k_:.0f}V{yy + 12 * k_:.0f}Q{x - 33 * k_:.0f} {yy:.0f} {x - 20 * k_:.0f} {yy:.0f}H{x + 20 * k_:.0f}Q{x + 33 * k_:.0f} {yy:.0f} {x + 33 * k_:.0f} {yy + 12 * k_:.0f}V{yy + 60 * k_:.0f}Z', f'rgb({28 + j * 5},{16 + j * 2},{24 + j * 3})') + L(f'M{x - 20 * k_:.0f} {yy + 2 * k_:.0f}H{x + 20 * k_:.0f}', f'rgb({52 + j * 8},{30 + j * 4},{40 + j * 4})', 2.4)
    return s

SEATS = []
def studio():
    """New Year's Eve, live. The clock at the back is drawn by band.js."""
    q = random.Random(31); s = R(0, 0, W, 760, 'url(#gala)'); SEATS.clear()
    # the roof
    s += ''.join(L(f'M{800 + (x - 800) * .4:.0f} 0L{x} 120', '#2A2F5E', 5) for x in range(-600, 2300, 120)) + L('M0 58Q800 100 1600 58', '#2A2F5E', 5) + ''.join(C(x, 62 + 34 * math.sin(math.pi * x / 1600), 4, '#CFE0FF') for x in range(20, 1600, 58))
    curve = lambda x, y, d: y + d * (1 - ((x - 1040) / 1100) ** 2)
    for t, (y, f, g_) in enumerate(((210, '#1D2150', '#4A5AC8'), (338, '#1A1E48', '#C84A8E'), (452, '#171A40', '#4AA8C8'))):
        band = lambda y0, y1, f_: P(f'M0 {curve(0, y0, 40):.0f}Q{1040 - 520} {curve(520, y0, 58):.0f} 1040 {y0 + 40}T1600 {curve(1600, y0, 40):.0f}V{y1 + 60}H0Z', f_)
        s += band(y, y + 160, f)
        for j in range(5 if t < 2 else 8):
            yy, n = y + 14 + j * 18, 120
            for i in range(n):
                x = i * 1600 / n + (j % 2) * 7 + q.uniform(-2, 2); Y = curve(x, yy, 40)
                if j < (5 if t < 2 else 8): s += E(round(x, 1), round(Y, 1), 4.6 + t * .7, 5.4 + t * .8, q.choice(('#4A3F66', '#5B4A70', '#3A3560', '#6B5878')))
                if q.random() < .42: SEATS.append((round(x), round(Y)))
        s += ''.join(L('M' + 'L'.join(f'{x} {curve(x, y - 4 + o, 40):.0f}' for x in range(0, 1601, 80)), f_, w) for o, f_, w in ((0, '#0F1230', 17), (0, g_, 7)))
    s += R(0, 610, W, 150, '#10122E')
    # clock housing over the middle
    s += L('M930 0V96M1150 0V96', '#2A2F5E', 5) + R(872, 92, 336, 112, '#0B0D22', 10) + R(880, 100, 320, 96, '#15183A', 6) + ''.join(C(x, y, 3.4, '#FFD98A') for x in range(884, 1204, 18) for y in (97, 199))
    # cameras on their stands, and one on a crane
    cam = lambda x, k_, d: G(f'translate({x} 700) scale({k_ * d} {k_})', L('M0 0L-30 90M0 0L30 90M0 0V90', '#17181C', 8), R(-10, -44, 20, 52, '#26272C', 3), R(-62, -92, 104, 54, '#1D1E24', 6), P('M42 -84L82 -94V-34L42 -44Z', '#26272C'), E(83, -64, 9, 29, '#4A6A9A'), R(-46, -112, 50, 22, '#26272C', 4), C(-24, -101, 6, '#FF3B30'), L('M-60 -56L-96 -34', '#26272C', 6)) 
    s += L('M180 640L640 250', '#1D1F33', 13) + L('M180 640L640 250', '#3A3E60', 3) + ''.join(L(f'M{180 + i * 46} {640 - i * 39}l22 {-34 + i}l24 {-5 - i}', '#1D1F33', 4) for i in range(10)) + G('translate(664 254)', R(-34, -22, 66, 40, '#15161C', 5), P('M32 -16L56 -24V18L32 12Z', '#26272C'), E(57, -2, 6, 20, '#4A6A9A'), C(-12, -12, 5, '#FF3B30')) + cam(560, 1, 1) + cam(1490, 1.1, -1)
    return grad('gala', (0, '#0A0C22'), (1, '#1E2358')) + s
def manager():
    """The one with the headset: it has to be you."""
    return (L('M-14 -160L-20 -8M14 -160L22 -8', '#26272C', 26) + R(-38, -12, 32, 13, '#17161A', 4) + R(8, -12, 32, 13, '#17161A', 4) + L('M44 -250Q84 -240 104 -262', '#3A3D44', 24) + E(112, -266, 9, 9, SKIN) + L('M116 -268L134 -276', SKIN, 6) + P('M-50 -262Q-26 -278 0 -278T50 -262Q54 -200 46 -146H-46Q-54 -200 -50 -262Z', '#3A3D44') + L('M-46 -250Q-78 -216 -60 -176', '#3A3D44', 24) + G('translate(-66 -176) rotate(-14)', R(-22, -30, 42, 58, '#F6F4EC', 1), ''.join(L(f'M-15 {y}H13', '#8E9296', 2) for y in range(-20, 22, 8))) + E(-58, -170, 9, 10, SKIN) + R(18, -176, 18, 30, '#17161A', 3) + L('M34 -176Q50 -230 26 -286', '#17161A', 2.4) + neck() + short('#3A2A24', 3) + L('M-26 -312Q-27 -346 0 -346Q27 -346 26 -312', '#17161A', 6) + R(-33, -322, 12, 26, '#17161A', 5) + R(21, -322, 12, 26, '#17161A', 5))

# ─── a tune out of their own sentences: each syllable already goes up, down, dips or stays ───
FIX = {'长到': '3-', '还': '2', '都': '1', '得': '5', '地': '5', '的': '5', '了': '5', '着': '5', '吗': '5', '吧': '5', '呢': '5', '們': '5', '们': '5', '子': '5', '不': '4', '一': '1'}
JXA = 'ObjC.import("Foundation"); function run(a) { const s = $.NSString.stringWithContentsOfFileEncodingError(a[0], 4, null).js; return JSON.stringify([...s].map(c => $(c).stringByApplyingTransformReverse("Any-Latin", false).js)); }'
def tones(texts, store):
    """Pinyin comes from macOS once and is kept in a file, so that the page can be built anywhere."""
    have = json.load(open(store)) if os.path.exists(store) else {}; need = sorted({c for t in texts for c in t if '\u4e00' <= c <= '\u9fff'} - {*have})
    if need:
        with tempfile.NamedTemporaryFile('w', suffix='.txt', encoding='utf-8') as t:
            t.write(''.join(need)); t.flush(); got = json.loads(subprocess.run(['osascript', '-l', 'JavaScript', '-e', JXA, t.name], check=True, capture_output=True, text=True).stdout)
        import unicodedata
        mark = {'\u0304': 1, '\u0301': 2, '\u030c': 3, '\u0300': 4}
        for c, s in zip(need, got): have[c] = next((mark[m] for m in unicodedata.normalize('NFD', s or '') if m in mark), 5)
        json.dump(have, open(store, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    out = []
    for t in texts:
        t = re.sub('长到', '掌到', t); out.append([int(FIX.get(c, have.get(c, 5))) if c in FIX else have.get(c, 3 if c == '掌' else 5) for c in t if '\u4e00' <= c <= '\u9fff'])
    return out
def stave(ts):
    """D5 stays, A4 to D5 rises, G4 to E4 dips, D5 to E4 falls."""
    ts = ts[:18]; step = 27; w = 46 + len(ts) * step + 8; y = lambda n: 40 - n * 4; s = ''.join(f'<path d="M0 {8 + i * 8}H{w}"/>' for i in range(5)); x = 46; notes = ''
    s += '<path class="clef" d="M15 47Q9 47 10 42M15 47Q20 47 19 40L14 6Q13 -2 18 -4Q22 0 18 9Q6 18 6 27Q7 36 17 36Q25 34 24 27Q22 21 16 23Q12 26 15 31"/>'
    for t in ts:
        ps = {1: [6], 2: [3, 6], 3: [2, 0], 4: [6, 0], 5: [3]}[t]; h = ''.join(f'<ellipse cx="{x + i * 11}" cy="{y(n)}" rx="4.6" ry="3.4" transform="rotate(-18 {x + i * 11} {y(n)})"/>' for i, n in enumerate(ps))
        top = min(y(n) for n in ps) - 22
        h += ''.join(f'<path d="M{x + i * 11 + 4.2:.1f} {y(n) - 1}V{top}"/>' for i, n in enumerate(ps)) + (f'<path class="bm" d="M{x + 4.2:.1f} {top}H{x + 15.2:.1f}"/>' if len(ps) > 1 else f'<path d="M{x + 4.2:.1f} {top}q7 4 5 12"/>' if t == 5 else '')
        notes += f'<g>{h}</g>'; x += step
    return f'<svg class="tune" viewBox="0 -10 {w} 62" width="{w}" height="62" aria-hidden="true"><g class="ln">{s}</g>{notes}</svg>'

def svg(w, h, body, vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">{body}</svg>'
PLACES = {'school': school, 'ground': ground, 'basement': basement, 'field': field, 'house': house, 'studio': studio}
FOLK = {'gtr': (guitarist, 420, 380, 220, 366), 'bass': (bassist, 440, 380, 260, 366), 'keys': (keys, 420, 380, 210, 366), 'drums': (drummer, 580, 330, 290, 236), 'me': (me, 180, 380, 90, 366), 'mic': (mic, 90, 340, 45, 326), 'manager': (manager, 260, 380, 110, 366), 'lamp': (lamp, 100, 290, 50, 278)}
def write(root):
    d = os.path.join(root, 'assets/issues/band'); os.makedirs(d, exist_ok=True)
    out = {n: svg(W, 720, f()) for n, f in PLACES.items()}
    out |= {n: svg(W, 220, f(), '0 550 1600 220') for n, f in (('crowd-ground', brollies), ('crowd-basement', crowd_dark), ('crowd-field', crowd_dusk), ('crowd-studio', crowd_gala))}
    out |= {n: svg(w, h, f(), f'{-ox} {-oy} {w} {h}') for n, (f, w, h, ox, oy) in FOLK.items()}
    out['floor'] = svg(W, 210, floor(), f'0 {EDGE - 4} 1600 210'); out['truss'] = svg(W, 110, truss(), '0 -36 1600 110')
    out['arm'] = svg(50, 140, arm(), '-20 -16 50 140'); out['drum-l'] = svg(130, 110, drumarm(-1), '-120 -122 130 110'); out['drum-r'] = svg(130, 110, drumarm(1), '-10 -122 130 110'); out['stick'] = svg(76, 96, stick(), '-66 -86 76 96')
    for n, s in out.items():
        p = os.path.join(d, n + '.svg'); s = s.replace(' />', '/>')
        if not os.path.exists(p) or open(p).read() != s: open(p, 'w').write(s)
    jpg = os.path.join(d, 'cover.jpg')
    if not os.path.exists(jpg):
        q = random.Random(2); sticks = ''.join(L(f'M{x} {y}l{q.randint(-5, 5)} -13', q.choice(('#FFE9A8', '#FFC9D9', '#BFE6FF', '#FFE9A8')), 3) for x, y in SEATS) or ''
        at = lambda f, x, y, k_=1: G(f'translate({x} {y}) scale({k_})', f)
        fg = at(guitarist(), 822, 786, 1.02) + at(bassist(), 1290, 786, 1.02) + at(mic(), 1028, 742) + E(1040, 748, 120, 18, '#FFE9B0', 'opacity=".35"') + at(me() + G('translate(37 -253) rotate(-160)', arm()), 1040, 764)
        cone = P('M1030 40H1050L1170 752H910Z', '#FFF3CF', 'opacity=".1"')
        body = studio() + sticks + crowd_gala() + floor(False) + cone + fg
        cover = f'<svg xmlns="http://www.w3.org/2000/svg" width="1012" height="1350" viewBox="694 -52 696 928"><path d="M600 -60H1500V10H600Z" fill="#0A0C22"/>{body}</svg>'
        with tempfile.NamedTemporaryFile('w', suffix='.svg') as t: t.write(cover); t.flush(); subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '86', t.name, '--out', jpg], check=True, capture_output=True)
    return [x for x in SEATS] or None
def seats(): studio(); return ','.join(f'{x} {y}' for x, y in SEATS)
