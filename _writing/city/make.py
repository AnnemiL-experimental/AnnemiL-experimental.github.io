"""大学南路: one street, one day, from the sentence of 2024. python3 -B _writing/city/make.py
The street is modelled in street.metal and drawn by ../issues/herd.swift; delete a picture in assets/city/ to have it drawn again."""
import hashlib, html, json, math, pathlib, re, subprocess, sys, tempfile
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
def yard():                                                                           # 高新四路: the yard, the road, the shop, the desk; the rabbit turning round; four ways of walking
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); t = math.tan(.17)
    def cut(a, z): i = hd.index(a); return hd[i:hd.index(z, i)]
    (d / 'y.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 brink(')] + (HERE / 'yard.metal').read_text())
    big = dict(kid=3, cx=0, frames=0, cols=1)
    sprites(d / 'y.metal', [dict(big, out=f'{ART}/gx-{j}.jpg', w=1680, h=1620, scene=j, phase=0, cy=GY, span=H) for j in range(5)] + [dict(big, out=f'{ART}/gx-up.jpg', w=1680, h=1620, scene=4, phase=0, cy=GY + H / math.cos(.17), span=H)]
        + [dict(big, out=f'{ART}/gx-{n}.jpg', w=1800, h=1000, scene=4, phase=p, cx=1, cy=20.2 + 3.6 * t, span=4.2) for n, p in (('dark', 0), ('lamp', 1), ('singe', 2))] + [dict(out=f'{ART}/gx-cage.jpg', w=240, h=240, scene=5, kid=3, phase=0, cx=12.55, cy=1.62 + 3.05 * t, span=1.7, frames=16, cols=8)])
    me = cut('static float2 person(', '// ── he sits'); fox = 'float2 fx = fox(rz(p - float3(.24, 1.16, .02), -.2)); fx.x *= .9; return un(r, fx);'; shoe = 'min(cone(p, k, f, .058, .05), cone(p, f, f + float3(.13, -.02, 0), .05, .04))), 5));'; arms = me[me.index('  r = un(r, float2(min(cone(p, float3(0, 1.30, .18)'):me.index('  r = un(r, float2(smin(ell(p - float3(.01, 1.40, 0)')]
    def swap(s, *ab):
        for a, b in ab: assert s.count(a) == 1, a; s = s.replace(a, b)
        return s
    hold = swap(me, ('person(', 'holds('), (fox, 'float2 q = pup(rz(p - float3(.25, 1.17, .02), .15)); q.x *= .8; return un(r, q);'))
    lift = swap(me, ('person(', 'lifts('), ('float w = ph * 2. * M_PI_F;', 'float up = min(ph * 10. / 9., 1.); ph = 0; float w = 0; float3 P = mix(float3(.25, 1.17, .02), float3(.47, 1.47, 0), up);'), ('S = .6;', 'S = .10;'), ('.13 * sin(v * M_PI_F)', '0.'), (fox, 'float2 q = pup(rz(p - P, .15 + .15 * up)); q.x *= .8; return un(r, q);'), (arms, '  for (int s = -1; s < 2; s += 2) { float3 a = float3(0, 1.30, .18 * s), h = P + float3(-.07, -.05, .07 * s), e = mix(a, h, .5) + float3(-.02, -.11 + .03 * up, .05 * s); r = un(r, float2(min(cone(p, a, e, .062, .054), cone(p, e, h, .052, .042)), 6)); r = un(r, float2(length(p - h - float3(.03, .01, 0)) - .036, 9)); }\n'))
    slip = swap(me, ('person(', 'slips('), (shoe, 'cone(p, k, f + float3(0, .03, 0), .058, .046)), 5)); r = un(r, float2(cone(p, f + float3(0, -.01, 0), f + float3(.12, -.025, 0), .036, .030), 9)); float3 sl = p - f - float3(.05, -.052, 0); r = un(r, float2(ell(sl, float3(.125, .022, .052)), 83)); r = un(r, float2(max(abs(ell(sl - float3(.045, .01, 0), float3(.060, .064, .054))) - .008, -sl.y), 83));'))
    bags = swap(slip, ('slips(', 'bags('), (fox, 'float3 b = p - float3(.12 - .12 * sin(w), .53, .235); float2 g = float2(smin(ell(b, float3(.125, .15, .062)), cone(b, float3(0, .1, 0), float3(0, .27, 0), .04, .014), .06) + .006 * sin(b.x * 60. + b.y * 30.), 84); for (int i = -1; i < 2; i++) g = un(g, float2(cone(b, float3(.055 * i, .04, .02), float3(.075 * i, .20, .02), .026, .014), 85)); g.x *= .8; r = un(r, g); ' + fox))
    c = '  switch (int(m)) {'; a = 'if (u.scene == 1) return person(p, u.phase);'; assert hd.count(a) == 1 and hd.count(c) == 1
    w = hd.replace(a, 'if (u.scene == 1) return u.kid == 0 ? holds(p, u.phase) : u.kid == 1 ? lifts(p, u.phase) : u.kid == 2 ? slips(p, u.phase) : bags(p, u.phase);').replace(c, c + ' case 80: return float3(.72, .42, .17); case 81: return float3(.02, .015, .012); case 82: return float3(.46, .21, .06); case 83: return float3(.16, .36, .50); case 84: return float3(.80, .80, .78); case 85: return float3(.05, .20, .08);')
    i = w.index('// ── he sits'); (d / 'p.metal').write_text(w[:i] + (HERE / 'pup.metal').read_text() + hold + lift + slip + bags + w[i:])
    sprites(d / 'p.metal', [dict(out=f'{ART}/gx-{n}.jpg', w=160, h=200, scene=1, kid=k, phase=0, cx=0, cy=.86, span=1.9, frames=f, cols=10) for k, n, f in ((0, 'holds', 20), (1, 'lifts', 10), (2, 'slips', 20), (3, 'bags', 20))])
GY = 4.2; yard()
def river():                                                                          # 亮马河: four stretches in two seasons and their mask; me on skates, the bed, two others
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); i = hd.index('static float3 ry('); turns = hd[i:hd.index('static float3 rx(', i)].replace(' ry(', ' ry2(').replace(' rz(', ' rz2(')
    (d / 'r.metal').write_text(st[:st.index('static float bloom(')] + turns + (HERE / 'river.metal').read_text())
    sprites(d / 'r.metal', [dict(out=f'{ART}/lm-{n}{j}.jpg', w=1680 // k, h=1620 // k, scene=j, kid=3, phase=p, cx=0, cy=0, span=H, frames=0, cols=1) for p, n, k in ((0, 'ice', 1), (1, 'july', 1), (2, 'mask', 2)) for j in range(4)])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; f = 't > far) break; }'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) { float4 a; if (u.kid == 0) { Pose s = stride(u.phase, a); return onice(p, s, a, u.phase * 12.566); } return u.kid == 1 ? twirl(p, u.phase) : u.kid == 2 ? onice(p, easy(u.phase), float4(0), u.phase * 6.283) : u.kid == 3 ? bed(p, u.phase) : u.kid == 4 ? oldhand(p, u.phase) : pulled(p, u.phase); }').replace(e, 'float ya = .12; float pi = .32;')
    w = w.replace(c, c + ' case 90: return float3(.80, .79, .76); case 91: return float3(.50, .52, .55); case 92: return float3(.10, .13, .12); case 93: return float3(.55, .40, .14); case 94: return float3(.82, .80, .74); case 95: return mix(float3(.20, .33, .50), float3(.80, .78, .71), step(.5, fract((p.x + p.z * .05) / .22))); case 96: return float3(.16, .46, .44); case 97: return float3(.42, .26, .14) * (.75 + .5 * noise(p * float3(4, 30, 30))); case 98: return float3(.03, .008, .008); case 99: return float3(.62, .06, .05); case 100: return float3(.80, .78, .72); case 101: return float3(.045, .055, .085); case 102: return float3(.08, .20, .34); case 103: return float3(.55, .06, .06); case 104: return float3(.05, .05, .055); case 105: return float3(.10, .27, .20); case 106: return float3(.85, .82, .76); case 107: return float3(.86, .46, .06);')
    cyl = st[st.index('static float cyl('):]; cyl = cyl[:cyl.index('\n') + 1]
    coat = boys[boys.index('struct Pose'):boys.index('static float2 brink(')]; hem = 'smin(t, cone(p, q.hip + float3(0, .06, 0), mix(q.hip, (q.kl + q.kr) * .5, .85), .15, .20), .07)'; assert coat.count(hem) == 1
    coat = coat.replace(hem, 'smin(t, max(cone(p, q.hip + float3(0, .06, 0), mix(q.hip, (q.kl + q.kr) * .5, 1.35), .172, .232), dot(p - mix(q.hip, (q.kl + q.kr) * .5, .92), normalize((q.kl + q.kr) * .5 - q.hip)) + .004 * sin(p.z * 60.)), .05)')
    k = w.index('static float2 map('); q = boys.index('struct Pose'); w = w[:k] + ('' if 'static float cyl(' in hd else cyl) + coat + (HERE / 'skate.metal').read_text() + w[k:]; (d / 'p.metal').write_text(w)
    sprites(d / 'p.metal', [dict(out=f'{ART}/lm-{n}.jpg', w=wd, h=ht, scene=1, kid=kd, phase=0, cx=x, cy=y, span=sp, frames=fr, cols=co) for kd, n, wd, ht, x, y, sp, fr, co in ((0, 'skate', 220, 200, -.05, .82, 2.0, 24, 8), (1, 'twirl', 200, 200, 0, .82, 2.0, 24, 8), (2, 'easy', 200, 200, 0, .82, 2.0, 8, 8), (3, 'bed', 420, 260, -.2, .55, 2.2, 5, 5), (4, 'old', 220, 200, -.05, .82, 2.0, 20, 10), (5, 'pull', 400, 200, 0, .82, 2.0, 20, 5))])
river()
def north():                                                                          # 根河: five stretches by night, the last three again at first light, the mask, the film's building, and me in the snow
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp())
    (d / 'g.metal').write_text(st[:st.index('static float bloom(')] + (HERE / 'genhe.metal').read_text())
    sprites(d / 'g.metal', [dict(out=f'{ART}/gn-{n}{j}.jpg', w=1680 // k, h=1620 // k, scene=j, kid=3, phase=p, cx=0, cy=0, span=H, frames=0, cols=1) for p, n, k, js in ((0, 'night', 1, range(5)), (1, 'light', 1, range(2, 5)), (2, 'mask', 2, range(5))) for j in js] + [dict(out=f'{ART}/gn-empire.jpg', w=512, h=1024, scene=9, kid=3, phase=0, cx=0, cy=2.3, span=4.8, frames=0, cols=1), dict(out=f'{ART}/gn-room.jpg', w=2100, h=1180, scene=10, kid=3, phase=1, cx=46.9, cy=1.096, span=4, frames=0, cols=1)])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return u.kid ? reindeer(p, u.kid == 3 ? u.phase * .25 : u.phase, u.kid == 1) : lies(p, u.phase);').replace(e, 'float ya = .12; float pi = .2;').replace(c, c + ' case 90: return float3(.80, .84, .90); case 91: return mix(float3(.10, .070, .052), float3(.235, .180, .138), smoothstep(.70, 1.25, p.y + .16 * noise(p * 7.))) * (.8 + .4 * noise(p * float3(20, 60, 60))); case 92: return float3(.52, .48, .42) * (.8 + .35 * noise(p * float3(50, 12, 50))); case 93: return mix(float3(.20, .155, .12), float3(.34, .28, .225), noise(p * 14.)); case 94: return float3(.15, .115, .09); case 95: return float3(.022, .019, .018); case 96: return mix(float3(.34, .24, .16), float3(.60, .50, .38), smoothstep(1.4, 2.1, p.y));'); cyl = st[st.index('static float cyl('):]; cyl = cyl[:cyl.index('\n') + 1]
    coat = boys[boys.index('struct Pose'):boys.index('static float2 brink(')]; o = 'if (!who) t = smin(t, cone(p, q.hip + float3(0, .06, 0), mix(q.hip, (q.kl + q.kr) * .5, .85), .15, .20), .07);'; assert coat.count(o) == 1
    coat = coat.replace(o, 'if (!who) t = smin(t, skirt(p, q), .05);').replace('static float2 figure(', 'static float skirt(float3 p, Pose q) { float d = 1e9; for (int s = -1; s < 2; s += 2) { float3 a = q.hip + float3(0, .02, .07 * s), k = s > 0 ? q.kl : q.kr, v = normalize(k - a), b = mix(a, k, 1.04); float c = max(cone(p, a, b + v * .1, .132, .128), dot(p - b, v)); d = s < 0 ? c : smin(d, c, .06); } return d; }   // the coat lies along each leg, and ends in a hem\nstatic float2 figure(')
    k = w.index('static float2 map('); w = w[:k] + ('' if 'static float cyl(' in hd else cyl) + coat + (HERE / 'lies.metal').read_text() + (HERE / 'reindeer.metal').read_text() + w[k:]; (d / 'l.metal').write_text(w)
    sprites(d / 'l.metal', [dict(out=f'{ART}/gn-lies.jpg', w=280, h=200, scene=1, kid=0, phase=0, cx=0, cy=.8, span=2.0, frames=20, cols=5)] + [dict(out=f'{ART}/gn-{n}.jpg', w=352, h=272, scene=1, kid=k, phase=0, cx=.15, cy=1.16, span=2.72, frames=20, cols=5) for k, n in ((1, 'trots'), (2, 'grazes'))] + [dict(out=f'{ART}/ten-deer.jpg', w=968, h=748, scene=1, kid=3, phase=0, cx=.15, cy=1.16, span=2.72, frames=5, cols=1)])   # the last is the one that gets on the bus
north()
def isle():                                                                           # 涠洲岛: the shore, the room, the road, the beach by night and in the evening; the room shaking, the room with the sheet; all that they do
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); pose = boys[boys.index('struct Pose'):boys.index('static float2 figure(')]; folk = (HERE / 'folk.metal').read_text()
    def cut(a, z): i = hd.index(a); return hd[i:hd.index(z, i)]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + pose + folk + (HERE / 'weizhou.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/wz-{n}{j}.jpg', w=1680 // k, h=1620 // k, scene=j, kid=3, phase=p, cx=0, cy=0, span=H, frames=0, cols=1) for p, n, k, js in ((0, 'night', 1, range(5)), (1, 'eve', 1, range(1, 5)), (2, 'mask', 2, range(5))) for j in js]
        + [dict(out=f'{ART}/wz-{n}{i}.jpg', w=1400, h=786, scene=c, kid=3, phase=i / (z - 1), cx=14, cy=-2.7, span=4.4, frames=0, cols=1) for n, c, z in (('quake', 10, 9), ('sheet', 11, 11)) for i in range(z)])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return moves(p, u.phase, u.kid);').replace(e, 'float ya = u.kid == 1 || u.kid == 2 || u.kid == 3 ? .22 : .12; float pi = .2;').replace(c, '  if (m > 59.5 && m < 82.) return wear(p, m); if (m > 13.5 && m < 14.5) return float3(1., .95, .8);' + c)
    k = w.index('static float2 map('); w = w[:k] + pose + folk + (HERE / 'weizhou-moves.metal').read_text() + w[k:]; (d / 'm.metal').write_text(w)
    big = {'ride': 1, 'hop': 2, 'parked': 3}; sprites(d / 'm.metal', [dict(out=f'{ART}/wz-{n}.jpg', w=338, h=260, scene=1, kid=k, phase=0, cx=-.25, cy=.80, span=2.0, frames=1 if k == 3 else 20, cols=1 if k == 3 else 5) for n, k in big.items()]
        + [dict(out=f'{ART}/wz-{n}.jpg', w=260, h=260, scene=1, kid=k, phase=0, cx=0, cy=.80, span=2.0, frames=20, cols=5) for k, n in enumerate(['i', 'she', 'record', 'run', 'out', 'pair', 'he', 'bend', 'seek'], 4)])
isle()
def lakeside():                                                                       # Madison: the kerb, the pier, the black water, two houses; the same with the cloud lit; the window close up; and all that they do there
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); pose = boys[boys.index('struct Pose'):boys.index('static float2 figure(')]; folk = (HERE / 'folk.metal').read_text()
    def cut(a, z): i = hd.index(a); return hd[i:hd.index(z, i)]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + pose + folk + (HERE / 'madison.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/md-{n}{j}.jpg', w=1680 // k, h=1620 // k, scene=j, kid=3, phase=p, cx=0, cy=0, span=H, frames=0, cols=1) for p, n, k, js in ((0, 'night', 1, range(5)), (1, 'flash', 1, range(1, 5)), (2, 'mask', 2, range(5))) for j in js]
        + [dict(out=f'{ART}/md-{n}.jpg', w=1400, h=1050, scene=c, kid=3, phase=p, cx=59.6, cy=-.36, span=2.7, frames=0, cols=1) for n, c, p in [(f'desk{i}', 10, i / 32) for i in range(4)] + [('storm', 10, 1), ('asleep', 11, 0), ('dawn', 11, 1)]])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return moves(p, u.phase, u.kid);').replace(e, 'float ya = u.kid == 6 || u.kid == 8 ? 0. : .12; float pi = .2;').replace(c, '  if (m > 59.5 && m < 95.) return things(p, m); if (m > 13.5 && m < 14.5) return float3(1., .95, .8);' + c)
    k = w.index('static float2 map('); w = w[:k] + pose + folk + (HERE / 'madison-moves.metal').read_text() + w[k:]; (d / 'm.metal').write_text(w)
    sprites(d / 'm.metal', [dict(out=f'{ART}/md-{n}.jpg', w=x, h=y, scene=1, kid=k, phase=0, cx=0, cy=c, span=s, frames=f, cols=5 if f > 1 else 1) for n, k, x, y, c, s, f in (('pat', 1, 300, 300, .72, 2.0, 20), ('mine', 2, 260, 260, .80, 2.0, 20), ('his', 3, 260, 260, .80, 2.0, 20), ('drink', 4, 320, 280, .30, 1.6, 20), ('hem', 5, 320, 280, .30, 1.6, 20), ('boat', 6, 440, 200, .45, 2.1, 20), ('man', 7, 200, 200, .80, 2.0, 20), ('moored', 8, 440, 200, .45, 2.1, 1), ('wave', 9, 260, 260, .80, 2.0, 20), ('dash', 10, 260, 260, .80, 2.0, 20), ('leap', 11, 300, 300, .90, 2.4, 20), ('swim', 12, 340, 200, .10, 1.3, 20), ('wet', 13, 260, 260, .80, 2.0, 20))])
lakeside()
def lab():                                                                            # the lab: one long room, with the lamps dead and with the lamps on; and what the two of them did there
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); pose = boys[boys.index('struct Pose'):boys.index('static float2 figure(')]; folk = (HERE / 'folk.metal').read_text()
    def cut(a, z): i = hd.index(a); return hd[i:hd.index(z, i)]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + pose + folk + (HERE / 'lab.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/lab-{n}{j}.jpg', w=1680, h=1620, scene=j, kid=4, phase=p, cx=0, cy=0, span=9., frames=0, cols=1) for p, n, js in ((0, 'off', range(11)), (1, 'on', range(11)), (0, 'stair', (11,)), (2, 'front', (11,))) for j in js])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return moves(p, u.phase, u.kid);').replace(e, 'float ya = 0.; float pi = .34;').replace(c, '  if (m > 59.5 && m < 110.) return things(p, m); if (m > 13.5 && m < 14.5) return float3(1., .95, .8);' + c)
    k = w.index('static float2 map('); w = w[:k] + pose + folk + (HERE / 'lab-moves.metal').read_text() + w[k:]; (d / 'm.metal').write_text(w)
    sprites(d / 'm.metal', [dict(out=f'{ART}/lab-{n}.jpg', w=x, h=y, scene=1, kid=k, phase=0, cx=0, cy=c, span=s, frames=f, cols=5 if f > 1 else 1) for n, k, x, y, c, s, f in LABS])
LABS = [('lies', 1, 620, 290, .30, 1.0, 10), ('mine', 2, 340, 420, .86, 2.1, 20), ('his', 3, 340, 420, .86, 2.1, 20), ('muse', 4, 340, 420, .86, 2.1, 10), ('muses', 5, 340, 420, .86, 2.1, 10), ('turns', 6, 380, 380, .60, 1.6, 20), ('crab', 7, 560, 360, .70, 1.8, 10), ('hears', 8, 380, 380, .60, 1.6, 10), ('stool', 9, 380, 380, .60, 1.6, 1), ('prof', 10, 340, 420, .86, 2.1, 20), ('nods', 11, 340, 420, .86, 2.1, 10), ('box', 12, 340, 420, .86, 2.1, 20), ('gives', 13, 340, 420, .86, 2.1, 10), ('smiles', 14, 340, 420, .86, 2.1, 20), ('leaves', 15, 340, 420, .86, 2.1, 20), ('waves', 16, 340, 420, .86, 2.1, 20), ('fox', 17, 200, 200, .06, .5, 1), ('stands', 18, 340, 420, .86, 2.1, 1), ('mouse', 19, 240, 130, .08, .28, 10), ('types', 20, 380, 380, .60, 1.6, 10), ('mate', 21, 340, 420, .86, 2.1, 10)]
lab()
KEYS = [12, 9.8, 7.9, 6.2, 4.8, 3.4, 2, 0, -2.2, -4.6, -7.2, -9.8, -12.4]                             # 采寿里: where the camera has stood
def lilong():                                                                         # 采寿里: the walk in, at noon, after rain and by night; how far away everything is; me at nine, at twelve, grown
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); folk = (HERE / 'folk.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); i = folk.index('static float3 rzz(')
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + folk[i:folk.index('static Pose mixq(')] + (HERE / 'lilong.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/cs-{n}{k}.{"png" if j == 3 else "jpg"}', w=w, h=h, scene=j, kid=4, phase=z, cx=0, cy=0, span=1, frames=0, cols=1) for j, n, w, h in ((0, 'noon', 1440, 1080), (1, 'rain', 1440, 1080), (2, 'night', 1440, 1080), (3, 'far', 1440, 1080)) for k, z in enumerate(KEYS)])
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return moves(p, u.phase, u.kid);').replace(e, 'float ya = 0.; float pi = .05;').replace(c, '  if (m > 59.5 && m < 110.) return things(p, m); if (m > 13.5 && m < 14.5) return float3(1., .95, .8);' + c)
    k = w.index('static float2 map('); w = w[:k] + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + folk + (HERE / 'lilong-moves.metal').read_text() + w[k:]; (d / 'm.metal').write_text(w)
    sprites(d / 'm.metal', [dict(out=f'{ART}/cs-{n}.jpg', w=x, h=y, scene=1, kid=k, phase=0, cx=0, cy=c, span=s, frames=f, cols=5) for n, k, x, y, c, s, f in WHO])
WHO = [('nine', 1, 360, 480, .82, 1.8, 20), ('looks', 2, 360, 480, .82, 1.8, 10), ('twelve', 3, 480, 600, 1.08, 2.4, 20), ('goes', 4, 440, 600, .86, 1.9, 20), ('sways', 5, 440, 600, .86, 1.9, 20), ('stands', 6, 440, 600, .86, 1.9, 10)]
lilong()
def rooms():                                                                          # 夜里的窗: forty-one rooms on one sheet
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + (HERE / 'rooms.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/nt-rooms.jpg', w=4096, h=2592, scene=0, kid=4, phase=0, cx=0, cy=0, span=1, frames=0, cols=1)])
rooms()
APRIL = [('00', 0, 0), ('10', 1, 0), ('11', 1, 1), ('20', 2, 0), ('21', 2, 1), ('30', 3, 0), ('40', 4, 0), ('41', 4, 1), ('42', 4, 2), ('43', 4, 3), ('50', 5, 0), ('51', 5, 1), ('52', 5, 2), ('53', 5, 3), ('60', 6, 0), ('61', 6, 1), ('62', 6, 2), ('70', 7, 0), ('80', 8, 0), ('90', 9, 0), ('91', 9, 1), ('a0', 10, 0), ('a1', 10, 1), ('b0', 11, 0), ('b1', 11, 1), ('c0', 12, 0), ('c1', 12, 1), ('c2', 12, 2), ('c3', 12, 3)]
def april():                                                                          # 四月: seeing 戴睿 off, thirteen places, everybody already in the picture
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + (HERE / 'folk.metal').read_text() + (HERE / 'april.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/ap-{n}.jpg', w=1920, h=1280, scene=s, kid=4, phase=p, cx=0, cy=0, span=1, frames=0, cols=1) for n, s, p in APRIL])
april()
BASHAN = [('d', 0, range(6)), ('u', 1, range(6)), ('g', 2, range(2)), ('k', 3, range(2)), ('r', 4, range(2))]
MOVES = [('walk', 10, 300, 320, .30, .36, 3.0, 20, 5), ('hurt', 17, 330, 250, .3, .25, 1.9, 10, 5), ('swim', 11, 420, 240, 0, .22, 2.3, 20, 5), ('chase', 12, 480, 300, .1, .85, 3.2, 16, 4), ('sorry', 13, 140, 180, 0, .36, 1.05, 8, 4), ('home', 14, 300, 350, 0, .27, 3.4, 20, 5), ('snake', 15, 900, 300, -5., -18.2, 3.0, 16, 4), ('hens', 18, 260, 150, 0, .18, 1.6, 24, 6), ('flame', 16, 256, 160, 0, 1.0, 2.2, 16, 4)]
def bashan():                                                                         # 巴山: one mountain down to the river and up again, and who runs about on it
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + (HERE / 'folk.metal').read_text() + (HERE / 'bashan.metal').read_text())
    sprites(d / 'w.metal', [dict(out=f'{ART}/ba-{n}{i}.jpg', w=1920, h=1280, scene=i, kid=4, phase=p, cx=0, cy=0, span=1, frames=0, cols=1) for n, p, r in BASHAN for i in r] + [dict(out=f'{ART}/ba-{n}.jpg', w=w, h=h, scene=s, kid=3, phase=0, cx=x, cy=y, span=z, frames=f, cols=c) for n, s, w, h, x, y, z, f, c in MOVES] + [dict(out=f'{ART}/ten-hens.jpg', w=572, h=330, scene=18, kid=3, phase=0, cx=0, cy=.18, span=1.6, frames=24, cols=4)])
bashan()
WY = [(v, k) for v in range(3) for k in range(8) if v < 2 or k < 7]; AN, UP, EYE = math.pi / 4, 1.02, -.015                # 文艺路: an eighth of the circle, how much of up and down a picture holds, where its middle looks
HANDS = [('00', 0, 0, -.03, -.065, .30, .30), ('10', 1, 0, -.03, -.10, .52, .26), ('01', 0, 1, .18, -.25, .18, .24), ('11', 1, 1, .14, -.185, .24, .25), ('02', 0, 2, 0, -.19, .32, .15), ('12', 1, 2, 0, -.17, .32, .19), ('03', 0, 3, .10, -.165, .30, .50), ('13', 1, 3, .10, -.165, .30, .50), ('05', 0, 5, .22, -.165, .20, .19), ('15', 1, 5, .22, -.165, .20, .19), ('06', 0, 6, .10, -.09, .27, .34), ('16', 1, 6, -.15, -.08, .22, .30), ('07', 0, 7, .09, -.17, .44, .46), ('17', 1, 7, .09, -.17, .44, .46)]   # what moves: year, place, where, how big
def wenyi():                                                                          # 文艺路: 姥爷's inkstone, and a day of the holidays standing round its well
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float3 rx(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + (HERE / 'folk.metal').read_text() + (HERE / 'wenyi-lid.metal').read_text() + (HERE / 'wenyi.metal').read_text())
    px = 1280 / UP; jobs = [dict(out=f'{ART}/wy-{v}{k}.jpg', w=round(AN * px), h=1280, scene=v, kid=4, phase=0, cx=k * AN, cy=EYE, span=UP, frames=0, cols=1) for v, k in WY]
    jobs += [dict(out=f'{ART}/wy-h{n}.jpg', w=round(w * px), h=round(h * px), scene=v, kid=3, phase=0, cx=k * AN + x, cy=y, span=round(h * px) / px, frames=8, cols=4) for n, v, k, x, y, w, h in HANDS]
    jobs += [dict(out=f'{ART}/wy-lid{i}.jpg', w=1620, h=1080, scene=40, kid=4, phase=i / 9, cx=0, cy=0, span=1, frames=0, cols=1) for i in range(10)] + [dict(out=f'{ART}/wy-{n}.jpg', w=1620, h=1080, scene=s, kid=4, phase=0, cx=0, cy=0, span=1, frames=0, cols=1) for n, s in (('wet', 41), ('me', 50))] + [dict(out=f'{ART}/wy-mine.jpg', w=340, h=340, scene=50, kid=3, phase=0, cx=-.49, cy=-.28, span=340 / 1080, frames=8, cols=4)]
    sprites(d / 'w.metal', jobs)
wenyi()
GS = [(20, 'saloon', 0, .8, 1.9, 1.25, 300), (21, 'suv', 0, .9, 2.1, 1.1, 300), (22, 'lorry', 0, 2, 4.4, .75, 400), (25, 'saloon-on', 0, .8, 1.9, 1.25, 300), (26, 'suv-on', 0, .9, 2.1, 1.1, 300), (27, 'lorry-on', 0, 2, 4.4, .75, 400)] + [(30 + i, f'tree{i}', 0, 4.25, 9.5, 1., 460) for i in range(6)] + [(36, 'pole', 0, 4.2, 9.2, .34, 560), (37, 'bend', 0, 1.1, 2.5, .45, 240), (38, 'lamp', -1, 4.7, 10.2, .36, 560), (39, 'barrel', 0, .6, 1.4, .6, 180), (40, 'petrol', -.6, 2.6, 6.4, 2.6, 520)]   # what stands beside the road: number, name, middle, how high, how wide to that, pixels
def gaosu():                                                                          # 高速: the inside of the car, and what is passed
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float hash(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + (HERE / 'folk.metal').read_text() + (HERE / 'gaosu-toy.metal').read_text() + (HERE / 'gaosu.metal').read_text())
    jobs = [dict(out=f'{ART}/gs-{n}.jpg', w=1920, h=1200, scene=s, kid=4, phase=f, cx=0, cy=0, span=1, frames=1, cols=1) for s, n, f in ((0, 'day', 0), (1, 'night', 0), (0, 'chen', 1), (2, 'toy', 1), (3, 'shelf', 1), (3, 'truck', 0), (4, 'back', 0), (5, 'coach', 0), (6, 'driven', 0))] + [dict(out=f'{ART}/gs-go.jpg', w=1600, h=1000, scene=10, kid=4, phase=0, cx=0, cy=0, span=1, frames=0, cols=1), dict(out=f'{ART}/gs-him.jpg', w=600, h=392, scene=10, kid=3, phase=0, cx=.85, cy=-.17, span=.49, frames=18, cols=6)]
    jobs += [dict(out=f'{ART}/gs-{n}.jpg', w=round(h * a), h=h, scene=s, kid=4, phase=0, cx=x, cy=y, span=sp, frames=1, cols=1) for s, n, x, y, sp, a, h in GS] + [dict(out=f'{ART}/gs-boar{i}.jpg', w=340, h=260, scene=50 + i, kid=4, phase=0, cx=0, cy=.55, span=1.4, frames=12, cols=4) for i in range(3)]
    sprites(d / 'w.metal', jobs)
gaosu()
AIR = [('walk', 10, 300, 400, 0, .02, .84, 2.0, 16, 8), ('fox', 11, 300, 400, 0, .02, .84, 2.0, 16, 8), ('ray', 12, 300, 400, 0, .02, .84, 2.0, 16, 8), ('sit', 13, 360, 440, 0, 0, .76, 1.9, 14, 7), ('him', 14, 360, 440, 0, 0, .76, 1.9, 8, 8), ('drink', 15, 360, 440, 0, .12, .90, 1.9, 16, 8), ('mech', 16, 300, 420, 0, -.05, 1.12, 2.55, 8, 8), ('gate', 40, 420, 620, 0, 0, 1.12, 2.6, 1, 1), ('arch', 41, 560, 680, 0, -.25, 1.28, 3.0, 1, 1), ('liner', 50, 420, 150, 0, 0, .45, 2.0, 16, 4)] + [(f'i{k}', 20 + k, 340, 300, 0, 0, .26, .9, 1, 1) for k in range(10)] + [(f'x{k}', 120 + k, 340, 300, 0, 0, .26, .9, 1, 1) for k in range(6)]
def jichang():                                                                        # 机场: a handscroll of one terminal, what stands outside its glass, and everybody in it
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda a, z: hd[hd.index(a):hd.index(z, hd.index(a))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut('static float3 ry(', 'static float hash(') + cut('static float2 fox(', 'static float2 person(') + boys[boys.index('struct Pose'):boys.index('static float2 figure(')] + (HERE / 'folk.metal').read_text().replace('who > 4 ? 1.92', 'who > 4 ? .9') + (HERE / 'jichang.metal').read_text())
    jobs = [dict(out=f'{ART}/jc-hall{i}.jpg', w=1200, h=1280, scene=0, kid=4, phase=0, cx=-3 + 6 * i, cy=0, span=6.4, frames=1, cols=1) for i in range(16)] + [dict(out=f'{ART}/jc-out{i}.jpg', w=1100, h=792, scene=1, kid=3, phase=0, cx=-15 + 10 * i, cy=0, span=7.2, frames=1, cols=1) for i in range(12)]
    jobs += [dict(out=f'{ART}/jc-{n}.jpg', w=w, h=h, scene=s, kid=4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in AIR]
    sprites(d / 'w.metal', jobs)
jichang()
# 火车: (name, scene, w, h, phase, cx, cy, span, frames, cols)
CREW = [('walk', 10, 300, 400, 0, .02, .84, 2.0, 16, 8), ('fix', 11, 340, 480, 0, .10, 1.05, 2.4, 20, 7), ('plate', 12, 420, 260, 0, 0, 2.17, 1.1, 20, 4), ('sit', 13, 360, 440, 0, 0, .76, 1.9, 18, 6), ('fox', 14, 240, 260, 0, .02, .76, .56, 12, 6), ('push', 15, 440, 420, 0, -.50, .84, 2.0, 12, 4), ('coo', 16, 200, 180, 0, .01, .15, .46, 8, 4), ('fly', 17, 260, 260, 0, .0, .03, .80, 10, 5)]
def huoche():                                                                         # one train sawn open along its length, seven countries to go past it, and whoever moves
    rd = lambda n: (HERE / n).read_text(); st, boys, jc = rd('street.metal'), rd('boys.metal'), rd('jichang.metal'); hd = (HERE.parent / 'issues/herd.metal').read_text(); a, b = rd('huoche.metal').split('//==TONE\n'); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda s, x, z: s[s.index(x):s.index(z, s.index(x))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut(hd, 'static float3 ry(', 'static float hash(') + cut(hd, 'static float2 fox(', 'static float2 person(') + cut(boys, 'struct Pose', 'static float2 figure(') + rd('folk.metal').replace('who > 4 ? 1.92', 'who > 4 ? .9') + jc[:jc.index('// ── furniture ──')] + cut(jc, 'static float2 walker(', 'static float2 bones(') + cut(jc, 'static float ring(', 'static float2 carousel(') + a + cut(jc, 'static float march(', 'static float3 tone(') + cut(jc, 'static float3 tone(', 'struct Li').replace('static float3 tone(', 'static float3 tone0(') + b)
    jobs = [dict(out=f'{ART}/hc-car{i}.jpg', w=1200, h=1280, scene=0, kid=4, phase=0, cx=6 * i, cy=0, span=6.4, frames=1, cols=1) for i in range(13)] + [dict(out=f'{ART}/hc-far{i}.jpg', w=3600, h=900, scene=20 + 2 * i, kid=3, phase=0, cx=16, cy=3.76, span=8, frames=0, cols=1) for i in range(7)] + [dict(out=f'{ART}/hc-near{i}.jpg', w=3200, h=800, scene=21 + 2 * i, kid=3, phase=0, cx=16, cy=3, span=8, frames=1, cols=1) for i in range(7)] + [dict(out=f'{ART}/hc-track.jpg', w=720, h=340, scene=18, kid=3, phase=0, cx=1.8, cy=-2.55, span=1.7, frames=1, cols=1)]
    jobs += [dict(out=f'{ART}/hc-{n}.jpg', w=w, h=h, scene=s, kid=4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in CREW]
    sprites(d / 'w.metal', jobs)
huoche()
# 纽约: (name, scene, w, h, phase, cx, cy, span, frames, cols)
CROWD = [('walk', 10, 300, 420, 0, .02, .90, 2.1, 16, 8), ('sit', 11, 380, 420, 0, .15, .85, 2.1, 18, 6), ('eat', 12, 420, 400, 0, .20, .40, 1.45, 24, 6), ('stand', 13, 300, 420, 0, .02, .90, 2.1, 1, 1), ('ride', 14, 300, 420, 0, .02, .90, 2.1, 1, 1), ('gaze', 15, 380, 400, 0, 0, .72, 1.8, 20, 5), ('bus', 30, 420, 470, 0, 0, .78, 1.75, 10, 5), ('p0', 16, 320, 420, 0, .15, .90, 2.1, 16, 8), ('p1', 17, 320, 420, 0, .15, .90, 2.1, 16, 8), ('p2', 18, 320, 420, 0, .15, .90, 2.1, 16, 8), ('p3', 19, 320, 420, 0, .15, .90, 2.1, 16, 8),
    ('truck', 20, 1800, 700, 0, 0, 2.05, 5.6, 1, 1), ('cab', 21, 840, 360, 0, 0, .8, 2.4, 1, 1), ('suv', 22, 840, 360, 0, 0, .8, 2.4, 1, 1), ('van', 23, 840, 360, 0, 0, .8, 2.4, 1, 1), ('moon', 7, 420, 420, 0, 0, 0, 2.06, 1, 1), ('room', 0, 2400, 1350, 0, 0, .5, 4.2, 1, 1), ('sky', 4, 2400, 800, 0, 0, 3, 8, 1, 1), ('well', 1, 2240, 1840, 0, 0, .6, 2.3, 1, 1), ('water', 2, 2448, 1706, 0, 0, -.565, 2.37, 0, 1), ('pond', 6, 2700, 500, 0, 2.7, .5, 1, 0, 1)]
BLOCKS = [(i, 0) for i in range(8)] + [(i, 1) for i in range(4, 9)]                   # the strip: eight across, then down
def niuyue():
    rd = lambda n: (HERE / n).read_text(); st, boys, jc, hc = rd('street.metal'), rd('boys.metal'), rd('jichang.metal'), rd('huoche.metal'); hd = (HERE.parent / 'issues/herd.metal').read_text(); a, b = rd('niuyue.metal').split('//==TONE\n'); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda s, x, z: s[s.index(x):s.index(z, s.index(x))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut(hd, 'static float3 ry(', 'static float hash(') + cut(hd, 'static float2 fox(', 'static float2 person(') + cut(boys, 'struct Pose', 'static float2 figure(') + rd('folk.metal').replace('who > 4 ? 1.92', 'who > 4 ? .9') + jc[:jc.index('// ── furniture ──')] + cut(hc, 'static float rr2(', '// ── who is on it') + cut(jc, 'static float ring(', 'static float2 carousel(') + a + cut(jc, 'static float march(', 'static float3 tone(') + cut(jc, 'static float3 tone(', 'struct Li').replace('static float3 tone(', 'static float3 tone0(') + b)
    jobs = [dict(out=f'{ART}/ny-t{r}{i}.jpg', w=1400, h=1628 if r == 0 else 1260, scene=3, kid=3, phase=0, cx=4 + 8 * i, cy=.9 if r == 0 else -7.35, span=9.3 if r == 0 else 7.2, frames=0, cols=1) for i, r in BLOCKS]
    jobs += [dict(out=f'{ART}/ny-{n}.jpg', w=w, h=h, scene=s, kid=3 if s in (1, 2, 0) else 4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in CROWD]
    sprites(d / 'w.metal', jobs)
niuyue()
# 10路, from the inside: the bus cut open along the aisle, me by the window, the same bus with clear glass
sprites('ten.metal', [dict(out=f'{ART}/ten-in{i}.jpg', w=3040, h=1460, scene=i, kid=3, phase=0, cx=0, cy=1.85, span=4.4, frames=1, cols=1) for i in range(2)] + [dict(out=f'{ART}/ten-strap.jpg', w=120, h=200, scene=2, kid=4, phase=0, cx=0, cy=-.17, span=.42, frames=1, cols=1), dict(out=f'{ART}/ten-cat.jpg', w=300, h=324, scene=3, kid=3, phase=0, cx=0, cy=.19, span=.48, frames=16, cols=8)])
sprites('bus.metal', [dict(out=f'{ART}/ten-out.jpg', w=3200, h=1200, scene=2, kid=0, phase=0, cx=0, cy=1.6, span=3.9, frames=1, cols=1), dict(out=f'{ART}/ten-wheel.jpg', w=320, h=320, scene=1, kid=0, phase=0, cx=0, cy=0, span=1.06, frames=1, cols=1)])
# 镇江: (name, scene, w, h, phase, cx, cy, span, frames, cols)
ROUNDS = [('walk', 10, 300, 420, 0, .02, .90, 2.1, 16, 8), ('bags', 11, 300, 420, 0, .02, .90, 2.1, 16, 8), ('take', 12, 330, 420, 0, .1, .90, 2.1, 12, 6), ('tie', 13, 380, 420, 0, .15, .85, 2.1, 12, 6), ('keep', 14, 330, 420, 0, -.1, .90, 2.1, 12, 6), ('lap', 15, 130, 176, 0, 0, .62, 2.0, 128, 16), ('lap2', 16, 130, 176, 0, 0, .62, 2.0, 128, 16), ('prowl', 17, 84, 84, 0, 0, .18, 1.1, 128, 16), ('cat', 18, 200, 200, 0, 0, .25, .9, 1, 1), ('mesh', 19, 380, 620, 0, 0, -.05, .62, 1, 1), ('boot', 21, 380, 620, 0, 0, -.05, .62, 1, 1), ('hem', 22, 700, 600, 0, 0, -.75, .9, 1, 1), ('lid', 23, 560, 560, 0, 0, 0, 1, 1, 1),
    ('room', 2, 2560, 1600, 0, 0, 0, 1, 1, 1), ('him', 25, 400, 760, 0, .2, -.15, .76, 12, 6), ('eat', 24, 480, 560, 0, -.11, -.14, .27, 24, 6), ('front', 26, 2240, 1400, 0, 0, 0, .74, 1, 1), ('yard', 1, 3072, 1920, 0, 0, 0, 1.2, 0, 1), ('yard2', 1, 3072, 1920, 1, 0, 0, 1.2, 0, 1), ('pave', 3, 1500, 3000, 0, 0, 0, 8, 0, 1), ('pot', 4, 2000, 1250, 0, 0, 0, 2.5, 0, 1), ('shop', 5, 2240, 1400, 0, 0, 0, .74, 0, 1)]
def zhenjiang():
    rd = lambda n: (HERE / n).read_text(); st, boys, jc, hc, ny = rd('street.metal'), rd('boys.metal'), rd('jichang.metal'), rd('huoche.metal'), rd('niuyue.metal'); hd = (HERE.parent / 'issues/herd.metal').read_text(); a, b = rd('zhenjiang.metal').split('//==TONE\n'); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda s, x, z: s[s.index(x):s.index(z, s.index(x))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut(hd, 'static float3 ry(', 'static float hash(') + cut(hd, 'static float2 fox(', 'static float2 person(') + cut(boys, 'struct Pose', 'static float2 figure(') + rd('folk.metal').replace('who > 4 ? 1.92', 'who > 4 ? .9') + jc[:jc.index('// ── furniture ──')] + cut(hc, 'static float rr2(', '// ── who is on it') + cut(ny, 'static float2 mane(', 'static float2 me(') + cut(ny, 'static float2 puss(', '// ── facades') + cut(jc, 'static float ring(', 'static float2 carousel(') + a + cut(jc, 'static float march(', 'static float3 tone(') + cut(jc, 'static float3 tone(', 'struct Li').replace('static float3 tone(', 'static float3 tone0(') + b)
    jobs = [dict(out=f'{ART}/zj-t{i}.jpg', w=1400, h=1628, scene=0, kid=4, phase=0, cx=4 + 8 * i, cy=.9, span=9.3, frames=0, cols=1) for i in range(3)]
    jobs += [dict(out=f'{ART}/zj-{n}.jpg', w=w, h=h, scene=s, kid=4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in ROUNDS]
    sprites(d / 'w.metal', jobs)
zhenjiang()
# 大岛: (name, scene, w, h, phase, cx, cy, span, frames, cols)
ROUTE = [('isle', 0, 3584, 2240, 0, 0, 0, .66, 0, 1), ('dark', 0, 3584, 2240, 1, 0, 0, .66, 0, 1), ('sil', 1, 1920, 640, 0, 0, .05, .24, 1, 1), ('kit', 2, 2240, 1400, 0, 0, 0, .9, 0, 1), ('lot', 3, 2560, 1600, 0, 3.2, .6, 5.2, 0, 1), ('lawn', 4, 2240, 1400, 0, 0, 0, .9, 0, 1), ('hole', 5, 2560, 1600, 0, 0, 0, .9, 1, 1), ('lap', 6, 2240, 1400, 0, 0, 0, .9, 0, 1), ('tall', 6, 1120, 1750, 0, 0, .10, 1.125, 0, 1),
    ('squat', 10, 380, 360, 0, .1, .50, 1.15, 12, 6), ('uhoh', 11, 300, 420, 0, 0, .90, 2.1, 1, 1), ('comes', 12, 300, 420, 0, .02, .90, 2.1, 16, 8), ('pats', 13, 380, 360, 0, .1, .55, 1.25, 12, 6), ('stand', 14, 340, 560, 0, 0, 1.0, 2.3, 12, 6), ('me', 15, 420, 420, 0, 0, .03, .30, 16, 8), ('walk', 16, 170, 170, 0, 0, .22, 1.1, 128, 16), ('sit', 17, 260, 260, 0, 0, .18, .62, 1, 1), ('auto', 18, 160, 140, 0, 0, .7, 5.2, 32, 8), ('car', 19, 1260, 560, 0, 0, .80, 2.55, 1, 1), ('post', 20, 260, 260, 0, 0, .50, 1.5, 24, 8), ('arm', 21, 700, 300, 0, -.62, .28, .62, 1, 1),
    ('pine', 30, 520, 460, 0, -.21, -.03, .25, 1, 1), ('poke', 31, 460, 380, 0, -.15, -.10, .20, 1, 1), ('pick', 32, 520, 380, 0, .20, -.07, .20, 1, 1), ('ice', 33, 380, 380, 0, .11, -.08, .20, 1, 1), ('muff', 34, 520, 520, 0, -.01, -.02, .26, 1, 1), ('tuna', 35, 620, 300, 0, .02, -.15, .16, 1, 1), ('vine', 22, 728, 448, 0, -.05, .065, .51, 20, 4), ('slim', 23, 470, 540, 0, -.03, .085, .56, 20, 4)]
def island():
    rd = lambda n: (HERE / n).read_text(); st, boys, jc, hc, ny, gs = rd('street.metal'), rd('boys.metal'), rd('jichang.metal'), rd('huoche.metal'), rd('niuyue.metal'), rd('gaosu.metal'); hd = (HERE.parent / 'issues/herd.metal').read_text(); a, b = rd('island.metal').split('//==TONE\n'); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda s, x, z: s[s.index(x):s.index(z, s.index(x))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut(hd, 'static float3 ry(', 'static float hash(') + cut(hd, 'static float2 fox(', 'static float2 person(') + cut(boys, 'struct Pose', 'static float2 figure(') + rd('folk.metal').replace('who > 4 ? 1.92', 'who > 4 ? .9') + jc[:jc.index('// ── furniture ──')] + cut(hc, 'static float rr2(', '// ── who is on it') + cut(ny, 'static float2 mane(', 'static float2 me(') + cut(ny, 'static float2 puss(', '// ── facades') + cut(gs, 'static float2 car(', 'static float2 lorry(') + cut(jc, 'static float ring(', 'static float2 carousel(') + a + cut(jc, 'static float march(', 'static float3 tone(') + cut(jc, 'static float3 tone(', 'struct Li').replace('static float3 tone(', 'static float3 tone0(') + b)
    sprites(d / 'w.metal', [dict(out=f'{ART}/is-{n}.jpg', w=w, h=h, scene=s, kid=4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in ROUTE])
island()
# 西雅图: (name, scene, w, h, phase, cx, cy, span, frames, cols)
BERTH = [('bay', 0, 5056, 1152, 0, 16.25, -1.3, 9, 0, 1), ('eve', 0, 2240, 1260, 1, 31, -1.3, 9, 0, 1), ('deck', 1, 1960, 1617, 0, 0, .2, 6.6, 0, 1), *[(f'wall{i}', 2, 2405, 1665, i / 4, 1.2, 2.4, 9, 0, 1) for i in range(4)], ('cream', 3, 2550, 1870, 0, .3, 3.3, 11, 0, 1), ('table', 4, 2520, 1620, 0, 0, 0, 9, 0, 1),
    ('bed', 10, 670, 560, 0, 0, .62, 2.3, 6, 3), ('sits', 11, 670, 560, 0, 0, .62, 2.3, 1, 1), ('row', 12, 410, 420, 0, 0, .5, 3.5, 8, 4), ('ferry', 13, 900, 370, 0, 0, 1.1, 3.7, 1, 1), ('fly', 14, 220, 220, 0, 0, .05, 1.7, 128, 16), ('chip', 15, 260, 220, 0, 0, .04, 1.25, 32, 8), ('pack', 16, 480, 460, 0, .42, .27, 1.75, 12, 4), ('stand', 32, 300, 300, 0, 0, .12, .85, 32, 8),
    ('idle', 17, 260, 260, 0, 0, .2, .8, 24, 6), ('me', 18, 400, 470, 0, -.1, .72, 1.75, 24, 6), ('off', 19, 300, 300, 0, 0, .3, 1.9, 12, 6), ('pass', 20, 210, 370, 0, .02, .9, 2.05, 96, 16), ('look', 21, 420, 760, 0, .05, .9, 2.1, 6, 3), ('dog', 22, 300, 230, 0, .03, .24, .8, 8, 4), ('sill', 23, 260, 240, 0, 0, .3, 1.2, 16, 8), ('pup', 24, 170, 210, 0, 0, .21, .6, 24, 8),
    ('dump', 25, 360, 360, 0, 0, .05, 3.0, 16, 4), ('lid', 26, 740, 650, 0, 0, .12, 2.9, 1, 1), ('pinch', 27, 972, 828, 0, 2.1, -1.6, 4.6, 1, 1), ('sleep', 28, 670, 560, 0, 0, .62, 2.3, 6, 3), ('plank', 29, 260, 220, 0, 0, .04, 1.25, 32, 8), ('dim', 31, 220, 220, 0, 0, .05, 1.7, 128, 16), ('rest', 33, 200, 200, 0, 0, .12, .85, 32, 8), ('stake', 34, 120, 260, 0, 0, .25, 1.3, 1, 1)]
def seattle():
    rd = lambda n: (HERE / n).read_text(); st, boys, jc, hc, ny, gs = rd('street.metal'), rd('boys.metal'), rd('jichang.metal'), rd('huoche.metal'), rd('niuyue.metal'), rd('gaosu.metal'); hd = (HERE.parent / 'issues/herd.metal').read_text(); a, b = rd('gull.metal').split('//==TONE\n'); d = pathlib.Path(tempfile.mkdtemp()); cut = lambda s, x, z: s[s.index(x):s.index(z, s.index(x))]
    (d / 'w.metal').write_text(st[:st.index('static float bloom(')] + cut(hd, 'static float3 ry(', 'static float hash(') + cut(hd, 'static float2 fox(', 'static float2 person(') + cut(boys, 'struct Pose', 'static float2 figure(') + rd('folk.metal').replace('who > 4 ? 1.92', 'who > 4 ? .9') + jc[:jc.index('// ── furniture ──')] + cut(hc, 'static float rr2(', '// ── who is on it') + cut(ny, 'static float2 mane(', 'static float2 me(') + cut(ny, 'static float2 puss(', '// ── facades') + cut(gs, 'static float2 car(', 'static float2 lorry(') + cut(jc, 'static float ring(', 'static float2 carousel(') + a + cut(jc, 'static float march(', 'static float3 tone(') + cut(jc, 'static float3 tone(', 'struct Li').replace('static float3 tone(', 'static float3 tone0(') + b)
    sprites(d / 'w.metal', [dict(out=f'{ART}/gu-{n}.jpg', w=w, h=h, scene=s, kid=4, phase=f, cx=x, cy=y, span=sp, frames=fr, cols=c) for n, s, w, h, f, x, y, sp, fr, c in BERTH])
seattle()
STOPS = [('', '大学南路'), ('gaoxin/', '高新四路'), ('liangma/', '亮马河'), ('genhe/', '根河'), ('weizhou/', '涠洲岛'), ('madison/', 'Madison'), ('lab/', '实验室'), ('caishouli/', '采寿里'), ('bashan/', '巴山'), ('wenyilu/', '文艺路'), ('gaosu/', '高速'), ('jichang/', '机场'), ('huoche/', '火车'), ('niuyue/', '纽约'), ('zhenjiang/', '镇江'), ('island/', '大岛'), ('xiyatu/', '西雅图'), ('april/', '四月'), ('wangping/', '望平街'), ('linjiang/', '临江西路'), ('rooftop/', '八楼天台'), ('night/', '夜里')]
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

HER = 116.9                                                                           # the street taken as a year: the second week of September
SIGN = 3.32, .36
SIGNS = [(-1.2, *SIGN, .56, '翔子米皮', 'a'), (15.6, *SIGN, .52, '芝士炸鸡排', 'b'), (10.3, 2.57, 2.87, .24, '报刊亭', 'c'), (39.4, 2.85, 3.16, .26, '10路', 'd'), (39.4, 2.5, 3.16, .135, '西工大南门', 'd'), (28, *SIGN, .56, '川味大排档', 'a'), (100.4, 2.45, .56, .50, '西北大学', 'v'), (49, 5.30, 1.79, .98, '西北工业大学', 'g'), (70.15, 7.22, .4, .44, '陕西省人民医院', 'm'), (70.15, 6.28, .4, .86, '门诊部', 'm'), (65.9, .80, 2.26, .37, '陕西省人民医院', 'r'), (75.15, 2.83, 3.16, .23, '40路', 'd'), (75.15, 2.47, 3.16, .23, '616路', 'd'),
    (84, 5.06, 2.75, .52, '陕西省交通医院', 'h'), (112.4, *SIGN, .56, '杨姐烤肉', 'n'), (126.6, *SIGN, .50, '粉巷', 'p'), (139.5, *SIGN, .46, '何老二卤汁凉粉', 'e'), (152.8, *SIGN, .56, '翔子米皮', 'a z'), *[s for x, zh, en in ((5.9, '大学南路', 'DAXUE NANLU'), (61.2, '友谊西路', 'YOUYI XILU'), (92.3, '大学南路', 'DAXUE NANLU')) for s in ((x, 2.80, 3.95, .24, zh, 'u'), (x, 2.58, 3.95, .105, en, 'u'))]]
def at(x): return f'{(x + 7) / LONG * 100:.3f}%'
def em(m): return f'calc(var(--m) * {m})'
signs = ''.join(f'<span class="sign {c}" lang="zh" style="left:{at(x)};top:{down(y, z) * 100:.2f}%;font-size:{em(s)}">{t}</span>' for x, y, z, s, t, c in SIGNS)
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
<main class="walk"><div class="view"><div class="street" style="--n:{len(SEQ)}">{"".join(f'<img class="s" data-i="{j}" style="left:{j / len(SEQ) * 100:.4f}%" data-src="{v(f"assets/city/s{k}.jpg")}" alt="">' for j, k in enumerate(SEQ))}{"".join(f'<img class="s up" data-i="{SEQ.index(k)}" style="left:{SEQ.index(k) / len(SEQ) * 100:.4f}%" data-src="{v(f"assets/city/u{k}.jpg")}" alt="">' for k in (6, 7, 8))}{signs}{"".join(win(*w) for w in WINDOWS)}{notes}<a class="ride" href="/city/wangping/" aria-label="10路: 望平街" tabindex="-1"></a></div><canvas aria-hidden="true"></canvas></div></main>
<aside class="note" hidden><p class="when"></p><p class="text" lang="zh"></p><a href="#">Open</a><button aria-label="Close">×</button></aside>
<script>window.CITY = {json.dumps({"posts": v("assets/city/posts.json"), "me": v("assets/issues/herd/me.jpg"), "walk": v("assets/issues/herd/walk.jpg"), "calf": v("assets/issues/herd/calf.jpg"), "trot": v("assets/city/42-walks.jpg"), "sit": v("assets/city/42-sits.jpg"), "her": HER, "long": LONG, "bus": v("assets/city/bus.jpg"), "wheel": v("assets/city/wheel.jpg"), "cy": CY})}</script><script defer src="{v("assets/city/city.js")}"></script></body></html>''')

# ─── the second stop ───
WORDS = []                                                                            # they asked for the street without its sentences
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
<h1>望平街</h1>{stops("wangping/")}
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

# ─── the fifth stop ───
TREE = '院子中间有棵大树，有阵子树上挂了个笼子，养着一只大白兔子，我抱着李42去逗兔子，被兔兔以腚回复。'
assert TREE in (ROOT / '_writing/old/wechat-2022.md').read_text()
def gt(c): return (.5 - (c - GY) * math.cos(.17) / H) * 100                            # where a picture centred at this height sits
def gx(x, y, z): return f'left:{(x + 7) / 70 * 100:.3f}%;top:{(.5 - ((y - GY) * math.cos(.17) - (z - 4.4) * math.sin(.17)) / H) * 100:.2f}%'
wall = ''.join(f'<img class="s" alt="" decoding="async" data-i="{j}" data-src="{v(f"assets/city/gx-{j}.jpg")}" style="left:{j * 20}%">' for j in range(5)) + f'<img class="s up" alt="" decoding="async" data-i="4" data-src="{v("assets/city/gx-up.jpg")}" style="left:80%">'
DESK = 20.2 + 3.6 * math.tan(.17)
wall += ''.join(f'<img class="desk {n}" alt="" decoding="async" data-src="{v(f"assets/city/gx-{n}.jpg")}" style="left:{(64 - 3.78) / 70 * 100:.4f}%;width:{7.56 / 70 * 100:.4f}%;top:{gt(DESK) - 4.2 / H * 50:.4f}%;height:{4.2 / H * 100:.4f}%">' for n in ('dark', 'singe', 'lamp'))
wall += ''.join(f'<span class="sign {c}" lang="zh" style="{gx(x, y, z)};font-size:{em(k)}">{t}</span>' for x, y, z, k, t, c in [(37.45, 3.72, .60, .36, '九座花园', 'nine'), (44.35, 3.30, .52, .50, '便利店', 'shop'), (33.1, 2.79, 1.64, .25, '高新四路', 'blue'), (33.1, 2.57, 1.64, .105, 'GAOXIN SILU', 'blue')])
spots = ''.join(f'<a class="notes {c}" href="/marginalia/{u}" aria-label="{t}" style="{gx(x, y, z)}"></a>' for x, y, z, u, t, c in [(15.6, .55, .75, '2022/#t0324-0256', '24 Mar 2022', ''), (34.2, .2, 4.05, '2021/#t0826-0329', '26 Aug 2021', ''), (54.85, 19.75, .1, '2026/#t0721-0211', '21 Jul 2026', 'late')])
(ROOT / 'city/gaoxin').mkdir(exist_ok=True)
(ROOT / 'city/gaoxin/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>高新四路 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>高新四路</h1><p class="said" lang="zh">{TREE}</p>{stops("gaoxin/")}
<main class="walk"><div class="view gaoxin"><div class="street" style="--n:5">{wall}</div><canvas aria-hidden="true"></canvas><div class="street links" style="--n:5">{spots}</div></div></main>
<script>window.CITY = {json.dumps({"cy": GY, "cage": v("assets/city/gx-cage.jpg"), "desk": DESK, **{n: v(f"assets/city/gx-{n}.jpg") for n in ("holds", "lifts", "slips", "bags")}, "trot": v("assets/city/42-walks.jpg"), "sit": v("assets/city/42-sits.jpg")})}</script><script defer src="{v("assets/city/gaoxin.js")}"></script></body></html>''')

# ─── the sixth stop ───
ICE = '媽的半夜突然想回亮馬河滑冰'
assert ICE in (ROOT / '_writing/old/wechat-2022.md').read_text()
def lx(x, y, z): return f'left:{(x + 7) / 56 * 100:.3f}%;top:{(.5 - ((y - 3.56) * math.cos(.32) - z * math.sin(.32)) / H) * 100:.2f}%'
marks = ''.join(f'<a class="notes {c}" href="/marginalia/{u}" aria-label="{t}" style="{lx(x, y, z)}"></a>' for x, y, z, u, t, c in [(1.0, .75, 1.8, '2022/#t0706-0124', '6 Jul 2022', 'first'), (19.0, 1.4, -9., '2022/#t1127-1152', '27 Nov 2022', 'frost'), (39.2, .75, 1.8, '2026/#t0328-2244', '28 Mar 2026', 'last')])
(ROOT / 'city/liangma').mkdir(exist_ok=True)
(ROOT / 'city/liangma/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>亮马河 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>亮马河</h1><p class="said" lang="zh">{ICE}</p>{stops("liangma/")}
<main class="walk"><div class="view river"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{marks}</div></div></main>
<script>window.CITY = {json.dumps({**{n: [v(f"assets/city/lm-{n}{j}.jpg") for j in range(4)] for n in ("ice", "july", "mask")}, **{n: v(f"assets/city/lm-{n}.jpg") for n in ("skate", "twirl", "easy", "bed", "old", "pull")}})}</script><script defer src="{v("assets/city/liangma.js")}"></script></body></html>''')


# ─── the seventh stop ───
SNOW = '一下楼回根河了'
assert SNOW in (ROOT / '_writing/old/wechat-2025.md').read_text()
def hx(x, y, z): return f'left:{(x + 7) / 70 * 100:.3f}%;top:{(.5 - ((y - 4.9) * math.cos(.2) - z * math.sin(.2)) / H) * 100:.2f}%'
marks = ''.join(f'<a class="notes" href="/marginalia/{u}" aria-label="{t}" style="{hx(x, y, z)}"></a>' for x, y, z, u, t in [(1.98, 5.5, -5.3, '2025/#t0106-0436', '6 Jan 2025'), (34., .5, -2.4, '2023/#t0114-1637', '14 Jan 2023'), (43.2, 1.6, -6.2, '2021/#t0515-1630', '15 May 2021')]) + f'<a class="notes film" href="/marginalia/2023/#t0731-1329" aria-label="31 Jul 2023" style="{hx(46.9, 4.65, -6.75)}"></a>'
(ROOT / 'city/genhe').mkdir(exist_ok=True)
(ROOT / 'city/genhe/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>根河 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>根河</h1><p class="said" lang="zh">{SNOW}</p>{stops("genhe/")}
<main class="walk"><div class="view north"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<span class="sign neon" aria-hidden="true" lang="zh" style="{hx(43.2 + (i - 1.5) * .95, 7.25, -7.1)}">{c}</span>' for i, c in enumerate("河岸旅馆"))}{marks}</div></div></main>
<script>window.CITY = {json.dumps({"night": [v(f"assets/city/gn-night{j}.jpg") for j in range(5)], "light": [None, None] + [v(f"assets/city/gn-light{j}.jpg") for j in range(2, 5)], "mask": [v(f"assets/city/gn-mask{j}.jpg") for j in range(5)], "empire": v("assets/city/gn-empire.jpg"), "lies": v("assets/city/gn-lies.jpg"), "room": v("assets/city/gn-room.jpg"), "trots": v("assets/city/gn-trots.jpg"), "grazes": v("assets/city/gn-grazes.jpg"), "me": v("assets/issues/herd/me.jpg")})}</script><script defer src="{v("assets/city/genhe.js")}"></script></body></html>''')

# ─── the eighth stop ───
AGAIN = '故地重游，發現我其實並沒有自以為的那樣釋然。'
assert AGAIN in (ROOT / '_writing/old/wechat-2024.md').read_text()
def wx(x, y, z): return f'left:{(x + 7) / 70 * 100:.3f}%;top:{(.5 - ((y - 4.9) * math.cos(.2) - z * math.sin(.2)) / H) * 100:.2f}%'
marks = ''.join(f'<a class="notes" data-on="{o}" href="/marginalia/{u}" aria-label="{t}" style="{wx(x, y, z)}"></a>' for o, x, y, z, u, t in [('', .9, .5, -2.6, '2024/#t0105-0804', '5 Jan 2024'), ('quake', 14., 2.0, -2.4, '2024/#t1231-0541', '31 Dec 2024'), ('sheet', 13., 1.1, -1.6, '2024/#t1121-0138', '21 Nov 2024'), ('sea', 44.7, 1.5, -4.4, '2024/#t1223-0256', '23 Dec 2024'), ('eve', 57., 5.9, -13., '2024/#t0106-1746', '6 Jan 2024'), ('sand', 57.6, 0, 3.2, '2024/#t0107-0728', '7 Jan 2024')])
(ROOT / 'city/weizhou').mkdir(exist_ok=True)
(ROOT / 'city/weizhou/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>涠洲岛 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>涠洲岛</h1><p class="said" lang="zh">{AGAIN}</p>{stops("weizhou/")}
<main class="walk"><div class="view isle"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{marks}</div></div></main>
<script>window.CITY = {json.dumps(dict({"night": [v(f"assets/city/wz-night{j}.jpg") for j in range(5)], "eve": [None] + [v(f"assets/city/wz-eve{j}.jpg") for j in range(1, 5)], "mask": [v(f"assets/city/wz-mask{j}.jpg") for j in range(5)], "quake": [v(f"assets/city/wz-quake{j}.jpg") for j in range(9)], "sheet": [v(f"assets/city/wz-sheet{j}.jpg") for j in range(11)]}, folk=dict({n: v(f"assets/city/wz-{n}.jpg") for n in ("ride", "hop", "parked", "i", "she", "record", "run", "out", "pair", "he", "bend", "seek")}, me=v("assets/issues/herd/me.jpg"))))}</script><script defer src="{v("assets/city/weizhou.js")}"></script></body></html>''')

# ─── the ninth stop ───
BOAT = '栈桥边停了一艘小船，船主人悄悄出现又慢慢悠悠把船开走，黑色的湖水和红色的左舷灯。'
assert BOAT in (ROOT / '_writing/old/wechat-2025.md').read_text()
marks = ''.join(f'<a class="notes{c}" data-on="{o}" href="{u}" aria-label="{t}" style="{wx(x, y, z)}"></a>' for o, x, y, z, u, t, c in [('kerb', 1.7, .22, 4.7, '/marginalia/2025/#t1018-2014', '18 Oct 2025', ''), ('beer', 28.0, .8, .1, '/marginalia/2025/#t1018-2014', '18 Oct 2025', ''), ('street', 29.6, 0, -9.5, '/city/wangping/', '望平街', ' door'), ('boat', 32.6, 0, -4., '/marginalia/2025/#t1019-0050', '19 Oct 2025', ''), ('cloud', 28.0, .8, .1, '/marginalia/2025/#t1019-0050', '19 Oct 2025', ''), ('code', 59.95, 3.75, -2.2, '/marginalia/2025/#t1019-0050', '19 Oct 2025', '')])
(ROOT / 'city/madison').mkdir(exist_ok=True)
(ROOT / 'city/madison/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Madison — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1>Madison</h1><p class="said" lang="zh">{BOAT}</p>{stops("madison/")}
<main class="walk"><div class="view lake"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{marks}</div></div></main>
<script>window.CITY = {json.dumps(dict({"night": [v(f"assets/city/md-night{j}.jpg") for j in range(5)], "flash": [None] + [v(f"assets/city/md-flash{j}.jpg") for j in range(1, 5)], "mask": [v(f"assets/city/md-mask{j}.jpg") for j in range(5)], "street": v("assets/city/wp-night1.jpg"), "desk": [v(f"assets/city/md-{n}.jpg") for n in ("desk0", "desk1", "desk2", "desk3", "storm", "asleep", "dawn")]}, folk={n: v(f"assets/city/md-{n}.jpg") for n in ("pat", "mine", "his", "drink", "hem", "boat", "man", "moored", "wave", "dash", "leap", "swim", "wet")}))}</script><script defer src="{v("assets/city/madison.js")}"></script></body></html>''')

# ─── the tenth stop ───
MINE = '我和博后哥俩人站在机器旁边同时保持着一个单手抱胸单手撑下巴神情涣散的动作，博后哥说啥我都说行，我说啥博后哥也都说行，已经达成了一种奇怪的一致。'
assert MINE in (ROOT / '_writing/old/wechat-2025.md').read_text()
def lab_at(l, x, y, z): return f'left:{x / (140 / 3) * 100:.3f}%;top:{(.5 - ((y * math.cos(.34) - z * math.sin(.34)) - 1.08) / 9 + 4 - l) * 100:.2f}%'
LAB = [('mice', 0, 5.18, 2.57, .05, '2026/#t0424-1548', '24 Apr 2026'), ('mice', 0, 3.1, .85, 1.75, '2026/#t0210-2013', '10 Feb 2026'), ('mice', 0, 4.6, .3, 2.45, '2025/#t0402-1057', '2 Apr 2025'), ('mice', 0, 8.1, 1.0, .4, '2026/#t0430-1708', '30 Apr 2026'), ('water', 1, 2.55, 1.5, .9, '2023/#t1015-0922', '15 Oct 2023'), ('water', 1, 6.42, .9, 1.3, '2026/#t0423-1620', '23 Apr 2026'), ('water', 1, 5.35, 1.3, 2.3, '2024/#t0402-1508', '2 Apr 2024'), ('oven', 2, 1.9, 1.27, 1.1, '2025/#t1026-1041', '26 Oct 2025'), ('heart', 2, 5.3, 1.0, 1.6, '2025/#t0415-0025', '15 Apr 2025'), ('heart', 2, 6.3, .8, 1.2, '2026/#t0915-0314', '15 Sep 2026'), ('lock', 3, 5.0, 2.2, 0, '2025/#t0129-1749', '29 Jan 2025'), ('up4', 4, -2.1, 1.0, .9, '2026/#t0407-0629', '7 Apr 2026'), ('room', 4, 5.4, 4.45, 2.1, '2025/#t0307-1330', '7 Mar 2025'), ('room', 4, 7.35, 1.4, 1.3, '2025/#t1010-0254', '10 Oct 2025'), ('room', 4, 16.45, 2.85, .3, '2025/#t0811-1657', '11 Aug 2025'), ('room', 4, 14.0, .3, 3.0, '2026/#t0401-1740', '1 Apr 2026'), ('room', 4, 22.6, 1.3, 2.6, '2025/#t1024-1119', '24 Oct 2025'), ('room', 4, 25.15, 1.27, 1.0, '2025/#t1114-0939', '14 Nov 2025'), ('rain', 4, 21.4, 2.6, 0, '2025/#t1126-0032', '26 Nov 2025'), ('room', 4, 34.9, 1.0, 1.3, '2026/#t0205-0142', '5 Feb 2026'), ('wire', 4, 32.6, 1.0, 1.2, '2026/#t0225-1600', '25 Feb 2026'), ('oct', 4, 40.8, .9, 1.35, '2026/#t0108-1738', '8 Jan 2026'), ('box', 4, 40.2, .85, 1.3, '2026/#t0402-1250', '2 Apr 2026'), ('night', 4, 45.5, 1.2, .2, '2026/#t0222-0004', '22 Feb 2026'), ('gift', 4, 43.3, 1.4, 2.4, '2026/#t0411-0733', '11 Apr 2026'), ('bye', 4, 43.6, 1.4, 2.2, '2026/#t0425-1303', '25 Apr 2026'), ('out', 4, 45.55, 1.1, .1, '2026/#t0330-1919', '30 Mar 2026'), ('six', 6, 41.7, 1.1, .9, '2026/#t1214-1605', '14 Dec 2026')]
for *_, u, t in LAB: assert (w := re.match(r'(\d{4})/#t(\d\d)(\d\d)-(\d\d)(\d\d)$', u)) and f'## {w[1]}-{w[2]}-{w[3]} {w[4]}:{w[5]}' in (ROOT / f'_writing/old/wechat-{w[1]}.md').read_text(), u
marks = ''.join(f'<a class="notes" data-on="{o}" href="/marginalia/{u}" aria-label="{t}" style="{lab_at(l, x, y, z)}"></a>' for o, l, x, y, z, u, t in LAB)
(ROOT / 'city/lab').mkdir(exist_ok=True)
(ROOT / 'city/lab/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>实验室 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">实验室</h1><p class="said" lang="zh">{MINE}</p>{stops("lab/")}
<main class="walk"><div class="view lab"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{marks}</div></div></main>
<script>window.CITY = {json.dumps(dict(off=[v(f"assets/city/lab-off{j}.jpg") for j in range(11)], on=[v(f"assets/city/lab-on{j}.jpg") for j in range(11)], stair=v("assets/city/lab-stair11.jpg"), front=v("assets/city/lab-front11.jpg"), folk={n[0]: v(f"assets/city/lab-{n[0]}.jpg") for n in LABS}))}</script><script defer src="{v("assets/city/lab.js")}"></script></body></html>''')
# ─── the eleventh stop ───
LONGT = [(0, 1, -4.15, 1.45, 0, 1.8, '2021/#t0515-1630', '15 May 2021', 0), (7, 7, -4.15, 1.45, 0, 1.8, '2021/#t0815-2302', '15 Aug 2021', 0), (10, 10, 2.8, 5.45, -24.3, 1.8, '2026/#t1204-0555', '4 Dec 2026', 1)]          # from which leg to which, where, how big
for *_, u, t, _l in LONGT: assert (w := re.match(r'(\d{4})/#t(\d\d)(\d\d)-(\d\d)(\d\d)$', u)) and f'## {w[1]}-{w[2]}-{w[3]} {w[4]}:{w[5]}' in (ROOT / f'_writing/old/wechat-{w[1]}.md').read_text(), u
marks = ''.join(f'<a class="notes" data-at="{i} {j} {x} {y} {z} {w}"{" data-lit=1" if l else ""} href="/marginalia/{u}" aria-label="{t}"></a>' for i, j, x, y, z, w, u, t, l in LONGT)
(ROOT / 'city/april').mkdir(exist_ok=True)
FLOWERS = [('00', '2023', 't0407-0542', '7 Apr 2023', (0, .0, 0)), ('11', '2023', 't0404-0616', '4 Apr 2023', (-.2, 1.0, -.8)), ('21', '2023', 't0404-1340', '4 Apr 2023', (.12, .62, -.4)), ('30', '2023', 't0405-1916', '5 Apr 2023', (.02, 1.17, -.62)), ('43', '2023', 't0408-1502', '8 Apr 2023', (0, .7, -1.2)), ('53', '2023', 't0410-0151', '10 Apr 2023', (.78, 1.0, -.7)), ('61', '2023', 't0407-1319', '7 Apr 2023', (.08, 0, 0)), ('70', '2023', 't0411-0925', '11 Apr 2023', (.42, .28, -.62)), ('90', '2024', 't0608-2123', '8 Jun 2024', (.31, 1.0, -1.1)), ('a1', '2023', 't0418-0729', '18 Apr 2023', (-.02, .5, -.42)), ('b0', '2023', 't0407-1319', '7 Apr 2023', (0, .9, .175)), ('c2', '2026', 't0401-0315', '1 Apr 2026', (.95, 1.0, 1.05)), ('c3', '2026', 't0403-0309', '3 Apr 2026', (.02, .55, .3))]
for _, y, i, _, _ in FLOWERS: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/april/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>四月 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">四月</h1>{stops("april/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{" ".join(map(str, at))}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, at in FLOWERS)}</div></div></main>
<script>window.CITY = {json.dumps({n: v(f"assets/city/ap-{n}.jpg") for n, _, _ in APRIL})}</script><script defer src="{v("assets/city/april.js")}"></script></body></html>''')
(ROOT / 'city/bashan').mkdir(exist_ok=True)
HILL = [('d', '2024', 't0531-0416', '31 May 2024', (-3.5, -2.6)), ('d', '2026', 't0512-1602', '12 May 2026', (1.4, -42.6)), ('d', '2026', 't0512-2211', '12 May 2026', (-1.0, -56.0)), ('u', '2024', 't1006-0442', '6 Oct 2024', (1.2, -15.6)), ('u', '2026', 't1029-1435', '29 Oct 2026', (-2.6, 2.3)), ('g', '2026', 't1003-0517', '3 Oct 2026', (-3.75, 1.9)), ('k', '2026', 't1003-0517', '3 Oct 2026', (-2.6, 2.6)), ('r', '2026', 't1003-0517', '3 Oct 2026', (-2.6, 2.6))]
for _, y, i, _, _ in HILL: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/bashan/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>巴山 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">巴山</h1>{stops("bashan/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{" ".join(map(str, at))}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, at in HILL)}</div></div></main>
<script>window.CITY = {json.dumps(dict(hill={f"{n}{i}": v(f"assets/city/ba-{n}{i}.jpg") for n, _, r in BASHAN for i in r}, moves={n: [v(f"assets/city/ba-{n}.jpg"), w, h, x, y, z, f, c] for n, _, w, h, x, y, z, f, c in MOVES}))}</script><script defer src="{v("assets/city/bashan.js")}"></script></body></html>''')
(ROOT / 'city/wenyilu').mkdir(exist_ok=True)
INK = [('lid', '2026', 't0311-2230', '11 Mar 2026', (0, 0)), ('0', '2026', 't0719-1036', '19 Jul 2026', (.02, -.14)), ('12', '2026', 't0821-2138', '21 Aug 2026', (.07, -.05)), ('21', '2026', 't0922-1929', '22 Sep 2026', (-.13, -.25)), ('me', '2026', 't0114-1355', '14 Jan 2026', (0, 0))]
for _, y, i, _, _ in INK: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/wenyilu/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>文艺路 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">文艺路</h1>{stops("wenyilu/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{" ".join(map(str, at))}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, at in INK)}</div></div></main>
<script>window.CITY = {json.dumps(dict(ring={f"{a}{b}": v(f"assets/city/wy-{a}{b}.jpg") for a, b in WY}, hands={n: [v(f"assets/city/wy-h{n}.jpg"), x, y, w, h] for n, _, _, x, y, w, h in HANDS}, lid=[v(f"assets/city/wy-lid{i}.jpg") for i in range(10)], wet=v("assets/city/wy-wet.jpg"), me=v("assets/city/wy-me.jpg"), mine=v("assets/city/wy-mine.jpg")))}</script><script defer src="{v("assets/city/wenyilu.js")}"></script></body></html>''')
(ROOT / 'city/gaosu').mkdir(exist_ok=True)
DRIVE = [('hill', '2026', 't0731-1846', '31 Jul 2026'), ('before', '2024', 't0624-1910', '24 Jun 2024'), ('toy', '2025', 't0526-2131', '26 May 2025'), ('birds', '2025', 't1126-1532', '26 Nov 2025'), ('moon', '2026', 't0731-2233', '31 Jul 2026'), ('fog', '2024', 't1226-0102', '26 Dec 2024'), ('flat', '2026', 't1102-1557', '2 Nov 2026'), ('dusk', '2026', 't1102-1713', '2 Nov 2026'), ('boar', '2024', 't1026-2314', '26 Oct 2024')]
for _, y, i, _ in DRIVE: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/gaosu/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>高速 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">高速</h1>{stops("gaosu/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t in DRIVE)}</div></div></main>
<script>window.CITY = {json.dumps(dict(inside={n: v(f"assets/city/gs-{n}.jpg") for n in ("day", "night", "chen", "toy", "shelf", "truck", "back", "coach", "driven")}, go=v("assets/city/gs-go.jpg"), him=v("assets/city/gs-him.jpg"), by={n: [v(f"assets/city/gs-{n}.jpg"), x, y, sp, a] for _, n, x, y, sp, a, _ in GS}, boar=[v(f"assets/city/gs-boar{i}.jpg") for i in range(3)]))}</script><script defer src="{v("assets/city/gaosu.js")}"></script></body></html>''')
(ROOT / 'city/jichang').mkdir(exist_ok=True)
HALL = [('buns', '2024', 't0119-1250', '19 Jan 2024', 6.6, 1.2, -.9), ('closed', '2023', 't1213-1621', '13 Dec 2023', 18.35, 1.3, -1.5), ('board', '2026', 't0623-0554', '23 Jun 2026', 24.8, 3.45, -2.8), ('sleep', '2023', 't0418-0729', '18 Apr 2023', 28.0, .75, -1.7), ('awake', '2026', 't0130-0447', '30 Jan 2026', 30.2, .75, -1.7), ('fly', '2023', 't0603-1814', '3 Jun 2023', 33.7, 1.3, -2.8), ('mend', '2025', 't0802-1629', '2 Aug 2025', 0, 0, 0), ('queue', '2025', 't0803-0338', '3 Aug 2025', 51.0, 1.2, -2.4), ('bar', '2025', 't0419-0607', '19 Apr 2025', 59.4, 1.35, -1.1), ('lily', '2026', 't0115-0928', '15 Jan 2026', 0, 0, 0), ('wind', '2025', 't0303-0809', '3 Mar 2025', 78.9, 1.1, -1.3)]
for _, y, i, *_ in HALL: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/jichang/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>机场 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">机场</h1>{stops("jichang/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{a},{b_},{c}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, a, b_, c in HALL)}</div></div></main>
<script>window.CITY = {json.dumps(dict(hall=[v(f"assets/city/jc-hall{i}.jpg") for i in range(16)], out=[v(f"assets/city/jc-out{i}.jpg") for i in range(12)], s={n: [v(f"assets/city/jc-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in AIR}))}</script><script defer src="{v("assets/city/jichang.js")}"></script></body></html>''')
(ROOT / 'city/huoche').mkdir(exist_ok=True)
SEATS = [('screw', '2026', 't0930-0331', '30 Sep 2026', 5.45, 2.15, -.5), ('ad', '2024', 't0622-2133', '22 Jun 2024', 3.325, 1.47, -2.5), ('station', '2026', 't0110-1437', '10 Jan 2026', 14.6, .72, -1.5), ('letter', '2021', 't0528-2122', '28 May 2021', 11.6, 1.62, -2.55), ('beer', '2021', 't1019-2114', '19 Oct 2021', 23.05, .95, -2.1), ('grandpa', '2026', 't1003-0517', '3 Oct 2026', 31.95, 1.0, -2.0), ('trolley', '2026', 't0829-1708', '29 Aug 2026', 0, 0, 0), ('far', '2024', 't0622-0153', '22 Jun 2024', 29.77, 1.36, -2.55), ('bunks', '2025', 't1229-0132', '29 Dec 2025', 42.6, 1.15, -1.7), ('flowers', '2025', 't0724-2246', '24 Jul 2025', 45.29, 1.02, -2.2), ('pigeons', '2021', 't0325-2230', '25 Mar 2021', 52.95, .95, -2.1), ('fox', '2021', 't1007-0002', '7 Oct 2021', 61.68, .95, -2.0)]
for _, y, i, *_ in SEATS: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/huoche/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>火车 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">火车</h1>{stops("huoche/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{a},{b_},{c}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, a, b_, c in SEATS)}</div></div></main>
<script>window.CITY = {json.dumps(dict(car=[v(f"assets/city/hc-car{i}.jpg") for i in range(13)], far=[v(f"assets/city/hc-far{i}.jpg") for i in range(7)], near=[v(f"assets/city/hc-near{i}.jpg") for i in range(7)], track=v("assets/city/hc-track.jpg"), s={n: [v(f"assets/city/hc-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in CREW}))}</script><script defer src="{v("assets/city/huoche.js")}"></script></body></html>''')
(ROOT / 'city/niuyue').mkdir(exist_ok=True)
WELL = [('cats', '2026', 't0827-0158', '27 Aug 2026', 1.1, 1.25, -2.4), ('moon', '2026', 't0825-2022', '25 Aug 2026', 0, 0, 0), ('glass', '2026', 't1130-1940', '30 Nov 2026', .62, .22, 0), ('jam', '2024', 't0622-1800', '22 Jun 2024', -.62, -.12, 0), ('table', '2026', 't0811-1949', '11 Aug 2026', 9.5, 1.15, -3.9), ('pong', '2026', 't0818-0157', '18 Aug 2026', 17.9, 1.0, -2.5), ('mochi', '2026', 't1204-1708', '4 Dec 2026', 32.6, 1.35, -3.0), ('down', '2026', 't0819-1427', '19 Aug 2026', 48, -3.55, -.22), ('pond', '2025', 't0202-1735', '2 Feb 2025', 62.0, -6.7, -2.5), ('pond', '2026', 't0115-0928', '15 Jan 2026', 69.6, -7.3, -2.5), ('orion', '2026', 't0830-1453', '30 Aug 2026', -.085, -1.306, 0), ('card', '2024', 't0623-2118', '23 Jun 2024', .29, -.625, 0)]
for _, y, i, *_ in WELL: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/niuyue/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>纽约 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">纽约</h1>{stops("niuyue/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" data-at="{a},{b_},{c}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t, a, b_, c in WELL)}</div></div></main>
<script>window.CITY = {json.dumps(dict(t={f"{r}{i}": v(f"assets/city/ny-t{r}{i}.jpg") for i, r in BLOCKS}, s={n: [v(f"assets/city/ny-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in CROWD}))}</script><script defer src="{v("assets/city/niuyue.js")}"></script></body></html>''')
(ROOT / 'city/zhenjiang').mkdir(exist_ok=True)
SNOW = [('feet', '2026', 't0708-0015', '8 Jul 2026'), ('street', '2021', 't0515-1630', '15 May 2021'), ('keep', '2024', 't0425-0422', '25 Apr 2024'), ('pig', '2025', 't0930-1347', '30 Sep 2025'), ('him', '2022', 't0615-0840', '15 Jun 2022'), ('back', '2022', 't0615-0840', '15 Jun 2022')]
for _, y, i, _ in SNOW: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/zhenjiang/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>镇江 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">镇江</h1>{stops("zhenjiang/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t in SNOW)}</div></div></main>
<script>window.CITY = {json.dumps(dict(t=[v(f"assets/city/zj-t{i}.jpg") for i in range(3)], s={n: [v(f"assets/city/zj-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in ROUNDS}))}</script><script defer src="{v("assets/city/zhenjiang.js")}"></script></body></html>''')
HEAT = [('line', 't0521-0429', '21 May 2026'), ('isle', 't0214-0051', '14 Feb 2026'), ('pine', 't0618-0128', '18 Jun 2026'), ('cold', 't0619-1508', '19 Jun 2026'), ('ice', 't0621-0332', '21 Jun 2026'), ('tuna', 't0622-0132', '22 Jun 2026'), ('south', 't0619-1633', '19 Jun 2026'), ('post', 't0620-2023', '20 Jun 2026'), ('cat', 't0621-0339', '21 Jun 2026'), ('spoon', 't0622-0209', '22 Jun 2026'), ('vine', 't0622-1603', '22 Jun 2026')]
for _, i, _ in HEAT: assert f'id="{i}"' in (ROOT / 'marginalia/2026/index.html').read_text(), i
(ROOT / 'city/island').mkdir(exist_ok=True)
(ROOT / 'city/island/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>大岛 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">大岛</h1>{stops("island/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" href="/marginalia/2026/#{i}" aria-label="{t}"></a>' for n, i, t in HEAT)}</div></div></main>
<script>window.CITY = {json.dumps(dict(s={n: [v(f"assets/city/is-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in ROUTE}))}</script><script defer src="{v("assets/city/island.js")}"></script></body></html>''')
GULLS = [('bed', 2023, 't1013-0108', '13 Oct 2023'), ('piers', 2026, 't1007-0019', '7 Oct 2026'), ('chips', 2023, 't1013-1310', '13 Oct 2023'), ('rain', 2023, 't1012-1234', '12 Oct 2023'), ('me', 2023, 't1015-0922', '15 Oct 2023'), ('dusk', 2026, 't0901-2305', '1 Sep 2026'), ('pups', 2023, 't1013-0108', '13 Oct 2023'), ('sill', 2025, 't0725-2004', '25 Jul 2025'), ('near', 2026, 't0617-1228', '17 Jun 2026'), ('far', 2026, 't0617-1438', '17 Jun 2026'), ('plank', 2026, 't1127-0728', '27 Nov 2026')]
for _, y, i, _ in GULLS: assert f'id="{i}"' in (ROOT / f'marginalia/{y}/index.html').read_text(), (y, i)
(ROOT / 'city/xiyatu').mkdir(exist_ok=True)
(ROOT / 'city/xiyatu/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>西雅图 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">西雅图</h1>{stops("xiyatu/")}
<main class="walk"><div class="view april"><canvas aria-hidden="true"></canvas><div class="marks">{"".join(f'<a class="notes" data-in="{n}" href="/marginalia/{y}/#{i}" aria-label="{t}"></a>' for n, y, i, t in GULLS)}</div></div></main>
<script>window.CITY = {json.dumps(dict(s={n: [v(f"assets/city/gu-{n}.jpg"), w, h, x, y, sp, fr, c] for n, _, w, h, _, x, y, sp, fr, c in BERTH}))}</script><script defer src="{v("assets/city/gull.js")}"></script></body></html>''')
(ROOT / 'city/caishouli').mkdir(exist_ok=True)
(ROOT / 'city/caishouli/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>采寿里 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"></head><body>
<h1 lang="zh">采寿里</h1>{stops("caishouli/")}
<main class="walk"><div class="view lilong"><canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="marks">{marks}</div></div></main>
<script>window.CITY = {json.dumps(dict(keys=KEYS, **{n: [v(f"assets/city/cs-{n}{j}.{"png" if n == "far" else "jpg"}") for j in range(len(KEYS))] for n in ("noon", "rain", "night", "far")}, folk={n[0]: v(f"assets/city/cs-{n[0]}.jpg") for n in WHO}))}</script><script defer src="{v("assets/city/caishouli.js")}"></script></body></html>''')

def drift():                                                                          # 夜里: my bed, the whale that lifts it, and the fish that cried the sea
    if all((ROOT / f'{ART}/nt-{n}.jpg').exists() for n in ('bed', 'whale', 'fish')): return
    st = (HERE / 'street.metal').read_text(); hd = (HERE.parent / 'issues/herd.metal').read_text(); boys = (HERE / 'boys.metal').read_text(); d = pathlib.Path(tempfile.mkdtemp())
    a = 'if (u.scene == 1) return person(p, u.phase);'; c = '  switch (int(m)) {'; e = 'float ya = u.scene == 4 ? .28 : .34; float pi = .07;'; assert all(hd.count(x) == 1 for x in (a, c, e))
    w = hd.replace(a, 'if (u.scene == 1) return u.kid == 0 ? bed(p, u.phase) : u.kid == 1 ? whale(p, u.phase) : fish(p, u.phase);').replace(e, 'float ya = u.kid == 0 ? .16 : u.kid == 1 ? .30 : .10; float pi = u.kid == 0 ? .24 : u.kid == 1 ? .16 : .02;')
    w = w.replace(c, c + ' case 100: return float3(.82, .80, .76); case 101: return float3(.34, .19, .10) * (.8 + .4 * noise(p * float3(3, 30, 30))); case 102: return float3(.86, .85, .82); case 103: return fract(p.x * 3.4) < .5 ? float3(.16, .34, .56) : float3(.84, .84, .80); case 104: { float3 q = swim(p, u.phase); float g = smoothstep(-.02, -.16, q.y + .05 * q.x + .03 * noise(q * 9.)) * smoothstep(-.7, .1, q.x); float3 k = mix(float3(.055, .085, .12), float3(.11, .15, .19), noise(q * 5.)); k = mix(k, float3(.62, .66, .66) * (.62 + .38 * smoothstep(-.5, .3, sin(atan2(q.z, -q.y) * 26.))), g); return mix(k, float3(.70, .72, .70), .55 * step(.76, noise(q * 21. + 3.)) * smoothstep(.2, 1.2, q.x)); } case 105: return mix(float3(.90, .50, .22), float3(.96, .83, .62), smoothstep(.04, -.16, p.y)) * (.86 + .2 * smoothstep(.3, .5, length(fract(float2(p.x * 11. + .5 * fmod(floor(p.y * 13.), 2.), p.y * 13.)) - .5))); case 106: return float3(.88, .38, .16); case 107: return float3(.015, .015, .02); case 108: return float3(.95, .95, .93); case 109: return float3(.55, .85, 1.0);')
    assert w.count('sp * sh * (m >= 60 ? 1.1') == 1; w = w.replace('sp * sh * (m >= 60 ? 1.1', 'sp * sh * (m >= 107 ? 1.1 : m >= 100 ? .10')
    cyl = st[st.index('static float cyl('):]; cyl = cyl[:cyl.index('\n') + 1]; bx = st[st.index('static float box('):]; bx = bx[:bx.index('\n') + 1]; k = w.index('static float2 map(')
    w = w[:k] + ('' if 'static float cyl(' in hd else cyl) + ('' if 'static float box(' in hd else bx) + boys[boys.index('struct Pose'):boys.index('static float2 brink(')] + (HERE / 'drift.metal').read_text() + w[k:]; (d / 'd.metal').write_text(w)
    sprites(d / 'd.metal', [dict(out=f'{ART}/nt-bed.jpg', w=960, h=560, scene=1, kid=0, phase=0, cx=0, cy=.21, span=1.62, frames=1, cols=1), dict(out=f'{ART}/nt-whale.jpg', w=640, h=280, scene=1, kid=1, phase=0, cx=-.10, cy=-.02, span=2.05, frames=20, cols=4), dict(out=f'{ART}/nt-fish.jpg', w=176, h=128, scene=1, kid=2, phase=0, cx=-.10, cy=.06, span=.98, frames=12, cols=4)])
drift()
# ─── every piece a window: a house for each month, lit from the minute it was written ───
sys.dont_write_bytecode = True; sys.path.insert(0, str(HERE.parent)); import build as b
SEEN = {}                                                                             # windows that look like what was written behind them: which room, and 1 never goes out, 2 split by lightning, 4 mended, 8 birds on the sill
def seen(when, has, room=None, flag=0): SEEN[when] = (has, room, flag)
for w in ('2025-10-15 16:33', '2025-07-26 00:47'): seen(w, '橘', 9)
for w, has in (('2025-11-02 23:08', '劈裂'), ('2025-11-10 19:57', '没修窗户'), ('2025-11-10 21:27', '雷劈裂'), ('2025-12-14 22:07', '再不修窗户')): seen(w, has, 4, 2)
seen('2026-05-07 19:44', '终于修好了', 4, 4); seen('2025-07-25 20:04', '海鸥桑', 0, 8); seen('2025-07-04 15:49', '绿绿的书架', 10); seen('2023-07-31 13:29', '八小时版的帝国大厦', 11); seen('2026-07-21 02:11', '坐在窗台弹吉他', 12); seen('2025-09-03 22:27', 'led灯带', 13); seen('2024-08-25 13:24', '遮光窗帘', 14); seen('2026-07-30 09:45', '有盏灯留畀我', 15, 1)
for w, has, r in (('2026-10-06 06:44', '宇宙诞生时的余晖', 16), ('2025-11-17 10:05', '一片池塘', 17), ('2026-07-16 22:29', '人类周边', 18), ('2026-01-15 07:23', '猫像个雷一样', 19), ('2024-05-31 04:16', '有株葵花', 20), ('2026-10-03 05:17', '茅草房子', 20), ('2026-03-21 03:07', '小阁楼', 21), ('2021-07-23 04:26', '濕潤的彩虹', 22), ('2021-10-07 00:02', '火车开进', 23), ('2026-11-07 20:37', '下一宿棋', 24), ('2025-04-11 23:52', '踩着落叶', 25), ('2026-08-30 14:53', '獵戶座', 26), ('2025-07-03 18:13', '弹钢琴', 27), ('2026-06-03 12:59', '鬃獅蜥', 28), ('2025-11-28 08:19', '冰箱并不能静止时空', 29), ('2025-10-24 11:26', '等下雪了', 31), ('2024-07-19 07:19', '三个汽油桶', 36), ('2023-07-09 22:59', '病房里的奶奶', 32), ('2025-11-23 14:14', '门诊咨询师', 33), ('2024-04-27 02:31', '谁半夜站在厨房', 6), ('2026-12-28 08:35', '灶台前的背影', 6), ('2025-11-04 16:56', '一排酒', 34), ('2025-10-31 03:01', '把灯关了', 35), ('2026-07-15 14:10', '边浇水', 40), ('2025-07-02 14:23', '准备睡午觉', 37), ('2024-10-03 22:03', '好想你俩', 39)): seen(w, has, r)
def windows():
    old = sorted((p for f in sorted((b.HERE / 'old').glob('*.md')) for p in b.read_old(f, False)), key=lambda p: (p.date, p.clock)); months, n, met = {}, {}, set()
    for p in old:
        k = f'{p.date} {p.clock}'; n[k] = n.get(k, 0) + 1; r = int(hashlib.md5(f'{k}{n[k]}'.encode()).hexdigest()[:6], 16); room = {'poem': (8, 30, 17, 8, 26, 16, 31, 8)[r % 8], 'essay': (1, 27, 1, 0, 24, 1, 25)[r % 7], 'travel': (2, 23, 2, 20)[r % 4], 'note': (0, 1, 8, 27, 25, 30, 37, 0)[r % 8]}.get(p.kind, 3 if p.images and r % 5 < 2 else (4, 5, 6, 7, 0, 38, 21, 5, 25, 34, 17, 7, 39, 24, 37, 27, 4, 18, 29, 23, 35, 6, 38, 40, 16, 39, 26)[r // 7 % 27]); flag = 0
        if k in SEEN and k not in met: has, q, flag = SEEN[k]; assert has in p.html, k; room = room if q is None else q; met.add(k)
        h, m = map(int, p.clock.split(':')); months.setdefault((p.date.year, p.date.month), []).append([p.date.day, h * 60 + m, room | flag << 6] + ([n[k]] if n[k] > 1 else []))
    for y in {y for y, _ in months}:                                                  # every window opens onto something
        ids = set(re.findall(r'<article[^>]* id="(t\d{4}-\d{4}(?:-\d+)?)"', (ROOT / f'marginalia/{y}/index.html').read_text())); want = {f't{m:02}{d:02}-{t // 60:02}{t % 60:02}' + (f'-{k[0]}' if k else '') for (yy, m), l in months.items() if yy == y for d, t, _, *k in l}; assert want <= ids, (y, sorted(want - ids)[:5])
    assert met == set(SEEN), set(SEEN) - met; return [[y, m, l] for (y, m), l in months.items()]
NIGHT = windows(); print(sum(len(l) for *_, l in NIGHT), 'windows in', len(NIGHT), 'houses')
(ROOT / 'city/night').mkdir(exist_ok=True)
(ROOT / 'city/night/index.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>夜里 — Annemi Li</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;700&family=Noto+Sans+SC:wght@400;700;900&family=Noto+Serif+SC:wght@400;600&display=swap">
<link rel="stylesheet" href="{v("assets/city/city.css")}"><link rel="stylesheet" href="{v("assets/city/night.css")}"></head><body>
<h1 lang="zh">夜里</h1>{stops("night/")}
<main class="walk"><div class="view homes"><canvas tabindex="0" role="application" aria-label="A city adrift at night, a window for every piece. Enter opens the nearest one."></canvas><i class="orb" hidden></i><p class="tip" hidden></p><a class="all" href="/marginalia/all/">Everything</a>
<div class="dial" role="slider" tabindex="0" aria-label="The hour" aria-valuemin="0" aria-valuemax="1439" aria-valuenow="1125"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46"/>{"".join(f'<path d="M50 9v{8 if i % 3 == 0 else 4}" transform="rotate({i * 30} 50 50)"/>' for i in range(12))}<path class="hand h" d="M50 55V27"/><path class="hand m" d="M50 57V14"/><circle class="pin" cx="50" cy="50" r="3.5"/></svg><b>18:45</b></div></div>
<section class="letter" hidden aria-label="What was written"><header><a class="day" href="/marginalia/all/"></a><button class="prev" aria-label="The one before"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><button class="next" aria-label="The one after"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button><button class="shut" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header><div class="inside" tabindex="0"></div></section></main>
<script>window.CITY = {json.dumps(dict(months=NIGHT, rooms=v("assets/city/nt-rooms.jpg"), bed=v("assets/city/nt-bed.jpg"), whale=v("assets/city/nt-whale.jpg"), fish=v("assets/city/nt-fish.jpg"), bus=v("assets/city/bus.jpg"), wheel=v("assets/city/wheel.jpg")), separators=(",", ":"))}</script><script defer src="{v("assets/city/night.js")}"></script></body></html>''')

# ── 10路 ── every stop ends with the bus to the next one. What goes by outside is the place itself: what I see pulling away (out) and pulling in (to), each a picture, how much of its height, and where its middle is
def sc(names, h=.6, c=.6, half=0): return [[n, h, c, half] for n in names.split()]
ROAD = {  # slug: (arriving, leaving, dark arriving, dark leaving, what stands by the road: colour, width, gap)
 '': (sc('s0 s1 s2', c=.64), sc('s9 s10 s11', c=.64), 0, 0, ('150 138 118', .20, 3.1)),
 'gaoxin/': (sc('gx-0 gx-1', c=.56), sc('gx-3 gx-4', c=.56), 0, .9, ('58 46 38', .16, 3.7)),
 'liangma/': (sc('lm-ice0 lm-ice1 lm-ice3', c=.42), sc('lm-july1 lm-july0', c=.46), 0, .9, ('30 32 34', .05, 2.9)),
 'genhe/': (sc('gn-night0 gn-night1', c=.6), sc('gn-light4 gn-light3', c=.56), .9, .1, ('214 210 214', .12, 2.3)),
 'weizhou/': (sc('wz-night0 wz-night2', c=.5), sc('wz-eve4 wz-eve2', c=.5), .15, .35, ('36 28 24', .14, 4.1)),
 'madison/': (sc('md-night0 md-night1', c=.52), sc('md-night4 md-night1', c=.52), .5, 1, ('44 30 20', .18, 3.5)),
 'lab/': (sc('lab-on0 lab-on8', .56, .40), sc('lab-on10 lab-on4', .56, .40), .2, .7, ('40 42 46', .10, 4.6)),
 'caishouli/': (sc('cs-night0 cs-rain0', c=.60), sc('cs-noon0', c=.60), .9, 0, ('96 88 76', .20, 3.3)),
 'bashan/': (sc('ba-d2 ba-d0 ba-d3', .72, .56), sc('ba-d3 ba-g0', .72, .56), 0, 0, ('70 92 44', .24, 5.2)),
 'wenyilu/': (sc('wy-02 wy-12', .62, .56), sc('wy-04 wy-12', .62, .56), 0, 0, ('84 76 68', .15, 3.4)),
 'gaosu/': (sc('hc-far3', .80, .52), sc('hc-far3', .80, .52), .1, .6, ('120 124 128', .06, 3.0)),
 'jichang/': (sc('jc-out1 jc-out2', .80, .44, 1), sc('jc-out7 jc-out6', .80, .44, 1), .05, .4, ('90 96 104', .07, 5.4)),
 'huoche/': (sc('hc-far5', .80, .52), sc('hc-far1', .80, .46), .1, .9, ('52 44 40', .09, 2.6)),
 'niuyue/': (sc('ny-t00 ny-t01 ny-t02', .56, .50), sc('ny-t04 ny-t03 ny-t05', .56, .50), .9, .8, ('26 24 28', .09, 3.2)),
 'zhenjiang/': (sc('zj-t0 zj-t1', .56, .46), sc('zj-t2 zj-t1', .56, .46), .5, .6, ('60 62 70', .07, 3.4)),
 'island/': (sc('is-isle', .80, .47), sc('is-dark', .80, .47), .35, .95, ('20 22 24', .12, 6.2)),
 'xiyatu/': (sc('gu-bay', .84, .52), sc('gu-eve', .84, .52), 0, .7, ('78 70 62', .16, 4.4)),
 'april/': (sc('hc-far4', .80, .50), sc('hc-far4', .80, .50), .3, .3, None),
 'wangping/': (sc('wp-day0 wp-day1 wp-day2', c=.44), sc('wp-night2 wp-night1', c=.44), 0, .9, ('56 44 34', .17, 3.3)),
 'linjiang/': (sc('lj-night0 lj-night1', c=.62), sc('lj-night2 lj-night1', c=.62), .9, .9, ('66 48 22', .17, 3.9)),
 'rooftop/': (sc('rf-night0 rf-night1', c=.56), sc('rf-night2 rf-night1', c=.56), .9, .9, ('28 28 48', .30, 6.5)),
 'night/': (sc('hc-far6 s6', c=.56), sc('hc-far6 s7 s8', c=.60), 1, 1, ('24 22 32', .16, 3.0))}
# who runs alongside, by the stop we leave: sheet, first frame, how many, frames to a length of road (or a second, in the air), height, size, turned round, in the air
ALONG = {1: ('skate', 0, 24, 9, .05, .40, 1, 0), 2: ('trots', 0, 20, 12, .04, .36, 1, 0), 3: ('trots', 0, 20, 12, .04, .36, 1, 0), 4: ('ride', 0, 20, 8, .05, .40, 1, 0), 7: ('hens', 0, 24, 14, .03, .55, 1, 0), 8: ('hens', 0, 24, 14, .03, .55, 1, 0), 10: ('boar', 0, 12, 7, -.10, .50, 0, 0), 11: ('liner', 0, 1, 1, .62, .55, 1, 1), 12: ('fly', 0, 10, 11, .62, .46, 1, 1), 13: ('truck', 0, 1, 1, .02, .27, 1, 0), 15: ('car', 0, 1, 1, .02, .30, 1, 0), 16: ('fly2', 0, 8, 9, .62, .50, 1, 1), 20: ('fish', 0, 12, 8, .55, .62, 1, 1), 21: ('whale', 0, 20, 7, .60, .95, 1, 1)}
SHEET = dict(me=('ny-bus', 420, 470, 0, .78, 1.75, 10, 5), strap=('ten-strap', 120, 200, 0, -.17, .42, 1, 1), deer=('ten-deer', 968, 748, .15, 1.16, 2.72, 5, 1), trots=('gn-trots', 352, 272, .15, 1.16, 2.72, 20, 5), mouse=('lab-mouse', 240, 130, 0, .08, .28, 10, 5), hens=('ten-hens', 572, 330, 0, .18, 1.6, 24, 4), coo=('hc-coo', 200, 180, .01, .15, .46, 8, 4), cat=('ten-cat', 300, 324, 0, .19, .48, 16, 8), gull=('gu-idle', 260, 260, 0, .2, .8, 24, 6), fish=('nt-fish', 176, 128, -.10, .06, .98, 12, 4), whale=('nt-whale', 640, 280, -.10, -.02, 2.05, 20, 4), skate=('lm-skate', 220, 200, -.05, .82, 2.0, 24, 8), ride=('wz-ride', 338, 260, -.25, .80, 2.0, 20, 5), boar=('gs-boar0', 340, 260, 0, .55, 1.4, 12, 4), liner=('jc-liner', 420, 150, 0, .45, 2.0, 16, 4), fly=('hc-fly', 260, 260, 0, .03, .80, 10, 5), fly2=('gu-fly', 220, 220, 0, .05, 1.7, 128, 16), truck=('ny-truck', 1800, 700, 0, 2.05, 5.6, 1, 1), car=('is-car', 1260, 560, 0, .80, 2.55, 1, 1))
ABOARD = dict(deer=3, mouse=6, hens=8, coo=12, cat=14, gull=16, fish=20)
def ride_(i, slug, title):
    nxt, name = STOPS[(i + 1) % len(STOPS)]; a, b = ROAD[slug], ROAD[nxt]; pic = lambda l: [[v(f'assets/city/{n}.jpg'), h, c, k] for n, h, c, k in l]; on = ['me', 'strap'] + [k for k, n in ABOARD.items() if i >= n] + ([ALONG[i][0]] if i in ALONG else [])
    data = dict(i=i, to=f'/city/{nxt}', name=name, road=[pic(a[1]), pic(b[0])], dark=[a[3], b[2]], post=[a[4], b[4]], sky='#1a1c2a', by=ALONG.get(i), out=v('assets/city/ten-out.jpg'), wheel=v('assets/city/ten-wheel.jpg'), room=[v('assets/city/ten-in0.jpg'), v('assets/city/ten-in1.jpg')], s={k: [v(f'assets/city/{SHEET[k][0]}.jpg'), *SHEET[k][1:]] for k in dict.fromkeys(on)})
    f = ROOT / 'city' / slug / 'index.html'; h = f.read_text(); mark = '<script>window.CITY'; assert h.count(mark) == 1, slug
    f.write_text(h.replace(mark, f'<script>window.TEN = {json.dumps(data, separators=(",", ":"), ensure_ascii=False)}</script><script defer src="{v("assets/city/ten.js")}"></script>' + mark))
for i, (u, t) in enumerate(STOPS): ride_(i, u, t)
