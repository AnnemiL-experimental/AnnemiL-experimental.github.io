"""September 2026: a subway car whose screws have come loose, and the hand with the pretty pliers (black, a Leatherman: their word).
The tattoo, the bear, the cakes, the cat in the bath and the bench are after their own photographs (gallery 2026-09)."""
import math, re, random
from things import P, L, R, C, G, lg, tabby

E_ = lambda x, y, rx, ry, f, o=1: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{o}"/>'
DOWN = 'x2="0" y2="1"'
SPAN = 1600, 640  # one stretch of the car
STEEL = ('#DDE1DF', '#B9C0BE', '#8D9694', '#5E6866')

# ── screws and pliers ──
def screw(u='', a=0):
    """Head of a crosshead screw, 40 across, at 0 0."""
    return (f'<svg class="sc14" viewBox="-20 -20 40 40" aria-hidden="true"><circle r="18" fill="#6F7977"/><circle r="16.500" cy="-.8" fill="#C9D0CD"/><circle r="14" cy="-.4" fill="#A9B2AF"/>'
            f'<path d="M-13-6A14 14 0 0 1 6-13" fill="none" stroke="#F4F7F5" stroke-width="2.4" stroke-linecap="round"/><g transform="rotate({a})"><path d="M-2.600-10h5.200v7.400H10v5.200H2.600V10h-5.200V2.600H-10v-5.200h7.400Z" fill="#39423F"/><path d="M-2.600-10h5.200v2h-5.200ZM-10-2.600h7.400v1.600H-10Z" fill="#1F2523"/></g></svg>')

# traced from a photograph taken straight above the hand (fingers to the right there)
TAT = ('M1395 430Q1440 470 1470 560Q1505 680 1502 830Q1480 900 1405 965L1375 955Q1385 800 1378 740Q1400 620 1395 560Z',
       'M1228 640Q1270 590 1340 562L1372 570Q1365 610 1318 650L1305 685Q1265 672 1230 682Z',
       'M1268 795L1310 850L1360 850Q1345 890 1310 935L1285 960L1262 945Q1270 870 1268 795Z',
       'M832 465Q860 380 935 320Q1000 285 1045 300Q1050 320 1030 345Q960 360 895 440L940 475Q890 470 845 487Z',
       'M885 105Q920 70 985 52Q1050 70 1100 130Q1150 185 1162 235L1165 290Q1200 360 1215 425Q1270 380 1325 368L1335 385Q1300 440 1250 470L1240 540Q1215 570 1215 640Q1225 760 1228 860Q1225 960 1205 1030Q1170 1120 1100 1205L1080 1195Q1090 1130 1075 1000Q1105 1060 1132 1110Q1175 1050 1195 980Q1205 930 1190 890Q1170 830 1165 790Q1070 840 975 815L990 865L1025 855Q1015 920 990 980L960 960Q920 900 870 845Q850 780 835 715Q760 665 710 655Q680 670 672 692Q700 715 735 735Q745 780 700 820L640 858Q590 830 540 775Q470 830 370 935Q260 1010 120 1070L135 1045L75 1055Q150 960 230 880Q320 800 370 730Q420 670 505 630Q515 560 505 500Q520 380 515 290Q505 230 490 180Q530 240 545 320Q560 440 580 545Q610 595 645 570Q660 510 635 440Q600 340 575 280Q575 210 555 150Q520 90 485 35Q570 90 605 200Q640 320 700 400Q770 500 880 545Q960 500 1050 482L1072 495Q1030 545 965 590Q1040 570 1110 605Q1110 640 1075 655Q1100 690 1145 700Q1140 620 1135 530Q1110 400 1120 320Q1100 270 1055 265Q980 200 930 165Q905 140 885 105Z')

def pliers():
    """Their black multitool, drawn from two photographs of it (the maker's lettering left off). Tip at 0 0, handles down.
    The halves cross at the bolt (0 176): the left jaw belongs to the right handle, so jaws and handles open together."""
    d = '<defs>' + lg('pl14', (0, '#55585A'), (.35, '#3B3D3F'), (1, '#28292B'), d='x2="1" y2="0"') + lg('pr14', (0, '#2A2B2D'), (.5, '#3F4143'), (1, '#1C1D1F'), d='x2="1" y2="0"') + lg('ph14', (0, '#4E5052'), (.2, '#37383A'), (.8, '#2B2C2E'), (1, '#151617'), d='x2="1" y2="0"') + lg('pd14', (0, '#66696A'), (.5, '#434547'), (1, '#2E3032'), d='x2=".8" y2="1"') + '</defs>'
    f1 = lambda v: f'{v:.1f}'
    def edge(m):   # the biting edge from the tip down: fine teeth, then coarse ones round the hollow
        p = [(1 if i % 2 else 3, 6 + i * 2.6) for i in range(22)]
        p += [(3 + 8 * math.sin(i / 14 * math.pi) + (0 if i % 2 else 3.2), 64 + i * 3) for i in range(15)]
        return ''.join(f'L{f1(m*x)} {f1(y)}' for x, y in reversed(p))
    def jaw(m, f):
        back = P(f'M{m*30} 96L{m*39} 108L{m*42} 146V174L{m*32} 196L{m*8} 200V112Z', '#17181A') + L(f'M{m*30} 97L{m*38.5} 109L{m*41} 146V173', '#6C7072', 1.5, .8)
        nose = P(f'M{m*1.5} 0L{m*6} 1L{m*21} 62L{m*32} 106L{m*35} 150L{m*30} 190H{m*6}V108{edge(m)}Z', f)
        return back + nose + P(f'M{m*6} 1L{m*21} 62L{m*12} 56L{m*3.4} 4Z', '#7B8082', .28) + L(f'M{m*6} 1L{m*21} 62L{m*32} 106', '#8A8F91', 1.3, .75)
    def handle(m):
        x = lambda v: f1(m * v)
        liner = P(f'M{x(-21)} 0C{x(-21)} -30 {x(21)} -30 {x(21)} 0V268H{x(-20)}Z', 'url(#pr14)') + L(f'M{x(-20)} 2V260', '#707476', 1.3, .7)
        if m > 0:   # the side with the long slot
            liner += P('M-13 44C-14 36-4 36-3 44C2 60 4 78 3 90C0 96-5 94-6 90C-10 76-12 60-13 44Z', '#08090A') + P('M-8 52C-4 64-1 78-1 88C-5 80-9 66-8 52Z', '#3A3C3E')
            cover = P('M22 24L10 27C4 38 11 58 9 78C7 96-7 98-8 116C-8 150-18 178-21 212V268H22Z', 'url(#ph14)') + L('M22 24L10 27C4 38 11 58 9 78C7 96-7 98-8 116C-8 150-18 178-21 212', '#8C9193', 1.4, .8)
            cover += L('M14 52l4 13M13 84q6 4 5 13M3 112l9 8M8 104l-5 15M1 134q8-3 13 5M-3 152l11 7', '#B9BDBE', .9, .5)
        else:   # the side where the blades look out
            liner += L('M13 34C16 60 14 78 19 102', '#08090A', 5) + L('M8 36Q6 28 14 32', '#08090A', 3) + C(12, 26, 1.8, '#08090A')
            cover = P('M-22 38L-7 40C-1 44-3 66 1 82C5 100 19 104 20 122V268H-22Z', 'url(#ph14)') + L('M-22 38L-7 40C-1 44-3 66 1 82C5 100 19 104 20 122V250', '#8C9193', 1.4, .8)
        cap = P('M-22 270H22V290Q20 306 8 308H-8Q-20 306-22 290Z', '#2A2B2D') + C(0, 288, 8, '#111213') + C(0, 288, 5.5, '#505355')
        disc = C(0, 0, 20.5, '#111213') + '<circle r="15" fill="none" stroke="#5E6163" stroke-width="9" stroke-dasharray=".9 1.5"/>' + C(0, 0, 9.5, '#45484A') + L('M-6.500-5A8.500 8.500 0 0 1 4-7.500', '#9CA1A3', 1.3, .8) + P('M0-4.200L3.600-2.100V2.100L0 4.200L-3.600 2.100V-2.100Z', '#0B0C0D')
        tang = P(f'M{x(-20)} -44L{x(8)} -40L{x(20)} -6V8H{x(-18)}Z', '#1A1B1D')
        return f'<g transform="translate({m*27} 228) rotate({-6*m})">{tang}{liner}{cover}{cap}{disc}</g>'
    right = jaw(1, 'url(#pr14)') + P('M2 112L10 104H20Q25 106 25 114V146H4L2 138Z', '#303234') + L('M2 112L10 104H20Q25 106 25 114V146', '#7B8082', 1.3, .8) + C(15, 127, 8, '#0E0F10') + C(15, 127, 5.8, '#55585A') + P('M15 124.200L17.400 125.600V128.400L15 129.800L12.600 128.400V125.600Z', '#0B0C0D')
    left = jaw(-1, 'url(#pl14)') + P('M-12 104L-4 110L-.5 122V146L-5 150L-9 134Z', '#E4E8E8') + L('M-9 110L-4.500 124V146', '#9AA2A3', 1.2) + C(-22, 134, 3.6, '#141516') + C(-22, 134, 2.3, '#4C4F51')
    bolt = C(0, 176, 34, '#121314') + C(0, 175.4, 32.6, 'url(#pd14)') + L('M-20 166A22 22 0 0 1 20 166', '#1B1C1E', 6.5, .85) + C(0, 178, 14.2, '#141516') + C(0, 178, 12.8, '#4B4E50') + L('M-29 160A33 33 0 0 1 8 144', '#A5AAAB', 1.4, .8)
    return d + f'<g class="jr14">{right}{handle(-1)}</g><g class="jl14">{left}{handle(1)}{bolt}</g>'

def hand():
    """Left hand from the back, closed round the handles, arm coming up from below. Pliers' tip at 0 0."""
    d = '<defs>' + lg('sk14', (0, '#E9C6B3'), (.3, '#F8E3D7'), (.7, '#F3D5C5'), (1, '#D9A993'), d='x2="1" y2="0"') + '</defs>'
    ink = '#25324A'
    # plain fingers closed over the handles: no knuckles, no creases (the user does not want joints drawn)
    F = ((-79, 352, 21, -4), (-36, 333, 22.5, -1), (10, 328, 23, 1), (54, 341, 21.5, 3))
    d += ('<defs>' + lg('sf14', (0, '#E2B9A7'), (.16, '#F1D5C7'), (.5, '#F6DFD3'), (.84, '#F0D2C3'), (1, '#DDB09D'), d='x2="1" y2="0"')
          + '<linearGradient id="sm14" gradientUnits="userSpaceOnUse" x1="0" y1="396" x2="0" y2="438"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="fm14" maskUnits="userSpaceOnUse" x="-130" y="290" width="260" height="160"><path d="M-130 290H130V450H-130Z" fill="url(#sm14)"/></mask><linearGradient id="sw14" gradientUnits="userSpaceOnUse" x1="0" y1="575" x2="0" y2="638"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="bm14" maskUnits="userSpaceOnUse" x="-130" y="360" width="260" height="290"><path d="M-130 360H130V650H-130Z" fill="url(#sw14)"/></mask>' + '</defs>')
    fingers = ''.join(f'<g transform="rotate({t} {x} 420)">' + P(f'M{x-w} {y+100}V{y+22}C{x-w} {y+7} {x-w+8} {y} {x} {y}S{x+w} {y+7} {x+w} {y+22}V{y+100}Z', 'url(#sf14)') + '</g>' for x, y, w, t in F)
    fingers = f'<g mask="url(#fm14)">{fingers}</g>'
    back = P('M-101 402C-101 392-94 386-80 386C-66 384-52 380-36 379C-20 377-4 375 12 376C30 376 46 380 56 386C72 386 80 394 84 408C102 440 112 476 104 520C92 566 66 590 62 640H-66C-68 590-104 560-108 500C-110 460-106 430-101 402Z', 'url(#sk14)')
    back = f'<g mask="url(#bm14)">{back}</g>'
    thumb = P('M58 566C92 552 112 520 122 476C128 446 122 412 106 384C100 366 92 350 78 346C62 344 58 360 64 380C74 410 80 436 74 462Z', 'url(#sk14)') + P('M66 356C68 346 80 346 88 356C96 368 98 382 94 388C82 390 68 376 66 356Z', '#FBEDE6') + L('M66 356C68 346 80 346 88 356', '#D9A28E', 1.4, .8) + L('M74 462Q72 486 60 506', '#C08670', 3, .45)
    arm = P('M-108 500C-104 560-68 590-66 640C-66 700-72 740-74 780C-82 900-90 1080-96 1300H98C92 1080 84 900 76 780C74 740 60 700 62 640C66 590 92 566 104 520Z', 'url(#sk14)')
    # where the photograph has it: across the whole back, knuckles to wrist
    tat = f'<g transform="translate(-12 509) rotate(-96) scale(.13) translate(-844 -588)" fill="{ink}" opacity=".93">' + ''.join(f'<path d="{t}"/>' for t in TAT) + '</g>'
    beads = ''.join(C(round(-70 + i * 14.6, 1), round(690 + 15 * math.sin((i + .5) / 10 * math.pi), 1), 9.4, '#17181B') + C(round(-73 + i * 14.6, 1), round(686 + 15 * math.sin((i + .5) / 10 * math.pi), 1), 2.4, '#8E949C') for i in range(10))
    bangle = L('M-76 738Q0 776 72 738', '#7E8886', 9) + L('M-76 736Q0 773 72 736', '#E6EBE9', 5) + L('M-40 752Q-10 760 16 759', '#fff', 2)
    return d + pliers() + f'<g transform="translate(0 62)">{arm}{back}{fingers}{tat}{thumb}{beads}{bangle}</g>'

def hand_svg(): return f'<svg class="hand14" viewBox="-200 -10 400 1300" aria-hidden="true"><g class="grip14">{hand()}</g></svg>'

def plate(i, ch, loose=None):
    """One panel of the ceiling with one character on it."""
    return f'<span class="pl14{" hangs" if loose is not None else ""}" style="--i:{i}"><b>{ch}</b>' + ''.join(f'<button type="button" tabindex="-1" class="s{k}{" out" if k == loose else ""}" aria-hidden="true">{screw(a=(i * 37 + k * 61) % 90)}</button>' for k in range(4)) + '</span>'

def corners(seed, loose):
    q = random.Random(seed)
    return '<span class="cr14" aria-hidden="true">' + ''.join(f'<i class="s{k}{" out" if k == loose else ""}">{screw(a=q.randint(0, 89))}</i>' for k in range(4)) + '</span>'

# ── the car ──
WIN = ((84, 420), (590, 420), (1096, 420)); WY, WH = 128, 262

def defs(): return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + lg('wl14', (0, '#F4F0E2'), (1, '#DDD7C4'), d=DOWN) + lg('st14', (0, '#EEF1EF'), (.3, '#BFC7C4'), (.6, '#DDE2E0'), (1, '#8C9693'), d=DOWN) + lg('so14', (0, '#F79A3A'), (1, '#D9701A'), d=DOWN) + lg('sy14', (0, '#FFD257'), (1, '#E9A81F'), d=DOWN) + lg('fl14', (0, '#4A4E50'), (1, '#2F3335'), d=DOWN) + lg('po14', (0, '#7E8886'), (.35, '#F6F8F7'), (.7, '#A7B0AD'), (1, '#6B7573'), d='x2="1" y2="0"') + '</defs></svg>'

def rr(x, y, w, h, r): return f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'

def car(skip=None, seats=True, label=''):
    """The inside wall, seen straight on, with holes where the windows are."""
    holes = ''.join(rr(x, WY, w, WH, 30) for x, w in WIN)
    s = f'<path fill-rule="evenodd" fill="url(#wl14)" d="M0 0H1600V590H0Z{holes}"/>' + R(0, 0, 1600, 22, '#C3CAC7') + R(0, 22, 1600, 34, '#FFFDEB') + R(0, 56, 1600, 7, '#9AA3A0') + ''.join(R(x, 22, 5, 34, '#A9B1AE') for x in range(160, 1600, 320))
    for k, (x, w) in enumerate(WIN):
        if k == skip: s += f'<path d="{rr(x, WY, w, WH, 30)}" fill="none" stroke="#3B4341" stroke-width="10"/>'; continue
        s += f'<path d="{rr(x-9, WY-9, w+18, WH+18, 38)}{rr(x, WY, w, WH, 30)}" fill-rule="evenodd" fill="#7F8986"/>' + f'<path d="{rr(x-5, WY-5, w+10, WH+10, 35)}" fill="none" stroke="#F2F5F3" stroke-width="2.500"/>' + P(f'M{x+40} {WY+WH-4}L{x+190} {WY+4}H{x+240}L{x+90} {WY+WH-4}Z', '#fff') .replace('/>', ' opacity=".08"/>') + ''.join(C(a, b, 4.500, '#A9B2AF') + L(f'M{a-2.500} {b}h5', '#39423F', 1.6) for a in (x + 2, x + w - 2) for b in (WY - 16, WY + WH + 16))
    s += R(0, 404, 1600, 6, '#C2BCA8') + R(0, 540, 1600, 50, '#B9B4A2') + ''.join(R(x, 556, 74, 5, '#8F8A79', 2) + R(x, 566, 74, 5, '#8F8A79', 2) for x in range(40, 1600, 130)) + R(0, 590, 1600, 50, 'url(#fl14)') + ''.join(C(random.Random(i).randint(0, 1600), 596 + i * 7 % 40, 1.6, '#7D8284', .7) for i in range(120))
    if seats:
        for g, x0 in enumerate((70, 582, 1094)):
            for i in range(4):
                x = x0 + i * 109; f = 'url(#so14)' if (g + i) % 2 else 'url(#sy14)'; dk = '#B85A10' if (g + i) % 2 else '#C98A12'
                s += P(f'M{x+6} 510V438Q{x+6} 418 {x+26} 418H{x+80}Q{x+100} 418 {x+100} 438V510Z', f) + P(f'M{x+18} 506V446Q{x+18} 432 {x+32} 432H{x+74}Q{x+88} 432 {x+88} 446V506Z', dk).replace('/>', ' opacity=".18"/>') + P(f'M{x} 506Q{x+53} 496 {x+106} 506L{x+103} 532Q{x+53} 546 {x+3} 532Z', f) + L(f'M{x+5} 508Q{x+53} 499 {x+101} 508', '#FFF0C4', 3, .7) + P(f'M{x+3} 528Q{x+53} 542 {x+103} 528V536Q{x+53} 550 {x+3} 536Z', dk)
    return f'<svg class="car14" viewBox="0 0 1600 640" aria-hidden="true">{s}</svg>'

def rail(n=9, seed=1):
    q = random.Random(seed)
    straps = ''.join(f'<svg class="sp14" style="left:{x/16:.2f}%;--w:{-q.random()*3:.2f}s" viewBox="-30 0 60 130" aria-hidden="true">' + P('M-9 0H9V62H-9Z', '#33393B') + L('M-6 4V60', '#5B6366', 2) + R(-12, 0, 24, 14, '#9BA5A2', 3) + '<path d="M0 58L25 104Q27 118 14 118H-14Q-27 118-25 104Z" fill="none" stroke="#E9ECEA" stroke-width="9" stroke-linejoin="round"/><path d="M0 61L22 104Q23 114 14 114H-14" fill="none" stroke="#fff" stroke-width="2.500"/></svg>' for x in (150, 300, 440, 660, 800, 940, 1170, 1310, 1450))
    return '<svg class="rl14" viewBox="0 0 1600 640" aria-hidden="true">' + R(0, 78, 1600, 11, 'url(#st14)', 5) + ''.join(R(x, 62, 9, 20, '#8C9693') for x in (230, 550, 734, 1052, 1240, 1500)) + ''.join(R(x, 0, 13, 594, 'url(#po14)') + E_(x + 6.5, 594, 20, 5, '#1E2224', .8) for x in (540, 1046)) + '</svg>' + straps

def things(s, label): return f'<svg class="on14" viewBox="0 0 1600 640" role="img" aria-label="{label}">{s}</svg>'

def stretch(cls, out, on, label, skip=None, cx=800, extra=''):
    return f'<section class="run14 {cls}" style="--cx:{cx/1600:.3f}"><div class="in14"><div class="out14">{out}</div>{car(skip)}{extra}{things(on, label)}{rail(seed=cx)}</div></section>'

def tunnel():
    q = random.Random(9); s = R(0, 0, 3200, 400, '#15171D')
    for k in range(2):
        o = k * 1600
        s += ''.join(R(o + x, 0, 26, 400, '#1D2028') for x in range(0, 1600, 200)) + ''.join(L(f'M{o} {y}Q{o+400} {y+14} {o+800} {y}T{o+1600} {y}', c, w) for y, c, w in ((150, '#2C313C', 7), (168, '#242833', 7), (188, '#333947', 5)))
        s += ''.join(E_(o + x, 120, 60, 26, '#FFD98A', .16) + R(o + x - 22, 112, 44, 15, '#FFE9B0', 7) for x in (90, 490, 890, 1290)) + R(o + 1010, 220, 130, 54, '#25466F', 4) + R(o + 420, 240, 40, 60, '#4A2B2B', 3)
    return f'<svg class="go14" viewBox="0 0 3200 400" preserveAspectRatio="none" aria-hidden="true">{s}</svg>'

# ── what rides along ──
def candle(x, y, h, c, w=0): return R(x - 2, y - h, 4, h, c, 1) + f'<g class="fl14" style="--w:{-w}s">' + P(f'M{x} {y-h-20}Q{x+8} {y-h-8} {x} {y-h-1}Q{x-8} {y-h-8} {x} {y-h-20}Z', '#FFB52E') + P(f'M{x} {y-h-12}Q{x+4} {y-h-6} {x} {y-h-1}Q{x-4} {y-h-6} {x} {y-h-12}Z', '#FFF6C9') + '</g>'

def tier(x, y, w, h, top, side, dark): return P(f'M{x-w} {y-h}V{y-8}Q{x} {y+12} {x+w} {y-8}V{y-h}Z', side) + P(f'M{x+w*.45:.0f} {y-h}V{y-1}Q{x+w*.8:.0f} {y-3} {x+w} {y-8}V{y-h}Z', dark) + E_(x, y - h, w, 11, top)
def board(x, y, w): return P(f'M{x-w} {y-7}Q{x} {y+9} {x+w} {y-7}V{y-2}Q{x} {y+15} {x-w} {y-2}Z', '#CFC9BB') + E_(x, y - 7, w, 9, '#FFFDF6')

def cakes():
    q = random.Random(12); y = 508; s = ''
    def tiramisu(x):
        t = board(x, y, 52) + tier(x, y - 4, 40, 40, '#5A3520', '#F3E3C4', '#DCC7A0') + ''.join(R(x - 44 + i * 11, y - 54 + abs(i - 4) * -1.2 + 3, 10, 46, '#E3B06C' if i % 2 else '#EDC180', 5) for i in range(9)) + ''.join(L(f'M{x-41+i*11} {y-40}h4m-3 12h4', '#B87B3C', 1.6, .6) for i in range(9))
        return t + ''.join(candle(x + a, y - 48 + b, 24, c, a * .13) for a, b, c in ((-24, 0, '#F2B632'), (-9, 3, '#7FB6D9'), (8, 3, '#E57C93'), (24, 0, '#8CB86B')))
    def matcha(x):
        t = board(x, y, 52) + tier(x, y - 4, 42, 42, '#8FAE4B', '#A9C267', '#86A046') + E_(x, y - 46, 42, 11, '#9DB957')
        t += ''.join(P(f'M{x+a} {y-66+b}Q{x+a+13} {y-64+b} {x+a+9} {y-52+b}L{x+a} {y-42+b}L{x+a-9} {y-52+b}Q{x+a-13} {y-64+b} {x+a} {y-66+b}Z', '#D9303A') + P(f'M{x+a-8} {y-64+b}L{x+a} {y-68+b}L{x+a+8} {y-64+b}L{x+a} {y-60+b}Z', '#5E8E3A') for a, b in ((-28, 3), (-14, 9), (2, 11), (18, 9), (31, 3)))
        return t + ''.join(candle(x + a, y - 50, 30, '#F6F1E2', a * .17) for a in (-18, -6, 6, 18))
    def rose(x):
        t = board(x, y, 52) + tier(x, y - 4, 40, 46, '#FFFDF8', '#FBF6EC', '#E4DCCB') + P(f'M{x-30} {y-46}Q{x-20} {y-38} {x-10} {y-45}T{x+10} {y-45}T{x+30} {y-46}', 'none', '#EFE6D6', 5)
        for r, c in ((21, '#B98A84'), (16, '#C99D95'), (11, '#D8B0A6'), (6, '#A87670')): t += ''.join(E_(round(x - 6 + r * .62 * math.cos(a), 1), round(y - 60 + r * .42 * math.sin(a), 1), round(r * .62, 1), round(r * .5, 1), c) for a in [i * 1.256 + r for i in range(5)])
        return t + candle(x + 24, y - 48, 36, '#D9B45E', .4)
    def star(x):
        t = board(x, y, 56) + tier(x, y - 4, 46, 44, '#7488A8', '#6A7FA3', '#52668A') + tier(x, y - 46, 32, 42, '#8397B6', '#7489AC', '#5B7096')
        t += ''.join(f'<ellipse cx="{x+a}" cy="{y+b}" rx="{r}" ry="{r*.8:.1f}" fill="#5F749A" stroke="#93A5C2" stroke-width="1.4"/>' for a, b, r in ((-30, -26, 6), (-12, -14, 4), (12, -30, 7), (30, -18, 4), (-14, -66, 5), (10, -58, 4), (18, -76, 3)))
        t += P(f'M{x-44} {y-98}L{x-34} {y-91}L{x-44} {y-84}H{x-28}V{y-88}H{x+28}V{y-84}H{x+44}L{x+34} {y-91}L{x+44} {y-98}H{x+28}V{y-102}H{x-28}V{y-98}Z', '#EDA33A') + f'<text x="{x}" y="{y-91}" text-anchor="middle" font-size="12" font-style="italic" fill="#3A2210" font-family="Georgia,serif">Annemi</text>'
        t += ''.join(E_(round(x - 17 + 7 * math.cos(a), 1), round(y - 109 + 5 * math.sin(a), 1), 7, 6, c) for a, c in ((0, '#E2412C'), (1.3, '#F0563A'), (2.6, '#D23420'), (3.9, '#EE5A3E'), (5.1, '#C92E1C'))) + E_(x - 17, y - 110, 4.5, 4, '#A82014')
        t += G(f'translate({x+24} {y-47})', P('M-14 0Q-16-10-4-11L6-12L8-20L12-14L17-15L16-8L21-4L14 0Z', '#C8622A') + P('M-14 0Q-26-2-27-10Q-20-8-13-8Z', '#D9773C') + P('M-27-10L-24-6L-21-9Z', '#fff') + C(14.500, -8.500, 1.1, '#1B1210'))
        return t + candle(x + 22, y - 98, 40, '#C9D3DE', .8)
    def grape(x):
        t = board(x, y, 52) + tier(x, y - 4, 42, 42, '#DDE8B0', '#FBF8EE', '#E2DCCB') + ''.join(L(f'M{x-41} {yy}Q{x} {yy+15} {x+41} {yy}', '#E9E2D2', 1.6) for yy in range(y - 40, y - 10, 5))
        pts = sorted((round(r * 9.6 * math.sin(a), 1), round(r * 36 * math.cos(a), 1)) for r, n in ((1, 13), (.62, 8), (.2, 3)) for a in [i / n * math.tau + r for i in range(n)])
        t += ''.join(E_(x + b, y - 52 + a, 8, 7.4, q.choice(('#9CC24A', '#8AB43C', '#AACB5C'))) + E_(x + b - 2, y - 55 + a, 2.4, 1.6, '#F3FADA') for a, b in pts) + ''.join(C(x - 24 + 4.4 * math.cos(i * 1.047), y - 47 + 3.4 * math.sin(i * 1.047), 3.2, '#fff') for i in range(6)) + C(x - 24, y - 47, 1.8, '#F3D27A')
        return t + ''.join(candle(x + a, y - 54, 38, '#B98A3C', a * .11) for a in (-14, -4, 6, 16))
    def melon(x):
        t = board(x, y, 52) + tier(x, y - 4, 41, 40, '#FFFBEF', '#FFFDF5', '#E8E1CF')
        return t + ''.join(C(x + a, y - 50 + b, 7.6, c) + C(x + a - 2, y - 53 + b, 2, '#FFFBE6') for a, b, c in ((-29, -2, '#F3A95C'), (-15, -7, '#CFE08A'), (0, -9, '#F5B66E'), (15, -7, '#BFD777'), (29, -2, '#F3A95C'), (-21, 6, '#CFE08A'), (-6, 5, '#F2A352'), (9, 6, '#C7DB80'), (23, 5, '#F5B66E'))) + L(f'M{x-40} {y-36}Q{x-20} {y-16} {x} {y-24}T{x+40} {y-36}', '#6E9A44', 2.4) + ''.join(P(f'M{x+a} {y+b}q7-7 12 0q-6 6-12 0Z', '#7FAE50') for a, b in ((-34, -28), (-16, -19), (6, -23), (22, -29)))
    def slice_(x):
        return E_(x, y - 3, 48, 9, '#C9C3B4') + E_(x, y - 7, 48, 9, '#FBF8F0') + ''.join(L(f'M{x+a} {y-8}q8-4 16-1', '#8FB0A0', 3, .8) for a in (-42, 26)) + P(f'M{x-28} {y-10}L{x+2} {y-6}V{y-38}L{x-28} {y-44}Z', '#F0E0AE') + ''.join(L(f'M{x-28} {y-14-i*5}L{x+2} {y-10-i*5}', '#D2B977', 1.6) for i in range(6)) + P(f'M{x-28} {y-44}L{x+2} {y-38}L{x+8} {y-46}Z', '#F6E9BC') + P(f'M{x+6} {y-6}L{x+34} {y-11}V{y-32}L{x+6} {y-30}Z', '#C98468') + P(f'M{x+6} {y-30}L{x+34} {y-32}L{x+38} {y-38}L{x+12} {y-37}Z', '#B56E54') + G(f'translate({x-12} {y-42}) rotate(-16)', R(-3.4, -34, 6.800, 36, '#FFFDF8', 1), R(-3.4, -4, 6.8, 8, '#D99A4E', 1), R(-3.4, -38, 6.8, 5, '#6D6A68', 1), R(-3.4, -35, 6.8, 2, '#F0582A')) + f'<path class="sm14" d="M{x-24} {y-84}q-10-14 0-28t0-30" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/>'
    row = (tiramisu, matcha, rose, None, star, grape, melon, None, slice_)
    X = [70 + i * 109 + 53 for i in range(4)] + [582 + i * 109 + 53 for i in range(4)] + [1094 + i * 109 + 53 for i in range(4)]
    on = {0: tiramisu, 1: matcha, 3: rose, 5: star, 6: grape, 8: melon, 10: slice_}
    crown = G(f'translate({X[4]} {y})', P('M-40-4L-46-40L-30-24L-22-46L-10-26L0-50L10-26L22-46L30-24L46-40L40-4Q0 8-40-4Z', '#D9AE52') + P('M-40-4L-41-12Q0 0 41-12L40-4Q0 8-40-4Z', '#F3D38A'))
    return ''.join(E_(X[k], y + 3, 52, 6, '#7A3D08', .35) + G(f'translate({X[k]} {y+4}) scale(1.13) translate({-X[k]} {-y-4})', f(X[k])) for k, f in on.items()) + crown

def dogs():
    """Small dogs out for a walk; each about 90 long, feet at 0 0, facing right."""
    def dog(coat, dark, body, leg, snout, ear, tail, pale='#fff', fluff=0):
        bw, bh = body; top = -leg - bh; q = random.Random(bw)
        legs = ''.join(f'<g class="lg14 {"b" if k % 2 else "a"}" style="transform-origin:{x}px {-leg-6}px">' + P(f'M{x-6} {-leg-8}H{x+6}L{x+4} -3Q{x+9} 0 {x+8} 1H{x-4}Z', dark if k in (1, 2) else coat) + '</g>' for k, x in enumerate((-bw / 2 + 9, -bw / 2 + 17, bw / 2 - 17, bw / 2 - 8)))
        b = P(f'M{-bw/2} {top+bh*.45:.0f}Q{-bw/2} {top} {-bw/2+16} {top}H{bw/2-14}Q{bw/2+2} {top} {bw/2+2} {top+bh*.5:.0f}Q{bw/2} {-leg+4} {bw/2-16} {-leg+4}H{-bw/2+14}Q{-bw/2-2} {-leg+2} {-bw/2} {top+bh*.45:.0f}Z', coat) + P(f'M{-bw/2+12} {-leg+4}H{bw/2-16}Q{bw/2-6} {-leg+2} {bw/2} {-leg-8}Q0 {-leg-6} {-bw/2+2} {-leg-8}Z', pale).replace('/>', ' opacity=".75"/>')
        hx, hy = bw / 2 + 8, top - 6
        head = '<g class="nd14">' + P(f'M{hx-22} {hy+20}L{hx-12} {hy-6}L{hx+8} {hy+10}L{hx-4} {top+bh*.6:.0f}Z', coat) + E_(hx, hy - 4, 16, 14, coat) + P(f'M{hx+4} {hy-10}L{hx+10+snout} {hy-3}Q{hx+14+snout} {hy+3} {hx+8+snout} {hy+6}L{hx+2} {hy+9}Z', pale) + E_(hx + 11 + snout, hy - 2, 3.4, 2.8, '#1B1512') + C(hx + 5, hy - 8, 2.2, '#1B1512') + ear.format(x=hx, y=hy) + '</g>'
        f = ''.join(C(round(q.uniform(-bw / 2, bw / 2 - 4), 1), round(q.uniform(top + 2, -leg), 1), 9, coat) for _ in range(fluff)) + ''.join(L(f'M{q.uniform(-bw/2,bw/2-8):.0f} {q.uniform(top+2,-leg-4):.0f}q4-5 8 0', dark, 1.8, .6) for _ in range(fluff))
        return f'<g class="wg14" style="transform-origin:{-bw/2+3}px {top+8}px">{tail.format(x=-bw/2+4, y=top+8)}</g>' + legs + b + f + head
    up = lambda c: '<g transform="translate({x} {y})"><path d="M0 0Q-14-6-16-24" fill="none" stroke="' + c + '" stroke-width="7" stroke-linecap="round"/></g>'
    curl = lambda c: '<g transform="translate({x} {y})"><path d="M0 0C-16-4-16-26-2-24C8-22 6-10-2-12" fill="none" stroke="' + c + '" stroke-width="9" stroke-linecap="round"/></g>'
    prick = lambda c: '<g transform="translate({x} {y})"><path d="M-13-10L-12-32L0-17ZM0-17L7-33L11-12Z" fill="' + c + '"/></g>'
    flop = lambda c: '<g transform="translate({x} {y})"><path d="M-6-17C-18-14-20 4-13 13C-6 14-3-2 0-12Z" fill="' + c + '"/></g>'
    return dict(
        dachs=dog('#7A3F1F', '#5B2C14', (92, 26), 13, 16, flop('#4E2611'), up('#6B361A'), '#B9713C'),
        corgi=dog('#D98A3C', '#B96E28', (74, 32), 15, 9, prick('#C67A30'), '<g transform="translate({x} {y})"><circle r="8" fill="#F5E6CF"/></g>', '#FFF8EC'),
        poodle=dog('#F1E9DE', '#CFC2B0', (56, 30), 30, 10, flop('#DDD0BE'), '<g transform="translate({x} {y})"><path d="M0 0L-9-18" stroke="#E6DACA" stroke-width="5"/><circle cx="-10" cy="-22" r="9" fill="#F5EEE4"/></g>', '#F8F2E9', 26),
        shiba=dog('#C9803F', '#A8652B', (62, 32), 28, 10, prick('#B7702F'), curl('#D79A5C'), '#FBEBD3'),
        black=dog('#2A2A2E', '#17171A', (58, 28), 26, 8, prick('#1E1E22'), up('#232327'), '#8A7A6A'))

def walk():
    d = dogs(); sky = 'url(#ev14)'
    s = '<defs>' + lg('ev14', (0, '#F3C79A'), (.6, '#F6DDB8'), (1, '#EED9BC'), d=DOWN) + '</defs>' + R(0, 0, 1600, 400, sky)
    q = random.Random(3); x = -20
    while x < 1600:
        w = q.randint(130, 220); h = q.randint(120, 250); c = q.choice(('#B98468', '#A8755E', '#C69A7C', '#9C7F74')); s += R(x, 270 - h, w, h, c) + R(x, 270 - h, w, 9, '#8A6352') + ''.join(R(x + 18 + i * 38, 270 - h + 26 + j * 46, 18, 27, '#F7E2A6' if q.random() < .3 else '#6E5B5E', 1) for i in range((w - 24) // 38) for j in range((h - 50) // 46)); x += w
    s += R(0, 266, 1600, 74, '#CDBBA6') + R(0, 338, 1600, 10, '#9E9184') + R(0, 348, 1600, 60, '#7B7672') + ''.join(L(f'M{x} 268L{x-30} 338', '#B5A28E', 2) for x in range(40, 1660, 90))
    for tx in (150, 560, 1010, 1510): s += P(f'M{tx-7} 290L{tx-4} 150H{tx+5}L{tx+8} 290Z', '#5F4636') + ''.join(E_(tx + q.randint(-52, 52), 126 + q.randint(-38, 34), 36, 28, q.choice(('#7C8C45', '#94A052', '#A9AC5C', '#6D7E3E'))) for _ in range(12))
    # somebody on the kerb with their back to the car, smoking
    me = G('translate(1382 350)', E_(0, 0, 62, 7, '#3E3A38', .45), P('M-56-2C-58-14-40-22 0-22S58-14 56-2Q30 6 0 5T-56-2Z', '#34383F'), P('M-10-96H12V-72H-10Z', '#E8C5B2'),
           P('M-46-6C-50-34-50-62-34-74C-22-82-12-82 0-81C12-82 24-82 34-74C48-62 48-34 44-6Q0 4-46-6Z', '#F1ECE1'), P('M-46-6C-50-34-50-62-34-74C-28-78-24-79-20-80C-34-54-32-28-26-2Q-38-3-46-6Z', '#D9D1C2'), L('M-22-66Q-30-40-25-10M24-64Q30-38 26-10', '#CFC6B5', 2, .8),
           P('M30-72C48-66 60-60 68-76L72-94L62-97L57-84C52-78 46-84 38-84Z', '#F1ECE1'), E_(67, -100, 7, 8, '#F3D5C5'), L('M69-108L79-119', '#fff', 4), C(80, -120, 2.6, '#F0582A'),
           P('M-31-96C-37-134-26-156 1-156C28-156 38-134 33-96C31-86 27-78 20-75C8-71-8-71-19-75C-26-78-29-86-31-96Z', '#1D1B20'), L('M-4-154C-20-134-22-108-17-78M4-154C20-136 20-106 15-78M0-154C-2-130-2-104-1-75', '#3A363E', 2.4), L('M-9-153C-26-132-27-110-24-86M10-153C24-134 27-112 24-88', '#87838C', 2, .8),
           '<path class="sm14" d="M83-128q12-14 0-30t4-34" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".55"/>')
    svg = f'<svg class="fix14" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{s}</svg>'
    pack = ''.join(f'<span class="wd14" style="--d:{t}s;--w:{-w}s;--y:{y};--s:{z}{";--f:-1" if f else ""}"><svg viewBox="-70 -110 150 116" aria-hidden="true">{d[k]}</svg></span>' for k, t, w, y, z, f in (('corgi', 26, 3, 330, 1, 0), ('dachs', 31, 14, 336, 1, 1), ('poodle', 28, 20, 322, 1.05, 0), ('shiba', 24, 9, 326, 1.1, 1), ('black', 34, 28, 318, .9, 0), ('dachs', 29, 25, 330, .85, 0), ('corgi', 33, 6, 320, .9, 1)))
    return svg + pack + f'<svg class="fix14" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{me}</svg>'

def bear(x, y):
    q = random.Random(8); w, sh, b = '#FBFAF6', '#DAD8D2', '#4FB3D0'
    fur = lambda cx, cy, rx, ry, n: ''.join(L(f'M{cx+rx*math.cos(a):.0f} {cy+ry*math.sin(a):.0f}l{7*math.cos(a+.5):.0f} {7*math.sin(a+.5):.0f}', w, 5) for a in [i / n * math.tau for i in range(n)])
    flake = lambda s, c: ''.join(f'<g transform="rotate({i*60})">' + L(f'M0 {-3*s}V{-11*s}M{-4*s} {-12*s}L0 {-8*s}L{4*s} {-12*s}', c, 2.4 * s) + '</g>' for i in range(6))
    body = E_(0, -60, 66, 62, sh) + E_(-2, -62, 64, 60, w) + fur(-2, -62, 62, 58, 40)
    limbs = ''.join(E_(m * 72, -78, 26, 42, sh) + E_(m * 74, -80, 25, 40, w) + E_(m * 62, -22, 36, 28, sh) + E_(m * 62, -24, 35, 27, w) + G(f'translate({m*68} -20)', *(L(d, '#22252A', 4) for d in ('M-12-6l7 8', 'M-4-11l3 10', 'M6-11l-1 10', 'M13-5l-7 7'))) for m in (-1, 1))
    head = ''.join(C(m * 42, -178, 19, sh) + C(m * 42, -178, 17.500, w) + E_(m * 43, -177, 9, 10, '#22252A') for m in (-1, 1)) + E_(0, -146, 58, 50, sh) + E_(0, -148, 57, 49, w) + fur(0, -148, 55, 47, 44) + E_(0, -130, 28, 22, '#fff') + C(-22, -156, 5, '#17181B') + C(22, -156, 5, '#17181B') + C(-23.500, -158, 1.6, '#fff') + C(20.500, -158, 1.6, '#fff') + E_(0, -138, 12, 9, '#17181B') + E_(-3, -141, 4, 2, '#7A7F86') + L('M0-129V-124M-14-126Q-7-117 0-124Q7-117 14-126', '#17181B', 2.6)
    knit = lambda pts: ''.join(L(f'M{a} {c}l4 5l4-5', '#83CDE2', 1.5, .8) for a, c in pts)
    scarf = P('M-46-112Q0-86 46-112L50-94Q0-66-50-94Z', b) + knit([(x_, -98 + abs(x_) * -.12 + 8) for x_ in range(-40, 40, 10)]) + P('M-8-88L-22 -14H12L16-86Z', '#3E9DBB') + P('M2-90L10 -6H44L26-92Z', b) + G('translate(22 -54)', flake(.9, '#fff')) + ''.join(L(f'M{a}-8v12', b, 4) for a in range(13, 44, 7)) + ''.join(L(f'M{a}-16v11', '#3E9DBB', 4) for a in range(-19, 12, 7))
    return G(f'translate({x} {y})', E_(0, 2, 96, 9, '#6A3606', .4), body, limbs, scarf, head)

def bus():
    """A bus passing the other way, and in one of its windows somebody who looks like 戴睿."""
    s = '<defs>' + lg('bs14', (0, '#E9EEF0'), (1, '#B8C6CC'), d=DOWN) + '</defs>' + R(0, 0, 1500, 380, 'url(#bs14)', 26) + R(0, 236, 1500, 16, '#2B6E8F') + R(0, 256, 1500, 6, '#2B6E8F') + R(20, 26, 1460, 178, '#22303A', 18)
    seat = lambda x: P(f'M{x-46} 204V128Q{x-46} 104 {x-22} 104H{x+22}Q{x+46} 104 {x+46} 128V204Z', '#3C5A6B')
    for i in range(7): s += R(36 + i * 206, 38, 192, 154, '#8FA9B4' if i != 3 else '#B7C6C4', 12)
    s += ''.join(seat(36 + i * 206 + 96) for i in range(7) if i != 3) + L('M36 58H1464', '#D7DEE0', 5)
    x = 36 + 3 * 206 + 96
    hair, sh = '#E3BC62', '#C4963A'
    girl = (P('M-46 0C-60 -40 -52 -132 0 -134C52 -132 60 -40 46 0Z', sh) + P('M-92 74C-92 20-58-4-22-8H22C58-4 92 20 92 74Z', '#4FA9A2') + P('M-20-12L0 14L20-12L26 0L4 26V74H-4V26L-26 0Z', '#3A8983') + L('M-60 14Q-52 40-54 74M58 14Q50 40 54 74', '#38857F', 3) + P('M-12-34H12V-8Q0 4-12-8Z', '#F0CDB9') + E_(0, -66, 31, 37, '#F8DECF')
            + P('M-29-62Q0-72 29-62Q28-34 0-28Q-28-34-29-62Z', '#EAF2F6') + L('M-27-52Q0-58 27-52M-25-43Q0-48 25-43', '#C6D5DD', 1.6) + L('M-29-60L-36-72M29-60L36-72', '#EAF2F6', 2) + L('M-17-78q6-4 11 0M6-78q6-4 11 0', '#4A3423', 3) + L('M-18-88q7-4 13-1M5-89q7-3 13 1', '#B98A3C', 2.2)
            + P('M-34-72C-40-112-20-128 0-128C22-128 40-112 34-72C28-92 18-104 4-110C-8-102-26-92-34-72Z', hair) + P('M-34-84C-50-50-50 0-46 52L-26 50C-34 10-32-50-28-80Z', hair) + P('M34-84C50-50 50 0 46 52L26 50C34 10 32-50 28-80Z', hair) + L('M-40-50Q-44 0-38 46M40-50Q44 0 38 46M-34-60Q-38-10-32 44', '#F5DA94', 2, .8)
            + P('M60 74C64 40 54 12 38 8L26 20C38 34 40 54 36 74Z', '#F3D2C0') + ''.join(C(a, b, r, c) for a, b, r, c in ((44, 30, 4, '#E0573E'), (51, 42, 4.500, '#3E8E6A'), (46, 54, 4, '#E8B23A'), (54, 62, 3.4, '#4C68B8'), (38, 20, 3, '#C65A8C'))) + P('M24 20C16 12 18-2 26-8C34-12 42-6 42 4L38 16Z', '#F8DECF') + L('M22 4h8M23 10h8M28-4h8M33 2h8', '#D9B45E', 2.8) + L('M36 8h5', '#AEB8BC', 2.8)
            + P('M-84 30L-52 24L-46 74H-88Z', '#EFE4CB') + L('M-78 30C-80-2-66-4-60 26', '#D6C6A2', 5))
    s += f'<g transform="translate({x} 118)">{girl}</g>' + R(x - 96, 192, 192, 12, '#22303A')
    s += ''.join(L(f'M{36+i*206+30} 184L{36+i*206+120} 44', '#fff', 14, .1) for i in range(7)) + ''.join(C(a, 372, 52, '#1B1F22') + C(a, 372, 26, '#8D979A') for a in (230, 1240))
    return f'<svg class="bus14" viewBox="0 0 1500 420" aria-hidden="true">{s}</svg>'

def street():
    q = random.Random(6); s = R(0, 0, 3200, 400, '#C9D9DE')
    for k in range(2):
        q = random.Random(6); x = k * 1600
        while x < (k + 1) * 1600:
            w = min(q.randint(130, 240), (k + 1) * 1600 - x); w = w if (k + 1) * 1600 - x - w > 90 or (k + 1) * 1600 == x + w else (k + 1) * 1600 - x; h = q.randint(180, 330); s += R(x, 340 - h, w, h, q.choice(('#9FB0B4', '#B8AFA4', '#8E9DA6', '#C2B8AB'))) + ''.join(R(x + 16 + i * 34, 358 - h + j * 40, 17, 24, '#DCE7EA', 1) for i in range(int(w - 20) // 34) for j in range((h - 30) // 40)); x += w
    return f'<svg class="go14 slow" viewBox="0 0 3200 400" preserveAspectRatio="none" aria-hidden="true">{s}{R(0, 336, 3200, 64, "#6F7779")}</svg>'

def groceries(x0, y):
    """Kerry's: bread, bananas, blueberries, sea salt, one tomato, one avocado, peeled garlic, a case of soda water."""
    s = E_(x0, y + 2, 78, 8, '#6A3606', .4)
    bag = P('M-62 0L-70-128L-46-122L-22-130L4-122L30-130L54-123L70-128L62 0Z', '#C79A63') + P('M20 0L30-130L54-123L70-128L62 0Z', '#AE8250') + L('M-66-70Q0-62 66-70', '#B5894F', 2, .7) + L('M-24-96C-24-70 24-70 24-96', '#8E6838', 5)
    bread = G('translate(-34 -128) rotate(-9)', P('M-26 20V-52Q-30-76-12-76H12Q30-76 26-52V20Z', '#B9793F'), P('M-20 20V-50Q-22-68-8-68H8Q22-68 20-50V20Z', '#D6A163'), ''.join(E_(a, b, 2.4, 1.4, '#8A5526') for a, b in ((-10, -50), (4, -40), (-6, -24), (10, -56), (8, -18), (-12, -8))))
    ban = G('translate(20 -128)', *(P(d, c) for d, c in (('M-8 6C-22-20-16-52 2-66L10-62C0-44 2-20 12 4Z', '#F2C531'), ('M4 6C-4-22 4-50 20-62L28-57C18-38 18-16 24 4Z', '#F7D247'), ('M16 6C14-18 24-42 40-50L46-44C36-30 34-10 36 6Z', '#E5B422'))), P('M2-66L8-76L22-66L42-52L46-44Z', '#6B5220'))
    s += G(f'translate({x0} {y})', bread, ban, bag)
    x = x0 + 109
    blue = R(x - 44, y - 34, 56, 32, '#E8F0F2', 5, 'opacity=".9"') + ''.join(C(x - 38 + (i % 6) * 9 + (i // 6 % 2) * 4, y - 9 - i // 6 * 8, 5.4, ('#3B4C86', '#4B5F9C', '#2F3D70')[i % 3]) + C(x - 39.5 + (i % 6) * 9 + (i // 6 % 2) * 4, y - 11 - i // 6 * 8, 1.4, '#B7C3E6') for i in range(17))
    tom = C(x + 30, y - 17, 17, '#D93B2B') + E_(x + 24, y - 24, 5, 3, '#F59A86') + P(f'M{x+30} {y-32}l-9-3l7 6l-3 6l5-5l6 5l-2-7l8-3Z', '#4E7B36')
    s += blue + tom
    x += 109
    salt = R(x - 42, y - 58, 27, 56, '#DCE9ED', 5) + R(x - 42, y - 34, 27, 32, '#fff', 4) + R(x - 41, y - 70, 25, 14, '#4C7C93', 3) + f'<text x="{x-28.5}" y="{y-40}" text-anchor="middle" font-size="10" fill="#33586A" font-family="Bricolage Grotesque,sans-serif">SALT</text>'
    avo = P(f'M{x-2} {y-2}C{x-18} {y-6} {x-14} {y-32} {x-1} {y-44}C{x+4} {y-48} {x+10} {y-44} {x+13} {y-34}C{x+22} {y-14} {x+14} {y} {x-2} {y-2}Z', '#3F5A2A') + ''.join(C(x - 6 + i * 5 % 17, y - 34 + i * 9 % 28, 1.3, '#6F8B4A') for i in range(9))
    gar = P(f'M{x+22} {y-2}L{x+18} {y-34}Q{x+36} {y-42} {x+54} {y-34}L{x+50} {y-2}Z', '#EEF3F0') + ''.join(P(f'M{x+a} {y+b}q-7-5 0-15q7 10 0 15Z', '#FFF6DC', '#DCCB9A', 1) for a, b in ((28, -5), (38, -4), (47, -6), (32, -17), (43, -18)))
    s += salt + avo + gar
    x += 109
    cans = ''.join(R(x - 46 + i * 23, y - 50, 21, 48, '#D9E3E5', 5) + R(x - 46 + i * 23, y - 36, 21, 20, ('#4C9B8F', '#E07B52')[i % 2]) + E_(x - 35.5 + i * 23, y - 50, 9, 2.6, '#F5F8F8') for i in range(4)) + P(f'M{x-50} {y-14}H{x+50}V{y}H{x-50}Z', '#B98B55')
    return s + cans

def bathcat(x, y):
    """A bathtub where two seats should be, and the tabby looking over the edge."""
    cat = f'<clipPath id="tb14"><path d="M{x-150} 0h300v{y-72}h-300Z"/></clipPath><g clip-path="url(#tb14)"><g transform="translate({x-10} {y+24}) scale(.62)">{tabby()}</g></g>'
    tub = P(f'M{x-150} {y-66}Q{x-152} {y+22} {x-110} {y+28}H{x+110}Q{x+152} {y+22} {x+150} {y-66}Z', '#F3F1EC') + P(f'M{x+60} {y-66}Q{x+70} {y+10} {x+40} {y+28}H{x+110}Q{x+152} {y+22} {x+150} {y-66}Z', '#D9D6CE') + R(x - 164, y - 80, 328, 18, '#FFFEFA', 9) + R(x - 160, y - 66, 320, 5, '#CFCBC1', 2) + ''.join(P(f'M{x+m*112-10} {y+26}h20l-5 14h-10Z', '#B9B4A8') for m in (-1, 1))
    tap = L(f'M{x+128} {y-78}V{y-128}Q{x+128} {y-142} {x+112} {y-142}H{x+100}V{y-130}', '#A9B3B0', 9) + L(f'M{x+126} {y-80}V{y-126}', '#F2F5F4', 2.4) + '<circle class="dr14" cx="%d" cy="%d" r="3.4" fill="#8FC3DA"/>' % (x + 100, y - 122)
    return tap + '<g>' + cat + '</g>' + tub

def park():
    q = random.Random(22); s = '<defs>' + lg('gr14', (0, '#9DBE63'), (1, '#6F9843'), d=DOWN) + '</defs>' + R(0, 0, 1600, 400, '#DCE9C4')
    s += ''.join(E_(q.randint(-20, 1620), q.randint(20, 150), q.randint(60, 110), q.randint(40, 70), q.choice(('#8FAE5A', '#A6BF6C', '#7C9C4C', '#B8C877')), .9) for _ in range(46)) + ''.join(P(f'M{x-12} 236L{x-8} 60H{x+8}L{x+13} 236Z', '#6B5642') for x in (110, 420, 1180, 1500)) + R(0, 214, 1600, 190, 'url(#gr14)') + ''.join(E_(q.randint(0, 1600), q.randint(230, 395), 7, 3, q.choice(('#D98B3A', '#C96A2C', '#E3B24A', '#A9502A'))) for _ in range(90)) + ''.join(L(f'M{q.randint(0,1600)} {q.randint(226,390)}l3-9', '#B7D07A', 2, .7) for _ in range(150))
    g1, g2 = '#1F3F38', '#2C5449'
    bench = ''.join(R(500, yy, 610, 21, g1, 3) + R(500, yy, 610, 6, g2, 3) for yy in (192, 316)) + R(480, 348, 650, 18, g1, 3) + R(480, 348, 650, 5, '#467566', 3) + ''.join(R(a, 186, 14, 200, '#16302A', 3) for a in (528, 1068))
    bench += R(500, 220, 610, 88, g1, 3) + R(500, 220, 610, 8, g2, 3)
    pq = R(657, 231, 292, 50, '#3A4442', 3) + R(660, 233, 286, 46, '#C8CDC9', 2) + ''.join(L(f'M662 {235+i*4}H944', '#D9DDDA', 1.2, .7) for i in range(11)) + ''.join(C(a, b, 4.2, '#8C9693') + L(f'M{a-2.500} {b-1.500}l5 3', '#39423F', 1.6) for a in (668, 938) for b in (241, 271))
    pq += '<g text-anchor="middle" fill="#262C2A" font-family="Georgia,\'Noto Serif SC\',serif"><text x="803" y="247" font-size="11">In memorial of Dr. LI Wenliang,</text><text x="803" y="259.500" font-size="11">who sounded the alarm on COVID-19.</text><text x="803" y="273" font-size="11">“一个健康的社会不应该只有一种声音。”</text></g>'
    fall = ''.join(f'<path class="lf14" style="--w:{-q.random()*9:.1f}s;--x:{q.randint(-90,60)}px" d="M{x} -10q8-6 14 0q-6 8-14 0Z" fill="{q.choice(("#D98B3A","#E3B24A","#B8C877"))}"/>' for x in range(60, 1600, 130))
    return f'<svg class="fix14" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{s}{bench}<g transform="translate(803 265) scale(1.38) translate(-803 -256)">{pq}</g>{fall}</svg>'

def parcel(x, y): return G(f'translate({x} {y})', E_(0, 2, 72, 8, '#6A3606', .4), P('M-62 0V-74H50V0Z', '#C99B66'), P('M50 0V-74L66-86V-10Z', '#A67B49'), P('M-62-74L-46-86H66L50-74Z', '#DDB27E'), P('M-16-74L-2-86H12L-2-74V-44H-16Z', '#EAD9AE'), R(-56, -34, 32, 22, '#FBF8F0', 1), L('M-52-28h22M-52-23h16M-52-18h20', '#8F8A80', 1.8))

def storm():
    q = random.Random(26)
    s = R(0, 0, 1600, 400, '#2C3844') + ''.join(E_(q.randint(0, 1600), q.randint(0, 120), q.randint(120, 220), q.randint(30, 60), q.choice(('#384654', '#25303B', '#435362')), .8) for _ in range(20)) + ''.join(R(x, 400 - h, 70, h, '#1C252E') + ''.join(R(x + 12 + i * 20, 414 - h + j * 28, 9, 13, '#E9C56A' if q.random() < .18 else '#2C3945') for i in range(3) for j in range(h // 28)) for x, h in ((a, q.randint(90, 230)) for a in range(0, 1600, 74)))
    rain = ''.join(f'M{q.randint(0,800)} {q.randint(0,800)}l-9 {q.randint(26,52)}' for _ in range(260))
    return f'<svg class="fix14" viewBox="0 0 1600 400" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{s}</svg>' + f'<svg class="rn14" viewBox="0 0 800 800" preserveAspectRatio="none" aria-hidden="true"><path d="{rain}" stroke="#C7DAE6" stroke-width="2.200" stroke-linecap="round" opacity=".6"/></svg>'

def pane():
    """The window that blew off, hanging by one corner; it is put back when it comes into view."""
    x, w = WIN[1]
    s = f'<path d="{rr(14, 14, w+22, WH+22, 38)}{rr(25, 25, w, WH, 30)}" fill-rule="evenodd" fill="#7F8986"/><path d="{rr(18, 18, w+14, WH+14, 35)}" fill="none" stroke="#F2F5F3" stroke-width="2.500"/><path d="{rr(25, 25, w, WH, 30)}" fill="#BFD6E0" opacity=".16"/>' + P(f'M70 {WH+20}L220 30H270L120 {WH+20}Z', '#fff').replace('/>', ' opacity=".14"/>') + ''.join(C(random.Random(i).randint(50, 420), random.Random(i + 70).randint(50, 260), 2.6, '#E3F0F6', .8) for i in range(40)) + ''.join(G(f'translate({a} {b})', C(0, 0, 9, '#6F7977'), C(0, -.5, 7.5, '#C9D0CD'), L('M-4 0h8M0-4v8', '#39423F', 2)) for a, b in ((25, 25), (w + 25, 25), (25, WH + 25), (w + 25, WH + 25)))
    return f'<svg class="pane14" viewBox="0 0 470 312" aria-hidden="true">{s}</svg>'

def supper(x, y):
    """The big bowl: minced meat, tomato and egg, bok choy."""
    q = random.Random(5)
    s = E_(x, y + 2, 72, 8, '#6A3606', .4) + P(f'M{x-76} {y-50}Q{x-66} {y-2} {x-30} {y}H{x+30}Q{x+66} {y-2} {x+76} {y-50}Z', '#ECE8DE') + P(f'M{x+20} {y-50}Q{x+30} {y-6} {x} {y}H{x+30}Q{x+66} {y-2} {x+76} {y-50}Z', '#D2CCBE') + E_(x, y - 50, 76, 17, '#FBF9F3') + E_(x, y - 49, 68, 13, '#CFC7B4')
    s += ''.join(C(x + q.uniform(-60, -8), y - 55 + q.uniform(-9, 5), q.uniform(4, 7), q.choice(('#7A4322', '#955528', '#643518', '#A9652F'))) for _ in range(46)) + ''.join(E_(round(x + q.uniform(-2, 52), 1), round(y - 57 + q.uniform(-8, 5), 1), round(q.uniform(6, 11), 1), 5, q.choice(('#E2452A', '#F6C534', '#F9D65A', '#D83A22'))) for _ in range(24)) + ''.join(P(f'M{x+a} {y-50}Q{x+a-9} {y-74} {x+a+4} {y-82}Q{x+a+17} {y-72} {x+a+8} {y-50}Z', c) + L(f'M{x+a+4} {y-50}V{y-70}', '#E3EFC8', 3) for a, c in ((-14, '#4C8A36'), (-2, '#5E9C42'), (8, '#3F7A2E')))
    return s + ''.join(f'<path class="sm14" style="animation-delay:{-k}s" d="M{x-26+k*26} {y-90}q9-12 0-24t0-26" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/>' for k in range(3))

def market():
    """The shelf in the supermarket: everything pushed askew, and then set straight."""
    q = random.Random(30); s = R(0, 0, 1600, 640, '#EDE6D3') + R(0, 0, 1600, 58, '#C8402E')
    s += ''.join(R(x, 58, 14, 582, '#AEB6B3') for x in (0, 528, 1058, 1586))
    kinds = ('can', 'box', 'jar', 'bag', 'bottle', 'can', 'box', 'jar', 'milk')
    cols = (('#D8432F', '#FCE9C8'), ('#2F6F8F', '#F4E3B4'), ('#E9A92C', '#7A2D1C'), ('#4F8A48', '#FFF3CF'), ('#7C4A86', '#F0C24A'), ('#EFE7D6', '#33587A'), ('#E57F39', '#FFF6DE'), ('#20403B', '#E9C56A'), ('#F2F4F1', '#3E79B0'))
    def one(k, a, b):
        if k == 'can': return R(-27, -74, 54, 74, '#B9C2C0', 7) + R(-27, -62, 54, 50, a) + R(-27, -46, 54, 18, b) + E_(0, -72, 26, 5, '#E9EEEC')
        if k == 'box': return R(-36, -118, 72, 118, a, 2) + R(26, -118, 10, 118, '#000', 2, 'opacity=".12"') + E_(-4, -66, 24, 30, b) + R(-28, -108, 48, 12, b, 2)
        if k == 'jar': return R(-26, -78, 52, 78, b, 9) + R(-26, -56, 52, 36, a) + R(-28, -92, 56, 17, a, 4) + R(-20, -72, 6, 60, '#fff', 3, 'opacity=".5"')
        if k == 'bag': return P('M-38 0Q-32-54-38-112L38-112Q32-54 38 0Z', a) + L('M-36-104H36M-36-8H36', b, 3) + C(0, -58, 24, b)
        if k == 'milk': return P('M-30 0V-90L-18-112H18L30-90V0Z', a) + R(-18, -126, 36, 15, b, 2) + R(-30, -58, 60, 30, b)
        return P('M-20 0V-76Q-20-92-9-102V-128H9V-102Q20-92 20-76V0Z', a) + R(-20, -64, 40, 36, b) + R(-11, -138, 22, 12, b, 2)
    W = dict(can=62, box=80, jar=64, bag=86, bottle=50, milk=70)
    n = 0
    for bay in range(3):
        for row, yy in enumerate((222, 404, 586)):
            x, lim = 20 + bay * 529, 520 + bay * 529
            order = [(bay * 3 + row + j) % 9 for j in range(3)]
            items = []; room = lim - x
            for j in order:
                m = max(1, int(room / 3 // W[kinds[j]])); items += [(kinds[j], *cols[j])] * m
            wide = sum(W[k] for k, _, _ in items); gap = (room - wide) / len(items)
            for k, a, b in items:
                cx = x + W[k] / 2 + gap / 2; x += W[k] + gap; n += 1
                dx, r = q.uniform(-15, 15), q.choice((-13, -8, -5, 4, 7, 11, 0)); 
                s += f'<g transform="translate({cx:.0f} {yy})"><g class="gd14" style="--x:{dx:.0f}px;--r:{r}deg;--w:{(cx/1600*1.8+row*.25):.2f}s">{one(k, a, b)}</g></g>'
            s += R(14 + bay * 529, yy, 514, 15, '#D5DAD6') + R(14 + bay * 529, yy + 15, 514, 5, '#8F9996') + ''.join(R(44 + bay * 529 + t * 128, yy + 1, 46, 13, '#FFF36B' if (t + row) % 3 == 0 else '#fff', 1) for t in range(4))
    return f'<section class="run14 shop14" style="--cx:.5"><div class="in14"><svg class="car14" viewBox="0 0 1600 640" role="img" aria-label="A supermarket shelf, everything on it pushed crooked and then set straight">{s}</svg></div></section>'

BANDS = {
    't0904-1245': lambda: stretch('dark14', tunnel(), cakes(), 'Birthday cakes riding the subway, a paper crown on one of the seats, and two slices with a lit cigarette stuck in the cream', cx=700),
    't0907-0908': lambda: stretch('walk14', walk(), '', 'Empty seats. Outside, somebody sits on the kerb smoking, and small dogs go by', cx=1306),
    't0911-1912': lambda: stretch('bus-14', street() + bus(), bear(284, 508), 'A big white bear in a blue scarf has a seat. A bus passes, and in its window there is somebody with long yellow hair, a mask and a blue-green shirt', cx=560),
    't0918-1052': lambda: stretch('dark14', tunnel(), groceries(125, 508) + bathcat(1258, 500), 'Somebody else’s groceries on the seats, and a tabby in a bathtub', cx=1000),
    't0922-1929': lambda: stretch('park14', park(), parcel(1202, 508), 'A bench in the park with a plaque for Dr. Li Wenliang, and a parcel on one of the seats', cx=800),
    't0926-2127': lambda: stretch('storm14', storm(), supper(1311, 508), 'Rain. The middle window has blown off and hangs by one corner', skip=1, cx=800, extra=pane()),
}

def cover():
    """The 拧 panel hangs by one screw and the pliers are on their way."""
    s = lg('cb14', (0, '#E4E8E5'), (1, '#AEB7B4'), d=DOWN) + R(0, 0, 900, 1200, 'url(#cb14)') + ''.join(R(0, y, 900, 3, '#8D9795') + R(0, y + 3, 900, 2, '#fff', 0, 'opacity=".7"') for y in (218, 502, 786, 1070)) + R(0, 0, 900, 30, '#FFFDEB')
    sc = lambda x, y, a, s_=1: G(f'translate({x} {y}) scale({s_})', C(2, 4, 19, '#59625F', .5), C(0, 0, 18, '#6F7977'), C(0, -1, 16, '#C9D0CD'), C(0, 0, 13.5, '#A9B2AF'), G(f'rotate({a})', P('M-3-10h6v7h7v6h-7v7h-6v-7h-7v-6h7Z', '#39423F')))
    def pl(x, y, ch, t='', f='#F7F3E6', ink='#1C2B4A'): return f'<g transform="translate({x} {y}) scale(.87) {t}">' + R(8, 12, 290, 290, '#4E5855', 6, 'opacity=".35"') + R(0, 0, 290, 290, f, 6) + f'<text x="145" y="237" text-anchor="middle" font-size="262" fill="{ink}" style="font-family:\'ZCOOL QingKe HuangYou\',\'PingFang SC\',sans-serif;font-weight:400">{ch}</text>' + ''.join(sc(a, b, (a * 3 + b) % 80, .8) for a, b in ((26, 26), (264, 26), (26, 264), (264, 264)) if not (t and (a, b) != (26, 26))) + '</g>'
    s += pl(180, 236, '把') + pl(466, 236, '它') + pl(466, 520, '好') + pl(180, 520, '拧', 'rotate(13 26 26)', '#F08A1D', '#FFF9EA') + ''.join(C(round(180 + a * .87), round(520 + b * .87), 7, '#3E4745') for a, b in ((264, 26), (26, 264), (264, 264)))
    return f'<svg viewBox="0 0 900 1200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs></defs>{s}{sc(560, 812, 30, 1.3)}<g transform="translate(562 830) rotate(-7) scale(.58)">{re.sub(r'(?<=[a-z])14(?=[)"])', '14c', hand())}</g></svg>'
