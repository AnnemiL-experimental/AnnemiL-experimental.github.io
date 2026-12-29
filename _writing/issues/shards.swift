// Cuts three square pieces out of every photo and lays them on one sheet for the home page.
// shards OUT.jpg CELL < list of photo paths   →   prints x y size (in % of the photo's width and height) for each piece
import Foundation
import ImageIO
import CoreGraphics
let out = CommandLine.arguments[1], cell = Int(CommandLine.arguments[2])!
var paths: [String] = []; while let l = readLine() { paths.append(l) }
let N = paths.count * 3, cols = Int(Double(N).squareRoot().rounded(.up)), rows = (N + cols - 1) / cols
let rgb = CGColorSpace(name: CGColorSpace.sRGB)!, info = CGImageAlphaInfo.premultipliedLast.rawValue
let sheet = CGContext(data: nil, width: cols * cell, height: rows * cell, bitsPerComponent: 8, bytesPerRow: 0, space: rgb, bitmapInfo: info)!
var lines = [String](repeating: "", count: paths.count); let lock = NSLock()
struct Piece { var x = 0, y = 0, score = 0.0, r = 0.0, g = 0.0, b = 0.0 }

func work(_ i: Int) {
  let opts: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: 520, kCGImageSourceCreateThumbnailWithTransform: true]
  guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: paths[i]) as CFURL, nil), let im = CGImageSourceCreateThumbnailAtIndex(src, 0, opts as CFDictionary) else { fatalError(paths[i]) }
  let w = im.width, h = im.height, s = max(24, Int(Double(min(w, h)) * 0.4))
  let c = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: rgb, bitmapInfo: info)!
  c.draw(im, in: CGRect(x: 0, y: 0, width: w, height: h))
  let px = c.data!.assumingMemoryBound(to: UInt8.self)
  var all: [Piece] = []
  for gy in 0..<5 { for gx in 0..<5 {
    var p = Piece(); p.x = (w - s) * gx / 4; p.y = (h - s) * gy / 4
    var q = 0.0, n = 0.0
    for v in stride(from: p.y, to: p.y + s, by: 4) { for u in stride(from: p.x, to: p.x + s, by: 4) {
      let k = (v * w + u) * 4; let r = Double(px[k]), g = Double(px[k + 1]), b = Double(px[k + 2]); let l = (r + g + b) / 3
      p.r += r; p.g += g; p.b += b; q += l * l; n += 1
    } }
    p.r /= n; p.g /= n; p.b /= n
    let l = (p.r + p.g + p.b) / 3, spread = max(p.r, p.g, p.b) - min(p.r, p.g, p.b)
    p.score = spread * 1.2 + max(0, q / n - l * l).squareRoot(); all.append(p)
  } }
  let one = all.max { $0.score < $1.score }!
  var kept = [one]
  func far(_ p: Piece) -> Double {   // unlike the pieces already cut, and not overlapping them
    var least = Double.infinity
    for o in kept { let apart = abs(p.x - o.x) >= s || abs(p.y - o.y) >= s; least = min(least, abs(p.r - o.r) + abs(p.g - o.g) + abs(p.b - o.b) + (apart ? 60 : 0)) }
    return least + p.score * 0.5
  }
  while kept.count < 3 { kept.append(all.max { far($0) < far($1) }!) }
  lock.lock(); defer { lock.unlock() }
  var said: [Int] = []
  for (j, p) in kept.enumerated() {
    let k = i * 3 + j, part = im.cropping(to: CGRect(x: p.x, y: p.y, width: s, height: s))!
    sheet.interpolationQuality = .high
    sheet.draw(part, in: CGRect(x: (k % cols) * cell, y: (rows - 1 - k / cols) * cell, width: cell, height: cell))
    said += [p.x * 1000 / w, p.y * 1000 / h, s * 1000 / w, s * 1000 / h]
  }
  lines[i] = said.map(String.init).joined(separator: " ")
}
DispatchQueue.concurrentPerform(iterations: paths.count) { i in autoreleasepool { work(i) } }
let d = CGImageDestinationCreateWithURL(URL(fileURLWithPath: out) as CFURL, "public.jpeg" as CFString, 1, nil)!
CGImageDestinationAddImage(d, sheet.makeImage()!, [kCGImageDestinationLossyCompressionQuality: 0.62] as CFDictionary); CGImageDestinationFinalize(d)
print(lines.joined(separator: "\n"))
