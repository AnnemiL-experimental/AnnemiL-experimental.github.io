// herd shader.metal jobs.json — draws each job {out,w,h,scene,kid,phase,cx,cy,span,frames,cols} to a jpeg.
// frames 0: one opaque picture. Otherwise a sheet of the walk, colours in the upper half and the outline in the lower.
import Metal; import Foundation; import CoreGraphics; import ImageIO; import UniformTypeIdentifiers
struct U { var w, h, scene, kid: Int32; var phase, cx, cy, span: Float }
struct Job: Decodable { let out: String; let w, h, scene, kid: Int32; let phase, cx, cy, span: Float; let frames, cols: Int }
let dev = MTLCreateSystemDefaultDevice()!, q = dev.makeCommandQueue()!
let lib = try! dev.makeLibrary(source: String(contentsOfFile: CommandLine.arguments[1], encoding: .utf8), options: nil)
let pipe = try! dev.makeComputePipelineState(function: lib.makeFunction(name: "draw")!)
func frame(_ j: Job, _ phase: Float) -> [UInt8] {
  let w = Int(j.w), h = Int(j.h); let d = MTLTextureDescriptor.texture2DDescriptor(pixelFormat: .rgba8Unorm, width: w, height: h, mipmapped: false); d.usage = [.shaderWrite, .shaderRead]; d.storageMode = .shared
  let tex = dev.makeTexture(descriptor: d)!; var u = U(w: j.w, h: j.h, scene: j.scene, kid: j.kid, phase: phase, cx: j.cx, cy: j.cy, span: j.span)
  let band = 24; var y: Int32 = 0
  while Int(y) < h { let c = q.makeCommandBuffer()!, e = c.makeComputeCommandEncoder()!; e.setComputePipelineState(pipe); e.setTexture(tex, index: 0); e.setBytes(&u, length: MemoryLayout<U>.stride, index: 0); e.setBytes(&y, length: 4, index: 1)
    e.dispatchThreads(MTLSize(width: w, height: min(band, h - Int(y)), depth: 1), threadsPerThreadgroup: MTLSize(width: 8, height: 8, depth: 1)); e.endEncoding(); c.commit(); c.waitUntilCompleted(); if let er = c.error { fatalError("\(er)") }; y += Int32(band) }
  var px = [UInt8](repeating: 0, count: w * h * 4); tex.getBytes(&px, bytesPerRow: w * 4, from: MTLRegionMake2D(0, 0, w, h), mipmapLevel: 0); return px
}
for j in try! JSONDecoder().decode([Job].self, from: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[2]))) {
  let w = Int(j.w), h = Int(j.h), n = max(j.frames, 1), cols = max(j.cols, 1), rows = (n + cols - 1) / cols, W = w * cols, H = h * rows * (j.frames > 0 ? 2 : 1); var all = [UInt8](repeating: 255, count: W * H * 4)
  for f in 0..<n { let px = frame(j, j.phase + Float(f) / Float(n)), ox = f % cols * w, oy = f / cols * h
    for y in 0..<h { for x in 0..<w { let s = (y * w + x) * 4, a = Int(px[s + 3]), t = ((oy + y) * W + ox + x) * 4; for k in 0..<3 { all[t + k] = UInt8((Int(px[s + k]) * a + 96 * (255 - a)) / 255) }
      if j.frames > 0 { let m = ((h * rows + oy + y) * W + ox + x) * 4; for k in 0..<3 { all[m + k] = px[s + 3] } } } } }
  let im = CGImage(width: W, height: H, bitsPerComponent: 8, bitsPerPixel: 32, bytesPerRow: W * 4, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGBitmapInfo(rawValue: CGImageAlphaInfo.noneSkipLast.rawValue), provider: CGDataProvider(data: Data(all) as CFData)!, decode: nil, shouldInterpolate: false, intent: .defaultIntent)!
  let o = CGImageDestinationCreateWithURL(URL(fileURLWithPath: j.out) as CFURL, (j.out.hasSuffix(".png") ? UTType.png : UTType.jpeg).identifier as CFString, 1, nil)!; CGImageDestinationAddImage(o, im, [kCGImageDestinationLossyCompressionQuality: j.frames > 0 ? 0.66 : 0.8] as CFDictionary); CGImageDestinationFinalize(o)
}
