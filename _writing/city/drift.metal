// what is adrift at night: kid 0 my bed, with me on it looking up and the fox keeping watch at the foot; kid 1 the whale; kid 2 a fish, crying the sea
static float2 bed(float3 p, float ph) {
  float2 r = float2(box(p - float3(.02, .16, 0), float3(1.02, .13, .50), .07), 100);
  r = un(r, float2(box(p - float3(.02, .015, 0), float3(1.06, .035, .53), .015), 101));
  float3 h = p - float3(-1.08, .30, 0); r = un(r, float2(max(box(h, float3(.035, .46, .53), .02), length((p.yz - float2(-.02, 0)) * float2(1, 1.)) - .82), 101));
  r = un(r, float2(box(p - float3(1.10, .17, 0), float3(.03, .24, .53), .02), 101));
  for (int i = 0; i < 4; i++) { float sx = i & 1 ? 1. : -1., sz = i & 2 ? 1. : -1.; r = un(r, float2(cone(p, float3(1.08 * sx, .02, .47 * sz), float3(1.08 * sx, -.40, .47 * sz), .038, .026), 101)); }
  r = un(r, float2(ell(p - float3(-.78, .335, .0), float3(.22, .085, .36)), 102));
  Pose li = {float3(-.05, .13, 0), float3(-.50, .15, 0), float3(.36, .16, .11), float3(.74, .10, .13), float3(.36, .17, -.11), float3(.76, .10, -.12), float3(-.34, .13, .27), float3(-.06, .16, .22), float3(-.34, .13, -.27), float3(-.06, .16, -.22), float3(-.74, .19, 0), 1.35};
  float3 q = p - float3(.02, .27, 0); float2 me = figure(q, li, 0); if (int(me.y) == 1 || p.x > -.36) me.x = max(me.x, abs(p.z) - .30); r = un(r, me);
  // the quilt, drawn up to the waist, one corner over the side
  float fold = .014 * sin(p.x * 13. + 2. * sin(p.z * 5.)) + .010 * sin(p.z * 17. + p.x * 4.), legs = smin(ell(p - float3(-.20, .42, 0), float3(.52, .20, .36)), min(cone(p, float3(.0, .42, .09), float3(.98, .36, .12), .16, .085), cone(p, float3(.0, .42, -.09), float3(.98, .36, -.12), .16, .085)), .10);
  float3 k = p - float3(.29, .20, .02); float side = .07 * sin(p.x * 7.); float qu = box(k - float3(0, -side * .4, 0), float3(.72, .145 + side * .4, .56 + fold), .05); qu = smin(qu, max(legs + fold, -.43 - p.x + .02 * sin(p.z * 9.)), .13);
  r = un(r, float2(qu * .7, 103));
  r = un(r, fox(p - float3(.92, .53 + .004 * sin(ph * 6.2832), .0)));
  return r;
}
static float3 swim(float3 p, float ph) { float b = smoothstep(.5, -2.1, p.x); p.y -= .20 * b * sin(6.2832 * ph + p.x * 1.15) + .02 * sin(6.2832 * ph); return p; }
static float2 whale(float3 o, float ph) {
  float3 p = swim(o, ph); float z = abs(p.z); float3 a = float3(p.xy, z);
  float d = ell(p - float3(.62, .0, 0), float3(1.18, .47, .46)); d = smin(d, ell(p - float3(1.28, -.06, 0), float3(.82, .36, .36)), .22); d = smin(d, cone(p, float3(-.1, .02, 0), float3(-1.75, .06, 0), .40, .085), .24);
  float gape = abs(p.y + .10 - .10 * sin((p.x - .9) * 1.6)) - .008; if (p.x > 1.02) d = max(d, -max(gape, .30 - z + (2.05 - p.x) * -.02) + .0);
  float m = 104;
  d = smin(d, cone(p, float3(-.62, .30, 0), float3(-.86, .47, 0), .09, .02), .10);
  // long arms, and a tail lying flat
  float fl = sin(6.2832 * ph + .8) * .10; float3 f0 = float3(.85, -.20, .36), f1 = float3(.35, -.46 + fl, .86), f2 = float3(-.10, -.52 + 1.5 * fl, 1.02); float w = min(cone(a * float3(1, 1.7, 1), f0 * float3(1, 1.7, 1), f1 * float3(1, 1.7, 1), .16, .13), cone(a * float3(1, 1.7, 1), f1 * float3(1, 1.7, 1), f2 * float3(1, 1.7, 1), .13, .03)) * .6; d = smin(d, w, .06);
  float3 t = a - float3(-1.72, .06, 0); float3 g0 = float3(0), g1 = float3(-.30, .02, .44), g2 = float3(-.52, .05, .74); float k = min(cone(t * float3(1, 2.2, 1), g0, g1 * float3(1, 2.2, 1), .15, .12), cone(t * float3(1, 2.2, 1), g1 * float3(1, 2.2, 1), g2 * float3(1, 2.2, 1), .12, .02)) * .45; d = smin(d, k, .06);
  float2 r = float2(d, m); r = un(r, float2(length(a - float3(1.13, -.02, .405)) - .030, 107));
  return r;
}
static float2 fish(float3 o, float ph) {
  float3 p = o; float b = smoothstep(.25, -.6, p.x); p.z -= .13 * b * sin(6.2832 * ph + p.x * 3.);
  float2 r = float2(ell(p - float3(.05, 0, 0), float3(.40, .27, .19)), 105);
  float t = max(length((p - float3(-.52, 0, 0)) * float3(1, .8, 5.)) - .22, -(length(p.xy - float2(-.78, 0)) - .17)); r = un(r, float2(t * .3, 106));
  r = un(r, float2(max(length((p - float3(-.02, .22, 0)) * float3(1, 1, 7)) - .17, -p.x - .16) * .2, 106));
  r = un(r, float2(length((p - float3(.02, -.09, .19)) * float3(1, 1.6, 2.6)) - .10, 106)); r.x *= .8;
  float3 e = p - float3(.27, .06, .135); r = un(r, float2(length(e) - .085, 108)); r = un(r, float2(length(e - float3(.028, -.012, .052)) - .048, 107)); r = un(r, float2(length(e - float3(.040, .012, .092)) - .014, 108));
  r = un(r, float2(cone(p, float3(.41, -.105, .07), float3(.36, -.125, .125), .012, .010), 107));
  for (int i = 0; i < 3; i++) { float k = fract(ph + i / 3.); float3 q = o - float3(.27 - .50 * k * k, -.03 + .52 * k * k - .05 * sin(k * 9.), .22); r = un(r, float2(length(q) - .052 * smoothstep(0., .15, k) * (1. - .55 * k), 109)); }
  return r;
}
