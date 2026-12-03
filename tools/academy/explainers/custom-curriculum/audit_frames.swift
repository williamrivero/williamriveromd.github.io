import Foundation
import AVFoundation
import Vision
let url=URL(fileURLWithPath:CommandLine.arguments[1]);let asset=AVURLAsset(url:url)
let track=asset.tracks(withMediaType:.video)[0]
let reader=try AVAssetReader(asset:asset)
let output=AVAssetReaderTrackOutput(track:track,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA]);output.alwaysCopiesSampleData=false;reader.add(output);reader.startReading()
var count=0;var hits:[[String:Any]]=[]
while let sample=output.copyNextSampleBuffer() {
 autoreleasepool {
  if let buffer=CMSampleBufferGetImageBuffer(sample) {
   let request=VNRecognizeTextRequest();request.recognitionLevel = .fast;request.usesLanguageCorrection=false
   request.regionOfInterest=CGRect(x:0.30,y:0.14,width:0.68,height:0.67)
   do {try VNImageRequestHandler(cvPixelBuffer:buffer,options:[:]).perform([request])
    for result in request.results ?? [] {
     let s=result.topCandidates(1).first?.string ?? "";let t=s.lowercased().replacingOccurrences(of:" ",with:"")
     if t.contains("127.0.0.1") || t.contains("localhost") {hits.append(["frame":count,"text":s])}
    }
   } catch {fatalError("OCR failed at frame \(count): \(error)")}
  }
 }
 count+=1
 if count%500==0 {fputs("Scanned \(count) video frames\n",stderr)}
}
if reader.status == .failed {fatalError("Video decode failed")}
let data=try JSONSerialization.data(withJSONObject:["frames_scanned":count,"loopback_text_hits":hits],options:[.prettyPrinted,.sortedKeys]);print(String(data:data,encoding:.utf8)!)
if !hits.isEmpty {exit(1)}
