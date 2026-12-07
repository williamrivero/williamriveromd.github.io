Self-hosted OCR for the prescription importer (assets/med-scheduler-import.js: Rx Check and Med Scheduler), Dec 7 2026.
tesseract.js 6.0.1 (tesseract.min.js, worker.min.js; Apache-2.0), tesseract.js-core 6.0.0 LSTM builds
(tesseract-core-lstm.wasm.js, tesseract-core-simd-lstm.wasm.js; Apache-2.0), and English traineddata from
@tesseract.js-data/eng 1.0.0 (4.0.0_best_int/eng.traineddata.gz; Tesseract tessdata, Apache-2.0). Unmodified npm copies.
To upgrade, make a new version-named folder and point the importer at it (files are cached immutable).
