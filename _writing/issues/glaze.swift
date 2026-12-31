// Cuts a flat drawing into stained glass. Every colour in the drawing is one kind of glass; the lead runs along the outlines.
// swiftc -O glaze.swift -o glaze; ./glaze flat.png kinds.json out.png lead seed
import Foundation
import CoreGraphics
import ImageIO

struct Kind: Decodable { let key: String; let to: [String]; let size: Double; let long: Double; let turn: Double; let loose: Double }
func rgb(_ s: String) -> (Double, Double, Double) { let v = Int(s.dropFirst(), radix: 16)!; return (Double(v >> 16), Double(v >> 8 & 255), Double(v & 255)) }
let a = CommandLine.arguments
let kinds = try JSONDecoder().decode([Kind].self, from: Data(contentsOf: URL(fileURLWithPath: a[2])))
let lead = Double(a[4])!; var state = UInt64(a[5])! &* 2654435761 &+ 99991
func rnd() -> Double { state ^= state << 13; state ^= state >> 7; state ^= state << 17; return Double(state % 1_000_003) / 1_000_003 }
let img = CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(URL(fileURLWithPath: a[1]) as CFURL, nil)!, 0, nil)!
let W = img.width, H = img.height
var px = [UInt8](repeating: 0, count: W * H * 4)
let cs = CGColorSpace(name: CGColorSpace.sRGB)!
px.withUnsafeMutableBytes { b in CGContext(data: b.baseAddress, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!.draw(img, in: CGRect(x: 0, y: 0, width: W, height: H)) }
let keys = kinds.map { rgb($0.key) }
// which glass each point is; soft edges of the drawing take the nearest sure neighbour
var reg = [Int32](repeating: -1, count: W * H); var edge = [Int]()
for i in 0..<W * H {
    let r = Double(px[i * 4]), g = Double(px[i * 4 + 1]), b = Double(px[i * 4 + 2]); var best = 1e9, k = -1
    for (j, c) in keys.enumerated() { let d = abs(c.0 - r) + abs(c.1 - g) + abs(c.2 - b); if d < best { best = d; k = j } }
    if best < 14 { reg[i] = Int32(k) } else { edge.append(i) }
}
while !edge.isEmpty {
    var next = [Int](), set = [(Int, Int32)]()
    for i in edge { let x = i % W; var k: Int32 = -1
        if x > 0, reg[i - 1] >= 0 { k = reg[i - 1] } else if x < W - 1, reg[i + 1] >= 0 { k = reg[i + 1] } else if i >= W, reg[i - W] >= 0 { k = reg[i - W] } else if i < W * (H - 1), reg[i + W] >= 0 { k = reg[i + W] }
        if k >= 0 { set.append((i, k)) } else { next.append(i) } }
    if set.isEmpty { print("no glass matches"); exit(1) }
    for (i, k) in set { reg[i] = k }; edge = next
}
struct Seed { var x, y, c, s, r, g, b, v: Double }
var grids = [[[Seed]]](), dims = [(Int, Int, Double)]()
for (j, k) in kinds.enumerated() {
    let n = Int(Double(W) / k.size) + 2, m = Int(Double(H) / k.size) + 2; var g = [[Seed]](repeating: [], count: n * m)
    for y in 0..<m { for x in 0..<n {
        let sx = (Double(x) + rnd()) * k.size, sy = (Double(y) + rnd()) * k.size, ix = Int(sx), iy = Int(sy)
        let t = (k.turn + (rnd() - 0.5) * 2 * k.loose) * .pi / 180, c = rgb(k.to[Int(rnd() * Double(k.to.count)) % k.to.count]), v = 0.86 + rnd() * 0.28
        if ix < W, iy < H, reg[iy * W + ix] == Int32(j) { g[y * n + x].append(Seed(x: sx, y: sy, c: cos(t), s: sin(t), r: c.0 * v, g: c.1 * v, b: c.2 * v, v: rnd())) } } }
    grids.append(g); dims.append((n, m, k.size))
}
var cell = [Int32](repeating: 0, count: W * H), col = [SIMD3<Float>](repeating: .zero, count: W * H)
cell.withUnsafeMutableBufferPointer { cp in col.withUnsafeMutableBufferPointer { lp in
    let cq = UncheckedSendable(cp), lq = UncheckedSendable(lp)
    DispatchQueue.concurrentPerform(iterations: H) { y in
        for x in 0..<W {
            let i = y * W + x, j = Int(reg[i]), k = kinds[j], (n, m, s) = dims[j], R = Int(k.long.rounded(.up)) + 1, gx = Int(Double(x) / s), gy = Int(Double(y) / s)
            var best = 1e18, id = Int32(-1 - j), pick: Seed? = nil, bu = 0.0
            for yy in max(0, gy - R)...min(m - 1, gy + R) { for xx in max(0, gx - R)...min(n - 1, gx + R) {
                for q in grids[j][yy * n + xx] {
                    let dx = Double(x) - q.x, dy = Double(y) - q.y, u = (dx * q.c + dy * q.s) / k.long, v = -dx * q.s + dy * q.c, d = u * u + v * v
                    if d < best { best = d; id = Int32((yy * n + xx) * kinds.count + j); pick = q; bu = v } } } }
            cq.v[i] = id
            var c = keys[j]; var f = 1.0
            if let q = pick { c = (q.r, q.g, q.b); let streak = sin(bu * (0.55 + q.v * 0.5) / 2 + q.v * 40) * 0.035; f = 1.13 - min(0.3, sqrt(best) / s * 0.3) + streak }
            lq.v[i] = SIMD3(Float(c.0 * f), Float(c.1 * f), Float(c.2 * f))
        }
    } } }
struct UncheckedSendable<T>: @unchecked Sendable { let v: T; init(_ v: T) { self.v = v } }
var out = [UInt8](repeating: 255, count: W * H * 4)
let ring = (0..<16).map { (cos(Double($0) * .pi / 8), sin(Double($0) * .pi / 8)) }
for y in 0..<H { for x in 0..<W {
    let i = y * W + x; var hit = 0.0
    for (c, s) in ring { for r in [lead * 0.55, lead] {
        let xx = min(W - 1, max(0, x + Int((c * r).rounded()))), yy = min(H - 1, max(0, y + Int((s * r).rounded()))), o = yy * W + xx
        if cell[o] != cell[i] { hit += reg[o] != reg[i] ? 1.0 : 0.62 } } }
    let k = Float(min(1, hit / 9)), c = col[i] * (1 - k) + SIMD3<Float>(9, 10, 18) * k
    for z in 0..<3 { out[i * 4 + z] = UInt8(max(0, min(255, c[z]))) }
} }
let res = out.withUnsafeMutableBytes { b in CGContext(data: b.baseAddress, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!.makeImage()! }
let d = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[3]) as CFURL, "public.png" as CFString, 1, nil)!; CGImageDestinationAddImage(d, res, nil); CGImageDestinationFinalize(d)
