import Foundation
import Vision
import AppKit

func dumpAll(path: String) {
    guard let img = NSImage(contentsOfFile: path),
          let cgImg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { 
        print("Failed to open \(path)")
        return 
    }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    let handler = VNImageRequestHandler(cgImage: cgImg, options: [:])
    try? handler.perform([req])
    guard let results = req.results else { return }
    print("=== ALL TEXT: \(path) (height: \(cgImg.height), width: \(cgImg.width)) ===")
    struct TextLine {
        let yTop: Double
        let yBot: Double
        let xLeft: Double
        let xRight: Double
        let text: String
    }
    var lines: [TextLine] = []
    for obs in results {
        let text = obs.topCandidates(1).first?.string ?? ""
        let box = obs.boundingBox
        let yTop = (1.0 - box.origin.y - box.size.height) * Double(cgImg.height)
        let yBot = (1.0 - box.origin.y) * Double(cgImg.height)
        let xLeft = box.origin.x * Double(cgImg.width)
        let xRight = (box.origin.x + box.size.width) * Double(cgImg.width)
        lines.append(TextLine(yTop: yTop, yBot: yBot, xLeft: xLeft, xRight: xRight, text: text))
    }
    lines.sort { a, b in a.yTop < b.yTop }
    for l in lines {
        if !l.text.isEmpty {
            print(String(format: "y:[%.0f-%.0f] x:[%.0f-%.0f]: %@", l.yTop, l.yBot, l.xLeft, l.xRight, l.text))
        }
    }
}

let args = CommandLine.arguments
if args.count > 1 {
    for i in 1..<args.count {
        dumpAll(path: args[i])
    }
} else {
    dumpAll(path: "subjects/sa-2/papers/2024_p1.jpg")
    dumpAll(path: "subjects/sa-2/papers/2024_p2.jpg")
    dumpAll(path: "subjects/sa-2/papers/2023_p1.jpg")
    dumpAll(path: "subjects/sa-2/papers/2023_p2.jpg")
}
