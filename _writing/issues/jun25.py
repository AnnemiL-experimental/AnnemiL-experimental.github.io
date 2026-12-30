"""June 2025: the armed gang. Deer from their photographs of 11 June: the lawn with clover, the black car, the brick hall, the one with velvet on its antlers."""
import random
from sep25 import P, L, R, C, E, G
FUR = [('#A8683C', '#8A5230', '#7A4526'), ('#B57A48', '#966038', '#7E4E2C'), ('#96603A', '#7B4A2B', '#683C22')]
def leg(x, y, f, hind, c, still):
    up = P('M-13 -10Q-13 14 0 40L9 39Q15 14 16 -12Z', f) if hind else P('M-9 -8L-5 41H5L10 -8Z', f)
    low = P('M-4.500 -3L-3 36H4L5 -3Z', f) + P('M-4 35H5L6 44H-6Z', '#241A16')
    return f'<g transform="translate({x} {y})"><g{"" if still else f" class={chr(34)}lg6 {c}{chr(34)}"}>{up}<g transform="translate({4 if hind else 0} 40)"><g{"" if still else f" class={chr(34)}sh6 {c}{chr(34)}"}>{low}</g></g></g></g>'
def deer(k=0, buck=False, still=False, spots=False):
    """Side on, facing left, hooves at y 0."""
    f, d, dd = FUR[k]
    horn = L('M-76 -168Q-86 -186 -78 -204M-82 -188L-96 -200M-70 -168Q-66 -190 -54 -204M-63 -190L-48 -190', '#6F5138', 8) + L('M-76 -168Q-86 -186 -78 -204M-82 -188L-96 -200M-70 -168Q-66 -190 -54 -204M-63 -190L-48 -190', '#C9A67C', 5) if buck else ''
    head = '<g class="nod6">' + P('M-82 -166Q-88 -190 -78 -200Q-66 -188 -70 -166Z', dd) + horn + P('M-64 -164Q-76 -177 -92 -171Q-110 -163 -121 -154Q-124 -145 -112 -142Q-94 -140 -78 -143Q-62 -149 -64 -164Z', f) + P('M-121 -154Q-124 -145 -112 -142Q-100 -141 -92 -142Q-100 -149 -110 -151Z', '#F2E5D2') + E(-119, -152, 4.4, 3.6, '#1A1412') + E(-91, -160, 7, 5.4, '#D9B58C') + E(-91, -160, 4.6, 4.2, '#17110F') + C(-92.5, -161.5, 1.3, '#fff') + '<g transform="translate(-68 -164)"><g class="ear6">' + P('M-6 0Q-6 -24 16 -32Q20 -10 6 4Z', d) + P('M-1 -2Q0 -18 13 -25Q14 -10 5 0Z', '#E9C9AE') + '</g></g></g>'
    neck = P('M-64 -74Q-74 -116 -88 -146L-62 -154Q-52 -128 -31 -110L-32 -76Z', f) + P('M-66 -86Q-74 -118 -86 -144L-76 -146Q-66 -120 -58 -84Z', '#E8CFB2')
    dots = ''.join(E(x, y, 3.2, 2.6, '#F4E6D0') for x, y in ((-30, -108), (-14, -112), (2, -108), (18, -112), (34, -108), (50, -104), (-22, -96), (-6, -98), (10, -96), (26, -98), (42, -94))) if spots else ''
    return (leg(-32, -82, dd, 0, 'q3', still) + leg(38, -84, dd, 1, 'q1', still)
            + '<g transform="translate(62 -108)"><g class="tl6">' + P('M-6 -4Q14 -8 16 16Q10 30 2 26Q-4 12 -8 6Z', '#FBF5EA') + P('M-6 -5Q12 -9 15 12Q6 4 -8 4Z', d) + '</g></g>'
            + P('M-60 -104Q-40 -122 -4 -117Q36 -123 58 -110Q74 -96 64 -74Q40 -66 10 -71Q-28 -64 -48 -74Q-64 -86 -60 -104Z', f) + P('M-46 -75Q-20 -66 10 -71Q36 -67 56 -72Q30 -82 6 -80Q-24 -78 -46 -75Z', '#EFDCC2') + L('M-44 -114Q0 -122 48 -113', d, 3, 'opacity=".7"') + dots
            + leg(-46, -82, f, 0, 'q1', still) + leg(48, -84, f, 1, 'q3', still)
            + f'<g transform="translate(-46 -92)"><g class="nk6"><g transform="translate(46 92)">{neck}{head}</g></g></g>')
def one(*a, **k): return f'<svg viewBox="-130 -212 214 216" aria-hidden="true">{deer(*a, **k)}</svg>'
def face(k=0, buck=False):
    f, d, dd = FUR[k]
    horn = ''.join(G(f'scale({s} 1)', L('M12 -52Q16 -80 32 -92M18 -74L8 -92M24 -84L42 -80', '#6F5138', 11), L('M12 -52Q16 -80 32 -92M18 -74L8 -92M24 -84L42 -80', '#C9A67C', 7)) for s in (1, -1)) if buck else ''
    ears = ''.join(f'<g transform="scale({s} 1) translate(20 -44)"><g class="ear6">{P("M-4 6Q10 -26 58 -30Q56 2 8 18Z", d)}{P("M6 4Q18 -16 48 -22Q42 -2 12 12Z", "#E9C9AE")}</g></g>' for s in (1, -1))
    eyes = ''.join(E(x, -14, 10, 9, '#E3C29C') + E(x, -14, 7.4, 7.2, '#17110F') + f'<g class="eye6">{C(x - 2, -16.5, 2.4, "#fff")}</g>' for x in (-23, 23))
    return P('M-17 0Q-24 70 -64 340H64Q24 70 17 0Z', f) + P('M-16 34Q-20 80 -10 120Q0 128 10 120Q20 80 16 34Z', '#F2E5D2') + horn + ears + P('M-28 -40Q-34 -8 -17 28Q-14 48 0 48Q14 48 17 28Q34 -8 28 -40Q16 -60 0 -60Q-16 -60 -28 -40Z', f) + P('M-14 -52Q0 -26 14 -52Q0 -60 -14 -52Z', d) + P('M-17 26Q-14 48 0 48Q14 48 17 26Q8 18 0 18Q-8 18 -17 26Z', '#F2E5D2') + P('M-10 24Q0 18 10 24Q8 35 0 37Q-8 35 -10 24Z', '#1A1412') + L('M0 37V41Q-5 45 -9 42M0 41Q5 45 9 42', '#5B3B26', 1.8) + eyes
def crowd(w, h, n, seed):
    """The end of the road: all of them, looking at you."""
    q = random.Random(seed); out = ''
    for row, (y, s) in enumerate(((h - 170, .92), (h - 100, 1.2))):
        m = n - row
        for i in range(m): out += G(f'translate({(i + .5) * w / m + q.uniform(-14, 14):.0f} {y + q.uniform(-16, 16):.0f}) scale({s * q.uniform(.92, 1.06):.2f})', f'<g class="fc6" style="--w:{-q.uniform(0, 6):.1f}s">{face(q.randrange(3), q.random() < .24)}</g>')
    return out
def car(x, y, k, body, lite):
    return G(f'translate({x} {y}) scale({k})', E(0, 4, 118, 12, '#23262B', 'opacity=".4"'), R(-96, -22, 26, 28, '#111317', 5), R(70, -22, 26, 28, '#111317', 5), P('M-100 -14Q-108 -52 -92 -66L-72 -72Q-60 -112 -44 -116H44Q60 -112 72 -72L92 -66Q108 -52 100 -14Z', body), P('M-62 -73Q-52 -106 -40 -108H40Q52 -106 62 -73Z', '#8FA6B0'), P('M-20 -73L0 -108H26L6 -73Z', '#B9CBD1', 'opacity=".6"'), P('M-108 -76Q-100 -84 -86 -76L-84 -68H-104ZM108 -76Q100 -84 86 -76L84 -68H104Z', body), P('M-92 -58L-56 -50L-60 -40Q-84 -40 -94 -46ZM92 -58L56 -50L60 -40Q84 -40 94 -46Z', lite), R(-50, -48, 100, 12, '#0C0E11', 3), L('M-56 -53H56', '#C9CED2', 2.6), P('M-88 -30H88L82 -16H-82Z', '#0C0E11'), R(-22, -34, 44, 13, '#EDEDE6', 1))
def street():
    q = random.Random(61)
    def puff(x, y, w, h, tones, n):
        # many small tufts inside an oval, dark below and light on top
        pts = []
        while len(pts) < n * 5:
            u, v = q.uniform(-1, 1), q.uniform(-1, 1); m = u * u + v * v
            if m < 1 and q.random() < 1.2 - m * .7: pts.append((u, v))
        pts.sort(key=lambda t: t[1] * -.6 + q.uniform(-.5, .5)); pal = ['#27402A', '#31502F', '#3B5E36'] if tones is deep else ['#3A5B33', '#4C7440', '#5F8747'] if tones is mid else ['#4C7440', '#7FA055', '#9DBA68']
        s_ = max(6, min(17, (w * h) ** .5 / 11)); return ''.join(E(f'{x + u * w * .5:.0f}', f'{y + v * h * .5:.0f}', f'{s_ * q.uniform(.7, 1.5):.0f}', f'{s_ * q.uniform(.5, 1):.0f}', pal[min(2, max(0, int(1.5 - v * 1.3 + q.uniform(-.7, .7))))]) for u, v in pts)
    deep, mid, lit = ['#31502F', '#3B5E36', '#284428'], ['#4C7440', '#5A834A', '#44693A'], ['#7FA055', '#93B262']
    out = '<linearGradient id="j6s" x2="0" y2="1"><stop stop-color="#DCDDEB"/><stop offset="1" stop-color="#F6EBE0"/></linearGradient><rect x="-400" width="2400" height="900" fill="url(#j6s)"/>'
    out += puff(800, 336, 1000, 96, mid, 60) + L('M330 90L700 292M330 118L700 302', '#5C6068', 2) + R(322, 60, 13, 350, '#5B4A3E') + R(296, 86, 66, 8, '#5B4A3E')
    out += G('translate(470 300)', R(0, 0, 150, 92, '#EDEAE2'), P('M-14 4L74 -54L164 4Z', '#7E828A'), ''.join(R(x, 26, 22, 34, '#7C93A0', 1) for x in (16, 62, 110)), R(-8, 56, 166, 6, '#D5D1C7'))
    out += P('M-400 420Q300 372 756 368H860Q1300 372 2000 420V900H-400Z', '#7FA357') + P('M770 372H846L1900 900H-300Z', '#8C8F93') + P('M770 372L-300 900H-372L764 372ZM846 372L1900 900H1972L852 372Z', '#D2CFC7')
    out += P('M806 372H811L828 900H789Z', '#E3C25A')
    out += ''.join(E(x, y, a := q.uniform(1.6, 3.4), a * .8, '#F5F6EA') for x, y in ((q.uniform(-380, 1980), q.uniform(430, 760)) for _ in range(900)) if abs(x - 808) > (y - 372) * 2.12 + 60)
    out += R(140, 330, 22, 130, '#4A3A2E') + puff(110, 250, 520, 330, deep, 95) + R(985, 330, 14, 84, '#4A3A2E') + puff(992, 290, 240, 170, mid, 46)
    # the hall
    brick = '<pattern id="j6b" width="36" height="20" patternUnits="userSpaceOnUse"><rect width="36" height="20" fill="#C08D80"/><rect x=".5" y=".5" width="17" height="9" fill="#9C4238"/><rect x="18.5" y=".5" width="17" height="9" fill="#A84B3E"/><rect x="-8.5" y="10.500" width="17" height="9" fill="#93392F"/><rect x="9.500" y="10.500" width="17" height="9" fill="#A34539"/><rect x="27.500" y="10.500" width="17" height="9" fill="#93392F"/></pattern>'
    win = lambda x, y, w, h: R(x - 10, y - 10, w + 20, h + 20, '#F3F0E8') + R(x, y, w, h, '#94B4B2') + L(f'M{x + w / 3:.0f} {y}v{h}M{x + 2 * w / 3:.0f} {y}v{h}M{x} {y + h / 2}h{w}', '#F3F0E8', 4) + R(x - 16, y + h + 8, w + 32, 9, '#F3F0E8') + L(f'M{x - 10} {y - 17}h{w + 20}', '#7A2F2A', 11, 'stroke-dasharray="7 3" style="stroke-linecap:butt"')
    out += brick + R(1188, 56, 900, 382, 'url(#j6b)') + R(1176, 36, 900, 24, '#F3F0E8') + win(1240, 110, 84, 100) + win(1400, 110, 84, 100) + win(1240, 280, 84, 110) + win(1560, 110, 84, 100) + win(1560, 280, 84, 110)
    out += R(1396, 262, 92, 164, '#F3F0E8') + R(1408, 280, 68, 146, '#2F4A40') + P('M1380 262L1442 224L1504 262Z', '#F3F0E8') + ''.join(R(1372 - i * 10, 424 + i * 10, 140 + i * 20, 10, c) for i, c in enumerate(('#D9D4CA', '#C8C2B7', '#D9D4CA', '#C8C2B7'))) + L('M1372 380L1326 424V470M1372 380V424M1349 402V448', '#1E2022', 5)
    out += puff(1240, 430, 130, 66, mid, 16) + puff(1580, 440, 190, 76, mid, 22) + L('M1700 -10Q1500 70 1290 40Q1180 30 1090 80', '#4A3A2E', 9) + puff(1330, 20, 640, 130, lit, 70) + puff(1110, 78, 170, 90, lit, 22)
    out += G('translate(1130 330)', R(-8, 0, 16, 250, '#F6F5F0'), P('M-10 0L0 -12L10 0Z', '#F6F5F0'), R(-14, 240, 28, 14, '#E4E2DA'), L('M8 30H60M8 14Q30 14 40 30', '#1E2022', 4), P('M16 44Q16 36 26 38Q38 26 48 38Q58 36 58 44V104H16Z', '#F6F5F0', 'stroke="#8FA3AC" stroke-width="2"'), '<text x="37" y="66" text-anchor="middle" font-size="13" fill="#23303A">Ogden</text><text x="37" y="81" text-anchor="middle" font-size="13" fill="#23303A">Hall</text><text x="37" y="97" text-anchor="middle" font-size="11" fill="#23303A">1924</text>')
    herd = ((210, 590, .92, 0, 0, 1), (430, 516, .56, 1, 0, 1), (1270, 560, .84, 2, 1, 0), (1010, 446, .36, 1, 0, 0), (1500, 590, 1, 1, 0, 0), (60, 520, .6, 2, 0, 1), (610, 438, .3, 0, 0, 1))
    for x, y, s, k, bk, flip in sorted(herd, key=lambda t: t[1]): out += E(x, y + 2, 66 * s, 8 * s, '#4C6E36', 'opacity=".6"') + G(f'translate({x} {y}) scale({-s if flip else s} {s})', f'<g class="st6{" eat6" if y in (516, 446, 520) else ""}">{deer(k, bool(bk), True)}</g>')
    return f'<svg class="street" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{out}{car(884, 486, .5, "#A9AEB3", "#FFF6D8")}{car(690, 574, 1.02, "#1C2230", "#FFF6D8")}</svg>'
def lawn():
    q = random.Random(17); W, H = 760, 820; tuft = ''.join(L(f'M{x} {y}q-2 -7 -5 -11M{x} {y}q0 -8 1 -13M{x} {y}q3 -6 6 -9', q.choice(['#76994F', '#9ABB70', '#6E9149']), 1.8) for x, y in ((q.randint(12, W - 12), q.randint(20, H - 6)) for _ in range(150)))
    clover = ''.join(''.join(C(x + a, y + b, 2.1, '#F7F7EE') for a, b in ((0, 0), (2.4, 1), (-2.3, 1), (0, -2.4), (1.4, 3))) for x, y in ((q.randint(8, W - 8), q.randint(8, H - 8)) for _ in range(95)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{tuft}{clover}</svg>'
def cover():
    q = random.Random(2)
    return '<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><rect width="300" height="400" fill="#86A95D"/>' + ''.join(C(q.randint(0, 300), q.randint(0, 400), f'{q.uniform(.8, 1.8):.1f}', '#F5F6EA') for _ in range(170)) + P('M96 0H204L262 400H38Z', '#CFCBC1') + L('M91 34H209M81 100H219M71 170H229M60 244H240', '#A8A398', 1.6) + G('translate(0 56)', crowd(300, 400, 4, 5).replace('scale(1.2', 'scale(.8').replace('scale(1.1', 'scale(.74')) + '</svg>'
