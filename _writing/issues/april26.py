"""April 2026: the last month in the optics lab (gallery 2026-04-14_1835, 2026-04-30_1338)."""
import random
from things import P, L, R, C, G, lg

DOWN = 'x2="0" y2="1"'
CHIPS = ['#F4F2EA', '#17716B', '#B5301C', '#1E9A5C']  # the squares laid out on the table

def defs():
    return ('<defs><radialGradient id="ab" cx=".38" cy=".28" r=".8"><stop stop-color="#5C7396"/><stop offset=".32" stop-color="#2F4364"/><stop offset=".75" stop-color="#172339"/><stop offset="1" stop-color="#0B1220"/></radialGradient>'
            '<radialGradient id="ahot"><stop stop-color="#FFE3D6"/><stop offset=".25" stop-color="#FF5A3C" stop-opacity=".9"/><stop offset="1" stop-color="#FF2A14" stop-opacity="0"/></radialGradient>'
            + lg('at', (0, '#8F9294'), (.5, '#BFC1C0'), (1, '#D3D3CF'), d=DOWN) + lg('aw', (0, '#D8D1BE'), (1, '#EFEADC'), d=DOWN) + lg('ap', (0, '#50565E'), (.3, '#22262B'), (1, '#08090B')) + lg('as', (0, '#F2F3F3'), (.4, '#8B9094'), (1, '#D5D8DA')) + '</defs>')

def at(X, z): return 800 + X / z, 262 + 520 / z

def table():
    a, b, c, d = at(-1250, 1), at(1250, 1), at(1250, 2.7), at(-1250, 2.7)
    out = P(f'M{d[0]:.0f} {d[1]:.0f}L{c[0]:.0f} {c[1]:.0f}L{b[0]:.0f} {b[1]:.0f}V960H{a[0]:.0f}V{a[1]:.0f}Z', 'url(#at)') + L(f'M{d[0]:.0f} {d[1]:.0f}L{c[0]:.0f} {c[1]:.0f}', '#F6F6F2', 2)
    z = 1.02
    while z < 2.68:
        for i in range(-14, 15):
            x, y = at(i * 84, z)
            if -30 < x < 1630: out += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{6.6 / z:.1f}" ry="{3 / z:.1f}" fill="#34383B"/><path d="M{x - 6.6 / z:.1f} {y + 1.2:.1f}A{6.6 / z:.1f} {3 / z:.1f} 0 0 0 {x + 6.6 / z:.1f} {y + 1.2:.1f}" fill="none" stroke="#F4F4F0" stroke-width="1"/>'
        z += .1 * z ** 1.2
    return out

def chips():
    out = ''; q = random.Random(4)
    for c, (X, n) in enumerate(((170, 5), (242, 5), (310, 7), (374, 8))):
        for k in range(n):
            z = 1.62 - k * .062; w = 25 - c * 2.6; j = q.uniform(-5, 5)
            pts = [at(X + j + u * w, z + v * .024) for u, v in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
            out += P('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z', CHIPS[c]) + L(f'M{pts[3][0]:.0f} {pts[3][1]:.0f}L{pts[2][0]:.0f} {pts[2][1]:.0f}', '#2A2D2F', 1.6, .5)
    return out

def post(x, y0, y1, w=15):
    return P(f'M{x - w * 2.6} {y1 - 6}L{x + w * 3.4} {y1 - 10}L{x + w * 3.8} {y1 + 5}L{x - w * 2.3} {y1 + 10}Z', '#15181B') + R(x - w * .42, y0, w * .84, y1 - y0, 'url(#as)') + R(x - w, (y0 + y1) / 2, w * 2, (y1 - y0) / 2, 'url(#ap)', 3) + R(x + w, (y0 + y1) / 2 + 12, 14, 13, '#2B3035', 3)

def ball(x, y, r):
    bolts = ''.join(C(f'{x + dx * r:.0f}', f'{y + dy * r:.0f}', 3.6, '#C9CFD4') for dx, dy in ((-.9, .12), (-.5, .17), (0, .2), (.5, .17), (.9, .12)))
    return (post(x, y + r * .8, y + r * 1.42, r * .11) + C(x, y, r, 'url(#ab)') + f'<circle class="fill" cx="{x}" cy="{y}" r="{r}" fill="url(#ahot)"/>'
            + f'<path d="M{x - r * 1.09:.0f} {y + r * .02:.0f}Q{x} {y + r * .34:.0f} {x + r * 1.09:.0f} {y + r * .02:.0f}L{x + r * 1.09:.0f} {y + r * .13:.0f}Q{x} {y + r * .46:.0f} {x - r * 1.09:.0f} {y + r * .13:.0f}Z" fill="#26354F" stroke="#5B6F90" stroke-width="1.5"/>' + bolts
            + P(f'M{x - r * .26:.0f} {y - r * .96:.0f}V{y - r * 1.1:.0f}H{x + r * .26:.0f}V{y - r * .96:.0f}Q{x} {y - r * .88:.0f} {x - r * .26:.0f} {y - r * .96:.0f}Z', '#101317') + f'<ellipse cx="{x}" cy="{y - r * 1.1:.0f}" rx="{r * .26:.0f}" ry="{r * .07:.0f}" fill="#2C3239"/>')

def fellow(c=''):
    """The postdoc, from behind. He is still working."""
    return (f'<g class="fellow {c}">' + R(-150, -84, 156, 100, '#1B1F24', 6) + R(-143, -77, 142, 86, '#DCE9EE', 2) + ''.join(L(f'M-134 {y}h{w}', '#7C98A5', 3) for y, w in ((-64, 70), (-53, 104), (-42, 86), (-31, 112), (-20, 60)))
            + R(-80, 16, 16, 16, '#1B1F24') + '<g class="arm">' + L('M50 32Q88 8 84 -48', '#3E4C5E', 23) + C(84, -60, 12, '#C99A78') + '</g>' + P('M-52 130Q-60 26 -18 12Q4 4 26 12Q66 26 58 130Z', '#4A5A6E') + L('M-34 60Q4 76 42 58', '#3A4757', 3) + P('M-10 14V-14H18V14Q4 24 -10 14Z', '#C99A78')
            + P('M-26 -30Q-30 -76 4 -78Q38 -76 34 -30Q30 -6 4 -6Q-22 -6 -26 -30Z', '#1C1715') + P('M-28 -38q-8 2 -4 14l6 4ZM36 -38q8 2 4 14l-6 4Z', '#C99A78') + P('M-40 130V66Q4 54 48 66V130Z', '#22262B') + R(-4, 128, 14, 60, '#15181B') + '</g>')

def lab():
    box = P('M1290 432V300L1462 292V440Z', '#C79A5C') + P('M1462 292L1530 306V430L1462 440Z', '#A97C42') + P('M1318 322L1412 318V392L1318 394Z', '#F2EFE6') + L('M1328 336V364M1334 336V364M1341 336V364M1345 336V364M1352 336V364M1360 336V364M1364 336V364M1372 336V364M1380 336V364M1386 336V364M1394 336V364', '#2B2B2B', 3) + L('M1328 376H1398', '#8A857A', 3)
    mon = ('<g class="mon">' + R(990, 126, 270, 196, '#16191D', 9) + R(1000, 136, 250, 172, '#FBFAF5', 2) + R(1108, 322, 34, 60, '#16191D') + R(1070, 378, 110, 10, '#16191D', 4)
           + L('M1030 150V284H1236', '#4B5157', 2) + '<clipPath id="afit"><rect x="1031" y="172" width="208" height="111"/></clipPath><path class="fit" clip-path="url(#afit)" d="" fill="none" stroke="#D9351F" stroke-width="3" stroke-linecap="round"/><g class="dots"></g><text class="rr" x="1040" y="164" font-size="17" font-weight="600" fill="#24292E"></text></g>')
    mirror = (post(800, 512, 650, 17) + P('M768 430H832V520H768Z', '#14171B') + G('translate(800 474)', '<g class="mirror">' + R(-8, -40, 16, 80, '#23282D', 4) + R(-15, -32, 8, 64, 'url(#as)', 3) + R(8, -26, 18, 10, '#5C646B', 3) + R(8, 16, 18, 10, '#5C646B', 3) + '</g>'))
    laser = P('M1330 520H1600V612H1330Z', '#181B1F') + P('M1330 520L1350 500H1600V520Z', '#343A41') + R(1318, 548, 14, 26, '#6B737A', 3) + R(1420, 540, 120, 48, '#F1EFE7', 3) + P('M1452 578L1474 548L1496 578Z', '#F2C230') + L('M1474 558V568M1474 573V574', '#1B1B1B', 3) + C(1390, 564, 6, '#FF4A2E') + P('M1330 612H1600V622H1350Z', '#0B0C0E')
    fibre = L('M330 588C420 690 560 720 720 690S1080 640 1190 600S1300 470 1250 400', '#7E6A08', 9, .35).replace('M330 588', 'M330 594') + '<path class="fibre" d="M330 584C420 684 560 712 720 684S1080 634 1190 594S1300 464 1250 394" fill="none" stroke="#F0D21E" stroke-width="7" stroke-linecap="round"/><path class="run" d="M330 584C420 684 560 712 720 684S1080 634 1190 594S1300 464 1250 394" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="7 93"/>'
    port = P('M448 440L474 436V500L448 496Z', '#0E1013') + '<ellipse cx="474" cy="468" rx="9" ry="32" fill="#2A3037"/><ellipse class="mouth" cx="475" cy="468" rx="6" ry="24" fill="#050608"/>'
    desk = R(-700, 402, 3000, 16, '#8D7B5E') + R(-700, 418, 3000, 420, '#BDB5A2')
    return (f'<svg class="lab" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{defs()}<rect x="-700" y="-900" width="3000" height="1900" fill="url(#aw)"/>' + P('M-700 60H2300V72H-700Z', '#C4BCA6')
            + G('translate(676 330) scale(.92)', fellow()) + desk + box + mon + table() + chips() + '<ellipse cx="350" cy="672" rx="190" ry="26" fill="#3D4043" opacity=".35"/>' + laser + ball(326, 446, 142) + port + C(330, 578, 25, '#0E1013') + L('M330 578V596', '#0E1013', 14) + fibre + mirror
            + '<g class="beam"><path class="b1" d="M1318 561L792 474" stroke="#FF3B22" stroke-width="3.500"/><path class="b2" d="M792 474L475 468" stroke="#FF3B22" stroke-width="3.500"/><path class="bg1" d="M1318 561L792 474" stroke="#FF3B22" stroke-width="13" opacity=".2"/><path class="bg2" d="M792 474L475 468" stroke="#FF3B22" stroke-width="13" opacity=".2"/><circle cx="792" cy="474" r="22" fill="url(#ahot)"/><circle class="spot" cx="475" cy="468" r="30" fill="url(#ahot)"/></g></svg>')

def boxes():
    """The grey boxes the samples lived in, a label on each."""
    return '<h1 lang="zh" aria-label="差不多该结束了">' + ''.join(f'<span aria-hidden="true" style="--h:{h};--r:{r}deg"{" class=brk" if i == 3 else ""}><i></i><b>{c}</b></span>' for i, (c, h, r) in enumerate(zip('差不多该结束了', (1.16, .92, 1.0, 1.24, .96, 1.08, .9), (-1.6, 1, -.6, 1.4, -1, .5, -1.8)))) + '</h1>'

def mask():
    """The one thing taken: a respirator with pink filters."""
    can = lambda k: G(f'scale({k} 1)', P('M44 -34L66 -40L76 30L52 40Z', '#EFC414') + P('M66 -42L100 -54Q118 -50 128 -30L132 18Q126 38 110 42L76 34Z', '#E0218A') + P('M100 -54Q118 -50 128 -30L132 18L112 14L106 -34Z', '#F05AAE') + L('M112 -26L118 8M119 -26L124 6', '#B01468', 3))
    return ('<g fill="none" stroke="#5E6468" stroke-width="8" stroke-linecap="round"><path d="M-40 -40C-60 -120 60 -120 40 -40"/><path d="M-42 26C-120 90 -60 150 0 148S130 90 42 26"/></g>' + can(1) + can(-1)
            + P('M0 -74C20 -70 34 -40 50 -10L46 34Q24 66 0 66T-46 34L-50 -10C-34 -40 -20 -70 0 -74Z', '#1D4A52') + P('M0 -52L22 -22L30 30Q14 50 0 50T-30 30L-22 -22Z', '#6D7274') + P('M-17 4H17L22 34Q10 44 0 44T-22 34Z', '#4B5053') + L('M-10 14H10M-12 22H12M-10 30H10', '#7F8587', 2.4))

def leaving():
    q = random.Random(30)
    tubes = ''.join(G(f'translate({x} 70)', R(-150, -16, 300, 14, '#8F897A', 3), f'<rect class="tube t{i}" x="-142" y="-3" width="284" height="13" rx="6"/>') for i, x in enumerate((1330, 860, 420)))
    trees = ''.join(C(f'{q.uniform(96, 330):.0f}', f'{q.uniform(236, 372):.0f}', f'{q.uniform(22, 50):.0f}', q.choice(['#4F8F3A', '#6BAA48', '#87BF58', '#3E7A34'])) for _ in range(34))
    out = '<clipPath id="adoor"><rect x="110" y="236" width="212" height="454"/></clipPath><g clip-path="url(#adoor)">' + R(110, 236, 212, 454, '#CDE6EE') + R(262, 330, 70, 90, '#F3EDDD') + trees + R(110, 400, 212, 300, '#86B84E') + P('M206 400H232L330 690H128Z', '#EFE5CF') + R(150, 340, 15, 142, '#5B4128') + P('M110 470L240 452L322 500V520L230 480L110 500Z', '#5E8F3A', ) + '</g>'
    door = out + '<g class="door">' + R(110, 236, 212, 454, '#7C5D3C') + R(140, 268, 152, 170, '#A9C4C6') + L('M140 330L230 268M160 420L292 300', '#D6E5E4', 6, .6) + C(300, 480, 9, '#D8CFB8') + '</g>' + '<path d="M104 696V230H328V696" fill="none" stroke="#5E452B" stroke-width="13"/>'
    sun = P('M116 690H316L700 900H60Z', '#FFF3BE').replace('/>', ' class="sun"/>')
    sign = R(160, 170, 112, 42, '#1C2A22', 5) + '<text x="216" y="200" text-anchor="middle" font-size="27" font-weight="800" fill="#5CF29A" class="exit">EXIT</text>'
    bench = R(520, 560, 700, 20, '#1B1E22', 3) + R(540, 580, 660, 150, '#A9A595') + L('M760 580V730M980 580V730', '#8B8778', 3) + ''.join(R(x, 600, 40, 7, '#5E5B50', 3) for x in (630, 850, 1070))
    cal = G('translate(700 552)', P('M-76 6V-22H76V6Z', '#22252A') + P('M-76 -22L-60 -62H92L76 -22Z', '#3A3F46') + G('translate(4 -8)', R(-62, -8, 122, 7, '#D7DCDF', 1) + P('M-62 -8V8L-52 -1ZM-34 -14H0V6H-26L-34 14Z', '#B9C0C5') + R(-28, -13, 24, 9, '#CFE3B8')))
    toy = G('translate(884 560)', R(-26, -20, 52, 20, '#E9DFF2', 3) + P('M-19 -20Q-22 -48 0 -50T19 -20Z', '#F3A6B8') + C(0, -60, 21, '#FBE4D2') + P('M-22 -62Q-20 -88 0 -86T22 -62Q8 -74 -22 -62Z', '#F3A6B8') + C(-7, -58, 2.4, '#33221C') + C(8, -58, 2.4, '#33221C') + L('M-4 -50q4 4 8 0', '#33221C', 2))
    knife = G('translate(1010 556)', R(-58, -7, 74, 8, '#7D848A', 2) + L('M-48 -6V0M-40 -6V0M-32 -6V0', '#50565B', 2) + P('M20 -7H30L26 1H20Z', '#C9CFD3') + P('M44 -2L82 -8Q76 3 52 3Z', '#DDE2E5'))
    globe = G('translate(1140 486) scale(.52)', ball(0, 0, 120))
    hook = R(410, 300, 70, 12, '#6D6350', 3) + L('M445 312V330Q445 342 434 338', '#6D6350', 5)
    desk = R(1290, 560, 330, 16, '#8D7B5E') + R(1310, 576, 14, 154, '#6D5D44') + G('translate(1560 560)', L('M0 0V-70L-44 -118', '#2B3035', 7) + P('M-70 -100L-30 -140L-22 -108L-50 -84Z', '#D9351F') + '<path class="lit" d="M-68 -98L-196 0H34L-48 -84Z" fill="#FFE7A0"/>')
    who = G('translate(1440 476) scale(.94)', fellow('late'))
    return (f'<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{defs()}' + R(-200, -200, 2000, 930, 'url(#aw)') + R(-200, 700, 2000, 400, '#A39C8B') + L('M-200 700H1800', '#837C6B', 4) + tubes + bench + cal + toy + knife + globe + desk
            + '<rect class="dark d0" x="-200" y="-200" width="2000" height="1400"/><rect class="dark d1" x="-200" y="-200" width="2000" height="1400"/><rect class="dark d2" x="-200" y="-200" width="2000" height="1400"/>' + door + sun + sign + '<g class="nightdesk">' + desk + '</g>' + who + hook + G('translate(440 408) scale(.8)', f'<g class="mask">{mask()}</g>') + '</svg>')

def cover():
    label = lambda x, y, w, h, c, r_: G(f'translate({x} {y}) rotate({r_})', R(-w / 2 - 6, -h, w + 12, h, '#7F8283', 3), R(-w / 2 - 6, -h, w + 12, 8, '#A4A7A7', 2), R(-w / 2, -h + 16, w, 46, '#FAF8F2'), f'<text y="{-h + 51}" text-anchor="middle" font-size="34" font-weight="500" fill="#17191B">{c}</text>')
    top = ''.join(label(44 + i * 54, 274, 42, h, c, r_) for i, (c, h, r_) in enumerate(zip('差不多', (92, 76, 84), (-1, 1, 0)))); low = ''.join(label(56 + i * 58, 358, 44, h, c, r_) for i, (c, h, r_) in enumerate(zip('该结束了', (74, 70, 78, 68), (0, -1, 1, 0))))
    return (f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice">{defs().replace("id=" + chr(34) + "a", "id=" + chr(34) + "ca")}<rect width="300" height="400" fill="#E4DDCB"/>' + (G('translate(222 146)', ball(0, 0, 60)) + L('M-6 214Q60 262 150 236T214 214', '#F0D21E', 5)).replace('url(#a', 'url(#ca') + L('M-4 88L164 142', '#FF3B22', 2.4) + C(164, 142, 9, 'url(#cahot)') + R(0, 270, 300, 130, '#A5A9AA') + ''.join(C(x * 26 + 12, y, 2, '#33383D') for x in range(12) for y in (374, 392) if x > 3) + top + low + '</svg>')
