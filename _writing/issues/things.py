"""What was packed in July 2026: the things people left with them, one drawing each (after their own photographs where there are any).
Each is drawn around 0 0; THINGS gives the key, the words from the list, the box it needs, and the drawing."""
import math, random

def lg(i, *stops, d='x2="1" y2="1"'): return f'<linearGradient id="{i}" x1="0" y1="0" {d}>' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
def P(d, f, s='', w=0): return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round"' if s else '') + '/>'
def L(d, s, w=2, o=1): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' opacity="{o}"' if o != 1 else '') + '/>'
def R(x, y, w, h, f, r=0, more=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {more}/>'
def C(x, y, r, f, o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}"/>'
def G(t, *a, c=''): return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""} transform="{t}">{"".join(a)}</g>'

def pills(u):
    d = '<defs>' + lg(u + 'f', (0, '#F4F6F7'), (.35, '#C3CACE'), (.6, '#EDF0F1'), (1, '#A4ADB2')) + lg(u + 'y', (0, '#FFE58A'), (.5, '#F2B632'), (1, '#C07C12'), d='x2="0" y2="1"') + lg(u + 'r', (0, '#F08A7C'), (.5, '#CE3A2F'), (1, '#8C1F1A'), d='x2="0" y2="1"') + '</defs>'
    cap = lambda x, y: G(f'translate({x} {y})', P('M-19-9.500H0V9.500H-19A9.500 9.500 0 0 1-19-9.500Z', f'url(#{u}r)'), P('M0-9.500H19A9.500 9.500 0 0 1 19 9.500H0Z', f'url(#{u}y)'), L('M-18-5H16', '#fff', 2.6, .6))
    cells = ''.join(R(x - 32, y - 15, 64, 30, '#8F999F', 15, 'opacity=".5"') + R(x - 31, y - 15, 61, 28, '#fff', 14, 'opacity=".55"') + (cap(x, y) if (x, y) not in ((-35, -44), (35, 40)) else P(f'M{x-24} {y-6}l11 5 5-8 12 7 14-6-5 13-17 3-15-2Z', '#DDE2E5', '#7E888E', 1)) for x in (-35, 35) for y in (-86, -44, -2, 40, 82))
    return d + R(-76, -112, 152, 222, f'url(#{u}f)', 11) + L('M0-108V106M-74-65H74M-74-23H74M-74 19H74M-74 61H74', '#8D979D', 1, .6) + cells + G('translate(-35 -44)', cap(0, 0), c='pop')

def flops(u):
    # pink Tory Burch ones (their word); the round gold piece is a plain openwork rosette, not the mark
    d = '<defs>' + lg(u + 's', (0, '#F9BFCB'), (1, '#EE94AA')) + lg(u + 'b', (0, '#F58FAA'), (.5, '#E8688A'), (1, '#C44468')) + lg(u + 'g', (0, '#FFF0BE'), (.45, '#DDB058'), (1, '#96692A')) + '</defs>'
    ribs = ''.join(L(f'M-22 {k * 9}q11 5 22 0t22 0', '#D9708C', 1.3, .4) for k in range(-7, 11))
    sole = P('M-4-104C26-106 44-80 42-46C40-18 32 0 32 26C32 60 34 104 0 106C-32 106-34 66-32 32C-31 6-42-12-42-46C-42-80-28-102-4-104Z', '#B44A68') + G('translate(-2 -4)', P('M-4-104C26-106 44-80 42-46C40-18 32 0 32 26C32 60 34 104 0 106C-32 106-34 66-32 32C-31 6-42-12-42-46C-42-80-28-102-4-104Z', f'url(#{u}s)'), ribs, P('M-22 58Q0 42 22 60Q24 92 0 96Q-22 94-22 58Z', '#E98AA2'), P('M-18-88Q0-98 20-84Q30-62 22-46Q0-36-26-48Q-32-72-18-88Z', '#E98AA2'))
    strap = P('M-3-62C-22-54-44-28-46 14L-34 20C-32-10-18-34-2-44C14-34 30-12 33 18L45 12C43-28 20-54 3-62Z', '#9E3354') + G('translate(-2 -5)', P('M-3-62C-22-54-44-28-46 14L-34 20C-32-10-18-34-2-44C14-34 30-12 33 18L45 12C43-28 20-54 3-62Z', f'url(#{u}b)'), L('M-38 8C-34-20-20-40-2-50C16-40 34-20 38 8', '#FFD3DD', 1.6, .8)) + C(-1, -62, 6.5, '#9E3354') + C(-3, -66, 5, '#F7A9BD') + C(0, -43, 17, '#8A3350', .45) + G('translate(-2 -48)', C(0, 0, 17, f'url(#{u}g)'), C(0, 0, 13.5, '#C8506F'), ''.join(G(f'rotate({k * 45})', P('M0-3C4-6 4-11 0-14C-4-11-4-6 0-3Z', f'url(#{u}g)')) for k in range(8)), C(0, 0, 3.6, '#FFF0BE'), L('M-12-11A16 16 0 0 1 4-15.500', '#FFFBE8', 1.8, .9))
    return d + G('translate(-52 2) rotate(-9)', G('scale(-1 1)', sole, strap)) + G('translate(50 4) rotate(13)', sole, strap, c='tap')

def wallet(u):
    d = '<defs>' + lg(u + 'l', (0, '#8A5638'), (.45, '#6B3D25'), (1, '#40210F')) + lg(u + 'p', (0, '#FFFDF4'), (1, '#E3DAC2')) + '</defs>'
    note = G('translate(12 -34) rotate(7)', P('M-50-52H46L52 40H-46Z', f'url(#{u}p)', '#B9AE94', 1), P('M-50-6H49L49.500 2H-49.500Z', '#D6CCB2'), L('M-36-38q6-6 11 0t12 0 10 0 12 0 9 0M-36-24q7-5 12 0t9 0 13 0M-35 14q6-5 11 0t12 0 9 0 13 0M-34 27q6-5 12 0t10 0', '#2C3E66', 2), P('M34-52H46L47-40Z', '#CFC4A8'), c='note')
    return d + note + P('M-92-28Q-92-40-80-40H80Q92-40 92-28V74Q92 86 80 86H-80Q-92 86-92 74Z', '#2B150A') + P('M-92-32Q-92-44-80-44H80Q92-44 92-32V68Q92 80 80 80H-80Q-92 80-92 68Z', f'url(#{u}l)') + '<rect x="-85" y="-37" width="170" height="110" rx="8" fill="none" stroke="#C99468" stroke-width="1.8" stroke-dasharray="6 4"/>' + P('M92-4H50Q34-4 34 14T50 32H92Z', '#5A301B') + '<path d="M92 2H52Q40 2 40 14T52 26H92" fill="none" stroke="#C99468" stroke-width="1.6" stroke-dasharray="5 4"/>' + C(56, 14, 7, '#C8A24E') + C(54.5, 12, 3, '#FBE9B0') + L('M-70-22Q-20-30 20-24M-66 58Q-40 52-14 60', '#B07A55', 3, .5)

def flask(u):
    d = '<defs>' + lg(u + 'k', (0, '#4A4F4D'), (.22, '#232726'), (.6, '#0F1211'), (1, '#2E3331')) + lg(u + 'c', (0, '#565B59'), (.4, '#151817'), (.8, '#0A0C0B'), (1, '#3B403E'), d='x2="1" y2="0"') + '</defs>'
    ridge = ''.join(f'M{x} -112V-99' for x in range(-20, 22, 5))
    return d + R(-15, -98, 30, 20, '#101312') + G('translate(0 0)', R(-23, -114, 46, 17, f'url(#{u}c)', 4), L(ridge, '#6A706D', 1.2, .7), R(-19, -98, 38, 8, f'url(#{u}c)', 2), c='cap') + R(-78, -82, 156, 196, '#060807', 25) + R(-78, -85, 156, 196, f'url(#{u}k)', 25) + P('M-66-60Q-66-73-52-73H52Q30-64-30-62Q-56-60-57-20L-60 70Q-66 74-66 60Z', '#fff').replace('/>', ' opacity=".13"/>') + L('M66-52V84Q66 99 51 99H8', '#8B938F', 1.6, .55) + L('M22-20l14 2M-30 30l20-3', '#6E7572', 1, .7)

def clothes(u):
    fold = lambda y, w, h, f, dk, x=0: P(f'M{x-w} {y}Q{x-w-9} {y+h/2} {x-w} {y+h}H{x+w}Q{x+w+6} {y+h/2} {x+w} {y}Z', f) + L(f'M{x-w+2} {y+h*.36:.0f}Q{x} {y+h*.5:.0f} {x+w-2} {y+h*.34:.0f}M{x-w+2} {y+h*.7:.0f}Q{x} {y+h*.62:.0f} {x+w-2} {y+h*.72:.0f}', dk, 1.6, .8)
    top = (P('M-112-104Q-60-116 0-106Q62-116 112-102L118 22Q60 34 0 28Q-62 34-118 22Z', '#1D2024') + P('M-34-107Q0-84 36-107L28-110Q0-98-26-110Z', '#3A3F46') + L('M-37-106Q0-78 39-106', '#4B515A', 2)
           + G('translate(0 -34)', P('M-62 34C-70-6-44-44-2-44C42-44 68-8 60 34C34 48-34 48-62 34Z', '#E24B2C'), P('M-44 28C-50-2-30-28-2-28C28-28 48-2 42 28C22 37-24 37-44 28Z', '#F6C945'), ''.join(P(f'M0-10L-5-46L5-46Z', '#1D2024').replace('/>', f' transform="rotate({a} 0 6)"/>') for a in range(-90, 91, 30)), P('M-26 6Q0-16 26 6Q0 26-26 6Z', '#F5F0E2'), C(0, 5, 9, '#1D2024'), C(3, 2, 3, '#fff'))
           + L('M-104-92Q-96-40-108 14M104-92Q96-30 108 14M-70 20Q-20 12 20 22', '#000', 2.4, .5))
    return (P('M-122 112Q0 124 122 112L124 100H-124Z', '#000').replace('/>', ' opacity=".25"/>') + fold(82, 116, 30, '#5F6B78', '#414B56') + P('M-40 82L-8 112H-60Z', '#73808E') + P('M40 82L8 112H60Z', '#4D5864') + C(0, 101, 3.2, '#2B3138') + fold(62, 112, 24, '#E8DFC8', '#BDB193', 2) + ''.join(P(f'M{x} 66h12v16h-12z', '#3F7D5C') for x in range(-96, 100, 28))
            + fold(42, 114, 24, '#2F6FA6', '#1D4C78', -2) + fold(20, 113, 26, '#EFEDE8', '#B9B5AB') + G('translate(0 0)', top, c='lift'))

def vape(u):
    d = '<defs>' + lg(u + 'v', (0, '#C9D9EA'), (.3, '#7FA3C8'), (.55, '#B79AD0'), (1, '#6A4F93'), d='x2="0" y2="1"') + lg(u + 'e', (0, '#fff'), (.25, '#fff'), (.5, '#38304A'), (1, '#38304A'), d='x2="1" y2="0"') + '</defs>'
    puff = ''.join(C(x, y, r, '#fff', .8).replace('<circle', f'<circle class="puff" style="--w:{w}s"') for x, y, r, w in ((0, -112, 12, 0), (-12, -122, 16, .25), (12, -130, 18, .5)))
    return d + puff + P('M-11-104H11L15-82H-15Z', '#231F2C') + R(-22, -84, 44, 190, '#40325C', 15) + R(-23, -86, 44, 190, f'url(#{u}v)', 15) + P('M-16-74Q-10-80-4-78V96Q-14 96-16 88Z', '#fff').replace('/>', ' opacity=".34"/>') + R(-9, 34, 18, 5, '#fff', 2.5, 'class="lit"') + C(0, 88, 3, '#2A2338')

def lighter(u):
    """A Zippo in matte black. The lid swings back on its hinge and it lights."""
    d = '<defs>' + lg(u + 'g', (0, '#3B3C3E'), (.18, '#2A2B2D'), (.7, '#1E1F21'), (1, '#121314'), d='x2="1" y2="0"') + lg(u + 'm', (0, '#F4F5F4'), (.4, '#A9AEAD'), (.7, '#E4E7E6'), (1, '#6F7675'), d='x2="1" y2="0"') + f'<filter id="{u}n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .9 0 0 0 -.42"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>'
    matte = lambda x, y, w, h, p_: P(p_, f'url(#{u}g)') + P(p_, '#fff').replace('/>', f' filter="url(#{u}n)" opacity=".3"/>')
    flame = '<g class="flame">' + P('M-4-46C-24-64-14-86-3-112C2-92 20-78 10-56Q5-46-4-46Z', '#F7941E') + P('M-3-47C-14-60-7-72-2-88C2-74 11-66 5-54Q2-47-3-47Z', '#FFE57A') + P('M-3-47Q-8-54-3-62Q3-54 1-48Z', '#6FA8E8') + '</g>'
    teeth = ''.join(f'M{25 + 8*math.cos(a):.1f} {-34 + 8*math.sin(a):.1f}L{25 + 11*math.cos(a):.1f} {-34 + 11*math.sin(a):.1f}' for a in [i * .45 for i in range(14)])
    works = C(25, -34, 10, '#555C5B') + L(teeth, '#8C9392', 1.8) + C(25, -34, 3.4, '#C9CDCC') + R(-25, -48, 40, 38, f'url(#{u}m)', 3) + ''.join(C(x, y, 2.5, '#3A403F') for x in (-17, -5, 7) for y in (-39, -28)) + R(-37, -18, 74, 8, f'url(#{u}m)', 2)
    low = 'M-42-13H42V66Q42 74 34 74H-34Q-42 74-42 66Z'; top = 'M-42-16V-58Q-42-68-32-70Q0-75 32-70Q42-68 42-58V-16Z'
    body = P('M-42-10H42V69Q42 78 34 78H-34Q-42 78-42 69Z', '#08090A') + matte(-42, -13, 84, 87, low) + L('M-41-12H41', '#5A5C5F', 1.6, .9) + L('M-38-6V64Q-38 70-32 70', '#77797C', 1.6, .55)
    lid = '<g class="zl">' + matte(-42, -72, 84, 56, top) + L('M-38-20V-57Q-37-65-30-66Q0-71 30-66', '#77797C', 1.6, .55) + L('M-41-17H41', '#08090A', 1.8) + '</g>'
    return d + flame + works + body + lid + R(-46, -24, 6, 20, '#4A4C4F', 2.5) + L('M-46-17h6M-46-11h6', '#17181A', 1.2)

def soap(u):
    d = '<defs>' + lg(u + 's', (0, '#F3F7E4'), (.5, '#CFE0B4'), (1, '#93AF74')) + '</defs>'
    leaf = lambda t: G(t, P('M0 0C10-14 30-18 46-8C32 8 12 10 0 0Z', '#A9C189'), L('M2 0Q22-6 42-8', '#8AA66B', 1.4))
    return (d + P('M-96-6C-96-50-60-62 0-62S96-50 96-6V12C96 52 60 64 0 64S-96 52-96 12Z', '#7C985F') + P('M-96-10C-96-54-60-66 0-66S96-54 96-10S60 48 0 48S-96 34-96-10Z', f'url(#{u}s)') + '<ellipse cy="-10" rx="70" ry="40" fill="none" stroke="#A9C189" stroke-width="3"/><ellipse cy="-8.500" rx="70" ry="40" fill="none" stroke="#fff" stroke-width="1.4" opacity=".8"/>'
            + leaf('translate(-4 2) rotate(-28)') + leaf('translate(-6 2) rotate(-150)') + leaf('translate(-4 4) rotate(-88) scale(.7)') + L('M-5 2Q-4 12-8 20', '#8AA66B', 2.4) + L('M-76-28Q-60-52-20-56', '#fff', 5, .75)
            + ''.join(f'<g class="bub" style="--w:{w}s"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="1.6"/><path d="M{x-r*.5:.0f} {y-r*.3:.0f}q2-5 7-5" fill="none" stroke="#fff" stroke-width="2"/></g>' for x, y, r, w in ((60, -58, 13, 0), (38, -74, 8, .3), (78, -76, 9, .55), (-58, -60, 10, .8))))

def scarf(u):
    """Yellow knitted wool, folded once over itself, the fringe loose."""
    def run(x0, y0, x1, y1, w, c, dk, lt):
        n = int(math.hypot(x1 - x0, y1 - y0) / 7); ux, uy = (x1 - x0) / n, (y1 - y0) / n; h = math.hypot(ux, uy); nx, ny = -uy / h, ux / h
        s = f'<path d="M{x0 + nx*w:.0f} {y0 + ny*w:.0f}L{x1 + nx*w:.0f} {y1 + ny*w:.0f}L{x1 - nx*w:.0f} {y1 - ny*w:.0f}L{x0 - nx*w:.0f} {y0 - ny*w:.0f}Z" fill="{c}"/>'
        a = b = ''
        for i in range(n):
            for k in range(-4, 5):
                q = k * w / 4.5; x, y = x0 + ux * i + nx * q, y0 + uy * i + ny * q
                a += f'M{x - nx*w*.1:.1f} {y - ny*w*.1:.1f}L{x + ux*.9:.1f} {y + uy*.9:.1f}'; b += f'M{x + ux*.9:.1f} {y + uy*.9:.1f}L{x + nx*w*.1:.1f} {y + ny*w*.1:.1f}'
        return s + L(a, dk, 2.2, .75) + L(b, lt, 2, .7)
    fr = lambda x, y, a: G(f'translate({x} {y}) rotate({a})', ''.join(L(f'M{k} 0q{(k * 7) % 5 - 2} 16 {(k * 3) % 7 - 3} {30 + (k * 5) % 7}', '#D39A1C' if k % 2 else '#F0BE3C', 3.4) for k in range(-27, 29, 6)))
    return (fr(-86, 76, 32) + run(66, -70, -84, 74, 30, '#D9A124', '#A87212', '#F3C95A') + P('M20-64L74-22L34 12L-14-24Z', '#5E3C06').replace('/>', ' opacity=".4"/>') + run(-94, -52, 92, -58, 33, '#EDB733', '#BD8418', '#FBDD84')
            + P('M-94-88Q-126-54-94-18Q-84-54-94-88Z', '#B37A14') + G('translate(0 0)', fr(62, 88, -12) + P('M60-92Q124-84 104-26L60-24Z', '#B37A14') + run(78, -38, 60, 88, 31, '#EDB733', '#BD8418', '#FBDD84'), c='wag'))

def gwatch(u):
    """The one from 源源: leopard strap, black case, wire over the glass."""
    rnd = random.Random(8); d = '<defs>' + lg(u + 'l', (0, '#D8A65E'), (.5, '#F0CE8C'), (1, '#B27C38'), d='x2="1" y2="0"') + lg(u + 'c', (0, '#4C5054'), (.4, '#1B1D20'), (1, '#0A0B0C')) + f'<clipPath id="{u}k"><path d="M-27-122H27L32-44H-32ZM-32 44H32L27 122H-27Z"/></clipPath></defs>'
    spots = ''.join(G(f'translate({rnd.uniform(-30, 30):.0f} {s * rnd.uniform(48, 120):.0f}) rotate({rnd.randint(0, 180)}) scale({rnd.uniform(.7, 1.1):.2f})', P('M-7-2Q-6-8 1-7Q7-6 7 0Q3 1 2-2Q-2-4-4 1Z', '#2A1A0E'), P('M-5 4Q0 8 6 3Q7 8 0 9Q-6 9-5 4Z', '#2A1A0E'), C(0, 1, 2.6, '#A46A2C')) for s in (-1, 1) for _ in range(17))
    ticks = ''.join(f'<path d="M0-35V-{28 if k % 3 else 25}" transform="rotate({k*30})" stroke="{"#D9B45C" if k % 3 == 0 else "#D7D9DA"}" stroke-width="{3.4 if k % 3 == 0 else 1.8}"/>' for k in range(12))
    return (d + P('M-27-122H27L32-44H-32ZM-32 44H32L27 122H-27Z', f'url(#{u}l)') + f'<g clip-path="url(#{u}k)">{spots}</g>' + ''.join(R(x, y, 13, 16, '#8E9396', 4) for x, y in ((49, -34), (49, 18), (-62, -34), (-62, 18))) + R(52, -9, 12, 18, '#B98E3C', 4)
            + P('M-34-60H34L56-38V38L34 60H-34L-56 38V-38Z', '#050607') + P('M-34-62H34L55-40V36L34 58H-34L-55 36V-40Z', f'url(#{u}c)') + ''.join(C(x, y, 3.4, '#B98E3C') + L(f'M{x-2} {y}h4', '#5E4312', 1.2) for x, y in ((-40, -44), (40, -44), (-40, 41), (40, 41))) + C(0, -2, 42, '#0A0B0C') + C(0, -2, 39, '#1E2225') + G('translate(0 -2)', ticks, R(4, 8, 26, 13, '#9EAA9A', 2), L('M8 12v5M13 12h4v5h-4zM21 12v5M25 12h3v5h-3z', '#1E2225', 1.4), L('M-26 16H-6M-26 20H-10', '#6D7478', 1.4))
            + '<g class="gh">' + L('M0-2V-22', '#E8C565', 4.4) + '</g><g class="gm">' + L('M0-2L22-20', '#F2F2EE', 3) + '</g>' + C(0, -2, 4, '#E8C565') + L('M-54-26Q-20-58 22-55M54 24Q20 56-22 53', '#7F8588', 3.6) + L('M-54-27Q-20-59 22-56', '#D7DBDC', 1.2) + P('M-26-32Q-6-42 14-38L-10 20Q-32 6-26-32Z', '#fff').replace('/>', ' opacity=".09"/>'))

def calc(u):
    d = '<defs>' + lg(u + 'b', (0, '#5A6068'), (.5, '#34383E'), (1, '#1B1D21')) + lg(u + 'd', (0, '#C9D4BE'), (1, '#9EAE92'), d='x2="0" y2="1"') + '</defs>'
    key = lambda x, y, w, h, f, t='', tc='#fff': R(x, y + 2.5, w, h, '#0B0C0E', 4) + R(x, y, w, h, f, 4) + R(x + 2, y + 1.5, w - 4, 2.6, '#fff', 1.3, 'opacity=".28"') + (f'<text x="{x + w/2}" y="{y + h*.74:.0f}" font-size="{h*.72:.0f}" text-anchor="middle" fill="{tc}" font-weight="600">{t}</text>' if t else '')
    small = ''.join(key(-60 + i * 21, -22 + j * 15, 17, 10, '#4A5058' if (i + j) % 4 else '#4E7FB5') for j in range(3) for i in range(6))
    nums = ''.join(key(-60 + i * 25.4, 28 + j * 19.5, 21, 15, '#E4E1D9' if i < 3 else '#D8622E', t, '#23262A' if i < 3 else '#fff') for j, row in enumerate(('789÷', '456×', '123−', '0.=+')) for i, t in enumerate(row))
    return (d + R(-74, -112, 148, 224, '#0B0C0E', 15) + R(-74, -115, 148, 224, f'url(#{u}b)', 15) + R(-63, -98, 126, 56, '#15171A', 7) + R(-58, -93, 116, 46, f'url(#{u}d)', 4)
            + '<g font-family="ui-monospace, Menlo, monospace" font-size="34" font-weight="700" text-anchor="end" fill="#1D2A20"><text class="n19" x="52" y="-59">19</text><text class="n65" x="52" y="-59">6.5</text></g>' + f'<g font-family="Bricolage Grotesque, Arial, sans-serif">{small}{nums}</g>'.replace('75.4', '60.200') + L('M-68-104V96', '#fff', 1.6, .22))

def massager(u):
    """A black back rest: leather round the edge, mesh in the middle, four kneading heads under it that turn in pairs."""
    d = ('<defs>' + lg(u + 'b', (0, '#4A4B4F'), (.3, '#2A2B2E'), (1, '#111214')) + lg(u + 'c', (0, '#2E3034'), (.5, '#1B1C1F'), (1, '#26282B'), d='x2="1" y2="0"')
         + f'<radialGradient id="{u}k" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#6A6D73"/><stop offset=".55" stop-color="#3A3C41"/><stop offset="1" stop-color="#1A1B1E"/></radialGradient><radialGradient id="{u}h"><stop offset="0" stop-color="#FF5A36" stop-opacity=".9"/><stop offset="1" stop-color="#FF5A36" stop-opacity="0"/></radialGradient>'
         + f'<pattern id="{u}m" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="3" cy="3" r="1.300" fill="#000" opacity=".55"/></pattern></defs>')
    out = 'M-52-108Q0-118 52-108Q74-103 76-78Q78-44 68-14Q62 8 72 40Q82 78 74 94Q68 108 46 110Q0 116-46 110Q-68 108-74 94Q-82 78-72 40Q-62 8-68-14Q-78-44-76-78Q-74-103-52-108Z'
    mid = 'M-40-90Q0-98 40-90Q52-87 53-72Q54-40 47-12Q43 10 50 42Q57 74 52 84Q48 92 34 93Q0 97-34 93Q-48 92-52 84Q-57 74-50 42Q-43 10-47-12Q-54-40-53-72Q-52-87-40-90Z'
    pair = lambda y, t: ''.join(f'<g transform="translate({x} {y})"><circle class="heat" r="30" fill="url(#{u}h)"/><g class="kn kn{t if x < 0 else 1 - t}">{C(0, 0, 19, "#0D0E10", .7)}' + ''.join(C(round(10 * math.cos(a), 1), round(10 * math.sin(a), 1), 8, f'url(#{u}k)') for a in (.6, .6 + math.tau / 3, .6 + 2 * math.tau / 3)) + '</g></g>' for x in (-23, 23))
    cord = L('M66 84C96 92 98 62 84 52', '#17181A', 5) + G('translate(83 34) rotate(8)', R(-10, -22, 21, 42, '#0B0C0D', 7), R(-11, -24, 21, 42, '#34363A', 7), C(-.5, -14, 3.6, '#E5432D'), C(-.5, -2, 3, '#8D9197'), C(-.5, 8, 3, '#8D9197'))
    return (d + P(out, '#050506').replace('/>', ' transform="translate(2 5)"/>') + P(out, f'url(#{u}b)') + f'<path d="{out}" fill="none" stroke="#6B6D72" stroke-width="1.500" stroke-dasharray="5 3.500" transform="scale(.93)" opacity=".7"/>' + P(mid, f'url(#{u}c)') + pair(-48, 0) + pair(46, 1) + P(mid, f'url(#{u}m)').replace('/>', ' pointer-events="none"/>') + L(mid, '#08090A', 3) + L('M-46-101Q0-110 46-101', '#9A9CA1', 2.4, .7) + L('M-69-76Q-70-46-62-18', '#8A8C91', 2, .5)
            + R(-15, 101, 30, 8, '#0E0F10', 3) + cord)

def photos(u):
    d = '<defs>' + lg(u + 'e', (0, '#EFE2C4'), (1, '#C9B183')) + '</defs>'
    def one(x, y, a, bg, hair, top, k): return G(f'translate({x} {y}) rotate({a})', R(-31, -42, 62, 84, '#000', 2, 'opacity=".22" transform="translate(2 4)"'), R(-31, -42, 62, 84, '#FFFEFA', 2), R(-26.5, -37.5, 53, 75, bg), P('M-24 37.500Q-24 16-8 13H8Q24 16 24 37.500Z', top), P('M-8 6H8V16Q0 22-8 16Z', '#E3B596'), f'<ellipse cy="-6" rx="13.500" ry="16.500" fill="#EFC5A6"/>', hair, c=k)
    girl = P('M-15-4C-19-28-8-28 0-28S19-28 15-4L13-10Q6-20-8-17Q-13-14-13-6Z', '#241A17') + C(-20, -8, 7.5, '#241A17') + C(20, -8, 7.5, '#241A17') + C(-15, -13, 2.6, '#E2433B') + C(15, -13, 2.6, '#E2433B')
    boy = P('M-14.500-7C-17-26-8-27 0-27S18-26 14.500-7L12-14Q0-19-12-14Z', '#1D1715')
    return d + P('M-86-58L82-70L92 84L-78 92Z', '#8F7A4E') + P('M-88-62L80-74L90 80L-80 88Z', f'url(#{u}e)') + one(-32, -12, -9, '#3E7FC2', girl, '#F5F2EA', 'p1') + one(36, -4, 8, '#C63B33', boy, '#2D4A7A', 'p2') + P('M-84 20L87 12L90 80L-80 88Z', '#F2E7CC') + L('M-84 20L87 12', '#B79F6C', 2) + L('M-60 44L10 40M-60 58L-16 56', '#A8946A', 2.4)

def magnets(u):
    d = '<defs>' + lg(u + 'w', (0, '#8FC9D8'), (1, '#2C7F9A'), d='x2="0" y2="1"') + lg(u + 'g', (0, '#F7E3A5'), (.5, '#C99B3F'), (1, '#8A6420')) + '</defs>'
    a = G('translate(-34 -34) rotate(-8)', R(-54, -40, 108, 80, '#4A3411', 9, 'transform="translate(3 5)"'), R(-54, -40, 108, 80, f'url(#{u}g)', 9), R(-48, -34, 96, 68, f'url(#{u}w)', 5), P('M-48 6V-8H-38V-20H-28V-4H-20V-28H-10V-12H-2V-22L6-30L14-22V-6H22V-18H34V0H48V6Z', '#F3EEDF'), P('M-48 6H48V29Q48 34 43 34H-43Q-48 34-48 29Z', '#1F5F78'), L('M-38 16q8-5 16 0t16 0 16 0 16 0M-24 25q8-5 16 0t16 0 16 0', '#CDE9EE', 2.2), c='m1')
    b = G('translate(44 32) rotate(12)', C(3, 5, 41, '#5A1D17'), C(0, 0, 41, f'url(#{u}g)'), C(0, 0, 36, '#C8452F'), P('M-26 14Q-14-22 4-22Q22-20 27 6Q12-4 2 6Q-8 18-26 14Z', '#F6D9A8'), L('M-16 8Q-4-10 14-12', '#C98A4A', 2.4), C(12, -12, 2.6, '#3A1510'), c='m2')
    c_ = G('translate(-38 56) rotate(6)', R(-32, -20, 64, 40, '#173A2C', 6, 'transform="translate(2 4)"'), R(-32, -20, 64, 40, '#2F7D5B', 6), R(-28, -16, 56, 32, 'none', 4, 'stroke="#F4EBD2" stroke-width="2"'), L('M-18 0H14M6-8L15 0L6 8', '#F4EBD2', 4), c='m3')
    return d + a + b + c_

def card(u):
    d = '<defs>' + lg(u + 'p', (0, '#FBF6E9'), (1, '#DED4BC')) + '</defs>'
    rnd = random.Random(12)
    lines = ''.join(L('M' + f'{-102 + rnd.uniform(0, 5):.0f} {y}' + ''.join(f'q{rnd.uniform(2, 5):.0f} {rnd.choice((-7, -5, 5, -8))} {rnd.uniform(6, 10):.0f} {rnd.uniform(-1.5, 1.5):.1f}' for _ in range(n)), '#2A2C33', 1.7) for y, n in ((-34, 12), (-18, 13), (-2, 9)))
    return (d + P('M-116-66L114-72L118 70L-112 76Z', '#8D8268') + P('M-118-70L112-76L116 66L-114 72Z', f'url(#{u}p)') + lines + '<text x="-92" y="38" font-family="Long Cang, cursive" font-size="25" fill="#2A2C33" transform="rotate(-4 -92 38)" textLength="104" lengthAdjust="spacingAndGlyphs">我永远喜欢你</text>'
            + L('M30 14H100M30 32H102M30 50H102', '#A79B80', 1.4) + L('M16-54V56', '#B8AC90', 1.4) + G('translate(82 -44) rotate(2)', P('M-22-25H22V25H-22Z', '#fff', '#C9BD9F', 1), R(-19, -22, 38, 44, '#EAF2F3'), P('M-19 12Q-10 7 0 12T19 11V22H-19Z', '#2C76A8'), P('M-13 6H13L8 13H-8Z', '#9A2A22'), P('M-1-16L-1 4H-13Q-3-4-1-16ZM1-18V4H14Q12-8 1-18Z', '#D8432F'))
            + '<g fill="none" stroke="#3A3F4A" stroke-width="1.8" opacity=".75"><circle cx="50" cy="-28" r="20"/><circle cx="50" cy="-28" r="13"/><path d="M68-38q9-5 18 0t18 0M69-28q9-5 18 0t18 0M68-18q9-5 18 0t18 0"/></g>' + P('M-114 72l0-16 10-13 8 9 9-16 14 22 7 12Z', '#B9B6A8'))

def butterfly(u):
    """Folded from white paper printed with black flowers; the print runs a different way on every fold."""
    bloom = lambda x, y, k, a: G(f'translate({x} {y}) rotate({a}) scale({k})', ''.join(f'<ellipse cy="-6.500" rx="3.600" ry="5.200" transform="rotate({q})"/>' for q in range(0, 360, 72)), '<circle r="2.300" fill="#fff"/>')
    tile = ('<g fill="#17171A">' + bloom(12, 12, .95, 0) + bloom(33, 31, .8, 30) + '<circle cx="33" cy="9" r="1.900"/><circle cx="10" cy="33" r="1.900"/><circle cx="22" cy="24" r="1.200"/><circle cx="40" cy="18" r="1.200"/><circle cx="21" cy="40" r="1.200"/><circle cx="3" cy="23" r="1.200"/></g><path d="M24 14Q29 17 26 21M15 27Q18 31 23 30" fill="none" stroke="#17171A" stroke-width="1.300" stroke-linecap="round"/>')
    d = '<defs>' + ''.join(f'<pattern id="{u}{n}" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate({a}) scale({k})">{tile}</pattern>' for n, a, k in (('p', 14, .62), ('q', 62, .62), ('r', -34, .62))) + '</defs>'
    fold = lambda way, paper_, n: P(way, paper_) + P(way, f'url(#{u}{n})')
    wing = (fold('M0-22L78-84L92-14L34 12Z', '#FDFDFB', 'p') + fold('M0-22L92-14L34 12Z', '#D9DADC', 'q') + P('M78-84L92-14L58-30Z', '#F1F1EF') + fold('M0-6L34 12L74 34L52 84L12 40Z', '#F7F7F5', 'r') + fold('M0-6L74 34L52 84Z', '#CFD1D4', 'p') + P('M52 84L12 40L30 38Z', '#EDEDEB')
            + L('M0-22L58-30L92-14M0-6L74 34M0-22L92-14', '#8E9196', 1, .7) + L('M0-22L78-84L92-14L34 12L74 34L52 84L12 40L0-6', '#A9ACB1', 1, .8))
    return d + '<g class="fly"><g class="wl">' + G('scale(-1 1)', wing) + f'</g><g class="wr">{wing}</g>' + P('M-5-40L0-50L5-40L4 44L0 62L-4 44Z', '#FFFFFF', '#A9ACB1', .8) + P('M0-50L5-40L4 44L0 62Z', '#BFC2C6') + '</g>'

def hippo(u):
    rnd = random.Random(42); d = f'<defs><radialGradient id="{u}h" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#C9C2BB"/><stop offset=".6" stop-color="#A29A94"/><stop offset="1" stop-color="#6F6863"/></radialGradient></defs>'
    def fur(cx, cy, rx, ry, n, down=.5, cols=('#D9D3CC', '#B8B0A9', '#8B837D', '#EAE5DF')):
        o = {c: '' for c in cols}
        for _ in range(n):
            a = rnd.uniform(0, math.tau); q = rnd.random() ** .45; x, y = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a); k = rnd.uniform(8, 16); vx, vy = math.cos(a) * q + rnd.uniform(-.5, .5), math.sin(a) * q + down + rnd.uniform(-.3, .3)
            o[rnd.choice(cols)] += f'M{x:.0f} {y:.0f}q{vx*k*.7 + rnd.uniform(-4, 4):.0f} {vy*k*.3:.0f} {vx*k:.0f} {vy*k:.0f}'
        return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{u}h)"/>' + ''.join(L(v, c, 2.3) for c, v in o.items())
    foot = lambda x, y, a: G(f'translate({x} {y}) rotate({a})', fur(0, -14, 27, 34, 120), '<ellipse cy="16" rx="19" ry="11" fill="#CFC2B4"/><ellipse cy="14" rx="13" ry="6" fill="#DFD5C9"/>')
    return d + '<g class="sq">' + foot(-50, 84, 14) + foot(52, 84, -14) + fur(0, 40, 66, 60, 420) + foot(-72, 34, 48) + foot(72, 34, -48) + fur(-40, -92, 14, 14, 50) + fur(40, -92, 14, 14, 50) + fur(0, -52, 58, 48, 330) + fur(0, -20, 52, 34, 300, .2) + ''.join(C(x, -58, 6.4, '#17130F') + C(x - 2, -60.5, 2, '#fff') for x in (-24, 24)) + ''.join(f'<ellipse cx="{x}" cy="-28" rx="4.500" ry="3" fill="#5B534D"/>' for x in (-15, 15)) + '</g>'

def dwatch(u, watch):
    """The one with the green leather strap: the same drawing as in spring 2023, and it still runs."""
    return watch('k-dai', '').replace('<svg class="watch k-dai"', '<svg class="watch k-dai" x="-35" y="-152" width="70" height="305"').replace(' role="img" aria-label=""', '').replace('w-hide', u + 'hide').replace('w-steel', u + 'steel').replace('w-face', u + 'face')

THINGS = [  # key, the words in the list, half width, half height, drawing
    ('pills', '刘骞驰的感冒药', 82, 118, pills), ('flops', '肖肖送的人字拖', 112, 116, flops), ('wallet', '孔羊留下的钱包和小纸条', 98, 96, wallet), ('flask', '关关的酒壶', 84, 122, flask),
    ('clothes', '从鑫鑫那继承的无数件大印花t恤裤衩甚至还有一套薄西装', 128, 124, clothes), ('vape', '严某的电子烟', 30, 112, vape), ('lighter', '苏的打火机', 50, 80, lighter),
    ('soap', '前年去湾区找美西人时房东阿姨送我的肥皂', 100, 76, soap), ('scarf', '李昕诺的围巾', 126, 124, scarf), ('dwatch', '戴睿的手表', 40, 152, dwatch), ('gwatch', '源源的手表', 68, 126, gwatch), ('calc', '陈某的计算器', 80, 118, calc),
    ('massager', '小杜送的按摩仪', 90, 118, massager), ('photos', '女神和焱焱小时候的证件照', 96, 96, photos), ('magnets', '戴老师出差带回来的冰箱贴', 94, 84, magnets), ('card', '沫沫七年前从南京寄过来的明信片', 122, 80, card),
    ('butterfly', '去年住院时同病房的小姑娘送给我一只纸折蝴蝶', 98, 90, butterfly), ('hippo', '王哥给我买的毛绒玩具', 108, 118, hippo),
]

# where each lies in the open box: middle and turn, first for a wide box (1120 x 900), then for a tall one (720 x 1240)
PLACE = {
    'clothes': (158, 150, -4, 150, 142, -4), 'scarf': (446, 156, 5, 562, 150, 5), 'card': (728, 108, -7, 372, 330, -5), 'flops': (984, 150, 7, 598, 424, 8),
    'calc': (106, 440, -7, 106, 416, -6), 'flask': (284, 452, 5, 112, 690, -4), 'dwatch': (414, 446, -4, 258, 560, 7), 'hippo': (574, 430, 2, 406, 566, -2), 'gwatch': (738, 338, 8, 640, 694, -6),
    'massager': (884, 424, 6, 550, 940, 5), 'pills': (1024, 556, 8, 102, 944, 7), 'wallet': (132, 742, 8, 330, 806, -7), 'lighter': (290, 744, -9, 230, 966, 10), 'photos': (426, 700, -4, 366, 992, 5),
    'soap': (606, 790, 6, 122, 1158, -4), 'butterfly': (654, 648, 14, 350, 1140, 9), 'magnets': (822, 676, 5, 612, 1144, -6), 'vape': (912, 826, 74, 480, 1118, 26),
}

def draw(k, f, watch): return f('t' + k, watch) if k == 'dwatch' else f('t' + k)

def crate(watch):
    out = ''
    for k, words, a, b, f in THINGS:
        x, y, t, X, Y, T = PLACE[k]
        out += (f'<button type="button" class="it it-{k}" data-words="{words}" aria-label="{words}" style="--w:{2.18*a:.0f};--h:{2.18*b:.0f};--x:{x};--y:{y};--r:{t}deg;--X:{X};--Y:{Y};--R:{T}deg">'
                f'<svg viewBox="{-a} {-b} {2*a} {2*b}" aria-hidden="true"><g id="th-{k}">{draw(k, f, watch)}</g></svg></button>')
    return out

def paper(w, h, seed, n=60):
    """Crumpled blue packing paper."""
    rnd = random.Random(seed); s = f'<rect width="{w}" height="{h}" fill="#7FA3B5"/>'
    for i in range(n):
        x, y, q = rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(60, 170); a = sorted(rnd.uniform(0, math.tau) for _ in range(5))
        s += f'<path d="M{"L".join(f"{x + q * math.cos(t) * rnd.uniform(.5, 1):.0f} {y + q * math.sin(t) * rnd.uniform(.5, 1):.0f}" for t in a)}Z" fill="{rnd.choice(["#6C91A5", "#8FB3C3", "#A5C4D0", "#5D8297", "#7FA3B5"])}" opacity="{rnd.uniform(.12, .42):.2f}"/>'
    return f'<svg class="paper" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg>'

def eye(x, y, a, b_, col, tilt=0, pw=.42):
    """An eye whose pupil can look round (issue.js) and blink."""
    return f'<g class="eye" transform="translate({x} {y}) rotate({tilt})"><ellipse rx="{a + 1.6}" ry="{b_ + 1.4}" fill="#1B1410"/><ellipse rx="{a}" ry="{b_}" fill="{col}"/><g class="pup"><ellipse rx="{a * pw:.1f}" ry="{b_ * .86:.1f}" fill="#0E0B08"/><circle cx="{-a * .3:.1f}" cy="{-b_ * .4:.1f}" r="{a * .2:.1f}" fill="#fff"/></g></g>'

def tabby():
    """She sits very straight. Feet at 0 0, about 290 high."""
    dk = '#33241A'
    body = P('M-62-6C-84-60-70-132-40-172C-20-186 22-186 42-170C82-140 100-60 84-14C78 4-50 6-62-6Z', '#7D6245') + P('M42-170C82-140 100-60 84-14C80-2 58 0 46-2C62-60 60-120 24-178Z', '#5E4732')
    stripes = ''.join(L(d, dk, w, .85) for d, w in (('M50-150Q74-138 82-116', 8), ('M54-124Q80-110 88-86', 8), ('M58-96Q80-84 90-58', 8), ('M58-66Q80-56 88-34', 8), ('M54-38Q70-32 82-18', 7), ('M-48-150Q-62-136-68-114', 6), ('M-56-116Q-66-102-72-82', 6)))
    chest = P('M-34-164C-46-120-36-86-24-62C-8-50 10-50 24-62C38-90 44-124 34-164Z', '#A98A63') + ''.join(L(f'M{x} {y}q{q} 10 {q * 1.6:.0f} 22', '#D3B78D', 3, .7) for x, y, q in ((-20, -146, 2), (-6, -140, 1), (8, -142, -1), (20, -146, -3), (-14, -114, 2), (2, -108, 0), (16, -114, -2)))
    leg = lambda x, m: P(f'M{x-20*m}-84C{x-24*m}-50 {x-18*m}-24 {x-20*m}-8Q{x-22*m} 6 {x} 7Q{x+20*m} 6 {x+17*m}-8C{x+13*m}-30 {x+18*m}-58 {x+12*m}-88Z', '#8A6C4B') + ''.join(L(f'M{x-19} {y}Q{x} {y+7} {x+16} {y-1}', dk, 6, .8) for y in (-66, -46, -28)) + P(f'M{x-21}-8Q{x-23} 8 {x} 8Q{x+22} 8 {x+19}-8Q{x}-16 {x-21}-8Z', '#C3A477') + L(f'M{x-7}-3V6M{x+6}-3V6', dk, 1.8, .7)
    tail = '<g class="tl">' + L('M72-16C124-10 132-44 116-70', '#5E4732', 19) + L('M100-16l6 14M118-30l15 4M121-50l15-6', dk, 7, .8) + '</g>'
    head = ('<g class="hd">' + P('M-54-236L-58-300Q-34-290-18-262Z', '#7D6245') + P('M54-236L58-300Q34-290 18-262Z', '#7D6245') + P('M-48-246L-51-284Q-36-276-27-262Z', '#D09A86') + P('M48-246L51-284Q36-276 27-262Z', '#D09A86')
            + P('M0-272C40-272 62-248 62-216C62-182 34-164 0-164S-62-182-62-216C-62-248-40-272 0-272Z', '#8A6C4B') + P('M0-226C16-226 32-206 32-190C32-172 16-164 0-164S-32-172-32-190C-32-206-16-226 0-226Z', '#E2CBA4') + P('M-9-254Q0-262 9-254L11-206H-11Z', '#A98A63')
            + ''.join(L(d, dk, w, .9) for d, w in (('M-16-268L-13-242', 5.5), ('M0-271V-246', 5.5), ('M16-268L13-242', 5.5), ('M-30-262L-25-246', 5), ('M30-262L25-246', 5), ('M-44-206Q-56-204-62-196', 5), ('M44-206Q56-204 62-196', 5), ('M-42-196Q-50-190-54-180', 4.5), ('M42-196Q50-190 54-180', 4.5), ('M-46-226Q-56-228-62-224', 4.5), ('M46-226Q56-228 62-224', 4.5)))
            + eye(-25, -220, 12, 9.500, '#B9C25C', 8) + eye(25, -220, 12, 9.500, '#B9C25C', -8) + P('M-8-199H8L0-189Z', '#B4664E') + L('M0-189V-183M0-183Q-8-175-15-181M0-183Q8-175 15-181', dk, 2.2)
            + L('M-20-190L-82-200M-20-186L-84-182M-19-182L-78-166M20-190L82-200M20-186L84-182M19-182L78-166', '#fff', 1.4, .8) + '</g>')
    return f'<g class="cat">{tail}{body}{stripes}{chest}{leg(-24, 1)}{leg(24, 1)}{head}</g>'

def loaf():
    """White, with black over the ears and one eye and on the chin. Lies folded up, about 150 high."""
    w, sh = '#F6F4EF', '#D3D0CB'
    body = P('M-92 0C-116-40-84-84-30-94C40-108 104-86 116-44C124-10 112 2 92 4H-70Q-86 6-92 0Z', w) + P('M40-96C98-88 118-62 118-34C120-8 110 3 92 4H40C76-10 88-50 40-96Z', sh) + P('M-84-4Q-92-20-66-22Q-38-20-30-6Q-34 6-58 6Q-78 6-84-4Z', '#fff') + P('M-40-2Q-36-18-14-18Q8-14 8-2Q2 6-16 6Q-34 6-40-2Z', '#fff') + L('M-66-2v7M-20-2v7', '#C4C0BA', 2) + '<g class="tl">' + L('M104-6C120 8 70 14 34 6', '#1D1B1C', 15) + '</g>'
    head = ('<g class="hd">' + P('M-72-114L-76-166Q-54-158-42-138Z', w) + P('M6-114L10-166Q-12-158-24-138Z', '#1D1B1C') + P('M-67-124L-69-152Q-56-147-50-138Z', '#EBAFA8') + P('M1-124L3-152Q-10-147-16-138Z', '#8E5F5C')
            + P('M-33-148C-2-148 18-126 18-98C18-68-4-54-33-54S-84-68-84-98C-84-126-64-148-33-148Z', w) + P('M-52-146C-40-150-12-150 2-138C14-128 18-112 17-102C8-104 2-112-4-116C-16-120-20-132-28-136C-38-134-46-138-52-146Z', '#1D1B1C')
            + eye(-54, -100, 10.500, 8, '#C7CB6B', 6) + eye(-12, -100, 10.500, 8, '#C7CB6B', -6) + P('M-40-84H-26L-33-76Z', '#E59C96') + L('M-33-76V-70M-33-70Q-40-64-46-69M-33-70Q-26-64-20-69', '#5B5250', 2) + P('M-42-62Q-33-58-24-62Q-24-52-33-52T-42-62Z', '#1D1B1C')
            + L('M-50-76L-104-84M-50-72L-104-68M-16-76L38-84M-16-72L38-68', '#B9B4AE', 1.4) + '</g>')
    return f'<g class="cat">{body}{head}</g>'

def green_chair():
    return ('<g fill="none" stroke="#17181A" stroke-linecap="round"><path d="M0 210V300" stroke-width="20"/><path d="M0 300L-120 338M0 300L120 338M0 300L-46 352M0 300L58 350" stroke-width="15"/><path d="M-150 60V130Q-150 160-110 170M150 60V130Q150 160 110 170" stroke-width="17"/></g>' + ''.join(C(x, y, 13, '#101113') for x, y in ((-122, 350), (122, 350), (-48, 364), (60, 362)))
            + P('M-96-244Q-90-270-60-272H60Q90-270 96-244C112-160 108-60 92 40Q0 60-92 40C-108-60-112-160-96-244Z', '#6E7C2E') + P('M-92-250Q-86-272-58-274H58Q86-272 92-250C106-164 102-64 86 32Q0 50-86 32C-102-64-106-164-92-250Z', '#93A247') + P('M-80-240Q-74-260-52-262H10C-20-160-24-60-10 38Q-52 38-80 28C-94-60-96-160-80-240Z', '#A2B154')
            + P('M-176 52h62q10 0 10 10t-10 10h-62q-10 0-10-10t10-10ZM114 52h62q10 0 10 10t-10 10h-62q-10 0-10-10t10-10Z', '#17181A') + P('M-150 146Q-156 96-112 90H112Q156 96 150 146Q146 196 96 200H-96Q-146 196-150 146Z', '#5F6C26') + P('M-150 134Q-156 86-112 80H112Q156 86 150 134Q146 176 96 180H-96Q-146 176-150 134Z', '#9BAA4C') + P('M-128 116Q-128 90-100 88H60Q-60 100-128 116Z', '#B3C166'))

def cream_chair():
    leg = lambda d, f: P(d, f)
    return (leg('M-134 60L-152 330H-122L-98 60Z', '#C58E4A') + leg('M-70 80L-82 372H-46L-26 80Z', '#D9A45E') + leg('M104 40L142 330H172L146 40Z', '#B47C3B') + P('M132-190Q160-196 170-172L176 372H138L118 40Z', '#D9A45E') + P('M132-190L118 40 138 372H150L136 40 146-190Z', '#EBC088')
            + P('M74-262Q80-292 116-286Q152-280 158-250L150-80Q146-56 120-60L88-68Q66-74 66-96Z', '#D8D1C2') + P('M66-258Q72-290 108-284Q142-278 146-248L138-86Q134-62 110-66L80-72Q58-78 58-100Z', '#F0EBDF')
            + P('M-170 22Q-176-24-120-32L92-42Q140-40 142 4Q142 52 92 60L-90 84Q-160 82-170 22Z', '#C9C1B0') + P('M-170 8Q-176-36-120-44L92-54Q140-52 142-8Q142 36 92 44L-90 66Q-160 66-170 8Z', '#F3EEE3'))

def room(watch):
    rnd = random.Random(27); W, H = 1600, 960
    city = ''
    for i in range(34):
        x, w, h = rnd.uniform(-10, 440), rnd.uniform(24, 70), rnd.uniform(40, 230) * (1 if i < 20 else .55); c = '#24436B' if i < 20 else '#183252'
        city += R(f'{x:.0f}', f'{640 - h:.0f}', f'{w:.0f}', f'{h:.0f}', c) + ''.join(R(f'{x + 5 + 9 * a:.0f}', f'{640 - h + 8 + 13 * d:.0f}', 4, 6, '#FFD98A', 0, f'opacity="{rnd.uniform(.5, 1):.2f}"') for a in range(int(w / 10)) for d in range(int(h / 14)) if rnd.random() < .3)
    window = (f'<clipPath id="rw"><rect x="60" y="0" width="380" height="640"/></clipPath><rect x="44" y="0" width="412" height="664" fill="#8E8B92"/><g clip-path="url(#rw)"><rect x="60" width="380" height="640" fill="url(#rn)"/>{C(126, 232, 90, "#FFF3C9", .1)}{C(126, 232, 60, "#FFF3C9", .16)}{C(126, 232, 36, "#FFF6DA")}{C(116, 224, 7, "#E9DDB4")}{C(136, 242, 5, "#E9DDB4")}{city}<rect x="60" width="380" height="122" fill="#C9CBD6"/><rect x="60" y="114" width="380" height="12" fill="#AEB1C0"/></g><path d="M250 126V640" stroke="#8E8B92" stroke-width="9"/><rect x="30" y="654" width="440" height="22" fill="#A9A6AC"/>')
    floor = R(0, 800, W, 160, '#8D8079') + ''.join(L(f'M{x} {y}H{x + l}', '#776A64', 2, .7) for x, y, l in ((0, 832, 1600), (0, 872, 1600), (0, 918, 1600))) + ''.join(L(f'M{x} {a}V{c}', '#776A64', 2, .6) for x, a, c in ((190, 800, 832), (720, 800, 832), (1290, 800, 832), (420, 832, 872), (1010, 832, 872), (100, 872, 918), (830, 872, 918), (1450, 872, 918), (560, 918, 960), (1180, 918, 960)))
    X0, X1 = 800, 1540; ys = (250, 430, 610, 790); pine, dark = '#E8C795', '#C79C62'
    post = lambda x: R(x, 96, 22, 726, pine) + R(x + 16, 96, 6, 726, dark)
    back = ''.join(R(x + 30, 96, 14, 712, '#B98E56') for x in (X0, X1 - 74)) + L(f'M{X0 + 40} 250L{X1 - 40} 430M{X1 - 40} 250L{X0 + 40} 430', '#9A8E86', 2)
    boards = ''.join(P(f'M{X0 - 14} {y}H{X1 + 14}V{y + 17}H{X0 - 14}Z', pine) + R(X0 - 14, y + 17, X1 - X0 + 28, 7, dark) + L(f'M{X0 + 30} {y + 6}q120 4 260 0t300 2', dark, 1.4, .7) for y in ys)
    size = {k: (a, b_) for k, _, a, b_, _ in THINGS}; order = 0; put = ''
    def set_(k, x, y, s, t=0, sink=0):
        nonlocal order; order += 1; b_ = size[k][1]
        return f'<g class="set" style="--n:{order}"><g transform="translate({x} {y - b_ * s + sink:.0f}) rotate({t}) scale({s})"><use href="#th-{k}"/></g></g>'
    for y, row in zip(ys, ((('hippo', 916, .66, 0), ('card', 1090, .62, -3), ('butterfly', 1240, .56, 6), ('soap', 1408, .56, 0)), (('flask', 886, .56, 0), ('dwatch', 975, .55, 0), ('gwatch', 1050, .55, 0), ('photos', 1160, .62, 0), ('lighter', 1262, .6, 0), ('massager', 1386, .57, 0)),
                             (('clothes', 912, .6, 0), ('calc', 1066, .56, -4), ('wallet', 1204, .62, 0), ('pills', 1346, .56, 5), ('vape', 1444, .56, 0)), (('magnets', 1294, .62, 0), ('scarf', 1430, .56, 0)))):
        for k, x, s, t in row: put += set_(k, x, y, s, t)
    bins = ''.join(R(x, 648, 172, 142, '#CFC3AC', 4) + R(x, 648, 172, 20, '#DED4C0', 4) + ''.join(L(f'M{x + 6 + i * 9} 672V786', '#BBAE95', 1.4, .7) for i in range(18)) + R(x + 56, 704, 60, 17, '#EFE7D6', 6) for x in (862, 1048))
    flops_ = f'<g class="set" style="--n:17"><g transform="translate(1180 880) scale(.72 .5)"><use href="#th-flops"/></g></g>'
    light = f'<path d="M60 126H440L760 960H-60Z" fill="#BBD0F2" opacity=".07"/>'
    return (f'<svg class="room" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A new room at night. Everything from the box stands on a pine shelf, the moon is in the window, and two cats on two chairs stare at you.">'
            f'<defs>{lg("rn", (0, "#0F1E44"), (1, "#3D6BA8"), d=chr(120) + "2=" + chr(34) + "0" + chr(34) + " y2=" + chr(34) + "1" + chr(34))}{lg("rl", (0, "#A7A0A6"), (1, "#C6BDB8"))}</defs><g id="rm-all"><rect width="{W}" height="{H}" fill="url(#rl)"/>{window}{floor}{R(0, 786, W, 16, "#D8D2CE")}{light}'
            f'{back}{boards}{bins}{put}{post(X0)}{post(X1 - 22)}<ellipse cx="300" cy="872" rx="190" ry="26" fill="#3F3632" opacity=".35"/><ellipse cx="600" cy="926" rx="200" ry="24" fill="#3F3632" opacity=".35"/>{flops_}'
            f'<g transform="translate(300 510)">{green_chair()}<g transform="translate(6 122)">{loaf()}</g></g><g transform="translate(610 560)">{cream_chair()}<g transform="translate(-46 16)">{tabby()}</g></g></g></svg><svg class="shelf2" viewBox="782 60 780 870" aria-hidden="true"><use href="#rm-all"/></svg>')

def car():
    """Seen from behind on the night road: two cats and the rainbow bags in the back window."""
    bag = ''.join(P(f'M{x} 128L{x + 5} 92H{x + 17}L{x + 13} 128Z', c) for x, c in zip(range(112, 312, 13), ['#E5432D', '#F58A1F', '#F6D13D', '#3E9B57', '#2D74C9', '#7A4BA8'] * 3))
    cat_ = lambda x, f, ear, k: G(f'translate({x} 92) scale({k})', P('M-26-12L-28-42L-8-28Q0-31 8-28L28-42L26-12Q30 14 0 20Q-30 14-26-12Z', f), P('M8-28L28-42L26-12Q30 0 22 8Q18-8 2-14Q-4-24 8-28Z', ear), '<g class="glow">' + C(-10, -7, 4.6, '#D9F08A') + C(10, -7, 4.6, '#D9F08A') + '</g>', c='hd2')
    return ('<svg class="car" viewBox="0 0 420 330" aria-hidden="true"><defs>' + lg('cb', (0, '#5D7486'), (.5, '#34495A'), (1, '#16222C'), d='x2="0" y2="1"') + '<radialGradient id="cr"><stop offset="0" stop-color="#FF4A32" stop-opacity=".75"/><stop offset="1" stop-color="#FF4A32" stop-opacity="0"/></radialGradient></defs><ellipse cx="210" cy="306" rx="196" ry="20" fill="#000" opacity=".6"/>'
            + R(48, 238, 52, 78, '#08090A', 12) + R(320, 238, 52, 78, '#08090A', 12) + P('M96 34Q104 12 134 10H286Q316 12 324 34L362 142Q384 156 384 190V262Q384 282 362 282H58Q36 282 36 262V190Q36 156 58 142Z', 'url(#cb)') + P('M116 40Q122 28 140 28H280Q298 28 304 40L330 130H90Z', '#0B1118') + bag + cat_(166, '#EDEBE6', '#3A3638', 1.12) + cat_(250, '#8A6C4B', '#6B5238', 1.12)
            + P('M116 40Q122 28 140 28H176L128 130H90Z', '#fff').replace('/>', ' opacity=".07"/>') + L('M210 131L286 118', '#05070A', 5) + P('M40 172H98L88 214H40ZM380 172H322L332 214H380Z', '#C81F17') + P('M46 180H86L80 206H46ZM374 180H334L340 206H374Z', '#FF6B4F') + C(68, 193, 78, 'url(#cr)') + C(352, 193, 78, 'url(#cr)') + R(164, 196, 92, 38, '#E9ECEE', 5) + L('M58 142H362', '#7D93A3', 2, .7) + R(42, 248, 336, 22, '#101820', 8) + L('M112 14H308', '#8FA5B4', 2.4, .6) + '</svg>')
