"""October 2025: the moon stays where it is. The places under it go by, all of them from their own posts."""
import random
from sep25 import P, L, R, C, E, G, LEAF
W, H, Y = 5600, 360, 300
WARM = '#F0C47C'
def person(x, y, k=1, coat='#7C8496'):
    """From behind, head tipped back."""
    return G(f'translate({x} {y}) scale({k})', P('M-9 0L-7 -34H7L9 0H2L0 -26L-2 0Z', '#1B2036'), P('M-14 -26Q-16 -62 0 -66Q16 -62 14 -26Q0 -20 -14 -26Z', coat), L('M-12 -58Q-19 -42 -13 -28M12 -58Q19 -42 13 -28', coat, 6), G('rotate(-16 0 -66)', C(0, -76, 11, '#14121A'), P('M-11 -76Q-13 -60 -5 -60H6Q13 -62 11 -76Z', '#14121A')))
def cow(x, y, k=1):
    return G(f'translate({x} {y}) scale({k})', L('M-34 -4V-26M-22 -4V-24M24 -4V-24M34 -4V-26', '#B9C0D2', 7), P('M-44 -56Q-46 -62 -36 -62H34Q48 -60 46 -40Q44 -22 34 -22H-32Q-44 -24 -44 -56Z', '#D3D8E4'), P('M-30 -62H-6Q-4 -44 -18 -42Q-32 -44 -30 -62ZM10 -40Q26 -48 34 -34Q32 -22 14 -22Q6 -30 10 -40Z', '#262B40'), P('M-42 -58Q-48 -78 -62 -78Q-78 -72 -76 -60Q-70 -50 -58 -50L-42 -42Z', '#D3D8E4'), P('M-62 -78Q-76 -76 -77 -62Q-70 -64 -62 -78Z', '#262B40'), E(-73, -58, 7, 6, '#D9A9A6'), P('M-56 -78L-46 -84L-48 -72Z', '#262B40'), C(-64, -68, 2, '#0E1020'), G('', L('M46 -54Q58 -44 52 -24', '#B9C0D2', 3), c='tail10'))
def deer(x, y, k=1):
    f = '#8A6F66'
    return G(f'translate({x} {y}) scale({k})', L('M-20 0L-18 -36M-12 0L-13 -34M22 0L18 -36M30 0L25 -34', '#6E5750', 4.4), P('M-24 -58Q0 -64 26 -58Q36 -50 30 -34Q4 -28 -20 -34Q-30 -44 -24 -58Z', f), P('M-26 -40Q-34 -66 -38 -88L-26 -92Q-18 -70 -10 -56Z', f), P('M-28 -94Q-44 -100 -54 -90Q-52 -82 -40 -80Q-28 -80 -26 -90Z', f), P('M-28 -94L-16 -104L-22 -88Z', '#6E5750'), C(-40, -91, 1.8, '#15111A'), E(-53, -89, 3, 2.4, '#15111A'), L('M-32 -96Q-38 -112 -30 -124M-35 -110L-46 -118M-27 -96Q-22 -114 -10 -122M-22 -110L-24 -126', '#C9BBA8', 2.8), P('M26 -58Q36 -62 36 -52L30 -44Z', '#E3E0E6'))
MAPLE = 'M0-10 L1-8 2.400-8.600 1.900-5.800 1.700-4 2.400-3.900 3.800-5.400 4.300-7.400 5.400-6.600 8.800-7 7.800-5 9.200-3.800 6.600-2.400 4.600-1.400 4.800-.8 8.200.6 6.200 1.400 4.800 2.800 2.600 2 .4 2.600 .6 8H-.6L-.4 2.600-2.600 2-4.800 2.800-6.200 1.400-8.200.6-4.800-.8-4.600-1.400-6.600-2.400-9.200-3.800-7.800-5-8.800-7-5.400-6.600-4.300-7.400-3.800-5.400-2.400-3.900-1.700-4-1.900-5.800-2.400-8.600-1-8Z'
def lf(x, y, k, t, c): return f'<path transform="translate({x:.0f} {y:.0f}) rotate({t:.0f}) scale({k:.2f})" d="{MAPLE}" fill="{c}"/>'
def maple(x, y, q):
    import math
    out = P(f'M{x - 17} {y + 8}Q{x - 6} {y - 40} {x - 8} {y - 100}L{x - 58} {y - 170}L{x - 50} {y - 174}L{x - 4} {y - 122}L{x - 2} {y - 196}H{x + 5}L{x + 6} {y - 118}L{x + 52} {y - 168}L{x + 60} {y - 163}L{x + 10} {y - 92}Q{x + 8} {y - 40} {x + 19} {y + 8}Z', '#2E2230')
    for tone, n, r in ((('#4A2030', '#5B2830'), 90, 1), (('#7A3029', '#8E3F2B', '#6B2B2C'), 120, .94), (('#A8552E', '#BF7338', '#D39A4E'), 70, .8)):
        for _ in range(n):
            a, d = q.uniform(0, 6.283), q.random() ** .5 * r; up = -14 if n == 70 else 0
            out += lf(x + 108 * d * math.cos(a) + (10 if n == 70 else 0), y - 176 + up + 66 * d * math.sin(a), q.uniform(1.3, 2.1), q.uniform(0, 360), q.choice(tone))
    out += ''.join(lf(x + q.uniform(-130, 130), y + q.uniform(2, 9), 1.2, q.uniform(0, 360), q.choice(('#8E3F2B', '#A8552E', '#6B2B2C'))) for _ in range(26))
    return out + ''.join(f'<g transform="translate({x + d} {y - 150})"><g class="lf10" style="--w:{-i * 1.7}s">{lf(0, 0, 1.4, 40 * i, "#BF7338")}</g></g>' for i, d in enumerate((-70, -20, 30, 74, 100)))
def block(x, w, h, tone, q, lit=.2):
    out = R(x, Y - h, w, h + 8, tone) + R(x, Y - h, w, 5, '#4A5784') + R(x + w - 10, Y - h, 10, h, '#0E1430', 0, 'opacity=".4"')
    for yy in range(int(Y - h + 20), Y - 26, 30):
        for xx in range(x + 14, x + w - 26, 32): out += R(xx, yy, 16, 17, q.choice([WARM, '#E9B267', '#C9D3E6']) if q.random() < lit else '#141B3A', 1)
    return out
def strip():
    q = random.Random(106)
    # home: the message arrives
    home = ''.join(block(*b, q) for b in ((40, 190, 190, '#1D2750'), (250, 150, 236, '#222D5A'), (1010, 210, 210, '#1D2750'), (1240, 130, 160, '#222D5A')))
    home += R(430, Y - 270, 550, 278, '#2A3565') + R(430, Y - 270, 550, 6, '#5A689A') + ''.join(R(xx, yy, 40, 44, c, 2) for xx, yy, c in ((456, 54, '#151C3C'), (516, 54, WARM), (456, 128, '#151C3C'), (516, 128, '#151C3C'), (456, 202, '#C9D3E6'), (516, 202, '#151C3C'), (880, 54, '#151C3C'), (930, 128, '#151C3C'), (880, 202, WARM), (930, 202, '#151C3C'), (930, 54, '#151C3C'), (880, 128, '#151C3C')))
    home += R(590, 74, 262, 170, '#D9DEEA', 3) + R(600, 84, 242, 150, '#F2CB88') + R(600, 176, 242, 58, '#D9A35E') + P('M600 84H640Q646 150 628 234H600ZM842 84H802Q796 150 814 234H842Z', '#B4594A') + R(716, 84, 8, 150, '#D9DEEA') + G('translate(676 236)', P('M-34 0Q-36 -58 -4 -62Q30 -58 30 0Z', '#5D7F88'), C(-2, -82, 18, '#E7BC98'), P('M-20 -58Q-32 -84 -20 -98Q-4 -112 14 -101Q24 -90 18 -76Q12 -88 -2 -92Q-10 -80 -9 -58Q-14 -54 -20 -58Z', '#2B2024'), L('M20 -44Q40 -40 36 -62', '#5D7F88', 11), C(36, -66, 6, '#E7BC98'), R(31, -92, 15, 26, '#1B2036', 3), R(33, -90, 11, 21, '#DDF0FF', 1)) + G('translate(780 236)', E(0, 0, 32, 5, '#F7F3EA'), E(-10, -7, 11, 7, '#B06A2E'), E(12, -7, 11, 7, '#B06A2E'), E(1, -17, 11, 7, '#C77C38'))
    bubble = G('translate(740 24)', '<g class="msg10">' + P('M-4 -18H236Q246 -18 246 -8V30Q246 40 236 40H24L4 56L8 40H-4Q-14 40 -14 30V-8Q-14 -18 -4 -18Z', '#F4F6FA') + '<text x="116" y="19" text-anchor="middle" font-size="19" fill="#20284A">中秋快乐，能看到月亮吗</text></g>')
    # the sea between
    sea = P(f'M1400 {Y + 12}Q1440 {Y - 6} 1490 {Y - 4}H2640Q2700 {Y - 4} 2740 {Y + 12}V{H}H1400Z', '#1B2A5C') + ''.join(L(f'M{x} {y}h{l}', '#33477F', 2) for x, y, l in ((q.randint(1500, 2600), q.randint(Y + 4, H - 4), q.randint(20, 70)) for _ in range(44))) + G('translate(2090 296)', '<g class="ship10">' + P('M-74 0H78L62 18H-60Z', '#10173A') + R(-50, -14, 34, 14, '#5D3A44') + R(-14, -14, 34, 14, '#44567F') + R(-34, -26, 34, 12, '#6E6A52') + R(34, -30, 22, 30, '#D3D8E4') + R(38, -24, 5, 5, WARM) + R(47, -24, 5, 5, WARM) + C(-68, -6, 2.4, '#FF7A66') + '' + '</g>')
    # a flat roof in the country, cows and deer, 2022
    fence = ''.join(R(x, Y - 24, 5, 34, '#3A4570') for x in range(3440, 3960, 44)) + L(f'M3440 {Y - 18}H3930M3440 {Y - 6}H3930', '#3A4570', 3)
    country = maple(2850, Y, q) + R(2990, Y - 128, 330, 136, '#3A466F') + R(2990, Y - 128, 330, 10, '#7885AE') + ''.join(R(xx, Y - 96, 44, 46, c, 2) + L(f'M{xx + 22} {Y - 96}v46M{xx} {Y - 73}h44', '#3A466F', 3) for xx, c in ((3014, WARM), (3082, '#151C3C'), (3252, WARM))) + R(3170, Y - 88, 46, 96, '#7B4C48', 2) + C(3208, Y - 38, 3, WARM) + ''.join(R(x, Y - 168, 4, 42, '#8E9ABF') for x in range(2996, 3320, 32)) + L(f'M2994 {Y - 168}H3318M2994 {Y - 148}H3318', '#8E9ABF', 4) + person(3146, Y - 128, .98) + cow(3530, Y + 4) + cow(3690, Y + 14, 1.12) + deer(3860, Y + 2) + fence
    # the ward, 2:03
    x = 4060
    ward = R(x, Y - 250, 560, 258, '#38436C') + R(x, Y - 250, 560, 7, '#7885AE') + ''.join(R(x + a, Y - b, 38, 40, c, 1) for a, b, c in ((22, 222, '#151C3C'), (22, 158, '#A9C4C9'), (22, 94, '#151C3C'), (74, 222, '#151C3C'), (74, 158, '#151C3C'), (74, 94, '#A9C4C9'), (456, 222, '#A9C4C9'), (508, 222, '#151C3C'), (456, 158, '#151C3C'), (508, 158, '#151C3C'), (456, 94, '#151C3C'), (508, 94, '#151C3C')))
    ward += G(f'translate({x + 134} {Y - 222})', R(0, 0, 300, 176, '#DDE3EC', 3), R(9, 9, 282, 158, '#9FBDC0'), R(9, 126, 282, 41, '#7C9BA3'), R(28, 26, 66, 40, '#1A2036', 3), R(34, 32, 54, 28, '#2A3352', 1), R(110, 28, 62, 28, '#14121A', 4), '<text x="141" y="49" text-anchor="middle" font-size="21" fill="#FF5548" class="clk10">2:03</text>', L('M244 160V32H262M244 160l-12 6M244 160l12 6', '#E9EEF2', 3), R(253, 34, 18, 30, '#E3F0EE', 4), L('M262 64Q262 100 214 112', '#E9EEF2', 1.6), R(36, 124, 190, 13, '#E9EEF2', 3), L('M44 137V164M218 137V164M36 96V130M226 104V130', '#C9D3DA', 5), P('M40 124Q42 106 66 106Q84 108 84 124Z', '#FBFBF8'), G('', C(76, 106, 12, '#EBC3A2'), P('M62 108Q60 90 76 92Q86 92 88 100Q78 98 74 108Z', '#17141A')), P('M84 124Q88 100 118 104Q180 96 218 112V126H84Z', '#EEF3F4'), L('M150 110Q178 106 198 112', '#EBC3A2', 7), R(186, 107, 7, 9, '#F7F7F2', 1))
    ward += R(x + 236, Y - 32, 88, 40, '#151C3C') + R(x + 226, Y - 40, 108, 9, '#7885AE')
    # a hill they cannot get to
    hill = P(f'M4660 {Y + 8}Q4900 {Y - 10} 5080 {Y - 92}Q5190 {Y - 126} 5300 {Y - 84}Q5440 {Y - 10} 5600 {Y + 8}V{H}H4660Z', '#1C2850') + L(f'M4800 {Y - 12}Q4960 {Y - 34} 5080 {Y - 92}Q5190 {Y - 126} 5300 {Y - 84}', '#5A6BA3', 3, 'opacity=".7"')
    grave = G(f'translate(5190 {Y - 106})', E(0, 6, 60, 9, '#111839'), R(-34, -8, 68, 14, '#7E89AC', 2), P('M-23 -8V-62Q-23 -78 0 -78Q23 -78 23 -62V-8Z', '#A9B3CE'), P('M12 -8V-72Q23 -72 23 -62V-8Z', '#7682A8'), G('translate(-34 0)', L('M0 0L-8 -22M2 0L4 -28M4 0L16 -20', '#6E8E6A', 3), C(-9, -25, 7, '#F5F0E0'), C(4, -32, 8, '#F5E4A8'), C(18, -23, 7, '#F5F0E0'), C(-9, -25, 2.4, '#D9B24A'), C(4, -32, 2.6, '#C9962E'), C(18, -23, 2.4, '#D9B24A')))
    grass = ''.join(L(f'M{x} {Y + 10}q{q.randint(-3, 3)} -{q.randint(5, 10)} {q.randint(-6, 6)} -{q.randint(9, 20)}', q.choice(['#22305F', '#2C3B6C', '#1C2850']), 2.4) for x in list(range(2760, 4060, 9)) + list(range(4640, 5590, 9)))
    land = P(f'M0 {Y + 6}H1400Q1440 {Y + 10} 1470 {H}H0ZM2660 {H}Q2700 {Y + 8} 2760 {Y + 6}H{W}V{H}H2660Z', '#121A3C')
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + sea + hill + land + home + bubble + country + ward + grave + grass + '</svg>'
def far():
    q = random.Random(4); pts = 'M0 200'; x = 0
    while x < W - 400: s = q.randint(180, 380); pts += f'Q{x + s // 2} {q.randint(60, 190)} {x + s} {q.randint(150, 215)}'; x += s
    return f'<svg viewBox="0 0 {W} 260" width="{W}" height="260"><path d="{pts}Q{(x + W) // 2} 120 {W} 200V260H0Z" fill="#27325F"/></svg>'
def glint():
    q = random.Random(7); return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + ''.join(f'<path class="gl10" style="--w:{-q.uniform(0, 3):.1f}s" d="M{q.randint(1480, 2660)} {q.randint(Y, H - 2)}h{q.randint(16, 58)}" stroke="#F3EBD0" stroke-width="{q.uniform(1.6, 3.4):.1f}" stroke-linecap="round"/>' for _ in range(210)) + '</svg>'
def sky():
    q = random.Random(12)
    stars = ''.join(f'<i style="left:{q.uniform(0, 100):.1f}%;top:{q.uniform(0, 78):.1f}%;--s:{q.uniform(1, 2.6):.1f}px;--w:{-q.uniform(0, 5):.1f}s"></i>' for _ in range(80))
    clouds = ''.join(f'<i style="left:{x}%;top:{y}%;width:{w}%;height:{h}%;--w:{-i * 1.3}s"></i>' for i, (x, y, w, h) in enumerate(((44, 6, 46, 30), (60, 18, 50, 34), (38, 30, 52, 30), (66, 40, 46, 30), (48, 48, 40, 24), (72, 2, 36, 28))))
    rain = '<svg viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid slice">' + ''.join(f'<path style="--w:{-q.uniform(0, 1):.2f}s;--d:{q.uniform(.6, 1):.2f}s" d="M{q.randint(0, 1100)} -60l-9 46" stroke="#C6D3F0" stroke-width="1.6" stroke-linecap="round"/>' for _ in range(110)) + '</svg>'
    return f'<div class="stars">{stars}</div><img class="moon" src="moon.jpg" alt=""><svg class="lack10" viewBox="0 0 100 100"><path d=""/></svg><div class="clouds"><b></b>{clouds}</div><div class="rain10">{rain}</div><canvas class="fall"></canvas>'
def cover():
    q = random.Random(3)
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><linearGradient id="ocsky" x2="0" y2="1"><stop offset="0" stop-color="#0D1433"/><stop offset="1" stop-color="#47558C"/></linearGradient><rect width="300" height="400" fill="url(#ocsky)"/>' + ''.join(C(q.randint(0, 300), q.randint(60, 300), f'{q.uniform(.5, 1.3):.1f}', '#fff') for _ in range(50)) + C(196, 164, 92, '#F3EBD0', 'opacity=".1"') + C(196, 164, 80, '#F3EBD0', 'opacity=".12"')
            + '<clipPath id="ocm"><circle cx="196" cy="164" r="67"/></clipPath><image href="/assets/issues/moon.jpg" x="125" y="93" width="142" height="142" clip-path="url(#ocm)"/>' + P('M0 352Q90 326 180 344T300 340V400H0Z', '#121A3C') + deer(262, 350, .5) + person(196, 350, .9) + '</svg>')
