#include <metal_stdlib>
using namespace metal;
// December 2026: the herd, modelled as distance fields and lit here. Units are metres; everybody faces +x.
struct U { int w, h, scene, kid; float phase, cx, cy, span; };   // span: how many metres the picture is high

static float smin(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
static float ell(float3 p, float3 r) { float a = length(p / r), b = length(p / (r * r)); return a * (a - 1.) / b; }
static float cone(float3 p, float3 a, float3 b, float r, float s) { float3 q = p - a, d = b - a; float h = clamp(dot(q, d) / dot(d, d), 0., 1.); return length(q - d * h) - mix(r, s, h); }
static float box(float3 p, float3 b, float r) { float3 q = abs(p) - b + r; return length(max(q, 0.)) + min(max(q.x, max(q.y, q.z)), 0.) - r; }
static float3 ry(float3 p, float a) { float c = cos(a), s = sin(a); return float3(c * p.x + s * p.z, p.y, -s * p.x + c * p.z); }
static float3 rz(float3 p, float a) { float c = cos(a), s = sin(a); return float3(c * p.x + s * p.y, -s * p.x + c * p.y, p.z); }
static float3 rx(float3 p, float a) { float c = cos(a), s = sin(a); return float3(p.x, c * p.y + s * p.z, -s * p.y + c * p.z); }
static float hash(float3 p) { p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
static float noise(float3 x) { float3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
  return mix(mix(mix(hash(i), hash(i + float3(1,0,0)), f.x), mix(hash(i + float3(0,1,0)), hash(i + float3(1,1,0)), f.x), f.y),
             mix(mix(hash(i + float3(0,0,1)), hash(i + float3(1,0,1)), f.x), mix(hash(i + float3(0,1,1)), hash(i + float3(1,1,1)), f.x), f.y), f.z); }
static float fbm(float3 p) { return .5 * noise(p) + .25 * noise(p * 2.03) + .125 * noise(p * 4.1) + .0625 * noise(p * 8.2); }
static float2 un(float2 a, float2 b) { return a.x < b.x ? a : b; }

// a chain of cones through a cubic
static float limb(float3 p, float3 a, float3 b, float3 c, float3 d, float r0, float r1, thread float &along) {
  float best = 1e9; float3 q = a;
  for (int i = 1; i <= 9; i++) { float t = i / 9., s = 1. - t; float3 n = s*s*s*a + 3.*s*s*t*b + 3.*s*t*t*c + t*t*t*d;
    float3 e = n - q, f = p - q; float h = clamp(dot(f, e) / dot(e, e), 0., 1.); float u = (i - 1 + h) / 9.; float g = length(f - e * h) - mix(r0, r1, pow(u, .8)); if (g < best) { best = g; along = u; } q = n; }
  return best;
}
static float ear(float3 p, float flare, float size, float droop) {           // pivot at the front edge; hangs back and down
  p = ry(p, flare); p = rz(p, droop); p /= size;
  p.z += .22 * p.x * p.x + .05 * sin(p.y * 7. + 1.) * smoothstep(-.1, -.9, p.x);
  float d = ell(p - float3(-.44, -.10, 0), float3(.54, .66, .055));
  d = smin(d, ell(p - float3(-.30, -.52, 0), float3(.30, .48, .05)), .25);
  d = smin(d, ell(p - float3(-.12, .1, 0), float3(.2, .42, .09)), .2);
  return d * size * .8;
}
static float3 knee(float3 a, float3 b, float l, float m) { float3 d = b - a; float n = min(length(d), l + m - .002); float x = (n * n + l * l - m * m) / (2. * n); float y = sqrt(max(l * l - x * x, 0.)); float3 u = normalize(d); return a + u * x + float3(-u.y, u.x, 0) * y; }
static float leg(float3 p, float3 hip, float ph, bool hind, float kid) {
  ph = fract(ph); float duty = .70, S = 1.18; float3 f = float3(hip.x, .2, hip.z * .92); float lift = 0;
  if (ph < duty) f.x += S * (.5 - ph / duty); else { float v = (ph - duty) / (1. - duty); f.x += S * (-.5 + v * v * (3. - 2. * v)); lift = sin(v * M_PI_F); f.y += .26 * lift; }
  float3 k = knee(hip, f, hind ? .81 : .80, hind ? .775 : .78);
  float d = smin(cone(p, hip, k, hind ? .42 : .34, hind ? .245 : .23), cone(p, k, f, hind ? .235 : .225, .215), .12);
  float3 q = rz(p - f, (hind ? -.5 : -.8) * lift);
  float pad = smin(cone(q, float3(0, .02, 0), float3(.03, -.1, 0), .2, .235), 1e3, .1); pad = max(pad, -q.y - .19);
  d = smin(d, pad, .1);
  for (int i = -1; i < 2; i++) d = min(d, ell(q - float3(.235 - .04 * i * i, -.13, .11 * i), float3(.045, .055, .05)));
  return d;
}
static float2 elephant(float3 p, float ph, bool kid) {
  float w = ph * 2. * M_PI_F, big = kid ? 1.18 : 1.; float along = 0;
  p.y -= .025 * sin(2. * w + .6); float roll = .018 * sin(w); p.z += roll * (p.y - 1.);
  float d = ell(p - float3(-.12, 1.98, 0), float3(1.36, .80, .72));
  d = smin(d, ell(p - float3(-.95, 2.02, 0), float3(.70, .84, .60)), .45);
  d = smin(d, ell(p - float3(.78, 2.14, 0), float3(.70, .84, .58)), .45);
  d = smin(d, ell(p - float3(-.1, 1.62, 0), float3(1.0, .60, .60)), .4);
  // legs: hind foot, then the front one on the same side
  d = smin(d, leg(p, float3(-1.0, 1.72, .33), ph, true, kid), .22); d = smin(d, leg(p, float3(.80, 1.74, .34), ph + .77, false, kid), .22);
  d = smin(d, leg(p, float3(-1.0, 1.72, -.33), ph + .5, true, kid), .22); d = smin(d, leg(p, float3(.80, 1.74, -.34), ph + .27, false, kid), .22);
  float nod = .05 * sin(2. * w + 1.2);
  float3 h = p - float3(1.42, 2.56, 0); h = rz(h, nod) / big;                // head space, pivot at the neck
  float hd = cone(h, float3(-.55, -.12, 0), float3(.25, .10, 0), .58, .46);
  hd = smin(hd, ell(h - float3(.42, .16, 0), float3(.46, .54, .43)), .25);
  hd = smin(hd, ell(h - float3(.48, .46, .13), float3(.27, .25, .2)), .2); hd = smin(hd, ell(h - float3(.48, .46, -.13), float3(.27, .25, .2)), .2);
  hd = smin(hd, cone(h, float3(.40, -.22, 0), float3(.62, -.52, 0), .28, .13), .16);
  float ears = 1e9; float sw = sin(w + .5), sz = .16 * sin(w - .4); float L = kid ? .72 : 1.;
  float tr = limb(h, float3(.68, .10, 0), float3(1.10, -.42 * L, 0), float3(1.02 + .08 * sw, -1.25 * L, sz), float3(1.16 + .16 * sw, -2.02 * L, sz * 1.6), .315, .085, along);
  hd = smin(hd, tr, .16);
  for (int s = -1; s < 2; s += 2) { float3 e = float3(h.x, h.y, h.z * s);
    ears = min(ears, ear(e - float3(.26, .06, .42), -.20 + .15 * sin(w + 1. + s * .5), kid ? .86 : 1.22, -.10));
    hd = smin(hd, ell(e - float3(.70, .16, .30), float3(.12, .1, .1)), .08); }
  d = smin(d, hd * big, .22); ears *= big;
  float tl = limb(p, float3(-1.55, 2.42, 0), float3(-1.86, 2.2, 0), float3(-1.84, 1.6, .1 * sw), float3(-1.90, 1.12, .22 * sw), .085, .03, along);
  d = smin(d, tl, .08);
  float2 r = float2(d, tr * big < d + .02 ? 1.5 : 1.); if (ears < d) r.y = 1.2; r.x = smin(r.x, ears, .025);
  if (!kid) for (int s = -1; s < 2; s += 2) { float3 e = float3(h.x, h.y, h.z * s); float a = limb(e, float3(.70, -.22, .21), float3(.95, -.52, .29), float3(1.22, -.66, .32), float3(1.50, -.50, .22), .078, .022, along); r = un(r, float2(a, 2)); }
  for (int s = -1; s < 2; s += 2) r = un(r, float2(length(float3(h.x, h.y, h.z * s) - float3(.735, .15, .372)) * big - .043, 3));
  r = un(r, float2(ell(rz(p - float3(-1.91, 1.0, .24 * sw), .1), float3(.05, .17, .05)), 4));
  return r;
}
static float2 fox(float3 p) {                                                // the plush one
  float2 r = float2(ell(p, float3(.075, .11, .07)), 12); r = un(r, float2(ell(p - float3(.02, .14, 0), float3(.075, .065, .075)), 12)); r = un(r, float2(ell(p - float3(.09, .125, 0), float3(.045, .03, .035)), 13));
  for (int s = -1; s < 2; s += 2) r = un(r, float2(cone(p, float3(-.01, .18, .045 * s), float3(-.02, .245, .055 * s), .028, .006), 12));
  return un(r, float2(cone(p, float3(-.06, -.07, 0), float3(-.17, -.02, .01), .04, .05), 12));
}
static float2 person(float3 p, float ph) {                                   // me: 1.65 m, trench coat, green scarf, long curly hair
  float w = ph * 2. * M_PI_F; float2 r = float2(1e9, 0); p.y -= .015 * cos(2. * w);
  for (int s = -1; s < 2; s += 2) { float q = fract(ph + (s > 0 ? 0. : .5)); float3 f = float3(0, .07, .075 * s); float duty = .62, S = .6;
    if (q < duty) f.x = S * (.5 - q / duty); else { float v = (q - duty) / (1. - duty); f.x = S * (-.5 + v * v * (3. - 2. * v)); f.y += .13 * sin(v * M_PI_F); }
    float3 hip = float3(0, .88, .08 * s), k = knee(hip, f, .42, .42); r = un(r, float2(min(cone(p, hip, k, .08, .055), min(cone(p, k, f, .058, .05), cone(p, f, f + float3(.13, -.02, 0), .05, .04))), 5)); }
  float sway = .035 * sin(w); float3 c = p; float low = smoothstep(1.1, .5, p.y);
  c.x -= sway * low; float y = clamp(p.y, .52, 1.32); float rad = mix(.235, .155, smoothstep(.5, 1.05, y)) + .03 * smoothstep(1.05, 1.28, y); 
  float coat = length(float2(c.x * .92, c.z * (1. + .1 * low))) - rad - .006 * sin(atan2(c.z, c.x) * 9. + 2.) * low; coat = max(coat, abs(p.y - .92) - .40); coat = max(coat, -(length(c.xz) - rad + .03) - 1e3 * step(.56, p.y));
  coat = smin(coat * .8, ell(p - float3(0, 1.30, 0), float3(.13, .10, .19)), .08); r = un(r, float2(coat, 6));
  r = un(r, float2(box(p - float3(0, 1.0, 0), float3(.175, .022, .175), .02) + .0 , 7));
  r = un(r, float2(min(cone(p, float3(0, 1.30, .18), float3(.02 - .1 * sin(w), 1.03, .24), .062, .052), cone(p, float3(.02 - .1 * sin(w), 1.03, .24), float3(.12 - .12 * sin(w), .82, .22), .052, .04)), 6));
  r = un(r, float2(min(cone(p, float3(0, 1.30, -.18), float3(.0, 1.05, -.24), .062, .055), cone(p, float3(0, 1.05, -.24), float3(.2, 1.12, -.12), .052, .042)), 6));
  r = un(r, float2(smin(ell(p - float3(.01, 1.40, 0), float3(.125, .062, .125)), cone(p, float3(-.09, 1.38, .06), float3(-.24 + .03 * sin(2. * w), 1.12, .10), .045, .05), .05), 8));
  r = un(r, float2(smin(ell(p - float3(.022, 1.54, 0), float3(.084, .108, .074)), ell(p - float3(.108, 1.525, 0), float3(.018, .02, .014)), .02), 9));
  float3 h = p - float3(-.035, 1.56, 0); float curl = .016 * sin(p.y * 46. + 3. * sin(p.x * 30.) + 4. * sin(p.z * 24.));
  float hair = ell(h, float3(.115, .125, .115)); hair = smin(hair, ell(h - float3(-.05, -.18, 0), float3(.10, .24, .14)), .08); hair = max(hair, -ell(p - float3(.135, 1.52, 0), float3(.09, .10, .07)));
  r = un(r, float2((hair + curl) * .7, 10));
  float2 fx = fox(rz(p - float3(.24, 1.16, .02), -.2)); fx.x *= .9; return un(r, fx);
}
// ── he sits ──
static float2 sitting(float3 p, bool kid) {
  float big = kid ? 1.16 : 1., along = 0;
  float d = ell(p - float3(-.52, .80, 0), float3(.88, .86, .90)); d = smin(d, cone(p, float3(-.42, 1.0, 0), float3(.36, 2.0, 0), .86, .74), .4); d = smin(d, ell(p - float3(.40, 2.05, 0), float3(.62, .56, .80)), .3);
  for (int s = -1; s < 2; s += 2) { float3 e = float3(p.x, p.y, p.z * s);
    d = smin(d, cone(e, float3(-.35, .62, .55), float3(.62, .62, .82), .48, .32), .25); d = smin(d, cone(e, float3(.62, .60, .84), float3(1.14, .26, .92), .29, .24), .12);
    d = smin(d, cone(e, float3(.52, 1.86, .36), float3(.92, 1.0, .36), .34, .22), .25); d = smin(d, cone(e, float3(.92, 1.0, .36), float3(1.0, .2, .36), .215, .23), .1); }
  float3 h = rz(p - float3(.62, 2.56, 0), kid ? .28 : -.30) / big;
  float hd = cone(h, float3(-.38, -.40, 0), float3(.20, .06, 0), .56, .46); hd = smin(hd, ell(h - float3(.42, .16, 0), float3(.46, .54, .43)), .25);
  hd = smin(hd, ell(h - float3(.48, .46, .13), float3(.27, .25, .2)), .2); hd = smin(hd, ell(h - float3(.48, .46, -.13), float3(.27, .25, .2)), .2);
  float tr = limb(h, float3(.68, .10, 0), float3(1.10, -.5, 0), float3(.86, -1.5, 0), float3(1.35, -2.1, .1), .31, .09, along); hd = smin(hd, tr, .16);
  for (int s = -1; s < 2; s += 2) hd = smin(hd, ear(float3(h.x, h.y, h.z * s) - float3(.22, .16, .36), kid ? -.85 : -.98, kid ? .90 : 1.20, .04), .07);
  d = smin(d, hd * big, .22);
  d = smin(d, limb(p, float3(-1.25, .82, 0), float3(-1.62, .55, .05), float3(-1.7, .12, .2), float3(-2.05, .07, .55), .09, .035, along), .1);
  return un(float2(d, 1), float2(ell(ry(p - float3(-2.13, .08, .62), .7), float3(.17, .05, .06)), 4));
}
static float2 seated(float3 p) {                                             // me beside him, seen from the back
  float2 r = float2(cone(p, float3(-.02, .16, 0), float3(.02, .52, 0), .19, .13), 6); r.x = smin(r.x, ell(p - float3(.02, .56, 0), float3(.12, .1, .18)), .08);
  for (int s = -1; s < 2; s += 2) { r = un(r, float2(cone(p, float3(.05, .12, .1 * s), float3(.38, .36, .1 * s), .09, .06), 5)); r = un(r, float2(cone(p, float3(.38, .36, .1 * s), float3(.5, .05, .1 * s), .06, .05), 5)); r = un(r, float2(cone(p, float3(.02, .54, .17 * s), float3(.25, .34, .19 * s), .06, .045), 6)); }
  r = un(r, float2(smin(ell(p - float3(.01, .66, 0), float3(.13, .065, .13)), cone(p, float3(-.1, .64, .05), float3(-.17, .40, .10), .045, .045), .05), 8));
  float curl = .014 * sin(p.y * 46. + 3. * sin(p.x * 30.) + 4. * sin(p.z * 24.)); float hair = smin(ell(p - float3(0, .84, 0), float3(.115, .125, .115)), ell(p - float3(-.05, .66, 0), float3(.10, .23, .14)), .08);
  return un(r, float2((hair + curl) * .7, 10));
}
static float snow(float2 q) { return .16 * noise(float3(q * .35, 3)) + .05 * noise(float3(q * 1.3, 7)) + .012 * noise(float3(q * 7., 1)); }
static float prints(float2 q, float step, float gap, float r) {              // a line of round footprints along x
  float i = floor(q.x / step); float d = 1e9; for (int k = -1; k < 2; k++) { float n = i + k; float2 c = float2((n + .5) * step, (fmod(abs(n), 2.) < 1. ? gap : -gap) + .06 * (hash(float3(n, 2, 5)) - .5)); d = min(d, length(q - c) / r); } return smoothstep(1.15, .75, d);
}
static float2 yard(float3 p) {                                               // Manzhouli: seen from behind; +x is away from us
  float g = p.y - snow(p.xz) + .11 * prints(p.xz - float2(0, .1 * sin(p.x * .5)), .95, .34, .24) * step(p.x, -2.1);
  for (int i = 0; i < 1; i++) g = min(g, p.y + 0.);
  float2 r = float2((p.y - snow(p.xz) + .11 * prints(p.xz - float2(0, .1 * sin(p.x * .5)), .95, .34, .24) * step(p.x, -2.1) + .05 * prints(p.xz - float2(0, 2.02), .42, .08, .11) * step(p.x, .1)) * .8, 20);
  if (p.x > 20.) { float3 q = p - float3(46, .3, 0); float n = clamp(round(q.z / 7.4), -3., 9.); float3 c = float3(q.x, q.y, q.z - n * 7.4); float kind = fmod(abs(n) * 5., 3.);
    r = un(r, float2(kind < 1. ? min(length(float2(length(c.xy - float2(0, 2.1)) - 1.15, 0)), 1e9) : box(c - float3(0, kind < 2. ? 2. : 1.6, 0), float3(1.3, kind < 2. ? 1.45 : .95, 3.4), .05), 50. + kind)); if (kind < 1.) r.x = r.y == 50. ? max(length(c.xy - float2(0, 2.1)) - 1.15, abs(c.z) - 3.35) : r.x;
    r = un(r, float2(box(q - float3(0, .55, 22), float3(1.1, .14, 48.), .02), 53)); float m = round(q.z / 13.); c = float3(q.x - 3., q.y, q.z - m * 13.); float po = max(length(c.xz) - .10, abs(c.y - 3.2) - 3.5);
    for (int k = 0; k < 3; k++) { float y = 6.45 - .52 * k, half1 = 1.05 - .0 * k; po = min(po, box(c - float3(-.1, y, 0), float3(.05, .05, half1), .01)); for (int e = 0; e < 4; e++) { float z = (e < 2 ? -1. : 1.) * (e % 2 ? half1 - .08 : .5); po = min(po, box(c - float3(-.1, y + .14, z), float3(.05, .10, .05), .02)); } float w = c.z / 6.5, sag = .75 * (1. - pow(1. - abs(w), 2.)); po = min(po, (length(float2(c.x + .1 - .2 * k, c.y - (y + .22) + sag)) - .022) * .85); }
    po = min(po, cone(c, float3(-.05, 4.6, .0), float3(-.05, 5.4, .72), .035, .035)); po = min(po, cone(c, float3(-.05, 4.6, .0), float3(-.05, 5.4, -.72), .035, .035)); r = un(r, float2(po, 53)); }
  r = un(r, sitting(p - float3(0, .04, 0), false));
  float3 q = ry(p - float3(.55, .06, -2.15), -.16) / .44; float2 c = sitting(q, true); c.x *= .44; r = un(r, c);
  float2 m = seated(ry(p - float3(.3, .1, 1.95), .12)); r = un(r, m); 
  float2 fx = fox(ry(p - float3(.30, .22, 2.34), .3)); fx.x *= .9; return un(r, fx);
}
// ── the last night of the month ──
static float2 cat(float3 p, float seed) {                                    // curled up
  float a = atan2(p.z, p.x); float d = ell(p - float3(0, .10, 0), float3(.235, .125, .20)); d = smin(d, ell(p - float3(.13, .13, .09), float3(.085, .07, .075)), .05);
  d = smin(d, limb(p, float3(-.2, .07, .05), float3(-.16, .06, .26), float3(.06, .06, .25), float3(.17, .06, .2), .035, .024, a), .03);
  for (int s = -1; s < 2; s += 2) d = min(d, cone(p, float3(.12 + .035 * s, .185, .08 - .03 * s), float3(.125 + .045 * s, .245, .08 - .035 * s), .026, .006));
  return float2(d - .006 * noise(p * 60.), 14.);
}
static float2 bedroom(float3 p) {
  float along = 0; float2 r = float2((p.y - snow(p.xz) * .5) * .8, 20);
  // she lies down, her trunk round all of them
  float3 e = p - float3(-.6, 0, -1.2); float d = ell(e - float3(-.35, .98, 0), float3(1.62, .98, .98)); d = smin(d, ell(e - float3(-1.3, .86, 0), float3(.85, .88, .9)), .4); d = smin(d, ell(e - float3(.75, 1.02, 0), float3(.82, .95, .8)), .4);
  d = smin(d, cone(e, float3(-1.1, .45, .75), float3(-.25, .28, 1.0), .42, .24), .25); d = smin(d, cone(e, float3(.72, .5, .62), float3(1.42, .24, .86), .34, .21), .2);
  float3 h = rz(ry(e - float3(1.42, 1.20, .12), .62), -.10); float hd = cone(h, float3(-.55, -.02, 0), float3(.25, .06, 0), .60, .46);
  hd = smin(hd, ell(h - float3(.42, .10, 0), float3(.46, .54, .43)), .25); hd = smin(hd, ell(h - float3(.48, .40, .13), float3(.27, .25, .2)), .2); hd = smin(hd, ell(h - float3(.48, .40, -.13), float3(.27, .25, .2)), .2);
  for (int s = -1; s < 2; s += 2) { float3 q = float3(h.x, h.y, h.z * s); hd = smin(hd, ear(q - float3(.18, .24, .36), -.62, 1.2, -.05), .07); hd = smin(hd, ell(q - float3(.70, .12, .30), float3(.12, .1, .1)), .08); }
  d = smin(d, hd, .25);
  float tr = limb(p, float3(1.36, 1.16, -.68), float3(2.55, .55, .35), float3(2.25, -.08, 1.62), float3(.72, .13, 1.50), .31, .09, along); d = smin(d, tr, .14);
  r = un(r, float2(d, tr < d + .02 ? 1.5 : 1.));
  for (int s = -1; s < 2; s += 2) { float3 q = float3(h.x, h.y, h.z * s); float k = length(q - float3(.735, .11, .372)) - .043; r = un(r, float2(k + .008, 1)); r = un(r, float2(limb(q, float3(.655, .13, .375), float3(.70, .06, .415), float3(.77, .06, .41), float3(.825, .11, .355), .011, .009, along), 3)); r = un(r, float2(limb(q, float3(.70, -.24, .21), float3(.95, -.46, .29), float3(1.22, -.56, .32), float3(1.5, -.42, .22), .078, .022, along), 2)); }
  float3 b = ry(p - float3(1.0, .05, .52), .12); r = un(r, float2(box(b, float3(.98, .035 + .012 * noise(b * 9.), .62), .03) * .8, 15));
  float3 c = p - float3(.56, .1, .50); float ring = length(float2(length(c.xz) - .34, (c.y - .05) * .9)) - .10; r = un(r, float2(min(ring, max(length(c.xz) - .33, abs(c.y - .01) - .03)) - .004 * noise(c * 40.), 16)); r = un(r, cat(ry(c - float3(0, .03, 0), .4), 1.));
  c = p - float3(1.42, .1, .56); float t = atan2(c.z, c.x); ring = length(float2(length(c.xz) - .35 - .035 * cos(t * 8.), (c.y - .05) * .9)) - .095; r = un(r, float2(min(ring, max(length(c.xz) - .33, abs(c.y - .01) - .03)) * .85, 17)); r = un(r, cat(ry(c - float3(0, .03, 0), 2.4), 2.));
  float3 w = ry(p - float3(-.42, .05, 1.30), .38); r = un(r, seated(w)); float2 fx = fox(ry(p - float3(-.10, .13, 1.62), .5)); fx.x *= .9; r = un(r, fx);
  c = ry(p - float3(1.0, .08, 1.02), .5); float on = ell(c - float3(0, .11, 0), float3(.185, .15, .165)); on = smin(on, ell(c - float3(.0, .24, 0), float3(.095, .12, .09)), .12); on = smin(on, limb(c, float3(-.16, .05, .05), float3(-.14, .04, .2), float3(.05, .04, .21), float3(.15, .04, .14), .035, .026, along), .03); r = un(r, float2(on - .005 * noise(c * 70.), 18));
  return r;
}
// ── things they carry ──
static float2 shelf(float3 p) {                                              // my bookshelf, on somebody's back
  float2 r = float2(1e9, 0); 
  for (int j = 0; j < 4; j++) r = un(r, float2(box(p - float3(0, .08 + j * .46, 0), float3(.96, .022, .21), .008), 30));
  for (int i = -1; i < 2; i++) for (int s = -1; s < 2; s += 2) r = un(r, float2(box(p - float3(i * .9, .80, .19 * s), float3(.03, .80, .022), .006), 30));
  for (int j = 0; j < 3; j++) { float3 q = p - float3(0, .10 + j * .46, 0); float cell = .058; float n = clamp(floor(q.x / cell), -14., 13.); for (int k = -1; k < 2; k++) { float m = clamp(n + k, -14., 13.); float a = hash(float3(m, j, 4)), t = .15 + .06 * a; if (hash(float3(m, j, 9)) < .10) continue; float3 b = q - float3((m + .5) * cell, t, .03 * (a - .5)); b = rz(b, (hash(float3(floor(m / 3.), j, 2)) > .8 ? .13 : 0.)); r = un(r, float2(box(b, float3(cell * .46, t, .125 + .03 * a), .006) * .9, 40. + fmod(m + 30. + j * 7., 28.))); } }
  float3 q = p - float3(.22, 1.60, 0); r = un(r, float2(box(q, float3(.30, .12, .19), .04), 31)); r = un(r, float2(box(q - float3(0, -.05, .19), float3(.2, .025, .02), .01), 32));   // the printer
  q = p - float3(.24, 1.72, 0); r = un(r, float2(smin(ell(q - float3(0, .13, 0), float3(.12, .14, .11)), ell(q - float3(.02, .31, 0), float3(.1, .095, .1)), .03), 33)); for (int s = -1; s < 2; s += 2) r = un(r, float2(min(length(q - float3(0, .39, .07 * s)) - .035, ell(q - float3(.12, .06, .08 * s), float3(.08, .045, .045))), 33)); r = un(r, float2(length(float2(length((q - float3(.01, .23, 0)).xz) - .08, q.y - .23)) - .025, 34));  // the bear in its blue scarf
  q = p - float3(-.52, 1.50, 0); r = un(r, float2(ell(q - float3(0, .15, 0), float3(.13, .15, .12)), 35)); r = un(r, float2(ell(q - float3(.03, .36, 0), float3(.11, .11, .1)), 35)); for (int s = -1; s < 2; s += 2) r = un(r, float2(ell(q - float3(-.02, .38, .13 * s), float3(.07, .09, .025)), 35)); float al; r = un(r, float2(limb(q, float3(.12, .34, 0), float3(.2, .3, 0), float3(.17, .2, 0), float3(.24, .17, 0), .035, .02, al), 35));   // the plush elephant
  return r;
}
static float2 pot(float3 p) {                                                // the red apple
  float a = atan2(p.z, p.x), l = length(p.xz); float d = ell(p - float3(0, .16, 0), float3(.215, .165, .215)) - .012 * cos(a * 5.) * smoothstep(0., .2, l); d = smin(d, -(-ell(p - float3(0, .34, 0), float3(.07, .05, .07))), .001);
  float2 r = float2(d * .85, 36); r = un(r, float2(abs(p.y - .215) < .006 && l < .222 ? .0005 : 1e9, 37)); 
  float al; r = un(r, float2(limb(p, float3(0, .33, 0), float3(.01, .42, 0), float3(.05, .44, 0), float3(.07, .50, 0), .02, .016, al), 38));
  float3 q = rz(p - float3(.10, .43, .03), .5); return un(r, float2(ell(q, float3(.085, .014, .045)), 39));
}
static float2 brooch(float3 p) {                                             // silver wire bent into one heartbeat
  const float2 W[9] = {float2(-.50, 0), float2(-.24, 0), float2(-.17, .07), float2(-.10, 0), float2(-.05, -.07), float2(.03, .40), float2(.11, -.20), float2(.17, 0), float2(.50, 0)};
  float d = 1e9; for (int i = 0; i < 8; i++) d = min(d, cone(p, float3(W[i], 0), float3(W[i + 1], 0), .017, .017));
  d = min(d, min(length(p - float3(-.5, 0, 0)) - .036, length(p - float3(.5, 0, 0)) - .036)); return float2(d, 60);
}
static float2 map(float3 p, constant U &u) {
  if (u.scene == 6) return brooch(p);
  if (u.scene == 0) return elephant(p, u.phase, u.kid);
  if (u.scene == 1) return person(p, u.phase);
  if (u.scene == 2) return yard(p);
  if (u.scene == 3) return bedroom(p);
  if (u.scene == 4) return shelf(p);
  return pot(p);
}
static bool skin(float m) { return m > .5 && m < 1.9; }
static float fine(float3 p, float m) {                                       // wrinkles
  if (!skin(m)) return m == 20 ? -.004 * noise(p * 26.) : 0.;
  float3 q = p + .09 * float3(noise(p * 5.), noise(p * 5. + 7.), noise(p * 5. + 13.));
  float a = noise(q * float3(9, 21, 9)), b = noise(q * float3(22, 9, 22) + 5.), e = noise(q * float3(40, 46, 40));
  float s = -.0052 * exp(-60. * (a - .5) * (a - .5)) - .0042 * exp(-60. * (b - .5) * (b - .5)) - .0022 * exp(-40. * (e - .5) * (e - .5)) + .012 * noise(p * 4.);
  if (m > 1.4) s -= .0075 * pow(.5 + .5 * cos(6.283 * (p.y * 10. + p.x * 3. + .5 * noise(p * 6.))), 3.);
  return -s;
}
static float3 paint(float3 p, float m, constant U &u) {
  if (skin(m)) { float f = fbm(p * 2.2), g = noise(p * 18.); float3 c = mix(float3(.20, .19, .185), float3(.36, .335, .31), f * 1.25); c *= .82 + .3 * g; float top = u.scene == 2 ? smoothstep(2.2, 3.2, p.y) : u.scene == 3 ? smoothstep(1.3, 2., p.y) : smoothstep(2.4, 3.3, p.y); c = mix(c, float3(.55, .53, .50), .35 * top * f * 2.); return m > 1.1 && m < 1.4 ? c * float3(.89, .84, .82) : c; }
  switch (int(m)) {
    case 2: return mix(float3(.62, .55, .42), float3(.82, .78, .68), noise(p * 9.)); case 3: return float3(.012); case 4: return float3(.05, .045, .045);
    case 5: return float3(.035); case 6: return float3(.30, .19, .115); case 7: return float3(.16, .10, .06); case 8: return float3(.12, .27, .12) * (.8 + .5 * noise(p * 60.)); case 9: return float3(.78, .55, .43); case 10: return float3(.035, .025, .022);
    case 12: return float3(.80, .30, .07); case 13: return float3(.9, .86, .8);
    case 14: { float s = sin(p.x * 88. + 9. * noise(p * 13.) + 14. * p.y) * .5 + .5; return mix(float3(.045, .034, .026), float3(.21, .155, .10), smoothstep(.2, .95, s) * (.45 + .8 * noise(p * 22.))) * (.6 + .8 * noise(p * 120.)); }
    case 15: { float2 g = fract(p.xz * 4.6) - .5, id = floor(p.xz * 4.6); float a = atan2(g.y, g.x), l = length(g); float3 f = hash(float3(id, 1)) > .6 ? float3(.72, .07, .10) : hash(float3(id, 2)) > .5 ? float3(.85, .42, .05) : float3(.75, .20, .32); float3 c = float3(.72, .67, .55); c = mix(c, float3(.18, .33, .14), step(.27, l) * step(l, .36) * step(.75, sin(a * 3. + id.x))); c = mix(c, f, step(l, .19 + .06 * cos(a * 5.))); return mix(c, float3(.9, .7, .15), step(l, .055)); }
    case 16: return float3(.10, .10, .115) * (.8 + .5 * noise(p * 50.)); case 17: return float3(.045, .13, .42) * (.8 + .4 * noise(p * 50.)); case 18: return float3(.80, .78, .74);
    case 20: return float3(.80, .83, .88);
    case 30: return mix(float3(.52, .33, .17), float3(.70, .48, .27), noise(p * float3(3, 40, 40))); case 31: return float3(.78); case 32: return float3(.05); case 33: return float3(.85, .84, .82); case 34: return float3(.08, .40, .62); case 35: return float3(.40, .32, .27);
    case 36: return mix(float3(.62, .035, .03), float3(.78, .10, .06), noise(p * 8.)); case 37: return float3(.25, .01, .01); case 38: return float3(.17, .09, .04); case 39: return float3(.13, .30, .07); }
  if (m >= 50 && u.scene == 2) return m == 50 ? float3(.05, .055, .06) : m == 51 ? float3(.20, .075, .05) : m == 52 ? float3(.07, .11, .10) : float3(.05);
  if (m == 60) return float3(.78, .80, .84);
  if (m >= 40) { const float3 B[14] = {float3(.80,.28,.04), float3(.80,.28,.04), float3(.75,.72,.64), float3(.04), float3(.05,.05,.06), float3(.62,.05,.05), float3(.72,.70,.62), float3(.06,.30,.26), float3(.80,.62,.12), float3(.55,.52,.46), float3(.12,.16,.34), float3(.42,.08,.10), float3(.78,.76,.72), float3(.80,.28,.04)}; return B[int(m - 40) % 14]; }
  return float3(.5);
}
static float3 nrm(float3 p, float m, constant U &u, float e) { float2 k = float2(1, -1); auto f = [&](float3 q) { return map(q, u).x + fine(q, m); };
  return normalize(k.xyy * f(p + k.xyy * e) + k.yyx * f(p + k.yyx * e) + k.yxy * f(p + k.yxy * e) + k.xxx * f(p + k.xxx * e)); }
static float shade(float3 o, float3 d, constant U &u, float far) { float r = 1, t = .03; for (int i = 0; i < 40 && t < far; i++) { float h = map(o + d * t, u).x; if (h < .0008) return 0; r = min(r, 9. * h / t); t += clamp(h, .015, .3); } return r * r * (3. - 2. * r); }
static float occl(float3 p, float3 n, constant U &u) { float o = 0, k = 1; for (int i = 1; i < 6; i++) { float h = .045 * i * i * .55; o += (h - map(p + n * h, u).x) * k; k *= .72; } return clamp(1. - 1.15 * o, 0., 1.); }

static float4 look(float2 px, constant U &u) {
  float2 s = float2((px.x - .5 * u.w) / u.h, (.5 * u.h - px.y) / u.h); if (u.scene == 2 || u.scene == 3) s += float2(u.cx, u.cy); float3 ro, rd; bool scene = u.scene == 2 || u.scene == 3;
  if (u.scene == 2) { ro = float3(-9.6, 1.55, .35); float3 f = normalize(float3(0, 1.62, .05) - ro), r = normalize(cross(f, float3(0, 1, 0))), up = cross(r, f); rd = normalize(f * 1.55 * u.span + r * s.x + up * s.y); }
  else if (u.scene == 3) { ro = float3(1.9, 1.75, 6.3); float3 f = normalize(float3(.42, .92, 0) - ro), r = normalize(cross(f, float3(0, 1, 0))), up = cross(r, f); rd = normalize(f * 1.95 * u.span + r * s.x + up * s.y); }
  else { float ya = u.scene == 4 ? .28 : .34; float pi = .07; float3 f = -float3(sin(ya) * cos(pi), sin(pi), cos(ya) * cos(pi)), r = normalize(cross(f, float3(0, 1, 0))), up = cross(r, f); ro = float3(u.cx, u.cy, 0) + r * s.x * u.span + up * s.y * u.span - f * 9.; rd = f; }
  float t = scene ? .5 : 4., far = u.scene == 2 ? 120. : u.scene == 3 ? 40. : 15.; float2 h = 0; bool hit = false;
  for (int i = 0; i < (scene ? 260 : 150); i++) { h = map(ro + rd * t, u); if (h.x < .0007 * (scene ? max(1., t * .5) : 1.)) { hit = true; break; } t += h.x * .82; if (t > far) break; }
  float3 key = normalize(float3(-.55, .78, .32)); float3 kc = float3(1.55, 1.5, 1.42), sky = float3(.50, .54, .62), rimd = normalize(float3(.2, .5, -.85));
  if (u.scene == 2) { key = normalize(float3(.80, .24, -.58)); kc = float3(1.35, 1.02, .74); sky = float3(.50, .55, .64); rimd = normalize(float3(1, .35, .1)); }
  if (u.scene == 3) { key = normalize(float3(-.75, .42, .45)); kc = float3(1.75, 1.18, .72); sky = float3(.42, .48, .62); }
  float3 hor = u.scene == 2 ? mix(float3(.72, .70, .69), float3(.98, .80, .62), exp(-9. * pow(rd.z + .45, 2.)) ) : float3(.80, .74, .70);
  float3 air = mix(hor, u.scene == 2 ? float3(.46, .51, .59) : float3(.52, .60, .72), smoothstep(0., .42, rd.y));
  if (!hit) return scene ? float4(air, 1) : float4(0);
  float3 p = ro + rd * t; float m = h.y; float3 n = nrm(p, m, u, scene ? .0015 + .0006 * t : .0022); float3 a = paint(p, m, u);
  float ao = occl(p, n, u), sh = shade(p + n * .006, key, u, scene ? 9. : 4.); float ks = max(dot(n, key), 0.);
  float3 c = a * (kc * ks * sh + sky * ao * (.55 + .45 * n.y) + .16 * ao * max(dot(n, -key), 0.) * float3(1, .95, .9));
  float fr = pow(1. - max(dot(n, -rd), 0.), 3.); c += (skin(m) ? .20 : m == 10 ? .10 : .07) * fr * max(dot(n, rimd), 0.) * ao * kc * (scene ? 1.2 : 1.5);
  float3 hv = normalize(key - rd); float sp = pow(max(dot(n, hv), 0.), m >= 60 ? 40. : m == 36 ? 90. : m == 3 ? 60. : 24.); c += sp * sh * (m >= 60 ? 1.1 : m == 36 ? .55 : m == 3 ? .8 : m == 2 ? .25 : skin(m) ? .05 : .02);
  if (m == 36) c += .10 * smoothstep(.55, .9, n.y) * sky;
  if (scene) { float f = 1. - exp(-pow(t / (u.scene == 2 ? 62. : 24.), 1.7)); c = mix(c, hor, f); }
  return float4(c, 1);
}
kernel void draw(texture2d<float, access::write> out [[texture(0)]], constant U &u [[buffer(0)]], constant int &row0 [[buffer(1)]], uint2 g [[thread_position_in_grid]]) {
  uint2 q = uint2(g.x, g.y + row0); if (int(q.y) >= u.h || int(q.x) >= u.w) return; float4 s = 0;
  for (int i = 0; i < 9; i++) s += look(float2(q) + float2((i % 3 + .5) / 3., (i / 3 + .5) / 3.), u);
  s /= 9.; float3 c = s.a > 0 ? s.rgb / s.a : 0; c = c * (2.51 * c + .03) / (c * (2.43 * c + .59) + .14); c = pow(clamp(c, 0., 1.), 1. / 2.2);
  out.write(float4(c, s.a), q);
}
