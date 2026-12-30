"""December 2025: two arks in a dream. The day they are finished everyone goes home on time; then the water comes."""
import math, random
def P(d, f, more=''): return f'<path d="{d}" fill="{f}" {more}/>'
def L(d, s, w=2, more=''): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
def R(x, y, w, h, f, r=0, more=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {more}/>'
def C(x, y, r, f, more=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {more}/>'
def E(x, y, a, b, f, more=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {more}/>'
def G(t, *a, c='', s=''):
    if t and c: return G(t, G('', *a, c=c, s=s))  # a moving class must not undo the placing
    return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" style={chr(34)}{s}{chr(34)}" if s else ""}{f" transform={chr(34)}{t}{chr(34)}" if t else ""}>{"".join(a)}</g>'
RED, GREEN = ('#A63C2B', '#7F2A20', '#C65B43', '#5B1D18'), ('#2F5158', '#213C43', '#4A7078', '#162A30')

HULL = 'M12 172Q500 246 988 158Q982 262 942 338Q912 398 820 402H182Q88 400 58 344Q18 268 12 172Z'
def ark(u, col, words, size=128, seed=1, snow=True):
    """A ship with a house on it, still on its blocks."""
    q = random.Random(seed); a, dk, lt, low = col
    top = lambda x: 172 + 74 * (1 - ((x - 500) / 488) ** 2) * .94 - (x - 500) * .014
    plates = ''.join(L(f'M{14 + k * 7} {198 + k * 46}Q500 {262 + k * 40} {984 - k * 8} {186 + k * 46}', dk, 1.6, 'opacity=".75"') for k in range(1, 5)) + ''.join(L(f'M{x} {top(x) + 6 + (k % 2) * 46:.0f}v{42 + (k % 3) * 4}', dk, 1.5, 'opacity=".6"') for k, x in enumerate(q.randint(60, 940) for _ in range(34)))
    rust = ''.join(P(f'M{x} {top(x) + 24:.0f}q{q.randint(2, 5)} {q.randint(30, 60)} 0 {q.randint(60, 110)}q-5 -40 0 -{q.randint(50, 60)}Z', '#D98A4E' if col is RED else '#8A5B3C', 'opacity=".35"') for x in (q.randint(60, 930) for _ in range(11)))
    ports = ''.join(C(x, f'{top(x) + 26:.0f}', 9.5, dk) + C(x, f'{top(x) + 26:.0f}', 6.5, '#FFDD8F', 'class="pt"') for x in range(96, 930, 62))
    win = lambda x, y: R(x, y, 24, 28, '#4A2A1C', 2) + R(x + 3, y + 3, 18, 22, '#FFD98A', 1, f'class="pt" style="--w:{q.uniform(0, 4):.1f}s"') + L(f'M{x + 12} {y + 3}v22M{x + 3} {y + 14}h18', '#4A2A1C', 1.8)
    house = P('M250 214V112H760V212Q500 236 250 214Z', '#B98A58') + ''.join(L(f'M252 {y}H758', '#8E6338', 1.6) for y in range(126, 220, 14)) + ''.join(win(x, 132) for x in range(276, 740, 52)) + P('M222 118L300 48H712L788 118Z', '#6B4A33') + ''.join(L(f'M{300 + i * 41} 50L{222 + i * 56.6:.0f} 116', '#4F3524', 1.8) for i in range(11)) + R(590, 14, 34, 54, '#8E4A38', 2) + R(584, 8, 46, 11, '#6B3428', 2)
    white = (P('M214 116Q250 82 296 43Q500 34 716 43Q756 78 796 116Q770 124 744 112Q716 126 688 110Q640 122 604 108Q560 124 520 108Q470 122 430 110Q390 124 350 110Q300 124 268 110Q240 124 214 116Z', '#F2F5F7') + P('M580 6Q606 -8 634 7L630 13H584Z', '#F2F5F7')) if snow else ''
    rail = L('M14 156Q500 230 986 142', '#E9EDEF', 4) + ''.join(L(f'M{x} {top(x) - 17:.0f}v18', '#DDE3E6', 2.6) for x in range(24, 985, 32))
    marks = ''.join(f'<text x="{926 - i * 4}" y="{260 + i * 26}" font-size="13" fill="#F4EFE2" opacity=".85">{12 - i * 2}</text>' for i in range(5))
    anchor = C(116, 262, 15, low) + L('M116 252V296M98 286Q116 306 134 286M106 262H126', '#1A1D20', 6) + L('M116 252V296M98 286Q116 306 134 286', '#7B8287', 2)
    return (f'<defs><clipPath id="{u}h"><path d="{HULL}"/></clipPath><linearGradient id="{u}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset=".3" stop-color="{a}"/><stop offset="1" stop-color="{dk}"/></linearGradient></defs>{house}{white}'
            + P(HULL, f'url(#{u}g)') + f'<g clip-path="url(#{u}h)">{plates}{rust}' + P('M0 352Q500 392 1000 340V420H0Z', low) + L('M0 352Q500 392 1000 340', '#F4EFE2', 4) + f'</g>{ports}{marks}{anchor}{rail}'
            + (f'<text x="{500 if len(words) > 4 else 510}" y="{338 if size > 120 else 336}" text-anchor="middle" font-size="{size}" class="nm" fill="#F7F1E1">{words}</text>' if words else ''))

def blocks():
    out = ''
    for x in range(150, 880, 90): out += R(x, 400, 46, 16, '#7A5B3C') + R(x + 5, 416, 36, 16, '#8E6C48') + R(x - 3, 432, 52, 16, '#6B4E33')
    pole = ''.join(L(f'M{x} 128V450', '#7E858B', 4.5) for x in (-6, 60, 940, 1006)) + ''.join(L(f'M{a} {y}H{b}', '#7E858B', 4) + R(a - 6, y - 7, b - a + 12, 7, '#A98252') for a, b in ((-6, 60), (940, 1006)) for y in (210, 300, 390)) + L('M-6 300L60 210M940 390L1006 300M-6 450L60 390', '#7E858B', 3)
    return out + pole

def yard():
    q = random.Random(31)
    crane = lambda x, k, c: G(f'translate({x} 0) scale({k} 1)', L('M0 640V96M54 640V96', c, 9) + ''.join(L(f'M0 {y}L54 {y + 54}M54 {y}L0 {y + 54}', c, 4) for y in range(100, 620, 54)) + L('M-250 96H330M-250 70H330', c, 7) + ''.join(L(f'M{i} 96l19 -26l19 26', c, 3) for i in range(-250, 320, 38)) + L('M27 70V16L-250 70M27 16L330 70', c, 4) + R(-20, 96, 40, 38, c, 3) + L('M-190 96V214', c, 3) + L('M-190 214q0 16 12 16t10 -14', c, 5))
    town = ''.join(R(x, y, w, 700 - y, '#7F8AA0') + ''.join(R(x + 8 + i * 15, y + 12 + j * 20, 6, 9, '#F6D79A') for i in range(max(1, w // 15 - 1)) for j in range(6) if q.random() < .4) for x, y, w in ((-40, 470, 80), (60, 430, 58), (140, 488, 90), (560, 440, 66), (640, 480, 80), (1390, 410, 62), (1470, 458, 90), (1560, 430, 70), (980, 460, 70)))
    stack = P('M300 640L312 300H344L356 640Z', '#8791A5') + R(309, 316, 38, 13, '#B8606A') + ''.join(f'<circle class="smoke" style="--w:{-i * 1.8:.1f}s" cx="328" cy="288" r="{17 + i * 2}" fill="#E8E3E6"/>' for i in range(5))
    lamp = lambda x: L(f'M{x} 800V560Q{x} 540 {x + 34} 540', '#39414D', 6) + P(f'M{x + 22} 546h28l40 262h-108Z', '#FFE5A8', 'opacity=".2"') + E(x + 36, 545, 15, 6, '#FFF0C4')
    return ('<svg class="back" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="dsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B5D80"/><stop offset=".42" stop-color="#A592A8"/><stop offset=".68" stop-color="#F0B79B"/></linearGradient></defs>'
            f'<rect x="-500" y="-900" width="2600" height="1900" fill="url(#dsk)"/>{stack}{town}{crane(470, 1, "#5F6A80")}{crane(1330, -1, "#59637A")}' + P('M-500 612Q300 584 800 600T2100 588V1000H-500Z', '#DCE2EA') + '</svg>'), ('<svg class="fore" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + P('M-500 792Q200 768 800 784T2100 776V1000H-500Z', '#EEF1F5') + lamp(1016) + P('M-500 872Q400 852 900 866T2100 860V1000H-500Z', '#FAFBFC') + '</svg>')

def crew():
    """Fourteen of them, walking out of the yard to the left."""
    q = random.Random(12); out = ''; coats = ['#3B5876', '#5A6B4A', '#8E4A38', '#4A4F5C', '#2F4A4F', '#A8793C']; hats = ['#F0C21E', '#F4F1E8', '#E2702E', '#F0C21E']
    for i in range(14):
        c, hat = coats[i % 6], hats[i % 4]; k = q.uniform(.92, 1.1); skin = ['#E2B08C', '#C99A78', '#EBC1A0'][i % 3]
        legs = lambda n: G('', L('M0 -34L-11 -17L-9 0', '#2B3038', 9) + L('M0 -34L9 -18L15 -3', '#20242B', 9) if n == 0 else L('M0 -34L1 -17L5 0', '#2B3038', 9) + L('M0 -34L-3 -18L-13 -9', '#20242B', 9), c=f'lg{n}')
        load = [L('M-7 -58L-16 -40', c, 7) + R(-26, -40, 18, 15, '#7A4B2C', 2) + L('M-23 -40q6 -8 12 0', '#4B2D1A', 2), L('M-7 -58L-13 -40', c, 7) + R(-18, -40, 9, 19, '#C5483A', 3) + R(-17, -44, 7, 5, '#E9E4D8', 1), L('M-6 -60L-21 -62L-17 -74', c, 7) + C(-16, -78, 3, '#FF9A4A', 'class="cig"'), L('M7 -60L22 -72', c, 7) + L('M22 -72L30 -88', skin, 5), ''][i % 5]
        body = P('M-12 -66Q0 -74 12 -66L14 -32H-14Z', c) + L('M-14 -42H14', '#E9E4D8', 2.4, 'opacity=".55"') + R(-3, -76, 7, 9, skin) + C(-1, -82, 9.5, skin) + P('M-12 -84Q-12 -97 0 -97T11 -84Z', hat) + R(-16, -86, 27, 3.4, hat, 1.6)
        bike = (''.join(f'<g transform="translate({x} -17)"><g class="wh"><circle r="17" fill="none" stroke="#22262B" stroke-width="3"/><path d="M-17 0H17M0 -17V17M-12 -12L12 12M12 -12L-12 12" stroke="#8A9097" stroke-width="1"/></g></g>' for x in (-54, 4)) + L('M4 -17L-10 -46L-46 -44L-24 -17L-10 -46M-24 -17H4M-54 -17L-44 -52L-52 -56M-14 -50h12', '#1F5F8B', 3.4)) if i in (3, 8, 12) else ''
        inner = G('translate(26 0)' if bike else '', legs(0), legs(1), body, load if not bike else L('M-7 -58L-60 -54', c, 7)) + (G('translate(-14 0)', bike) if bike else '')
        out += f'<g class="wk" style="--w:{i * 2.3 + q.uniform(0, .9):.1f}s;--y:{q.uniform(0, 34):.0f}px;--k:{k:.2f}"><g transform="scale({k:.2f})">{E(0, 1, 26, 5, "#B4BDCB")}{inner}</g></g>'
    return f'<svg class="crew" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g transform="translate(0 824)">{out}</g></svg>'

def flood():
    """The margin: a town, two arks seen from the bow, and the water as high as you have read."""
    q = random.Random(8); town = ''
    for x, y, w in ((-20, 560, 96), (84, 470, 78), (170, 610, 90), (300, 520, 84), (392, 596, 120), (30, 690, 110), (240, 700, 90), (350, 742, 100)):
        f = '#8C99AE' if y < 600 else '#6B788F'; town += R(x, y, w, 1010 - y, f) + ''.join(R(x + 10 + i * 18, y + 16 + j * 27, 8, 13, '#FFE0A0', 1, f'class="lamp" style="--w:{q.uniform(0, 5):.1f}s"') for i in range(w // 18 - 1) for j in range((1000 - y) // 27) if q.random() < .36)
    town += R(196, 566, 5, 46, '#5B667B') + L('M180 580H216M186 570H210', '#5B667B', 3) + P('M100 470L122 430L144 470Z', '#6B788F') + L('M0 860Q90 890 180 860T360 860T540 860', '#4F5A70', 3)
    def bow(x, col, n):
        a, dk, lt, low = col
        return G('', G('', R(-62, -196, 124, 74, '#B98A58', 2), ''.join(L(f'M-62 {y}H62', '#8E6338', 1.4) for y in (-182, -168, -154, -140)), ''.join(R(z, -178, 22, 28, '#FFD98A', 1, 'stroke="#4A2A1C" stroke-width="2.500"') for z in (-46, -11, 24)), P('M-80 -192L0 -252L80 -192Z', '#6B4A33'), P('M-84 -188Q-40 -236 0 -260Q40 -236 84 -188Q60 -182 44 -194Q20 -180 0 -194Q-22 -180 -44 -194Q-62 -182 -84 -188Z', '#F2F5F7'),
                 P('M-104 -140Q0 -112 104 -140Q100 -40 44 26Q18 56 0 64Q-18 56 -44 26Q-100 -40 -104 -140Z', a), P('M0 -122Q56 -122 104 -140Q100 -40 44 26Q18 56 0 64Z', dk), P('M-84 -30Q-60 6 -44 26Q-18 56 0 64Q18 56 44 26Q60 6 84 -30Q0 6 -84 -30Z', low), L('M-84 -30Q0 6 84 -30', '#F4EFE2', 3), L('M0 -122V62', lt, 3), L('M-104 -140Q0 -112 104 -140', '#F4F6F7', 5), C(-46, -78, 9, '#1A1D20'), C(46, -78, 9, '#1A1D20'), L('M-46 -78V-48M46 -78V-48', '#1A1D20', 4), c='bobs', s=f'--w:{-n * 1.7}s'), c=f'bw b{n}')
    wave = lambda y, f, o: P(f'M-200 {y}' + ''.join(f'q25 {-11 if i % 2 else 11} 50 0' for i in range(22)) + 'V1700H-200Z', f, f'opacity="{o}"')
    return ('<svg viewBox="0 0 500 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="fsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF1F5" stop-opacity="0"/><stop offset=".5" stop-color="#E9D3CF"/><stop offset="1" stop-color="#F0B79B"/></linearGradient></defs>'
            f'<rect x="-200" width="900" height="1100" fill="url(#fsk)"/>{town}{bow(352, GREEN, 1)}{bow(150, RED, 0)}<g class="sea"><g class="wv">{wave(0, "#3F7F93", .55)}</g><g class="wv w2">{wave(12, "#1F5871", .62)}</g></g></svg>')

# ── the cabins ──
def room(i, w, h):
    K = '#2A1E18'; person = lambda x, y, s, top, hair='#1E1A1A', skin='#E2B08C', more='': G(f'translate({x} {y}) scale({s})', P('M-20 44Q-20 16 0 14T20 44Z', top), C(0, 0, 13, skin), P('M-14 0Q-16 -16 0 -16T14 0Q8 -7 0 -7T-14 0Z', hair), more)
    cat = lambda x, y, f, t=0: G(f'translate({x} {y}) rotate({t})', E(0, 0, 25, 13, f), C(-20, -5, 9.5, f), P('M-28 -10L-27 -20L-20 -14ZM-20 -14L-13 -20L-12 -9Z', f), L('M24 2Q34 -6 26 -14', f, 6), L('M-25 -4h4M-19 -4h4', K, 1.6), c='nap2')
    if i == 0:   # the spider who used to live under the radiator
        return R(14, 52, 72, 44, '#E9E4D8', 3) + ''.join(L(f'M{x} 54V94', '#B9B2A2', 4) for x in range(22, 84, 10)) + L('M96 4V40', '#F4F1E8', 1.4) + G('translate(96 48)', L('M-3 0L-16 -8L-20 4M-3 3L-16 4L-19 15M3 0L16 -8L20 4M3 3L16 4L19 15', K, 2), E(0, 5, 7.5, 9, '#4B3426'), C(0, -5, 4.6, K), c='dang') + L('M120 4L140 24M140 4V34M140 14L124 20', '#F4F1E8', 1, 'opacity=".8"')
    if i == 1:   # three cats, steamed-popcorn smell
        return R(8, 66, 124, 20, '#C5574A', 7) + R(8, 82, 124, 14, '#7A5B3C', 2) + cat(42, 58, '#D9B08A') + cat(94, 60, '#F4F1E8') + E(99, 57, 11, 6, '#1E1A1A') + cat(70, 40, '#3A3430') + ''.join(L(f'M{x} 26q5 -6 0 -12t0 -12', '#F6E7B8', 2, f'class="stm" style="--w:{-j * .8}s"') for j, x in enumerate((50, 68, 86)))
    if i == 2:   # hotpot
        return R(16, 70, 108, 8, '#8E6338', 2) + R(24, 78, 7, 20, '#6B4A33') + R(109, 78, 7, 20, '#6B4A33') + P('M46 52H94Q92 70 82 70H58Q48 70 46 52Z', '#C98A3A') + E(70, 52, 24, 5, '#EFD9B8') + P('M62 48H78L74 28H66Z', '#B5742C') + E(108, 66, 12, 5, '#F4F1E8') + E(108, 64, 9, 3, '#B9854A') + E(31, 66, 13, 5, '#F4F1E8') + P('M22 65q5 -7 9 -1q5 -7 9 1Z', '#D9665A') + ''.join(L(f'M{x} 24q6 -6 0 -12t0 -10', '#fff', 2.6, f'class="stm" style="--w:{-j * .9}s"') for j, x in enumerate((60, 72, 84)))
    if i == 3:   # the king of grilled cold noodles
        return R(14, 74, 112, 24, '#5E6468', 3) + R(22, 68, 96, 7, '#22262B', 2) + person(98, 34, 1, '#F4F1E8', more=P('M-14 -10H14V-20Q14 -30 0 -30T-14 -20Z', '#fff')) + G('translate(54 64)', P('M-28 0Q0 -9 28 0V4H-28Z', '#E8C48A'), L('M-20 -1Q0 -7 20 -1', '#B5392A', 3), c='flipn') + L('M84 58L66 62', '#8D8677', 5) + ''.join(L(f'M{x} 50q5 -6 0 -12', '#fff', 2.4, f'class="stm" style="--w:{-j * .7}s"') for j, x in enumerate((38, 54)))
    if i == 4:   # a game until seven in the morning
        return R(76, 26, 54, 38, '#17191D', 3) + R(80, 30, 46, 30, '#6FB2E8', 1, 'class="scr"') + R(98, 64, 10, 10, '#17191D') + R(62, 74, 74, 6, '#8E6338', 1) + person(34, 44, 1.05, '#4A5A6E') + R(26, 74, 26, 9, '#22262B', 4) + G('translate(16 14)', '<circle r="11" fill="#F4F1E8" stroke="#2A1E18" stroke-width="2"/>', L('M0 0V6M0 0L-4 5', K, 2))
    if i == 5:   # 我好香
        return G('translate(70 58)', E(0, 14, 30, 27, '#E8B678'), E(0, 20, 19, 19, '#FBEBD2'), C(-18, -12, 8, '#D79A58'), C(18, -12, 8, '#D79A58'), L('M-26 6L-44 -10M26 6L44 -10', '#E8B678', 10), C(-9, 0, 3, K), C(9, 0, 3, K), C(-15, 7, 4, '#F09A8A'), C(15, 7, 4, '#F09A8A'), P('M-3 5H3L0 9Z', '#C5574A'), c='hug') + ''.join(P(f'M{x} {y}l2.500 -7l2.500 7l7 2.500l-7 2.500l-2.500 7l-2.500 -7l-7 -2.500Z', '#FFF0B8', f'class="stm" style="--w:{-x / 40:.1f}s"') for x, y in ((18, 24), (112, 20), (120, 62)))
    if i == 6:   # won at the claw machine
        box = R(30, 8, 80, 88, 'none', 4, 'stroke="#C5483A" stroke-width="6"') + L('M70 10V30M60 42L62 32H78L80 42', '#8D8677', 4, 'class="dang"')
        plush = lambda x, y, f, g2: C(x, y, 14, f) + C(x - 10, y - 12, 5, f) + C(x + 10, y - 12, 5, f) + E(x, y + 5, 7, 5, g2) + C(x - 5, y - 2, 1.8, K) + C(x + 5, y - 2, 1.8, K)
        return R(33, 11, 74, 82, '#CFE6EE', 0, 'opacity=".35"') + plush(50, 78, '#E7C04A', '#FFF3CF') + plush(88, 78, '#6FA8A0', '#DDF0EA') + plush(69, 60, '#D9789A', '#FBE3EA') + box
    if i == 7:   # ten years old, the face going white
        return G('translate(66 62)', E(8, 8, 36, 19, '#D9A04E'), L('M42 2Q60 -8 58 -24', '#E3B36A', 10, 'class="wagt"'), L('M-14 20V34M0 22V34M28 22V34M38 18V34', '#C98E3E', 9), C(-30, -12, 18, '#D9A04E'), E(-37, -5, 12, 10, '#F6EBDD'), P('M-20 -28Q-8 -24 -12 0Q-22 -2 -24 -14Z', '#B87C30'), E(-46, -9, 4, 3, K), C(-34, -16, 2.4, K), L('M-46 -4q4 6 10 2', K, 2)) + E(118, 94, 13, 4, '#5B8DB8')
    if i == 8:   # wake me up when the century ends
        return R(8, 58, 124, 40, '#7A5B3C', 3) + R(14, 44, 40, 20, '#F4F1E8', 7) + C(38, 46, 12, '#E2B08C') + P('M26 44Q26 30 40 32T50 46Q42 38 26 44Z', '#1E1A1A') + G('', P('M46 52Q84 38 130 54V84H46Z', '#4C6FA8'), L('M66 48V84M88 46V84M110 49V84', '#7F9CCB', 4), c='brth') + ''.join(f'<text x="{52 + j * 13}" y="{26 - j * 8}" font-size="{11 + j * 3}" fill="#F4F1E8" class="stm" style="--w:{-j * .9}s">z</text>' for j in range(3))
    if i == 9:   # drunk, on the phone, with a guitar
        return person(70, 34, 1.15, '#8E4A38', more=C(-7, 4, 3, '#E8705A') + C(7, 4, 3, '#E8705A') + E(0, 7, 3, 4, '#7A2A20')) + G('translate(72 72) rotate(-18)', E(-14, 0, 17, 14, '#D9953C'), E(6, 0, 12, 10, '#D9953C'), C(-6, 0, 5, K), R(12, -3, 48, 6, '#6B4A33', 1), L('M-24 0H58', '#F4F1E8', 1), c='strum') + R(18, 74, 9, 22, '#3E7A5A', 2) + R(20, 66, 5, 9, '#3E7A5A', 1) + G('', L('M118 40V22L130 18V36', '#FFF0B8', 2.6), C(115, 41, 4, '#FFF0B8'), C(127, 37, 4, '#FFF0B8'), c='stm')
    if i == 10:  # this term's stack is two centimetres thinner
        s = lambda x, n: ''.join(R(x + (j * 7 % 5) - 2, 90 - j * 5, 46, 4, ['#F4F1E8', '#E4DDCB', '#FBF9F2'][j % 3]) for j in range(n))
        return R(8, 95, 124, 5, '#8E6338') + s(18, 15) + s(78, 9) + L('M126 50V20M122 50H130M122 20H130', '#E2702E', 2) + L('M66 20H124', '#E2702E', 1.6, 'stroke-dasharray="4 4"')
    plaid = lambda x, a, b2, c2: R(x, 22, 30, 66, a) + ''.join(R(x, y, 30, 5, b2, 0, 'opacity=".75"') for y in range(28, 86, 15)) + ''.join(R(z, 22, 5, 66, c2, 0, 'opacity=".75"') for z in (x + 5, x + 19)) + ''.join(L(f'M{x + 2 + j * 5} 88v9', a, 2) for j in range(6))
    return L('M12 18H128', '#6B4A33', 5) + G('', plaid(28, '#D9803A', '#4E8F6A', '#F0D9A8'), c='swg') + G('', plaid(82, '#B5302A', '#1F4F3A', '#F4EFE2'), c='swg', s='--w:-1.300s')

ROOMS = [('t1218-2319', 'The spider from under the bathroom radiator'), ('t1223-0103', 'Three cats'), ('t1225-1821', 'Hotpot with sesame sauce'), ('t1220-1702', 'Grilled cold noodles'), ('t1221-0121', 'Gaming until seven in the morning'), ('t1224-0557', 'A hamster with open arms'),
         ('t1218-1805', 'A claw machine'), ('t1229-1842', 'A golden retriever, ten years old'), ('t1231-2221', 'Somebody asleep until next year, or next century'), ('t1225-0345', 'A drunk with a guitar'), ('t1214-2053', 'Two stacks of lecture notes'), ('t1201-0304', 'Two plaid scarves')]
def afloat(which):
    """One of the two, cut open: six cabins, each a way back to its post."""
    a, dk, lt, low = (RED, GREEN)[which]; pick = ROOMS[which * 6:which * 6 + 6]; walls = ('#C99A66', '#B98A72', '#8FA39A', '#C9A15C', '#6E7F9A', '#B98A9A')
    cells = ''
    boards = ''.join(L(f'M0 {z}H148', '#2A1E18', 1, 'opacity=".16"') for z in (18, 36, 54, 72, 90))
    for i, (href, name) in enumerate(pick):
        x, y = 172 + (i % 3) * 156, (76, 196)[i // 3]
        cells += f'<a class="cab" href="#{href}" aria-label="{name}"><g transform="translate({x} {y})">{R(0, 0, 148, 108, walls[(i + which * 2) % 6], 2)}{boards}{R(0, 100, 148, 8, "#6B4A33")}<g transform="translate(4 2)">{room(which * 6 + i, 148, 108)}</g><rect class="dim" width="148" height="108" fill="#0C1626"/><rect width="148" height="108" rx="2" fill="none" stroke="#4A2F20" stroke-width="7"/></g></a>'
    hull = 'M24 178Q90 196 150 190V322H660V188Q730 188 776 168Q770 300 706 356Q672 384 610 386H196Q124 384 92 350Q36 292 24 178Z'
    return (f'<g class="ship s{which}"><g class="bobs" style="--w:{-which * 2.1}s">' + R(150, 62, 510, 262, '#4A2F20', 3) + P('M112 70L206 -16H606L698 70Z', '#6B4A33') + ''.join(L(f'M{206 + i * 40} -14L{112 + i * 58.6:.0f} 68', '#4F3524', 2) for i in range(11)) + R(500, -58, 34, 58, '#8E4A38', 2) + ''.join(f'<circle class="smoke" style="--w:{-j * 1.8:.1f}s" cx="517" cy="-66" r="{11 + j * 2}" fill="#8FA0BC"/>' for j in range(4)) + cells
            + P(hull, a) + P('M60 270Q104 300 150 304V322H660V302Q716 292 752 262Q738 326 706 356Q672 384 610 386H196Q124 384 92 350Q72 324 60 270Z', low) + L('M24 178Q90 196 150 190M660 188Q730 188 776 168', '#E9EDEF', 5) + ''.join(L(f'M{x} {y}v-20', '#DDE3E6', 3) for x, y in ((34, 180), (64, 188), (98, 192), (130, 192), (684, 188), (716, 184), (748, 176))) + L('M34 158Q80 174 130 172M684 168Q716 166 748 156', '#DDE3E6', 3) + '</g></g>')

def sea():
    q = random.Random(77); st = ''.join(C(q.randint(-200, 2000), q.randint(-500, 470), f'{q.uniform(.8, 2.3):.1f}', '#FFF6DC', f'class="str" style="--w:{q.uniform(0, 6):.1f}s"') for _ in range(190))
    wave = lambda y, f, a, n: f'<g class="wv{n}">' + P(f'M-400 {y}' + ''.join(f'q50 {-a if i % 2 else a} 100 0' for i in range(28)) + 'V1500H-400Z', f) + '</g>'
    glow = ''.join(E(x, y, w, 3, '#FFD98A', f'opacity=".{o}" class="str" style="--w:{x % 5}s"') for x, y, w, o in ((330, 742, 120, 5), (420, 768, 80, 4), (300, 800, 60, 3), (1180, 742, 120, 5), (1090, 770, 70, 4), (1230, 806, 60, 3)))
    return ('<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" role="group" aria-label="Two arks on a calm sea at night, cut open to show the cabins"><defs><linearGradient id="nsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1428"/><stop offset="1" stop-color="#27466B"/></linearGradient></defs>'
            f'<rect x="-400" y="-700" width="2400" height="1500" fill="url(#nsk)"/>{st}<g class="far">{wave(640, "#1D4460", 7, 1)}</g><g class="fl1" transform="translate(792 388) scale(.9)">{afloat(1)}</g><g class="mid" display="none">{wave(246, "#183E58", 9, 2)}</g><g class="fl0" transform="translate(64 412) scale(.9)">{afloat(0)}</g>{wave(716, "#123650", 11, 2)}{glow}{wave(830, "#0B263C", 14, 1)}</svg>')

def cover():
    w = lambda x, y, k, c, h: G(f'translate({x} {y}) scale({k})', L('M0 -34L-11 -17L-9 0M0 -34L9 -18L15 -3', '#2B3038', 9), P('M-12 -66Q0 -74 12 -66L14 -32H-14Z', c), C(-1, -82, 9.5, '#E2B08C'), P('M-12 -84Q-12 -97 0 -97T11 -84Z', h), R(-16, -86, 27, 3.4, h, 1.6))
    return ('<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="decsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E9DBB"/><stop offset=".75" stop-color="#F0B79B"/></linearGradient></defs><rect width="300" height="400" fill="url(#decsky)"/>' + P('M0 338Q150 322 300 334V400H0Z', '#EEF1F5')
            + G('translate(30 82) scale(.33)', ark('ck2', GREEN, '正常下班', 150, 4)) + G('translate(-26 196) scale(.34)', ark('ck1', RED, '所有工作人员', 134, 3)) + ''.join(w(x, y, k, c, h) for x, y, k, c, h in ((60, 366, .34, '#3B5876', '#F0C21E'), (112, 362, .34, '#8E4A38', '#F4F1E8'), (160, 368, .36, '#5A6B4A', '#E2702E'), (222, 364, .34, '#4A4F5C', '#F0C21E'))) + '</svg>')
