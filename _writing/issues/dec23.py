"""December 2023: walking home at night, looked at from straight above. One shadow, and from the 26th on, three."""
import math, random
from sep25 import P, L, R, C, E, G
SKIN, HAIR, KNIT, WOOL = '#EBC3A2', '#1D181A', '#A9BF94', '#8B8D93'

def head():
    """160 x 170, facing down; the hair falls behind, so upwards."""
    q = random.Random(4); lock = lambda x0, x1, y1, w, f: L(f'M{x0} 92C{x0 + (x1 - x0) * .2:.0f} 66 {x1} 52 {x1} {y1}', f, w)
    back = ''.join(lock(80 + d * .55, 80 + d, 14 + abs(d) * .34 + q.uniform(-7, 7), 11, HAIR) for d in range(-44, 45, 8)) + ''.join(lock(80 + d * .5, 80 + d * .98, 22 + abs(d) * .4, 1.3, '#4A3E42') for d in range(-40, 41, 7))
    front = ''.join(P(f'M{80 + s * 24} 92C{80 + s * 44} 104 {80 + s * 42} 128 {80 + s * 33} 146C{80 + s * 28} 134 {80 + s * 24} 122 {80 + s * 12} 118Z', HAIR) for s in (-1, 1))
    return (P('M64 112Q66 129 80 134Q94 129 96 112Z', SKIN) + P('M76 128Q80 138 84 128Z', '#DDAE8A') + back + front + E(80, 92, 30, 31, HAIR) + P('M80 118C72 118 60 112 56 98C60 80 72 70 80 66C88 70 100 80 104 98C100 112 88 118 80 118Z', '#241D20')
            + L('M80 68Q79 94 80 119', '#C9A58C', 1.5) + ''.join(L(f'M80 {74 + i * 9}Q{80 + s * 14} {76 + i * 9} {80 + s * (25 - i * 1.5):.0f} {92 + i * 6}', '#5A4C50', 1.1, 'opacity=".8"') for i in range(5) for s in (-1, 1)))
def coat():
    """240 x 150: shoulders of a grey wool coat, collar and the green jumper in front."""
    q = random.Random(8); wool = ''.join(L(f'M{x:.0f} {y:.0f}l{q.uniform(-6, 6):.0f} {q.uniform(3, 8):.0f}', q.choice(['#A5A7AC', '#74767D', '#9A9CA2']), 1.2) for x, y in [(120 + 98 * math.sqrt(q.random()) * math.cos(a), 72 + 40 * math.sqrt(q.random()) * math.sin(a)) for a in [q.uniform(0, 6.283) for _ in range(210)]])
    return (E(120, 72, 106, 45, '#6E7077') + E(120, 69, 104, 42, WOOL) + wool + P('M92 84Q120 132 148 84L140 118Q120 134 100 118Z', KNIT) + ''.join(L(f'M{x} 92V120', '#8FA67B', 1.4) for x in range(104, 138, 5)) + P('M84 62Q88 112 104 132L122 126Q100 104 100 70Z', '#7A7C83') + P('M156 62Q152 112 136 132L118 126Q140 104 140 70Z', '#7A7C83') + L('M84 62Q88 112 104 132M156 62Q152 112 136 132', '#5F6168', 1.6) + L('M22 70Q34 44 60 36M218 70Q206 44 180 36', '#5F6168', 1.6))
def cat():
    """220 x 200: the cream-ginger one, a loaf with its eyes shut."""
    return (P('M150 150Q206 152 204 108Q202 84 184 90Q190 130 146 132Z', '#D99C63') + E(110, 86, 62, 66, '#E3AC76') + E(106, 78, 50, 54, '#EBBB88') + ''.join(L(f'M{110 - w} {y}Q110 {y - 9} {110 + w} {y}', '#D4965C', 4, 'opacity=".55"') for w, y in ((26, 40), (34, 56), (36, 72), (32, 88)))
            + E(82, 168, 13, 17, '#F4DCC0') + E(128, 168, 13, 17, '#F4DCC0') + E(105, 128, 45, 38, '#EBBB88') + P('M62 112Q58 88 74 94Q90 98 88 106Z', '#D99C63') + P('M148 112Q152 88 136 94Q120 98 122 106Z', '#D99C63') + E(105, 144, 22, 15, '#F8E9D6') + P('M100 134H110L105 140Z', '#C06A55') + L('M105 140V146M105 146Q99 151 95 147M105 146Q111 151 115 147', '#8A4E38', 1.8)
            + L('M78 128Q86 134 94 129M116 129Q124 134 132 128', '#5B3422', 2.8) + L('M84 146L52 142M84 151L54 156M126 146L158 142M126 151L156 156', '#FFF6E8', 1.2) + L('M98 100V110M105 98V110M112 100V110', '#D4965C', 3))
def apple():
    return E(62, 66, 44, 42, '#A81E22') + E(60, 62, 42, 40, '#C9282A') + E(60, 60, 13, 10, '#8E1A1C') + L('M60 60Q64 42 78 34', '#5B3A22', 5) + P('M76 36Q96 20 108 34Q96 48 76 36Z', '#5E8A3C') + P('M30 48Q36 32 50 28Q42 40 36 56Z', '#F08A7A', 'opacity=".8"')
def basin():
    """The fire in front of the bar: a tin basin, ash, billets."""
    return C(100, 100, 82, '#2C2624') + C(100, 100, 78, '#5B4A42') + C(100, 100, 68, '#1C1614') + ''.join(G(f'translate(100 100) rotate({a})', R(-52, -8, 104, 15, f, 4), L('M-46 -2H44', '#1C1210', 1.6)) for a, f in ((12, '#4A2A1A'), (74, '#5B3420'), (138, '#3E2214'))) + C(100, 100, 24, '#F2702A', 'opacity=".75"')
def chair():
    """A folding camp chair, black canvas, wooden arms."""
    return R(20, 26, 120, 100, '#17181B', 8) + R(28, 30, 104, 62, '#26282D', 6) + L('M34 44H126M34 58H126M34 72H126', '#33363C', 1.6) + R(26, 100, 108, 20, '#1E2024', 6) + R(8, 30, 15, 82, '#B07A48', 6) + R(137, 30, 15, 82, '#B07A48', 6) + L('M12 34V106M141 34V106', '#D9A878', 1.6)
def spot():
    """The sticker that told you where to stand. Nobody has peeled it off."""
    foot = lambda x: E(x, 66, 9, 18, '#F3F6F7') + E(x, 94, 7, 8, '#F3F6F7')
    return P('M70 8A62 62 0 1 1 24 28L44 40L38 14Q52 8 70 8Z', '#3E78B0') + P('M24 28L44 40L38 14Z', '#C9D6DE') + C(70, 70, 52, 'none', 'stroke="#F3F6F7" stroke-width="3" stroke-dasharray="40 9 70 6"') + foot(56) + foot(84) + L('M28 96l16 -8M96 26l12 12M88 116l10 -6', '#8E8A86', 5)
def barrier():
    """Two posts and their tape, knocked over."""
    post = lambda x, y, t: G(f'translate({x} {y}) rotate({t})', C(0, 0, 26, '#33363C'), C(0, 0, 21, '#4A4E56'), R(-6, -6, 118, 12, '#B9BDC4', 6), R(-6, -6, 118, 4, '#E3E6EA', 2), R(98, -10, 18, 20, '#26282D', 4))
    d = 'M150 60C200 20 250 120 210 140S120 130 170 180S290 170 300 120'
    return L(d, '#F3EFE6', 13) + L(d, '#D0382E', 13, 'stroke-dasharray="18 18" style="stroke-linecap:butt"') + post(44, 44, 9) + post(376, 190, 201)
def board():
    """A dartboard, seen the way they photographed it, with the one dart."""
    w = lambda r0, r1, i, f: P('M' + 'L'.join(f'{150 + r * math.cos(a):.1f} {150 + r * math.sin(a):.1f}' for r, a in [(r0, (i - .5) * .31416), (r1, (i - .5) * .31416), (r1, i * .31416), (r1, (i + .5) * .31416), (r0, (i + .5) * .31416)]) + 'Z', f)
    s = C(150, 150, 146, '#141416') + ''.join(w(16, 116, i, '#1E1C1C' if i % 2 else '#D9CDB4') + w(68, 76, i, '#C9382E' if i % 2 else '#2E8E5B') + w(108, 116, i, '#C9382E' if i % 2 else '#2E8E5B') for i in range(20)) + C(150, 150, 17, '#2E8E5B', 'stroke="#B9BDC4" stroke-width="2"') + C(150, 150, 7, '#D8452E', 'stroke="#B9BDC4" stroke-width="1.500"')
    fl = P('M-26 -96Q0 -104 26 -96L20 -66H-20Z', '#26357E') + L('M-24 -95L20 -67M24 -95L-20 -67', '#FFF', 6) + L('M-24 -95L20 -67M24 -95L-20 -67', '#C9282E', 2.4) + L('M0 -100V-66M-23 -82H23', '#FFF', 11) + L('M0 -100V-66M-22 -82H22', '#C9282E', 6)
    return s + L('M166 214L196 168', '#000', 9, 'opacity=".3"') + G('translate(162 210) rotate(24)', L('M0 0V-14', '#C9CDD2', 3), R(-6, -46, 12, 34, '#9AA0A8', 4), L('M-6 -40H6M-6 -34H6M-6 -28H6M-6 -22H6', '#5B6068', 1.6), R(-3.5, -70, 7, 26, '#1D4A56', 2), fl)
def lamp():
    """From above: the foot on the kerb, the arm, the hood."""
    return C(300, 60, 20, '#1A1C22') + C(300, 60, 13, '#3A3E48') + R(70, 54, 232, 12, '#2C3038', 6) + R(70, 54, 232, 4, '#59606C', 2) + P('M18 60Q18 34 52 34H92Q104 34 104 60Q104 86 92 86H52Q18 86 18 60Z', '#3A3E48') + P('M26 58Q28 42 54 42H88Q94 42 95 56Z', '#666D7A')
def kit():
    one = lambda n, w, h, s: f'<svg class="y-bit" data-n="{n}" data-w="{w}" data-h="{h}">{s}</svg>'
    return '<div class="y-kit" aria-hidden="true">' + ''.join(one(*z) for z in (('head', 160, 170, head()), ('coat', 240, 150, coat()), ('cat', 220, 200, cat()), ('apple', 120, 116, apple()), ('basin', 200, 200, basin()), ('chair', 160, 140, chair()), ('spot', 140, 140, spot()), ('barrier', 420, 250, barrier()), ('board', 300, 300, board()), ('lamp', 330, 120, lamp()))) + '</div>'

def shade(t, k, f, o):
    """The shadow of somebody walking, feet at 0 0, one long."""
    return G(f'rotate({t}) scale(100 {k})', P('M-.09 0L-.035 .02L-.01 .4H.02L.05 .06L.1 .05L.09 .42L.15 .4L.145 .72L.19 .5L.225 .51L.18 .78Q.16 .82 .1 .83L.095 .9Q.09 1 0 1Q-.09 1 -.095 .9L-.1 .83Q-.16 .82 -.18 .78L-.225 .51L-.19 .5L-.145 .72L-.15 .4L-.08 .42Z', f, f'opacity="{o}"'))
def cover():
    q = random.Random(5); slabs = ''.join(R(x * 50 - (y % 2) * 25 + 1, y * 25 + 1, 48, 23, q.choice(['#4E4B52', '#565259', '#494750', '#524C50'])) for y in range(16) for x in range(7))
    leaf = ''.join(G(f'translate({x} {y}) rotate({t}) scale(.5)', P('M0 10Q-3 0 -14 -8Q-6 -18 0 -9Q6 -18 14 -8Q3 0 0 10Z', '#D9A83E')) for x, y, t in ((40, 372, 20), (150, 386, 120), (276, 250, 60), (24, 268, 200), (270, 372, 310)))
    me = G('translate(254 196)', E(-13, 20, 8, 15, '#17181B'), E(13, -4, 8, 15, '#17181B'), G('scale(.42) translate(-120 -74)', coat()), G('scale(.47) translate(-80 -96)', head()))
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="ycg" gradientUnits="userSpaceOnUse" cx="290" cy="150" r="330"><stop offset="0" stop-color="#FFC37A" stop-opacity=".62"/><stop offset=".45" stop-color="#C9783E" stop-opacity=".28"/><stop offset="1" stop-color="#0A0D1E" stop-opacity=".82"/></radialGradient></defs>' + R(0, 0, 300, 400, '#2C2A30') + slabs + R(0, 0, 300, 400, 'url(#ycg)') + leaf
            + G('translate(254 202)', shade(24, 196, '#07080F', .62), shade(47, 226, '#07080F', .56), shade(70, 214, '#07080F', .5)) + me + '</svg>')
