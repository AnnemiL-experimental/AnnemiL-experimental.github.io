#!/usr/bin/env python3
"""The wall of Marginalia: one issue per month (the older ones still per season), drawn from what was written in it.
Run by _writing/build.py. Styles, script and pictures are in assets/issues/."""
import datetime as dt, hashlib, html, math, random, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
ART = ROOT / 'assets' / 'issues'
DRAFTS = '--drafts' in sys.argv  # the same pages, with the drafts in them, under _preview/
OUT = ROOT / ('_preview' if DRAFTS else 'marginalia')
WROTE = set()
sys.path.insert(0, str(ROOT / '_writing'))
import build as b
sys.path.insert(0, str(HERE))
from joined import JOINED
from decor import DECOR, SCENES, decor, used

FONT = 'https://fonts.googleapis.com/css2?'
SEASON = {1: 'Winter', 2: 'Winter', 3: 'Spring', 4: 'Spring', 5: 'Spring', 6: 'Summer', 7: 'Summer', 8: 'Summer', 9: 'Autumn', 10: 'Autumn', 11: 'Autumn', 12: 'Winter'}

old = [p for f in sorted((b.HERE / 'old').glob('*.md')) for p in b.read_old(f, False)]
if DRAFTS: old += [p for f in sorted((b.HERE / 'drafts' / 'old').glob('*.md')) for p in b.read_old(f, True)]
old.sort(key=lambda p: (p.date, p.clock))
ids = {}
for p in old:
    stem = f'{p.date:%m%d}' + (f'-{p.clock.replace(":", "")}' if p.clock else '')
    n = ids[(p.date.year, stem)] = ids.get((p.date.year, stem), 0) + 1
    p.id = f't{stem}' + (f'-{n}' if n > 1 else '')

essays = [b.Post(f) for f in sorted(b.HERE.glob('*.md')) if f.name != 'README.md']
if DRAFTS: essays += [b.Post(f, True) for f in sorted((b.HERE / 'drafts').glob('*.md'))]
undated = [p for p in essays if p.when]
for p in essays:
    p.clock, p.id = '', p.slug
everything = sorted(old + [p for p in essays if not p.when], key=lambda p: (p.date, p.clock or '00'))

LONG = 'January February March April May June July August September October November December'.split()

def within(p, year, name):
    """An issue holds a season (Winter begins with the December before it), one month ('June'), or a run of short ones ('April–May')."""
    if name in SEASON.values(): return SEASON[p.date.month] == name and p.date.year + (p.date.month == 12) == year
    run = [LONG.index(m) + 1 for m in name.split('–')]
    if year == 2021 and p.date.year == 2020 and getattr(p, 'source', '') == 'Weibo': return False  # December 2020 on Weibo is not behind the doors
    if run[0] > run[-1]: return (p.date.year, p.date.month) in ((year - 1, run[0]), (year, run[-1]))
    return p.date.year == year and run[0] <= p.date.month <= run[-1]

def season(year, name):
    return [p for p in everything if within(p, year, name)]

def marked(p):
    """The post's words, with a landing place for links to the posts put together with it."""
    html = p.html.replace('data-lightbox="post"', f'data-lightbox="{p.id}"')
    marks = ''.join(f'<span id="t{x[5:]}" style="position:absolute"></span>' for x in JOINED.get(f'{p.date.year}-{p.id[1:]}', []))
    if marks: html = re.sub(r'<p\b[^>]*>', lambda m: m[0] + marks, html, count=1) if '<p' in html else marks + html
    return html

def said(p):
    return marked(p) + decor(p)

def when(p):
    if not p.clock:
        t = f'<h2 class="ttl" lang="{p.lang}">{b.esc(p.title)}</h2>' if p.title else ''
        return t + f'<a class="when" href="/marginalia/{p.slug}/"><time datetime="{p.date}">{p.date.day} {b.MONTHS[p.date.month-1].title()}</time></a>'
    return f'<a class="when" href="#{p.id}"><time datetime="{p.date}T{p.clock}">{p.date.day} {b.MONTHS[p.date.month-1].title()} {p.clock}</time></a>' + (f'<span class="place">{b.esc(p.place)}</span>' if p.place else '')

# ─── drawings ───
LEAF = 'M0-104 L10-80 24-86 19-58 17-40 Q18-34 24-39 L38-54 43-74 54-66 88-70 78-50 92-38 66-24 46-14 Q41-9 48-8 L64-4 82 6 62 14 48 28 26 20 Q8 18 3 26 L5 60 Q8 82 18 100 L12 103 Q1 84 -1 60 L-3 26 Q-8 18 -26 20 L-48 28 -62 14 -82 6 -64-4 -48-8 Q-41-9 -46-14 L-66-24 -92-38 -78-50 -88-70 -54-66 -43-74 -38-54 -24-39 Q-18-34 -17-40 L-19-58 -24-86 -10-80Z'
VEIN = 'M0 24V-84M0 22L62-52M0 22L-62-52M0 23L56 6M0 23L-56 6'
LEAVES = [('#B4301F', '#741A12'), ('#D56A27', '#8E3D12'), ('#E2A03A', '#A4641A'), ('#EBCB92', '#B58A4E'), ('#6A1F2B', '#3D0F18')]

def leaf(x, y, s, r, c):
    f, v = LEAVES[c]
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({s:.2f})"><path d="{LEAF}" fill="{f}"/><path d="{VEIN}" stroke="{v}" stroke-width="2.4" fill="none"/></g>'

def pile(w, h, n, seed, small=.42, big=.8, rise=.42):
    r = random.Random(seed)
    got = sorted(((r.uniform(0, w), h - abs(r.gauss(0, h * rise)), r.uniform(small, big), r.uniform(0, 360), r.choice([0, 0, 1, 1, 1, 2, 2, 3, 3, 4])) for _ in range(n)), key=lambda t: t[1])
    return ''.join(leaf(*g) for g in got)

def watch(cls='', label='A wristwatch with a green leather strap, still running'):
    """Drawn from their photo (2025-10-29_2220.jpg). Hands are turned by issue.js."""
    marks = ''.join(f'<path d="M0-43V-34" transform="rotate({i*30})"/>' for i in range(12) if i % 6)
    xii = '<path d="M-5.2-43.5L-1.4-32.5M-1.4-43.5L-5.2-32.5M1.4-43.5V-32.5M4.6-43.5V-32.5"/>'
    vi = '<path d="M-4.6 32.5L-2.4 43.5L-.2 32.5M3.4 32.5V43.5"/>'
    top = 'M-23.5-50L-17.5-208Q-17-214-12-214H12Q17-214 17.5-208L23.5-50Z'  # a long, narrow strap, made for a slim wrist
    low = 'M-23.5 50L-16.5 272Q-15 288 0 297Q15 288 16.5 272L23.5 50Z'
    lug = ''.join(f'<path d="M{x*21}-47L{x*23}-66Q{x*26}-69 {x*29}-66L{x*33}-40ZM{x*21} 47L{x*23} 66Q{x*26} 69 {x*29} 66L{x*33} 40Z"/>' for x in (-1, 1))
    return (f'<svg class="watch {cls}" viewBox="-62 -236 124 540" role="img" aria-label="{label}"><defs>'
            '<linearGradient id="w-hide"><stop offset="0" stop-color="#4C5E2B"/><stop offset=".2" stop-color="#6F8443"/><stop offset=".45" stop-color="#8A9E5C"/><stop offset=".8" stop-color="#6A7F3F"/><stop offset="1" stop-color="#475828"/></linearGradient>'
            '<linearGradient id="w-steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1F2F0"/><stop offset=".45" stop-color="#AEB2B0"/><stop offset=".75" stop-color="#5E6462"/><stop offset="1" stop-color="#C9CCCA"/></linearGradient>'
            '<linearGradient id="w-face" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFCBB0"/><stop offset=".32" stop-color="#DDD9C0"/><stop offset=".5" stop-color="#F0EDDA"/><stop offset=".68" stop-color="#D8D4BA"/><stop offset="1" stop-color="#C6C2A5"/></linearGradient></defs>'
            f'<path d="{top}{low}" fill="url(#w-hide)" stroke="#3B4A20" stroke-width="1"/>'
            '<path d="M-19-60L-13.4-204M19-60L13.4-204M-19 60L-12.6 270Q-11 283 0 290Q11 283 12.6 270L19 60" fill="none" stroke="#2F3C19" stroke-width="1.4" stroke-dasharray="3.6 2.2"/>'
            '<g fill="#2F3C19">' + ''.join(f'<ellipse cy="{y}" rx="1.7" ry="2.1"/>' for y in (176, 191, 206, 221, 236, 251, 266)) + '</g>'
            '<rect x="-20.500" y="-190" width="41" height="8" rx="2" fill="#6F8443" stroke="#3B4A20"/>'
            '<rect x="-20.500" y="-226" width="41" height="17" rx="3.5" fill="none" stroke="#A3A8A6" stroke-width="3.4"/><path d="M0-211V-227" stroke="#7D8482" stroke-width="2.6" stroke-linecap="round"/>'
            f'<g fill="url(#w-steel)" stroke="#5E6462" stroke-width=".8">{lug}<rect x="52" y="-5.5" width="8" height="11" rx="1.8"/></g><path d="M54-3H60M54 0H60M54 3H60" stroke="#5E6462" stroke-width=".8"/>'
            '<circle r="53" fill="url(#w-steel)" stroke="#5E6462" stroke-width=".8"/><circle r="48.5" fill="url(#w-face)" stroke="#7D8482" stroke-width="1.2"/>'
            f'<g fill="none" stroke="#22241C" stroke-width="1.5">{marks}{xii}{vi}</g>'
            '<g fill="#22241C" text-anchor="middle" font-family="Bricolage Grotesque, Arial, sans-serif" aria-hidden="true"><text y="-17" font-size="6.6" font-weight="700" textLength="17" lengthAdjust="spacingAndGlyphs">CASIO</text><text y="23" font-size="3.5" textLength="22" lengthAdjust="spacingAndGlyphs">WATER RESIST</text></g>'
            '<g class="h"><path d="M-1.6 0L-1.5-20L0-23.5L1.5-20L1.6 0Z" fill="#4A4B42"/></g>'
            '<g class="m"><path d="M-1.3 0L-1-31L0-34.5L1-31L1.3 0Z" fill="#4A4B42"/></g>'
            '<g class="s"><path d="M0 9V-34" stroke="#5B5C50" stroke-width=".8"/><path d="M0 9V3" stroke="#5B5C50" stroke-width="1.8"/></g><circle r="2.9" fill="#77786A" stroke="#4A4B42" stroke-width=".7"/></svg>')

def dial(clock):
    h, m = map(int, clock.split(':'))
    return (f'<svg class="dial" viewBox="-24 -24 48 48" aria-hidden="true"><circle r="22"/><path d="M0-19V-22M19 0H22M0 19V22M-19 0H-22"/>'
            f'<path class="dh" d="M0 0V-10" transform="rotate({h%12*30+m/2})"/><path class="dm" d="M0 0V-16" transform="rotate({m*6})"/></svg>')

def chains():
    """Two thin necklaces, knotted together."""
    out = []
    for k, (a, c, ph, col) in enumerate([(3, 5, .4, '#8C8F8A'), (4, 3, 1.9, '#B39A52')]):
        pts = []
        for i in range(400):
            t = i / 399 * math.tau
            pts.append((62 * math.sin(a * t + ph) + 26 * math.sin(7 * t) * math.cos(t + k), 40 * math.sin(c * t) + 16 * math.cos(6 * t + ph)))
        out.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}Z" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="2.6 1.3"/>')
    return ''.join(out)

def bag(title):
    things = (f'<g transform="translate(376 336) rotate(-10) scale(1.12)">{chains()}</g>'
              '<g fill="none" stroke="#9EA4A3" stroke-width="5"><ellipse cx="392" cy="196" rx="64" ry="50" transform="rotate(14 392 196)"/></g>'
              '<g fill="none" stroke="#B39A52" stroke-width="3.4"><circle cx="296" cy="212" r="15"/></g><path d="M290 196l6-8 7 8-6 6z" fill="#DCE6EA" stroke="#7D878B"/>'
              '<g stroke="#7D878B" fill="none" stroke-width="1.8"><path d="M452 420q10-15 14 2"/><path d="M480 384q10-15 14 2"/></g><circle cx="466" cy="430" r="6" fill="#2B57D9"/><circle cx="494" cy="394" r="6" fill="#2B57D9"/>'
              '<path d="M262 408a10 10 0 1 0 4-5" fill="none" stroke="#7D878B" stroke-width="2.4"/><circle cx="262" cy="407" r="2.6" fill="#7D878B"/>')
    return ('<div class="bag"><svg class="bag-things" viewBox="0 0 560 620" aria-hidden="true">'
            '<defs><linearGradient id="film" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".35" stop-color="#fff" stop-opacity=".06"/><stop offset=".6" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient></defs>'
            '<path d="M22 34L538 20 546 596 16 606Z" fill="#EEF2F1" stroke="#98A4A6" stroke-width="1.6"/>' + things + '</svg>' + watch('bag-watch') +
            '<svg class="bag-film" viewBox="0 0 560 620" aria-hidden="true">'
            '<path d="M58 96L496 82 508 566 50 574Z" fill="url(#film)" stroke="#A9B4B6" stroke-width="1.4"/>'
            '<path d="M22 34L538 20 546 596 16 606Z" fill="url(#film)"/>'
            '<path d="M21 52L538 38M21 60L538 46" stroke="#2F6FB5" stroke-width="2.4" opacity=".75"/>'
            '<path d="M60 116L495 102M60 122L495 108" stroke="#2F6FB5" stroke-width="1.6" opacity=".5"/>'
            '<g fill="none" stroke="#fff" stroke-linecap="round" opacity=".9"><path d="M66 150Q120 260 82 380" stroke-width="7"/><path d="M470 150Q440 230 486 330" stroke-width="4"/><path d="M96 560Q200 520 330 556" stroke-width="3"/><path d="M500 420Q470 480 505 540" stroke-width="5"/></g></svg>'
            f'<h1 class="tag"><small>2023.4.7</small>{title}</h1></div>')

# flowers for the bed sheet: a tile that repeats
def bloom(x, y, s, r, kind, cols):
    g = []
    if kind == 'peony':
        for ring, (n, rad, w) in enumerate([(9, 30, 19), (8, 21, 16), (6, 12, 12)]):
            for i in range(n):
                g.append(f'<ellipse cx="0" cy="-{rad}" rx="{w}" ry="{w*1.12:.0f}" fill="{cols[ring]}" transform="rotate({i*360/n+ring*17:.0f})" stroke="{cols[3]}" stroke-width="1.4"/>')
        g.append(f'<circle r="8" fill="{cols[4]}"/>')
    elif kind == 'daisy':
        g += [f'<path d="M0 0C-10-14-9-34 0-38C9-34 10-14 0 0" fill="{cols[0]}" transform="rotate({i*30})" stroke="{cols[3]}" stroke-width="1"/>' for i in range(12)]
        g.append(f'<circle r="11" fill="{cols[4]}"/><circle r="6" fill="{cols[2]}"/>')
    else:
        g += [f'<path d="M0 0C-20-8-20-32-6-34L0-28 6-34C20-32 20-8 0 0" fill="{cols[0]}" transform="rotate({i*72})"/>' for i in range(5)]
        g.append(f'<circle r="7" fill="{cols[4]}"/>')
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{"".join(g)}</g>'

def sheet_svg():
    RED = ['#D81E3A', '#EF4458', '#FF7B83', '#A30F28', '#FFD23F']; ORG = ['#F47A1F', '#FF9A3D', '#FFC067', '#C4530B', '#7A2A08']
    BLU = ['#2F5BD8', '#4F7BF0', '#1E3FA6', '#1E3FA6', '#FFD23F']; YEL = ['#FFC91F', '#FFDD5E', '#E88A00', '#DB9A00', '#A8480C']
    VIO = ['#8A3FC0', '#A964D8', '#C893EB', '#612590', '#FFD23F']; MAG = ['#E0288E', '#F25AAE', '#FF97CB', '#A8125F', '#FFE27A']
    T = 420
    flowers = [(96, 92, 1.25, 0, 'peony', RED), (306, 74, .95, 20, 'daisy', YEL), (212, 214, 1.05, 40, 'peony', MAG), (58, 292, 1, 10, 'daisy', BLU), (358, 262, 1.1, 15, 'peony', ORG),
               (196, 372, .95, 0, 'daisy', VIO), (330, 398, .7, 30, 'small', RED), (196, 40, .62, 12, 'small', BLU), (396, 160, .6, 50, 'small', VIO), (118, 196, .55, 5, 'small', YEL), (14, 190, .6, 30, 'small', ORG), (268, 306, .5, 60, 'small', BLU), (106, 392, .66, 8, 'small', MAG)]
    leaves = [(150, 140, 30), (40, 150, 200), (250, 130, 80), (160, 270, 150), (280, 240, 310), (410, 330, 60), (100, 330, 20), (250, 390, 110), (290, 340, 200), (20, 240, 330), (360, 130, 10), (150, 20, 290), (400, 30, 40), (30, 30, 120)]
    g = []
    for dx in (-T, 0, T):
        for dy in (-T, 0, T):
            for x, y, r in leaves:
                if -60 < x + dx < T + 60 and -60 < y + dy < T + 60:
                    g.append(f'<g transform="translate({x+dx} {y+dy}) rotate({r})"><path d="M0 0C14-16 16-40 0-58C-16-40-14-16 0 0" fill="#1F9A5B"/><path d="M0 0V-50" stroke="#0E6B3B" stroke-width="2"/></g>')
    for dx in (-T, 0, T):
        for dy in (-T, 0, T):
            for f in flowers:
                if -75 < f[0] + dx < T + 75 and -75 < f[1] + dy < T + 75:
                    g.append(bloom(f[0] + dx, f[1] + dy, *f[2:]))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{T}" height="{T}" viewBox="0 0 {T} {T}"><rect width="{T}" height="{T}" fill="#FFB3C6"/>{"".join(g)}</svg>'

# ─── the issues ───
ISSUES = [  # year, season, slug, theme, ground, ink, accent
    (2021, 'December–January', '2021-01', '永远不会对我上锁', '#1F4A4A', '#F6E7C8', '#E0A93B'), (2021, 'February', '2021-02', '一篮茶叶', '#A9BAC0', '#16262C', '#4F7A3A'), (2021, 'March', '2021-03', '想坐k3去紅場餵鴿子', '#A8231C', '#FFF3E2', '#EFC24A'), (2021, 'April–May', '2021-04', '见信如晤', '#F3EFE3', '#1D3A78', '#D8372B'),
    (2021, 'July', '2021-07', '濕潤的彩虹', '#64A6DD', '#FFFFFF', '#D9202E'), (2021, 'August', '2021-08', '開始築巢', '#E6D6B4', '#1E3A34', '#24508F'), (2021, 'September', '2021-09', '一簇野火', '#2F2119', '#FFB861', '#6E9650'), (2021, 'October', '2021-10', 'safe or study', '#86CDB0', '#17302B', '#F3E1DE'), (2021, 'November', '2021-11', '世纪末烟火', '#12233F', '#FFE3A6', '#C98645'),
    (2021, 'December', '2021-12', '非常精彩的一年', '#EADFE0', '#5B2438', '#1F6FD6'), (2022, 'January–February', '2022-01', '重新拼湊', '#1C3F8F', '#F8F7F0', '#C8372D'), (2022, 'March–April', '2022-03', '国际小狗日', '#BFE0EE', '#5A3217', '#E5432D'),
    (2022, 'May', '2022-05', '凌晨四点', '#14234A', '#FF8A6E', '#F4B93E'), (2022, 'June–July', '2022-06', '静谧城堡', '#C3D3CC', '#23343A', '#C4492F'), (2022, 'August', '2022-08', '红橙蓝白', '#F2542D', '#FFFFFF', '#1D5FD1'), (2022, 'September–October', '2022-09', '还是农村好', '#14204A', '#FBF3DF', '#7A2F25'), (2022, 'November', '2022-11', '做梦梦见', '#3B3A39', '#F1ECDF', '#1D3BD0'),
    (2022, 'December', '2022-12', '黑色小熊印花睡衣', '#1A191F', '#F1E9D8', '#B77F4F'),
    (2023, 'January', '2023-01', '北方一片苍茫', '#E6ECEE', '#3B4A50', '#8FAE6B'), (2023, 'February', '2023-02', '只會說我想你了', '#CF3B2E', '#FBF1DF', '#2F7F79'), (2023, 'March–April', '2023-04', '表还在走', '#CFD8D9', '#1C2327', '#1F3FD0'), (2023, 'May', '2023-05', '在那个世界里', '#191D4A', '#FFF3D6', '#FFC95E'),
    (2023, 'June', '2023-06', '像我的人生', '#CFE6B2', '#4E3A66', '#E8921A'), (2023, 'July–August', '2023-07', '画杯子', '#E9C46A', '#3A2413', '#1B3C8C'), (2023, 'September', '2023-09', '屋主精神状态', '#E3CFA4', '#8E2F1C', '#2F5E6B'), (2023, 'October–November', '2023-10', '挂机的海鸥', '#8E9AA3', '#FFFFFF', '#F6C945'),
    (2023, 'December', '2023-12', '以后还长', '#2C2A30', '#F7F3E8', '#FFC98A'), (2024, 'January', '2024-01', '第一日', '#14161A', '#F4CF2E', '#2F55E0'), (2024, 'February', '2024-02', '一亩三分苦', '#DCE3B4', '#2C4A22', '#D8322A'), (2024, 'March', '2024-03', '掌管揉面的神', '#B92D1C', '#FFF3DF', '#F7C548'), (2024, 'April', '2024-04', '又开回来了', '#1F6E73', '#FFF9EC', '#E9B44C'), (2024, 'May', '2024-05', '长达三天的暑假', '#9A1D30', '#F9DD96', '#E7BC5A'),
    (2024, 'June', '2024-06', '美国秦岭', '#0E6B45', '#FFFFFF', '#FFD23F'), (2024, 'July', '2024-07', '学狗刨', '#2F93AD', '#FFF9EC', '#F0B93A'), (2024, 'August', '2024-08', '山顶就山顶吧', '#96193A', '#FFF4E0', '#6FAEE0'),
    (2024, 'September', '2024-09', '有点冒犯了', '#21443A', '#E6C878', '#C9573E'), (2024, 'October', '2024-10', '高速上那头野猪', '#141A2A', '#FFF3D6', '#E08A2B'), (2024, 'November', '2024-11', '阿贝贝', '#FFB3C6', '#D81E3A', '#1F9A5B'),
    (2024, 'December', '2024-12', '忘记在了烘干机里', '#D9D5CB', '#26282B', '#B5423A'), (2025, 'January', '2025-01', '神祇或者邪教头子', '#8E1626', '#F7EAD3', '#170D1B'), (2025, 'February', '2025-02', '睡莲', '#7E93B8', '#FBE9EE', '#4E7F68'), (2025, 'March', '2025-03', '难怪天空要叫天空', '#DE9E99', '#FFFFFF', '#5E9AD0'), (2025, 'April', '2025-04', '忘记了怎么走', '#F5F7F2', '#3A4148', '#E88A9A'), (2025, 'May', '2025-05', '捕鱼大师', '#1C6B7C', '#FFFFFF', '#D6338A'),
    (2025, 'June', '2025-06', '被一伙武装分子包围了', '#7FA357', '#17191B', '#A8683C'), (2025, 'July', '2025-07', '风声小了很多', '#CDBE9F', '#2F4C8F', '#6E2F33'), (2025, 'August', '2025-08', '请叫我波音杀手', '#16191B', '#FFD23B', '#F0A32B'), (2025, 'September', '2025-09', '松鼠不会恐高吗', '#5B7030', '#FFF6DC', '#B5762E'), (2025, 'October', '2025-10', '同一个月亮', '#1C2756', '#F3EBD6', '#D56A27'), (2025, 'November', '2025-11', '拖了大半年没修窗户', '#C3CDD2', '#1B2430', '#54729A'),
    (2025, 'December', '2025-12', '所有工作人员正常下班', '#A63C2B', '#F7F1E1', '#2F5158'),
    (2026, 'January', '2026-01', '始终涓涓', '#EEF1EF', '#0C3F59', '#2B8496'), (2026, 'February', '2026-02', '手拉线锯是生活', '#8C4A32', '#F6E3B4', '#D9B45E'), (2026, 'March', '2026-03', '抢救回来了一点点', '#24211E', '#F3EEE4', '#2BE36B'),
    (2026, 'April', '2026-04', '差不多该结束了', '#DDD5C2', '#17191B', '#F0D21E'), (2026, 'May', '2026-05', '连续相', '#F6B9A6', '#23304E', '#1FA568'),
    (2026, 'June', '2026-06', '伸手就能抓到', '#122650', '#FFE9A8', '#E9762B'), (2026, 'July', '2026-07', '人类周边', '#C2925C', '#2A190C', '#1F5F8B'),
    (2026, 'August', '2026-08', '适合睡公园', '#A9CC74', '#1D3A1B', '#F7D51D'), (2026, 'September', '2026-09', '把它拧好', '#C6CDCA', '#1C2B4A', '#F08A1D'),
    (2026, 'October', '2026-10', '宇宙诞生时的余晖', '#0B0910', '#FFB04A', '#DC4B1B'), (2026, 'November', '2026-11', '后现代玻璃花窗', '#0A0B14', '#F4F6FF', '#2B5BE0'),
    (2026, 'December', '2026-12', '想跟着大象迁徙', '#CBD1DB', '#1D232D', '#C22A20'),
]
DRAWN = [i for i in ISSUES if i[2]]
SPLIT = {'2021-winter': ('2021-02', {12: '2021-01', 1: '2021-01', 2: '2021-02'}), '2021-spring': ('2021-04', {3: '2021-03', 4: '2021-04', 5: '2021-04'}), '2021-summer': ('2021-08', {6: '2021-07', 7: '2021-07', 8: '2021-08'}), '2021-autumn': ('2021-11', {9: '2021-09', 10: '2021-10', 11: '2021-11'}), '2022-winter': ('2021-12', {12: '2021-12', 1: '2022-01', 2: '2022-01'}), '2022-spring': ('2022-03', {3: '2022-03', 4: '2022-03', 5: '2022-05'}), '2022-summer': ('2022-08', {6: '2022-06', 7: '2022-06', 8: '2022-08'}), '2022-autumn': ('2022-11', {9: '2022-09', 10: '2022-09', 11: '2022-11'}), '2023-winter': ('2023-01', {12: '2022-12', 1: '2023-01', 2: '2023-02'}), '2023-spring': ('2023-04', {3: '2023-04', 4: '2023-04', 5: '2023-05'}), '2023-summer': ('2023-07', {6: '2023-06', 7: '2023-07', 8: '2023-07'}), '2023-autumn': ('2023-10', {9: '2023-09', 10: '2023-10', 11: '2023-10'}), '2024-winter': ('2024-01', {12: '2023-12', 1: '2024-01', 2: '2024-02'}), '2024-spring': ('2024-03', {3: '2024-03', 4: '2024-04', 5: '2024-05'}), '2024-summer': ('2024-06', {6: '2024-06', 7: '2024-07', 8: '2024-08'}), '2024-autumn': ('2024-11', {9: '2024-09', 10: '2024-10', 11: '2024-11'}), '2025-winter': ('2025-02', {12: '2024-12', 1: '2025-01', 2: '2025-02'}), '2025-spring': ('2025-04', {3: '2025-03', 4: '2025-04', 5: '2025-05'}), '2025-summer': ('2025-07', {6: '2025-06', 7: '2025-07', 8: '2025-08'}), '2025-autumn': ('2025-10', {9: '2025-09', 10: '2025-10', 11: '2025-11'}), '2026-winter': ('2026-01', {12: '2025-12', 1: '2026-01', 2: '2026-02'}), '2026-spring': ('2026-03', {3: '2026-03', 4: '2026-04', 5: '2026-05'}), '2026-summer': ('2026-07', {6: '2026-06', 7: '2026-07', 8: '2026-08'})}  # seasons taken apart into months: where the old address leads

WENKAI = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-webfont@1.7.0/lxgwwenkai-regular.css">\n'

def v(name):
    return f'/assets/issues/{name}?v={hashlib.sha256((ART / name).read_bytes()).hexdigest()[:8]}'

SKY = f'<link rel="stylesheet" href="{v("sky.css")}">'

CJK = re.compile(r'[\u2e80-\u9fff\uff00-\uffef]')
def latin(body):
    """Chinese fonts draw ’ “ ” … as wide as a character. In English they are set in a Latin face; the words do not change."""
    out, skip = [], None
    for bit in re.split(r'(<[^>]+>)', body):
        if bit.startswith('<'):
            m = re.match(r'<(/?)(script|style|svg|textarea|title|option|canvas)\b', bit)
            if m and not skip and not m[1] and not bit.endswith('/>'): skip = m[2]
            elif m and m[1] and m[2] == skip: skip = None
        elif not skip and bit:
            if re.search('[A-Za-z]', bit) and not CJK.search(bit): bit = re.sub('[‘’“”…]+', lambda m: f'<span class="lm">{m[0]}</span>', bit)
            else: bit = re.sub(r'(?<=[A-Za-z0-9])[‘’](?=[A-Za-z])', lambda m: f'<span class="lm">{m[0]}</span>', bit)
        out.append(bit)
    return ''.join(out)

def page(slug, title, body, fonts, cls, css=None, about=None, lang='en', kind='website', image='/assets/og.png'):
    path = '' if slug == 'index' else f'{slug}/'
    url = f'{b.SITE}/marginalia/{path}'
    title = title if slug == 'index' else f'{title} — Annemi Li'
    about = b.esc(about) if about else 'Annemi Li — Marginalia, one issue at a time.' if slug == 'index' else 'Annemi Li — Marginalia, every piece by day and by hour.' if slug == 'all' else f'Annemi Li — Marginalia, {next((f"{i[1]} {i[0]}" for i in DRAWN if i[2] == slug), slug)}.'
    for f in ('dog.svg', 'tail.svg', 'moon.jpg'):
        body = body.replace(f'src="{f}"', f'src="{v(f)}"')
    body = latin(body); sheet = (ART / f'{css or slug}.css').read_text(); m = re.search(r'body\s*\{[^}]*font[^}]*\}', sheet); face = 'Helvetica, Arial, sans-serif' if m and 'sans-serif' in m[0] else 'Georgia, "Times New Roman", serif'
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- Written by _writing/issues/make.py: edit that, not this file. -->
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Annemi Li — Marginalia" href="/marginalia/feed.xml">
<meta property="og:type" content="{kind}"><meta property="og:title" content="{title}"><meta property="og:description" content="{about}"><meta property="og:url" content="{url}"><meta property="og:image" content="{image if image.startswith("http") else b.SITE + image}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT}{fonts}&display=swap">
{WENKAI if cls == "i-bed" else ""}<link rel="stylesheet" href="{v("base.css")}">{SKY if (css or slug) in ("index", "all", "read") else ""}<link rel="stylesheet" href="{v((css or slug) + ".css")}"><style>.lm {{ font-family: {face}; }}</style>
</head>
<body class="{cls}">
{body}
<script src="{v("issue.js")}"></script>{f'<script src="{v("wall.js")}"></script>' if (css or slug) in ("index", "all", "read") else ""}
</body>
</html>
'''
    if DRAFTS: html = html.replace('"/marginalia/', '"/_preview/').replace('url=/marginalia/', 'url=/_preview/')
    WROTE.add(slug)
    f = OUT / path / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding='utf-8')

def bar(year, name):
    return f'<header class="bar"><a class="mast" href="/marginalia/">Marginalia</a><span>{name} {year}</span></header>'

def turn(slug):
    i = [d[2] for d in DRAWN].index(slug)
    out = ''
    for j, word in ((i - 1, 'Before'), (i + 1, 'After')):
        if 0 <= j < len(DRAWN):
            d = DRAWN[j]
            out += f'<a class="{word.lower()}" href="/marginalia/{d[2]}/"><span>{d[1]} {d[0]}</span><b lang="zh">{d[3]}</b></a>'
    return f'<nav class="turn" aria-label="Other issues">{out}<a class="all" href="/marginalia/">All issues</a></nav>'

def months(items):
    out, seen = [], None
    for p in items:
        if p.date.month != seen:
            seen = p.date.month
            out.append(('month', seen))
        out.append(('post', p))
    return out

# March and April 2023
items = season(2023, 'March–April'); rows = []; last = None
for p in items:
    gap = (p.date - last).days if last else 0
    if gap > 1:
        rows.append(f'<div class="gap" style="--d:{min(gap, 14)}"><span>{gap} days</span></div>')
    last = p.date
    rows.append(f'<article class="post k-{p.kind}" id="{p.id}">{dial(p.clock)}<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2023-04', '表还在走 — Marginalia', bar(2023, 'March–April') + f'''
<div class="corner" aria-hidden="true">{watch('mini')}</div>
<main>
<section class="hero">{bag('表还在走')}
<blockquote class="epi" lang="zh-Hant"><p>多奇怪，<br>人不走了，<br>錶還在走。</p><a href="#t0407-1319">7 Apr 2023</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2023-04')}
</main>''', 'family=Ma+Shan+Zheng&family=Noto+Sans+SC:wght@300;400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-watch')

# 2025 autumn: the page browns from butter to coffee as the season goes on
def mix(a, c, t):
    return '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(c[i:i+2],16)*t):02X}' for i in (1, 3, 5))
def roast(t):
    if t < .674:
        stops = [(0, '#F5E7CB'), (.3, '#EBC78E'), (.674, '#D2914C')]
    else:
        stops = [(.674, '#74401F'), (1, '#2E190F')]
    for (a, x), (c, y) in zip(stops, stops[1:]):
        if t <= c:
            return mix(x, y, (t - a) / (c - a))
    return stops[-1][1]
import oct25 as octo
assert '万事求缺' in next(p for p in everything if p.date == dt.date(2025, 10, 26) and p.id == 't1026-2010').html  # issue.js: from here on a part of the moon is missing
items = season(2025, 'October'); MOON = re.search(r'<p class="gap">让我们再次陈述.*?</p>', next(p for p in items if p.id == 't1006-0136').html, re.S)[0].replace(' class="gap"', ''); rows = []; r = random.Random(11)
for p in items:
    t = (p.date - dt.date(2025, 10, 1)).days / 31
    dark = ' dark' if t >= .674 else ''
    moon = ' moonlit' if re.search(r'月亮|满月|moon', re.sub(r'gallery/\S+', '', p.html), re.I) else ''
    rows.append(f'<article class="post k-{p.kind}{dark}{moon}" id="{p.id}" style="--bg:{roast(t)}"><div class="said" lang="{p.lang}">{said(p)}</div><p class="meta">{when(p)}</p></article>')
page('2025-10', '同一个月亮 — Marginalia', bar(2025, 'October') + f'''
<div class="sky" aria-hidden="true">{octo.sky()}</div>
<main>
<section class="hero"><div aria-hidden="true"><div class="go10 away">{octo.far() * 2}</div><div class="go10 near">{octo.strip() * 2}</div><div class="shine10"><div class="go10 near">{octo.glint() * 2}</div></div></div><h1 lang="zh"><span>同一个</span><span>月亮</span></h1></section>
<blockquote class="epi" lang="zh">{MOON}<a href="#t1006-0136">6 Oct 2025</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<section class="ground"><a class="slow" href="#t1030-0436" lang="zh">{watch('mini', 'The same watch, more than an hour slow')}<span>戴睿的表还在走<br>虽然已经走慢了一个多小时了<br>但是还在走</span></a>
<svg viewBox="0 0 1600 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{pile(1600, 300, 190, 5)}</svg></section>
{turn('2025-10')}
</main>''', 'family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-moon')

# 2024 autumn: their words on the half with the sheet, everyone else's on the bare half
(ART / 'sheet.svg').write_text(sheet_svg(), encoding='utf-8')
items = season(2024, 'November'); rows = []
for p in items:
    whole = said(p).rstrip()
    m = re.search(r'(?:\n?<p(?: class="gap")?>(?:朋友|我|我妈|肖肖)[^<：]{0,6}：(?:(?!</p>).)*</p>)+\s*$', whole, re.S)
    mine, talk = (whole[:m.start()], m[0]) if m and m.start() > 0 else (whole, '')
    assert (mine + talk) == whole
    rows.append(f'<article class="post k-{p.kind}" id="{p.id}"><div class="mine"><div class="said" lang="{p.lang}">{mine}</div><p class="meta">{when(p)}</p></div>' + (f'<div class="talk said" lang="zh">{talk}</div>' if talk else '') + '</article>')
page('2024-11', '阿贝贝 — Marginalia', '<div class="bed" aria-hidden="true"><div class="sheet"></div></div>' + bar(2024, 'November') + f'''
<main>
<section class="hero"><h1 lang="zh"><span>阿</span><span>贝</span><span>贝</span></h1>
<blockquote class="epi" lang="zh"><p>原来阿贝贝是这个意思。</p><a href="#t1121-0138">21 Nov 2024</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-11')}
</main>''', 'family=ZCOOL+KuaiLe&family=Bricolage+Grotesque:wght@400;600;800', 'i-bed')

# ─── 2021 winter: a basket of tea nobody signed for ───
def tea(x, y, rnd, s=1):
    a, k = rnd.uniform(0, 360), rnd.uniform(.75, 1.3) * s
    c = rnd.choice(['#2F4A2A', '#3F6135', '#56773C', '#24371F', '#6E8A45', '#4B4A26'])
    return f'<path d="M-13 3Q-7-7 1-2T13-4" transform="translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({k:.2f})" fill="none" stroke="{c}" stroke-width="{rnd.uniform(3, 5.4):.1f}" stroke-linecap="round"/>'

def basket():
    rnd = random.Random(4)
    weave = ''
    for row in range(11):
        for col in range(-1, 26):
            x, y = col * 22 + (row % 2) * 11 - 20, 214 + row * 17
            weave += f'<rect x="{x}" y="{y}" width="26" height="15" rx="7.5" fill="{"#C79A5B" if (row + col) % 2 else "#B78546"}" stroke="#7C5527" stroke-width="1"/>'
    heap = ''
    pts = []
    for _ in range(620):
        t, q = rnd.uniform(0, math.tau), math.sqrt(rnd.random())
        x = 260 + 196 * q * math.cos(t)
        y = 205 + 30 * q * math.sin(t) - 92 * (1 - q * q) * rnd.uniform(.35, 1)
        pts.append((y, x))
    heap = ''.join(tea(x, y, rnd) for y, x in sorted(pts))
    spill = ''.join(tea(rnd.uniform(20, 500), rnd.uniform(404, 424), rnd, .9) for _ in range(15))
    return ('<svg class="basket" viewBox="0 0 520 440" role="img" aria-label="A basket heaped with tea leaves"><defs><linearGradient id="bsh"><stop offset="0" stop-color="#3A2510" stop-opacity="0"/><stop offset="1" stop-color="#3A2510" stop-opacity=".5"/></linearGradient><clipPath id="bk"><path d="M52 204Q260 262 468 204L424 372Q412 404 372 408H148Q108 404 96 372Z"/></clipPath></defs>'
            '<path d="M74 200C70-46 450-46 446 200" fill="none" stroke="#7C5527" stroke-width="19"/><path d="M74 200C70-46 450-46 446 200" fill="none" stroke="#C79A5B" stroke-width="14" stroke-dasharray="17 3.4"/>'
            '<ellipse cx="260" cy="204" rx="210" ry="37" fill="#4A3418"/>' + heap +
            f'<g clip-path="url(#bk)"><rect x="40" y="190" width="440" height="230" fill="#7C5527"/>{weave}<path d="M250 180H490V420H250Z" fill="url(#bsh)"/></g>'
            '<path d="M50 203Q260 263 470 203" fill="none" stroke="#7C5527" stroke-width="17" stroke-linecap="round"/><path d="M50 203Q260 263 470 203" fill="none" stroke="#D9AE6E" stroke-width="12" stroke-linecap="round" stroke-dasharray="13 3"/>' + spill + '</svg>')

def tart():
    n = 22
    flute = ''.join(f'<path d="M{40+i*10.9:.0f} 74L{58+i*9.3:.0f} 138H{67+i*9.3:.0f}L{51+i*10.9:.0f} 74Z" fill="{"#D79A4A" if i % 2 else "#EBB565"}"/>' for i in range(n))
    rnd = random.Random(8)
    spots = ''.join(f'<ellipse cx="{160+rnd.gauss(0,46):.0f}" cy="{70+rnd.gauss(0,11):.0f}" rx="{rnd.uniform(4,17):.0f}" ry="{rnd.uniform(2,6):.0f}" fill="#7A3A12" opacity="{rnd.uniform(.35,.85):.2f}"/>' for _ in range(17))
    return f'<svg class="tart" viewBox="0 0 320 156" role="img" aria-label="An egg tart"><path d="M58 138Q160 158 263 138" fill="#B97A30"/>{flute}<ellipse cx="160" cy="72" rx="124" ry="36" fill="#EBB565" stroke="#C98B3B" stroke-width="3"/><ellipse cx="160" cy="71" rx="108" ry="28" fill="#F8CE45"/>{spots}<path d="M82 62Q120 48 168 49" stroke="#FFF3B8" stroke-width="5" stroke-linecap="round" fill="none"/></svg>'

items = season(2021, 'February'); rnd = random.Random(21); rows = []
for p in items:
    crumbs = ''.join(tea(rnd.uniform(14, 150), rnd.uniform(14, 46), rnd, .8) for _ in range(rnd.randint(2, 6)))
    size = 'essay' if not p.clock else 'long' if len(b.plain(p.html)) > 130 else 'short'
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><svg class="crumbs" viewBox="0 0 164 60" aria-hidden="true">{crumbs}</svg><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2021-02', '一篮茶叶 — Marginalia', bar(2021, 'February') + f"""
<div class="pane" aria-hidden="true"></div>
<main>
<section class="hero"><div class="parcel">{basket()}
<div class="slip" lang="zh"><p><span>品名</span><strong>一篮茶叶</strong></p><p><span>签收</span><i></i></p></div></div>
<blockquote class="epi" lang="zh-Hant"><p>我最壯麗的時光也就是一籃茶葉而已。</p><a href="#yuxiang-rousi">3 Feb 2021</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
<div class="last">{tart()}</div>
{turn('2021-02')}
</main>""", 'family=Zhi+Mang+Xing&family=Noto+Serif+SC:wght@300;400;600&family=Noto+Serif+TC:wght@300;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-tea')

# ─── January 2024: days counted again from 19 January ───
def tweedia(x, y, s, r):
    pet = ''.join(f'<path d="M0-3C-9-10-9-22 0-27C9-22 9-10 0-3" fill="#7DB6EE" stroke="#4C86C8" stroke-width="1" transform="rotate({i*72})"/>' for i in range(5))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{pet}<circle r="4.6" fill="#DCEBFA"/><circle r="2" fill="#3E6FAE"/></g>'
def orchid(x, y, s, r):
    pet = ''.join(f'<path d="M0 0C-{w}-{h*.35:.0f}-{w}-{h*.9:.0f} 0-{h}C{w}-{h*.9:.0f} {w}-{h*.35:.0f} 0 0" fill="{c}" stroke="#C99E12" stroke-width="1" transform="rotate({a})"/>' for a, w, h, c in [(0, 17, 40, '#F0C825'), (128, 16, 38, '#F0C825'), (232, 16, 38, '#F0C825'), (68, 30, 41, '#F9DD4A'), (292, 30, 41, '#F9DD4A')])
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{pet}<path d="M0-3C-13 2-11 17 0 21C11 17 13 2 0-3" fill="#C3224B"/><path d="M-5 3Q0 8 5 3" stroke="#F7B8C4" stroke-width="2" fill="none"/><circle cy="-3" r="4" fill="#FFF3C0"/></g>'
def blade(x, y, s, r):
    return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0C-11-20-9-52 3-74C12-50 12-20 0 0" fill="#2748C9" stroke="#101A4A" stroke-width="1.2"/>'
def bud(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0C-8-6-8-18 0-26C8-18 8-6 0 0" fill="#2B313B" stroke="#4A5362" stroke-width="1.2"/></g>'

FIRST = dt.date(2024, 1, 19)
items = season(2024, 'January'); rnd = random.Random(19); rows = []
for p in items:
    n = (p.date - FIRST).days
    side = rnd.choice([-1, 1])
    if n < 0:
        art_, cls = bud(60 + side * 22, 34, side * 40) + f'<path d="M60 74Q{60+side*4} 46 {60+side*22} 34" stroke="#4A5362" stroke-width="2" fill="none"/>', 'before'
        day = f'<span class="day" aria-label="{-n} days before">−{-n}</span>'
    else:
        stem = f'<path d="M60 92Q{60+side*3} 58 {60+side*20} 44" stroke="#5E8A3C" stroke-width="3" fill="none"/>'
        kind = rnd.random()
        art_ = stem + ''.join(blade(60, 88, .62, side * -1 * a) for a in (34, 62)) + (orchid(60 + side * 20, 42, .78, side * 12) if kind < .42 else tweedia(60 + side * 20, 40, .95, 10) + tweedia(60 + side * 40, 62, .6, 40) + tweedia(60 + side * 4, 22, .5, 0))
        cls, day = 'after', f'<span class="day">{n + 1}</span>'
        if not p.clock:
            art_, cls = '', 'after first'
    rows.append(f'<article class="post k-{p.kind} {cls}" id="{p.id}"><div class="stem" aria-hidden="true"><svg viewBox="0 0 120 120">{art_}</svg></div>{day}<div class="text"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2024-01', '第一日 — Marginalia', bar(2024, 'January') + f"""
<main>
<section class="hero"><img src="/gallery/marginalia/2023/2023-04-07_0542_1.jpg" alt="手里一束蓝黑色与黄色的花"><h1 lang="zh">第一日</h1>
<blockquote class="epi" lang="zh"><p>那么今天这个死生之日，就成为我为你的第一日。</p><a href="#first-day">19 Jan 2024</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-01')}
</main>""", 'family=Noto+Serif+SC:wght@200;300;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-first')

# ─── 2025 spring: a mouse in a pencil maze that rubs itself out ───
items = season(2025, 'April'); rows = []
for p in items:
    rows.append(f'<article class="post k-{p.kind}{"" if p.clock else " essay"}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
cm = ''.join(f'<path d="M0 {i*8}H{26 if i % 10 == 0 else 18 if i % 5 == 0 else 11}"/>' for i in range(81))
nums = ''.join(f'<text x="31" y="{i*80+5}">{i}</text>' for i in range(9))
page('2025-04', '忘记了怎么走 — Marginalia', bar(2025, 'April') + f"""
<div class="ruler" aria-hidden="true"><i class="stack"></i><svg viewBox="0 -10 56 660"><g stroke="#3A4148" stroke-width="1.3">{cm}</g><g font-size="15" fill="#3A4148">{nums}</g></svg></div>
<main>
<section class="hero"><canvas class="maze" role="img" aria-label="A white mouse wandering in a pencil maze; its trail fades behind it"></canvas>
<div class="hole"><h1 lang="zh">忘记了<br>怎么走</h1></div></section>
<blockquote class="epi" lang="zh"><p>从零到一百，你只用走最简单的一步就好了，但你还是想不起来怎么走。</p><a href="#derivation">11 Apr 2025</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2025-04')}
</main>""", 'family=Liu+Jian+Mao+Cao&family=STIX+Two+Text:wght@400;600&family=Noto+Serif+SC:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-maze')

# ─── 2024 spring: a temple of rolling pins, and one noodle pulled down the page ───
def temple():
    def pin(x):
        return (f'<g transform="translate({x} 38) scale(1 .93)"><path d="M-9 262Q-13 238 0 236Q13 238 9 262ZM-9 560Q-13 584 0 586Q13 584 9 560Z" fill="#A8692F"/>'
                '<path d="M-24 266Q-25 260-19 260H19Q25 260 24 266Q30 410 27 556Q26 562 20 562H-20Q-26 562-27 556Q-30 410-24 266Z" fill="#DDA562"/>'
                '<path d="M8 260H19Q25 260 24 266Q30 410 27 556Q26 562 20 562H12Q17 410 8 260Z" fill="#B97A3C"/>'
                '<path d="M-14 272Q-18 410-15 550M-4 268Q-6 330-4 400M-3 440Q-4 500-2 556" fill="none" stroke="#C48A48" stroke-width="2"/></g>')
    def tomato(x, y, s):
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 0C-38-34-14-40 0-36C14-40 38-34 36 0C34 24 16 30 0 30S-34 24-36 0Z" fill="#E5402A"/><path d="M-26-6Q-26-24-12-28" stroke="#FF9A80" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M0-34L-20-26-8-32-12-46 0-37 10-47 8-32 21-26Z" fill="#4F8A35"/></g>'
    def egg(x, y, s, a):
        return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0-32C17-32 25-6 25 7A25 23 0 0 1-25 7C-25-6-17-32 0-32Z" fill="#F0C9A0"/><path d="M-13 4Q-12-14-3-21" stroke="#FFF0DC" stroke-width="5" stroke-linecap="round" fill="none"/></g>'
    def scallion(f):
        return f'<g transform="translate(500 0) scale({f} 1) translate(-500 0)"><path d="M138 178Q220 176 292 166" stroke="#4F8A35" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M160 176Q230 160 262 146M190 175Q240 170 290 156" stroke="#6BA843" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M288 167Q306 160 322 164" stroke="#FBF7EA" stroke-width="13" stroke-linecap="round"/></g>'
    rays = ''.join(f'<path d="M0-66V-{98 if i % 2 else 84}" transform="translate(500 146) rotate({a})"/>' for i, a in enumerate(range(-78, 79, 13)))
    keys = ''.join(f'<path d="M{x} 247V236H{x+18}V243H{x+8}"/>' for x in range(74, 920, 27))
    rnd = random.Random(310)
    flour = ''.join(f'<circle cx="{rnd.gauss(500, 330):.0f}" cy="{rnd.uniform(586, 668):.0f}" r="{rnd.uniform(.8, 3.4):.1f}"/>' for _ in range(210))
    return ('<svg class="temple" viewBox="0 -8 1000 690" role="img" aria-label="A Greek temple whose columns are rolling pins, with dough in the pediment">'
            '<path d="M500-4L970 190H30Z" fill="#FFF3DF"/><path d="M500 24L886 182H114Z" fill="#7E1A10"/>'
            f'<g stroke="#F7C548" stroke-width="5" stroke-linecap="round" clip-path="url(#none)">{rays}</g>' + scallion(1) + scallion(-1) +
            tomato(372, 148, .82) + tomato(636, 148, .82) + egg(322, 158, .62, -14) + egg(684, 158, .62, 12) +
            '<path d="M404 182C398 120 440 80 500 82C566 80 604 122 596 182Z" fill="#FBE9C8"/><path d="M430 150Q446 108 492 102M560 174Q580 150 568 124M470 176Q500 160 540 168" fill="none" stroke="#E3C48F" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M46 190H954V230H46Z" fill="#FFF3DF"/><path d="M62 230H938V256H62Z" fill="#F3DDB6"/>'
            f'<g fill="none" stroke="#B92D1C" stroke-width="2.6">{keys}</g>' + ''.join(pin(x) for x in (104, 262, 420, 580, 738, 896)) +
            '<path d="M52 584H948V608H52Z" fill="#FFF3DF"/><path d="M26 608H974V634H26Z" fill="#F3DDB6"/><path d="M0 634H1000V662H0Z" fill="#E8CB98"/>'
            f'<g fill="#fff">{flour}</g></svg>').replace(' clip-path="url(#none)"', '')

def bowl():
    rnd = random.Random(31); bits = []
    for i in range(46):
        t, q = rnd.uniform(0, math.tau), math.sqrt(rnd.random())
        x, y = 300 + 205 * q * math.cos(t), 118 + 48 * q * math.sin(t) - 26 * (1 - q)
        k = i % 5
        if k < 2:
            art_ = f'<path d="M-34 6C-38-14-14-26 4-20C28-26 40-6 32 8C24 22-20 24-34 6Z" fill="{rnd.choice(["#F6C64C", "#F9D56E", "#EFB53A"])}"/><path d="M-18-4Q-4-14 12-8" stroke="#FFEBAE" stroke-width="4" stroke-linecap="round" fill="none"/>'
        elif k < 4:
            art_ = f'<path d="M-32 8Q-24-22 8-20Q34-14 32 10Q4 22-32 8Z" fill="{rnd.choice(["#D93620", "#E84A2E", "#C22B18"])}"/><path d="M-18 0Q-8-12 10-11" stroke="#FF9C80" stroke-width="4" stroke-linecap="round" fill="none"/>'
        else:
            art_ = '<path d="M-44 6Q-10-22 14 0T50-4" fill="none" stroke="#E0C08A" stroke-width="19"/><path d="M-44 6Q-10-22 14 0T50-4" fill="none" stroke="#FFF3DA" stroke-width="15"/>'
        bits.append((y, f'<g transform="translate({x:.0f} {y:.0f}) rotate({rnd.uniform(-35, 35):.0f}) scale({rnd.uniform(.8, 1.15):.2f})">{art_}</g>'))
    green = ''.join(f'<ellipse cx="{300 + rnd.gauss(0, 66):.0f}" cy="{92 + rnd.gauss(0, 20):.0f}" rx="9" ry="6.5" fill="none" stroke="{rnd.choice(["#3F8A2E", "#6DB544", "#A9D47A"])}" stroke-width="5" transform="rotate({rnd.uniform(-20, 20):.0f} 300 92)"/>' for _ in range(24))
    return ('<svg class="bowl" viewBox="0 0 600 340" role="img" aria-label="A bowl of hand-pulled noodles with tomato and egg">'
            '<path d="M44 122Q60 262 206 318H394Q540 262 556 122Z" fill="#FBF7EE"/><path d="M400 318Q540 262 556 122H470Q470 250 330 318Z" fill="#E4DCCB"/><path d="M204 316H396V332H204Z" fill="#D8CDB6"/>'
            '<ellipse cx="300" cy="122" rx="258" ry="78" fill="#FBF7EE"/><ellipse cx="300" cy="122" rx="236" ry="64" fill="#A6321C"/>' + ''.join(a for _, a in sorted(bits)) + green +
            '<path d="M356 196L596 30M378 204L600 52" stroke="#F3B6C4" stroke-width="10" stroke-linecap="round"/></svg>')

items = season(2024, 'March'); rows = []
for i, p in enumerate(items):
    slab = ' slab' if len(b.plain(p.html)) > 150 else ''
    rows.append(f'<article class="post k-{p.kind} {"r" if i % 2 else "l"}{slab}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2024-03', '掌管揉面的神 — Marginalia', bar(2024, 'March') + f"""
<main>
<section class="hero">{temple()}<h1 lang="zh">掌管揉面的神</h1></section>
<section class="run"><svg class="noodle" aria-hidden="true"><path class="n1"/><path class="n2"/><path class="n3"/></svg>
<blockquote class="epi" lang="zh"><p>我就是古希腊掌管揉面的神</p><a href="#t0310-0031">10 Mar 2024</a></blockquote>
<div class="posts">{"".join(rows)}</div>{bowl()}</section>
{turn('2024-03')}
</main>""", 'family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-dough')

# ─── June 2024: every post is a road sign, along the drive of that month ───
import jun24 as drive
drive.write(ROOT)
ARROW = '<svg viewBox="0 0 40 46" aria-hidden="true"><path d="M20 46L2 24H14V2H26V24H38Z" fill="#fff"/></svg>'
items = season(2024, 'June'); rnd = random.Random(12); rows = []
for i, p in enumerate(items):
    n = len(b.plain(p.html)); pic = '<img' in p.html
    kind = 'blue' if p.id in ('t0603-0905', 't0625-2212') else 'board' if p.id in ('t0626-0044', 't0601-0024', 't0623-1915') else 'white' if n > 260 else 'brown' if p.kind == '游记' else 'yellow' if n < 42 and not pic else 'green'
    rows.append(f'<article class="post {kind} s{i % 4}{" wide" if n > 260 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="plate"><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2024-06', '美国秦岭 — Marginalia', '<canvas class="drive" data-src="/assets/issues/road/" aria-hidden="true"></canvas>' + bar(2024, 'June') + f"""
<main>
<section class="hero"><div class="gantry"><div class="plate big"><h1 lang="zh">美国秦岭</h1><p class="arrows">{ARROW}{ARROW}</p></div>
<blockquote class="epi post green" lang="zh"><p class="meta"><a class="when" href="#t0624-1910">24 Jun 2024</a></p><div class="plate"><p>宾州高速又名美国秦岭，<br>匹兹堡又名美国重庆。</p></div></blockquote></div></section>
<section class="posts">{"".join(rows)}</section>
{turn('2024-06')}
</main><script defer src="{v('road.js')}"></script>""", 'family=Overpass:wght@400;700;800&family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-road')

# the wall
def small_maze(w=11, h=12, seed=7):
    rnd = random.Random(seed); hole = {(x, y) for x in range(1, 10) for y in range(3, 8)}
    seen, stack, open_ = {(0, 0)}, [(0, 0)], set()
    while stack:
        x, y = stack[-1]
        near = [(x+a, y+c) for a, c in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= x+a < w and 0 <= y+c < h and (x+a, y+c) not in seen | hole]
        if not near:
            stack.pop(); continue
        n = rnd.choice(near); seen.add(n); stack.append(n); open_.add(frozenset(((x, y), n)))
    d = ''
    for x in range(w + 1):
        for y in range(h + 1):
            for u, v, line in (((x-1, y), (x, y), f'M{x} {y}V{y+1}'), ((x, y-1), (x, y), f'M{x} {y}H{x+1}')):
                iu, iv = (u in seen), (v in seen)
                if (iu or iv) and frozenset((u, v)) not in open_:
                    d += line
    return f'<svg class="c-maze" viewBox="-.4 -.4 {w+.8} {h+.8}" aria-hidden="true"><path d="{d}" fill="none" stroke="#3A4148" stroke-width=".09" stroke-linecap="round"/><g transform="translate(7.5 9.5) rotate(90) scale(.021)"><path d="M0 14C-4 34 16 36 10 54" stroke="#E88A9A" stroke-width="4" fill="none"/><ellipse rx="11" ry="18" fill="#fff" stroke="#3A4148" stroke-width="2.4"/><circle cx="-8" cy="-14" r="6" fill="#E88A9A" stroke="#3A4148" stroke-width="2"/><circle cx="8" cy="-14" r="6" fill="#E88A9A" stroke="#3A4148" stroke-width="2"/></g></svg>'

# ─── 2022 spring: Li 42, painted from their own photo (gallery 2023-04-10_0632_2.jpg) ───
def dog(cls=''):
    return f'<div class="dog {cls}"><div class="tail"><img src="tail.svg" alt=""><img src="tail.svg" alt=""><img src="tail.svg" alt=""></div><img class="body" src="dog.svg" alt="Li 42, a big golden retriever, sitting up straight and looking at you out of the corner of her eye"></div>'

LID = ('<svg class="lid" viewBox="0 0 260 260" role="img" aria-label="The lid of a yogurt cup, half licked clean"><path d="M206 60L250 18Q262 40 236 92Z" fill="#E59DAD"/><circle cx="126" cy="136" r="112" fill="#F3B9C4"/><circle cx="126" cy="136" r="112" fill="none" stroke="#D98799" stroke-width="5"/><circle cx="126" cy="136" r="98" fill="none" stroke="#E59DAD" stroke-width="2"/>'
       '<path d="M44 108C54 58 118 36 166 56C212 76 226 128 206 168C196 190 180 170 184 146C188 122 168 116 158 136C148 160 154 186 136 190C116 194 126 156 118 140C108 122 90 134 88 156C86 176 66 180 54 160C44 144 40 124 44 108Z" fill="#fff"/><path d="M66 104C78 76 116 62 148 68" stroke="#E8EEF0" stroke-width="9" stroke-linecap="round" fill="none"/></svg>')

items = season(2022, 'March–April'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {3: "March", 4: "April", 5: "May"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"story" if p.id == "t0324-0256" else "short" if n < 34 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2022-03', '国际小狗日 — Marginalia', bar(2022, 'March–April') + f"""
<main>
<section class="hero"><h1 lang="zh"><span>国际</span><span>小狗日</span></h1>{dog()}</section>
<div class="walk"><div class="prints" aria-hidden="true"></div>
<blockquote class="epi" lang="zh"><p>虽然我还在原地，但是小狗应该开开心心地摇着尾巴活下去。</p><a href="#t0324-0256">24 Mar 2022</a></blockquote>
<section class="posts">{"".join(rows)}</section></div>
<section class="home">{LID}{dog("spin")}</section>
{turn('2022-03')}
</main>""", 'family=ZCOOL+QingKe+HuangYou&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-dog')

# ─── 2021 summer: two people dancing on wet asphalt ───
def dancers(uid='d'):
    """One person, barefoot, up on the toes, and the same in the water. Nobody else."""
    skin, dark, deep = '#F8E6DC', '#DDB5A6', '#B07A6C'
    back = (f'<g transform="translate(752 318) rotate(-24)"><path d="M-70-560C-80-470-66-420-62-400C-70-370-62-330-56-300C-60-200-42-110-34-50C-40 0-62 40-60 90C-58 130-46 160-37 185C-31 210-17 226-5 224C7 222 10 206 12 188C22 160 26 130 22 100C22 70 34 50 46 30C60 10 56-20 44-44C36-90 44-150 70-230C88-300 66-360 72-400C80-460 100-520 110-560Z" fill="#EACFC3"/>'
            f'<path d="M72-400C66-360 88-300 70-230C44-150 36-90 44-44C56-20 60 10 46 30C34 50 22 70 22 100C26 130 22 160 12 188C10 206 7 222-5 224C2 190 4 150-2 110C-4 60 18 20 14-40C8-110 20-190 36-260C44-320 28-380 40-560H110C100-520 80-460 72-400Z" fill="{deep}" opacity=".62"/>'
            f'<path d="M-22 222Q-16 206-18 192M-9 224Q-3 210-5 198" stroke="{deep}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M6-8Q18-2 14 14" stroke="{deep}" stroke-width="5" stroke-linecap="round" fill="none"/></g>')
    front = (f'<path d="M440-400C425-250 430-150 432-90C424-60 428-30 440 0C436 90 452 190 458 262C452 310 420 350 409 410C403 440 402 464 392 484C374 494 346 500 339 514C335 526 346 530 360 530H452C470 527 475 508 474 490C478 455 500 430 520 408C548 402 566 380 560 350C552 322 532 300 528 262C530 190 566 120 572 40C576-20 556-60 560-100C572-200 590-300 600-400Z" fill="{skin}"/>'
             f'<path d="M600-400C590-300 572-200 560-100C556-60 576-20 572 40C566 120 530 190 528 262C532 300 552 322 560 350C566 380 548 402 520 408C500 430 478 455 474 490C475 508 470 527 452 530H400C430 522 440 500 444 470C450 425 480 390 502 366C512 340 500 300 500 256C500 180 524 110 526 40C528-20 512-60 520-120L548-400Z" fill="{dark}"/>'
             f'<path d="M524 398C546 396 558 376 553 352" stroke="#FFFAF6" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M482 318Q498 312 502 330" stroke="{deep}" stroke-width="6" stroke-linecap="round" fill="none"/>'
             f'<path d="M340 513Q350 504 363 505L361 516Q350 518 340 517Z" fill="#F3B9B4"/><path d="M392 486Q404 492 408 504M382 528Q392 518 408 516" stroke="{deep}" stroke-width="4.5" stroke-linecap="round" fill="none"/><path d="M444-52Q466-34 486-50M452 40C450 110 462 180 468 240" stroke="#FFFAF6" stroke-width="7" stroke-linecap="round" fill="none"/>')
    g = f'<g transform="translate(122 105.2) scale(.8)">{back}{front}</g>'
    # The one step between the two feet, drawn on the water.
    step = ('<g fill="none"><path d="M797 529C774 580 652 588 588 558C536 533 498 542 470 568C440 595 374 588 366 552" stroke="#E3192F" stroke-width="5" stroke-linecap="round"/><g class="ring" stroke="#C9D6DE" stroke-width="2.5"><ellipse cx="440" cy="529" rx="62" ry="13"/><ellipse cx="440" cy="529" rx="104" ry="23" opacity=".55"/><ellipse cx="440" cy="529" rx="150" ry="34" opacity=".25"/><ellipse cx="797" cy="526" rx="34" ry="8"/><ellipse cx="797" cy="526" rx="64" ry="15" opacity=".5"/></g></g>'
            '<g fill="#DCE7EE"><path d="M838 488q9 10 2 17q-9 3-10-6zM862 462q8 9 2 15q-8 3-9-5zM872 500q7 7 2 12q-7 2-8-4zM376 498q-8 6-4 12q6 4 9-3zM352 476q-7 6-3 11q6 3 8-3z"/></g>')
    return (f'<svg class="dance" viewBox="230 -40 800 1000" preserveAspectRatio="xMidYMin meet" role="img" aria-label="Someone dancing the tango alone in the rain, seen from the knees down: bare legs, bare feet up on the toes, one step apart on wet asphalt"><defs><g id="{uid}">{g}</g>'
            f'<linearGradient id="{uid}m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="{uid}k"><rect x="0" y="526" width="1200" height="430" fill="url(#{uid}m)"/></mask>'
            f'<filter id="{uid}w" x="0" y="0" width="1" height="1"><feTurbulence type="turbulence" baseFrequency=".004 .035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="34" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<g mask="url(#{uid}k)"><g filter="url(#{uid}w)" opacity=".6"><use href="#{uid}" transform="translate(0 1056) scale(1 -1)"/></g></g>{step}'
            f'<use href="#{uid}"/></svg>')

# ─── August 2021: a magpie builds a nest out of what is in the posts ───
import aug21 as twigs, re as _re
twigs.bake(ART)
items = season(2021, 'August'); KEPT = next(p for p in items if p.id == 't0802-2041'); TOK = {k[0]: n for n, k in enumerate(twigs.THINGS)}
assert set(TOK) <= {p.id for p in items} and '開始築巢' in b.plain(next(p for p in items if p.id == 't0826-0329').html)
WARM = _re.search('“(那想活下去的一部分[^”]*)”', b.plain(KEPT.html))[1]
page('2021-08', '開始築巢 — Marginalia', bar(2021, 'August') + f"""
<main>
<div class="field10"><div class="stage10">{twigs.stage()}</div>
<div class="words10"><h1 lang="zh-Hant"><div><span>開始</span><span>築巢</span></div></h1>
<blockquote class="epi" lang="zh-Hant"><p>{WARM}</p><a href="#{KEPT.id}">2 Aug 2021</a></blockquote>
{"".join(f'<article class="post k-{p.kind} {"short" if len(b.plain(p.html)) < 60 else ""}" id="{p.id}"><p class="meta">{when(p)}{twigs.token(TOK[p.id]) if p.id in TOK else ""}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>' for p in items)}
<div class="last10"></div></div></div>
{twigs.flying()}
{turn('2021-08')}
</main><script defer src="{v('nest.js')}"></script>""", 'family=Cactus+Classical+Serif&family=Noto+Serif+TC:wght@400;600;900&family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-nest')

# ─── 2023 summer: paper cups drawn on with markers; each drawing belongs to a post ───
DOODLES = {  # id: (label, marker drawing in a 120 x 100 box)
    't0714-1244': ('A fox with nine tails and glasses, reading', '<g fill="#EE9A3A"><path d="M60 66Q14 74 6 54Q20 58 30 50Q30 62 60 66Z"/><path d="M60 62Q18 48 14 24Q28 36 40 34Q38 50 60 62Z"/><path d="M60 58Q36 28 42 6Q52 20 62 22Q56 40 60 58Z"/><path d="M62 58Q86 28 80 6Q70 20 60 22Q66 40 62 58Z"/><path d="M62 62Q104 48 108 24Q94 36 82 34Q84 50 62 62Z"/><path d="M62 66Q108 74 116 54Q102 58 92 50Q92 62 62 66Z"/></g><path d="M40 56L38 36L52 46H70L84 36L82 56Q84 74 61 84Q38 74 40 56Z" fill="#EE9A3A"/><path d="M42 64Q52 60 61 74Q70 60 80 64Q74 78 61 84Q48 78 42 64Z" fill="#fff"/><circle cx="51" cy="58" r="7" fill="#fff"/><circle cx="71" cy="58" r="7" fill="#fff"/><path d="M58 58H64M51 58V59M71 58V59M59 75H63"/><path d="M34 90L61 84L88 90V98L61 93L34 98Z" fill="#fff"/>'),
    't0726-1330': ('The three characters de, de and de', '<g fill="#17130F" stroke="none" font-weight="900" text-anchor="middle"><text x="24" y="62" font-size="40">的</text><text x="62" y="44" font-size="40" fill="#D9342B">地</text><text x="96" y="76" font-size="40" fill="#1F4FB0">得</text></g><path d="M10 82Q30 92 48 80M80 14L92 22L108 4" />'),
    't0708-1507': ('A paper bag full of crisps', '<path d="M26 34L32 94H88L94 34L82 42L70 32L58 42L46 32L36 42Z" fill="#D9A066"/><path d="M40 36Q34 14 50 12Q62 16 56 34M62 36Q60 8 78 8Q92 14 82 38" fill="#F6B21B"/><path d="M48 60Q60 52 72 60Q74 72 60 74Q46 72 48 60Z" fill="#fff"/>'),
    't0710-1649': ('Three tubs of pudding with straws', '<path d="M8 54H40L36 90H12ZM44 44H76L72 90H48ZM80 54H112L108 90H84Z" fill="#fff"/><path d="M6 46H42V54H6ZM42 36H78V44H42ZM78 46H114V54H78Z" fill="#F29BB4"/><path d="M28 46L34 20M64 36L72 6M100 46L106 20" stroke="#2F9E62"/><path d="M14 70H34M50 64H70M86 70H106"/>'),
    't0728-0128': ('A big carton of juice at night', '<path d="M34 34H74V94H34Z" fill="#F6B21B"/><path d="M74 34L90 24V84L74 94ZM34 34L48 18H86L90 24L74 34Z" fill="#fff"/><path d="M48 18V8H86V18"/><circle cx="54" cy="66" r="12" fill="#E5432D"/><path d="M54 54Q54 46 62 44M14 12Q4 24 16 32Q2 32 4 18Q6 10 14 12Z"/><path d="M104 40V44M102 42H106M20 60V64M18 62H22"/>'),
    't0731-1329': ('A tall building on a screen, and a window with a tree', '<path d="M10 14H110V76H10Z" fill="#17130F"/><path d="M50 72V44H54V34H58V22H60V16H62V22H64V34H68V44H72V72Z" fill="#fff" stroke="#fff" stroke-width="1"/><path d="M60 76V90M36 92H84"/><path d="M22 26V27M92 30V31M34 48V49M86 56V57" stroke="#fff"/>'),
    't0802-1655': ('A hard hat with a crack in it', '<path d="M22 66Q22 24 60 22Q98 24 98 66Z" fill="#F6B21B"/><path d="M50 24V46M70 24V46M10 66H110Q110 78 98 78H22Q10 78 10 66Z" fill="#F6B21B"/><path d="M82 34L76 46L84 50L78 62"/><path d="M42 90Q50 84 56 90T70 90T84 90"/>'),
    't0817-1929': ('A penguin walking away from the others', '<path d="M52 24C40 28 37 52 41 74Q58 84 74 73C79 50 74 27 62 23Q56 21 52 24Z" fill="#17130F"/><path d="M50 40Q46 58 52 74Q62 78 66 70Q70 50 62 38Q55 34 50 40Z" fill="#fff" stroke="none"/><path d="M40 46L30 64M75 45L87 60M50 80L45 86M64 80L67 86"/><path d="M62 28L76 31L63 34Z" fill="#F08A24"/><path d="M8 88H112M94 84L103 70L112 84"/>'),
    't0714-1217': ('A cat looking at spilled cat food', '<path d="M22 70Q16 40 28 26L36 36H50L58 26Q68 42 62 60Q74 66 70 86H26Q18 84 22 70Z" fill="#EE9A3A"/><path d="M35 48V52M51 48V52M43 55L40 58M43 55L46 58"/><path d="M70 82Q88 84 86 66"/><g fill="#7A4A22" stroke-width="2"><circle cx="82" cy="90" r="3"/><circle cx="92" cy="86" r="3"/><circle cx="100" cy="92" r="3"/><circle cx="108" cy="86" r="3"/><circle cx="96" cy="78" r="3"/></g>'),
    't0716-2121': ('A big beer and a tiny teacup', '<path d="M58 14H98L92 88H64Z" fill="#F6B21B"/><path d="M56 14Q54 2 68 6Q78-2 86 6Q102 2 100 16Q92 26 84 18Q74 28 68 18Q60 24 56 14Z" fill="#fff"/><path d="M16 68H42Q42 88 34 88H24Q16 88 16 68Z" fill="#fff"/><path d="M42 72Q50 74 41 82M20 42L30 48L20 54M34 42H44"/>'),
    't0807-1600': ('A paper crown and a grape cake', '<path d="M26 60H94V86H26Z" fill="#FFF3D6"/><path d="M26 68Q36 76 44 68T62 68T80 68T94 66" /><g fill="#9BC53D"><circle cx="38" cy="52" r="8"/><circle cx="54" cy="50" r="8"/><circle cx="70" cy="50" r="8"/><circle cx="84" cy="53" r="8"/></g><path d="M34 34L30 8L46 22L60 4L74 22L90 8L86 34Z" fill="#F6B21B"/><path d="M18 88H102"/>'),
    't0729-1627': ('A birthday cake with one rose and one candle', '<path d="M24 50Q60 40 96 50V84Q60 96 24 84Z" fill="#fff"/><path d="M24 50Q60 62 96 50M74 46V16"/><path d="M74 14Q68 8 74 0Q80 8 74 14Z" fill="#F08A24"/><path d="M46 44Q32 40 38 30Q42 18 54 24Q66 26 60 38Q56 48 46 44Z" fill="#B9705E"/><path d="M44 36Q46 28 52 32Q54 38 48 38"/>'),
    't0709-2259': ('Someone being hugged around the waist', '<path d="M46 34Q32 30 38 18Q44 6 56 12Q66 20 58 32Q54 38 46 34Z" fill="#fff"/><path d="M36 22Q36 6 52 6Q64 10 60 24Q52 16 36 22Z" fill="#17130F"/><path d="M34 94Q32 46 50 42Q64 42 66 94Z" fill="#2F9E62"/><path d="M78 54Q68 50 72 40Q80 32 88 38Q96 46 88 54Z" fill="#fff"/><path d="M70 40Q74 28 88 32Q96 40 92 52Q88 40 70 40Z" fill="#5A3217"/><path d="M70 94Q70 60 82 58Q96 60 96 94Z" fill="#F29BB4"/><path d="M78 66Q60 78 36 68" stroke-width="9" stroke="#17130F"/><path d="M78 66Q60 78 36 68" stroke-width="4" stroke="#F29BB4"/>'),
    't0715-1235': ('Many dishes and an empty rice bowl', '<path d="M34 52H86Q84 80 68 82H52Q36 80 34 52Z" fill="#fff"/><path d="M50 82L48 90H72L70 82M80 48L108 22M88 50L112 30"/><ellipse cx="60" cy="52" rx="26" ry="6" fill="#fff"/><path d="M6 40Q16 50 28 40Z" fill="#C8322B"/><path d="M8 72Q16 82 28 72Z" fill="#2F9E62"/><path d="M12 14Q24 26 38 14Z" fill="#F6B21B"/><path d="M60 14Q56 8 62 4Q72 2 70 12Q66 18 64 22M64 30V31"/>'),
    't0830-1704': ('A watch that is still running', '<path d="M46 24L48 0H72L74 24M46 76L48 100H72L74 76" fill="#8C9A5B"/><circle cx="60" cy="50" r="28" fill="#fff"/><path d="M60 50V32M60 50L72 58M60 27V29M83 50H81M60 73V71M37 50H39"/>'),
}
def cup(k='', small=False):
    label, d = DOODLES.get(k, ('', ''))
    art_ = f'<g class="ink" transform="translate(23 27) scale(1.3)" fill="none" stroke="#17130F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{d}</g>' if d else ''
    return ('<svg class="cup" viewBox="0 0 202 190" ' + (f'role="img" aria-label="Paper cup: {label}"' if label else 'aria-hidden="true"') + '><path d="M12 14H190L168 178Q101 190 34 178Z" fill="#FFFDF8"/><path d="M150 14H190L168 178Q152 182 136 183Z" fill="#E9E2D6"/>'
            f'<path d="M31 160L34 178Q101 190 168 178L171 160Q101 172 31 160Z" fill="#EFE9DE"/>{art_}<rect x="5" y="5" width="192" height="13" rx="6.5" fill="#fff" stroke="#D8CFBF" stroke-width="1.5"/></svg>')
def pyramid(rows_, link=True):
    out = ''
    for r_ in rows_:
        out += '<div class="tier">' + ''.join(f'<a href="#{k}">{cup(k)}</a>' if link else f'<span>{cup(k)}</span>' for k in r_) + '</div>'
    return out
KEYS = ['t0716-2121', 't0817-1929', 't0714-1244', 't0708-1507', 't0709-2259', 't0714-1217', 't0726-1330', 't0807-1600', 't0731-1329', 't0728-0128', 't0710-1649', 't0802-1655', 't0729-1627', 't0715-1235', 't0830-1704']
PYR = [KEYS[0:1], KEYS[1:3], KEYS[3:6], KEYS[6:10], KEYS[10:15]]
items = season(2023, 'July–August'); rows = []; side = 0
assert all(any(p.id == k for p in items) for k in KEYS)
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {6: "June", 7: "July", 8: "August"}[p] }</h2>')
        continue
    side += 1; c = f'<div class="mug">{cup(p.id)}</div>' if p.id in DOODLES else ''
    rows.append(f'<article class="post k-{p.kind} {"has" if c else ""} {"flip" if side % 2 else ""}" id="{p.id}">{c}<div class="text"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2023-07', '画杯子 — Marginalia', bar(2023, 'July–August') + f"""
<main>
<section class="hero"><div class="say"><h1 lang="zh">画杯子</h1><blockquote class="epi" lang="zh"><p>最近喜欢画杯子</p><a href="#t0714-0139">14 Jul 2023</a></blockquote></div>
<div class="stacked"><div class="pyr">{pyramid(PYR)}</div><div class="pyr mirror" aria-hidden="true">{re.sub(r' role="img" aria-label="[^"]*"', '', pyramid(PYR[::-1][:2], False))}</div></div></section>
<section class="posts">{"".join(rows)}</section>
<section class="yours"><div class="blank">{cup()}<canvas aria-label="A blank paper cup you can draw on"></canvas></div><div class="pens" role="group" aria-label="Markers"><button style="--c:#17130F" aria-label="Black" aria-pressed="true"></button><button style="--c:#D9342B" aria-label="Red"></button><button style="--c:#2F9E62" aria-label="Green"></button><button style="--c:#2F6FDE" aria-label="Blue"></button><button style="--c:#F6B21B" aria-label="Yellow"></button><button class="new">New cup</button></div></section>
{turn('2023-07')}
</main>""", 'family=Ma+Shan+Zheng&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-cups')

# ─── 2026 winter: small waters that reach the sea; the cat with the duck (gallery 2026-01-07_0212) naps by its own post ───
def cat():
    rnd = random.Random(26)
    edge = [(0, 845), (130, 790), (240, 682), (320, 660), (385, 590), (415, 480), (440, 380), (482, 300)]
    low = [(1030, 900), (1062, 1060), (985, 1240), (830, 1320), (760, 1440), (700, 1600)]
    def fringe(pts, sign, n):
        out = ''
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay)
            for _ in range(int(L / n)):
                t = rnd.random(); x, y = ax + (bx - ax) * t, ay + (by - ay) * t; nx, ny = (by - ay) / L * sign, -(bx - ax) / L * sign
                k = rnd.uniform(12, 34); s = rnd.uniform(-.7, .7)
                out += f'M{x-nx*14:.0f} {y-ny*14:.0f}l{nx*k+(bx-ax)/L*k*s+nx*14:.0f} {ny*k+(by-ay)/L*k*s+ny*14:.0f}'
        return out
    fluff = ''.join(f'M{x:.0f} {y:.0f}q{rnd.uniform(-8,8):.0f} {rnd.uniform(16,30):.0f} {rnd.uniform(-30,30):.0f} {rnd.uniform(34,64):.0f}' for x, y in ((rnd.uniform(300, 950), rnd.uniform(960, 1300)) for _ in range(90)))
    return ('<svg class="cat" viewBox="0 40 1300 1160" role="img" aria-label="A white cat with a black patch by one eye and a black chin, lying on a chair and hugging a white toy duck">'
            '<path d="M-40 150Q500 120 1010 190Q1110 200 1140 330L1260 1200H-40Z" fill="#3A3A40"/><path d="M1000 205Q1075 205 1085 300L1130 1200H1010L950 440Q960 260 1000 205Z" fill="#7FBF4D"/><path d="M1105 300L1155 1200" stroke="#7FBF4D" stroke-width="4" stroke-dasharray="16 12" fill="none"/>'
            f'<g class="hum"><path d="{fringe(edge, 1, 3.2)}{fringe(low, 1, 3.2)}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M0 845L130 790Q200 690 320 660Q390 610 415 480Q420 370 482 300C474 220 470 110 492 74Q506 54 540 88Q588 140 602 246Q700 214 812 268L905 345Q950 410 945 490L1040 760L1030 900Q1080 980 1062 1060Q1040 1200 830 1320L700 1600H0Z" fill="#fff"/>'
            '<path d="M492 268C486 190 486 120 502 90Q520 80 544 122Q576 172 584 238Q530 250 492 268Z" fill="#F0B9B4"/><path d="M802 262Q850 214 922 172Q950 184 964 208Q950 290 906 350Q860 300 802 262Z" fill="#17171A"/><path d="M858 262Q900 220 946 210Q936 270 904 316Q884 284 858 262Z" fill="#D99C9A"/>'
            f'<path d="{fluff}" stroke="#D9D5CE" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M400 790Q560 850 790 830M330 700Q300 800 380 900M480 980Q520 1040 560 1050" stroke="#DDD8D0" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M0 1040Q90 1080 110 1200H0Z" fill="#F5CFC9"/>'
            '<path d="M746 338Q752 306 782 310Q808 318 802 346L786 372Q800 400 790 414Q762 424 752 388Q744 362 746 338Z" fill="#17171A"/>'
            '<g class="eyes"><path d="M578 352Q606 326 640 342Q660 362 656 384Q626 404 594 386Q582 372 578 352Z" fill="#17171A"/><ellipse cx="620" cy="366" rx="29" ry="23" fill="#8C9C6A"/><ellipse cx="622" cy="366" rx="21" ry="21" fill="#0B0B0D"/><circle cx="612" cy="357" r="6.5" fill="#fff"/>'
            '<path d="M776 384Q790 362 820 368Q840 378 840 396Q820 416 790 408Q778 398 776 384Z" fill="#17171A"/><ellipse cx="808" cy="389" rx="24" ry="17" fill="#8C9C6A"/><ellipse cx="808" cy="389" rx="17" ry="17" fill="#0B0B0D"/><circle cx="800" cy="382" r="5.5" fill="#fff"/></g>'
            '<g class="shut" fill="none" stroke="#17171A" stroke-width="9" stroke-linecap="round"><path d="M582 362Q618 396 656 370M778 392Q808 416 840 390"/></g>'
            '<path d="M676 460Q710 440 748 460Q742 488 714 506Q688 490 676 460Z" fill="#E8A0A0"/><path d="M674 458Q692 446 706 456Q704 474 692 480Q680 472 674 458ZM726 452Q742 450 750 460Q744 474 732 474Q724 464 726 452ZM700 486Q716 478 728 486Q726 502 714 508Q704 500 700 486Z" fill="#17171A"/>'
            '<path d="M714 508V530M714 530Q690 552 650 536M714 530Q744 550 790 538" stroke="#17171A" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M645 546Q712 546 792 546Q770 576 716 576Q668 574 645 546Z" fill="#17171A"/>'
            '<path d="M560 470Q470 470 390 500M566 494Q470 510 410 548M850 470Q900 470 960 456" stroke="#17171A" stroke-width="3" stroke-linecap="round" fill="none" opacity=".55"/>'
            '<path d="M838 560Q880 476 990 474Q1110 490 1130 600Q1132 690 1106 772L820 760Q880 720 868 690Q812 668 800 628Q806 590 838 560Z" fill="#FBF3DF"/><path d="M838 560Q806 590 800 628Q812 668 868 690Q900 640 880 600Q866 570 838 560Z" fill="#F6B73C"/><path d="M804 632Q840 640 876 640" stroke="#C98A1E" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="957" cy="622" r="21" fill="#17171A"/><circle cx="950" cy="615" r="6" fill="#fff"/><path d="M1000 520Q1080 540 1090 640" stroke="#E6DABD" stroke-width="8" stroke-linecap="round" fill="none"/>'
            '<path d="M690 780Q820 726 1000 736Q1130 764 1216 890Q1240 980 1180 1004Q1130 1000 1070 940Q960 880 800 890Q700 880 690 780Z" fill="#fff"/><path d="M806 884Q860 836 960 852Q1020 884 1064 934Q960 886 890 908Q826 916 806 884Z" fill="#17171A"/><path d="M1168 996Q1176 968 1206 960M1146 984Q1150 958 1178 944" stroke="#D9D5CE" stroke-width="6" stroke-linecap="round" fill="none"/></g></svg>')

def adelie(cls='adl', pos=''):
    """The Adelie penguin that left the others (Moments, 2021-01-23 and 2023-08-17). White ring round the eye, flippers held out, long tail."""
    return (f'<svg class="{cls}" viewBox="0 0 70 100" {pos} aria-hidden="true"><g class="waddle">'
            '<path d="M20 80L9 95L27 88Z" fill="#14181C"/><g class="f1"><path d="M27 90Q25 97 21 98H35L36 90Z" fill="#E39A8B"/></g><g class="f2"><path d="M39 90Q38 97 36 98H50L48 89Z" fill="#E39A8B"/></g>'
            '<path d="M36 5C47 4 52 12 51 21C51 28 55 33 57 45C60 64 56 84 45 92Q34 96 25 91C14 82 13 60 18 44C21 33 24 29 24 20C24 11 28 6 36 5Z" fill="#14181C"/>'
            '<path d="M50 28C54 34 56 40 56.500 50C58 68 54 83 45 89Q38 92 34 88C28 78 29 58 34 45C37 36 41 30 50 28Z" fill="#fff"/>'
            '<path d="M49 14L61 19Q57 22 50 21.500Z" fill="#7A3B2C"/><circle cx="44" cy="14.500" r="3.700" fill="#fff"/><circle cx="44.400" cy="14.500" r="2" fill="#14181C"/>'
            '<path class="w1" d="M22 38C12 44 5 54 2 65C10 63 19 57 25 50Z" fill="#14181C"/><path class="w2" d="M54 38C61 43 66 51 68 61C62 60 57 56 53 50Z" fill="#14181C"/></g></svg>')

def peaks(w, top, base, seed, wide):
    """The range the water comes from, drawn over the springs."""
    rnd = random.Random(seed); out = ''
    for row, (lift, face, dark) in enumerate(((0, '#DCE6E9', '#B4C8D0'), (.34, '#FBFDFD', '#8FAFBC'))):
        x = -wide * (.5 + .3 * row)
        while x < w + wide:
            h = (base - top) * (1 - lift) * rnd.uniform(.62, 1); y = base - h; r = wide * rnd.uniform(.62, .9); foot = base + 16 * row + rnd.uniform(-6, 10)
            ridge = [(x + r * .1 * (k % 2 * 2 - 1) * rnd.uniform(.3, 1) + r * .05 * k, y + (foot - y) * k / 5) for k in range(1, 6)]
            left = [(x - r * k / 5 + rnd.uniform(-.05, .05) * r, y + (foot - y) * (k / 5) ** .92) for k in range(1, 6)]; right = [(x + r * k / 5 + rnd.uniform(-.05, .05) * r, y + (foot - y) * (k / 5) ** .92) for k in range(1, 6)]
            j = lambda P: 'L'.join(f'{a:.0f} {c:.0f}' for a, c in P)
            out += f'<path d="M{x:.0f} {y:.0f}L{j(left)}L{j(right[::-1])}Z" fill="{face}"/><path d="M{x:.0f} {y:.0f}L{j(ridge)}L{j(right[::-1])}Z" fill="{dark}"/>'
            x += wide * rnd.uniform(.6, .95)
    snow = 'L'.join(f'{x} {base - 12 + 14 * math.sin(x / 47) + 11 * math.sin(x / 19 + 1):.0f}' for x in range(-20, w + 30, 9))
    return f'<g><rect x="-20" y="-20" width="{w + 40}" height="{base + 10}" fill="#CFE0E6"/>{out}<path d="M{snow}L{w + 20} {base + 44}H-20Z" fill="#F3F6F5"/></g>'

def leaving(x, y, h, shore, others=()):
    """It walks away from the water, toward the mountains; seen from behind, as in the film still."""
    k = h / 100; n = max(3, int((shore - y - h) / (h * .16)))
    tracks = ''.join(f'<ellipse cx="{x + (h*.07 if i % 2 else -h*.07) + math.sin(i / 3) * h * .1:.0f}" cy="{y + h + 4 + i * h * .16:.0f}" rx="{h*.035:.1f}" ry="{h*.05:.1f}" fill="#5F8492"/>' for i in range(n))
    body = ('<path d="M-17 92Q-20 99 -9 98L-5 90ZM17 92Q20 99 9 98L5 90Z" fill="#E39A8B"/><path d="M0 3C10 3 14 11 13 20C13 28 21 35 23 50C25 70 21 86 8 92L0 100L-8 92C-21 86 -25 70 -23 50C-21 35 -13 28 -13 20C-14 11 -10 3 0 3Z" fill="#14181C"/>'
            '<path d="M-19 38C-30 45 -37 55 -40 67C-32 65 -25 59 -20 52ZM19 38C30 45 37 55 40 67C32 65 25 59 20 52Z" fill="#14181C"/>')
    rest = ''.join(adelie('other', f'x="{a}" y="{c}" width="{h*.42:.0f}" height="{h*.6:.0f}"') for a, c in others)
    return f'{tracks}<g class="lone" transform="translate({x} {y}) scale({k:.3f})">{body}</g>{rest}'

def coast(w, h, base, sea, mx, amp, top, wide, seed, k=1.0, more=''):
    """One river comes down from the snow mountains, winding, and opens into the sea."""
    smooth = lambda v: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, v)))
    shore = lambda x: sea + 12 * math.sin(x / 140 + 1) + 5 * math.sin(x / 47)
    mid = lambda u: mx + amp * u ** .8 * math.sin(11 * u ** .5 + 2.2) * (1 - .8 * smooth((u - .7) / .3))
    half = lambda u: (2 + 46 * u ** 1.7) * k + 150 * k * smooth((u - .8) / .22) ** 2
    U = [i / 70 for i in range(74)]; Y = lambda u: base + (sea - base) * u
    def ribbon(grow, dx=0):
        L = 'L'.join(f'{mid(u) - half(u) - grow * u + dx * u:.1f} {Y(u):.1f}' for u in U); R = 'L'.join(f'{mid(u) + half(u) + grow * u + dx * u:.1f} {Y(u):.1f}' for u in reversed(U))
        return f'M{L}L{R}Z'
    line = 'L'.join(f'{x} {shore(x):.0f}' for x in range(-20, int(w) + 30, 10))
    glints = ''.join(f'<path class="glint" style="--d:{-i * 1.7:.1f}s" stroke-width="{(1.2 + abs(o)) * k:.1f}" d="M' + 'L'.join(f'{mid(u) + half(u) * o:.1f} {Y(u):.1f}' for u in U[8:62]) + '"/>' for i, o in enumerate((-.45, .1, .5)))
    drifts = ''.join(f'<path d="M{x} {y}q{l * .5:.0f} {-l * .09:.0f} {l} 0" stroke="#D3DFE2" stroke-width="{2.4 * k:.1f}"/>' for x, y, l in ((w * a, base + (sea - base) * c, w * d) for a, c, d in ((.04, .34, .13), (.2, .62, .1), (.72, .3, .1), (.82, .5, .15), (.02, .84, .12), (.9, .8, .12), (.28, .22, .07))))
    waves = ''.join(f'<path d="M{(i * 211) % w} {sea + 60 * k + (i * 53) % max(1, h - sea - 60 * k):.0f}q{14 * k:.0f} {-4 * k:.0f} {28 * k:.0f} 0" stroke="#5FA9B4" stroke-width="{1.8 * k:.1f}" opacity=".55"/>' for i in range(26))
    return (f'<svg class="land" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="{seed}-r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D3D8"/><stop offset=".55" stop-color="#4FA3B0"/><stop offset="1" stop-color="#1F7488"/></linearGradient><linearGradient id="{seed}-o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F7488"/><stop offset=".5" stop-color="#0C3F59"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="#F3F6F5"/>{peaks(w, top, base, seed, wide)}<g fill="none" stroke-linecap="round">{drifts}</g>'
            f'<path d="{ribbon(9 * k, -5 * k)}" fill="#BCD0D6"/><path d="{ribbon(0)}" fill="url(#{seed}-r)"/><g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">{glints}</g>'
            f'<path d="M{line}V{h + 20}H-20Z" fill="url(#{seed}-o)" stroke="#CFE8E8" stroke-width="{7 * k:.0f}"/><g fill="none" stroke-linecap="round">{waves}</g>'
            f'{more}</svg>')

items = season(2026, 'January'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 30 and '<img' not in p.html and '<video' not in p.html else ''
    here = f'<div class="nap"><canvas class="rings" aria-hidden="true"></canvas><button class="pet" aria-pressed="false" aria-label="Pet the cat: it purrs, with sound">{cat()}</button></div>' if p.id == 't0105-1439' else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}" data-n="{n + 40 * p.html.count("<img")}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div>{here}</article>')
assert 'class="pet"' in ''.join(rows)
land = coast(1600, 1000, 400, 690, 930, 150, 90, 360, 4, more=leaving(655, 470, 120, 676, ((1210, 580), (1262, 594), (1330, 574), (1405, 588))))
page('2026-01', '始终涓涓 — Marginalia', bar(2026, 'January') + f"""
<main>
<section class="hero">{land}<h1 lang="zh">始终涓涓</h1></section>
<div class="run"><blockquote class="epi" lang="zh"><p>其实怎么样都是我。</p><p>我始终涓涓。</p><a href="#t0110-1437">10 Jan 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section><div class="mouth"></div><canvas class="way" role="img" aria-label="An Adélie penguin crosses thirteen mountains and comes to the sea"></canvas></div>
{turn('2026-01')}
</main>""", 'family=Zhi+Mang+Xing&family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-river')

# ─── 2023 autumn: the seagull that stayed forty-five minutes ───
def gull(cls=''):
    return (f'<svg class="gull {cls}" viewBox="0 0 250 226" aria-hidden="true"><g class="legs" stroke="#E79A92" stroke-width="7" stroke-linecap="round" fill="none"><path class="l1" d="M112 146L116 208M116 209L138 213M116 209L128 217M116 209H104"/><path class="l2" d="M134 144L140 208M140 209L162 213M140 209L152 217M140 209H128"/></g>'
            '<path d="M8 118L46 104L70 138L20 132Z" fill="#fff"/><path d="M36 116Q70 78 130 70Q160 62 172 40L206 58Q212 104 186 132Q158 160 108 156Q62 152 36 116Z" fill="#fff"/><path d="M60 142Q110 168 162 148Q190 134 200 104Q184 128 150 134Q100 142 60 142Z" fill="#D7DEE2"/>'
            '<path d="M4 128Q36 104 84 86Q126 70 152 88Q160 116 120 130Q74 142 30 134L4 128Z" fill="#8995A0"/><path d="M4 128Q30 116 62 112Q58 126 30 134Z" fill="#23282D"/><path d="M60 118Q100 118 140 100M52 128Q96 130 132 116" stroke="#6E7A85" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M12 126L24 122M24 130L36 125" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
            '<g class="head"><path d="M164 52Q162 18 192 14Q220 16 222 42Q220 66 200 74Q172 78 164 52Z" fill="#fff"/><path d="M216 34Q236 34 246 44Q250 52 243 57Q240 50 218 52Z" fill="#F6C945"/><path d="M218 45L243 48" stroke="#C99A1E" stroke-width="2"/><circle cx="236" cy="51" r="3.6" fill="#D8372B"/><circle class="eye" cx="203" cy="36" r="5.4" fill="#F1E3A0"/><circle class="eye" cx="203.5" cy="36" r="3.2" fill="#17181B"/><path class="lid" d="M196 36Q203 41 210 36" stroke="#6E7A85" stroke-width="3" fill="none" stroke-linecap="round"/></g></svg>')

def roof(uid='rf'):
    """The brick end wall and the parking structure from the photo, with the title painted on the bricks."""
    rnd = random.Random(1013); bricks = ''
    for r_ in range(40):
        for c_ in range(28):
            x, y = c_ * 46 - (r_ % 2) * 23, 250 + r_ * 20
            if y < 250 + (x - 20) * .3 - 30: continue
            bricks += f'<rect x="{x}" y="{y}" width="43" height="17" fill="{rnd.choice(["#A8584A", "#B5675A", "#9A4E42", "#BC7468", "#A8584A", "#8B463C"])}"/>'
    lots = ''.join(f'<path d="M0 {y}H1600V{y+150}H0Z" fill="#A9B2B6"/><path d="M0 {y}H1600V{y+16}H0Z" fill="#C2C9CC"/><path d="M0 {y+150}H1600V{y+262}H0Z" fill="#20272C"/><path d="M0 {y+222}H1600" stroke="#7C878D" stroke-width="6"/>' + ''.join(f'<path d="M{x} {y+222}V{y+262}" stroke="#7C878D" stroke-width="6"/>' for x in range(60, 1600, 170)) for y in (-190, 72, 334, 596, 858)).replace('<path d="M0 32H1600" stroke="#7C878D" stroke-width="6"/>', "")
    return (f'<svg class="roof" viewBox="0 0 1600 1000" preserveAspectRatio="xMinYMin slice" aria-hidden="true"><defs><clipPath id="{uid}"><path d="M0 262L1180 616V1000H0Z"/></clipPath></defs>{lots}<path d="M1240 0H1390V1000H1240Z" fill="#B7BFC2"/><path d="M1370 0H1390V1000H1370Z" fill="#949EA3"/>'
            f'<g clip-path="url(#{uid})"><path d="M0 0H1200V1000H0Z" fill="#D3BDB2"/>{bricks}<path d="M1100 0H1180V1000H1100Z" fill="#3A1D18" opacity=".18"/></g><path d="M-10 238L1204 602V642L-10 278Z" fill="#D5DDE0"/><path d="M-10 270L1204 634V648L-10 284Z" fill="#7D8990"/></svg>')

items = season(2023, 'October–November'); rows = []
for what, p in months(items):
    if what == 'month':
        rows.append(f'<h2 class="mon" id="m{p}">{ {9: "September", 10: "October", 11: "November"}[p] }</h2>')
        continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"short" if n < 36 and "<img" not in p.html else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
SAN = re.search(r'<p>四十五分钟了.*?</p>', next(p for p in items if p.id == 't1013-1310').html, re.S)[0]
FERRY = '<svg class="ferry" viewBox="0 0 320 90"><path d="M8 58H312L298 84H24Z" fill="#fff"/><path d="M30 38H290V58H30Z" fill="#fff"/><path d="M70 22H250V38H70Z" fill="#fff"/><path d="M140 6H176V22H140Z" fill="#2F6B57"/><path d="M8 62H312L308 70H14Z" fill="#2F6B57"/><path d="M40 44H280" stroke="#4A5A63" stroke-width="7" stroke-dasharray="10 6"/><path d="M82 28H240" stroke="#4A5A63" stroke-width="5" stroke-dasharray="7 6"/></svg>'
page('2023-10', '挂机的海鸥 — Marginalia', bar(2023, 'October–November') + f"""
<div class="pier" aria-hidden="true"><div class="far"></div>{FERRY}<div class="water"></div><div class="rail"></div><div class="stand">{gull()}</div></div>
<main>
<section class="hero">{roof()}<div class="sit">{gull()}</div><h1 lang="zh">挂机的<br>海鸥</h1></section>
<blockquote class="epi" lang="zh">{SAN}<a href="#t1013-1310">13 Oct 2023</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2023-10')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-gull')

# ─── March 2021: the train to the pigeons ───
import mar21 as trans
trans.bake(ART)
items = season(2021, 'March'); assert '想坐k3去紅場餵鴿子' in b.plain(next(p for p in items if p.id == 't0325-2230').html)
page('2021-03', '想坐k3去紅場餵鴿子 — Marginalia', '<div class="sky12" aria-hidden="true"></div>' + bar(2021, 'March') + f"""
<main data-me="{v('k3/me.svg')}">
<div class="ride12"><section class="hero12"><h1 lang="zh-Hant"><span>想坐k3去</span><span>紅場餵鴿子</span></h1></section>
<div class="words12">{"".join(f'<article class="post k-{p.kind} {"short" if len(b.plain(p.html)) < 60 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>' for p in items)}</div>
<div class="land12">{trans.far()}{trans.near()}<div class="rail12"></div>{trans.train()}</div></div>
{trans.end()}
{turn('2021-03')}
</main><script defer src="{v('k3.js')}"></script>""", 'family=Noto+Sans+TC:wght@900&family=Noto+Serif+TC:wght@500;600;900&family=Noto+Serif+SC:wght@500;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-k3')

# ─── 2021 spring: letters, and the lights of Hakodate at dusk ───
STAMPS = [
    ('#F3C6CF', '<circle cx="40" cy="42" r="19" fill="#FFF3D6"/><path d="M0 74Q20 58 40 70T80 66V100H0Z" fill="#1D3A78"/><path d="M0 84Q20 74 40 82T80 80" stroke="#F3C6CF" stroke-width="2" fill="none"/>'),
    ('#C9DCEB', '<path d="M14 62Q22 40 44 42Q50 30 60 34Q66 38 72 40L62 44Q62 60 46 68L30 70Z" fill="#fff"/><path d="M24 58Q36 44 48 56Q40 68 24 70Z" fill="#8FA3B8"/><circle cx="59" cy="39" r="1.8" fill="#17181B"/><path d="M42 69V80M48 67V80" stroke="#D8372B" stroke-width="2.5"/><path d="M0 81H80V100H0Z" fill="#D8372B"/>'),
    ('#1D3A78', '<path d="M0 66L22 44L40 60L58 38L80 60V100H0Z" fill="#0F2148"/><g fill="#FFD98A"><circle cx="16" cy="74" r="1.8"/><circle cx="26" cy="80" r="1.8"/><circle cx="36" cy="74" r="1.8"/><circle cx="46" cy="82" r="1.8"/><circle cx="56" cy="74" r="1.8"/><circle cx="66" cy="80" r="1.8"/><circle cx="30" cy="88" r="1.8"/><circle cx="52" cy="90" r="1.8"/></g><circle cx="58" cy="22" r="8" fill="#F3EFE3"/>'),
    ('#F6D58A', '<path d="M26 34H54L50 82H30Z" fill="#fff"/><path d="M28 48H52L49 80H31Z" fill="#C98645"/><path d="M42 34L48 14" stroke="#D8372B" stroke-width="4"/><g fill="#3A2413"><circle cx="35" cy="75" r="3"/><circle cx="43" cy="76" r="3"/><circle cx="39" cy="69" r="3"/><circle cx="46" cy="69" r="3"/></g>'),
    ('#DDE6D8', '<path d="M0 78H80V100H0Z" fill="#C9A24C"/><path d="M8 58H58Q64 58 64 66V78H8Z" fill="#F6C425"/><path d="M12 62H56V69H12Z" fill="#3E5A66"/><circle cx="20" cy="79" r="5" fill="#17181B"/><circle cx="52" cy="79" r="5" fill="#17181B"/><g stroke="#17181B" stroke-width="2.5" fill="none"><path d="M12 24Q17 18 22 24Q27 18 32 24M36 36Q41 30 46 36Q51 30 56 36M46 16Q51 10 56 16Q61 10 66 16M58 48Q62 43 66 48Q70 43 74 48"/></g>'),
    ('#E9DFF0', '<path d="M40 92Q38 60 40 40" stroke="#5E8A3C" stroke-width="3" fill="none"/><path d="M40 70Q56 60 62 66Q54 78 40 76" fill="#5E8A3C"/><g fill="#D8372B"><path d="M40 42Q22 40 24 24Q34 22 40 34Q46 22 56 24Q58 40 40 42Z"/><path d="M40 42Q30 30 40 14Q50 30 40 42Z" fill="#F0705F"/></g>'),
]
def stamp(i):
    bg, art_ = STAMPS[i % len(STAMPS)]
    holes = ''.join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for x in range(0, 97, 8) for y in (0, 116)) + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for y in range(4, 116, 8) for x in (0, 96))
    return f'<svg class="stamp" viewBox="0 0 96 116" aria-hidden="true"><mask id="sm{i}"><rect width="96" height="116" fill="#fff"/><g fill="#000">{holes}</g></mask><g mask="url(#sm{i})"><rect width="96" height="116" fill="#FFFEFA"/><g transform="translate(8 8)"><rect width="80" height="100" fill="{bg}"/>{art_}</g></g></svg>'
def mark_(p, i):
    t = f'{p.date.day:02d} {b.MONTHS[p.date.month-1].upper()} {p.date.year}'
    return f'<svg class="mark" viewBox="0 0 260 110" aria-hidden="true"><g fill="none" stroke="#1B2A4A" stroke-width="2.6"><circle cx="56" cy="55" r="46"/><circle cx="56" cy="55" r="30"/><path d="M10 44H102M10 66H102" stroke-width="2"/>' + ''.join(f'<path d="M108 {y}q18-9 36 0t36 0t36 0t36 0"/>' for y in (22, 38, 54, 70, 86)) + f'</g><rect x="8" y="45" width="96" height="20" fill="#F3EFE3"/><text x="56" y="60" text-anchor="middle" font-size="13.5" font-weight="800" fill="#1B2A4A">{t}</text></svg>'

items = season(2021, 'April–May'); rows = []
LAST = 't0528-2122'
for i, p in enumerate(items):
    n = len(b.plain(p.html))
    if p.id == LAST:
        final = f'<article class="post" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>'
        continue
    kind = 'letter' if n > 90 or p.kind == 'poem' else 'envelope'
    rows.append(f'<article class="post k-{p.kind} {kind} t{i % 3}" id="{p.id}">' + (stamp(i) + mark_(p, i) if kind == 'envelope' else '') + f'<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
assert items[-1].id == LAST
page('2021-04', '见信如晤 — Marginalia', bar(2021, 'April–May') + f"""
<main>
<section class="hero"><canvas class="city" role="img" aria-label="Hakodate from the mountain at dusk: the city lights, with the harbour on the left and the strait curving in on the right"></canvas><h1 lang="zh">见信如晤</h1></section>
<section class="posts">{"".join(rows)}</section>
<section class="post-last"><canvas class="city" data-night aria-hidden="true"></canvas><div class="sheet">{final}</div></section>
{turn('2021-04')}
</main>""", 'family=Ma+Shan+Zheng&family=Noto+Serif+SC:wght@400;600&family=Noto+Serif+TC:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-mail')

# ─── 2021 autumn: the milk-tea shop on the island, and no fireworks ───
def isle(uid='is'):
    """The night shop, after Gulangyu: a red-brick house with an arched verandah, a banyan, round granite, Xiamen dark across the water."""
    rnd = random.Random(1117)
    far, x = 'M0 560', 0
    while x < 1600:
        w = rnd.randrange(16, 46); h = rnd.choice([18, 26, 34, 44, 58, 74]) + (34 if 560 < x < 900 and rnd.random() < .4 else 0); far += f'V{560-h}H{x+w}'; x += w
    far += 'V560H0Z M640 560V404H652V384H660V404H676V560Z M716 560V446H764V560Z M860 560V420Q872 408 884 420V560Z'
    twins = '<path d="M986 560C982 490 986 420 1012 376Q1023 372 1023 390V560ZM1033 560V416Q1034 398 1045 404C1066 444 1068 500 1064 560Z" fill="#0A1526"/><path d="M1012 376Q1023 372 1023 390V560M1033 560V416Q1034 398 1045 404" stroke="#22395A" stroke-width="2.5" fill="none"/>'
    glim = ''.join(f'<path d="M{975+rnd.uniform(-1,1)*(26+i*7):.0f} {590+i*13}h{rnd.uniform(26,96):.0f}" opacity="{max(.1,.75-i*.038):.2f}"/>' for i in range(16) for _ in range(2))
    waves = ''.join(f'<path d="M{rnd.uniform(-60,1500):.0f} {rnd.uniform(572,860):.0f}q30-6 60 0t60 0"/>' for _ in range(60))
    glass = lambda x, c, h: f'<path d="M{x} {746-h}h20l-3 {h}h-14z" fill="{c}"/>'
    bricks = ''.join(f'M1100 {y}H1480' + ''.join(f'M{x+(y//9%2)*13} {y}v9' for x in range(1104, 1478, 26)) for y in range(446, 826, 9))
    arch = lambda x, w, top, bot: f'M{x} {bot}V{top+w/2:.0f}A{w/2} {w/2} 0 0 1 {x+w} {top+w/2:.0f}V{bot}Z'
    up = [1122, 1242, 1362]
    leaves = ''.join(f'<circle cx="{1530+math.cos(a)*r*1.25:.0f}" cy="{452+math.sin(a)*r*.62:.0f}" r="{rnd.uniform(26,46):.0f}" fill="{rnd.choice(["#12261F", "#16302A", "#0F2020"])}"/>' for a, r in ((rnd.uniform(0, 6.28), rnd.uniform(10, 92)) for _ in range(46)))
    roots = ''.join(f'M{x:.0f} {rnd.uniform(470,500):.0f}q{rnd.uniform(-7,7):.0f} 60 {rnd.uniform(-4,4):.0f} {rnd.uniform(80,240):.0f}' for x in (rnd.uniform(1492, 1600) for _ in range(20)))
    rock = lambda x, y, w, h: f'<path d="M{x} {y}C{x-w*.02:.0f} {y-h*.7:.0f} {x+w*.24:.0f} {y-h} {x+w*.52:.0f} {y-h}C{x+w*.86:.0f} {y-h*.98:.0f} {x+w:.0f} {y-h*.55:.0f} {x+w} {y}Z" fill="#232C3B"/><path d="M{x+w*.4:.0f} {y-h*.94:.0f}C{x+w*.8:.0f} {y-h*1.02:.0f} {x+w*.97:.0f} {y-h*.6:.0f} {x+w*.99:.0f} {y-h*.1:.0f}C{x+w*.84:.0f} {y-h*.5:.0f} {x+w*.7:.0f} {y-h*.74:.0f} {x+w*.4:.0f} {y-h*.94:.0f}Z" fill="#5D5148"/><path d="M{x-12} {y+3}H{x+w+14}" stroke="#3A5273" stroke-width="3" stroke-linecap="round"/>'
    return (f'<svg class="isle" viewBox="0 0 1600 1000" preserveAspectRatio="xMaxYMax slice" role="img" aria-label="Night on Gulangyu: a red-brick house with an arched verandah and a milk-tea shop at street level, one lamp on, under a banyan; Xiamen dark across the water; no stars, no moon, no fireworks">'
            f'<path d="{far}" fill="#0B182C"/>{twins}<path d="M0 560H1600V1000H0Z" fill="#0D1C34"/><g stroke="#1E3556" stroke-width="3" fill="none" stroke-linecap="round">{waves}</g><g stroke="#FFC96B" stroke-width="4" stroke-linecap="round">{glim}</g>'
            f'{rock(664, 858, 128, 62)}{rock(770, 884, 176, 96)}{rock(604, 890, 86, 34)}'
            '<path d="M640 1000C760 900 900 872 1010 846C1130 812 1290 800 1600 792V1000Z" fill="#2B2A33"/><path d="M930 1000C1000 900 1080 842 1180 826C1330 806 1480 812 1600 806V1000Z" fill="#8A6236"/><path d="M1050 1000C1080 910 1130 856 1200 840C1320 826 1420 840 1500 1000Z" fill="#D69A4E"/>'
            f'<path d="M1540 830C1552 720 1530 640 1520 520L1566 510C1572 620 1580 720 1600 800V830Z" fill="#1D1A1A"/>{leaves}<path d="{roots}" stroke="#1F2A25" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            # the house
            f'<path d="M1096 440H1484V836H1096Z" fill="#8F3F2B"/><path d="{bricks}" stroke="#6F2D20" stroke-width="1.6" fill="none"/>'
            f'<path d="{"".join(arch(x-7, 110, 465, 612) for x in up)}" fill="#D8BE95"/><path d="{"".join(arch(x, 96, 472, 612) for x in up)}" fill="#1B1518"/>'
            + ''.join(f'<path d="M{x+28} 520h18v72h-18zM{x+50} 520h18v72h-18z" fill="#2C4A40"/><path d="M{x+44} 459h8l4 20h-16z" fill="#F0DCB6"/>' for x in up) +
            '<path d="M1110 590H1470V597H1110ZM1110 612H1470V620H1110Z" fill="#D8BE95"/>' + ''.join(f'<path d="M{x} 597h8q4 8 0 15h-8q-4-7 0-15z" fill="#C9AE88"/>' for x in range(1116, 1466, 16)) +
            '<path d="M1086 622H1494V640H1086Z" fill="#E3CBA2"/><path d="M1086 640H1494V645H1086Z" fill="#5A2318"/><path d="M1084 430H1496V448H1084Z" fill="#E3CBA2"/><path d="M1096 448H1484V453H1096Z" fill="#5A2318"/>'
            '<path d="M1104 430V414H1226Q1236 402 1290 400Q1344 402 1354 414H1476V430Z" fill="#C9AE88"/><circle cx="1290" cy="417" r="8" fill="#8F3F2B"/><path d="M1096 453H1108V836H1096ZM1472 453H1484V836H1472Z" fill="#D8BE95"/>'
            '<path d="M1124 664H1354V780H1124Z" fill="#FFD98A"/><path d="M1124 664H1354V694L1124 730Z" fill="#FFE9B4"/><path d="M1124 746H1354V751H1124Z" fill="#8A5230"/>'
            + glass(1138, '#6B3F28', 34) + glass(1170, '#B9572F', 44) + glass(1202, '#FFF6E2', 30) + glass(1234, '#3F5B49', 46) + glass(1266, '#C98645', 38) + glass(1298, '#7A3324', 42) + glass(1328, '#FFF6E2', 32) +
            '<path d="M1112 780H1366V800H1112Z" fill="#C98645"/>'
            f'<path d="{arch(1378, 84, 656, 836)}" fill="#E3CBA2"/><path d="{arch(1386, 68, 664, 836)}" fill="#2E1A12"/><path d="M1394 722H1446V778H1394Z" fill="#FFC96B"/><circle cx="1442" cy="796" r="4.5" fill="#C98645"/>'
            + ''.join(f'<path d="M{1112+i*42.5} 646h42.5l-6 38q-15 11-30 0z" fill="{"#FFF1D2" if i % 2 else "#C98645"}"/>' for i in range(6)) +
            '<path d="M1096 664H1080V676" stroke="#2A1710" stroke-width="5" fill="none"/><circle cx="1080" cy="690" r="34" fill="#FFD98A" opacity=".28"/><circle cx="1080" cy="690" r="15" fill="#FFF1C2"/>'
            '<path d="M1000 846V812M1050 838V806M992 808H1058M1018 860V832M990 868V788" stroke="#1C1210" stroke-width="7" stroke-linecap="round" fill="none"/></svg>')

def bottle(x, full, uid):
    """Shoulders, neck, and what is left in it."""
    shape = 'M34 0H58V58C58 78 82 84 82 116V286Q82 300 68 300H24Q10 300 10 286V116C10 84 34 78 34 58Z'
    return f'<g transform="translate({x} 300)"><clipPath id="{uid}"><path d="{shape}"/></clipPath><path d="{shape}" fill="#1C3550"/><g clip-path="url(#{uid})"><rect class="fill" style="--full:{full}" x="0" y="70" width="92" height="230" fill="#C9822F"/><path d="M22 0V300" stroke="#fff" stroke-width="7" opacity=".22"/></g><path d="M18 156H74V232H18Z" fill="#FFF1D2"/><path d="M28 176H64M28 192H64M28 208H50" stroke="#C98645" stroke-width="5"/><path d="M31-10H61V12H31Z" fill="#FFE3A6"/></g>'

GLASS = '''<svg class="russian" viewBox="0 0 260 300" aria-hidden="true"><path d="M30 24H230L212 270Q210 284 196 284H64Q50 284 48 270Z" fill="#2B4566"/><path d="M40 92H220L208 262Q206 272 196 272H64Q54 272 52 262Z" fill="#3B2015"/><path d="M40 92H220L217 134C196 152 190 128 172 146C158 162 166 196 150 206C138 212 142 176 126 160C112 148 104 186 90 184C76 180 88 148 70 140C60 136 50 146 43 134Z" fill="#FFF4DC"/><path d="M92 74L138 60L158 100L112 114ZM150 82L190 72L204 108L166 120Z" fill="#DCE9F2" opacity=".85"/><path d="M46 40L62 262" stroke="#fff" stroke-width="7" opacity=".35" stroke-linecap="round"/></svg>'''

items = season(2021, 'November'); rows = []
SONG = 't1117-1040'
for what, p in months(items):
    if what == 'month':
        continue
    n = len(b.plain(p.html))
    if p.id == SONG:
        rows.append(f'<article class="post song" id="{p.id}">{GLASS}<div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
        continue
    rows.append(f'<article class="post k-{p.kind} {"short" if n < 48 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
song = next(p for p in items if p.id == SONG)
LAST_LINE = re.search(r'晚上遛到海邊.*?沒有煙火的世紀末。', song.html, re.S)[0]
SHELF = f'<svg viewBox="0 0 340 640" class="shelf" aria-hidden="true"><path d="M170 0V84" stroke="#C98645" stroke-width="4"/><path d="M112 146Q116 86 170 84Q224 86 228 146Z" fill="#C98645"/><path d="M140 146a30 24 0 0 0 60 0Z" fill="#FFF1C2"/><path d="M112 146H228L330 604H10Z" fill="#FFC96B" opacity=".13"/>{bottle(26, 1, "b1")}{bottle(124, .5, "b2")}{bottle(222, 0, "b3")}<path d="M0 602H340V614H0Z" fill="#C98645"/></svg>'
page('2021-11', '世纪末烟火 — Marginalia', bar(2021, 'November') + f"""
<main>
<section class="hero">{isle()}<canvas class="sky" aria-hidden="true"></canvas><h1 lang="zh">世纪末<br>烟火</h1></section>
<blockquote class="epi" lang="zh-Hant"><p>{LAST_LINE}</p><a href="#{SONG}">17 Nov 2021</a></blockquote>
<div class="bench"><section class="posts">{"".join(rows)}</section><aside>{SHELF}</aside></div>
{turn('2021-11')}
</main>""", 'family=Zhi+Mang+Xing&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Sans+TC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-isle')

# ─── September 2021: wild fire. October 2021: the temple ───
import sep21 as blaze, oct21 as shrine
blaze.bake(ART, 'blaze', blaze.cover()); blaze.bake(ART, 'omamori', shrine.cover()); shrine.bake(ART)
def tail_of(p, start):
    """From these words to the end of the post, nothing left out."""
    t = b.plain(p.html).strip(); assert t.count(start) == 1, start
    return t[t.index(start):]
import jul21 as washed
washed.bake(ART)
items = season(2021, 'July'); HEELS = next(p for p in items if p.id == 't0723-0426'); assert '濕潤的彩虹' in b.plain(HEELS.html)
page('2021-07', '濕潤的彩虹 — Marginalia', bar(2021, 'July') + f"""
<main>
<section class="top11">{washed.scene()}<canvas class="mist11" aria-hidden="true"></canvas><h1 lang="zh-Hant">濕潤的彩虹<i aria-hidden="true">濕潤的彩虹</i></h1>{washed.dance()}</section>
<div class="walk11"><section class="words11"><blockquote class="epi" lang="zh-Hant"><p>{tail_of(HEELS, '我擁抱你時')}</p><a href="#{HEELS.id}">23 Jul 2021</a></blockquote>
{"".join(f'<article class="post {"short" if len(b.plain(p.html)) < 90 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>' for p in items)}</section>
<div class="lane11" data-truck="{v('puddle/above.svg')}" data-shoes="{v('puddle/shoes.svg')}" aria-hidden="true"><canvas></canvas></div></div>
{washed.moonlit(dancers('t11'))}
{turn('2021-07')}
</main><script defer src="{v('puddle.js')}"></script>""", 'family=Noto+Serif+TC:wght@400;600;900&family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-puddle')
items = season(2021, 'September'); PYRE = next(p for p in items if p.id == 't0907-0218')
page('2021-09', '一簇野火 — Marginalia', bar(2021, 'September') + f"""
<canvas class="field9a" aria-hidden="true"></canvas>
<main>
<section class="hero"><h1 lang="zh-Hant">一簇野火</h1></section>
<blockquote class="epi" lang="zh-Hant"><p>{tail_of(PYRE, '我是被冷風吹透的一簇野火')}</p><a href="#{PYRE.id}">7 Sep 2021</a></blockquote>
<div class="row9a" aria-hidden="true"></div>
{"".join(f'<article class="post {"short" if len(b.plain(p.html)) < 70 else ""}" id="{p.id}"><div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article><div class="row9a" aria-hidden="true"></div>' for p in items)}
<div class="after9a" role="img" aria-label="Burnt ground, with green shoots coming up"></div>
{turn('2021-09')}
</main><script defer src="{v('blaze.js')}"></script>""", 'family=Noto+Sans+TC:wght@200;300;400&family=Noto+Sans+SC:wght@200;300;400&family=Bricolage+Grotesque:wght@400;600;800', 'i-blaze')
items = season(2021, 'October'); MONK = next(p for p in items if p.id == 't1028-2139'); assert 'safe or study' in b.plain(MONK.html)
SLAB = '<svg class="slab10" viewBox="0 0 700 46" preserveAspectRatio="none" aria-hidden="true"><path d="M8 18Q60 6 170 9T420 6T640 11Q694 12 692 20L686 36Q680 44 640 43T330 45T50 42Q14 42 10 34Z" fill="#59655A"/><path d="M8 18Q60 6 170 9T420 6T640 11Q694 12 692 20Q600 27 430 24T150 27Q30 28 8 18Z" fill="#8E9887"/><path d="M8 18Q60 6 170 9Q220 10 236 16Q190 24 120 21T40 27Q20 26 8 18ZM560 9Q640 9 692 18Q650 26 612 18T560 9Z" fill="#6F8F5E"/><g fill="#EFBFCB"><ellipse cx="286" cy="16" rx="7" ry="2.6"/><ellipse cx="322" cy="20" rx="6" ry="2.4"/><ellipse cx="470" cy="15" rx="7" ry="2.6"/><ellipse cx="92" cy="17" rx="6" ry="2.4"/><ellipse cx="608" cy="20" rx="7" ry="2.4"/></g></svg>'
hung = lambda k, cls, *c: f'<svg class="{cls}" viewBox="0 -230 120 440" aria-hidden="true"><path d="M57 -230V2M63 -230V2" stroke="#F4EEDF" stroke-width="3"/>{shrine.pouch(k, *c)}</svg>'
page('2021-10', 'safe or study — Marginalia', bar(2021, 'October') + f"""
<main>
<section class="top10">{shrine.temple()}<h1><button data-w="safe">safe</button> <i>or</i> <button data-w="study">study</button></h1></section>
<div class="down10"><blockquote class="epi" lang="zh"><p>{tail_of(MONK, '那是你第一次感到')}</p><a href="#{MONK.id}">28 Oct 2021</a></blockquote>
<div class="path10"><section class="posts">{"".join(f'<article class="post {"short" if len(b.plain(p.html)) < 70 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div>{SLAB}</article>' for p in items)}</section><aside><div class="hang10">{hung('hs10', 'a10')}{hung('hg10', 'b10', '#2F6B55', '#1D4839')}</div></aside></div></div>
{shrine.foot()}
{turn('2021-10')}
</main><script defer src="{v('omamori.js')}"></script>""", 'family=Shippori+Mincho:wght@600;700&family=Noto+Serif+SC:wght@400;600&family=Noto+Serif+TC:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-omamori')

# ─── January and February 2022: a broken plate ───
import jan22 as china
china.write(ART)
items = season(2022, 'January–February'); rows = []
PICK = next(p for p in items if p.id == 't0128-0428'); assert '把碎片撿起來重新拼湊' in b.plain(PICK.html)
cut = [i for i in range(len(china.ALL)) if i != china.GONE]; assert len(cut) == len(items), (len(cut), len(items))
q = random.Random(22); q.shuffle(cut)
for i, p in zip(cut, items):
    n = len(b.plain(p.html)); turned = q.choice((-1, 1)) * q.uniform(50, 130)
    rows.append(f'<article class="post with9 {"short" if n < 70 else "tall" if n > 420 else ""}" id="{p.id}"><div class="hold9" aria-hidden="true">{china.piece(i, "", f"--r:{turned:.0f}deg")}</div><div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
page('2022-01', '重新拼湊 — Marginalia', bar(2022, 'January–February') + f"""
<main>
<section class="break9"><div class="on9" aria-hidden="true">{china.heap()}</div><h1 lang="zh-Hant">重新拼湊</h1><blockquote class="epi" lang="zh-Hant"><p>{b.plain(PICK.html).strip()}</p><a href="#{PICK.id}">28 Jan 2022</a></blockquote></section>
<section class="posts9">{"".join(rows)}</section>
<section class="mend9" role="img" aria-label="The plate put together again, with one piece missing"><div class="stick9"><div class="on9">{china.heap((china.GONE,))}</div></div></section>
{turn('2022-01')}
</main><script defer src="{v('plate.js')}"></script>""", 'family=Noto+Serif+TC:wght@400;600;900&family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-plate')

# ─── May 2022: open at four in the morning ───
import may22 as four
four.write(ART)
items = season(2022, 'May'); last = items[-1]; assert last.id == 't0526-0545' and not set(four.THINGS) - {p.id for p in items}
WAFFLE = next(p for p in items if p.id == 't0516-0255'); LINE = 'Boston有凌晨四点开在加油站和玉米地旁边的waffle house吗？'; assert LINE in b.plain(WAFFLE.html)
DAWN = (('#0B1430', '#1B2C55'), ('#0E1938', '#22345F'), ('#13214A', '#2F4270'), ('#182854', '#3B4A78'), ('#1F3262', '#4B5480'), ('#2A3F6E', '#6A5F86'), ('#BFCBD8', '#F2C3A4'), ('#D3DEE0', '#F9D29C'))
rows, row, k = [], [], 0
def seat(p, i, wide=False):
    n = len(b.plain(p.html)); return f'<article class="post booth8 {"wide" if wide else ""} {"short" if n < 60 else ""}" id="{p.id}"><div class="pane8"><div class="say8"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div>{four.outside(i, len(rows) > 5)}</div>{four.on_table(p.id)}<div class="top8" aria-hidden="true"></div></article>'
def shut():
    global row
    if row: a, z = DAWN[len(rows)]; rows.append(f'<section class="booths8 {"day" if len(rows) > 5 else ""}" style="--a:{a};--b:{z}">{"".join(row)}<div class="floor8" aria-hidden="true"></div></section>'); row = []
for i, p in enumerate(items[:-1]):
    if p is WAFFLE: shut(); row = [seat(p, i, True)]; shut(); continue
    row.append(seat(p, i))
    if len(row) == 2: shut()
assert not row and len(rows) == len(DAWN)
page('2022-05', '凌晨四点 — Marginalia', bar(2022, 'May') + f"""
<main>
<section class="hero8">{four.night('0 0 1600 900')}<h1 lang="zh">凌晨四点</h1><blockquote class="epi" lang="zh"><p>{LINE}</p><a href="#{WAFFLE.id}">16 May 2022</a></blockquote></section>
{"".join(rows)}
<section class="last8"><article class="post" id="{last.id}"><p class="meta">{when(last)}</p><div class="said" lang="{last.lang}">{said(last)}</div></article>{four.dawn()}</section>
{turn('2022-05')}
</main><script defer src="{v('four.js')}"></script>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+TC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-four')

# ─── June and July 2022: the castle in the head ───
import jun22 as keep
keep.write(ART)
items = season(2022, 'June–July'); rows = []
KEEPSAKE = next(p for p in items if p.id == 't0605-2315'); LINE = '想在脑内建一座静谧城堡来承载时间静默流淌的片段。'; assert LINE in b.plain(KEEPSAKE.html)
assert not {*keep.ROOMS, keep.ICE, keep.DARK} - {p.id for p in items} and items[-1].id == keep.DARK
NICHE = ('#B9CBC6', '#E3C9B4', '#9DB7B8', '#A9BCC6', '#D9C08F', '#B7C3C7', '#C9BFA6', '#BFCBC4', '#D5E1E3', '#E6B9A6', '#C3CFC0', '#A7C5C3', '#CDB1A6', '#D8C9A0')
mix = lambda a, z, t: '#' + ''.join(f'{round(int(a[i:i+2], 16) + (int(z[i:i+2], 16) - int(a[i:i+2], 16)) * t):02X}' for i in (1, 3, 5))
q = random.Random(77); st = ''
for r in range(16):
    for _ in range(5):
        x = q.uniform(0, 600); w = q.choice((26, 38, 52, 70)); k = q.random()
        st += f"<path d='M{x:.0f} {r * 26 + 13}h{w}' opacity='{q.uniform(.25, .8):.2f}'/>" if k < .6 else f"<rect x='{x:.0f}' y='{r * 26 + 2}' width='{w}' height='22' rx='2' fill='%23{q.choice(('FFFFFF', '8E9A98'))}' stroke='none' opacity='{q.uniform(.1, .3):.2f}'/>"
STONE = "url(&quot;data:image/svg+xml," + f"<svg xmlns='http://www.w3.org/2000/svg' width='680' height='416' fill='none' stroke='%238E9A98' stroke-width='2' stroke-linecap='round'>{st}</svg>".replace('"', "'").replace('<', '%3C').replace('>', '%3E').replace('#', '%23').replace('%2523', '%23') + "&quot;)"
for i, p in enumerate(items):
    pic = keep.art(p.id); cls = ' '.join(filter(None, ('odd' if i % 2 else '', '' if pic else 'lone', 'ice7' if p.id == keep.ICE else '', 'dark7' if p.id == keep.DARK else '', 'short' if len(b.plain(p.html)) < 62 else '')))
    rows.append(f'<article class="post room7 {cls}" id="{p.id}" style="--bg:{mix("#EFEBDF", "#AFC3BF", i / 14)};--n:{NICHE[i % len(NICHE)]}"><b class="nich7" aria-hidden="true"></b>{'<b class="nich7 far" aria-hidden="true"></b>' if pic else ""}<div class="fall7" aria-hidden="true"></div><div class="gut7" aria-hidden="true"><i></i></div><div class="say7"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div>{pic}{keep.skater() if p.id == keep.ICE else ""}</article>')
page('2022-06', '静谧城堡 — Marginalia', bar(2022, 'June–July') + f"""
<main style="--st:{STONE}">
<section class="hero7">{keep.view('0 -40 1600 960', 'xMidYMid slice')}<h1 lang="zh">静谧城堡</h1><blockquote class="epi" lang="zh"><p>{LINE}</p><a href="#{KEEPSAKE.id}">5 Jun 2022</a></blockquote></section>
<section class="house7">{"".join(rows)}<div class="lake7 odd" aria-hidden="true">{keep.lake()}<div class="fall7"></div></div>{keep.BOAT}</section>
{turn('2022-06')}
</main><script defer src="{v('castle.js')}"></script>""", 'family=Noto+Serif+SC:wght@400;500;600;700&family=Noto+Serif+TC:wght@400;500;600;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-keep')

# ─── August 2022: four plastic cars, and the four that went back ───
PAINT = {'red': ('#E3262E', '#A3121C', '#FF8A86'), 'orange': ('#F58A1F', '#B95C0B', '#FFC98A'), 'blue': ('#1D5FD1', '#103A86', '#86B4FF'), 'white': ('#FBFAF6', '#C4C9D0', '#FFFFFF')}
CAR = 'M8 100V76Q8 68 17 67L62 65L88 34Q92 30 99 30H170Q177 30 182 35L212 65L286 70Q296 71 296 80V102Q296 112 286 112H18Q8 112 8 100Z'
def car(c, cls=''):
    a, d, l = PAINT[c]
    wheel = lambda x: f'<g transform="translate({x} 114)"><circle r="27" fill="#17181B"/><g class="wheel"><circle r="15" fill="{a if c != "white" else "#E3262E"}"/><path d="M0-15V15M-13-7.5L13 7.5M-13 7.5L13-7.5" stroke="{d if c != "white" else "#A3121C"}" stroke-width="4"/></g><circle r="4.5" fill="#fff"/></g>'
    return (f'<svg class="car {cls}" viewBox="0 0 304 146" aria-hidden="true"><path d="{CAR}" fill="{a}"/><path d="M8 94H296V102Q296 112 286 112H18Q8 112 8 102Z" fill="{d}"/><path d="M96 40H130V65H75ZM138 40H171L196 65H138Z" fill="{d}"/><path d="M92 57L102 47M149 57V48H161" stroke="{l}" stroke-width="5" stroke-linecap="round" fill="none"/>'
            f'<path d="M24 76H62M218 77H270" stroke="{l}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M134 68V106M78 68V84" stroke="{d}" stroke-width="3"/><path d="M142 78H156M84 78H98" stroke="{d}" stroke-width="5" stroke-linecap="round"/><rect x="283" y="75" width="13" height="13" rx="2" fill="#FFF3B8"/><path d="M8 76H16V89H8Z" fill="{d}"/><path d="M280 94H302V103H280ZM2 94H24V103H2Z" fill="#17181B"/>{wheel(74)}{wheel(230)}</svg>')
def gone(cls=''):
    return f'<svg class="car gone {cls}" viewBox="0 0 304 146" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="3.5" stroke-dasharray="11 9" stroke-linecap="round"><path d="{CAR}"/><circle cx="74" cy="114" r="27"/><circle cx="230" cy="114" r="27"/></g></svg>'
LANES = [('红', 'red', 'white'), ('橙', 'orange', 'blue'), ('蓝', 'blue', 'orange'), ('白', 'white', 'red')]

items = season(2022, 'August'); rows, band = [], ''
CARS = 't0818-2333'
for i, p in enumerate(items[:-1]):
    if i in (0, 2, 5): rows.append(('</section>' if rows else '') + f'<section class="band m{ {0: 6, 2: 7, 5: 8}[i] }">')
    n = len(b.plain(p.html)); extra = ''
    if p.id == CARS:
        extra = '<div class="four">' + ''.join(car(c) for _, c, _ in LANES) + ''.join(gone() for _ in LANES) + '</div>'
    rows.append(f'<article class="post k-{p.kind} {"cars" if extra else "short" if n < 60 else "long" if n > 230 else ""}" id="{p.id}">{extra}<div><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
p = items[-1]; last = f'<section class="band end"><article class="post" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article></section>'
KEEP = re.search(r'關關去年兒童節.*?明晃晃的私心。', next(p for p in items if p.id == CARS).html, re.S)[0]
page('2022-08', '红橙蓝白 — Marginalia', bar(2022, 'August') + f"""
<main>
<section class="hero"><h1 class="lanes" lang="zh">{"".join(f'<span class="lane on-{g}"><b class="is-{c}">{z}</b><button class="go" aria-label="The {c} car: pull it back and let go">{car(c)}</button>{gone()}</span>' for z, c, g in LANES)}</h1></section>
<blockquote class="epi" lang="zh-Hant"><p>{KEEP}</p><a href="#{CARS}">18 Aug 2022</a></blockquote>
{"".join(rows)}</section>{last}
{turn('2022-08')}
</main>""", 'family=ZCOOL+KuaiLe&family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Sans+TC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-cars')

# ─── 2023 winter: cabbages under the snow ───
def cabbage(seed, cls=''):
    rnd = random.Random(seed); out = ''
    def leaf(cx, tilt, w, h, fill, rib):
        pts = []; n = 26
        for i in range(n + 1):
            t = i / n; a = math.pi * (1 - t); r = 1 + (.055 if i % 2 else -.03) + rnd.uniform(-.025, .025)
            k = math.sin(a); wide = w * (.62 + .38 * k)
            pts.append((cx + math.cos(a) * wide * r, -h * .42 - k * h * .58 * r))
        edge = f'M{cx-w*.34:.0f} 0Q{cx-w*.66:.0f} {-h*.2:.0f} {pts[0][0]:.0f} {pts[0][1]:.0f}' + ''.join(f'Q{(p[0]+q[0])/2+rnd.uniform(-4,4):.0f} {(p[1]+q[1])/2-5:.0f} {q[0]:.0f} {q[1]:.0f}' for p, q in zip(pts, pts[1:]))
        body = edge + f'Q{cx+w*.66:.0f} {-h*.2:.0f} {cx+w*.34:.0f} 0Z'
        veins = ''.join(f'M{cx:.0f} {-h*(.3+j*.13):.0f}Q{cx+s*w*.34:.0f} {-h*(.42+j*.13):.0f} {cx+s*w*(.74-j*.1):.0f} {-h*(.5+j*.12):.0f}' for j in range(4) for s in (-1, 1))
        frost = ''.join(f'M{x:.0f} {y:.0f}l{(x-cx)*.05+rnd.uniform(-3,3):.0f} {-rnd.uniform(4,11):.0f}' for x, y in pts for _ in range(2))
        return f'<g transform="rotate({tilt})"><path d="{body}" fill="{fill}"/><path d="{veins}" stroke="{rib}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".75"/><path d="M{cx-w*.3:.0f} 0Q{cx-w*.16:.0f} {-h*.4:.0f} {cx:.0f} {-h*.8:.0f}Q{cx+w*.16:.0f} {-h*.4:.0f} {cx+w*.3:.0f} 0Z" fill="{rib}"/><path d="{edge}" fill="none" stroke="#F7FBFB" stroke-width="5" stroke-linejoin="round"/><path d="{frost}" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></g>'
    out += leaf(0, -24, 66, 214, '#6F9460', '#CFDDC0') + leaf(0, 23, 66, 208, '#789C66', '#CFDDC0') + leaf(0, -11, 70, 240, '#8FB076', '#DFE8D0') + leaf(0, 12, 68, 234, '#9ABA7E', '#E6EDD8') + leaf(0, rnd.uniform(-3, 3), 62, 206, '#B9D097', '#F4F6EA')
    return f'<svg class="cabbage {cls}" viewBox="-150 -262 300 266" aria-hidden="true">{out}</svg>'
def rowof(seed, n, cls):
    rnd = random.Random(seed)
    return f'<div class="patch {cls}">' + ''.join(f'<i style="--r:{rnd.uniform(-9, 9):.0f}deg;--y:{rnd.uniform(-6, 10):.0f}%">{cabbage(seed * 10 + k)}</i>' for k in range(n)) + '</div>'
def larch(x, y, h, seed):
    """A bare larch, thin and open, with rime on every twig."""
    rnd = random.Random(seed); br = tw = ''; lean = rnd.uniform(-.02, .02) * h
    n = int(h / 6)
    for i in range(n):
        if rnd.random() < .12: continue
        t = i / n; s = -1 if i % 2 else 1; yy = y - h * (.2 + .77 * t); cx = x + lean * (.2 + .77 * t)
        l = (h * .17 * (1 - t) ** .75 + 4) * rnd.uniform(.5, 1.15); up = l * rnd.uniform(.02, .34)
        br += f'M{cx:.0f} {yy:.0f}q{s*l*.55:.0f} {up*.5:.0f} {s*l:.0f} {-up*.6:.0f}'
        for k in (.35, .6, .82):
            tw += f'M{cx+s*l*k:.0f} {yy+up*.12:.0f}l{s*rnd.uniform(1, 5):.0f} {rnd.uniform(.04, .1)*h**.8+3:.0f}'
    return (f'<path d="M{x-h*.012-1:.1f} {y}L{x+lean:.1f} {y-h}L{x+h*.012+1:.1f} {y}Z" fill="#5F6F77"/><path d="{br}" stroke="#7F919A" stroke-width="{h*.006+1.4:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="{br}" stroke="#fff" stroke-width="{h*.007+1:.1f}" fill="none" stroke-linecap="round" transform="translate(0 -1.8)"/><path d="{tw}" stroke="#fff" stroke-width="{h*.006+1:.1f}" stroke-linecap="round" opacity=".9"/>')
def rink():
    """The open-air rink every northern town has: boards, flags, people going round, a child on an ice sledge."""
    cx, cy, rx, ry = 1230, 752, 330, 38
    def body(c, hat, pose):
        legs = ('M1-24L-6-12L-3 0M1-24L13-14L25-13', 'M0-24L-3-12L-1 0M0-24L7-13L12-3')[pose]
        arms = ('M-3-39L-15-33L-22-37M0-39L11-37L19-43', 'M-3-38L-12-30L-17-34M1-38L9-30L15-28')[pose]
        return (f'<path d="{legs}" stroke="#34424A" stroke-width="4.6"/><path d="M-9 1H4{("M20-9L30-15", "M7-1H18")[pose]}" stroke="#74868F" stroke-width="2"/><path d="{arms}" stroke="{c}" stroke-width="4.6"/>'
                f'<path d="M-6-42Q0-46 5-41L7-20H-5Z" fill="{c}" stroke="{c}" stroke-width="2"/><circle cx="-4" cy="-50" r="5.6" fill="#F1D3BE"/><path d="M-10-51Q-9-59-3-59T3-50Z" fill="{hat}"/><circle cx="-3" cy="-60" r="2.3" fill="#fff"/><path d="M-7-44H4M3-43L13-40" stroke="{hat}" stroke-width="3.4"/>')
    sled = '<path d="M-15-6H15M-13 0H15M-11-6V0M11-6V0" stroke="#7B5745" stroke-width="3.4"/><path d="M-3-18L-13-9H-17" stroke="#34424A" stroke-width="5"/><path d="M-6-34Q0-38 5-33L6-8H-5Z" fill="#F0B429" stroke="#F0B429" stroke-width="2"/><path d="M-2-29L-11-22M-11-24L-19-2" stroke="#F0B429" stroke-width="4"/><path d="M-11-26L-20-1" stroke="#34424A" stroke-width="2"/><circle cx="-2" cy="-41" r="5.4" fill="#F1D3BE"/><path d="M-8-42Q-7-50-1-50T5-41Z" fill="#D7362B"/><circle cx="-1" cy="-51" r="2.3" fill="#fff"/>'
    who = [(.5, .86, 1, body('#D7362B', '#F0B429', 0)), (1.35, .6, .8, body('#2F62B8', '#D7362B', 1)), (2.3, .84, 1.12, body('#2E7D5B', '#EDE4D0', 0)), (3.5, .8, .92, body('#7A4C93', '#F0B429', 1)), (4.4, .62, 1.05, body('#E07A2F', '#2F62B8', 0)), (5.5, .88, .86, body('#34424A', '#D7362B', 1)), (1.95, .3, .34, sled)]
    def put(a, r, v, art):
        x, y, k = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r, .86 + .2 * math.sin(a) * r
        return y, f'<g class="sk" data-a="{a}" data-r="{r}" data-v="{v}" transform="translate({x:.0f} {y:.0f}) scale({k if math.sin(a) > 0 else -k:.2f} {k:.2f})" fill="none" stroke-linecap="round" stroke-linejoin="round">{art}</g>'
    folk = ''.join(g for _, g in sorted(put(*w) for w in who))
    arc = lambda up, d: f'M{cx-rx} {cy+d}A{rx} {ry} 0 0 {1 if up else 0} {cx+rx} {cy+d}'
    posts = lambda s: ''.join(f'M{cx+math.cos(t)*rx:.0f} {cy+s*math.sin(t)*ry:.0f}v-16' for t in (math.pi * i / 14 for i in range(15)))
    poles = [(930, 737), (1130, 716), (1330, 716), (1530, 737)]; flags = ''; tops = [(x, y - 74) for x, y in poles]
    for n, ((x1, y1), (x2, y2)) in enumerate(zip(tops, tops[1:])):
        flags += f'<path d="M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+34} {x2} {y2}" stroke="#5F6F77" stroke-width="1.8" fill="none"/>'
        for i in range(1, 11):
            t = i / 11; x = (1-t)**2*x1 + 2*t*(1-t)*(x1+x2)/2 + t*t*x2; y = (1-t)**2*y1 + 2*t*(1-t)*((y1+y2)/2+34) + t*t*y2
            flags += f'<path d="M{x-6:.0f} {y:.0f}h12l-6 13z" fill="{["#D7362B", "#F0B429", "#2F62B8", "#2E7D5B"][(i + n) % 4]}"/>'
    return (f'<g class="rink" data-o="{cx} {cy} {rx} {ry}"><path d="M0 716C300 694 560 706 800 704S1300 682 1600 694V1000H0Z" fill="#EEF3F4"/><ellipse cx="{cx}" cy="{cy+4}" rx="{rx+22}" ry="{ry+13}" fill="#fff"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#BFD8E2"/><ellipse cx="{cx-20}" cy="{cy-5}" rx="{rx*.8:.0f}" ry="{ry*.66:.0f}" fill="#D3E6ED"/>'
            '<path d="M1010 752q90 26 220 24M1070 738q120-18 260-10M1290 770q90-4 150-20M1120 758q80 10 170 2" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            '<path d="' + ''.join(f'M{x} {y}V{y-76}' for x, y in poles) + f'" stroke="#5F6F77" stroke-width="4" stroke-linecap="round"/>{flags}'
            f'<path d="{posts(-1)}" stroke="#8FA3AC" stroke-width="3"/><path d="{arc(True, -14)}" stroke="#D7362B" stroke-width="6" fill="none"/><path d="{arc(True, -7)}" stroke="#fff" stroke-width="7" fill="none"/>'
            '<path d="M1186 676H1274V706H1186Z" fill="#D7362B"/><path d="M1190 676V662M1270 676V662" stroke="#5F6F77" stroke-width="2"/><text x="1230" y="699" text-anchor="middle" font-family="\'Noto Serif SC\', serif" font-weight="900" font-size="23" letter-spacing="5" fill="#fff" lang="zh">冰场</text>'
            f'<g class="folk">{folk}</g><path d="{posts(1)}" stroke="#8FA3AC" stroke-width="3"/><path d="{arc(False, -14)}" stroke="#D7362B" stroke-width="6" fill="none"/><path d="{arc(False, -5)}" stroke="#fff" stroke-width="11" fill="none"/><path d="{arc(False, 1)}" stroke="#A9BCC5" stroke-width="2" fill="none"/></g>')
def genhe():
    """After Genhe: low hills of larch under rime, and the river that steams because it never freezes."""
    rnd = random.Random(114)
    ridge = lambda x, y, a, p: y - a * math.sin(x / 1600 * math.pi * 1.35 + p) - a * .25 * math.sin(x / 190 + p)
    hill = lambda y, a, p, c: f'<path d="M0 640' + ''.join(f'L{x} {ridge(x, y, a, p):.0f}' for x in range(0, 1601, 40)) + f'L1600 640Z" fill="{c}"/>'
    wood = lambda y, a, p, h, c, w: '<path d="' + ''.join(f'M{x} {ridge(x, y, a, p)+12:.0f}v{-rnd.uniform(.55, 1)*h:.0f}' for x in range(0, 1601, w)) + f'" stroke="{c}" stroke-width="{w*.62:.1f}" stroke-linecap="round"/>'
    near = [(1118, 604, 150), (1068, 600, 112), (1392, 606, 214), (1446, 610, 290), (1508, 606, 240), (1562, 612, 330), (1596, 604, 220), (1022, 598, 84), (1418, 604, 170), (1478, 602, 200), (1534, 606, 260)]
    logs = ''.join(f'M1176 {y}H1348' for y in range(534, 606, 9))
    win = lambda x, y: f'<path d="M{x} {y}h22v26h-22z" fill="#FFD98A"/><path d="M{x+11} {y}v26M{x} {y+12}h22" stroke="#6B4A38" stroke-width="2.5"/>'
    return ('<svg class="genhe" viewBox="0 0 1600 1000" preserveAspectRatio="xMaxYMax slice" role="img" aria-label="Genhe in winter: low hills of rimed larch, an inn on the bank with the Empire State Building in its window, a river steaming because it never freezes, and an ice rink with flags and people going round">'
            + hill(486, 34, .3, '#CBD7DC') + wood(486, 34, .3, 30, '#D9E3E7', 8) + hill(536, 26, 1.7, '#B7C6CD') + wood(536, 26, 1.7, 46, '#E3EBEE', 9) + wood(552, 24, 1.7, 40, '#F2F6F7', 11) +
            '<path d="M0 576C300 560 700 592 1000 584S1400 600 1600 590V1000H0Z" fill="#F1F5F6"/>'
            + ''.join(larch(*t, i) for i, t in enumerate(near[:2])) +
            # the inn on the bank
            f'<path d="M1322 500V462H1338V506Z" fill="#7B5A49"/><path class="smoke" d="M1330 456C1322 436 1344 424 1334 402S1352 372 1342 350" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".75"/><path d="M1176 530H1348V606H1176Z" fill="#8A6350"/><path d="{logs}" stroke="#6B4A38" stroke-width="2"/><path d="M1222 606V502L1262 466L1302 502V606Z" fill="#7B5745"/>'
            '<path d="M1238 596V520Q1238 498 1262 498T1286 520V596Z" fill="#FFD98A"/><path d="M1246 596V562H1250V546H1254V532H1258V522L1261 517V503H1263V517L1266 522V532H1270V546H1274V562H1278V596Z" fill="#6B4A38"/>'
            + win(1188, 552) + win(1314, 552) + '<path d="M1162 536Q1170 512 1190 508L1226 506L1262 462L1298 506L1336 508Q1356 512 1362 536Q1330 528 1304 530L1262 484L1220 530Q1190 528 1162 536Z" fill="#fff"/><path d="M1162 606Q1260 594 1364 606Z" fill="#fff"/>'
            + ''.join(larch(*t, i + 5) for i, t in enumerate(near[2:])) +
            '<path d="M0 640C260 606 520 612 800 626S1300 606 1600 618V720H0Z" fill="#FBFDFD"/><path d="M0 664C240 630 520 632 800 644S1290 622 1600 634V690C1300 676 1060 700 800 700S300 690 0 716Z" fill="#7F99A5"/><path d="M0 676C240 646 520 648 800 658S1290 636 1600 646V666C1300 654 1060 676 800 676S300 668 0 694Z" fill="#69858F"/>'
            '<path d="M120 668q70-12 150-10M420 664h110M690 668q80 6 170 2M980 662q80-8 150-8M1250 650h120M1440 654h90" stroke="#C6D6DC" stroke-width="3" fill="none" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.2:.0f}" fill="#F7FBFC"/><ellipse cx="{x}" cy="{y}" rx="{r*.7:.0f}" ry="{r*.12:.0f}" fill="#E1EAEE"/>' for x, y, r in ((330, 672, 40), (610, 674, 24), (905, 680, 46), (1180, 668, 30), (1410, 664, 40), (1530, 668, 20))) + rink() + '</svg>'
            '<div class="steam" aria-hidden="true">' + ''.join(f'<i style="left:{rnd.uniform(-6, 98):.0f}%;--w:{rnd.uniform(16, 34):.0f}svh;--d:{-rnd.uniform(0, 14):.1f}s;--l:{rnd.uniform(10, 17):.1f}s"></i>' for _ in range(16)) + '</div>')

SKATER = '<svg class="skater" viewBox="0 0 96 74" aria-hidden="true"><g stroke="#3B4A50" stroke-width="4.2" fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="15" r="5.5" fill="#3B4A50" stroke="none"/><path d="M27 22L46 34" stroke-width="7"/><path d="M46 34L37 48L42 64M46 34L66 38L86 30M29 24L14 33L5 29M31 24L45 18L56 12"/><path d="M42 32L58 44L40 43Z" fill="#3B4A50" stroke-width="2"/><path d="M30 67H49M80 25L92 34" stroke-width="2.2"/></g><path d="M50 68.5H96" stroke="#fff" stroke-width="2"/></svg>'

items = season(2023, 'January'); rows = []
NORTH = 't0114-1637'
for what, p in months(items):
    if what == 'month': continue
    n = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"north" if p.id == NORTH else "short" if n < 48 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
SNOW = re.search(r'河岸旅馆.*?冬日的白。', next(p for p in items if p.id == NORTH).html, re.S)[0]
page('2023-01', '北方一片苍茫 — Marginalia', '<canvas class="flakes" aria-hidden="true"></canvas>' + bar(2023, 'January') + f"""
<main>
<section class="hero">{genhe()}<h1 lang="zh">北方<br>一片苍茫</h1>{SKATER}<div class="field">{rowof(1, 13, "p1")}{rowof(2, 10, "p2")}{rowof(3, 8, "p3")}<canvas class="cover-snow" role="img" aria-label="A field of frosted cabbages under snow. Brush the snow away and it slowly comes back."></canvas></div></section>
<blockquote class="epi" lang="zh"><p>{SNOW}</p><a href="#{NORTH}">14 Jan 2023</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2023-01')}
</main>""", 'family=Noto+Serif+SC:wght@200;400;600;900&family=Noto+Serif+TC:wght@200;400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-north')

# ─── 2022 winter: the ward, drawn from their photograph; posts lie in the light the window throws on the floor ───
def duck(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><g class="duck"><path d="M-34 60C-40 20-36-26 2-30C36-32 44 0 36 26L40 60Z" fill="#FBF7E8"/><path d="M-34 60C-39 30-38 0-24-16C-30 14-18 40 0 60Z" fill="#DDD6C2"/>'
            '<path d="M8-14C22-26 38-20 42-8C34-2 22 4 10 2Z" fill="#E89A2C"/><path d="M10 2C22 4 34-2 42-8C40 4 26 12 14 10Z" fill="#BC6E16"/><path d="M-14-4q6 5 12 0" stroke="#3A3029" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')

def ward(u, title=True, box='0 0 2000 1400', fit='xMidYMin slice'):
    rnd = random.Random(36)
    dots = ''
    for i in range(9):
        for j in range(11):
            x, y = 186 + i * 27 + (j % 2) * 13, 640 + j * 29
            dots += f'<circle cx="{x}" cy="{y}" r="8"/>'
    grain = ''.join(f'M{x:.0f} {rnd.uniform(430, 700):.0f}V{rnd.uniform(800, 1190):.0f}' for x in (rnd.uniform(0, 2000) for _ in range(90)))
    trees = ''.join(f'M{x:.0f} 580V{580 - rnd.uniform(5, 17):.0f}' for x in (735 + i * 6 for i in range(115)))
    glass = 'M400 -10H664V636H400ZM735 -10H1482V666H735ZM1546 -10H1735V648H1546Z'
    words = '<g class="title" text-anchor="middle"><text x="1100" y="250">非常精彩</text><text x="1100" y="450">的一年</text></g>' if title else ''
    return f"""<svg class="ward" viewBox="{box}" preserveAspectRatio="{fit}" role="img" aria-label="A hospital bed under a pink window: a rumpled pink quilt, a blue flowered pillow, and a toy duck looking over the rail. Mountains far away.">
<defs><clipPath id="{u}g"><path d="{glass}"/></clipPath><clipPath id="{u}p"><path d="M272 592C224 620 196 700 176 760C156 850 186 940 232 948C290 956 350 950 376 930L414 900C410 860 376 850 350 800C322 750 312 670 290 622Z"/></clipPath>
<radialGradient id="{u}s" gradientUnits="userSpaceOnUse" cx="560" cy="60" r="1150"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#F6F9F5"/><stop offset="1" stop-color="#A9CBDD"/></radialGradient>
<linearGradient id="{u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101B3C"/><stop offset="1" stop-color="#3F5583"/></linearGradient>
<linearGradient id="{u}q" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0BCCB"/><stop offset=".45" stop-color="#D58DA3"/><stop offset="1" stop-color="#B56F88"/></linearGradient>
<linearGradient id="{u}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B78B70"/><stop offset="1" stop-color="#94694F"/></linearGradient>
<linearGradient id="{u}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A7A66"/><stop offset="1" stop-color="#6E6152"/></linearGradient></defs>
<path d="M0 -10H2000V500H0Z" fill="#DCC6C3"/><path d="M0 420H2000V1200H0Z" fill="url(#{u}w)"/><path d="{grain}" stroke="#7E573F" stroke-width="2" opacity=".17"/><path d="M0 420H2000M478 700V1200M1172 700V1200" stroke="#7A5540" stroke-width="3" opacity=".6"/><path d="M0 1190H2000V1410H0Z" fill="url(#{u}f)"/>
<path d="M280 -10H1850V728H280Z" fill="#EFE6E2"/><path d="M335 -10H1800V694H335Z" fill="#B9637C"/><path d="M335 694V-10H352V676H1786V-10H1800V694Z" fill="#96465F"/>
<g clip-path="url(#{u}g)"><path d="M380 -10H1760V700H380Z" fill="url(#{u}s)"/><path d="M930 580L1040 500 1110 482 1170 490 1250 474 1330 464 1400 470 1482 500 1560 480 1640 510 1760 490V600H930Z" fill="#8FB0BC" opacity=".55"/><path d="M380 580H1760V700H380Z" fill="#8FA9A2"/><path d="{trees}M400 580V566M440 580V560M470 580V564" stroke="#7E9A95" stroke-width="5"/><path d="M380 620H1760M380 648H1760" stroke="#B7CBC2" stroke-width="7" opacity=".6"/>
<g class="nightsky"><path d="M380 -10H1760V700H380Z" fill="url(#{u}n)"/><circle cx="532" cy="210" r="150" fill="#DCE6FF" opacity=".13"/><circle cx="532" cy="210" r="56" fill="#F7F5E6"/><path d="M930 580L1040 500 1110 482 1170 490 1250 474 1330 464 1400 470 1482 500 1560 480 1640 510 1760 490V600H930Z" fill="#26375F"/><path d="M380 576H1760V700H380Z" fill="#17233F"/><g fill="#F5D58A"><circle cx="430" cy="572" r="3"/><circle cx="470" cy="574" r="3"/><circle cx="600" cy="572" r="3"/><circle cx="880" cy="574" r="3"/><circle cx="1620" cy="573" r="3"/></g></g>
<path d="M1640 660L1700 -10H1735V660Z" fill="#4F5B5B"/>{words}<g class="blind"><path d="M380 -720H1760V-14H380Z" fill="#CDBFAE"/><path d="{''.join(f'M380 {y}H1760' for y in range(-690, -20, 48))}" stroke="#B4A592" stroke-width="3"/><path d="M380 -30H1760V-10H380Z" fill="#8F8272"/></g></g>
<path d="{glass}" fill="none" stroke="#2B2A2E" stroke-width="7"/><path d="M688 180h18v70h-14l-32 16 22-34z M1540 250h18v62h-6l6 24-12-20z" fill="#2B2A2E"/>
<g fill="none" stroke="#5A4A4A" stroke-width="4"><ellipse cx="1000" cy="690" rx="15" ry="9"/><ellipse cx="1036" cy="690" rx="15" ry="9"/><path d="M1015 688h6M985 688l-4 8M1051 688l8 7"/></g>
<g class="frame" fill="none" stroke="#CFC8B6" stroke-linecap="round"><path d="M470 1160V1420M1552 1100V1300M520 1210H1240M600 1246H1240M1240 1246L1550 1130" stroke-width="22"/><path d="M200 1160H1500" stroke-width="34" stroke="#BDB5A2"/><path d="M1552 1230L1660 1276" stroke-width="16"/></g><path d="M896 1186h50l10 68h-54z" fill="#B3202E"/><g><ellipse cx="1553" cy="1346" rx="33" ry="52" fill="#4B5452"/><ellipse cx="1546" cy="1346" rx="15" ry="50" fill="#DAD3C2"/><ellipse cx="463" cy="1462" rx="42" ry="54" fill="#4B5452"/></g>
<path d="M172 1080C176 1030 210 1020 260 1022H1900V1090L560 1150C420 1160 240 1160 190 1130Z" fill="#C98499"/><path d="M172 1080C180 1120 420 1130 560 1118L1900 1060V1090L560 1150C420 1160 240 1160 190 1130Z" fill="#A8637A"/>
<path d="M200 1142H160Q128 1142 122 1110L98 820Q96 740 170 728L200 722V778Q160 790 164 850Z" fill="#DDD6C5"/><path d="M118 1140H160V1236H118Z" fill="#C9C1AE"/><ellipse cx="140" cy="1262" rx="60" ry="28" fill="#5A605C"/>
<path d="M174 984C220 950 420 850 500 856C540 862 520 920 470 950L350 1026C270 1030 190 1020 174 984Z" fill="#D9D3BC"/><path d="M200 1000L480 880M240 1022L510 896M250 960L330 1026M340 912L420 976M420 872L480 940" stroke="#54705A" stroke-width="8" opacity=".75" fill="none"/>
<g clip-path="url(#{u}p)"><path d="M150 580H420V960H150Z" fill="#34496A"/><g fill="none" stroke="#EDE3C4" stroke-width="5" stroke-dasharray="4 3">{dots}</g><path d="M150 580L250 600C200 760 180 860 240 960H150Z" fill="#1E2C45" opacity=".45"/></g>
<path d="M520 862C560 846 620 850 660 870V930H520Z" fill="#E7A9BB"/>{duck(506, 926, 1.06)}
<path d="M352 1040C340 990 356 900 366 872C376 836 400 826 440 824L600 822V852L450 856C410 858 396 880 392 910C388 950 410 962 450 960C520 956 560 930 640 906L900 1000L1040 1044L700 1070C660 1072 640 1054 610 1052L400 1066C370 1066 358 1060 352 1040Z" fill="#E3DCCB"/><path d="M352 1040C358 1060 370 1066 400 1066L610 1052C640 1054 660 1072 700 1070L1040 1044 980 1028 700 1046C660 1046 640 1034 610 1030L400 1042C376 1044 362 1036 354 1010Z" fill="#BFB7A3"/>
<path d="M584 806C590 764 640 752 700 754L790 747 802 784C880 776 960 802 1060 786C1150 780 1230 800 1310 785L1364 790C1410 750 1440 690 1500 676C1600 668 1740 700 1830 726C1890 756 1896 830 1912 890C1926 950 1972 1000 1968 1040C1962 1070 1940 1090 1916 1078C1880 1100 1830 1106 1780 1098C1640 1070 1500 1076 1400 1056C1240 1030 1100 1050 950 1034C880 1020 800 990 740 968C690 946 668 906 640 890C600 866 578 840 584 806Z" fill="url(#{u}q)"/>
<path d="M1364 790C1410 750 1440 690 1500 676C1600 668 1740 700 1830 726C1870 746 1880 780 1886 812C1800 800 1720 830 1560 856C1500 820 1440 796 1364 790Z" fill="#FBE1E8"/><path class="lit" d="M700 754L790 747 802 784C880 776 960 802 1060 786C1150 780 1230 800 1310 785L1364 790C1440 800 1500 826 1560 862C1400 812 1200 812 1040 816C900 818 760 800 640 800Z" fill="#F9D3DE" opacity=".8"/>
<g fill="none" stroke="#9C566F" stroke-width="5" stroke-linecap="round" opacity=".55"><path d="M802 784C830 860 800 920 830 976M650 800C690 850 700 900 780 960M960 806C940 880 990 950 960 1020M1110 800C1130 860 1100 920 1150 1020M1300 800C1330 880 1420 950 1450 1040M1460 830C1540 900 1650 960 1700 1070M1620 870C1700 900 1800 960 1850 1080M1790 840C1830 900 1870 960 1900 1060"/><path d="M1480 740C1560 720 1640 730 1700 760M1440 780C1540 760 1640 770 1740 800" stroke="#D592A6"/></g>
<path class="dim" fill-rule="evenodd" d="M-10 -10H2010V1420H-10ZM400 -10V636H664V-10ZM735 -10V666H1482V-10ZM1546 -10V648H1735V-10Z" fill="#2C3A6B"/>
</svg>"""

def arm():
    """Their idea: little red flowers growing out of the wounds. The wounds are closed, pale lines; the flowers do the talking."""
    rnd = random.Random(127); top = lambda x: 92 + (x - 240) * .098; low = lambda x: 566 - (x - 240) * .108
    lines = stems = blooms = ''; got = []
    for i in range(17):
        x = 352 + i * 43 + rnd.uniform(-9, 9); a, z = top(x), low(x); y0 = a + (z - a) * rnd.uniform(.1, .3); y1 = a + (z - a) * rnd.uniform(.7, .93); lean = rnd.uniform(14, 44)
        at = lambda t: (x + lean * (t - .5) + 9 * math.sin(math.pi * t), y0 + (y1 - y0) * t)
        (xa, ya), (xm, ym), (xb, yb) = at(0), at(.5), at(1)
        lines += f'M{xa:.0f} {ya:.0f}Q{2*xm-(xa+xb)/2:.0f} {ym:.0f} {xb:.0f} {yb:.0f}'
        n = rnd.choice([7, 8, 8, 9])
        for k in range(n):
            fx, fy = at((k + rnd.uniform(.15, .85)) / n); h, bend = rnd.uniform(16, 44), rnd.uniform(-20, 20)
            got.append((fy, fx, h, bend, rnd.uniform(.62, 1.18), rnd.uniform(0, 72), (x - 340) / 720 * 2.6 + rnd.uniform(0, .8), rnd.choice(['#E3262E', '#D3182A', '#F0413C', '#C41226'])))
    for y, x, h, bend, k, turn, d, c in sorted(got):
        tx, ty = x + bend, y - h
        petals = ''.join(f'<ellipse cy="-10.5" rx="8" ry="10" transform="rotate({j*72})"/>' for j in range(5))
        blooms += (f'<g class="sprig" style="--d:{d:.2f}s;transform-origin:{x:.0f}px {y:.0f}px"><path d="M{x:.0f} {y:.0f}Q{x+bend*.1:.0f} {y-h*.6:.0f} {tx:.0f} {ty:.0f}" stroke="#4E7A45" stroke-width="3" fill="none"/><path d="M{x+bend*.2:.0f} {y-h*.42:.0f}q{12 if bend < 0 else -12} -10 {17 if bend < 0 else -17} -3q{-7 if bend < 0 else 7} 8 {-17 if bend < 0 else 17} 3Z" fill="#6A9A57"/>'
                   f'<g transform="translate({tx:.0f} {ty:.0f}) rotate({turn:.0f}) scale({k:.2f})"><g fill="{c}" stroke="#A30F20" stroke-width=".8">{petals}</g><circle r="4.6" fill="#F6C443"/></g></g>')
    holes = ''.join(f'<ellipse cx="{1168+2*math.sin(j)}" cy="{y}" rx="9" ry="10"/>' for j, y in enumerate((330, 372, 412, 448)))
    stripes = ''.join(f'M-10 {y}C100 {y-6} 190 {y+4} 262 {y+6}' for y in range(64, 600, 46))
    return f"""<svg class="arm" viewBox="0 0 1600 640" role="img" aria-label="A forearm in a striped hospital sleeve with a blue wristband. Small red flowers grow along the healed lines on the skin.">
<defs><linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DCC9"/><stop offset=".6" stop-color="#EBC5AE"/><stop offset="1" stop-color="#CF9D86"/></linearGradient></defs>
<path d="M200 88C520 118 860 158 1110 178C1210 186 1270 150 1360 120C1440 94 1540 84 1610 82V566C1500 566 1400 556 1320 516C1260 486 1200 462 1110 472C820 504 520 540 200 572Z" fill="url(#skin)"/>
<path d="M1300 160C1380 200 1420 270 1430 350M1236 470C1250 400 1300 330 1380 300M1218 196q12 60 4 120" stroke="#C48F79" stroke-width="4" fill="none" stroke-linecap="round" opacity=".65"/>
<path d="{lines}" stroke="#C98078" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>{blooms}
<path d="M1122 172C1150 178 1186 180 1214 178C1232 270 1232 380 1212 470C1184 462 1152 462 1122 468C1138 370 1138 270 1122 172Z" fill="#1F6FD6"/><path d="M1122 172C1150 178 1186 180 1214 178L1219 208C1190 212 1154 210 1127 204Z" fill="#FBFAF5"/><path d="M1130 224C1158 230 1192 230 1222 226L1227 300C1194 304 1162 304 1135 300Z" fill="#4E92E6"/><g fill="#A9CBF3"><circle cx="1179" cy="246" r="15"/><circle cx="1181" cy="280" r="15"/></g><g fill="#D9A58F" stroke="#134C98" stroke-width="3">{holes}</g>
<path d="M-10 40C90 34 190 52 262 66C276 230 276 420 262 592C180 606 90 626 -10 622Z" fill="#F4F1F6"/><path d="{stripes}" stroke="#8C78B8" stroke-width="7" fill="none"/><path d="M240 60C252 230 252 420 240 596L262 592C276 420 276 230 262 66Z" fill="#8C78B8"/></svg>"""

items = season(2021, 'December'); rows = []
YEAR = 't1231-1821'
def light(clock):
    h = int(clock[:2]); return 'night' if h < 6 or h >= 20 else 'dawn' if h < 9 else 'day' if h < 16 else 'dusk'
def bands(p):
    """The list of 31 December, whole: every stay is a wristband; the operation that never happened is a band nobody fastened."""
    m = re.fullmatch(r'<p>(.*)</p>', p.html.strip(), re.S); lines = [x.strip() for x in re.split(r'<br\s*/?>', m[1])]
    assert len(lines) == 10, lines
    out = f'<p class="yr">{lines[0]}</p>'
    for k, x in enumerate(lines[1:-1]):
        out += f'<p class="band{" open" if "封城" in x else ""}" style="--r:{[-1.6, 1, -.6, 1.8, -1.2, .7, -1.8, 1.2][k]}deg;--x:{[0, 9, 3, 14, 6, 1, 8, 12][k]}%"><i></i><span>{x}</span><u></u></p>'
    return out + f'<p class="wow">{lines[-1]}</p>'
for what, p in months(items):
    if what == 'month':
        continue
    if p.id == YEAR:
        rows.append(f'<article class="post year" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{bands(p)}</div></article>')
        continue
    q = len(b.plain(p.html))
    rows.append(f'<article class="post k-{p.kind} {"short" if q < 48 else "long" if q > 230 else "mid"} s{len(rows) % 4} {light(p.clock)}" id="{p.id}"><i class="pl"></i><i class="pm"></i><i class="pr"></i><div class="in"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>')
WANT = next(p for p in items if p.id == 't1217-2300')
page('2021-12', '非常精彩的一年 — Marginalia', bar(2021, 'December') + f"""
<main>
<section class="hero"><h1 class="sr" lang="zh">非常精彩的一年</h1><div class="room">{ward("wd")}<button class="cord" aria-label="Pull the blind cord"><svg viewBox="0 0 60 720" aria-hidden="true"><path d="M20 0V660Q20 700 34 700T48 660V0" fill="none" stroke="#F3ECDD" stroke-width="6" stroke-dasharray="1 9" stroke-linecap="round"/></svg></button></div></section>
<section class="grow">{arm()}<blockquote class="epi" lang="zh-Hant">{WANT.html}<a href="#{WANT.id}">17 Dec 2021</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2021-12')}
</main>""", 'family=ZCOOL+XiaoWei&family=Noto+Serif+SC:wght@400;500;900&family=Noto+Serif+TC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-ward')

# ─── 2025 summer: their room, drawn from a photograph. The wind blows hard at the top of the page and has almost stopped by the end ───
def starry():
    """The postcard on the desk: Van Gogh, 1889."""
    swirl = ''.join(f'<path d="{d}"/>' for d in ('M1106 1052C1130 1034 1150 1040 1166 1054S1206 1078 1214 1056 1190 1030 1180 1050 1200 1074 1232 1066 1270 1068 1284 1074', 'M1106 1066C1134 1050 1150 1056 1166 1070S1216 1090 1228 1070', 'M1106 1030C1140 1016 1170 1024 1196 1028S1250 1046 1284 1056', 'M1140 1088C1180 1080 1230 1092 1284 1086'))
    stars = ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#E9D257"/><circle cx="{x}" cy="{y}" r="{q*1.9}" fill="none" stroke="#C9D7B8" stroke-width="2" stroke-dasharray="5 4"/>' for x, y, q in ((1122, 1030, 4), (1158, 1024, 4), (1196, 1022, 5), (1226, 1040, 4), (1152, 1078, 5), (1266, 1040, 13)))
    return (f'<path d="M1070 986L1322 990 1318 1182 1066 1178Z" fill="#F3EFE6"/><path d="M1103 1012H1286V1157H1103Z" fill="#33558F"/><g fill="none" stroke="#9FBBD6" stroke-width="4" stroke-linecap="round">{swirl}</g>{stars}'
            '<path d="M1103 1120C1150 1100 1190 1124 1230 1106S1270 1092 1286 1096V1157H1103Z" fill="#26406E"/><path d="M1180 1140h8v-16l5-12 5 12v18h40v15h-60z" fill="#4E6A74"/><path d="M1118 1157C1112 1120 1130 1090 1138 1030C1150 1080 1160 1120 1160 1157Z" fill="#1E2A22"/>')

def fox(x, y, k=1):
    """Their little fox: a plush head on a crinkled russet cloth. It matters; it stays in every crop of the room."""
    return f"""<g class="fox-at"><g transform="translate({x} {y}) scale({k})"><g class="fox">
<g class="cloth"><path d="M-26 34C-58 62-82 98-74 122C-66 134-46 128-34 114C-44 150-52 196-34 216C-14 228 4 206 22 214C44 222 62 206 78 190C92 176 86 140 76 112C92 124 106 118 104 102C98 76 62 50 34 34Z" fill="#B9532F"/><path d="M-34 114C-20 98-10 74-8 46M76 112C62 96 46 76 32 50M-14 214C-16 170-8 120 4 60M22 214C26 170 24 120 16 62M54 204C54 160 44 110 26 60" stroke="#8C3719" stroke-width="4" fill="none" stroke-linecap="round" opacity=".75"/><path d="M-26 34C-58 62-82 98-74 122C-62 100-40 74-12 50ZM-30 200C-10 206 0 190 20 198S58 190 80 170" stroke="#DB7A4E" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/><path d="M-74 122C-66 134-46 128-34 114C-44 104-62 104-74 122Z" fill="#F4E8D6"/><path d="M76 112C92 124 106 118 104 102C96 94 82 98 76 112Z" fill="#F4E8D6"/></g>
<g class="head" transform="rotate(-9)"><path d="M-40-26C-54-58-46-78-34-76C-20-72-8-56-6-40Z" fill="#C4602F"/><path d="M-36-34C-44-54-40-66-34-66C-26-62-18-52-16-42Z" fill="#F6E3CC"/><path d="M20-42C26-66 44-82 56-76C66-68 60-38 46-18Z" fill="#C4602F"/><path d="M28-40C34-56 44-68 52-66C56-58 50-40 42-28Z" fill="#F6E3CC"/>
<path d="M4-50C40-52 60-26 58 2C56 32 34 46 4 46C-30 46-52 32-54 4C-56-24-32-50 4-50Z" fill="#D06C38"/><path d="M-54 6C-46-6-30-8-18 4C-12 10-4 10 2 4C16-10 44-10 58 2C56 32 34 46 4 46C-30 46-52 30-54 6Z" fill="#FBF3E6"/><path d="M-8-50C-2-34-2-14-8 2C-4 8 0 6 4 2C0-14 4-34 14-49Z" fill="#E08A54" opacity=".7"/>
<ellipse cx="-8" cy="12" rx="9" ry="6.5" fill="#241A17"/><ellipse cx="-11" cy="10" rx="3" ry="1.8" fill="#8A7A74"/><path d="M-8 19V25M-8 25Q-15 31-21 27M-8 25Q0 31 7 26" stroke="#241A17" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="-29" cy="-6" r="5" fill="#241A17"/><circle cx="20" cy="-6" r="5" fill="#241A17"/><circle cx="-30.5" cy="-7.5" r="1.5" fill="#fff"/><circle cx="18.5" cy="-7.5" r="1.5" fill="#fff"/></g></g></g></g>"""

def study(u, title=True, box='-900 60 2400 1640', fit='xMidYMin slice'):
    rnd = random.Random(712)
    slats = ''.join(f'M-900 {y}H1004' for y in range(136, 486, 17)); cords = ''.join(f'<path d="M{x} 128V486" stroke="#FBF8EC" stroke-width="4" stroke-dasharray="11 5"/><path d="M{x-10} 470q20 8 0 14t18 10" stroke="#EFEADB" stroke-width="3" fill="none"/>' for x in (-805, -465, -122, 219, 560, 897))
    ridge = 'M-900 748L-700 730 -520 742 -330 726 -120 744 60 738 230 726 420 720 640 724 820 730 1010 724'
    wood = ''.join(f'M{x:.0f} {y:.0f}l{rnd.uniform(-8, 8):.0f} {-rnd.uniform(5, 15):.0f}' for x, y in ((rnd.uniform(-900, 1000), rnd.uniform(740, 940)) for _ in range(520)))
    town = ''.join(f'<path d="M{x:.0f} {y:.0f}h{w:.0f}v{h:.0f}h{-w:.0f}z" fill="{c}"/>' for x, y, w, h, c in sorted(((rnd.uniform(-900, 990), rnd.uniform(905, 1062), rnd.uniform(9, 34), rnd.uniform(6, 15), rnd.choice(['#C9D3E4', '#DDE2EA', '#A9B8D3', '#C7B8B4', '#8FA3C6'])) for _ in range(230)), key=lambda t: t[1]))
    grill = ''.join(f'M{a} {y}H{z}' for y in range(1312, 1366, 11) for a, z in ((-880, -40), (0, 410))) + ''.join(f'M{a} {y}H{z}' for y in range(1396, 1546, 12) for a, z in ((-880, -40), (0, 320)))
    words = '<text class="title" x="-100" y="418" text-anchor="middle">风声小了很多</text>' if title else ''
    bottle = lambda x, y, w, h, c, cap: f'<path d="M{x} {y+16}q0-12 {w*.16:.0f}-14h{w*.68:.0f}q{w*.16:.0f} 2 {w*.16:.0f} 14V{y+h}H{x}Z" fill="{c}"/><path d="M{x+w*.1:.0f} {y-14}h{w*.8:.0f}v18h{-w*.8:.0f}z" fill="{cap}"/>'
    return f"""<svg class="study" viewBox="{box}" preserveAspectRatio="{fit}" role="img" aria-label="A room in the afternoon: a half-lowered blind, blue hills and a small town outside, a black lamp, a red desk with papers, books and a Starry Night postcard, a wooden chair, a pillow on the bed.">
<defs><linearGradient id="{u}w" x1="0" x2="1"><stop offset="0" stop-color="#D6C8A9"/><stop offset="1" stop-color="#A99776"/></linearGradient><linearGradient id="{u}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9DBE8"/><stop offset="1" stop-color="#FBF6E2"/></linearGradient><linearGradient id="{u}h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E86BE"/><stop offset=".55" stop-color="#8CA2D2"/><stop offset="1" stop-color="#C3CEE4"/></linearGradient><linearGradient id="{u}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDB9AA"/><stop offset="1" stop-color="#E4E1D3"/></linearGradient><linearGradient id="{u}d" x1="0" x2="1"><stop offset="0" stop-color="#C4626A"/><stop offset="1" stop-color="#8E3C44"/></linearGradient><clipPath id="{u}o"><path d="M-910 108H1006V1100H-910Z"/></clipPath></defs>
<path d="M-900 40H1500V1720H-900Z" fill="url(#{u}w)"/><path d="M-900 40H1500V66L-900 72Z" fill="#EBE4D1"/><path d="M1030 72C1200 400 1180 900 1040 1180H1500V68Z" fill="#8F7E60" opacity=".2"/>
<path d="M-910 104H1020V1120H-910Z" fill="#F4F0E4"/>
<g clip-path="url(#{u}o)"><path d="M-910 400H1010V760H-910Z" fill="url(#{u}s)"/><path d="M-900 560C-500 540-200 590 200 566S700 590 1010 560M-900 640C-560 660-100 620 260 646S760 626 1010 650M-300 690C0 676 300 700 640 684" stroke="#FFFFFF" stroke-width="13" opacity=".7" fill="none"/>
<path d="{ridge}V1100H-900Z" fill="url(#{u}h)"/><path d="M-900 860C-600 800-300 850 0 822S600 800 1010 842V1100H-900Z" fill="#9DB0D8" opacity=".5"/><path d="{wood}" stroke="#5670AC" stroke-width="3" opacity=".4"/>{town}<path d="M788 1062V1010l8-34 8 34v52z" fill="#EDF0F2"/><g fill="#DCE3EC" stroke="#9FB0CB" stroke-width="3"><path d="M-6 984H66V1072H-6ZM78 990H158V1072H78Z"/><path d="M12 984V1072M30 984V1072M48 984V1072M98 990V1072M118 990V1072M138 990V1072"/></g></g>
<g fill="#2B2723"><path d="M-900 1066H1006V1096H-900Z"/><path d="M642 480H682V1070H642Z"/><path d="M984 480H1006V1096H984Z"/><path d="M-264 480H-224V1070H-264Z"/></g><path d="M656 490V1066M-250 490V1066" stroke="#6A625A" stroke-width="5"/><path d="M-900 1098H1014V1118H-900Z" fill="#E9E3D3"/><path d="M-900 1116H1014" stroke="#3A332B" stroke-width="5"/>
<g><circle cx="104" cy="1089" r="10" fill="#A6743C"/><path d="M95 1084q9-11 18 0z" fill="#6E4A24"/><circle cx="150" cy="1091" r="9" fill="#B98446"/><path d="M141 1087q9-10 18 0zM149 1078l3-6 3 1-2 7z" fill="#6E4A24"/></g>
<g class="blind"><path d="M-900 118H1004V494H-900Z" fill="url(#{u}b)"/><path d="M734 250H816V478H734Z" fill="#8D897B" opacity=".45"/>{words}<path d="{slats}" stroke="#8F8B7C" stroke-width="3.4" opacity=".75"/><path d="{slats}" stroke="#F7F4E8" stroke-width="3" transform="translate(0 4)" opacity=".8"/>{cords}<path d="M-900 484H1004V506H-900Z" fill="#CFCBBB"/><path d="M-900 502H1004" stroke="#6F6B5E" stroke-width="5"/></g>
<path d="M-900 106H1012V130H-900Z" fill="#E6E2D4"/><path d="M-900 131H1012" stroke="#8F8B7C" stroke-width="3"/>
<g class="pull" fill="none" stroke="#F6F0D4" stroke-width="4"><path d="M946 130C950 500 932 820 938 1096"/><path d="M956 130C950 520 946 830 942 1092"/><path d="M932 1096h14l5 26h-22z" fill="#F6F0D4"/></g>
<path d="M-900 1180H1066V1212H-900Z" fill="#D9CBA8"/><path d="M-900 1212H1340" stroke="#8C7B5C" stroke-width="4"/><path d="M455 1138H517V1226H455Z" fill="#A99B84" stroke="#6F624E" stroke-width="3"/><path d="M473 1160h26v44h-26z" fill="#F1EBDA"/><path d="M484 1186C500 1240 540 1256 590 1268" stroke="#F4EFE0" stroke-width="7" fill="none"/>
<path d="M-900 1276H446L404 1400V1562H-900Z" fill="#D8CEB4"/><path d="M-900 1276H446L436 1302H-900Z" fill="#EFE7CF"/><path d="{grill}" stroke="#5E5747" stroke-width="5"/><path d="M-20 1300V1560" stroke="#9C9076" stroke-width="5"/><path d="M336 1470h70v44h-70z" fill="#C9BD9E" stroke="#7F745C" stroke-width="3"/><circle cx="356" cy="1492" r="14" fill="#8C8068"/><circle cx="388" cy="1492" r="14" fill="#8C8068"/>
<path d="M22 1216h74v62H22z" fill="#C93A56"/><path d="M22 1216l10-6h72l-8 6z" fill="#E66A80"/><circle cx="58" cy="1248" r="14" fill="#5A1826"/><path d="M100 1276C104 1240 140 1232 170 1240S226 1236 232 1262L222 1278Z" fill="#E8E8E4" opacity=".9"/>
<path d="M-900 1562H1500V1720H-900Z" fill="#5E564A"/><path d="M-900 1562H404V1590H-900Z" fill="#4A4338"/>
<path d="M1340 1164H1500V1420H1340Z" fill="#EDE8DA"/><path d="M1368 1190H1500V1420H1368Z" fill="#6F6550"/><path d="M1404 1420V1290q4-18 14-24v-50h20v50q12 8 14 24v130zM1470 1420V1280q6-20 16-26v-50h14v216z" fill="#1F3A2A"/><path d="M1416 1216h24v34h-24z" fill="#C9A23A"/><path d="M1364 1160l80-10 34 28-86 10z" fill="#4C4844"/>
{starry()}
<path d="M420 1384H1424V1720H420Z" fill="#4A1F24"/><path d="M1116 1386H1398V1500H1116Z" fill="#6E3036"/><path d="M1210 1444h96v24h-96z" fill="#1E1210" stroke="#E9E4DA" stroke-width="5"/>
<path d="M456 1270H1340L1426 1366H408Z" fill="url(#{u}d)"/><path d="M456 1270H1060L1140 1366H408Z" fill="#E89A92" opacity=".45"/><path d="M408 1366H1426V1388H408Z" fill="#6A2B31"/>
<path d="M980 1240L1112 1238 1124 1300 986 1302Z" fill="#B9483A"/><path d="M986 1262h136v30H990z" fill="#EFE3C6"/><path d="M978 1206h120v54H980z" fill="#EFE8CB"/><path d="M976 1204l122 4 2 30-120-2z" fill="#B9CC2E"/>
<path d="M1112 1160l26 82h10l-28-86zM1160 1156l22 84h9l-20-86zM1230 1160l24 80h10l-26-84zM1268 1158l24 80h9l-24-82z" fill="#1D1B1A"/>
{bottle(1166, 1226, 46, 74, '#F4F1E8', '#FFFFFF')}{bottle(1232, 1226, 44, 74, '#E4E8E6', '#FFFFFF')}{bottle(1282, 1196, 56, 106, '#2E9A4C', '#7ED03A')}<path d="M1176 1254h30v32h-30z" fill="#7F92A8"/><path d="M1284 1210h72v108h-72z" fill="#EAF2F0" opacity=".42" stroke="#F8FBFA" stroke-width="3"/>
<path d="M1146 1290C1140 1250 1150 1220 1172 1184L1168 1296Z" fill="#E8642C"/><path d="M1224 1290l60 36-6 20-60-36z" fill="#F0B429"/>
<path d="M852 1262C858 1234 886 1220 896 1176L946 1196C920 1206 916 1216 938 1226L936 1290 866 1298Z" fill="#CFE6A4"/><path d="M896 1176L946 1196C920 1206 916 1216 922 1224L890 1222Z" fill="#FFF7C9"/><path d="M898 1292q22-14 44 0v24q-22 12-44 0z" fill="#5A4030"/><ellipse cx="920" cy="1292" rx="22" ry="9" fill="#A98A64"/>
<g class="sheet a"><path d="M486 1282C560 1262 640 1258 732 1272L618 1312C570 1308 530 1296 486 1282Z" fill="#FFFDF4"/><path d="M536 1286l110-14M556 1294l106-14" stroke="#9FA9BC" stroke-width="3"/></g><g class="sheet b"><path d="M672 1278L830 1270 834 1316 664 1322Z" fill="#FFFFFF"/><path d="M690 1290l120-6M688 1300l126-6M686 1310l90-4" stroke="#9FA9BC" stroke-width="3"/></g><path d="M696 1332C740 1318 820 1312 890 1322L884 1344H704Z" fill="#EBC98B"/>
<g><path d="M544 1334L566 1332 572 1720H550ZM884 1332L905 1330V1720H884Z" fill="#C98A45"/><path d="M566 1520H884V1682H566Z" fill="#5C2A2C"/><path d="M564 1344C660 1336 800 1336 884 1342V1390C800 1384 660 1386 566 1394ZM566 1408C640 1400 680 1416 726 1414S820 1398 884 1402V1446C820 1448 780 1460 726 1460S620 1452 566 1454ZM566 1470C640 1462 680 1478 726 1476S820 1460 884 1464V1510H566Z" fill="#E0A45C"/><path d="M564 1344C660 1336 800 1336 884 1342V1354C800 1350 660 1350 566 1358ZM566 1408C640 1400 680 1416 726 1414S820 1398 884 1402V1412C820 1410 780 1426 726 1426S640 1412 566 1420Z" fill="#F7CF8C"/><path d="M566 1682H884V1720H566Z" fill="#D2924C"/></g>
<path d="M806 1636C846 1590 866 1530 900 1510C1040 1470 1300 1456 1500 1476V1720H920C890 1690 880 1650 860 1622Z" fill="#CDB68E"/><path d="M900 1510C1040 1470 1300 1456 1500 1476V1500C1300 1484 1060 1500 914 1546Z" fill="#E8D5AF"/><path d="M806 1636C846 1590 866 1530 900 1510L884 1580 860 1622Z" fill="#F6E3BC"/><path d="M960 1570C1040 1620 1060 1680 1066 1720M1150 1540C1200 1600 1290 1640 1330 1720" stroke="#A48C64" stroke-width="5" fill="none" opacity=".6"/>
{fox(1354, 1338, 1.3) if title else fox(640, 1246, .95)}
<path d="M1500 824L1430 884Q1460 912 1500 914Z" fill="#8F8874" opacity=".85"/>
<g class="lamp"><path d="M302 950L324 950 306 1720H284Z" fill="#1D1C1D"/><path d="M116 1010L590 874" stroke="#1D1C1D" stroke-width="14" stroke-linecap="round"/><circle cx="313" cy="951" r="17" fill="#2A292B"/><path d="M604 816l14-4 6 18-14 4z" fill="#1D1C1D"/><path d="M584 842C598 824 628 814 648 822L706 940C690 966 634 982 602 974Z" fill="#252426"/><path d="M640 820L648 822 706 940C700 950 688 958 672 964Z" fill="#4A494C"/></g>
</svg>"""

items = season(2025, 'July'); rows = []; rnd = random.Random(2312)
STOP = next(p for p in items if p.id == 't0710-2312')
LULL = re.search(r'我现在觉得，风不会彻底停下.*?几乎停下过。', STOP.html)[0]
for p in items:
    t = b.plain(p.html); q = len(t); pic = '<img' in p.html or '<video' in p.html
    size = 'long' if q > 230 else 'mid' if q > 70 or (pic and q > 24) else 'short'
    rows.append(f'<article class="post k-{p.kind} {size}{" windy" if "风" in t or "風" in t else ""}" id="{p.id}" style="--r:{rnd.choice([-1, 1]) * rnd.uniform(1.4, 4.2):.1f}deg;--t:{rnd.uniform(1.7, 3.1):.2f}s;--y:{rnd.uniform(0, 3.4):.1f}rem"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2025-07', '风声小了很多 — Marginalia', '<canvas class="air" aria-hidden="true"></canvas>' + bar(2025, 'July') + f"""
<button class="hear" aria-pressed="false">Hear the wind</button>
<main>
<section class="hero"><h1 class="sr" lang="zh">风声小了很多</h1><div class="room">{study("st")}</div></section>
<blockquote class="epi" lang="zh">{LULL}<a href="#{STOP.id}">10 Jul 2025</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<div class="rest-fox"><svg viewBox="-90 -90 210 312" role="img" aria-label="The little plush fox, sitting still.">{fox(0, 0)}</svg></div>
{turn('2025-07')}
</main>""", 'family=Noto+Serif+SC:wght@400;500;900&family=Noto+Serif+TC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-breeze')

# ─── March 2025: three corridors, backwards. May 2025: one fishing line to the bottom of the lake ───
import mar25 as hall, may25 as pond
def plain_rows(items):
    return [f'<article class="post k-{p.kind}{" short" if len(b.plain(p.html)) < 60 and "<img" not in p.html else ""}" id="{p.id}"><div class="said" lang="{p.lang}">{said(p)}</div><p class="meta">{when(p)}</p></article>' for p in items]
items = season(2025, 'March'); HALL = next(p for p in items if p.id == 't0320-1434').html
assert '难怪天空要叫天空' in HALL and '逆行一百步。' in HALL
page('2025-03', '难怪天空要叫天空 — Marginalia', bar(2025, 'March') + f"""
<canvas class="hall3" role="img" aria-label="A window with a wire lattice and an empty sky, at the end of three corridors"></canvas>
<main>
<section class="hero"><h1 lang="zh">难怪天空要叫天空</h1></section>
<blockquote class="epi" lang="zh"><p>逆行一百步。</p><a href="#t0320-1434">20 Mar 2025</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="far3" aria-hidden="true"></div>
{turn('2025-03')}
</main>""", 'family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-hall')

items = season(2025, 'May')
assert '捕鱼大师' in next(p for p in items if p.id == 't0530-1345').html and '我迟早有一天要在查尔斯河钓鱼。' in next(p for p in items if p.id == 't0530-2323').html
page('2025-05', '捕鱼大师 — Marginalia', bar(2025, 'May') + f"""
<main>
<section class="hero">{pond.lake()}<h1 lang="zh">捕鱼大师</h1></section>
<div class="deep"><i class="ln5" aria-hidden="true"></i><svg class="bob5" viewBox="0 0 26 44" aria-hidden="true"><path d="M13 0V44" stroke="#23272C" stroke-width="2"/><path d="M2 22A11 11 0 0 1 24 22Z" fill="#E5432D"/><path d="M2 22A11 11 0 0 0 24 22Z" fill="#FFF"/></svg><div class="hk5" aria-hidden="true">{pond.hook()}</div><template id="fish5">{pond.shoal('a')}</template>
<blockquote class="epi" lang="zh"><p>我迟早有一天要在查尔斯河钓鱼。</p><a href="#t0530-2323">30 May 2025</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="bed5" aria-hidden="true">{pond.bed()}<div class="trk5"><svg viewBox="0 0 476 126">{pond.truck()}</svg></div></div></div>
{turn('2025-05')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Pacifico&family=Bricolage+Grotesque:wght@400;600;800', 'i-pond')

# ─── February 2025: one painting too long for the window ───
items = season(2025, 'February'); rows = []
for i, p in enumerate(items):
    if i in (13, 26): rows.append(f'<div class="band"><canvas data-lilies data-from="{.3 if i == 13 else .62}" aria-hidden="true"></canvas></div>')
    n = len(b.plain(p.html)); size = 'essay' if not p.clock else 'long' if n > 420 else 'mid' if n > 130 else 'short'
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2025-02', '睡莲 — Marginalia', bar(2025, 'February') + f"""
<main>
<section class="walk"><div class="room"><div class="strip"><div class="entry"><h1 lang="zh">睡莲</h1>
<blockquote class="epi" lang="zh-Hant"><p>我感嘆這世界上到底有多少幅睡蓮啊！怎麼感覺比向日葵還多。</p><a href="#eleventh-year">24 Feb 2025</a></blockquote></div>
<canvas class="lilies" data-lilies role="img" aria-label="A very long painting of a lily pond, too wide to see at once"></canvas></div><i class="floor"></i></div></section>
<section class="posts">{"".join(rows)}</section>
{turn('2025-02')}
</main>""", 'family=Noto+Serif+SC:wght@300;400;600&family=Noto+Serif+TC:wght@300;400;600&family=Noto+Sans+SC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-lily')

# ─── December 2022: go home and put on your bear pyjamas ───
import dec22 as bears
bears.write(ROOT)
items = season(2022, 'December'); rows, dark = [], []
assert '回家穿你的黑色小熊印花睡衣去' in next(p for p in items if p.id == 't1212-0044').html and '荒谬行为是编织浪漫的针线。' in next(p for p in items if p.id == 't1210-2149').html
assert not {*bears.TOYS} - {p.id for p in items}
QUIET = ('t1221-0354', 't1231-1210')   # nothing printed on the cloth from here down
for p in items:
    side = p.id in bears.TOYS
    (dark if p.id in QUIET else rows).append(f'<article class="post k-{p.kind}{" two" if side else ""}{" short" if len(b.plain(p.html)) < 60 else ""}" id="{p.id}"><div class="lbl"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{marked(p) if side else said(p)}</div></div>{f'<div class="patch12">{bears.toy(p.id)}</div>' if side else ""}</article>')
page('2022-12', '黑色小熊印花睡衣 — Marginalia', bar(2022, 'December') + f"""
<main style="--placket:{bears.placket()}">
<section class="yoke">{bears.scatter()}<i class="plk"></i>{bears.collar()}<h1 lang="zh"><span>黑色小熊</span><span>印花睡衣</span></h1><blockquote class="epi" lang="zh"><p>荒谬行为是<br>编织浪漫的<br class="ph">针线。</p><a href="#t1210-2149">10 Dec 2022</a></blockquote>{bears.pocket()}</section>
<section class="posts print"><i class="plk"></i>{"".join(rows)}</section>
<section class="posts quiet12">{"".join(dark)}</section>
{bears.hem()}
{turn('2022-12')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Noto+Sans+TC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-bears')

# ─── February 2023: the machine that only knows one sentence ───
import feb23 as press
items = season(2023, 'February'); rows = []
SAY = 't0217-0210'; assert '現在只會說我想你了。' in next(p for p in items if p.id == SAY).html and not {*press.STATIONS} - {p.id for p in items}
for p in items:
    st = press.station(p.id) if p.id in press.STATIONS else ''
    rows.append(f'<article class="post k-{p.kind}{" two" if st else ""}{" only6" if p.id == SAY else ""}{" short" if len(b.plain(p.html)) < 60 else ""}" id="{p.id}"><div class="sheet6"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div>{st}</article>')
page('2023-02', '只會說我想你了 — Marginalia', bar(2023, 'February') + f"""
<main>
<section class="works">{press.machine()}<h1 lang="zh"><span>只會說</span><span>我想你了</span></h1>
<form class="say6" autocomplete="off"><input type="text" maxlength="200" aria-label="Say anything to the machine"><button type="submit" aria-label="Put it in"><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M31 9V22H11M17 15L10 22L17 29" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="slot6" aria-live="polite"></div></form></section>
<section class="posts"><i class="tube6" aria-hidden="true"><b></b><b></b><b></b></i>{"".join(rows)}</section>
{press.heap()}
{turn('2023-02')}
</main><script defer src="{v('say.js')}"></script>""", 'family=Noto+Serif+SC:wght@400;600;900&family=Noto+Serif+TC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-press')

# ─── May 2023: the dream of the 28th, from the stage ───
import may23 as gig
gig.write(ROOT)
items = season(2023, 'May'); GIG = next(p for p in items if p.id == 't0528-1128').html
assert '在那个世界里' in GIG and '做了自己想做的事，还有很多人爱着我。真好。' in GIG
FIRST = ('t0502-0621', 't0507-1932', 't0508-1613', 't0521-1644', 't0524-0122', 't0528-1128'); assert all(any(p.id == k for p in items) for k in FIRST)
han = lambda p: re.sub('[^\u4e00-\u9fff]', '', re.sub('<figcaption.*?</figcaption>', '', p.html, flags=re.S) and b.plain(p.html))
SUNG = [p for p in items if p.id != 't0524-0122' and len(han(p)) >= 5 and '<img' not in p.html]; TUNE = dict(zip((p.id for p in SUNG), gig.tones([han(p) for p in SUNG], str(HERE / 'tones.json')))); rows = []
for p in items:
    tn = f'<button class="tn" type="button" aria-label="Play this sentence as a tune" data-t="{"".join(map(str, TUNE[p.id][:18]))}">{gig.stave(TUNE[p.id])}</button>' if p.id in TUNE else ''
    rows.append(f'<article class="post k-{p.kind}{" short" if len(b.plain(p.html)) < 60 and "<img" not in p.html else ""}{" first" if p.id in FIRST[1:] else ""}" id="{p.id}"><p class="meta">{when(p)}</p>{tn}<div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2023-05', '在那个世界里 — Marginalia', f'<canvas class="gig" data-src="/assets/issues/band/" data-seats="{gig.seats()}" role="img" aria-label="A stage seen from behind a school band: classroom, rainy sports ground, basement bar, open field, empty hall, and last a New Year gala. The microphone in the middle is waiting."></canvas>' + bar(2023, 'May') + f"""
<main>
<section class="hall5"><h1 lang="zh"><span>在那个</span><span>世界里</span></h1><blockquote class="epi" lang="zh"><p>做了自己想做的事，<br>还有很多人爱着我。<br>真好。</p><a href="#t0528-1128">28 May 2023</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
<div class="last5"></div>
{turn('2023-05')}
</main><script defer src="{v('band.js')}"></script>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-gig')

# ─── June 2023: everything eaten that month goes round, and the cake in the middle does not hold ───
import jun23 as feast
items = season(2023, 'June'); LIKE = next(p for p in items if p.id == 't0608-1204').html
assert '像我的人生' in LIKE and '快乐了' in next(p for p in items if p.id == 't0604-1152').html
assert all(any(p.id == k for p in items) for k, _ in feast.DISHES if k)
page('2023-06', '像我的人生 — Marginalia', bar(2023, 'June') + f"""
<div class="board8" aria-hidden="true">{feast.stage()}</div><div class="lid8" aria-hidden="true"></div>
<main>
<section class="hall8"><h1 lang="zh">像我的人生</h1><blockquote class="epi" lang="zh"><p>快乐了</p><a href="#t0604-1152">4 Jun 2023</a></blockquote></section>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="leave8"></div>
{turn('2023-06')}
</main>""", 'family=ZCOOL+KuaiLe&family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-mango')

# ─── September 2023: a flat, and the state of mind of whoever lives in it ───
import sep23 as home
items = season(2023, 'September'); MESS = next(p for p in items if p.id == 't0924-1605').html
REST_ = '停滞一下，把自己收拾好再上路。'
assert '从家里凌乱程度判断屋主精神状态' in MESS and REST_ in next(p for p in items if p.id == 't0912-0320').html
page('2023-09', '屋主精神状态 — Marginalia', bar(2023, 'September') + f"""
<div class="print9" aria-hidden="true"><div class="paper9"></div><div class="stage9">{home.flat()}{home.blur()}<i class="milk9"></i></div></div>
<main>
<section class="hall9"><h1 class="vh" lang="zh">屋主精神状态</h1></section>
<blockquote class="epi" lang="zh"><p>{REST_}</p><a href="#t0912-0320">12 Sep 2023</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="leave9"></div>
{turn('2023-09')}
</main>""", 'family=Noto+Serif+SC:wght@900&family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-flat')

# ─── December 2023: three shadows ───
import dec23 as long_
items = season(2023, 'December'); b_ = next(p for p in items if p.id == 't1226-0155').html
VOW = '以后我就带着沈缪宬和戴睿两条命继续活下去了，以后还长。'
assert VOW in b_
page('2023-12', '以后还长 — Marginalia', bar(2023, 'December') + f"""
<canvas class="cv-y" role="img" aria-label="A pavement at night from straight above: somebody with long black hair walks from lamp to lamp, first with one shadow, later with three"></canvas>{long_.kit()}
<main>
<section class="hero"><h1 lang="zh">以后还长</h1></section>
<blockquote class="epi" lang="zh"><p>{VOW}</p><a href="#t1226-0155">26 Dec 2023</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="y-dawn"></div>
{turn('2023-12')}
</main>""", 'family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-long')

# ─── February 2024: a small plot of bitter melons ───
import feb24 as goya
items = season(2024, 'February'); b_ = next(p for p in items if p.id == 't0212-0214').html
PLOT = '能做的就只有守着自己的一亩三分苦，嚼碎了一千独苦后再把个中微甜剔出来攒上。'
assert PLOT in b_
page('2024-02', '一亩三分苦 — Marginalia', bar(2024, 'February') + f"""
<main>
<section class="hero">{goya.field()}<h1 lang="zh">一亩三分苦</h1></section>
<blockquote class="epi" lang="zh"><p>{PLOT}</p><a href="#t0212-0214">12 Feb 2024</a></blockquote>
<section class="posts">{goya.rows(plain_rows(items))}</section>
<section class="b-kept">{goya.kept()}</section>
{goya.kit()}
{turn('2024-02')}
</main>""", 'family=ZCOOL+XiaoWei&family=Noto+Serif+SC:wght@400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-goya')

# ─── April 2024: the last bus ───
import apr24 as belt
items = season(2024, 'April'); b_ = {p.id: p.html for p in items}
assert '又开回来了' in b_['t0423-1247'] and '我就说时间是个巨大的莫比乌斯环' in b_['t0427-1116']
page('2024-04', '又开回来了 — Marginalia', bar(2024, 'April') + f"""
<canvas class="cv-a" role="img" aria-label="A small bus drives round and round a very large Moebius strip of road, with somebody asleep at the window"></canvas>{belt.kit()}
<main>
<section class="hero"><h1 lang="zh">又开回来了</h1></section>
<blockquote class="epi" lang="zh"><p>我就说时间是个<br>巨大的莫比乌斯环</p><a href="#t0427-1116">27 Apr 2024</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="a-end"></div>
{turn('2024-04')}
</main>""", 'family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-belt')

# ─── May 2024: three days off ───
import may24 as play
items = season(2024, 'May'); b_ = next(p for p in items if p.id == 't0516-1812').html
assert '长达三天的暑假' in b_ and '毕竟这可是足足三天！三天！' in b_
HUNG = ''.join(f'<span style="--y:{y}">{c_}</span>' for c_, y in zip('长达三天的暑假', (2, 7, 0, 5, 1, 4, 8)))
page('2024-05', '长达三天的暑假 — Marginalia', bar(2024, 'May') + f"""
<canvas class="cv-v" role="img" aria-label="An old theatre: wooden waves, a yacht with a laptop on it, a tabby cat diving, and a sun on a rope that is an orange, then a lemon, then an ugly tangerine"></canvas>{play.kit()}
<main>
<section class="hero"><h1 lang="zh" aria-label="长达三天的暑假">{HUNG}</h1></section>
<blockquote class="epi" lang="zh"><p>毕竟这可是足足三天！<br>三天！</p><a href="#t0516-1812">16 May 2024</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="v-gap"></div>
<div class="v-end" aria-hidden="true">{play.after()}</div>
{turn('2024-05')}
</main>""", 'family=Noto+Serif+SC:wght@400;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-play')

# ─── July 2024: a pool from above. August 2024: the very top row ───
import jul24 as pool
items = season(2024, 'July'); STROKE = '为什么人总是呛了好几次水好几次差点淹死了才决定开始学狗刨'
assert STROKE in next(p for p in items if p.id == 't0717-0551').html
page('2024-07', '学狗刨 — Marginalia', bar(2024, 'July') + f"""
<canvas class="p-water" aria-hidden="true"></canvas><canvas class="p-swim" role="img" aria-label="Seen from above, somebody swims from side to side holding their breath; a golden retriever swims beside them"></canvas>{pool.kit()}
<main>
<section class="hero">{pool.start()}<h1 lang="zh">学狗刨</h1></section>
<blockquote class="epi" lang="zh"><p>为什么人总是呛了好几次水<br>好几次差点淹死了<br>才决定开始学狗刨</p><a href="#t0717-0551">17 Jul 2024</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="p-end" aria-hidden="true">{pool.finish()}</div>
{turn('2024-07')}
</main>""", 'family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-pool')

import aug24 as perch
items = season(2024, 'August'); b_ = next(p for p in items if p.id == 't0822-1744').html
assert all(x in b_ for x in ('好消息：来看绿日了。', '坏消息：本人严重恐高。', '山顶就山顶吧'))
FAR = ''.join(f'<span style="--z:{z};--d:{y / z:.3f}">{c_}</span>' for c_, z, y in zip('山顶就山顶吧', (1, .8, .62, .48, .36, .27), (0, .42, .78, 1.07, 1.3, 1.48)))
page('2024-08', '山顶就山顶吧 — Marginalia', bar(2024, 'August') + f"""
<canvas class="cv-k" role="img" aria-label="Looking down from the top row of a ballpark: rows and rows of red seats, a very small stage on the field, a river and low hills behind"></canvas><div class="k-kit" aria-hidden="true">{perch.ballpark()}{perch.ballpark(True)}{perch.tiles()}{perch.slipper()}</div>
<main>
<section class="hero"><h1 lang="zh" aria-label="山顶就山顶吧">{FAR}</h1>{perch.lap()}</section>
<blockquote class="epi" lang="zh"><p>好消息：来看绿日了。<br>坏消息：本人严重恐高。</p><a href="#t0822-1744">22 Aug 2024</a></blockquote>
<section class="posts">{"".join(plain_rows(items))}</section>
<div class="k-end" aria-hidden="true">{perch.below()}</div>
{turn('2024-08')}
</main>""", 'family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-top')

# ─── September 2024: engineers behind glass. October 2024: the boar on the empty motorway ───
import sep24 as zoo, oct24 as hog
items = season(2024, 'September')
assert '要是世界上所有东西都像数学一样简单就好了' in next(p for p in items if p.id == 't0918-1357').html and '有点冒犯了' in next(p for p in items if p.id == 't0930-1417').html and {*zoo.HABITATS} <= {p.id for p in items}
rows = ''.join(r + (zoo.window(zoo.HABITATS[p.id]) if p.id in zoo.HABITATS else '') for p, r in zip(items, plain_rows(items)))
SIGN = '<div class="hb-sign" lang="en"><span>Observe Engineers in<br>their natural Habitat<small>(Please do not tap on glass)</small></span><i></i></div>'
page('2024-09', '有点冒犯了 — Marginalia', bar(2024, 'September') + f"""
<main>
<section class="hero"><div class="hb-case" role="button" tabindex="0" aria-label="Tap on the glass">{zoo.enclosure()}{zoo.glare()}<div class="hb-blind"></div>{SIGN}</div><h1 lang="zh">有点冒犯了</h1></section>
<blockquote class="epi" lang="zh"><p>要是世界上所有东西<br>都像数学一样简单就好了</p><a href="#t0918-1357">18 Sep 2024</a></blockquote>
<section class="posts">{rows}</section>
<div class="hb-end" aria-hidden="true">{zoo.inside()}{SIGN}</div>
{turn('2024-09')}
</main>""", 'family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@500;700&family=Carlito&family=Kalam&family=Bricolage+Grotesque:wght@400;600;800', 'i-zoo')
items = season(2024, 'October'); BOAR = '五年前高速上那头野猪一路狂奔直至今日直至以后。'
assert BOAR in next(p for p in items if p.id == 't1026-2314').html
page('2024-10', '高速上那头野猪 — Marginalia', bar(2024, 'October') + f"""
<canvas class="cv-b" aria-hidden="true"></canvas><div class="b-kit">{hog.boar()}{hog.toll()}{hog.wild()}</div>
<main>
<section class="hero"><h1 lang="zh">高速上<br class="brk">那头野猪</h1></section>
<blockquote class="epi" lang="zh"><p>{BOAR}</p><a href="#t1026-2314">26 Oct 2024</a></blockquote>
<section class="posts">{"".join(hog.screen(r, i) for i, r in enumerate(plain_rows(items)))}</section>
<div class="gate-b"></div>
{turn('2024-10')}
</main>""", 'family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-boar')

# ─── December 2024: inside the dryer. January 2025: a very small cult ───
import dec24 as dryer, jan25 as chapel
items = season(2024, 'December')
assert '忘记在了烘干机里' in next(p for p in items if p.id == 't1207-0521').html and '新年快乐，好好苟活。' in b.plain(next(p for p in items if p.id == 't1231-0541').html)
rows = [f'<article class="post lab24 k-{p.kind}{" short" if len(b.plain(p.html)) < 50 and "<img" not in p.html else " long" if len(b.plain(p.html)) > 420 else ""}" id="{p.id}"><div class="said" lang="{p.lang}">{said(p)}</div><p class="meta">{when(p)}{dryer.care(i)}</p></article>' for i, p in enumerate(items)]
page('2024-12', '忘记在了烘干机里 — Marginalia', bar(2024, 'December') + f"""
<canvas class="cv24" role="img" aria-label="A dryer; the clothes inside go round"></canvas><script type="application/json" id="wash24">{dryer.data()}</script>
<main>
<section class="hero"><h1 lang="zh">忘记在了<br>烘干机里</h1><button class="go24" type="button" aria-label="Start the dryer"></button></section>
<blockquote class="epi lab24" lang="zh"><p>新年快乐，好好苟活。</p><a href="#t1231-0541">31 Dec 2024</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<div class="end24">{dryer.pile()}</div>
{turn('2024-12')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-dryer')

items = season(2025, 'January'); CULT = b.plain(next(p for p in items if p.id == 't0121-0151').html)
assert '神祇或者邪教头子' in CULT and '对不起。' in CULT and '没关系。' in CULT and '好幸福，好自由，好像有点儿回到以前了。' in b.plain(next(p for p in items if p.id == 't0131-1838').html)
page('2025-01', '神祇或者邪教头子 — Marginalia', bar(2025, 'January') + f"""
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rag1" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter><filter id="rag2" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".016" numOctaves="1" seed="9"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
<main>
<section class="hero">{chapel.wood()}<h1 lang="zh">神祇或者邪教头子</h1>{chapel.congregation()}</section>
<section class="nave1"><blockquote class="epi" lang="zh"><p>好幸福，好自由，<br>好像有点儿回到以前了。</p><a href="#t0131-1838">31 Jan 2025</a></blockquote>{"".join(r.replace("</article>", chapel.peeker(i) + "</article>") for i, r in enumerate(plain_rows(items)))}</section>
<div class="exit1"><div class="frame1">{chapel.outside()}<div class="dr1 l">{chapel.leaf(False)}</div><div class="dr1 r">{chapel.leaf(True)}</div></div></div>
{turn('2025-01')}
</main>""", 'family=Noto+Serif+SC:wght@900&family=Noto+Sans+SC:wght@500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-chapel')

# ─── June 2025: deer on both sides of the pavement. August 2025: thirteen hours at the airport ───
import jun25 as jun, aug25 as boe
(ART / 'lawn.svg').write_text(jun.lawn(), encoding='utf-8')
items = season(2025, 'June'); rows = []
GANG = next(p for p in items if p.id == 't0611-2150'); assert '被一伙武装分子包围了' in GANG.html and '哥们儿还专门跑到斑马线上再过马路' in GANG.html
for p in items:
    q = len(b.plain(p.html)); pic = '<img' in p.html
    rows.append(f'<article class="post k-{p.kind}{" short" if q < 44 and not pic else ""}" id="{p.id}"><div class="said" lang="{p.lang}">{said(p)}</div><p class="meta">{when(p)}</p></article>')
page('2025-06', '被一伙武装分子包围了 — Marginalia', bar(2025, 'June') + f"""
<main>
<section class="hero">{jun.street()}<h1 class="zebra" lang="zh" aria-label="被一伙武装分子包围了">{"".join(f'<span>{"".join(f"<i>{c}</i>" for c in t)}</span>' for t in ("被一伙", "武装分子", "包围了"))}</h1><div class="file6" aria-hidden="true">{jun.one(0)}{jun.one(1, True)}{jun.one(2)}{jun.one(0)}{jun.one(1, spots=True)}</div></section>
<div class="walk" style="--lawn:url({v("lawn.svg")})"><div class="herd6" aria-hidden="true"></div><template id="deer6">{jun.one(0, still=True)}{jun.one(1, True, still=True)}{jun.one(2, still=True)}{jun.one(1, still=True, spots=True)}</template>
<section class="posts"><blockquote class="epi" lang="zh"><p>哥们儿还专门跑到斑马线上再过马路</p><a href="#t0611-2150">11 Jun 2025</a></blockquote>{"".join(rows)}</section></div>
<div class="end6" aria-hidden="true"><svg viewBox="0 0 1600 640" preserveAspectRatio="xMidYMax slice">{jun.crowd(1600, 640, 9, 11)}</svg></div>
{turn('2025-06')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Serif+SC:wght@600&family=Bricolage+Grotesque:wght@400;600;800', 'i-deer')

items = season(2025, 'August'); rows = []
BOEING = re.search(r'早上十点出门去机场.*?请叫我波音杀手', next(p for p in items if p.id == 't0803-0338').html)[0]; assert '<' not in BOEING
for p in items:
    q = len(b.plain(p.html)); pic = '<img' in p.html
    rows.append(f'<article class="post k-{p.kind}{" short" if q < 44 and not pic else ""}" id="{p.id}"><p class="meta"><b class="stub8">{p.clock}</b><span>{when(p).replace(' ' + p.clock + '</time>', '</time>')}</span></p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2025-08', '请叫我波音杀手 — Marginalia', bar(2025, 'August') + f"""
<main>
<section class="hero">{boe.field()}<h1 class="board8" lang="zh" aria-label="请叫我波音杀手">{boe.flaps('请叫我波音杀手')}</h1></section>
<blockquote class="epi" lang="zh"><div class="rows8">{boe.flaps(BOEING[:-7])}{boe.flaps(BOEING[-7:], ' y')}</div><a href="#t0803-0338">3 Aug 2025</a></blockquote>
<section class="posts"><svg class="taxi8" aria-hidden="true"><path class="edge"/><path/></svg>{"".join(rows)}</section>
<div class="run8" aria-hidden="true"></div><div class="up8" aria-hidden="true">{boe.above()}</div>
{turn('2025-08')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;700;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-boeing')

# ─── 2022 autumn: the back of a grey coat whose pleat has split; roses and butterflies come out of the blue (from their photograph) ───
ROSES = {'cream': ('#8A7440', '#E3D09A', '#FBF1CF'), 'peach': ('#A8643C', '#EDB689', '#FBDDB8'), 'orange': ('#6E2E10', '#C8733A', '#EFA868'), 'olive': ('#34351F', '#7D7C55', '#B9B58A'), 'navy': ('#060B1C', '#1C2C55', '#40598F'), 'wine': ('#1E0509', '#5A121E', '#92303C')}
WING = ('M0-4C14-44 58-84 94-88C106-88 107-74 101-58C95-34 72-8 38 2C22 6 8 6 0 4Z', 'M0 0C30-4 68-4 80 14C90 32 82 54 68 66C58 78 42 86 32 78C16 64 4 34 0 8Z')
WINGS = {  # name: (inner, outer, rim, band, spots)
    'morpho': ('#8FD0F2', '#2F86D8', '#1B1D2A', '', ''), 'helena': ('#3FA0EC', '#1838B4', '#141B4A', '#E9F1FB', '#FFFFFF'), 'violet': ('#4A4FE0', '#5A2C9C', '#2A1536', '', 'eye'),
    'night': ('#1F63C8', '#0A1330', '#05060D', '', ''), 'ghost': ('#CFE2FA', '#5B3A4C', '#2B1821', '#F4F8FF', '#E8D9DC'), 'emerald': ('#1E9C9C', '#141D36', '#06080F', '#B9B2F2', '#C9C4FA')}

def garden():
    """Everything that grows in the split, defined once and used all over the page."""
    d = f'<clipPath id="fw"><path d="{WING[0]}"/></clipPath><clipPath id="hw"><path d="{WING[1]}"/></clipPath>'
    for k, (a, m, c) in ROSES.items():
        rnd = random.Random(k); out = ''
        d += f'<linearGradient id="g-{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset=".3" stop-color="{m}"/><stop offset=".95" stop-color="{a}"/></linearGradient>'
        for li, (q, n) in enumerate(((100, 6), (84, 5), (67, 5), (50, 4), (35, 3), (22, 3))):
            off = rnd.uniform(0, 90)
            for j in range(n):
                w, h = q * rnd.uniform(.62, .74), q * rnd.uniform(.9, 1.04); t = off + j * 360 / n + rnd.uniform(-8, 8); z = rnd.uniform(-.12, .12) * w
                rim = f'M{-w*.86:.0f} {-h*.52:.0f}C{-w*.7:.0f} {-h*.98:.0f} {-w*.3:.0f} {-h*1.06:.0f} {z:.0f} {-h*.97:.0f}C{w*.36:.0f} {-h*1.1:.0f} {w*.8:.0f} {-h*.94:.0f} {w*.9:.0f} {-h*.46:.0f}'
                out += f'<g transform="rotate({t:.0f})"><path d="{rim}C{w*.8:.0f} {-h*.1:.0f} {w*.3:.0f} {h*.1:.0f} 0 {h*.1:.0f}S{-w*.86:.0f} {-h*.1:.0f} {-w*.86:.0f} {-h*.52:.0f}Z" fill="url(#g-{k})" stroke="{a}" stroke-width="1.6"/><path d="{rim}" stroke="{c}" stroke-width="2" fill="none" opacity=".75"/></g>'
        d += f'<g id="rose-{k}"><path d="M-70 60C-110 66-128 90-134 120C-104 118-74 104-56 78ZM74 56C112 56 130 74 142 104C108 108 82 96 62 76Z" fill="{"#6F7D45" if k not in ("navy", "wine") else "#1E2A22"}"/>{out}<path d="M-9 4C-12-8 6-14 11-3S0 15-9 8M-3 2C-3-4 5-4 5 1" stroke="{a}" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>'
    veins = ''.join(f'M0 0Q{x*.45:.0f} {y*.3:.0f} {x} {y}' for x, y in ((92, -84), (104, -66), (98, -48), (84, -26), (62, -8))), ''.join(f'M0 2Q{x*.5:.0f} {y*.25:.0f} {x} {y}' for x, y in ((80, 14), (84, 36), (74, 60), (54, 78), (34, 80)))
    for k, (a, o, rim, band, spots) in WINGS.items():
        d += f'<radialGradient id="w-{k}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="112"><stop offset="0" stop-color="{o if k in ("night", "ghost", "emerald") else a}"/><stop offset=".5" stop-color="{a}"/><stop offset="1" stop-color="{o}"/></radialGradient>'
        f = b2 = ''
        if band: f += f'<path d="M20 12C34-20 52-36 84-44" stroke="{band}" stroke-width="{9 if k != "ghost" else 22}" fill="none" stroke-dasharray="13 2.5" opacity=".92"/>'; b2 += f'<path d="M28 -4C54 14 60 34 40 66" stroke="{band}" stroke-width="{9 if k != "ghost" else 24}" fill="none" stroke-dasharray="12 2.5" opacity=".9"/>'
        if spots == 'eye': f += '<path d="M54-92L112-92 112-40 70-50Z" fill="#D9955E"/><circle cx="84" cy="-66" r="8" fill="#2A1536"/><circle cx="82" cy="-68" r="2.6" fill="#fff"/>'; b2 += '<path d="M86 0L90 60 40 92 56 62Z" fill="#8E2F8E" opacity=".9"/>'
        elif spots: f += ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{spots}"/>' for x, y, q in ((78, -70, 3.4), (90, -62, 3), (70, -58, 4), (92, -48, 2.4), (62, -70, 2.6))); b2 += ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{spots}"/>' for x, y in ((74, 28), (72, 44), (64, 58), (50, 70)))
        d += (f'<g id="wing-{k}"><g clip-path="url(#hw)"><path d="{WING[1]}" fill="url(#w-{k})"/>{b2}<path d="{veins[1]}" stroke="{rim}" stroke-width="1.2" fill="none" opacity=".65"/><path d="{WING[1]}" stroke="{rim}" stroke-width="{8 if k != "morpho" else 5}" fill="none"/></g>'
              f'<g clip-path="url(#fw)"><path d="{WING[0]}" fill="url(#w-{k})"/>{f}<path d="{veins[0]}" stroke="{rim}" stroke-width="1.3" fill="none" opacity=".65"/><path d="{WING[0]}" stroke="{rim}" stroke-width="{11 if k in ("morpho", "night") else 8}" fill="none"/></g>'
              f'<path d="{WING[0]}{WING[1]}" fill="none" stroke="#DCE8F6" stroke-width="1" opacity=".55"/></g>')
    return f'<svg class="defs" width="0" height="0" aria-hidden="true"><defs>{d}</defs></svg>'

def insect(k):
    return (f'<g class="wl"><use href="#wing-{k}" transform="scale(-1 1)"/></g><g class="wr"><use href="#wing-{k}"/></g><path d="M0-26C5-22 5-8 4 6S3 34 0 40C-3 34-4 18-4 6S-5-22 0-26Z" fill="#101014"/><path d="M-3 10h6M-3 17h6M-2 24h4" stroke="#6B6A70" stroke-width="1.2"/><path d="M-1-26C-6-42-14-52-24-58M1-26C6-42 14-52 24-58" stroke="#101014" stroke-width="1.6" fill="none"/>')

def fly(k, x, y, q, t):
    return f'<g transform="translate({x} {y}) rotate({t}) scale({q})"><g class="fly" style="--s:{.4 + (x * 7 % 10) / 6:.1f}s">{insect(k)}</g></g>'

def bloom(k, x, y, q, t=0):
    return f'<use href="#rose-{k}" transform="translate({x} {y}) rotate({t}) scale({q})"/>'

def coat(u, title=True, box='-250 0 2000 2000'):
    back = 'M330 236C400 176 470 130 520 80C560 40 640 30 750 30S940 40 980 80C1030 130 1100 176 1170 236C1290 276 1400 330 1480 440C1560 560 1660 820 1752 1150V2000H-252V1150C-160 820-60 560 20 440C100 330 210 276 330 236Z'
    slit = 'M750 505C770 640 830 1000 945 2002H555C670 1000 730 640 750 505Z'
    words = '<g class="title"><text x="664" y="818" text-anchor="end">做梦</text><text x="836" y="818">梦见</text></g>' if title else ''
    return f"""<svg class="coat" viewBox="{box}" preserveAspectRatio="xMidYMin slice" role="img" aria-label="The back of a grey wool coat on a hanger. The pleat has split open on a blue lining, and roses and blue butterflies are coming out of it.">
<defs><linearGradient id="{u}s"><stop offset="0" stop-color="#04061C"/><stop offset=".3" stop-color="#14279C"/><stop offset=".62" stop-color="#1D3BD0"/><stop offset="1" stop-color="#04061C"/></linearGradient><linearGradient id="{u}l"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".22" stop-color="#fff" stop-opacity=".09"/><stop offset=".47" stop-color="#000" stop-opacity=".12"/><stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset=".74" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient><linearGradient id="{u}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A6764"/><stop offset="1" stop-color="#3C3A39"/></linearGradient></defs>
<path fill-rule="evenodd" d="M-300 -10H1800V2010H-300Z{back}" fill="#D9D1C0"/><path d="M1290 0H1800V900C1700 640 1560 420 1480 340L1290 262Z" fill="#EFEBE0"/><path d="M1310 0V270M1336 0V280M1372 0V300M1600 0V560M1624 0V600" stroke="#BDB5A3" stroke-width="7"/><path d="M1180 240C1290 250 1330 300 1400 300C1450 290 1440 262 1400 250C1340 232 1300 230 1250 226Z" fill="#141315"/><path d="M520 90C560 20 600 -10 640 -10H860C900 -10 940 20 980 90C900 30 600 30 520 90Z" fill="#141315"/><path d="M750 -10V34" stroke="#C9C9C9" stroke-width="7"/>
<path d="{back}" fill="url(#{u}l)"/><path d="M20 440C80 640 70 900 40 1300M1480 440C1420 640 1430 900 1460 1300" stroke="#1C1B1B" stroke-width="7" fill="none" opacity=".7"/><path d="M240 560C200 900 250 1300 200 2000M480 620C430 1000 470 1500 400 2000M1260 560C1300 900 1250 1300 1300 2000M1030 640C1080 1000 1040 1500 1110 2000" class="folds" stroke="#000" stroke-width="46" fill="none" opacity=".1"/>
<path d="M390 226L446 486 750 506 1054 486 1110 226" fill="none" stroke="#1B1A1A" stroke-width="5"/><path d="M400 232L455 478 750 497 1045 478 1100 232" fill="none" stroke="#8B8783" stroke-width="2" opacity=".5"/>
<path d="M330 240C400 176 470 130 520 80C560 40 640 30 750 30S940 40 980 80C1030 130 1100 176 1170 240C1040 200 900 190 750 190S460 200 330 240Z" fill="url(#{u}c)"/><path d="M330 240C460 200 600 190 750 190S1040 200 1170 240" stroke="#191818" stroke-width="7" fill="none"/><path d="M356 220C470 184 610 176 750 176S1030 184 1144 220" stroke="#979390" stroke-width="2" fill="none" opacity=".6"/>
<path d="{slit}" fill="url(#{u}s)"/><path d="M750 505C730 640 670 1000 555 2002" stroke="#8D8985" stroke-width="7" fill="none"/><path d="M750 505C770 640 830 1000 945 2002" stroke="#8D8985" stroke-width="7" fill="none" opacity=".6"/>{words}
<g class="grown">{bloom('wine', 790, 1262, .78)}{bloom('navy', 708, 1190, .82, 40)}{bloom('peach', 1010, 1210, .98, 12)}{bloom('olive', 768, 1066, .96, 20)}{bloom('cream', 796, 944, .7, 70)}{bloom('orange', 700, 926, .7, 10)}{bloom('cream', 736, 818 if not title else 834, .56, 140)}{bloom('peach', 742, 1390, .95, 200)}{bloom('olive', 800, 1560, .9, 80)}{bloom('wine', 700, 1580, .8, 10)}{bloom('cream', 760, 1730, 1, 50)}{bloom('orange', 820, 1880, .9, 0)}{bloom('navy', 690, 1880, .9, 90)}
{fly('morpho', 176 if title else 452, 446 if title else 700, 1.3 if title else 1.45, -26)}{fly('helena', 1316 if title else 1040, 430 if title else 700, 1.2 if title else 1.35, 24)}{fly('violet', 1410 if title else 1122, 494 if title else 770, .8, 8)}{fly('helena', 372, 1040, 1.6, -30)}{fly('emerald', 606, 990, .84, -8)}{fly('ghost', 640, 1246, 1, -36)}{fly('night', 868, 900, .84, 38)}{fly('ghost', 884, 1050, .72, 24)}{fly('morpho', 912, 1340, 1, 70)}{fly('morpho', 1290, 1000, 1.2, 34)}{fly('violet', 480, 1500, 1.2, -20) if title else ''}{fly('helena', 1060, 1640, 1.3, 30)}</g></svg>"""

# ─── September and October 2022: the terrace, and the tree that stays green ───
import sep22 as field
field.write(ART)
items = season(2022, 'September–October'); rows = []
FULL = next(p for p in items if p.id == 't0917-1829'); LINE = '人生在世三萬天，喝酒能喝兩萬九千九百九十九天。'; assert LINE in b.plain(FULL.html)
assert items[0].id == 't0902-1937' and '还是农村好' in items[0].html and any(p.id == 't1009-1931' and '常青樹' in p.html for p in items) and not {*field.SHAPES} - {p.id for p in items}
for p in items:
    rows.append(f'<article class="post up9{" short" if len(b.plain(p.html)) < 45 else ""}" id="{p.id}" data-moon="{field.phase(p.date):.4f}"><div class="say9"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div>{field.stars(p.id) if p.id in field.SHAPES else ""}</article>')
q = random.Random(9); dots = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r if not 90 < x < 830 or not 150 < y < 560 else .7}" opacity="{o:.2f}"/>' for x, y, r, o in ((q.uniform(0, 1600), q.uniform(0, 1) ** 1.3 * 760, q.choice((.7, .9, 1.1, 1.5, 2)), q.uniform(.35, 1)) for _ in range(330)))
drift = ''.join(f'<b style="left:{q.uniform(12, 108):.0f}%;--c:{q.choice(("#E09A3A", "#C8702B", "#E8B84D"))};--d:{q.uniform(7, 13):.1f}s;--w:-{q.uniform(0, 12):.1f}s"></b>' for _ in range(14))
page('2022-09', '还是农村好 — Marginalia', bar(2022, 'September–October') + f"""
<div class="sky9" aria-hidden="true"><i class="dusk9"></i><i class="dark9"></i><i class="morn9"></i><svg class="dots9" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" fill="#FFF6D8">{dots}</svg></div>{field.moon()}
<main>
<section class="hero9"><h1 lang="zh"><span>还是</span><span>农村好</span></h1><blockquote class="epi" lang="zh-Hant"><p>人生在世三萬天，<br>喝酒能喝兩萬九千九百九十九天。</p><a href="#{FULL.id}">17 Sep 2022</a></blockquote></section>
<section class="posts">{"".join(rows)}</section>
{turn('2022-09')}
</main>
{field.ground()}<div class="veil9" aria-hidden="true"></div><div class="drift9" aria-hidden="true">{drift}</div>{field.front()}<script defer src="{v('field.js')}"></script>""", 'family=Noto+Serif+SC:wght@400;500;600;900&family=Noto+Serif+TC:wght@400;500;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-field')

LENS = 'M50 0C51 11 62 17 84 23C95 27 96 40 96 50C96 64 94 75 84 79C62 85 51 90 50 100C49 90 38 85 16 79C6 75 4 64 4 50C4 40 5 27 16 23C38 17 49 11 50 0Z'
def split(n, uid):
    """The pleat, open, with what has grown at its edges."""
    rnd = random.Random(n * 31 + 7); rk, fk = list(ROSES), list(WINGS); rnd.shuffle(rk); rnd.shuffle(fk)
    left = f'<svg class="edge lt" viewBox="-160 -260 330 620" aria-hidden="true">{bloom(rk[0], 6, 128, .98, n * 40)}{bloom(rk[1], -36, -30, .86, n * 70)}{bloom(rk[2], 60, 10 + 20 * (n % 2), .62, 30)}{fly(fk[0], -20, -160, 1.05, -24)}{fly(fk[1], 66, 214, .8, 30)}</svg>'
    right = f'<svg class="edge rt" viewBox="-160 -260 330 620" aria-hidden="true">{bloom(rk[3], 0, 60, 1.02, n * 25)}{bloom(rk[4], 40, -92, .7, n * 50)}{fly(fk[2], -30, 236, 1.2, 28)}{fly(fk[3], -6, -190, .82, 18)}</svg>'
    return (f'<svg class="lens" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs><radialGradient id="{uid}"><stop offset="0" stop-color="#2142DC"/><stop offset=".62" stop-color="#162CA6"/><stop offset="1" stop-color="#050822"/></radialGradient></defs><path d="{LENS}" fill="url(#{uid})"/><path d="{LENS}" fill="none" stroke="#97938E" stroke-width="3" vector-effect="non-scaling-stroke"/></svg>', left + right)

items = season(2022, 'November'); rows = []; dreams = k = 0
for p in items:
    t = b.plain(p.html); q = len(t); body = f'<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div>'
    if '夢見' in t or '夢境' in t:
        dreams += 1; a, z = split(dreams, f'ln{dreams}')
        rows.append(f'<article class="post dream {"big" if q < 30 else ""}" id="{p.id}">{a}<div class="in">{body}</div>{z}</article>'); k = 0
    else:
        rows.append(f'<article class="post awake {"short" if q < 45 else ""} {"rt" if k % 2 else "lf"}" id="{p.id}">{body}</article>'); k += 1
assert dreams == 6, dreams
BLUR = next(p for p in items if p.id == 't1119-0741')
DAZE = re.search(r'睡到分不清現在是白天還是晚上', BLUR.html)[0]
page('2022-11', '做梦梦见 — Marginalia', garden() + bar(2022, 'November') + f"""
<main>
<section class="hero"><h1 class="sr" lang="zh">做梦梦见</h1>{coat("ct")}</section>
<blockquote class="epi" lang="zh-Hant">{split(0, "ln0")[0]}<p>{DAZE}</p><a href="#{BLUR.id}">19 Nov 2022</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2022-11')}
</main>""", 'family=Noto+Serif+SC:wght@400;500;900&family=Noto+Serif+TC:wght@400;500;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-dream')

# ─── 2026 spring: the opal ring that came back out of the robot vacuum (gallery 2026-03-23, 2026-03-25) ───
def band(uid, w=1600, h=1000, n=2300, stone=None, seed=33, top=110, low=890, sag=46, k=1):
    """Blackened silver, bark-cut, with a twisted rope along each edge. stone: (cx, cy, r) draws a still one."""
    rnd = random.Random(seed)
    y = lambda x, y0: y0 + sag * ((x - w / 2) / (w / 2)) ** 2
    cuts = ['', '', '']
    for _ in range(n):
        x, q = rnd.uniform(-20, w), rnd.uniform(top + 34 * k, low - 34 * k); l, d = rnd.uniform(16, 54) * k, rnd.uniform(2, 7) * k; y0 = y(x, q); s = 2 * sag * (x - w / 2) / (w / 2) ** 2 * l
        cuts[rnd.choice([0, 0, 0, 1, 2])] += f'M{x:.0f} {y0:.0f}q{l/2:.0f} {s/2-d:.1f} {l:.0f} {s:.1f}q{-l/2:.0f} {d-s/2:.1f} {-l:.0f} {-s:.1f}'
    rope = ''
    for y0, lean in ((top, 34), (low, 34)):
        x = -30
        while x < w + 40:
            rope += f'<use href="#{uid}-t" transform="translate({x:.0f} {y(x, y0):.0f}) rotate({lean + math.degrees(math.atan(2 * sag * (x - w/2) / (w/2)**2)):.0f}) scale({k})"/>'; x += 41 * k
    line = lambda y0: f'M-40 {y(-40, y0):.0f}Q{w/2} {2 * y0 - y(-40, y0):.0f} {w+40} {y(w+40, y0):.0f}'
    body = f'{line(top)}L{w+40} {y(w+40, low):.0f}Q{w/2} {2 * low - y(-40, low):.0f} -40 {y(-40, low):.0f}Z'
    gem = ''
    if stone:
        cx, cy, r = stone; f = random.Random(5); fire = ''
        for _ in range(54):
            a, q = f.uniform(0, math.tau), r * .88 * f.random() ** .6; c = f.choice(['#2BE36B', '#2BE36B', '#5CF29A', '#19C8A0', '#B8F04A', '#FFA23A', '#FF7A3C'])
            fx, fy, z = cx + q * math.cos(a), cy + q * math.sin(a), r * f.uniform(.07, .2); pts = [(fx + z * f.uniform(.6, 1.5) * math.cos(b), fy + z * f.uniform(.35, .9) * math.sin(b)) for b in (0, 1.1, 2.2, 3.2, 4.3, 5.3)]
            fire += f'<path d="M{"L".join(f"{u:.0f} {v_:.0f}" for u, v_ in pts)}Z" fill="{c}" opacity="{f.uniform(.35, .95):.2f}"/>'
        gem = (f'<ellipse cx="{cx}" cy="{cy + r*.1:.0f}" rx="{r*1.24:.0f}" ry="{r*1.24:.0f}" fill="#0C0B0A" opacity=".55"/><circle cx="{cx}" cy="{cy}" r="{r*1.13:.0f}" fill="url(#{uid}-rim)"/><circle cx="{cx}" cy="{cy}" r="{r*1.02:.0f}" fill="#191512"/>'
               f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}-dry)"/><g class="wet" mask="url(#{uid}-m)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}-wet)"/><g clip-path="url(#{uid}-c)">{fire}</g></g>'
               f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}-dome)"/><path d="M{cx-r*.42:.0f} {cy-r*.62:.0f}l{r*.3:.0f} {-r*.1:.0f} {r*.05:.0f} {r*.16:.0f} {-r*.3:.0f} {r*.12:.0f}Z" fill="#fff" opacity=".9"/>')
    clip = f'<clipPath id="{uid}-c"><circle cx="{stone[0]}" cy="{stone[1]}" r="{stone[2]}"/></clipPath><radialGradient id="{uid}-mg"><stop offset=".3" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><mask id="{uid}-m"><circle cx="{stone[0] + stone[2]*.3:.0f}" cy="{stone[1] - stone[2]*.1:.0f}" r="{stone[2]*.62:.0f}" fill="url(#{uid}-mg)"/></mask>' if stone else ''
    return (f'<svg class="band" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>{clip}'
            f'<linearGradient id="{uid}-ag"><stop offset="0" stop-color="#1B1917"/><stop offset=".2" stop-color="#5C5752"/><stop offset=".34" stop-color="#8F8882"/><stop offset=".5" stop-color="#6D6761"/><stop offset=".72" stop-color="#7F7770"/><stop offset="1" stop-color="#171513"/></linearGradient>'
            f'<linearGradient id="{uid}-tw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1A1816"/><stop offset=".3" stop-color="#F4F0EA"/><stop offset=".55" stop-color="#9C958D"/><stop offset="1" stop-color="#161412"/></linearGradient>'
            f'<linearGradient id="{uid}-rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBF8F2"/><stop offset=".4" stop-color="#8D867E"/><stop offset=".65" stop-color="#2B2825"/><stop offset="1" stop-color="#D9D3CA"/></linearGradient>'
            f'<radialGradient id="{uid}-dry" cx=".42" cy=".4" r=".7"><stop offset="0" stop-color="#D3A552"/><stop offset=".55" stop-color="#B07C2A"/><stop offset="1" stop-color="#6E4712"/></radialGradient>'
            f'<linearGradient id="{uid}-wet" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#F6B98C"/><stop offset=".45" stop-color="#F3E6D6"/><stop offset="1" stop-color="#A9E6C4"/></linearGradient>'
            f'<radialGradient id="{uid}-dome" cx=".4" cy=".36" r=".68"><stop offset=".6" stop-color="#201000" stop-opacity="0"/><stop offset="1" stop-color="#201000" stop-opacity=".5"/></radialGradient>'
            f'<g id="{uid}-t"><ellipse rx="19" ry="38" fill="#0F0D0C"/><ellipse rx="16" ry="35" fill="url(#{uid}-tw)"/></g></defs>'
            f'<path d="{body}" fill="url(#{uid}-ag)"/><path d="{cuts[0]}" fill="#14110F" opacity=".82"/><path d="{cuts[1]}" fill="#DAD0C8" opacity=".5"/><path d="{cuts[2]}" fill="#C08E7C" opacity=".34"/>{rope}{gem}</svg>')

def persimmons():
    """A persimmon branch let down from the corner of the page; the fruit ripens on the way to the poem."""
    def leaf(x, y, turn, k, c='#5E7443', v='#465A30'):
        return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M0 0C14 -26 44 -34 92 -4C56 24 20 24 0 0Z" fill="{c}"/><path d="M0 0C26 4 58 4 92 -4C56 24 20 24 0 0Z" fill="{v}"/></g>'
    def fruit(x, y, r, i, tilt):
        k = r / 40
        return (f'<path d="M{x} {y - r * 1.5:.0f}Q{x + 3} {y - r:.0f} {x} {y - r * .7:.0f}" stroke="#4B3423" stroke-width="{5 * k + 1:.1f}" fill="none"/><g transform="translate({x} {y}) rotate({tilt}) scale({k:.2f})" class="fruit" style="--n:{i}">'
                '<path class="skin" d="M0 -31C22 -38 45 -24 45 3C45 28 24 38 0 38C-24 38 -45 28 -45 3C-45 -24 -22 -38 0 -31Z"/><path class="dusk" d="M20 -33C36 -29 45 -16 45 3C45 28 24 38 0 38C-13 38 -26 35 -34 28C10 32 34 10 20 -33Z"/>'
                '<path d="M-33 -4C-32 -14 -26 -20 -19 -22" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none" opacity=".55"/><path d="M0 -28C-8 -40 -24 -38 -30 -28C-22 -26 -20 -18 -12 -17C-8 -12 -4 -10 0 -14C4 -10 8 -12 12 -17C20 -18 22 -26 30 -28C24 -38 8 -40 0 -28Z" fill="#6E7A45"/><circle cy="-28" r="5" fill="#4B3423"/></g>')
    return ('<svg class="kaki" viewBox="0 0 340 430" aria-hidden="true"><g class="sway"><g fill="none" stroke="#4B3423" stroke-linecap="round"><path d="M352 -14C300 30 262 44 214 92C176 130 150 168 118 200" stroke-width="13"/><path d="M262 48C268 96 260 150 238 203" stroke-width="8"/><path d="M196 110C160 108 120 104 84 120" stroke-width="6"/><path d="M252 150C274 180 288 212 290 250" stroke-width="5"/></g>'
            f'{leaf(300, 26, 150, .8)}{leaf(92, 118, 196, .85, "#71884F", "#566B3B")}{leaf(182, 128, 74, .72)}{leaf(250, 166, 24, .8, "#71884F", "#566B3B")}{leaf(136, 184, 172, .7)}{leaf(268, 88, -8, .62)}'
            f'{fruit(84, 184, 38, 0, -5)}{fruit(118, 270, 46, 1, 4)}{fruit(238, 262, 42, 2, -3)}{fruit(290, 300, 36, 3, 6)}{leaf(122, 206, 128, .5, "#71884F", "#566B3B")}</g></svg>')

def vacuum():
    """The robot vacuum on its back, not run for three years: gearbox open, brush roller snapped, the ring caught between two gears."""
    rnd = random.Random(21)
    def gear(name, x, y, n, turn, c, dark):
        r = n * 5; pts = []
        for i in range(n):
            for a, q in ((-.27, r - 6), (-.15, r + 6), (.15, r + 6), (.27, r - 6)): t = (i + a) * math.tau / n + math.radians(turn); pts.append(f'{q * math.cos(t):.1f} {q * math.sin(t):.1f}')
        holes = ''.join(f'<circle cx="{r * .56 * math.cos(k * math.tau / 5):.0f}" cy="{r * .56 * math.sin(k * math.tau / 5):.0f}" r="{r * .15:.0f}" fill="#17181A"/>' for k in range(5)) if n > 12 else ''
        return f'<g transform="translate({x} {y})"><g class="gear {name}"><path d="M{"L".join(pts)}Z" fill="{dark}" transform="translate(3 5)"/><path d="M{"L".join(pts)}Z" fill="{c}"/><circle r="{r * .8:.0f}" fill="none" stroke="{dark}" stroke-width="3"/>{holes}<circle r="{r * .2:.0f}" fill="#C9C5BC"/><circle r="{r * .09:.0f}" fill="#4A4844"/></g></g>'
    screw = lambda x, y: f'<g transform="translate({x} {y}) rotate({rnd.randint(0, 90)})"><circle r="11" fill="#17181A"/><circle r="8.500" fill="#A9A6A0"/><path d="M-6 0H6M0-6V6" stroke="#3A3936" stroke-width="2.500"/></g>'
    def roll(l, ragged):
        """Half of the roller, drawn from its axle at 0 to the break at l."""
        tear = f'L{l + 8} -34L{l - 12} -20L{l + 14} -6L{l - 8} 8L{l + 10} 20L{l - 6} 36' if ragged else f'L{l} -36V36'
        tufts = ''.join(f'<path d="M{x} -36L{x + rnd.uniform(-7, 7):.0f} {-52 - rnd.uniform(0, 9):.0f}M{x + 5} 36L{x + 5 + rnd.uniform(-7, 7):.0f} {52 + rnd.uniform(0, 9):.0f}"/>' for x in range(22, l - 8, 7))
        fins = ''.join(f'<path d="M{x} -36Q{x + 26} 0 {x + 6} 36" stroke="#F08A4B" stroke-width="9"/>' for x in range(26, l - 34, 38))
        hair = ''.join(f'<path d="M{x:.0f} -39Q{x + rnd.uniform(-16, 16):.0f} 0 {x + rnd.uniform(-9, 9):.0f} 39" stroke="{rnd.choice(["#17120F", "#2A1E17", "#3C2C20"])}" stroke-width="{rnd.uniform(1.2, 2.4):.1f}"/>' for x in (rnd.uniform(18, l * .62) for _ in range(46)))
        return f'<rect x="-22" y="-11" width="40" height="22" rx="4" fill="#B9B5AC"/><g stroke="#6B6A66" stroke-width="3" stroke-linecap="round">{tufts}</g><path d="M12 -36{tear}H12Z" fill="#C9502A"/><g fill="none" stroke-linecap="round">{fins}{hair}</g><path d="M12 -36H{l - 6}V-24H12Z" fill="#fff" opacity=".16"/>'
    wheel = lambda x: f'<rect x="{x - 58}" y="372" width="116" height="256" rx="26" fill="#131416"/><rect x="{x - 40}" y="392" width="80" height="216" rx="22" fill="#4A4B4F"/>' + ''.join(f'<path d="M{x - 40} {y}l40 -13 40 13" stroke="#26272A" stroke-width="9" fill="none"/>' for y in range(418, 606, 23))
    arms = ''.join(f'<g transform="rotate({a})"><path d="M0 0L6 -62" stroke="#D9D5CC" stroke-width="9"/>' + ''.join(f'<path d="M6 -58Q{4 + d} -96 {d * 2.2 + 22} -142" stroke="#8A8882" stroke-width="2.200" fill="none"/>' for d in range(-12, 15, 4)) + '</g>' for a in (20, 146, 262))
    fluff = lambda x, y, r, n: '<g fill="none" stroke-width="1.700" opacity=".85">' + ''.join(f'<path d="M{x + rnd.uniform(-r, r):.0f} {y + rnd.uniform(-r, r) * .6:.0f}Q{x + rnd.uniform(-r, r) * 1.6:.0f} {y + rnd.uniform(-r, r):.0f} {x + rnd.uniform(-r, r):.0f} {y + rnd.uniform(-r, r) * .6:.0f}" stroke="{rnd.choice(["#A7A298", "#8B867C", "#C4BFB4", "#3A2E26"])}"/>' for _ in range(n)) + '</g>'
    ring = ('<g class="lost"><circle cy="14" r="41" fill="none" stroke="#1A1816" stroke-width="21"/><circle cy="14" r="41" fill="none" stroke="#8F8882" stroke-width="16"/><circle cy="14" r="41" fill="none" stroke="#26221F" stroke-width="9" stroke-dasharray="7 5 3 6 10 4"/><path d="M-39 26A41 41 0 0 1 -30 -14" fill="none" stroke="#F4F0EA" stroke-width="4"/>'
            '<circle cy="-34" r="25" fill="#1A1816"/><circle cy="-34" r="23" fill="#D9D3CA"/><circle cy="-34" r="19.500" fill="#B07C2A"/><path d="M-14 -40A16 16 0 0 1 6 -50Q-2 -36 -14 -40Z" fill="#E2BC72"/><g class="spark"><path d="M2 -40L11 -43 14 -34 6 -30Z" fill="#2BE36B"/><path d="M-3 -29L4 -26 0 -20 -7 -23Z" fill="#5CF29A"/><path d="M8 -27L13 -28 11 -22Z" fill="#FFA23A"/></g></g>')
    return ('<svg viewBox="0 0 1000 1000" aria-hidden="true"><ellipse cx="506" cy="522" rx="478" ry="474" fill="#211E1B" opacity=".22"/><circle cx="500" cy="500" r="470" fill="#17181A"/><circle cx="500" cy="500" r="456" fill="#3A3C40"/><circle cx="500" cy="500" r="430" fill="#2E3034"/>'
            '<path d="M92 400A420 420 0 0 1 908 400" fill="none" stroke="#1C1D20" stroke-width="9"/><path d="M120 340A415 415 0 0 1 470 86" fill="none" stroke="#6B6E74" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="446" y="96" width="108" height="120" rx="30" fill="#131416"/><circle cx="500" cy="156" r="42" fill="#D9D5CC"/><path d="M458 156A42 42 0 0 1 542 156Z" fill="#6B6A66"/>{wheel(140)}{wheel(860)}'
            f'<rect x="232" y="336" width="536" height="140" rx="20" fill="#0E0F10"/><g transform="translate(262 406)">{roll(262, True)}</g>'
            f'<rect x="282" y="548" width="436" height="300" rx="26" fill="#0E0F10"/><rect x="296" y="562" width="408" height="272" rx="18" fill="#1E2023"/>{fluff(360, 800, 54, 34)}{fluff(650, 606, 40, 24)}'
            f'{gear("g1", 432, 690, 18, 0, "#E9E3D4", "#9C9585")}{gear("g2", 582, 690, 12, 15, "#D8A93E", "#8A6518")}{gear("g3", 582, 790, 8, 22.5, "#E9E3D4", "#9C9585")}'
            f'{screw(318, 520)}{screw(682, 520)}{screw(318, 876)}{screw(682, 876)}{screw(300, 250)}{screw(700, 250)}<g transform="translate(262 236)" stroke-linecap="round">{arms}<circle r="24" fill="#D9D5CC"/><circle r="9" fill="#4A4844"/></g>'
            f'<g transform="translate(948 262) rotate(154)">{roll(250, True)}</g>{fluff(700, 300, 60, 30)}<g transform="translate(522 676)">{ring}</g></svg>')

items = season(2026, 'March'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
page('2026-03', '抢救回来了一点点 — Marginalia', bar(2026, 'March') + f"""
<main>
<section class="hero">{band('rh', n=3600)}
<button class="opal" aria-label="A dried-out opal in a silver ring. Rub it and the colour comes back."><canvas width="900" height="900"></canvas></button>
<h1 lang="zh"><span>抢救</span><span>回来了</span><span>一点点</span></h1></section>
<section class="found"><blockquote class="epi" lang="zh"><p>谁在大扫除时从三年没开过的扫地机器人的齿轮里翻出来了此失踪物品</p><a href="#t0323-2157">23 Mar 2026</a></blockquote>
<button class="bot" aria-label="A robot vacuum on its back, its brush roller snapped, a ring stuck in the gears. Press to get the ring out.">{vacuum()}</button></section>
<section class="posts">{"".join(rows)}</section>
{turn('2026-03')}
</main>""", 'family=Noto+Serif+SC:wght@400;600;900&family=Noto+Sans+SC:wght@400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-opal')

# ─── September 2025: down the oak. November 2025: the window nobody mended ───
import sep25 as sep, nov25 as nov
(ART / 'oak.svg').write_text(sep.bark(), encoding='utf-8')
def plainrows(items, extra=lambda i, p: ''):
    out = []
    for i, p in enumerate(items):
        n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
        out.append(f'<article class="post k-{p.kind} {size}" id="{p.id}" data-t="{p.date.day}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div>{extra(i, p)}</article>')
    return ''.join(out)
items = season(2025, 'September'); at = lambda k: next(p for p in items if p.id == k).html
NUT, REST = '走路上被橡果砸了。。', '此生已余无多，且歌且慢且行。'
assert NUT in at('t0930-1135') and REST in at('t0930-0032') and '松鼠不会恐高吗' in at('t0923-0954')
page('2025-09', '松鼠不会恐高吗 — Marginalia', bar(2025, 'September') + f"""
<main>
<section class="drop9">{sep.hero()}<h1 class="vh" lang="zh">松鼠不会恐高吗</h1></section>
<blockquote class="epi" lang="zh"><p>{NUT}</p><a href="#t0930-1135">30 Sep 2025</a></blockquote>
<section class="posts tree9"><div class="oak" aria-hidden="true"><div class="climb9">{sep.climber()}</div></div>{plainrows(items, lambda i, p: sep.twig(i) if i % 3 == 1 else '').replace('#F4EAD6', '#7A6644').replace('V110" fill="none" stroke="#fff"', 'V110" fill="none" stroke="#9A8A66"').replace('l-2 -9" fill="none" stroke="#F3DDBE"', 'l-2 -9" fill="none" stroke="#9A8A66"')}</section>
<section class="foot9"><a href="#t0930-0032" lang="zh">{REST}</a><div class="stump9" aria-hidden="true">{sep.flare()}</div>{sep.foot()}</section>
{turn('2025-09')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-oak')
items = season(2025, 'November')
MEND = ('哪个傻逼拖了大半年没修窗户终于是被寒风灌进被窝了', '我明天一定报修')
assert all(x in at('t1110-1957') for x in MEND)
page('2025-11', '拖了大半年没修窗户 — Marginalia', bar(2025, 'November') + f"""
<main>
<section class="pane"><canvas role="img" aria-label="A window with a long crack in it. The whole of November goes past outside: a full moon, yellow trees, a flock of birds, a snowstorm. The title is written with a finger on the fogged glass."></canvas><h1 class="vh" lang="zh">拖了大半年没修窗户</h1></section>
<blockquote class="epi" lang="zh"><p>{MEND[0]}</p><a href="#t1110-1957">10 Nov 2025</a></blockquote>
<div class="room11"><section class="posts">{plainrows(items)}</section><div class="side11" aria-hidden="true"><canvas></canvas></div></div>
<section class="cold"><a href="#t1110-1957" lang="zh">{MEND[1]}</a>{nov.bed(fox(262, 556, .62))}</section>
{turn('2025-11')}
</main>
<script>window.INK={nov.ink()}</script><script src="{v("window.js")}"></script>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-window')

# ─── December 2025: two arks, finished on time ───
import dec25 as dec
items = season(2025, 'December'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
ARKS = '造好的那一天，所有工作人员正常下班，我们目送着他们离开，然后登船，然后世界就毁灭了。'
assert ARKS in next(p for p in items if p.id == 't1231-0420').html and all(f'id="{k}"' in ''.join(rows) for k, _ in dec.ROOMS)
back_, fore_ = dec.yard()
page('2025-12', '所有工作人员正常下班 — Marginalia', bar(2025, 'December') + f"""
<main>
<section class="dock">{back_}<svg class="ark k2" viewBox="-20 -20 1040 470" aria-hidden="true">{dec.blocks()}{dec.ark("k2", dec.GREEN, "正常下班", 150, 4)}</svg><svg class="ark k1" viewBox="-20 -20 1040 470" aria-hidden="true">{dec.blocks()}{dec.ark("k1", dec.RED, "所有工作人员", 134, 3)}</svg>{fore_}{dec.crew()}<h1 class="vh" lang="zh">所有工作人员正常下班</h1></section>
<blockquote class="epi" lang="zh"><p>{ARKS}</p><a href="#t1231-0420">31 Dec 2025</a></blockquote>
<div class="voy"><section class="posts">{"".join(rows)}</section><div class="gauge aground">{dec.flood()}</div></div>
<section class="aboard">{dec.sea()}</section>
{turn('2025-12')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-ark')

# ─── February 2026: a copper sheet, a saw pulled by hand, then fire; a vertebra for each day ───
import itertools, feb26 as feb
items = season(2026, 'February'); rows = []; DAYS = len({p.date for p in items})
for d, ps in itertools.groupby(items, key=lambda p: p.date):
    ps = list(ps); inner = ''
    for p in ps:
        n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
        inner += f'<article class="post k-{p.kind} {size}" id="{p.id}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>'
    rows.append(f'<div class="dy"><div>{inner}</div><div class="spine">{feb.bone(len(rows), DAYS)}</div></div>')
SAW, LIFE = '激光切割是工作，手拉线锯是生活。', '这才是生活啊（瘫'
assert SAW in next(p for p in items if p.id == 't0207-1253').html and LIFE in next(p for p in items if p.id == 't0217-1720').html
page('2026-02', '手拉线锯是生活 — Marginalia', bar(2026, 'February') + f"""
{feb.defs()}<main>
<section class="smith"><canvas class="metal" role="img" aria-label="A copper sheet on a stained workbench. A jeweller's saw cuts an orchid with a vertebra in the middle out of it; then a torch turns it orange, red, purple, blue and black."></canvas>{feb.tools()}<h1 lang="zh"><span>手拉</span><span>线锯</span><span>是生活</span></h1>{feb.saw()}</section>
<blockquote class="epi" lang="zh"><p>{SAW}</p><a href="#t0207-1253">7 Feb 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<section class="worn"><canvas aria-hidden="true"></canvas>{feb.worn()}<a href="#t0217-1720" lang="zh">{LIFE}</a></section>
{turn('2026-02')}
</main>
<script src="{v("copper.js")}"></script>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-smith')

# ─── April 2026: the last month in the optics lab ───
import april26 as april
items = season(2026, 'April'); rnd = random.Random(414); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}" style="--c:{rnd.choice(april.CHIPS)};--q:{rnd.randint(-14, 14)}deg"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
TEN = '高强度上工七个小时喝了一杯星冰乐吃了一块蛋黄酥做了十组数据没有一个可信躺在实验室地上怀疑人生中'
assert TEN in next(p for p in items if p.id == 't0401-1740').html and '差不多该结束了' in next(p for p in items if p.id == 't0424-1343').html
page('2026-04', '差不多该结束了 — Marginalia', bar(2026, 'April') + f"""
<main>
<section class="hero bench">{april.lab()}{april.boxes()}</section>
<blockquote class="epi" lang="zh"><p>{TEN}</p><a href="#t0401-1740">1 Apr 2026</a></blockquote>
<section class="posts"><div class="sheet">{"".join(rows)}</div></section>
<button class="leave" aria-label="The lab on the last day. Take the respirator with the pink filters and go; the lights go out, all but the postdoc's.">{april.leaving()}</button>
{turn('2026-04')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-lab')

# ─── May 2026: glass beads loose in the continuous phase, then on a wire ───
items = season(2026, 'May'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'poem' if not p.clock else 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}">{persimmons() if not p.clock else ""}<div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
PHASE, GAZE = 'continuous phase竟然是翻译成连续相。好美好美的一个词。', '爱是一场旷日持久的凝视，或者默哀。'
assert PHASE in next(p for p in items if p.id == 't0510-1623').html and GAZE in next(p for p in items if p.id == 't0531-0418').html
page('2026-05', '连续相 — Marginalia', bar(2026, 'May') + f"""
<main>
<section class="hero phase"><h1 lang="zh">连续相</h1></section>
<blockquote class="epi" lang="zh"><p>{PHASE}</p><a href="#t0510-1623">10 May 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<section class="strand"><blockquote lang="zh"><p>爱是一场旷日持久的凝视，<br>或者默哀。</p><a href="#t0531-0418">31 May 2026</a></blockquote></section>
{turn('2026-05')}
</main>
<canvas class="beads" aria-hidden="true"></canvas>
<script src="{v("beads.js")}"></script>""", 'family=Noto+Sans+SC:wght@400;500&family=Noto+Serif+SC:wght@300;400;600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-beads')

# ─── July 2026: the things people left, packed in one box, driven to New York and put on a shelf ───
import things as box
items = season(2026, 'July'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
LEFT = '虽然我和这其中一半以上的人类都不再联系了，主要怪罪于我的性格缺陷，但是每次看到这些东西的时候心里还是很开心'
packed = next(p for p in items if p.id == 't0716-2229').html
assert LEFT in packed and all(w in packed for _, w, *_ in box.THINGS)
page('2026-07', '人类周边 — Marginalia', bar(2026, 'July') + f"""
<main>
<section class="hero"><i class="flap f-t"></i><i class="flap f-b"></i><i class="flap f-r"></i><div class="flap f-l"><h1 lang="zh"><span>人类</span><span>周边</span></h1><p class="whose" lang="zh" aria-live="polite"></p></div>
<div class="inside">{box.paper(1120, 900, 6)}{box.crate(watch)}</div></section>
<blockquote class="epi" lang="zh"><p>{LEFT}</p><a href="#t0716-2229">16 Jul 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section>
<div class="night"><canvas aria-hidden="true"></canvas>{box.car()}</div>
<div class="home">{box.room(watch)}</div>
{turn('2026-07')}
</main>""", 'family=Noto+Sans+SC:wght@400;500;900&family=Ma+Shan+Zheng&family=Noto+Serif+SC:wght@600&family=Bricolage+Grotesque:wght@400;600;800', 'i-box')

# ─── June 2026: the Big Dipper at the southernmost point, low enough to take hold of ───
import june26 as june
items = season(2026, 'June'); rnd = random.Random(622); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}" style="--i:{rnd.choice((0, 1, 2, 3, 4, 5))};--s:{min(1, n / 600):.2f}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
SOUTH = '这可能是我过去几年与未来几年里能抵达的最南端了。'
assert SOUTH in next(p for p in items if p.id == 't0619-1633').html and '我感觉伸手就能抓到' in next(p for p in items if p.id == 't0622-0209').html
page('2026-06', '伸手就能抓到 — Marginalia', bar(2026, 'June') + f"""
<main>
<section class="hero low"><canvas aria-hidden="true"></canvas>{june.point()}<h1 lang="zh"><span>伸手</span><span>就能抓到</span></h1></section>
<blockquote class="epi" lang="zh"><p>{SOUTH}</p><a href="#t0619-1633">19 Jun 2026</a></blockquote>
<section class="posts"><svg class="chain" aria-hidden="true"></svg>{"".join(rows)}</section>
<div class="alley">{june.lane()}</div>
{turn('2026-06')}
</main>""", 'family=Noto+Sans+SC:wght@200;400;500&family=Bricolage+Grotesque:wght@400;600;800', 'i-low')

# ─── August 2026: one whole day, eight in the morning to the moon in the window ───
import aug26 as aug
items = season(2026, 'August'); rows = []
for p in items:
    n = len(b.plain(p.html)); size = 'short' if n < 26 and '<img' not in p.html and '<video' not in p.html else ''
    rows.append(f'<article class="post k-{p.kind} {size}" id="{p.id}"><div class="meta">{when(p)}</div><div class="said" lang="{p.lang}">{said(p)}</div></article>')
DAY = '早上八点出门去医院，去吃肠粉，去逛书店，去公园晒太阳，去电影院看阮玲玉，去吃中亚菜。晚上七点回到家洗澡，躺床上翻邮件，扭头发现月亮在看我，好，好。'
assert DAY in next(p for p in items if p.id == 't0825-2022').html and '适合睡公园' in next(p for p in items if p.id == 't0825-1234').html
page('2026-08', '适合睡公园 — Marginalia', bar(2026, 'August') + f"""
<main>
<section class="day"><div class="view"><i class="sun"></i>{aug.far()}{aug.street()}{aug.shadow()}<i class="dusk"></i>{aug.lights()}<h1 lang="zh"><span>适合</span><span><i>睡</i>公园</span></h1><time class="clock">08:00</time></div></section>
<blockquote class="epi" lang="zh"><p>{DAY}</p><a href="#t0825-2022">25 Aug 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{turn('2026-08')}
</main>
{aug.shade()}""", 'family=Noto+Sans+SC:wght@400;500;900&family=Noto+Serif+SC:wght@600;900&family=Bricolage+Grotesque:wght@400;600;800', 'i-day')

# ─── September 2026: a subway car, its loose screws, and the pretty pliers ───
import sep26 as sept
items = season(2026, 'September'); rows = []; rnd = random.Random(930)
SCREWS = '每次看到地铁车厢顶上个别松掉的或者拧歪了的螺丝我都想掏出我的漂亮钳子把它拧好'
assert SCREWS in items[-1].html and items[-1].id == 't0930-0331' and set(sept.BANDS) <= {p.id for p in items}
PLAIN = {'t0907-0042', 't0907-0908', 't0919-0145', 't0922-1929', 't0926-2144', 't0929-0437'}  # these stay on the plain enamel
strip = []
for p in items:
    n = len(b.plain(p.html)); shots = len(re.findall(r'<img|<video', p.html))
    size = 'wide' if n > 420 else 'pics' if shots > 1 else 'pic' if shots else 'mid' if n > 60 else 'short'
    tint = f' c{rnd.randrange(5)}' if size == 'short' and p.id not in PLAIN and rnd.random() < .62 else ''
    loose = rnd.randrange(4); tall = n > 420 or shots
    turn_ = rnd.uniform(.35, .6) if tall else rnd.uniform(.9, 2.1)
    turn_ *= -1 if loose in (0, 3) else 1
    strip.append(f'<article class="post k-{p.kind} {size}{tint}" id="{p.id}" style="--t:{turn_:.2f}deg;--o:{("100% 100%", "0 100%", "100% 0", "0 0")[loose]}">{sept.corners(p.id, loose)}<p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>')
    if p.id in sept.BANDS: rows.append(f'<div class="strip14">{"".join(strip)}</div>{sept.BANDS[p.id]()}'); strip = []
rows.append(f'<div class="strip14">{"".join(strip)}</div>')
page('2026-09', '把它拧好 — Marginalia', sept.defs() + bar(2026, 'September') + f"""
<main>
<section class="hero14"><i class="lamp14"></i><h1 lang="zh" aria-label="把它拧好">{"".join(sept.plate(i, c, 1 if c == '拧' else None) for i, c in enumerate('把它拧好'))}</h1>{sept.hand_svg()}</section>
<blockquote class="epi" lang="zh"><p>{SCREWS}</p><a href="#t0930-0331">30 Sep 2026</a></blockquote>
<section class="posts">{"".join(rows)}</section>
{sept.market()}
{turn('2026-09')}
</main>""", 'family=ZCOOL+QingKe+HuangYou&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-screw')

# ─── October 2026: a stimulation is a big bang; the page cools down from it ───
import oct26 as glow
glow.bake(ART); items = season(2026, 'October'); rows = []; side = 0
GLOW = '我们就是一个脑配一条脊髓，产生一些无意义的杂乱的聒噪的信号，像电视机的雪花点。我们都是宇宙诞生时的余晖。'
HUTS = '可能我是这世界上仅剩的还会想念那几间茅草房子的人。'
SUTRA = '观自在菩萨行深般若波罗蜜多时照见五蕴皆空度一切苦厄舍利子色不异空空不异色色即是空空即是色受想行识亦复如是舍利子是诸法空相不生不灭不垢不净不增不减是故空中无色无受想行识无眼耳鼻舌身意无色声香味触法无眼界乃至无意识界无无明亦无无明尽乃至无老死亦无老死尽无苦集灭道无智亦无得以无所得故菩提萨埵依般若波罗蜜多故心无挂碍无挂碍故无有恐怖远离颠倒梦想究竟涅槃三世诸佛依般若波罗蜜多故得阿耨多罗三藐三菩提故知般若波罗蜜多是大神咒是大明咒是无上咒是无等等咒能除一切苦真实不虚故说般若波罗蜜多咒即说咒曰揭谛揭谛波罗揭谛波罗僧揭谛菩提萨婆诃'
by_id = {p.id: p for p in items}
assert GLOW in by_id['t1006-0644'].html and HUTS in by_id['t1003-0517'].html and '伊苏林迪竹节虫' in by_id['t1025-1145'].html and '刻着心经' in by_id['t1027-1109'].html
SCENES15 = {'t1015-1543': f'<div class="band15 night15" data-vid="{v("glow/brains.mp4")}">{glow.desk(fox(1240, 372, .8))}</div>', 't1025-1145': f'<div class="band15 fen">{glow.reeds()}</div>', 't1027-1109': f'<div class="band15 ring15b"><canvas data-text="{SUTRA}" role="img" aria-label="A thin round silver bangle, the Heart Sutra cut round and round it in one slanting line, and a length of red cord wound on, turning."></canvas></div>'}
leg = []
for i, p in enumerate(items):
    n = len(b.plain(p.html)); bg, ink_, warm = glow.heat(i / (len(items) - 1)); shots = '<img' in p.html or '<video' in p.html
    leg.append(f'<article class="post k-{p.kind} {"wide15" if n > 700 else "l" if side % 2 else "r"} {"full" if n > 64 or shots else "bare"}" id="{p.id}" style="--b:{bg};--k:{ink_};--w:{warm}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>'); side += 1
    if p.id in SCENES15: rows.append(f'<div class="leg15">{"".join(leg)}</div>{SCENES15.pop(p.id)}'); leg = []
rows.append(f'<div class="leg15">{"".join(leg)}</div>'); assert not SCENES15
page('2026-10', '宇宙诞生时的余晖 — Marginalia', bar(2026, 'October') + f"""
<main>
<section class="hero15" data-brain="{v("glow/brain.jpg")}"><canvas aria-hidden="true"></canvas><h1 lang="zh" aria-label="宇宙诞生时的余晖"><span><i>宇</i><i>宙</i><i>诞</i><i>生</i></span><span><i>时</i><i>的</i><i>余</i><i>晖</i></span></h1></section>
<blockquote class="epi" lang="zh"><p>{GLOW}</p><a href="#t1006-0644">6 Oct 2026</a></blockquote>
<section class="posts"><svg class="trace15" aria-hidden="true"><defs><linearGradient id="tr15" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="9000">{"".join(f'<stop offset="{o}" stop-color="#{c}"/>' for o, c in glow.WARM)}</linearGradient></defs><path/></svg>{"".join(rows)}</section>
<section class="hill15"><img src="{v("glow/hill.jpg")}" alt="A mountainside at night after a fire: terraced fields still glowing, a few thatched huts, a bare tree." loading="lazy"><canvas data-embers="{glow.embers()}" aria-hidden="true"></canvas><blockquote class="last15" lang="zh"><p>{HUTS}</p><a href="#t1003-0517">3 Oct 2026</a></blockquote></section>
{turn('2026-10')}
</main><script defer src="{v('glow.js')}"></script>""", 'family=Noto+Serif+SC:wght@600;900&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-glow')

# ─── November 2026: the building on Broadway, a post to a window ───
import nov26 as pane; pane.bake(ART, '后现代玻璃花窗'); items = season(2026, 'November')
LIVED = '二〇二六年十一月五日。真没想过我能活到今天……'
HEALED = ('我突然又开始笃信我能熬到我们的技术可以使我彻底痊愈的那一天了。', '那时候我们不再需要刀片酒精mect，不再需要考虑药物带来的体重自杀率增幅，西西弗斯也不再需要担心石头再次落下来，我们可以看看太阳和心爱的人一起走在街上。')
by_id = {p.id: p for p in items}
assert LIVED in by_id['t1105-1146'].html and ''.join(HEALED) in by_id['t1125-0005'].html and '柱子歪了' in by_id['t1108-0204'].html and "Don't pull" in b.plain(by_id['t1124-0309'].html).replace('’', "'") and '李42' in by_id['t1124-1423'].html and '截鹤续凫' in by_id['t1125-2158'].html and '晚霞' in by_id['t1102-1713'].html
def lit(k, name, about): return (k, f'<div class="pic16" role="img" aria-label="{about}" style="background-image:url({v(f"glass/{name}.jpg")})"></div>')
WITH = {'t1104-1240': lit(3, 'swallows', 'Two blue swallows in stained glass.'), 't1124-1423': lit(4, 'li42', 'A golden retriever in stained glass, in mid-air, a bone in her mouth.'), 't1125-2158': lit(4, 'birds', 'Stained glass: a crane on short orange legs, looking at a duck on very long ones.'),
        't1124-0309': (3, '<div class="wall16"><button type="button" class="alarm16" aria-label="Fire alarm"><svg viewBox="0 0 200 250" aria-hidden="true"><rect x="10" y="14" width="184" height="232" rx="12" fill="#05060B"/><rect x="6" y="6" width="184" height="232" rx="12" fill="#C9281F"/><rect x="6" y="6" width="184" height="232" rx="12" fill="none" stroke="#F0665A" stroke-width="3"/><rect x="28" y="66" width="140" height="150" rx="6" fill="#8F1712"/><circle cx="22" cy="22" r="4" fill="#7A120E"/><circle cx="174" cy="22" r="4" fill="#7A120E"/><text x="98" y="48" text-anchor="middle" font-size="25" font-weight="800" fill="#fff">Don’t pull</text><g class="pull16"><path d="M44 92H152V122Q152 130 144 130H120V176Q120 188 98 188T76 176V130H52Q44 130 44 122Z" fill="#F4F1EA"/><path d="M44 116H152V122Q152 130 144 130H120V176Q120 188 98 188T76 176V130H52Q44 130 44 122Z" fill="#CFC9BD"/></g></svg></button></div>')}
cells = []
for i, p in enumerate(items):
    n, shots = len(b.plain(p.html)), p.html.count('<img') + p.html.count('<video')
    k = pane.wants(n, shots)
    if p.id in WITH: k = 6 - WITH[p.id][0]
    cells.append((k, f'<article class="post k-{p.kind}{" big" if n < 40 and not shots else ""}{" long" if n > 700 else ""}" id="{p.id}"><div class="pane16"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></div></article>'))
    if p.id in WITH: cells.append(WITH[p.id])
    if p.id in ('t1102-1713', 't1108-0204'): cells.append((6, p.id))
FULL16 = {'t1102-1713': f'<div class="road16" role="img" aria-label="Stained glass: a motorway at dusk, orange and crimson and violet, two cars ahead with their tail lights on."><img src="{v("glass/sunset.jpg")}" alt="" loading="lazy"></div>',
          't1108-0204': '<div class="lean16" aria-hidden="true">' + ''.join(f'<i style="--n:{n}"></i>' + ('<button type="button" tabindex="-1"></button>' if n == 2 else '<b></b>' if n < 4 else '') for n in range(5)) + f'<svg class="sit16" viewBox="0 0 260 300">{fox(130, 80, .9)}</svg></div>'}
storeys = []
for i, row in enumerate(pane.floors(cells)):
    if row[0][1] in FULL16: storeys.append(FULL16[row[0][1]]); continue
    storeys.append(f'<div class="floor16">' + ''.join(f'<div class="bay16 w{k}{"" if html else " none"}" style="--p:{(i * 5 + j * 3) % 4};--q:{(i * 37 + j * 61) % 100}%">{html or ""}</div>' for j, (k, html) in enumerate(row)) + '</div>')
title16 = ''.join(f'<i class="t16" style="--n:{i}">{c}</i>' for i, c in enumerate('后现代玻璃花窗'))
page('2026-11', '后现代玻璃花窗 — Marginalia', bar(2026, 'November') + f"""
<style>:root{{--panes:url({v("glass/panes.jpg")});--title:url({v("glass/title.jpg")})}}</style>
<main>
<section class="hero16"><div class="wall0">{"".join(f'<s style="--p:{(i * 7 + i // 9) % 4};--q:{i * 41 % 100}%;--d:{i * 29 % 17}"></s>' for i in range(29))}<h1 lang="zh" aria-label="后现代玻璃花窗">{title16}</h1></div>{pane.scaffold('h', cols=9, rows=4, c='wide16')}{pane.scaffold('n', cols=3, rows=6, c='thin16')}{pane.LAMP}<b class="sign16" lang="en">Broadway</b></section>
<blockquote class="epi" lang="zh"><p>{LIVED}</p><a href="#t1105-1146">5 Nov 2026</a></blockquote>
<section class="posts">{"".join(storeys)}</section>
<section class="dawn16"><img src="{v("glass/dawn.jpg")}" alt="Stained glass, all of it: the sun at the end of a street, the scaffolding gone from the buildings, two people walking hand in hand." loading="lazy"><div class="spill16" aria-hidden="true"><img src="{v("glass/dawn.jpg")}" alt="" loading="lazy"></div><blockquote class="last16" lang="zh"><p>{HEALED[0]}</p><p>{HEALED[1]}</p><a href="#t1125-0005">25 Nov 2026</a></blockquote></section>
{turn('2026-11')}
</main><script defer src="{v('pane.js')}"></script>""", 'family=Noto+Serif+SC:wght@600;900&family=Noto+Sans+SC:wght@400;500;700&family=Bricolage+Grotesque:wght@400;600;800', 'i-pane')

# ─── December 2026: following the elephants ───
import json, dec26 as herd; herd.bake(ART); items = season(2026, 'December'); by_id = {p.id: p for p in items}
AWAY = 'All in all, 我想大学南路，想亮马桥，想采寿里。'
YET = ('谁知道这是不是真的last human feeling year呢', '但我知道后天可以跟小九看电影，圣诞节可以跟徐瀚培吃好吃的', '末日赶紧来吧')
assert AWAY in by_id['t1204-0555'].html and all(x in by_id['t1215-1359'].html for x in YET) and b.plain(by_id['t1216-2303'].html).strip() == '想跟着大象迁徙' and all(x in by_id for x in ('t1210-1503', 't1211-1721', 't1211-1918', 't1213-1255'))
cut17 = [p.id for p in items].index('t1216-2303'); size17 = [(len(b.plain(p.html)), p.html.count('<img') + p.html.count('<video')) for p in items]
rows17 = [f'<article class="post {d} k-{p.kind}{" big" if n < 46 and not k else ""}{" long" if n > 420 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>' for p, (n, k), d in zip(items, size17, herd.place(size17))]
def lane17(got): return f'<div class="lane17"><svg class="track17" aria-hidden="true"></svg>{"".join(got)}</div>'
page('2026-12', '想跟着大象迁徙 — Marginalia', bar(2026, 'December') + f"""
<main>
<section class="night17"><div class="sky17"></div><div class="hero17"><h1 lang="zh"><span>想跟着</span><span>大象</span><span>迁徙</span></h1></div>
<blockquote class="epi" lang="zh"><p>{AWAY}</p><a href="#t1204-0555">4 Dec 2026</a></blockquote>{lane17(rows17[:cut17])}</section>
<section class="yard17"><picture><source media="(max-aspect-ratio: 1/1)" srcset="{v("herd/yard-tall.jpg")}"><img src="{v("herd/yard.jpg")}" alt="Manzhouli in the snow: an elephant sitting on the ground, seen from behind. A calf has sat down on one side of him, a small person with a plush fox on the other. Goods wagons on the horizon." loading="lazy"></picture>{rows17[cut17]}</section>
<section class="day17">{lane17(rows17[cut17 + 1:])}</section>
<section class="bed17"><picture><source media="(max-aspect-ratio: 1/1)" srcset="{v("herd/bed-tall.jpg")}"><img src="{v("herd/bed.jpg")}" alt="An elephant asleep in the snow, her trunk curled round two tabby cats in their beds, a white cat shaped like a rice ball, and somebody in a green scarf with a plush fox." loading="lazy"></picture><blockquote class="last17" lang="zh">{"".join(f"<p>{x}</p>" for x in YET)}<a href="#t1215-1359">15 Dec 2026</a></blockquote></section>
{turn('2026-12')}
<canvas class="herd17" aria-hidden="true" data-src='{json.dumps({k: v(f"herd/{k}.jpg") for k in ("walk", "calf", "me", "shelf", "pot", "wire")})}'></canvas>
</main><script defer src="{v('herd.js')}"></script>""", 'family=Noto+Serif+SC:wght@900&family=Noto+Sans+SC:wght@400;500;700&family=Hanken+Grotesk:wght@400;500;700', 'i-herd')

# ─── December 2020 and January 2021: doors without locks ───
import jan21 as ajar
ajar.bake(ART)
items = season(2021, 'December–January'); assert [p.id for p in items] == ['dawn-on-the-island', 't1231-2354', 't0101-0528', 't0101-0604', 't0123-0718', 't0124-2321'] and '永远不会对我上锁' in items[2].html
rows = [f'<article class="post k-{p.kind} {"essay" if not p.clock else "short" if len(b.plain(p.html)) < 100 else ""}" id="{p.id}"><p class="meta">{when(p)}</p><div class="said" lang="{p.lang}">{said(p)}</div></article>' for p in items]
page('2021-01', '永远不会对我上锁 — Marginalia', bar(2021, 'December–January').replace('December–January 2021', 'December 2020–January 2021') + f"""
<main>
{ajar.walk((ajar.outside, ajar.hall), 0, 'in13', 'A yellow door in a dark green house, in the snow. It has a handle and no keyhole. It opens into the hall.', '<h1 lang="zh"><span>永远不会</span><span>对我上锁</span></h1><canvas class="snow13" data-n="150" data-s="3.4"></canvas>')}
<section class="wall13">{"".join(rows[:4])}</section>
{ajar.walk(ajar.TEN, 2, 'ten13', 'Ten doors, one behind the other: a glass of whisky, a cactus in a pot, the sun going up and down, the shore at low tide, a flower opening, a poem on a desk, the moon in bed under a quilt, two mittens hand in hand, a kiss on a mirror, a telephone off the hook')}
<section class="wall13 late13">{"".join(rows[4:])}</section>
<section class="home13"><div class="room13"><svg class="pic13" viewBox="0 -400 1600 1700" role="img" aria-label="Home, from the inside. The yellow door stands open on the snow, there are footprints up to it, and the little plush fox is in the armchair.">{ajar.inside(fox(0, 0))}</svg><canvas class="snow13" data-n="34" data-s="2.2"></canvas></div></section>
{turn('2021-01')}
</main><script defer src="{v('ajar.js')}"></script>""", 'family=Noto+Serif+SC:wght@500;600;900&family=Noto+Serif+TC:wght@500;600&family=Noto+Serif:wght@400;600&family=Bricolage+Grotesque:wght@400;600;800', 'i-ajar')

for old_, (first, by) in SPLIT.items():
    page(old_, 'Marginalia', f"""<main><p style="padding:3rem;font:400 1.1rem var(--ui)"><a href="/marginalia/{first}/">{next(i[3] for i in DRAWN if i[2] == first)}</a></p></main>
<script>(() => {{ const to = {{{",".join(f'"{m:02d}":"{x}"' for m, x in by.items())}}}, m = location.hash.match(/^#[tm]?(\\d\\d?)/); location.replace(location.pathname.replace('{old_}', m && to[m[1].padStart(2, '0')] || '{first}') + location.hash); }})();</script>""", 'family=Bricolage+Grotesque:wght@400', 'i-moved', css='read')

assert not {*DECOR, *SCENES} - used, f'no such post for a drawing: { {*DECOR, *SCENES} - used}'

def cover(i):
    y, s, slug, t, bg, ink, acc = i
    n = len(season(y, s))
    if slug == '2023-04':
        pic = f'<div class="c-bag">{watch("still")}</div><b class="c-hand" lang="zh">{t}</b>'
    elif slug == '2025-10':
        pic = f'<div class="c-low">{octo.cover()}</div><b class="c-same" lang="zh">同一个<br>月亮</b>'
    elif slug == '2024-04':
        pic = f'<div class="c-low">{belt.cover()}</div><b class="c-lastbus" lang="zh">{t}</b>'
    elif slug == '2024-05':
        pic = f'<div class="c-low">{play.cover()}</div><b class="c-hung" lang="zh">长达三天<br>的暑假</b>'
    elif slug == '2024-07':
        pic = f'<div class="c-low">{pool.cover()}</div><b class="c-pool" lang="zh">{t}</b>'
    elif slug == '2024-08':
        pic = f'<div class="c-low">{perch.cover()}</div><b class="c-far" lang="zh">{FAR}</b>'
    elif slug == '2024-09':
        pic = f'<div class="c-low">{zoo.cover()}</div><b class="c-zoo" lang="zh">{t}</b>'
    elif slug == '2024-10':
        pic = f'<div class="c-low">{hog.cover()}</div><b class="c-hog" lang="zh">高速上<br>那头野猪</b>'
    elif slug == '2024-11':
        pic = f'<i class="c-sheet"></i><b class="c-round" lang="zh">{t}</b>'
    elif slug == '2021-01':
        pic = f'<div class="c-low"><img src="{v("ajar/cover.jpg")}" alt="" loading="lazy"></div><b class="c-ajar" lang="zh">永远不会<br>对我上锁</b>'
    elif slug == '2021-02':
        pic = f'<div class="c-basket">{basket().replace("bk", "bkc")}</div><div class="c-slip" lang="zh"><b>{t}</b><i></i></div>'
    elif slug == '2023-09':
        pic = f'<div class="c-low c-flat9">{home.cover()}</div>'
    elif slug == '2023-12':
        pic = f'<div class="c-low">{long_.cover()}</div><b class="c-longer" lang="zh"><i>以</i><i>后</i><i>还</i><i>长</i></b>'
    elif slug == '2024-02':
        pic = f'<div class="c-low">{goya.cover()}</div><b class="c-plot" lang="zh">一亩<br>三分苦</b>'
    elif slug == '2024-01':
        pic = f'<img src="/gallery/marginalia/2023/2023-04-07_0542_1.jpg" alt=""><b class="c-day" lang="zh">{t}</b>'
    elif slug == '2025-03':
        pic = f'<div class="c-low">{hall.cover()}</div>'
    elif slug == '2025-05':
        pic = f'<div class="c-low">{pond.cover()}</div><b class="c-pond" lang="zh">捕鱼大师</b>'
    elif slug == '2025-04':
        pic = f'{small_maze()}<b class="c-pencil" lang="zh">忘记了<br>怎么走</b>'
    elif slug == '2024-03':
        pic = f'<div class="c-temple">{temple()}</div><b class="c-carved" lang="zh">{t}</b>'
    elif slug == '2024-06':
        pic = f'<div class="c-hills"><img src="{v('road/cover.jpg')}" alt="" loading="lazy"></div><div class="c-sign"><b lang="zh">{t}</b>{ARROW}</div>'
    elif slug == '2024-12':
        pic = f'<div class="c-low">{dryer.cover()}</div><b class="c-dry" lang="zh">忘记在了<br>烘干机里</b>'
    elif slug == '2025-01':
        pic = f'<div class="c-low">{chapel.cover()}</div><b class="c-cult" lang="zh">神祇或者<br>邪教头子</b>'
    elif slug == '2025-02':
        pic = f'<canvas data-lilies data-from=".13" aria-hidden="true"></canvas><b class="c-lily" lang="zh">{t}</b>'
    elif slug == '2021-09':
        pic = f'<div class="c-low"><img src="{v("blaze/cover.jpg")}" alt="" loading="lazy"></div><b class="c-blaze" lang="zh">一簇<br>野火</b>'
    elif slug == '2021-10':
        pic = f'<div class="c-low"><img src="{v("omamori/cover.jpg")}" alt="" loading="lazy"></div><b class="c-safe">safe or study</b>'
    elif slug == '2021-11':
        pic = f'<div class="c-isle">{isle("isc")}</div><b class="c-fire" lang="zh">世纪末<br>烟火</b>'
    elif slug == '2022-06':
        pic = f'<div class="c-low"><img src="{v("castle/cover.jpg")}" alt="" loading="lazy"></div><b class="c-keep" lang="zh"><i>静谧</i><i>城堡</i></b>'
    elif slug == '2022-08':
        pic = '<div class="c-lanes" lang="zh">' + ''.join(f'<span class="on-{g}"><b class="is-{c}">{z}</b>{car(c)}</span>' for z, c, g in LANES) + '</div>'
    elif slug == '2023-01':
        drift = '<svg viewBox="0 0 300 200"><path d="M0 150Q50 128 110 142T220 136T300 146V200H0Z" fill="#fff"/></svg>'
        pic = f'<div class="c-field">{genhe().split("<div")[0]}{drift}</div><b class="c-vast" lang="zh">北方<br>一片苍茫</b>'
    elif slug == '2026-01':
        pic = f'<div class="c-river">{coast(600, 800, 372, 560, 390, 84, 170, 210, 9, .62, more=leaving(150, 404, 92, 548))}</div><b class="c-flow" lang="zh">{t}</b>'
    elif slug == '2025-09':
        pic = f'<div class="c-low">{sep.cover()}</div>'
    elif slug == '2025-11':
        pic = f'<div class="c-low">{nov.cover()}</div>'
    elif slug == '2025-12':
        pic = f'<div class="c-low">{dec.cover()}</div>'
    elif slug == '2026-02':
        pic = f'<img src="{v("copper.jpg")}" alt=""><b class="c-sawn" lang="zh">手拉线锯<br>是生活</b>'
    elif slug == '2026-04':
        pic = f'<div class="c-low">{april.cover()}</div>'
    elif slug == '2026-05':
        pic = f'<img src="{v("beads.jpg")}" alt=""><b class="c-phase" lang="zh">{t}</b>'
    elif slug == '2026-03':
        pic = f'<div class="c-ring">{band("rc", 600, 800, 460, (300, 342, 128), 9, 186, 498, 18, .85)}</div><b class="c-saved" lang="zh">抢救回来了<br>一点点</b>'
    elif slug == '2026-07':
        some = {k: (f, a, z) for k, _, a, z, f in box.THINGS}
        inside = ''.join(f'<g transform="translate({x} {y}) rotate({t}) scale(.45)">{box.draw(k, some[k][0], watch).replace("t" + k, "c" + k)}</g>' for k, x, y, t in (('clothes', 92, 214, -5), ('hippo', 210, 218, 4), ('flask', 78, 312, -8), ('gwatch', 148, 304, 7), ('butterfly', 220, 316, 12)))
        pic = f'<div class="c-crate"><svg viewBox="0 0 300 400" preserveAspectRatio="none" aria-hidden="true"><rect x="22" y="148" width="256" height="222" fill="#7A5228"/><rect x="28" y="155" width="244" height="208" fill="#7FA3B5"/></svg><svg viewBox="0 0 300 400" aria-hidden="true">{inside}</svg></div><b class="c-packed" lang="zh">{t}</b>'
    elif slug == '2026-06':
        pic = f'<div class="c-low">{june.cover()}</div><b class="c-grab" lang="zh">伸手<br>就能抓到</b>'
    elif slug == '2026-08':
        pic = f'<div class="c-lawn">{aug.cover()}</div><b class="c-nap" lang="zh"><i>适合</i><i><u>睡</u>公园</i></b>'
    elif slug == '2026-12':
        pic = f'<div class="c-low"><img src="{v("herd/cover.jpg")}" alt="" loading="lazy"></div><b class="c-herd" lang="zh"><i>想跟着</i><i>大象迁徙</i></b>'
    elif slug == '2026-11':
        pic = f'<div class="c-low"><img src="{v("glass/cover.jpg")}" alt="" loading="lazy"></div>'
    elif slug == '2026-10':
        pic = f'<div class="c-low"><img src="{v("glow/cover.jpg")}" alt="" loading="lazy"></div><b class="c-glow" lang="zh"><i>宇宙诞生</i><i>时的余晖</i></b>'
    elif slug == '2026-09':
        pic = f'<div class="c-low">{sept.cover()}</div>'
    elif slug == '2023-10':
        pic = f'<div class="c-roof">{roof("rfc")}</div><div class="c-gull">{gull()}</div><b class="c-paint" lang="zh">挂机的<br>海鸥</b>'
    elif slug == '2021-03':
        pic = f'<div class="c-low"><img src="{v("k3/cover.jpg")}" alt="" loading="lazy"></div><b class="c-k3" lang="zh-Hant">想坐k3去<br>紅場餵鴿子</b>'
    elif slug == '2021-04':
        pic = f'<canvas class="city" aria-hidden="true"></canvas><b class="c-letter" lang="zh">{t}</b>{stamp(2).replace("sm2", "smc")}'
    elif slug == '2022-05':
        pic = f'<div class="c-low"><img src="{v("four/cover.jpg")}" alt="" loading="lazy"></div><b class="c-four" lang="zh">凌晨四点</b>'
    elif slug == '2022-03':
        pic = f'<b class="c-pup" lang="zh">国际<br>小狗日</b>{dog()}'
    elif slug == '2021-07':
        pic = f'<div class="c-low"><img src="{v("puddle/cover.jpg")}" alt="" loading="lazy"></div><b class="c-puddle" lang="zh-Hant">濕潤的彩虹</b>'
    elif slug == '2021-08':
        pic = f'<div class="c-low"><img src="{v("nest/cover.jpg")}" alt="" loading="lazy"></div><b class="c-nest" lang="zh-Hant">開始築巢</b>'
    elif slug == '2022-01':
        pic = f'<div class="c-low"><img src="{v("plate/cover.jpg")}" alt="" loading="lazy"></div><b class="c-mend" lang="zh">重新拼湊</b>'
    elif slug == '2021-12':
        pic = f'<div class="c-arm">{arm()}</div><b class="c-year" lang="zh">非常精彩<br>的一年</b>'
    elif slug == '2025-06':
        pic = f'<div class="c-low">{jun.cover()}</div><b class="c-gang" lang="zh">被一伙<br>武装分子<br>包围了</b>'
    elif slug == '2025-08':
        pic = f'<div class="c-low">{boe.cover()}</div>'
    elif slug == '2025-07':
        pic = f'<div class="c-room">{study("sc", False, "-70 108 1100 1467")}</div><b class="c-lull" lang="zh">{t}</b>'
    elif slug == '2022-09':
        pic = f'<div class="c-low"><img src="{v("field/cover.jpg")}" alt="" loading="lazy"></div><b class="c-farm" lang="zh"><i>还是</i><i>农村好</i></b>'
    elif slug == '2022-11':
        pic = f'{garden()}<div class="c-coat">{coat("cc", False, "190 200 1120 1493")}</div><b class="c-dream" lang="zh"><i>做梦</i><i>梦见</i></b>'
    elif slug == '2022-12':
        pic = f'<div class="c-low">{bears.cover()}</div><b class="c-pj" lang="zh"><i>黑色<br>小熊</i><i>印花<br>睡衣</i></b>'
    elif slug == '2023-02':
        pic = f'<div class="c-low">{press.cover()}</div><b class="c-press" lang="zh"><i>只會說</i><i>我想你了</i></b>'
    elif slug == '2023-05':
        pic = f'<div class="c-low"><img src="{v("band/cover.jpg")}" alt="" loading="lazy"></div><b class="c-band" lang="zh"><i>在那个</i><i>世界里</i></b>'
    elif slug == '2023-06':
        pic = f'<div class="c-low">{feast.cover()}</div><b class="c-mango" lang="zh"><i>像我的</i><i>人生</i></b>'
    elif slug == '2023-07':
        pic = f'<div class="c-cups">{pyramid([['t0714-1244'], ['t0817-1929', 't0714-1217']], False)}</div><b class="c-marker" lang="zh">{t}</b>'
    else:
        k = (y * 4 + 'WinterSpringSummerAutumn'.index(s)) % 3
        pic = f'<b class="c-type p{k}" lang="zh" style="--l:{len(t)}">{t}</b>'
    name = b.plain(t)
    tidy = lambda x: x.replace('<div', '<span').replace('</div>', '</span>')
    return (f'<li class="bk" style="--n:{n};--l:{len(name)};--bg:{bg};--ink:{ink};--acc:{acc}"><a href="/marginalia/{slug}/" aria-label="{name}, {s} {y}, {n} pieces">'
            f'<span class="spine s-{slug}" aria-hidden="true"><b lang="zh">{name}</b><i>{s}</i></span>'
            f'<span class="cover c-{slug}" aria-hidden="true"><span class="c-mast">Marginalia</span><span class="c-date">{s} {y}</span>{tidy(pic)}<span class="c-n">{n} pieces</span></span></a></li>')

# ─── every piece as a dot: the day it was written across, the hour down, from six in the morning round to six ───
FROM = min(p.date for p in everything) - dt.timedelta(16)
SPAN = (max(p.date for p in everything) - FROM).days + 16
def spot(p):
    h, m = map(int, p.clock.split(':'))
    return (p.date - FROM).days, ((h - 6) % 24) * 60 + m
def sky(posts=None, start=FROM, span=SPAN):
    day, night = [], []
    for p in everything if posts is None else posts:
        if p.clock:
            x, y = (p.date - start).days, spot(p)[1]; (day if y < 690 else night).append(f'M{x} {y}h0')
    return f'<svg class="dots" viewBox="0 0 {span} 1440" preserveAspectRatio="none" aria-hidden="true"><path class="day" d="{"".join(day)}"/><path class="night" d="{"".join(night)}"/></svg>'
def years(tag='span'):
    return ''.join(f'<{tag} style="left:{(max(dt.date(y, 1, 1), FROM) - FROM).days / SPAN * 100:.2f}%"><i>20</i>{y % 100}</{tag}>' for y in range(everything[0].date.year, everything[-1].date.year + 1))

def issue_of(p):
    return next((i for i in DRAWN if within(p, i[0], i[1])), None)

def home_of(p):
    if not p.clock and p.id == getattr(p, 'slug', ''): return f'/marginalia/{p.slug}/'
    hit = issue_of(p)
    return f'/marginalia/{hit[2] if hit else p.date.year}/#{p.id}'

last = everything[-1]
open_year, open_season = last.date.year, LONG[last.date.month - 1]
gathering = not issue_of(last)
case = ''
for y in range(2021, open_year + 1):
    li = ''.join(cover(i) for i in DRAWN if i[0] == y)
    if y == open_year and gathering:
        li += (f'<li class="next"><a href="/marginalia/{last.date.year}/"><span>{open_season} {y}, <br>still being gathered</span>'
               f'<svg viewBox="-90 -90 210 312" role="img" aria-label="The little plush fox, keeping the place.">{fox(0, 0)}</svg></a></li>')
    case += f'<li class="yr {"up" if y >= 2025 else "down"}{" fill" if y == open_year else ""}" style="--o:{open_year - y};--m:{max(1, sum(i[0] == y for i in DRAWN))}"><ol>{li}</ol><h2>{y}</h2></li>'
    if y == 2023: case += '<!--town-->'
    if y == 2024: case += '<!--hung-->'
def town():                                                                      # the way into the city: the gate of 西工大, the biggest picture on the board, the number 10 going by
    f = lambda n: f'/assets/city/{n}?v={hashlib.md5((b.ROOT / "assets/city" / n).read_bytes()).hexdigest()[:8]}'
    at = lambda y, z: 13.5 * (.5 - ((y - 4.95) * .98558 - (z - 4.4) * .16918) / 13.5)
    road = at(-.16, 7.3)
    wheel = lambda i, x: f'<g transform="translate({x} {road - .485:.3f})"><g class="roll"><g mask="url(#tw)"><image href="{f("wheel.jpg")}" x="-.53" y="-.53" width="1.06" height="2.12"/></g></g></g>'
    bus = (f'<g class="ten"><ellipse cx="0" cy="{road - .06:.3f}" rx="5" ry=".34" fill="#0A0C18" opacity=".5"/><g mask="url(#tb)"><image href="{f("bus.jpg")}" x="-5.2" y="{road + .374 - 3.9:.3f}" width="10.4" height="7.8"/></g>{wheel(0, -2.75)}{wheel(1, 2.55)}'
           f'<text x="-3.72" y="{road - 2.69:.3f}" font-size=".2" fill="#FF9A3D">10路</text></g>')
    return (f'<div class="shot south" style="left:{30 / 4.4:.2f}%;top:{40 / 9:.2f}%;width:{380 / 4.4:.2f}%;height:{226 / 9:.2f}%;--r:-.7deg;--x:50%;--c:#C8372D"><a href="/city/" title="大学南路" aria-label="大学南路"><svg viewBox="38 0 18 13.5" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
            f'<mask id="tb" maskUnits="userSpaceOnUse" x="-5.2" y="{road + .374 - 3.9:.3f}" width="10.4" height="3.9"><image href="{f("bus.jpg")}" x="-5.2" y="{road + .374 - 7.8:.3f}" width="10.4" height="7.8"/></mask>'
            f'<mask id="tw" maskUnits="userSpaceOnUse" x="-.53" y="-.53" width="1.06" height="1.06"><image href="{f("wheel.jpg")}" x="-.53" y="-1.59" width="1.06" height="2.12"/></mask></defs>'
            f'<image href="{f("stop.jpg")}" x="38" y="0" width="18" height="13.5"/><text class="gate" x="49.17" y="{at(5.30, 1.79) + .34:.3f}" font-size=".98">西北工业大学</text>'
            f'<text x="39.4" y="{at(2.85, 3.16) + .09:.3f}" font-size=".26" fill="#fff">10路</text><text x="39.4" y="{at(2.5, 3.16) + .05:.3f}" font-size=".135" fill="#fff">西工大南门</text>{bus}</svg><i></i></a></div>')
# the city, all of it on one cork board two shelves high: name, page, left, top, width, height in a board of 440 by 900, how crooked it hangs, where the pin went in, the pin
PINNED = [('采寿里', 'caishouli', 28, 280, 71, 90, -2.2, 52, '#E3B23A'), ('涠洲岛', 'weizhou', 109, 283, 130, 90, 1.4, 50, '#2F6FB0'), ('实验室', 'lab', 250, 280, 67, 90, 2.2, 50, '#2F8A5B'),
          ('亮马河', 'liangma', 26, 384, 172, 93, 1.1, 46, '#C8372D'), ('临江西路', 'linjiang', 208, 388, 138, 91, -1.8, 54, '#E9E4D6'),
          ('根河', 'genhe', 28, 490, 100, 115, -2.4, 47, '#E9E4D6'), ('望平街', 'wangping', 140, 491, 132, 84, 1.4, 52, '#E3B23A'), ('八楼天台', 'rooftop', 330, 284, 70, 92, 2.6, 45, '#C8372D'),
          ('巴山', 'bashan', 30, 616, 71, 180, -1.2, 50, '#C8372D'), ('夜里', 'night', 296, 578, 116, 90, .9, 50, '#2F6FB0'), ('高新四路', 'gaoxin', 178, 694, 84, 54, -1.5, 51, '#2F8A5B'), ('四月', 'april', 182, 766, 54, 70, -1.6, 50, '#E9E4D6'), ('Madison', 'madison', 246, 800, 64, 59, 1.8, 49, '#C8372D'), ('高速', 'gaosu', 284, 490, 124, 77, 1.7, 48, '#E3B23A'), ('文艺路', 'wenyilu', 326, 764, 94, 64, -1.1, 50, '#E3B23A'), ('机场', 'jichang', 329, 684, 90, 56, 1.2, 50, '#2F6FB0'), ('火车', 'huoche', 26, 813, 131, 55, .8, 50, '#2F8A5B'), ('纽约', 'niuyue', 268, 692, 54, 94, 1.5, 50, '#C8372D'),
          ('镇江', 'zhenjiang', 356, 386, 60, 76, -1.7, 50, '#E9E4D6'),
          ('大岛', 'island', 140, 588, 142, 99, -1.3, 50, '#C8372D'),
          ('西雅图', 'xiyatu', 109, 694, 60, 112, 1.6, 50, '#2F6FB0')]
def pinned():
    one = lambda t, p, x, y, w, h, r, n, c: (f'<div class="shot" style="left:{x / 4.4:.2f}%;top:{y / 9:.2f}%;width:{w / 4.4:.2f}%;height:{h / 9:.2f}%;--r:{r}deg;--x:{n}%;--c:{c}">'
        f'<a href="/city/{p}/" title="{t}" aria-label="{t}"><img loading="lazy" decoding="async" alt="" src="/assets/city/frame-{p}.jpg?v={hashlib.md5((b.ROOT / "assets/city" / f"frame-{p}.jpg").read_bytes()).hexdigest()[:8]}"><i></i></a></div>')
    return f'<li class="yr down pics"><ol><li class="cork"><b class="cast"></b><b class="side"></b><b class="face"></b>{town()}{"".join(one(*i) for i in PINNED)}</li></ol><h2 lang="zh">人间</h2></li>'
nav = '<nav class="ways" aria-label="Marginalia">{}<a href="/marginalia/' + undated[0].slug + '/">Undated</a><a href="/marginalia/rss/">RSS</a><a href="/">annemi.studio</a></nav>'
FACES = 'family=Bricolage+Grotesque:wght@400;600;800&family=Noto+Serif+SC:wght@200;400;600;900'
import room
under = '<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M3 11C40 4 88 6 132 9S236 15 297 6"/></svg>'
import wall as street
SPRAYED = next(p for p in everything if p.id == 't0715-0003' and p.date.year == 2021); assert '好好生活' in SPRAYED.html
ASKED = next(p for p in everything if p.id == 't0214-1803' and p.date.year == 2022); assert '写这个世界会好吗' in ASKED.html
page('index', 'Marginalia — Annemi Li', f"""<main><header class="top"><h1>Marginalia</h1>{nav.format('<a href="/marginalia/all/">Everything</a><a href="/city/" lang="zh">人间</a>')}</header>
<div class="shelf"><div class="top-board">{room.TOP}<p class="word" lang="zh"><span><i>写下的每个字都是我的个人历史，</i><i>我的碑铭。</i></span><span><i>在我的身后，</i><i>所有人都逐渐忘记我，</i></span><span><i>但只要还有人<em>读到我的文字{under}</em>，</i><i>就是在与我相识。</i></span></p></div>
<ol class="case">{case.replace("<!--town-->", '<li class="yr down bare" aria-hidden="true"></li>').replace("<!--hung-->", pinned())}<li class="brk" aria-hidden="true"></li></ol>
<div class="low-board">{room.LOW}</div>{room.CORDS}{room.BADGE}</div>
<a class="nights" href="/marginalia/all/"><span class="sky">{sky()}</span><b>Everything</b><span>All {len(everything):,} pieces, by the day and the hour they were written</span></a>
<section class="walk"><div class="street"><div class="road9"><a class="nite" href="{home_of(SPRAYED)}" aria-label="好好生活 我爱你" lang="zh">{street.wall()}</a><a class="noon" href="{home_of(ASKED)}" aria-label="这个世界会好吗？" lang="zh">{street.day()}<i></i></a></div></div></section></main>""",
     FACES + '&family=Long+Cang&family=Zhi+Mang+Xing&family=Liu+Jian+Mao+Cao&family=ZCOOL+KuaiLe&family=ZCOOL+QingKe+HuangYou&family=Ma+Shan+Zheng&family=Playfair+Display:ital,wght@1,900&family=ZCOOL+XiaoWei&family=Noto+Sans+SC:wght@200;900', 'i-wall')

def chart(posts, start, span, axis):
    return (f'<div class="chart" data-from="{start}" data-span="{span}"><div class="hours" aria-hidden="true"><span>06:00</span><span>noon</span><span>18:00</span><span>midnight</span><span>06:00</span></div>'
            f'<div class="sky">{sky(posts, start, span)}<svg class="pin" aria-hidden="true"><circle r="7"/></svg><a class="peek" hidden></a></div><div class="yrs">{axis}</div></div>')

# ─── Everything: the same dots, large, and a line for each piece ───
import json
down = everything[::-1]
texts = [b.plain(re.sub(r'<svg.*?</svg>', '', p.html, flags=re.S)) for p in down]
def line(p, t):
    if getattr(p, 'title', '') and not t.startswith(p.title): t = f'{p.title}  {t}'
    said_ = f'<span lang="{p.lang}">{b.esc(b.clip(t, 60))}</span>' if t else f'<span class="mute">{"Video" if "<video" in p.html else "Picture"}</span>'
    kind = '' if p.kind == 'thought' else f'<i>{b.KINDS[p.kind][1]}</i>'
    return (f'<li data-k="{p.kind}"><a href="{home_of(p)}"><time datetime="{p.date}{"T" + p.clock if p.clock else ""}">{p.date.day} {b.MONTHS[p.date.month - 1].title()}{" <b>" + p.clock + "</b>" if p.clock else ""}</time>{said_}{kind}</a></li>')
rows, k = '', 0
for y in range(down[0].date.year, down[-1].date.year - 1, -1):
    here = [(p, t) for p, t in zip(down, texts) if p.date.year == y]
    if here:
        rows += f'<section class="y" data-y="{y}"><h2>{y}</h2><ol>{"".join(line(p, t) for p, t in here)}</ol></section>'
count = lambda f: sum(map(f, everything))
kinds = ''.join(f'<button type="button" data-kind="{key}" aria-pressed="false">{en}<small>{count(lambda p: p.kind == key)}</small></button>' for key, (_, en, _) in b.KINDS.items() if count(lambda p: p.kind == key))
yrs = ''.join(f'<button type="button" data-year="{y}" aria-pressed="false">{y}<small>{count(lambda p: p.date.year == y)}</small></button>' for y in sorted({p.date.year for p in down}, reverse=True))
blob = json.dumps(texts, ensure_ascii=False, separators=(',', ':'))
(OUT / 'all').mkdir(exist_ok=True)
(OUT / 'all' / 'text.json').write_text(blob, encoding='utf-8')
page('all', 'Everything — Marginalia', f"""<header class="top"><p class="mastline"><a href="/marginalia/">Marginalia</a></p>{nav.format('<a href="/marginalia/">Issues</a>')}</header>
<main><h1>Everything</h1>
{chart(None, FROM, SPAN, years())}
<div class="sift" data-text="/marginalia/all/text.json?v={hashlib.sha256(blob.encode()).hexdigest()[:8]}"><div role="group" aria-label="Kind">{kinds}</div><div role="group" aria-label="Year">{yrs}</div><label><span class="sr">Search every piece</span><input type="search" placeholder="Search every piece" autocomplete="off"></label><button type="button" class="any">Open one at random</button><p aria-live="polite">{len(down):,} pieces</p><a class="full" hidden>Read them in full</a></div>
<div class="list">{rows}</div></main>""", FACES, 'i-all')

# ─── a year, a kind of writing, one piece: read in full, with the pictures out in the margin ───
HEAD = f"""<header class="top"><p class="mastline"><a href="/marginalia/">Marginalia</a></p>{nav.format('<a href="/marginalia/">Issues</a><a href="/marginalia/all/">Everything</a>')}</header>"""
PICS = re.compile(r'<div class="fig-row">\n(?:<figure.*?</figure>\n?)+</div>|<figure.*?</figure>', re.S)

def measure(src):
    """Width and height of a JPEG, so that the page keeps its place while pictures load."""
    f = ROOT / src.lstrip('/')
    if f.suffix.lower() not in ('.jpg', '.jpeg') or not f.exists(): return ''
    d = f.read_bytes(); i = 2
    while i < len(d) - 9:
        if d[i] != 0xFF: return ''
        n = int.from_bytes(d[i + 2:i + 4], 'big')
        if 0xC0 <= d[i + 1] <= 0xCF and d[i + 1] not in (0xC4, 0xC8, 0xCC):
            return f' width="{int.from_bytes(d[i + 7:i + 9], "big")}" height="{int.from_bytes(d[i + 5:i + 7], "big")}"'
        i += 2 + n
    return ''

def sized(h):
    def img(m):
        d = re.findall(r'\d+', measure(m[1]))
        return m[0] + (f' width="{d[0]}" height="{d[1]}" style="--w:{d[0]}px;--r:{int(d[0]) / int(d[1]):.3f}"' if d else '')
    h = re.sub(r'<img src="([^"]+)"', img, h)
    def still(m):
        d = re.findall(r'\d+', measure(m[1]))
        return m[0] + (f' style="--r:{int(d[0]) / int(d[1]):.3f}"' if d else '')
    return re.sub(r'<video src="[^"]+" poster="([^"]+)"', still, h)

def adrift(p):
    """Pieces that lost their dates: their dots find no day or hour to settle on, and wander."""
    rnd = random.Random(2123); bits = re.split(r'\n(?=<p class="gap">)', p.html.strip()); dots = out = ''
    for i, x in enumerate(bits, 1):
        q = [(rnd.uniform(5, 95), rnd.uniform(9, 91)) for _ in range(6)]
        move = f'@keyframes d{i}{{' + ''.join(f'{k * 100 / 6:.1f}%{{left:{a:.1f}%;top:{c:.1f}%}}' for k, (a, c) in enumerate(q + q[:1])) + '}'
        dots += f'<style>{move}</style><a href="#f{i}" style="left:{q[0][0]:.1f}%;top:{q[0][1]:.1f}%;animation:d{i} {rnd.uniform(150, 230):.0f}s ease-in-out infinite" aria-label="{b.esc(b.clip(b.plain(x), 24))}"></a>'
        out += f'<article class="lost{" big" if b.weight(b.plain(x)) <= 60 else ""}" id="f{i}">{x}</article>'
    axis = ''.join(f'<span style="left:{k * 100 / 3:.2f}%">{y}</span>' for k, y in enumerate((2021, 2022, 2023)))
    return (f'<div class="name"><h1 lang="zh">{b.esc(p.title)}</h1><p>{p.when}, {len(bits)} pieces</p></div>'
            f'<div class="chart"><div class="hours" aria-hidden="true"><span>06:00</span><span>noon</span><span>18:00</span><span>midnight</span><span>06:00</span></div><div class="sky adrift">{dots}<a class="peek" hidden></a></div><div class="yrs" aria-hidden="true">{axis}</div></div>'
            f'<div class="losts" lang="{p.lang}">{out}</div>')

def chip(i):
    return f'<a class="chip" href="/marginalia/{i[2]}/" style="--bg:{i[4]};--ink:{i[5]};--acc:{i[6]}"><span>{i[1]} {i[0]}</span><b lang="zh">{b.plain(i[3])}</b></a>' if i else ''

def piece(p, dated):
    own = not isinstance(p, b.Old)
    stamp = f'{p.date.day} {b.MONTHS[p.date.month - 1].title()}' + (f' <span>{p.clock}</span>' if p.clock else '')
    href = f'/marginalia/{p.slug}/' if own else f'#{p.id}'
    side = (f'<p class="facts"><a href="{href}"><time datetime="{p.date}{"T" + p.clock if p.clock else ""}">{stamp}</time></a>' + (f'<span>{b.esc(p.place)}</span>' if p.place else '')
            + (f'<i>{b.KINDS[p.kind][1]}</i>' if dated and p.kind != 'thought' else '') + ('<mark>Draft</mark>' if p.draft else '') + '</p>')
    if own:
        whole = p.kind == 'poem' or b.weight(p.text) <= 320 and p.kind != 'essay'
        text = (f'<h3><a href="{href}">{b.esc(p.title)}</a></h3>' if p.title else '') + (p.html.replace(' id="fn', ' data-fn="') if whole and 'fn-' not in p.html else f'<p>{b.esc(b.clip(p.text, 150))}</p><p class="go"><a href="{href}">Read it</a></p>')
        pics = ''
    else:
        html_ = sized(marked(p))
        pics = '\n'.join(PICS.findall(html_)); text = PICS.sub('', html_).strip()
    big = ' big' if p.kind != 'poem' and text and b.weight(b.plain(text)) <= 34 and '朋友：' not in text else ''
    body = (f'<div class="words{big}" lang="{p.lang}">{text}</div>' if text else '') + (f'<div class="pics{"" if text else " only"}">{pics}</div>' if pics else '')
    if pics and f'{p.date.year}-{p.id[1:]}' in JOINED:  # each picture stays with the words it was sent with
        body = ''
        for part in re.split(r'(?=<p class="gap">)|<!--gap-->', html_):
            pics, text = '\n'.join(PICS.findall(part)), PICS.sub('', part).strip()
            body += (f'<div class="words" lang="{p.lang}">{text}</div>' if text else '') + (f'<div class="pics{"" if text else " only"}">{pics}</div>' if pics else '')
    return f'<article class="piece k-{p.kind}" id="{p.id}">{side}{body}</article>'

def sheet(slug, name, posts, start, span, axis, groups, about, more=''):
    body = ''.join(f'<section class="part" id="{gid}"><header><h2>{gname}</h2>{chips}</header>{"".join(piece(p, dated) for p in ps)}</section>' for gid, gname, chips, ps, dated in groups)
    page(slug, f'{name} — Marginalia', f'{HEAD}<main><div class="name"><h1>{name}</h1><p>{len(posts):,} pieces</p></div>{chart(posts, start, span, axis)}{body}{more}</main>', FACES, 'i-read', css='read', about=about)

FEED = f'{b.SITE}/marginalia/feed.xml'
page('rss', 'RSS — Marginalia', f"""{HEAD}<main><div class="name"><h1>RSS</h1></div><div class="sub-feed"><p>Paste this address into a feed reader, and new pieces arrive there by themselves.</p>
<p class="addr"><code>{FEED}</code><button type="button" data-copy="{FEED}">Copy</button></p>
<ol>{"".join(f'<li><a href="/marginalia/{p.slug}/"><time datetime="{p.date}">{p.date.day} {b.MONTHS[p.date.month - 1].title()} {p.date.year}</time><span lang="{p.lang}">{b.esc(p.name)}</span></a></li>' for p in sorted(essays, key=lambda p: p.date, reverse=True)[:30])}</ol></div></main>""", FACES, 'i-read', css='read', about='Annemi Li — Marginalia, by RSS.')

all_years = sorted({p.date.year for p in everything})
for k, y in enumerate(all_years):
    mine = [p for p in everything if p.date.year == y]
    start, span = dt.date(y, 1, 1), 366 if y % 4 == 0 else 365
    groups, axis = [], ''
    for m in range(1, 13):
        ps = [p for p in mine if p.date.month == m]; at = (dt.date(y, m, 1) - start).days / span * 100
        axis += f'<a href="#m{m}" style="left:{at:.2f}%">{b.MONTHS[m - 1].title()}</a>' if ps else f'<span style="left:{at:.2f}%">{b.MONTHS[m - 1].title()}</span>'
        if ps: groups.append((f'm{m}', LONG[m - 1], chip(issue_of(ps[0])), ps, True))
    turn = ''.join(f'<a href="/marginalia/{all_years[j]}/"><span>{w}</span><b>{all_years[j]}</b></a>' if 0 <= j < len(all_years) else '<i></i>' for j, w in ((k - 1, 'Before'), (k + 1, 'After')))
    sheet(str(y), str(y), mine, start, span, axis, groups, f'Annemi Li — Marginalia, everything from {y}.', f'<nav class="turn" aria-label="Other years">{turn}</nav>')

PLURAL = {'essay': 'Essays', 'poem': 'Poems', 'travel': 'Travels', 'note': 'Notes', 'thought': 'Thoughts'}
for key in b.KINDS:
    mine = [p for p in everything if p.kind == key]
    if not mine: continue
    if key == 'thought':  # far too many for one page: they are read by year, or searched
        page(key, 'Thoughts — Marginalia', f'<meta http-equiv="refresh" content="0;url=/marginalia/all/?kind=thought">{HEAD}<main><p class="moved"><a href="/marginalia/all/?kind=thought">All {len(mine):,} thoughts</a></p></main>', FACES, 'i-read', css='read', about='Annemi Li — Marginalia, thoughts.')
        continue
    ys = sorted({p.date.year for p in mine}, reverse=True)
    axis = ''.join(f'<a href="#y{y}" style="left:{(max(dt.date(y, 1, 1), FROM) - FROM).days / SPAN * 100:.2f}%"><i>20</i>{y % 100}</a>' if y in ys else f'<span style="left:{(dt.date(y, 1, 1) - FROM).days / SPAN * 100:.2f}%"><i>20</i>{y % 100}</span>' for y in range(everything[0].date.year, everything[-1].date.year + 1))
    sheet(key, PLURAL[key], mine, FROM, SPAN, axis, [(f'y{y}', y, '', [p for p in mine[::-1] if p.date.year == y], False) for y in ys], f'Annemi Li — Marginalia, {PLURAL[key].lower()}.')

line_up = sorted(essays, key=lambda p: (p.date, p.path.name))
for k, p in enumerate(line_up):
    day = p.when or f'{p.date.day} {LONG[p.date.month - 1]} {p.date.year}'
    facts = f'<p><time datetime="{p.date}">{day}</time></p><p>{b.KINDS[p.kind][1]}{f", {p.minutes} min" if p.kind != "poem" and p.minutes > 1 else ""}</p>' + (f'<p>{b.esc(p.place)}</p>' if p.place else '') + ('<p><mark>Draft</mark></p>' if p.draft else '')
    turn = ''.join(f'<a href="/marginalia/{line_up[j].slug}/"><span>{w}</span><b lang="{line_up[j].lang}">{b.esc(line_up[j].name)}</b></a>' if 0 <= j < len(line_up) else '<i></i>' for j, w in ((k - 1, 'Before'), (k + 1, 'After')))
    h1 = f'<h1 lang="{p.lang}">{b.esc(p.title)}</h1>' if p.title else f'<h1 class="sr">{b.esc(p.name)}</h1>'
    if p.when:
        page(p.slug, p.name, f'{HEAD}<main>{adrift(p)}<nav class="turn" aria-label="Other pieces">{turn}</nav></main>', FACES, 'i-read', css='read', about=p.summary, kind='article')
        continue
    page(p.slug, p.name, f'{HEAD}<main class="one k-{p.kind}{" is-vertical" if p.vertical else ""}{"" if p.title else " bare"}">{h1}<aside>{facts}{"" if p.when else chip(issue_of(p))}</aside><div class="words" lang="{p.lang}">{sized(p.html)}</div><nav class="turn" aria-label="Other pieces">{turn}</nav></main>',
         FACES, 'i-read', css='read', about=p.summary, lang=p.lang, kind='article', image=b.quote(p.cover, safe='/:') if p.cover else '/assets/og.png')

# ─── the home page: every photo cut up, for assets/shards.js to put together again ───
def shards():
    import json, shutil, tempfile
    sheet_, data = ART / 'shards.jpg', ART / 'shards.json'
    found = [(src, html.unescape(alt), p) for p in everything if isinstance(p, b.Old) for src, alt in re.findall(r'<img src="([^"]+)" alt="([^"]*)"', p.html) if '_long.' not in src]
    names = [x[0].removeprefix('/gallery/marginalia/') for x in found]
    was = json.loads(data.read_text(encoding='utf-8')) if data.exists() and sheet_.exists() else {}
    if [x[0] for x in was.get('photos', [])] == names:
        cuts = [x[2] for x in was['photos']]
    elif shutil.which('swiftc'):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(['swiftc', '-O', str(Path(__file__).with_name('shards.swift')), '-o', t + '/shards'], check=True)
            r = subprocess.run([t + '/shards', str(sheet_), '50'], input='\n'.join(str(ROOT / x[0].lstrip('/')) for x in found), text=True, capture_output=True, check=True)
        cuts = [[int(n) for n in l.split()] for l in r.stdout.strip().split('\n')]
        print(f'主页碎片：{len(names)} 张照片')
    else:
        print('主页碎片没有更新：这台电脑没有 swiftc'); return
    posts, at = [], {}
    for _, _, p in found:
        if id(p) not in at:
            at[id(p)] = len(posts); t = re.split(r'(?:^|\s)(?:朋友|我妈|我)：', b.plain(PICS.sub('', p.html)))[0].strip()
            posts.append([home_of(p), f'{p.date.day} {b.MONTHS[p.date.month - 1].title()} {p.date.year}', b.clip(t, 60) if t else '', p.lang])
    data.write_text(json.dumps({'sheet': f'shards.jpg?v={hashlib.md5(sheet_.read_bytes()).hexdigest()[:8]}', 'cell': 50, 'photos': [[n, at[id(x[2])], c, x[1]] for n, x, c in zip(names, found, cuts)], 'posts': posts}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

if not DRAFTS: shards()

# Clear away pages whose Markdown is gone.
for f in OUT.glob('*/index.html'):
    if f.parent.name not in WROTE and '<!-- Written by _writing/' in f.read_text(encoding='utf-8'):
        f.unlink()
        if not any(f.parent.iterdir()): f.parent.rmdir()
        print(f'移除 {f.parent.relative_to(ROOT)}')
print(f'封面墙：{len(DRAWN)} 期')
