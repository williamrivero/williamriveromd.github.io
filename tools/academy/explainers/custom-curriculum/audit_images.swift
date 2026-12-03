import Foundation
import Vision
import ImageIO
let mode = CommandLine.arguments[1]
for path in CommandLine.arguments.dropFirst(2) {
 let url=URL(fileURLWithPath:path)
 let handler=VNImageRequestHandler(url:url,options:[:])
 if mode == "qr" {
  let request=VNDetectBarcodesRequest();request.symbologies=[.qr];try handler.perform([request])
  for r in request.results ?? [] {if let s=r.payloadStringValue {print(s)}}
 } else {
  let request=VNRecognizeTextRequest();request.recognitionLevel = .accurate;request.usesLanguageCorrection=false;try handler.perform([request])
  print("FILE "+path)
  for r in request.results ?? [] {if let s=r.topCandidates(1).first?.string {print(s)}}
 }
}
