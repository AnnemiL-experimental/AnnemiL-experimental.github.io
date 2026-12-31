#include <metal_stdlib>
using namespace metal;
// 李42: red gold, pale long hair on the chest and behind the legs, a whitened muzzle, a tail like a fan. scene 0 walks, scene 1 sits.
struct U { int w, h, scene, kid; float phase, cx, cy, span; };
static float smin(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
static float ell(float3 p, float3 r) { float a = length(p / r), b = length(p / (r * r)); return a * (a - 1.) / b; }
static float cone(float3 p, float3 a, float3 b, float r, float s) { float3 q = p - a, d = b - a; float h = clamp(dot(q, d) / dot(d, d), 0., 1.); return length(q - d * h) - mix(r, s, h); }
static float3 rz(float3 p, float a) { float c = cos(a), s = sin(a); return float3(c * p.x + s * p.y, c * p.y - s * p.x, p.z); }
static float hash(float3 p) { p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
static float noise(float3 x) { float3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
  return mix(mix(mix(hash(i), hash(i + float3(1,0,0)), f.x), mix(hash(i + float3(0,1,0)), hash(i + float3(1,1,0)), f.x), f.y), mix(mix(hash(i + float3(0,0,1)), hash(i + float3(1,0,1)), f.x), mix(hash(i + float3(0,1,1)), hash(i + float3(1,1,1)), f.x), f.y), f.z); }
static float2 un(float2 a, float2 b) { return a.x < b.x ? a : b; }
// 1 coat 3 nose 4 eye 5 tongue 6 mouth 7 ear; a is the red hair, b the pale, and they run into each other
struct Dog { float a, b; float2 r; };
static void head(float3 h, float w, thread Dog &D) {
  float d = ell(h, float3(.122, .106, .100)); d = smin(d, cone(h, float3(.06, -.024, 0), float3(.180, -.044, 0), .068, .050), .05); d = smin(d, ell(h - float3(.05, .050, 0), float3(.07, .052, .074)), .04); D.a = smin(D.a, d, .06);
  D.b = smin(D.b, cone(h, float3(.09, -.055, 0), float3(.182, -.062, 0), .042, .036), .03); D.b = smin(D.b, cone(h, float3(.02, -.092, 0), float3(.145, -.112, 0), .042, .024), .03);
  D.r = un(D.r, float2(cone(h, float3(.075, -.084, 0), float3(.180, -.094, 0), .030, .020), 6)); D.r = un(D.r, float2(ell(rz(h - float3(.182, -.112, .008), -.50), float3(.048, .010, .024)), 5)); D.r = un(D.r, float2(ell(h - float3(.232, -.022, 0), float3(.022, .021, .027)), 3));
  float3 s = float3(h.x, h.y, abs(h.z)); D.r = un(D.r, float2(length(s - float3(.090, .028, .070)) - .0155, 4)); float3 e = rz(s - float3(-.028, -.030, .108), .20 + .06 * sin(w)); float ear = ell(e, float3(.060, .112, .026)); ear = smin(ear, ell(e - float3(-.006, -.07, 0), float3(.040, .062, .020)), .03); D.r = un(D.r, float2(ear, 7)); }
static float paw(float3 p, float3 f, float lift) { float3 q = rz(p - f, -.7 * lift); float d = ell(q - float3(.020, .002, 0), float3(.054, .034, .038)); return max(d, -q.y - .032); }
static Dog walk(float3 p, float ph) {
  float w = ph * 2. * M_PI_F; p.y -= .008 * cos(2. * w); Dog D; D.r = float2(1e3, 0);
  float d = ell(p - float3(.15, .49, 0), float3(.25, .195, .160)); d = smin(d, ell(p - float3(-.09, .495, 0), float3(.33, .182, .160)), .1); d = smin(d, ell(p - float3(-.27, .505, 0), float3(.19, .175, .148)), .1); d = smin(d, cone(p, float3(.23, .57, 0), float3(.43, .745, 0), .160, .118), .12);
  float b = ell(p - float3(.335, .47, 0), float3(.115, .205, .105)); b = smin(b, ell(p - float3(.42, .62, 0), float3(.07, .11, .07)), .06); b = smin(b, ell(p - float3(-.02, .345, 0), float3(.27, .062, .085)), .06);
  for (int i = 0; i < 4; i++) { bool hind = i < 2; float s = i % 2 ? 1. : -1.; float a = fract(ph + (hind ? 0. : .75) + (s > 0. ? .0 : .5)), duty = .62, S = .40, lift = 0; float3 hip = hind ? float3(-.31, .47, .085 * s) : float3(.20, .45, .085 * s), f = float3(hip.x + (hind ? -.02 : .03), .034, .080 * s);
    if (a < duty) f.x += S * (.5 - a / duty); else { float v = (a - duty) / (1. - duty); f.x += S * (-.5 + v * v * (3. - 2. * v)); lift = sin(v * M_PI_F); f.y += .075 * lift; }
    if (hind) { float3 hk = f + float3(-.070 - .02 * lift, .150 + .02 * lift, 0), st = mix(hip, hk, .55) + float3(.065, .0, 0); float l = smin(cone(p, hip, st, .125, .080), cone(p, st, hk, .078, .040), .06); l = smin(l, cone(p, hk, f, .040, .033), .04); d = smin(d, l, .07); b = smin(b, cone(p, mix(hip, hk, .35) + float3(-.075, -.02, 0), hk + float3(-.018, .05, 0), .050, .022), .04); }
    else { float3 el = mix(hip, f, .42) + float3(-.035, .0, 0); float l = smin(cone(p, hip, el, .090, .056), cone(p, el, f, .049, .034), .05); d = smin(d, l, .07); b = smin(b, cone(p, el + float3(-.036, .02, 0), mix(el, f, .75) + float3(-.030, 0, 0), .036, .012), .04); }
    b = smin(b, paw(p, f, lift), .02); }
  float sw = .055 * sin(w), up = .02 * sin(2. * w); float3 a = float3(-.41, .56, 0), c1 = float3(-.555, .585 + up, sw * .6), c = float3(-.69, .67 + up, sw * 1.5), e = float3(-.77, .77 + up, sw * 2.); float t = smin(cone(p, a, c1, .055, .056), cone(p, c1, c, .056, .046), .04); t = smin(t, cone(p, c, e, .046, .014), .03); d = smin(d, t, .06); b = smin(b, ell(p - float3(-.585, .535 + up, sw), float3(.115, .080, .028)), .04); b = smin(b, ell(rz(p - float3(-.70, .625 + up, sw * 1.6), -.7), float3(.085, .070, .026)), .05);
  D.a = d; D.b = b; head(rz(p - float3(.505, .815 + .008 * sin(2. * w + 1.), 0), .04 + .04 * sin(2. * w)), 2. * w, D); return D; }
static Dog sit(float3 p, float ph) {
  float w = ph * 2. * M_PI_F; Dog D; D.r = float2(1e3, 0); float d = ell(p - float3(-.13, .19, 0), float3(.205, .185, .180)); d = smin(d, cone(p, float3(-.10, .26, 0), float3(.065, .53, 0), .175, .145), .1); d = smin(d, cone(p, float3(.06, .55, 0), float3(.125, .74, 0), .145, .112), .08); float3 s = float3(p.x, p.y, abs(p.z)); d = smin(d, ell(s - float3(-.05, .155, .115), float3(.165, .135, .072)), .04);
  d = smin(d, cone(s, float3(.10, .42, .085), float3(.180, .05, .085), .075, .034), .05); float b = ell(rz(p - float3(.135, .47, 0), .16), float3(.115, .200, .112)); b = smin(b, ell(p - float3(.17, .63, 0), float3(.07, .10, .07)), .06); b = smin(b, cone(s, float3(.075, .33, .092), float3(.135, .13, .088), .045, .012), .04); b = smin(b, min(paw(s, float3(.085, .034, .140), 0), paw(s, float3(.190, .034, .082), 0)), .02);
  float sw = .11 * sin(w); float t = cone(p, float3(-.29, .10, 0), float3(-.46, .065, sw), .055, .055); t = smin(t, cone(p, float3(-.46, .065, sw), float3(-.62, .080, sw * 2.2), .055, .020), .04); d = smin(d, t, .05); b = smin(b, ell(p - float3(-.52, .050, sw * 1.4), float3(.14, .042, .085)), .03);
  D.a = d; D.b = b; head(rz(p - float3(.185, .815, 0), .10 + .015 * sin(w)), w, D); return D; }
static Dog dog(float3 p, constant U &u) { return u.scene == 1 ? sit(p, u.phase) : walk(p, u.phase); }
static float strand(float3 p, constant U &u) { float3 q = rz(p, u.scene == 1 ? -.9 : -.30); float v = noise(p * 9.) * 1.6; return .6 * noise(float3(q.x * 17. + v, q.y * 84., p.z * 84.)) + .4 * noise(float3(q.x * 34. + v, q.y * 170., p.z * 170.)); }
static float strand2(float3 p) { float v = noise(p * 11.) * 1.8; return .6 * noise(float3(p.x * 64. + v, p.y * 13. , p.z * 64.)) + .4 * noise(float3(p.x * 130. + v, p.y * 27., p.z * 130.)); }
static float2 map(float3 p, constant U &u) { Dog D = dog(p, u); float w = smoothstep(-.03, .04, D.a - D.b); float d = smin(D.a, D.b, .055); if (d < .06) d += mix(.010 * (strand(p, u) - .5), .026 * (strand2(p) - .58), w); float2 r = D.r; if (r.y == 7. && r.x < .05) r.x += .010 * (strand2(p) - .5); return un(float2(d, 1), r); }
static float3 nrm(float3 p, constant U &u) { float e = .0016; float2 k = float2(1, -1); return normalize(k.xyy * map(p + k.xyy * e, u).x + k.yyx * map(p + k.yyx * e, u).x + k.yxy * map(p + k.yxy * e, u).x + k.xxx * map(p + k.xxx * e, u).x); }
static float shade(float3 o, float3 d, constant U &u) { float r = 1, t = .02; for (int i = 0; i < 40 && t < 1.2; i++) { float h = map(o + d * t, u).x; if (h < .0008) return 0; r = min(r, 9. * h / t); t += clamp(h * .7, .008, .1); } return r; }
static float4 look(float2 px, constant U &u) {
  float2 s = float2((px.x - .5 * u.w) / u.h, (.5 * u.h - px.y) / u.h) * u.span; float ya = .34, pi = .07; float3 f = -float3(sin(ya) * cos(pi), sin(pi), cos(ya) * cos(pi)), r = normalize(cross(f, float3(0, 1, 0))), up = cross(r, f); float3 o = float3(u.cx, u.cy, 0) + r * s.x + up * s.y - f * 3.;
  float t = 1.6; float2 h = 0; bool hit = false; for (int i = 0; i < 160; i++) { h = map(o + f * t, u); if (h.x < .0006) { hit = true; break; } t += h.x * .6; if (t > 4.6) break; } if (!hit) return float4(0);
  float3 p = o + f * t, n = nrm(p, u); int m = int(h.y + .5); Dog D = dog(p, u); float w = m == 1 ? smoothstep(-.035, .045, D.a - D.b) : 0., st = mix(strand(p, u), strand2(p), m == 7 ? 1. : w), g = noise(p * 5.);
  float3 red = mix(float3(.215, .070, .016), float3(.47, .205, .062), smoothstep(.25, .75, st)), cream = mix(float3(.44, .245, .110), float3(.74, .54, .34), smoothstep(.3, .75, st)); float3 a = m == 1 ? mix(red, cream, max(w * .92, .16 * smoothstep(.45, .7, g))) : m == 7 ? red * .74 : m == 3 ? float3(.14, .065, .055) : m == 4 ? float3(.012, .008, .006) : m == 5 ? float3(.66, .20, .22) : float3(.05, .02, .02);
  float3 hc = u.scene == 1 ? float3(.185, .815, 0) : float3(.505, .815, 0); float3 q = p - hc; if (m == 1 && q.x > .05) a = mix(a, float3(.76, .64, .50), .85 * smoothstep(.08, .19, q.x) * smoothstep(.02, -.05, q.y)); if (m == 1 && w > .5) a = mix(a, float3(.76, .66, .52), .7 * smoothstep(.10, .05, p.y));
  float3 key = normalize(float3(-.35, .9, .55)); float ao = clamp(.35 + map(p + n * .05, u).x * 13., 0., 1.), sh = shade(p + n * .006, key, u); float3 c = a * (float3(1.7, 1.5, 1.25) * max(dot(n, key), 0.) * sh + float3(.50, .54, .62) * ao * (.65 + .35 * n.y) + float3(.22, .18, .14) * ao * max(n.z, 0.));
  float fr = pow(1. - max(dot(n, -f), 0.), 3.); if (m == 1 || m == 7) c += a * fr * .7 * ao; if (m > 2 && m < 6) c += .55 * pow(max(dot(n, normalize(key - f)), 0.), m == 4 ? 30. : 40.); return float4(c, 1); }
kernel void draw(texture2d<float, access::write> out [[texture(0)]], constant U &u [[buffer(0)]], constant int &row0 [[buffer(1)]], uint2 g [[thread_position_in_grid]]) {
  uint2 q = uint2(g.x, g.y + row0); if (int(q.y) >= u.h || int(q.x) >= u.w) return; float4 s = 0; for (int i = 0; i < 16; i++) s += look(float2(q) + float2((i % 4 + .5) / 4., (i / 4 + .5) / 4.), u);
  s /= 16.; float3 c = s.a > 0 ? s.rgb / s.a : 0; c = c * (2.51 * c + .03) / (c * (2.43 * c + .59) + .14); out.write(float4(pow(clamp(c, 0., 1.), 1. / 2.2), s.a), q); }
