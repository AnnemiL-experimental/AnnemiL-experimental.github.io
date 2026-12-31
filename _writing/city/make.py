"""大学南路: one street, one day, from the sentence of 2024. python3 -B _writing/city/make.py
The street is modelled in street.metal and drawn by ../issues/herd.swift; delete a picture in assets/city/ to have it drawn again."""
import hashlib, html, json, math, pathlib, re, subprocess, tempfile
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent.parent; ART = ROOT / 'assets/city'; CY, H, W = 4.95, 13.5, 14.0
SEQ = [0, 1, 2, 9, 10, 11, 4, 3, 5, 6, 7, 8]; LONG = len(SEQ) * W                              # the same order as in street.metal
ART.mkdir(exist_ok=True)
def down(y, z): return .5 - ((y - CY) * math.cos(.17) - (z - 4.4) * math.sin(.17)) / H          # height on the picture, 0 at the top
WINDOWS = [(k, x, f) for k in SEQ if k not in (3, 9, 10, 11) for f in (0, 1) for x in (-1.75, 1.75)] + [(6, 1.75, 3), (6, -1.75, 4), (7, -1.75, 2), (7, 1.75, 3), (8, -1.75, 2), (8, 1.75, 3), (8, -1.75, 4), (8, 1.75, 5)] + [(8, 4.35, f) for f in range(6)] + [(11, 5.45, 0)]
def name(k, x, f): return f'{k}{"l" if x < 0 else "s" if x > 4 else "r"}{f}'
def bake():
    jobs = [dict(out=f'{ART}/s{k}.jpg', w=1680, h=1620, scene=j, kid=3, phase=0, cx=0, cy=CY, span=H, frames=0, cols=1) for j, k in enumerate(SEQ)]
    jobs += [dict(out=f'{ART}/u{k}.jpg', w=1680, h=1620, scene=SEQ.index(k), kid=3, phase=0, cx=0, cy=CY + H / math.cos(.17), span=H, frames=0, cols=1) for k in (6, 7, 8)]
    jobs.append(dict(out=f'{ART}/stop.jpg', w=1440, h=1080, scene=3, kid=3, phase=0, cx=5, cy=CY, span=H, frames=0, cols=1))      # the piece of street that stands on the shelf of Marginalia, x 38 to 56
    for k, x, f in WINDOWS:
        y = 4.05 + (f + .5) * 2.95 + .1; jobs.append(dict(out=f'{ART}/w{name(k, x, f)}.jpg', w=260, h=210, scene=SEQ.index(k), kid=3, phase=1, cx=x, cy=y - 4.64 * math.tan(.17) * -1 if 0 else y + (4.4 + .1) * math.tan(.17), span=1.75, frames=0, cols=1))
    jobs = [j for j in jobs if not pathlib.Path(j['out']).exists()]
    if not jobs: return
    t = pathlib.Path(tempfile.mkdtemp()); (t / 'j.json').write_text(json.dumps(jobs)); subprocess.run(['swiftc', '-O', str(HERE.parent / 'issues/herd.swift'), '-o', str(t / 'draw')], check=True, capture_output=True)
    subprocess.run([str(t / 'draw'), str(HERE / 'street.metal'), str(t / 'j.json')], check=True)
def sprites(src, jobs):
    jobs = [j for j in jobs if not pathlib.Path(j['out']).exists()]
    if not jobs: return
    t = pathlib.Path(tempfile.mkdtemp()); (t / 'j.json').write_text(json.dumps(jobs)); subprocess.run(['swiftc', '-O', str(HERE.parent / 'issues/herd.swift'), '-o', str(t / 'draw')], check=True, capture_output=True); subprocess.run([str(t / 'draw'), str(HERE / src), str(t / 'j.json')], check=True)
bake()
sprites('dog.metal', [dict(out=f'{ART}/{n}.jpg', w=240, h=160, scene=s, kid=0, phase=0, cx=-.05 - .05 * s, cy=.46, span=1.08, frames=f, cols=c) for n, s, f, c in (('42-walks', 0, 16, 4), ('42-sits', 1, 12, 4))])
sprites('bus.metal', [dict(out=f'{ART}/bus.jpg', w=1200, h=450, scene=0, kid=0, phase=0, cx=0, cy=1.6, span=3.9, frames=1, cols=1), dict(out=f'{ART}/wheel.jpg', w=160, h=160, scene=1, kid=0, phase=0, cx=0, cy=0, span=1.06, frames=1, cols=1)])
def river():                                                                          # 望平街: four stretches, by day and by night, and what stands in front of the walker
    m = pathlib.Path(tempfile.mkdtemp()) / 'w.metal'; s = (HERE / 'street.metal').read_text(); m.write_text(s[:s.index('static float bloom(')] + (HERE / 'wangping.metal').read_text())
    sprites(m, [dict(out=f'{ART}/wp-{n}{j}.jpg', w=1680 // d, h=1620 // d, scene=j, kid=3, phase=p, cx=0, cy=.8, span=H, frames=0, cols=1) for p, n, d in ((0, 'day', 1), (1, 'night', 1), (2, 'mask', 1)) for j in range(4)])
river()
def lane():                                                                           # 临江西路: three stretches, with the fire low and the fire high
    m = pathlib.Path(tempfile.mkdtemp()) / 'l.metal'; s = (HERE / 'street.metal').read_text(); m.write_text(s[:s.index('static float bloom(')] + s[s.index('static float2 ginkgo('):s.index('static float2 stretch(')] + (HERE / 'linjiang.metal').read_text())
    sprites(m, [dict(out=f'{ART}/lj-{n}{j}.jpg', w=1680, h=1620, scene=j, kid=3, phase=p, cx=0, cy=3.2, span=H, frames=0, cols=1) for p, n in ((0, 'day'), (1, 'night'), (2, 'mask')) for j in range(3)])
lane()
def roof():                                                                           # 八楼天台: three roofs by night and in the morning; the last stretch once for each thing that happens on it
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp())
    def cut(a, z): i = hd.index(a); return hd[i:hd.index(z, i)]
    (d / 'r.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float3 knee(', '\nstatic ') + '\n' + cut('static float2 fox(', '// ── he sits') + boys + (HERE / 'rooftop.metal').read_text())
    sprites(d / 'r.metal', [dict(out=f'{ART}/rf-{n}.jpg', w=1680, h=1620, scene=j, kid=3, phase=p, cx=0, cy=2.0, span=H, frames=0, cols=1) for n, j, p in [('night0', 0, 0), ('night1', 1, 0), ('night2', 2, 0), ('alone', 3, 0), ('two', 3, 1), ('wait', 3, 7), ('climb', 3, 8), ('hold', 3, 9), ('carry', 3, 10), ('cry', 3, 3), ('gone', 3, 2), ('home', 3, 6), ('day0', 0, 4), ('day1', 1, 4), ('day2', 2, 4), ('day3', 3, 4)]])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; assert hd.count(a) == 1 and hd.count(c) == 1
    w = hd.replace(a, 'if (u.scene == 1) return u.kid == 2 ? un(person(p - float3(.10, 0, .26), u.phase), boy(p - float3(-.02, 0, -.22), u.phase, 1, true)) : boy(p, u.phase, u.kid, false);').replace(c, c + ' case 21: case 27: return p.y > (u.kid ? 1.44 : 1.18) ? float3(.72, .73, .74) : float3(.05, .09, .24); case 22: return float3(.045, .07, .17); case 23: return float3(.70, .71, .72); case 24: return float3(.03, .024, .022); case 25: return float3(.02, .26, .78); case 26: return float3(.9, .8, .5);')
    i = w.index('// ── he sits'); cy = st.index('static float cyl('); (d / 'b.metal').write_text(w[:i] + st[cy:st.index('\n', cy) + 1] + boys + w[i:])
    sprites(d / 'b.metal', [dict(out=f'{ART}/{n}.jpg', w=128, h=160, scene=1, kid=k, phase=0, cx=0, cy=1.01 if k else .86, span=2.2 if k else 1.9, frames=20, cols=10) for k, n in ((0, 'nvshen'), (1, 'kongyang'), (2, 'homewards'))])
roof()
STOPS = [('', '大学南路'), ('wangping/', '望平街'), ('linjiang/', '临江西路'), ('rooftop/', '八楼天台')]
def stops(here): return '<nav class="stops"><a href="/marginalia/">Marginalia</a>' + ''.join(f'<a href="/city/{u}" lang="zh">{t}</a>' for u, t in STOPS if u != here) + '</nav>'
def v(p): f = ROOT / p; return f'/{p}?v={hashlib.md5(f.read_bytes()).hexdigest()[:8]}'

# short posts of their own, by the hour they were written; whole or not at all
HOURS = {0: (6, 10), 1: (10, 12), 2: (12, 14), 4: (17, 19), 5: (19, 22), 6: (22, 24), 7: (0, 3), 8: (3, 6)}
def posts():
    out = {k: [] for k in HOURS}
    for y in range(2021, 2027):
        t = (ROOT / f'_writing/old/wechat-{y}.md').read_text(); ids = set(re.findall(r'id="(t\d{4}-\d{4})"', (ROOT / f'marginalia/{y}/index.html').read_text()))
        for h, body in re.findall(r'^## (.+)\n+((?:(?!^## ).*\n?)*)', t, re.M):
            m = re.match(r'(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d)', h); body = body.strip()
            if not m or not 4 <= len(body) <= 90 or re.search(r'[!\[\]{}*_<>`]|^(朋友|我)：|——|[“”"「『]|http|\n\n', body, re.M): continue
            i = f't{m[2]}{m[3]}-{m[4]}{m[5]}'
            if i not in ids: continue
            for k, (a, z) in HOURS.items():
                if a <= int(m[4]) < z: out[k].append([f'{int(m[3])} {"Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(m[2]) - 1]} {m[1]} {m[4]}:{m[5]}', body, f'/marginalia/{m[1]}/#{i}'])
    return out
P = posts(); print({k: len(x) for k, x in P.items()}); (ART / 'posts.json').write_text(json.dumps(P, ensure_ascii=False, separators=(',', ':')))

SAID = '妈妈，我不想努力了，我想回西安，上午吃翔子米皮，中午吃川味大排档，晚上吃杨姐烤肉，从粉巷到南门再到曲江转上几个场子，再去桥梓口嘬碗何老二卤汁凉粉，然后回家睡觉睡到自然醒。'
assert SAID in (ROOT / '_writing/old/wechat-2024.md').read_text()
HER = 116.9                                                                           # the street taken as a year: the second week of September
ROAD = [(-6.3, '妈妈，我不想努力了，我想回西安，上午吃翔子米皮，'), (22.4, '中午吃川味大排档，'), (107.2, '晚上吃杨姐烤肉，'), (119.6, '从粉巷到南门再到曲江转上几个场子，'), (134.2, '再去桥梓口嘬碗何老二卤汁凉粉，'), (148.4, '然后回家睡觉睡到自然醒。')]
assert ''.join(x for _, x in ROAD) == SAID
SIGN = 3.32, .36
SIGNS = [(-1.2, *SIGN, .56, '翔子米皮', 'a'), (15.6, *SIGN, .52, '芝士炸鸡排', 'b'), (10.3, 2.57, 2.87, .24, '报刊亭', 'c'), (39.4, 2.85, 3.16, .26, '10路', 'd'), (39.4, 2.5, 3.16, .135, '西工大南门', 'd'), (28, *SIGN, .56, '川味大排档', 'a'), (100.4, 2.45, .56, .50, '西北大学', 'v'), (49, 5.30, 1.79, .98, '西北工业大学', 'g'), (70.15, 7.22, .4, .44, '陕西省人民医院', 'm'), (70.15, 6.28, .4, .86, '门诊部', 'm'), (65.9, .80, 2.26, .37, '陕西省人民医院', 'r'), (75.15, 2.83, 3.16, .23, '40路', 'd'), (75.15, 2.47, 3.16, .23, '616路', 'd'),
    (84, 5.06, 2.75, .52, '陕西省交通医院', 'h'), (112.4, *SIGN, .56, '杨姐烤肉', 'n'), (126.6, *SIGN, .50, '粉巷', 'p'), (139.5, *SIGN, .46, '何老二卤汁凉粉', 'e'), (152.8, *SIGN, .56, '翔子米皮', 'a z'), *[s for x, zh, en in ((5.9, '大学南路', 'DAXUE NANLU'), (61.2, '友谊西路', 'YOUYI XILU'), (92.3, '大学南路', 'DAXUE NANLU')) for s in ((x, 2.80, 3.95, .24, zh, 'u'), (x, 2.58, 3.95, .105, en, 'u'))]]
def at(x): return f'{(x + 7) / LONG * 100:.3f}%'
def em(m): return f'calc(var(--m) * {m})'
signs = ''.join(f'<span class="sign {c}" lang="zh" style="left:{at(x)};top:{down(y, z) * 100:.2f}%;font-size:{em(s)}">{t}</span>' for x, y, z, s, t, c in SIGNS)
road = ''.join(f'<span class="road" lang="zh" style="left:{at(x)}">{t}</span>' for x, t in ROAD)
def win(k, x, f):
    n = name(k, x, f); y = 4.05 + (f + .5) * 2.95 + .1; s = f'left:{at(SEQ.index(k) * W + x)};top:{down(y, -.1) * 100:.2f}%;background-image:url({v(f"assets/city/w{n}.jpg")})'
    if k == 11: return f'<a class="win ward" href="/marginalia/2024/#t0212-0151" aria-label="12 Feb 2024" style="{s}"></a>'
    if n[1] == 's': return f'<i class="win stair" style="{s}"></i>'
    if n == '8r5': return f'<i class="win mine" style="{s}"></i>'
    if n == '4l1': return f'<a class="win ward" href="/marginalia/2026/#t0719-1036" aria-label="19 Jul 2026" style="{s}"></a>'
    if k == 4: return ''
    return f'<button class="win" data-k="{k}" aria-label="A lit window" style="{s}"></button>'
notes = f'<a class="notes" href="/marginalia/2026/#t0531-1828" aria-label="A stack of notebooks" style="left:{at(58.95)};top:{down(.62, 2.2) * 100:.2f}%"></a>'
notes += f'<a class="notes her" href="/marginalia/2022/#t0324-0256" aria-label="李42" style="left:{at(HER)};top:{down(.30, 3.7) * 100:.2f}%"></a>'
(ROOT / 'city').mkdir(exist_ok=True)
(ROOT / 'city/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>大学南路 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@700;900&family=Ma+Shan+Zheng&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>大学南路</h1>{stops("")}
<main class="walk"><div class="view"><div class="street" style="--n:{len(SEQ)}">{"".join(f'<img class="s" data-i="{j}" style="left:{j / len(SEQ) * 100:.4f}%" data-src="{v(f"assets/city/s{k}.jpg")}" alt="">' for j, k in enumerate(SEQ))}{"".join(f'<img class="s up" data-i="{SEQ.index(k)}" style="left:{SEQ.index(k) / len(SEQ) * 100:.4f}%" data-src="{v(f"assets/city/u{k}.jpg")}" alt="">' for k in (6, 7, 8))}{road}{signs}{"".join(win(*w) for w in WINDOWS)}{notes}<a class="ride" href="/city/wangping/" aria-label="10路: 望平街" tabindex="-1"></a></div><canvas aria-hidden="true"></canvas></div></main>
<aside class="note" hidden><p class="when"></p><p class="text" lang="zh"></p><a href="#">Open</a><button aria-label="Close">×</button></aside>
<script>window.CITY = {json.dumps({"posts": v("assets/city/posts.json"), "me": v("assets/issues/herd/me.jpg"), "walk": v("assets/issues/herd/walk.jpg"), "calf": v("assets/issues/herd/calf.jpg"), "trot": v("assets/city/42-walks.jpg"), "sit": v("assets/city/42-sits.jpg"), "her": HER, "long": LONG, "bus": v("assets/city/bus.jpg"), "wheel": v("assets/city/wheel.jpg"), "cy": CY})}</script><script defer src="{v("assets/city/city.js")}"></script></body></html>''')

# ─── the second stop ───
WALK = '我们第一次见面就是喝茶，望平街吃了豆花出来往南走快到东门大桥，你不喜欢吃甜豆花，我摩挲着手上的镯子，送了你一张平克的无尽之河的碟片，你说等下我们回去望平街吃蹄花。'
assert WALK in (ROOT / '_writing/old/wechat-2026.md').read_text()
WORDS = [(-6.4, '我们第一次见面就是喝茶，', 0), (2.2, '望平街吃了豆花出来', 0), (9.6, '往南走快到东门大桥，', 0), (17.6, '你不喜欢吃甜豆花，', 0), (25.0, '我摩挲着手上的镯子，', 0), (33.4, '送了你一张平克的无尽之河的碟片，', 0), (15.6, '你说等下我们回去', 1), (-5.6, '望平街吃蹄花。', 1)]
assert ''.join(w for _, w, _ in WORDS) == WALK
def low(y, z): return .5 - ((y - .8) * math.cos(.17) - (z - 4.4) * math.sin(.17)) / H
def on(x, y, z): return f'left:{(x + 7) / 56 * 100:.3f}%;top:{low(y, z) * 100:.2f}%'
BOARDS = [(-2.75, .60, '蹄花', 'hoof'), (3.4, .58, '豆花', 'curd'), (31.1, .56, '茶', 'tea')]
boards = ''.join(f'<span class="sign {c}" lang="zh" style="{on(x, 3.32, .36)};font-size:{em(s)}">{t}</span>' for x, s, t, c in BOARDS)
links = ''.join(f'<a class="notes {c}" href="/marginalia/{u}" aria-label="{t}" style="{on(x, y, z)}"></a>' for x, y, z, u, t, c in [(41.35, 1.2, 5.0, '2026/#t0729-1454', '29 Jul 2026', ''), (13.1, .75, 3.95, '2022/#t1127-1152', '27 Nov 2022', ''), (-1.9, .8, 1.35, '2024/#t0622-0153', '22 Jun 2024', 'late')])
(ROOT / 'city/wangping').mkdir(exist_ok=True)
(ROOT / 'city/wangping/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>望平街 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@700;900&family=Ma+Shan+Zheng&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>望平街</h1><p class="said" lang="zh">{WALK}</p>{stops("wangping/")}
<main class="walk"><div class="view"><canvas aria-hidden="true"></canvas><div class="marks">{boards}{links}</div><canvas aria-hidden="true"></canvas></div></main>
<script>window.CITY = {json.dumps({"me": v("assets/issues/herd/me.jpg"), "cy": .8, "words": WORDS, **{n: [v(f"assets/city/wp-{n}{j}.jpg") for j in range(4)] for n in ("day", "night", "mask")}})}</script><script defer src="{v("assets/city/wangping.js")}"></script></body></html>''')

# ─── the third stop ───
SELL = ['想去成都', '想去家吧门口买包子', '想去家吧门口卖油条抢卖包子的生意']
assert ' '.join(SELL) in (ROOT / '_writing/old/wechat-2021.md').read_text()
def lo(y, z): return .5 - ((y - 3.2) * math.cos(.17) - (z - 4.4) * math.sin(.17)) / H
def ln(x, y, z): return f'left:{(x + 7) / 42 * 100:.3f}%;top:{lo(y, z) * 100:.2f}%'
# the 家 of the signboard as it is painted there: a roof whose two sides come right down, and the old pig under it
JIA = '<svg viewBox="0 0 60 80" role="img" aria-label="家"><path d="M30 3v8M7 74C5 50 6 30 9 14c14-4 29-4 43-1 3 18 3 38 2 58M17 25c8-1 17-2 26-1M33 25c-4 8-10 13-17 17M27 33c8 10 9 24 3 38-2 3-5 3-8 1M30 42c-4 6-9 10-15 13M32 53c-4 6-9 10-15 14M43 33c-3 5-6 8-10 10M34 45c4 9 8 16 14 21"/></svg>'
LANE = [(13.75, 3.53, .22, .86, JIA, 'jia'), (3.92 + 14, 2.62, .02, .86, JIA, 'jia'), (4.9, 2.27, 2.75, .30, '包子', 'bun'), (9.3, 2.27, 3.0, .30, '油条', 'oil'), (11.70, 1.80, .24, .10, '平安与爱', 'poster'), (16.12, 1.80, .24, .11, '平安与爱', 'poster'), (32.15, 2.30, .1, 1.05, '莲', 'lian'), (27.1, 3.19, .24, .26, 'LOTUS', 'lotus')]
hung = ''.join(f'<span class="sign {c}" lang="zh" style="{ln(x, y, z)};font-size:{em(s)}">{t}</span>' for x, y, z, s, t, c in LANE)
hung += ''.join(f'<a class="notes" href="/marginalia/{u}" aria-label="{t}" style="{ln(x, y, z)}"></a>' for x, y, z, u, t in [(18.1, .75, 2.95, '2023/#t1226-0034', '26 Dec 2023'), (9.8, 1.25, 2.4, '2021/#t1111-2350', '11 Nov 2021')])
(ROOT / 'city/linjiang').mkdir(exist_ok=True)
(ROOT / 'city/linjiang/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>临江西路 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@700;900&family=Ma+Shan+Zheng&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>临江西路</h1><p class="said" lang="zh">{" ".join(SELL)}</p>{stops("linjiang/")}
<main class="walk"><div class="view"><canvas aria-hidden="true"></canvas><div class="marks lane">{hung}</div><canvas aria-hidden="true"></canvas></div></main>
<script>window.CITY = {json.dumps({"me": v("assets/issues/herd/me.jpg"), "cy": 3.2, "fire": 18.1, "home": 36.4, "words": [(-5.4, SELL[0], 0), (.4, SELL[1], 0), (9.0, SELL[2], 0)], **{n: [v(f"assets/city/lj-{n}{j}.jpg") for j in range(3)] for n in ("day", "night", "mask")}})}</script><script defer src="{v("assets/city/wangping.js")}"></script></body></html>''')

# ─── the fourth stop ───
FOUND = ['那一天明明先是女神跑遍了财政局几乎所有楼顶才找到你的，', '女神并不强迫你下去，', '女神和你一起坐在天台上吹风喝屈臣氏苏打水，', '离开前还打了电话喊他过来。']; PAST = '没事，过去了。'
assert ''.join(FOUND) in (ROOT / '_writing/old/wechat-2025.md').read_text() and f'“{PAST}”' in (ROOT / '_writing/old/wechat-2026.md').read_text()
def at(x, y, z): return f'left:{(x + 7) / 56 * 100:.3f}%;top:{(.5 - ((y - 2) * math.cos(.17) - (z - 4.4) * math.sin(.17)) / H) * 100:.2f}%'
def tile(n, j, c): return f'<img class="s {c}" alt="" decoding="async" data-src="{v(f"assets/city/rf-{n}.jpg")}" style="left:{j * 25}%">'
tiles = ''.join(tile(f'night{j}', j, 'on') for j in range(3)) + tile('alone', 3, 'on') + ''.join(tile(n, 3, n) for n in ('two', 'wait', 'climb', 'hold', 'carry', 'cry', 'gone', 'home')) + ''.join(tile(f'day{j}', j, 'day') for j in range(4))
up = ''.join(f'<a class="notes {c}" href="/marginalia/{u}" aria-label="{t}" style="{at(x, y, z)}"></a>' for x, y, z, u, t, c in [(39.4, .75, .8, '2025/#t0509-1803', '9 May 2025', 'q1'), (38.78, .50, .8, '2026/#t0626-0502', '26 Jun 2026', 'q3'), (41.6, -2.3, 4.4, '2026/#t0626-0502', '26 Jun 2026', 'q4')])
(ROOT / 'city/rooftop').mkdir(exist_ok=True)
(ROOT / 'city/rooftop/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>八楼天台 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>八楼天台</h1><p class="said" lang="zh">{"".join(FOUND)}</p><p class="said" lang="zh">{PAST}</p>{stops("rooftop/")}
<main class="walk"><div class="view roofs"><div class="street" style="--n:4">{tiles}</div><canvas aria-hidden="true"></canvas><div class="street links" style="--n:4">{up}</div></div></main>
<script>window.CITY = {json.dumps({"both": v("assets/city/homewards.jpg"), "he": v("assets/city/nvshen.jpg"), "yang": v("assets/city/kongyang.jpg")})}</script><script defer src="{v("assets/city/rooftop.js")}"></script></body></html>''')
