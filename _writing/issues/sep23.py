"""September 2023: one long untidy flat, from the armchair to the front door. Drawn from the four photographs of the 24th."""
import math, random
from sep25 import P, L, R, C, E, G
SKIN, HAIR, KNIT, JEAN = '#EBC3A2', '#1D181A', '#A9BF94', '#56688A'
W, FL = 4300, 640          # the flat's length; where the floor begins
CARD, CARD2, CARD3 = '#C79A68', '#B3854F', '#DDB786'

def ob(x, mess, neat, inner, pm=None, pk=None, cls='', tm=None, tk=None):
    """A thing with two places. x decides when its turn comes."""
    more = f';--pm:{pm};--pk:{pk};--tm:{tm};--tk:{tk}' if pm else ''
    return f'<g class="ob9 {cls}" data-x="{x}" style="--m:{mess};--k:{neat}{more}">{inner}</g>'
def tr(x, y, t=0, s=1): return f'translate({x}px,{y}px) rotate({t}deg) scale({s})'
def two(a, b): return f'<g class="ms9">{a}</g><g class="nt9">{b}</g>'

# ── things; 0 0 is the middle of the foot of each
def box(w=200, h=150, d=54, tape='#E6D2B0'):
    q = random.Random(w); fl = ''.join(L(f'M{q.uniform(-w / 2 + 12, w / 2 - 20):.0f} {q.uniform(-h + 12, -12):.0f}l{q.randint(6, 12)} {q.randint(-5, 5)}', '#8E5F38', 3, 'opacity=".55"') for _ in range(16))
    return P(f'M{-w / 2} {-h}L{-w / 2 + d} {-h - d * .62:.0f}H{w / 2 + d}L{w / 2} {-h}Z', CARD3) + P(f'M{w / 2} {-h}L{w / 2 + d} {-h - d * .62:.0f}V{-d * .62:.0f}L{w / 2} 0Z', '#94683C') + R(-w / 2, -h, w, h, CARD) + P(f'M{-w / 2 + w * .44:.0f} {-h}l{d} {-d * .62:.0f}h{w * .12:.0f}l{-d} {d * .62:.0f}Z', tape) + R(-w / 2 + w * .44, -h, w * .12, 34, tape) + fl
def openbox():
    return (P('M-120 -118L-64 -160H150L110 -118Z', '#6E4826') + P('M-104 -122Q-96 -196 -64 -186Q-40 -214 -14 -190Q20 -206 26 -122Z', '#D9C3A0') + L('M-70 -180Q-60 -150 -66 -124M-20 -188Q-26 -150 -14 -124', '#B99C72', 2) + P('M20 -120Q26 -160 62 -158Q100 -160 104 -120Z', '#F4F1EA') + P('M30 -138H98V-126H30Z', '#C8322B')
            + P('M110 -118L150 -160V-36L110 0Z', '#94683C') + R(-120, -118, 230, 118, CARD) + P('M-120 -118L-168 -92L-172 -20L-124 -52Z', CARD3) + P('M-120 -118H110L128 -80H-104Z', CARD3) + L('M-104 -80H128', '#94683C', 2) + L('M-20 -40h44M-20 -28h30', '#8E5F38', 3))
def flat_boxes():
    return ''.join(G(f'translate({i * 11} 0) rotate({4 - i * .8})', R(-70, -190, 150, 190, f, 2), L('M-70 -96H80', '#8E5F38', 1.6)) for i, f in enumerate((CARD2, CARD, CARD3)))
RAIN = ('#C93A34', '#E58A2E', '#EFC73C', '#3E8E54', '#2F6FB0', '#6B4A94')
def rainbow(full=True):
    body = 'M-92 -118L92 -122L80 0H-82Z'; clip = f'<clipPath id="rb{int(full)}"><path d="{body}"/></clipPath>'
    black = P('M-78 -112Q-96 -150 -58 -152Q-44 -186 -8 -166Q26 -190 44 -160Q84 -160 80 -112Z', '#1F2024') + L('M-50 -146Q-30 -132 -36 -114M10 -164Q4 -138 20 -118M50 -150Q44 -134 56 -118', '#3A3C43', 3) + P('M66 -130Q112 -128 116 -84Q120 -40 104 -30Q96 -74 74 -104Z', '#26272C') if full else ''
    return black + clip + f'<g clip-path="url(#rb{int(full)})">' + ''.join(R(-100, -124 + i * 21, 200, 22, f) for i, f in enumerate(RAIN)) + '</g>' + P('M80 0L92 -122L76 -100L70 0Z', '#000', 'opacity=".14"') + L('M-46 -118C-52 -40 14 -34 12 -120' if full else 'M-46 -120C-50 -190 30 -190 28 -121', '#F1C94A', 8) + L('M-60 -64q14 -5 22 -2', '#FFF', 2, 'opacity=".5"')
def armchair():
    return (P('M-140 -196Q-144 -246 -100 -248H92Q132 -246 130 -196V-60H-140Z', '#26272B') + P('M-112 -224Q-10 -238 104 -222L98 -120H-108Z', '#34363C') + L('M-100 -214Q0 -226 92 -212', '#5A5D66', 3) + R(-120, -128, 236, 66, '#2B2D32', 16) + R(-112, -128, 220, 16, '#454851', 8)
            + P('M-170 -148Q-168 -172 -138 -170Q-110 -168 -112 -140V0H-164Z', '#1D1E22') + P('M108 -140Q106 -168 134 -170Q166 -172 168 -148L160 0H108Z', '#1D1E22') + L('M-160 -154Q-140 -164 -120 -152M116 -152Q138 -164 158 -154', '#5A5D66', 4) + R(-112, -64, 222, 50, '#222327', 4) + R(-150, -4, 20, 14, '#111') + R(126, -4, 20, 14, '#111'))
def shirt():
    return P('M-78 8Q-84 -20 -50 -26Q-30 -50 4 -34Q34 -48 58 -26Q92 -20 80 8Q40 20 -4 12Q-46 22 -78 8Z', '#AEB3BA') + L('M-54 -14Q-34 -4 -30 10M-6 -28Q4 -8 -10 10M34 -30Q28 -8 44 8', '#858B95', 3)
def shirt_fold():
    return ''.join(R(-52, -14 - i * 15, 104, 14, f, 5) for i, f in enumerate(('#AEB3BA', '#8A9AA8', '#C6CACF'))) + P('M-16 -44L0 -34L16 -44Z', '#8A9AA8')
def table():
    return P('M-190 -92H190L214 -66H-214Z', '#9A4A2C') + R(-214, -66, 428, 12, '#17181B', 2) + ''.join(R(x, -56, 13, 56, '#17181B') for x in (-206, 193)) + ''.join(R(x, -56, 9, 40, '#0F1013') for x in (-168, 160)) + L('M-170 -84H120', '#C9784E', 3, 'opacity=".6"')
def hat():
    return E(0, -8, 78, 15, '#D8C9B2') + E(0, -11, 78, 14, '#F4EBDC') + P('M-42 -14Q-44 -58 -20 -62Q0 -54 20 -62Q44 -58 42 -14Q0 -2 -42 -14Z', '#F7F0E3') + P('M-43 -28Q0 -14 43 -28L42 -13Q0 -1 -42 -13Z', '#CDB897')
def tissue(out=True):
    return P('M-34 0V-40H30L40 -50V-8L30 0Z', '#7FAFD0') + P('M-34 -40L-24 -50H40L30 -40Z', '#B7D3E4') + R(-34, -22, 64, 12, '#F3F7F9') + (P('M-14 -46Q-30 -88 -6 -84Q2 -104 18 -84Q38 -80 22 -46Z', '#FFFFFF') + L('M-4 -78Q4 -62 2 -48', '#D5DCE0', 2) if out else P('M-8 -46Q-6 -66 6 -64Q12 -56 14 -46Z', '#FFF'))
def tinbox(): return R(-19, -34, 38, 34, '#E9C22F', 3) + R(-19, -34, 38, 9, '#F6DC6A', 3) + L('M-9 -14H9', '#8E6A10', 3)
def stripebag(): return ''.join(R(-44, -84 + i * 14, 88, 14, '#1B1C20' if i % 2 else '#F6F5F1') for i in range(6)) + L('M-18 -84Q-18 -122 4 -122Q22 -120 20 -84', '#1B1C20', 3) + P('M44 -84L54 -92V-8L44 0Z', '#B9B8B3')
def crumple(f='#F3F1EC'): return P('M-22 0Q-34 -12 -22 -22Q-20 -38 -4 -32Q12 -42 20 -26Q36 -18 24 -4Q8 6 -22 0Z', f) + L('M-12 -24L2 -12L-8 -4M12 -26L6 -14L18 -8', '#C9C5BC', 2)
def tv():
    return (R(-226, -300, 420, 236, '#101115', 8) + P('M-216 -290H184V-74H-216Z', '#1B2029') + P('M-216 -290H-90L-164 -74H-216Z', '#C9D6DC', 'opacity=".42"') + P('M-60 -290H20L-60 -74H-134Z', '#C9D6DC', 'opacity=".14"') + R(-70, -64, 110, 10, '#0B0C0F') + P('M-250 -52H222L242 -38H-262Z', '#A9C0C4', 'opacity=".75"') + L('M-250 -38V134M232 -38V134M-250 -38L-150 60M232 -38L132 60M-250 92H232', '#1E2024', 9)
            + R(-190, 32, 360, 7, '#5B6A70', 0, 'opacity=".7"'))
def rack(): return L('M-70 178V-330M90 178V-330M-86 -330H106M-96 178H-44M64 178H116', '#17181B', 9)
def coats(neat):
    one = lambda x, f, w, h: G(f'translate({x} -322)', L('M0 0V14', '#9AA0A8', 3), P(f'M0 12Q{w * .3:.0f} 14 {w / 2:.0f} 34L{w / 2 + 6:.0f} {h}H{-w / 2 - 6:.0f}L{-w / 2:.0f} 34Q{-w * .3:.0f} 14 0 12Z', f), L(f'M0 22V{h}', '#0008', 1.6))
    if neat: return one(-40, '#1D1E22', 46, 180) + one(4, '#8B8D93', 48, 210) + one(48, '#6E93A3', 44, 160) + one(80, '#26272C', 40, 190)
    return P('M-66 -326Q-104 -300 -92 -214Q-60 -178 -40 -204Q-14 -240 -30 -330Z', '#1B1C20') + P('M-30 -326Q-20 -250 26 -232Q58 -250 40 -330Z', '#6E93A3') + L('M-22 -300L36 -286M-18 -280L34 -262M-8 -322L2 -240M18 -326L22 -236', '#C6DADF', 3) + P('M48 -330Q40 -236 70 -196Q104 -206 100 -330Z', '#26272C') + E(66, -340, 26, 14, '#F3EEE2')
def stocking(): return P('M-15 0H17L15 44Q34 52 30 68Q10 80 -8 64Q-18 56 -14 40Z', '#2E5B44') + R(-18, -8, 38, 14, '#F6F0DF', 4) + L('M-12 16l5 7l5 -7l5 7l5 -7l5 7M-12 32l5 7l5 -7l5 7l5 -7l5 7', '#F1E3B4', 3) + C(12, 58, 4, '#C8322B')
def lamp(): return E(0, 0, 46, 9, '#111216') + L('M0 -4V-520', '#17181B', 7) + P('M-46 -520Q0 -580 46 -520Z', '#F6E6BE') + E(0, -520, 46, 8, '#FFF6DC')

def rtable():
    return (E(0, 232, 120, 20, '#1A1210', 'opacity=".35"') + R(-15, 30, 30, 186, '#1B1716') + P('M-96 230Q-20 200 0 206Q20 200 96 230L80 238Q10 216 0 216Q-10 216 -80 238Z', '#1B1716') + E(0, 14, 330, 60, '#5E2716') + E(0, 0, 330, 60, '#A24A28') + E(-30, -8, 260, 40, '#B65C36', 'opacity=".5"'))
def chair(s=1):
    return G(f'scale({s} 1)', L('M-78 -150Q-84 -40 -70 40L-86 236M40 40L64 236M-70 40L-30 236M-78 -150Q-52 -168 -36 -148Q-32 -60 -30 34', '#17181B', 10), L('M-74 -110H-36M-73 -70H-34', '#17181B', 6), P('M-84 28Q-20 14 60 30Q72 44 58 54H-78Q-92 44 -84 28Z', '#3B3B3E'))
def paperbag(): return P('M-78 0L-70 -156Q-60 -164 -48 -156L-30 -166L-6 -158L24 -168L44 -158L72 -160L82 0Z', '#A8764A') + P('M72 -160L98 -138L100 -12L82 0Z', '#7E5432') + L('M-34 -160Q-36 -224 0 -222Q32 -220 28 -164', '#8E5F38', 7) + L('M-56 -148L-62 -8M50 -146L58 -10M-40 -100L30 -112', '#8E5F38', 2.5, 'opacity=".7"') + P('M-14 -58l6 10l12 1l-9 8l3 12l-12 -6l-11 6l3 -12l-9 -8l12 -1Z', '#5E7E54')
def clam(): return P('M-62 -20L-48 -58Q0 -68 48 -58L62 -20Z', '#FBF8F0') + P('M-68 -20H68L58 0H-58Z', '#EDE7DA') + L('M-68 -20H68', '#CFC7B4', 2) + ''.join(L(f'M{x} -56L{x * 1.2:.0f} -24', '#E3DCCB', 2) for x in range(-40, 41, 16))
def tray(): return P('M-70 -26H70L56 0H-56Z', '#EDE7DA') + E(0, -26, 70, 15, '#FBF8F0') + E(-10, -27, 52, 10, '#E2A24A') + L('M-44 -28q10 -6 18 0t18 0t18 0t18 0', '#B9702A', 4) + E(-22, -31, 24, 7, '#F6E0B0')
def cup(): return P('M-20 -74H20L15 0H-15Z', '#F3EFE4', 'opacity=".9"') + P('M-19 -52H19L15 0H-15Z', '#7E5432') + R(-23, -80, 46, 8, '#FFF', 3) + L('M4 -80L12 -122', '#3E8E5A', 5)
def sauce(): return P('M-20 -16H20L15 0H-15Z', '#F0E9DA') + E(0, -16, 20, 6, '#E0934E')
def grill():
    return P('M-128 -54H128Q140 -52 136 -36L122 0H-122L-136 -36Q-140 -52 -128 -54Z', '#1B1C20') + R(-154, -46, 26, 14, '#26272C', 6) + R(128, -46, 26, 14, '#26272C', 6) + E(0, -54, 128, 20, '#33353B') + ''.join(L(f'M{x} -66V-42', '#17181B', 3) for x in range(-100, 101, 14)) + R(-62, -104, 124, 46, '#17181B', 8) + E(0, -104, 62, 13, '#6E777C') + E(0, -108, 58, 13, '#A9B2B5', 'opacity=".8"') + R(-11, -132, 22, 16, '#17181B', 5) + C(-22, -24, 9, '#C9CDD2') + C(22, -24, 9, '#C9CDD2') + L('M-22 -30V-24M22 -30L26 -24', '#17181B', 3)
def pot(): return P('M-38 -62Q-48 -8 -34 -2H34Q48 -8 38 -62Z', '#DDE6E6', 'opacity=".85"') + P('M-42 -30Q-46 -6 -34 -2H34Q46 -6 42 -30Z', '#C98A3E', 'opacity=".75"') + E(0, -64, 40, 10, '#F7F6F1') + C(0, -76, 7, '#F7F6F1') + L('M-38 -50L-92 -66', '#D9B88A', 11)
def plastic(): return P('M-120 0Q-134 -34 -92 -46Q-78 -86 -36 -70Q0 -98 34 -64Q84 -76 98 -36Q134 -22 118 0Q0 14 -120 0Z', '#F1EEE8', 'opacity=".94"') + L('M-84 -40Q-50 -30 -44 -4M-30 -66Q-12 -36 -20 -4M36 -60Q28 -30 46 -4M90 -32Q74 -20 80 -4', '#CFCAC0', 3)
def plate(): return E(0, -4, 60, 12, '#FBF9F2') + E(0, -6, 40, 7, '#E9E4D6')
def vase(): return P('M-15 0Q-30 -34 -10 -56V-70H10V-56Q30 -34 15 0Z', '#5B8A97') + L('M0 -70Q-4 -110 -20 -138M2 -70Q8 -118 24 -146M0 -70V-152', '#5E7E44', 3) + ''.join(C(x, y, 11, '#F3E9D0') + C(x, y, 4, '#E5A93C') for x, y in ((-20, -140), (24, -148), (0, -160)))

def kettle(): return P('M-62 0Q-74 -110 -46 -158H34Q72 -96 60 0Z', '#F4F1EA') + P('M-40 -26Q-48 -96 -30 -134H8Q-2 -80 8 -26Z', '#C6D2D2', 'opacity=".85"') + P('M-42 -26Q-46 -56 -42 -72H0Q-2 -48 8 -26Z', '#8EA9AC', 'opacity=".7"') + L('M34 -150Q92 -140 82 -78Q80 -44 58 -30', '#F4F1EA', 18) + L('M-40 -158Q-6 -178 28 -158', '#DAD5C9', 8) + E(0, 0, 62, 7, '#D5CFC1')
def sieve(): return C(0, -56, 54, '#CDD3D4', 'opacity=".45" stroke="#AEB6B8" stroke-width="7"') + ''.join(L(f'M{x} {-56 - h:.0f}V{-56 + h:.0f}M{-h:.0f} {x - 56}H{h:.0f}', '#9AA4A7', 1, 'opacity=".8"') for x in range(-44, 45, 9) for h in [math.sqrt(2700 - x * x)]) + L('M50 -46L122 -20', '#AEB6B8', 9)
def trash(f='#3B3D44', tied=False):
    b = P('M-112 0Q-138 -56 -104 -104Q-92 -160 -40 -150Q0 -182 44 -150Q100 -150 108 -96Q134 -44 108 0Z', f) + L('M-80 -112Q-52 -80 -70 -30M-20 -148Q-6 -90 -26 -24M44 -146Q36 -92 62 -34M-96 -70Q-70 -60 -60 -40M88 -96Q66 -70 82 -26', '#6B6E78', 4, 'opacity=".75"')
    return P('M-22 -148Q-50 -196 -20 -190Q0 -206 18 -190Q50 -196 20 -148Z', f) + b + L('M-26 -154Q0 -142 26 -154', '#D8574A', 7) if tied else P('M-60 -140Q-96 -196 -54 -182Q-10 -214 30 -184Q86 -200 60 -140Z', '#2B2D33') + P('M16 -150Q10 -196 52 -190Q84 -186 74 -146Z', '#6B3E8E') + P('M-46 -150Q-50 -186 -20 -182Q-4 -176 -8 -150Z', '#F0E9DA') + b
def block(): return P('M-44 0V-112H36L50 -122V-10L36 0Z', '#4F6B3A') + R(-44, -112, 80, 48, '#D9B07A') + P('M36 -112L50 -122V-72L36 -64Z', '#B98E58') + ''.join(R(x, -178, 15, 68, '#1D3E46', 6) for x in (-34, -12, 10))
def toaster(): return P('M-84 0V-58Q-82 -98 -46 -100H46Q82 -98 84 -58V0Z', '#1B1C20') + L('M-60 -72Q-52 -88 -34 -88', '#6B6E78', 5) + R(-46, -106, 92, 9, '#3A3C43', 3) + R(74, -56, 18, 12, '#C9CDD2', 4)
def blender(): return P('M-32 -56L-42 -166H42L32 -56Z', '#C6D2D2', 'opacity=".75"') + R(-46, -178, 92, 16, '#1B1C20', 5) + P('M-40 0L-30 -58H30L40 0Z', '#1B1C20') + C(0, -26, 8, '#C9CDD2')
def cake():
    cols = ('#F1D9A2', '#C98A7A', '#A9BF7E', '#7E5432', '#F3C4C8', '#E9B44C', '#8E6FA0'); wedge = lambda i, f: P('M0 0L' + ' '.join(f'{78 * math.cos(a):.1f} {24 * math.sin(a):.1f}' for a in [(i + j / 6) * math.tau / 8 for j in range(7)]) + 'Z', f)
    return P('M-96 -8H96V6H-96Z', '#D9D0BD') + E(0, -10, 96, 30, '#F7F3E8') + G('translate(0 -14)', *[wedge(i, '#A9763E') for i in range(7)]) + G('translate(0 -28)', *[wedge(i, f) for i, f in enumerate(cols)])
def dish(x, neat): return (G(f'translate({x} 0)', E(0, -34, 8, 34, '#F4F1EA'), E(3, -34, 5, 28, '#D5DDE0')) if neat else '')
def pretzel(): return P('M-46 0L-54 -84Q-10 -98 50 -86L44 0Z', '#F2E7D2') + P('M-54 -84Q-10 -98 50 -86L48 -62Q0 -72 -52 -60Z', '#C8322B') + L('M-22 -28Q-30 -48 -8 -44Q2 -30 14 -44Q34 -46 22 -26Q0 -10 -22 -28Z', '#9A5F2C', 6)
def note(f='#F6DE6E', t=0): return R(-27, -27, 54, 54, f, 1) + P('M27 12L12 27H27Z', '#0000001c') + L(('M-17 -12h32M-17 -1h24M-17 10h29', 'M-15 -13h28M-15 -2h30M-15 9h14', 'M-17 -8l7 8l14 -16M-16 13h30')[t % 3], '#6B5A2A', 2.6)

def lying():
    """Me, flat on my back between the boxes. The feet stick out."""
    q = random.Random(6); hair = ''.join(L(f'M-196 -30C{-220 - q.uniform(0, 30):.0f} {-34 + d:.0f} {-250 - q.uniform(0, 26):.0f} {-18 + d * .8:.0f} {-272 - q.uniform(0, 40):.0f} {-8 + abs(d) * .35:.0f}', HAIR, 12) for d in range(-22, 26, 7))
    return (E(-20, 4, 300, 13, '#120C0A', 'opacity=".35"') + hair + E(-192, -34, 38, 33, HAIR) + P('M-214 -46Q-196 -72 -172 -58Q-160 -48 -160 -34Q-160 -18 -176 -12Q-206 -10 -214 -26Z', SKIN) + P('M-222 -30Q-226 -70 -190 -72Q-172 -72 -166 -60Q-196 -58 -206 -10Q-220 -14 -222 -30Z', HAIR) + L('M-186 -52q6 -5 11 -1', '#3A2622', 2.6) + L('M-170 -36q5 -1 6 -4', '#A8604E', 2.6) + E(-184, -34, 6, 4, '#E9A08C', 'opacity=".7"')
            + R(-166, -36, 26, 20, SKIN, 6) + P('M-148 -50Q-60 -66 8 -50Q20 -26 6 0H-140Q-156 -20 -148 -50Z', KNIT) + ''.join(L(f'M{x} -54Q{x + 5} -28 {x} -2', '#8FA67B', 2, 'opacity=".7"') for x in range(-132, 0, 13)) + P('M0 -48Q90 -54 196 -34Q204 -18 194 -2H2Q-8 -24 0 -48Z', JEAN) + L('M10 -22Q100 -26 192 -16', '#3E4C6A', 2.4)
            + P('M190 -36Q196 -78 214 -76Q230 -72 224 -30L214 -2H192Z', '#F3EFE4') + L('M206 -72Q208 -42 200 -8', '#CFC7B4', 2) + L('M-112 -34Q-70 -14 -26 2', KNIT, 23) + L('M-112 -40Q-74 -22 -40 -10', '#8FA67B', 2) + E(-14, 4, 14, 9, SKIN))
def behind(pack=False, up=False):
    """Me from behind: at the sink, or at the door with the bag on."""
    q = random.Random(9); legs = P('M-40 -196H40L36 -8H6L0 -150L-6 -8H-36Z', JEAN) + L('M0 -150V-186', '#3E4C6A', 2.4) + P('M-40 -12H-4V2H-46Q-48 -8 -40 -12ZM4 -12H40Q48 -8 46 2H4Z', '#F3EFE4')
    top = (P('M-52 -334Q0 -356 52 -334L58 -186Q0 -174 -58 -186Z', '#8B8D93') if pack else P('M-50 -334Q0 -354 50 -334L46 -186Q0 -176 -46 -186Z', KNIT) + ''.join(L(f'M{x} -336V-184', '#8FA67B', 2, 'opacity=".7"') for x in range(-36, 41, 12)))
    arms = (L('M-50 -320Q-74 -262 -66 -206', '#8B8D93', 25) + E(-66, -192, 11, 13, SKIN) + L('M50 -318Q96 -296 122 -262', '#8B8D93', 25) + E(130, -254, 12, 11, SKIN)) if pack else L('M-48 -320Q-78 -268 -44 -232M48 -320Q78 -268 44 -232', KNIT, 23)
    hair = E(0, -380, 41, 44, HAIR) + ''.join(L(f'M{d * .7:.0f} -400C{d * 1.1:.0f} -370 {d * 1.05:.0f} -330 {d * .98 + q.uniform(-3, 3):.0f} {-262 + abs(d) * .3 + q.uniform(-8, 8):.0f}', HAIR, 13) for d in range(-38, 39, 8)) + ''.join(L(f'M{d * .7:.0f} -404C{d * 1.05:.0f} -370 {d} -330 {d * .95:.0f} -286', '#4A3E42', 1.5) for d in range(-34, 35, 10))
    bag = (P('M-46 -318Q-48 -342 -20 -342H20Q48 -342 46 -318L50 -214Q48 -198 30 -198H-30Q-48 -198 -50 -214Z', '#2F5E6B') + R(-34, -266, 68, 54, '#3E7583', 9) + L('M-26 -250H26', '#D9B45A', 3) + L('M-46 -300H46', '#234A55', 3) + L('M-12 -342Q-10 -358 0 -358Q10 -358 12 -342', '#234A55', 5) + G('translate(38 -224) rotate(12)', R(-11, 0, 30, 40, '#F6F1E2', 2), L('M-5 10h18M-5 18h18M-5 26h11', '#8E8A7C', 2), L('M22 -4V36', '#C8322B', 4))) if pack else ''
    return E(0, 2, 70, 10, '#120C0A', 'opacity=".3"') + legs + arms + top + (bag + hair if not pack else hair + bag)

def blur():
    """Whatever it was, it would not keep still for the photograph."""
    q = random.Random(3); body = E(0, -74, 128, 56, '#F6F2EA') + E(-122, -118, 48, 42, '#F9F6F0') + P('M-150 -146L-158 -186L-124 -158ZM-118 -160L-100 -192L-92 -146Z', '#F1ECE2') + E(128, -104, 74, 26, '#F2EDE3', 'transform="rotate(-24 128 -104)"') + L('M-80 -36L-118 -4M-46 -30L-74 2M66 -34L96 0M96 -40L136 -8', '#EFE9DE', 24)
    fur = ''.join(L(f'M{q.uniform(-150, 120):.0f} {q.uniform(-140, -34):.0f}h{q.uniform(40, 130):.0f}', q.choice(['#FFFFFF', '#D9D3C8', '#C4BDB2', '#F6F2EA']), q.uniform(3, 9), f'opacity="{q.uniform(.3, .7):.2f}"') for _ in range(46))
    return f'<svg class="blur9" viewBox="-260 -230 560 250" aria-hidden="true"><defs><filter id="bl9" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="11 2.4"/></filter></defs><g filter="url(#bl9)">{body}{fur}<circle cx="-146" cy="-122" r="5" fill="#3A302C"/><circle cx="-168" cy="-106" r="6" fill="#3A302C"/></g></svg>'

TITLE = (('屋', 322, 240, -13), ('主', 512, 206, 8), ('精', 712, 262, -9), ('神', 908, 212, 14), ('状', 1112, 236, -16), ('态', 1318, 204, 10))
def letters():
    out = ''
    for i, (ch, x, y, t) in enumerate(TITLE):
        glyph = C(0, -100, 5, '#6B5A48') + L('M-44 -62L0 -99L44 -62', '#8E7C66', 2) + f'<text class="lt9" y="68" text-anchor="middle" font-size="184">{ch}</text>'
        out += ob(60 + i * 50, tr(x, y, t), tr(330 + i * 194, 222), glyph, tr(98 + i % 2 * 200, 128 + i // 2 * 148, t * .8, .72), tr(98 + i % 2 * 200, 124 + i // 2 * 148, 0, .72), 'ch9', tr(330 + i % 3 * 176, 140 + i // 3 * 176 + (i % 2) * 16, t, .82), tr(330 + i % 3 * 176, 142 + i // 3 * 172, 0, .82))
    return out

def flat():
    q = random.Random(23); o = []
    planks = ''.join(R(0, FL + y, W, h, f) for y, h, f in ((0, 30, '#3A2822'), (30, 42, '#402D26'), (72, 54, '#392721'), (126, 66, '#42302A'), (192, 90, '#3A2822'))) + ''.join(L(f'M{x} {FL + y}v{h}', '#261915', 2) for y, h in ((0, 30), (30, 42), (72, 54), (126, 66), (192, 90)) for x in range(q.randint(0, 180), W, 310)) + ''.join(L(f'M{q.randint(0, W)} {FL + q.randint(8, 250)}h{q.randint(30, 150)}', '#5A4238', 1.6, 'opacity=".6"') for _ in range(150))
    wall = R(0, 0, W, FL, 'url(#wl9)') + ''.join(L(f'M{x} 0V{FL - 26}', '#CDBB9A', 2, 'opacity=".55"') for x in range(110, W, 118)) + R(0, FL - 26, W, 28, '#F6F0E2') + L(f'M0 {FL - 26}H{W}', '#CDBB9A', 2)
    defs = ('<defs><linearGradient id="wl9"><stop offset="0" stop-color="#F6EBD2"/><stop offset=".3" stop-color="#E9D9B8"/><stop offset=".45" stop-color="#E7BF8C"/><stop offset=".68" stop-color="#E9C596"/><stop offset=".86" stop-color="#EBDDBF"/><stop offset="1" stop-color="#F1E6CD"/></linearGradient><linearGradient id="sun9" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFBE8" stop-opacity=".75"/><stop offset="1" stop-color="#FFFBE8" stop-opacity="0"/></linearGradient>'
            '<radialGradient id="gl9"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".8"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>')
    # living room
    o += [R(0, 40, 118, 620, '#FFFDF3'), L('M118 40V660M58 40V660', '#E4D9C2', 9), P('M118 60L820 900H0V660H118Z', 'url(#sun9)'), letters()]
    o += [G('translate(196 690)', lamp()), G('translate(1190 640)', tv()), G('translate(1580 668)', rack())]
    o += [ob(1560, tr(1580, 668), tr(1580, 668), two(coats(0), coats(1))), ob(1500, tr(1500, 420, 14), tr(1700, 330), stocking())]
    o += [G('translate(390 756)', armchair()), ob(380, tr(392, 640, -7), tr(388, 632), two(shirt(), shirt_fold()))]
    o += [G('translate(790 800)', table()), ob(560, tr(668, 716, -5), tr(668, 722), two(tissue(1), tissue(0))), ob(620, tr(746, 712, 24), tr(746, 722), tinbox()), ob(650, tr(812, 736, -34), tr(794, 722), tinbox()), ob(700, tr(884, 716, -9), tr(884, 722), hat()), ob(740, tr(990, 730, 9), tr(972, 722), stripebag()), ob(600, tr(560, 868, 10), tr(1370, 846, 0, .3), crumple(), cls='bn9'), ob(680, tr(1040, 880, -20), tr(1380, 846, 0, .3), crumple('#E9DCC0'), cls='bn9')]
    o += [ob(1000, tr(1330, 806, 0), tr(1772, 768, 0), two(G('', box(220, 130, 60)), flat_boxes())), ob(960, tr(1306, 678, -7), tr(1700, 772), two(box(150, 116, 46), ''))]
    o += [ob(1100, tr(1560, 838, 4), tr(1520, 822), two(rainbow(True), rainbow(False))), ob(840, tr(1130, 880, -3), tr(1780, 770, 2), two(openbox(), ''))]
    o += [f'<g class="me9" data-from="-1" data-to="260" transform="translate(480 852)">{lying()}</g>']
    # the round table
    o += [L('M2230 0V150', '#17181B', 5), P('M2160 206Q2172 148 2230 146Q2288 148 2300 206Z', '#2F5E6B'), E(2230, 206, 70, 10, '#FFF1C6'), C(2230, 420, 330, 'url(#gl9)')]
    o += [ob(1900, tr(1880, 650, -6), tr(1930, 632), chair()), ob(2300, tr(2590, 668, 9), tr(2530, 632), chair(-1)), G('translate(2230 640)', rtable())]
    o += [ob(2250, tr(2360, 628, 5), tr(2230, 640), grill()), ob(2090, tr(2196, 610, -8), tr(2420, 640), pot()), ob(1960, tr(2030, 646, -6), tr(2660, 1010, 20, .6), paperbag(), cls='bn9'), ob(2000, tr(2110, 660, -9), tr(2670, 1010, 0, .5), tray(), cls='bn9'), ob(2060, tr(2210, 678, 7), tr(2680, 1010, 0, .5), clam(), cls='bn9'), ob(2280, tr(2478, 660, -12), tr(2680, 1010, 0, .5), G('scale(.8)', clam()), cls='bn9'), ob(2130, tr(2350, 688, 4), tr(2690, 1010, 0, .5), plastic(), cls='bn9'), ob(1930, tr(1950, 642, 8), tr(2690, 1010, 0, .5), cup(), cls='bn9'), ob(2040, tr(2138, 690, 0), tr(2100, 654), two(sauce(), plate())), ob(2160, tr(2230, 470, 0, 0), tr(2030, 640), vase(), cls='nw9')]
    # the kitchen
    o += [R(2760, 170, 240, 300, '#FFFDF3'), L('M2760 170H3000V470H2760ZM2880 170V470M2760 320H3000', '#F6F0E2', 11), R(2744, 470, 272, 16, '#F6F0E2')]
    cab = lambda x: R(x, 90, 176, 220, '#B0622E', 3) + R(x + 18, 110, 140, 180, '#C27540', 2) + L(f'M{x + 18} 290H{x + 158}V110', '#8E4A20', 3) + C(x + 146, 276, 5, '#E9D9B8')
    o += [cab(3060), cab(3240), cab(3420), R(2700, 548, 940, 26, '#26272B', 3), L('M2700 550H3640', '#5A5D66', 3), R(2716, 574, 908, 246, '#8E4A20')] + [R(2734 + i * 178, 594, 162, 206, '#A85B2B', 3) + R(2750 + i * 178, 612, 130, 170, '#B96A36', 2) + C(2866 + i * 178, 634, 5, '#E9D9B8') for i in range(5)] + [R(2716, 818, 908, 20, '#2A1C17')]
    o += [''.join(R(2716 + q.uniform(0, 900), 552 + q.uniform(2, 18), 3, 3, '#6B6E78') for _ in range(60)), P('M3400 548H3600L3588 572H3412Z', '#AEB6B8'), L('M3500 548V470Q3500 446 3524 446Q3546 446 3546 468', '#C9CDD2', 11)]
    o += [ob(2700, tr(2800, 474, -11), tr(2870, 474), G('scale(.7)', pretzel())), ob(2760, tr(2790, 548, 0), tr(2784, 548), block()), ob(2860, tr(2920, 548, -15), tr(2900, 548), G('scale(.86)', kettle())), ob(2740, tr(2700, 552, -38), tr(3010, 424, 90, .8), sieve()), ob(3010, tr(3090, 548), tr(3700, 862, 0, .8), two(trash(), trash(tied=True))), ob(3040, tr(3232, 548, 6), tr(3080, 548), toaster()), ob(3060, tr(3300, 548, -4), tr(3190, 548), blender()), ob(3140, tr(3390, 550, 3), tr(3290, 550), G('scale(.8)', cake()))]
    pile = E(3470, 528, 48, 16, '#F4F1EA') + E(3490, 512, 44, 15, '#7FAFD0') + E(3466, 498, 40, 14, '#F0E9DA') + P('M3520 500H3566L3560 548H3526Z', '#DDE6E6') + E(3440, 546, 30, 9, '#E9DCC0')
    o += [ob(3300, tr(0, 0), tr(0, 0), two(pile, L('M3382 548H3480M3390 548V520M3472 548V520', '#8E979A', 4) + ''.join(G(f'translate({x} 546)', E(0, -28, 6, 28, f)) for x, f in ((3400, '#F4F1EA'), (3416, '#7FAFD0'), (3432, '#F0E9DA'), (3448, '#F4F1EA'), (3464, '#7FAFD0')))))]
    notes = [(1452, 214, -14), (1810, 236, 18), (1920, 330, -9), (2470, 260, 12), (2600, 380, -17), (2660, 210, 8), (3690, 250, -12), (3730, 390, 16), (3640, 330, 21)]
    o += [ob(x - 30, tr(x, y, t), tr(1836 + i % 3 * 66, 230 + i // 3 * 66) if x < 2000 else tr(2600 + (i - 3) % 3 * 0 + (i % 3) * 62 - 20, 236 + (i // 3 - 1) * 64) if x < 3000 else tr(3680 + (i % 3) * 62, 250), note(('#F6DE6E', '#F3B7B0', '#BFD9C4')[i % 3], i)) for i, (x, y, t) in enumerate(notes)]
    o += [f'<g class="me9" data-from="2080" data-to="2560" transform="translate(3500 868)">{behind()}</g>']
    # the front door
    o += [R(3900, 116, 268, 530, '#F6F0E2'), f'<g class="out9">{R(3920, 134, 228, 512, "#BFE0EA")}{P("M3920 470Q3980 440 4040 462T4148 450V646H3920Z", "#8FB06A")}{P("M4010 646Q4030 540 4036 470H4050Q4070 540 4110 646Z", "#E9DCC0")}{C(4100, 210, 26, "#FFF6D0")}{E(3976, 230, 34, 9, "#FFF")}{E(4000, 222, 24, 10, "#FFF")}</g>', f'<g class="door9">{R(3920, 134, 228, 512, "#FBF8F0")}{"".join(R(x, y, 80, h, "#EFE8D8", 3) for x in (3944, 4044) for y, h in ((164, 190), (384, 230)))}{C(4128, 400, 10, "#C9A24A")}</g>', P('M3880 668H4180L4210 706H3850Z', '#8E5F38'), L('M3890 678H4176M3872 692H4194', '#A9784C', 3, 'stroke-dasharray="6 5"'), P('M3920 646H4148L4290 900H3700Z', 'url(#sun9)', 'class="ray9"')]
    o += [ob(3500, tr(3764, 700, 20), tr(3742, 694), G('scale(.9)', P('M-30 0Q-34 -30 -18 -34L4 -30Q10 -14 36 -12Q42 -4 38 0Z', '#C8322B') + L('M-32 -1H38', '#FFF', 6))), ob(3520, tr(3840, 740, -48), tr(3812, 694), G('scale(.9)', P('M-30 0Q-34 -30 -18 -34L4 -30Q10 -14 36 -12Q42 -4 38 0Z', '#C8322B') + L('M-32 -1H38', '#FFF', 6)))]
    o += [f'<g class="me9 go9" data-from="2700" data-to="99999" transform="translate(4010 868)">{behind(True)}</g>']
    return f'<svg class="flat9" viewBox="0 0 {W} 900" aria-hidden="true">{defs}{wall}{planks}{"".join(o)}</svg>'

def cover():
    q = random.Random(2)
    ch = ''.join(f'<g transform="translate({x} {y}) rotate({t})">{L("M-18 -40L0 -56L18 -40", "#8E7C66", 1.4)}{C(0, -57, 2.4, "#6B5A48")}<text y="28" text-anchor="middle" font-size="80" fill="#A83C26">{c}</text></g>' for c, x, y, t in (('屋', 58, 132, -11), ('主', 150, 122, 7), ('精', 240, 136, -8), ('神', 62, 224, 10), ('状', 152, 230, -12), ('态', 242, 218, 9)))
    room = (R(0, 0, 300, 400, '#EFE0C1') + ''.join(L(f'M{x} 0V312', '#CDBB9A', 1, 'opacity=".6"') for x in range(24, 300, 42)) + R(0, 304, 300, 10, '#F6F0E2') + R(0, 314, 300, 86, '#3A2822') + L('M0 336H300M0 364H300', '#261915', 1.4) + ch
            + G('translate(214 352) scale(.42)', box(220, 130, 60)) + G('translate(204 298) rotate(-7) scale(.42)', box(150, 116, 46)) + G('translate(118 372) scale(.42)', rainbow(True).replace('rb1', 'rbc')) + G('translate(40 352) scale(.44)', hat()) + G('translate(268 384) rotate(8) scale(.8)', crumple()))
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><defs><clipPath id="cp9"><rect x="0" y="66" width="300" height="334"/></clipPath></defs>' + R(0, 0, 300, 400, '#C9AE88')
            + G('translate(48 82) scale(.91) rotate(-4 112 150)', R(-8, -2, 240, 300, '#5E4326', 5, 'opacity=".22"'), R(-10, -8, 240, 300, '#FBF9F3', 4), G('translate(4 -46) scale(.707)', f'<g clip-path="url(#cp9)">{room}</g>')) + '</svg>')
