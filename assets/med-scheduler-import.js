/* Prescription imports stay in browser memory. Libraries load only on request. */
(function () {
  'use strict';
  var input = document.getElementById('ms-rx-file');
  if (!input) return;
  // Med Scheduler (Dec 10 2026): a camera button (#ms-rx-cam) and auto-read (data-autoread on the drop zone): the text
  // read from the file goes straight to the prescription reader, which marks every medicine for the clinician to confirm.
  var cam = document.getElementById('ms-rx-cam'), dropZone = document.getElementById('ms-rx-drop');
  var autoread = !!(dropZone && dropZone.hasAttribute('data-autoread'));
  function lock(on) { input.disabled = on; if (cam) cam.disabled = on; }
  var box = document.getElementById('dd-ix-ta'), status = document.getElementById('ms-import-status');
  var busy = false, pdfLibrary, ocrLibrary;
  function script(url) {
    return new Promise(function (resolve, reject) {
      var el = document.createElement('script'); el.src = url;
      el.onload = resolve; el.onerror = function () { el.remove(); reject(new Error('Reader could not load. Check your internet connection and try again.')); };
      document.head.appendChild(el);
    });
  }
  async function pdfjs() {
    if (!pdfLibrary) pdfLibrary = import('/assets/vendor/pdfjs-4.10.38/pdf.min.mjs').catch(function (e) { pdfLibrary = null; throw e; });
    var lib = await pdfLibrary;
    lib.GlobalWorkerOptions.workerSrc = '/assets/vendor/pdfjs-4.10.38/pdf.worker.min.mjs';   // self-hosted (Dec 7 2026: the CDN copy failed for some readers)
    return lib;
  }
  async function ocrWorker() {
    // Self-hosted (Dec 7 2026, Dr. Rivero: "just host it"): library, worker, LSTM engine and English data from /assets/vendor.
    var T = location.origin + '/assets/vendor/tesseract-6.0.1';
    if (!ocrLibrary) ocrLibrary = script(T + '/tesseract.min.js').catch(function (e) { ocrLibrary = null; throw e; });
    await ocrLibrary;
    status.textContent = 'Loading the text reader (about 7 MB, once)…';
    return window.Tesseract.createWorker('eng', 1, { workerPath: T + '/worker.min.js', corePath: T, langPath: T, logger: function (m) {
      if (m.status === 'recognizing text') status.textContent = 'Reading typewritten text… ' + Math.round(m.progress * 100) + '%';
    }});
  }
  async function read(file) {
    if (busy) return;
    if (file.size > 25 * 1024 * 1024) { status.textContent = 'Choose a file no larger than 25 MB.'; return; }
    var pdf = file.type === 'application/pdf' || /\.pdf$/i.test(file.name || '');
    var img = /^image\/(png|jpe?g|pjpeg|webp)$/.test(file.type) || (!file.type && /\.(png|jpe?g|webp)$/i.test(file.name || ''));
    if (!pdf && !img) { status.textContent = 'Choose a PDF, PNG, JPEG or WebP image containing a typewritten prescription.'; return; }
    busy = true; lock(true);
    document.getElementById('dd-ix-parse').disabled = true;
    var initial = box.value, worker, doc, loading, texts = [];
    status.textContent = 'Opening typewritten prescription…';
    try {
      if (pdf) {
        var lib = await pdfjs();
        loading = lib.getDocument({ data: new Uint8Array(await file.arrayBuffer()), isEvalSupported: false });
        doc = await loading.promise;
        if (doc.numPages > 20) throw new Error('Choose a PDF with no more than 20 pages. No text was imported.');
        for (var i = 1; i <= doc.numPages; i++) {
          status.textContent = 'Reading page ' + i + ' of ' + doc.numPages + '…';
          var page = await doc.getPage(i), content = await page.getTextContent(), lines = [], line = '', lastY = null;
          content.items.forEach(function (item) {
            if (typeof item.str !== 'string') return;
            var y = item.transform[5];
            if (lastY !== null && Math.abs(y - lastY) > 4 && line.trim()) { lines.push(line.trim()); line = ''; }
            line += item.str + ' '; lastY = y;
            if (item.hasEOL) { lines.push(line.trim()); line = ''; lastY = null; }
          });
          if (line.trim()) lines.push(line.trim());
          var text = lines.map(function (l) { return l.replace(/\s+/g, ' ').trim(); }).filter(Boolean).join('\n');
          if (text.replace(/\s/g, '').length < 20) {
            if (!worker) worker = await ocrWorker();
            var original = page.getViewport({ scale: 1 });
            var viewport = page.getViewport({ scale: Math.min(2, 2400 / Math.max(original.width, original.height)) });
            var canvas = document.createElement('canvas'); canvas.width = Math.ceil(viewport.width); canvas.height = Math.ceil(viewport.height);
            await page.render({ canvasContext: canvas.getContext('2d'), viewport: viewport }).promise;
            text = (await worker.recognize(canvas)).data.text;
            canvas.width = canvas.height = 0;
          }
          texts.push(text); page.cleanup();
        }
      } else {
        worker = await ocrWorker();
        texts.push((await worker.recognize(file)).data.text);
      }
      var result = texts.join('\n').trim();
      if (!result) throw new Error('No typewritten text could be read. Try a clearer file or type the prescription.');
      // Keep any edits made while the reader was working.
      box.value = box.value.trim() + (box.value.trim() ? '\n' : '') + result;
      box.dispatchEvent(new Event('input', { bubbles: true }));
      if (autoread) {
        var parseBtn = document.getElementById('dd-ix-parse');
        box.setAttribute('data-import', result);
        parseBtn.disabled = false; parseBtn.click();
        status.textContent = 'Read “' + (file.name || 'the photo') + '” on this device. The text is in the box below; every medicine found is in step 3, marked for you to check against the original. Typewritten prescriptions only.';
        return;
      }
      status.textContent = 'Text imported for review. Typewritten prescriptions only; handwritten prescriptions are not supported. Check every medicine, dose and frequency against the original, then select “Read the prescription.”';
      box.focus();
    } catch (error) {
      status.textContent = 'Import failed. ' + (error.message || 'Try again or paste the prescription as text.') + ' Existing prescription text was kept.';
    } finally {
      if (worker) await worker.terminate().catch(function () {});
      if (loading) await loading.destroy().catch(function () {});
      busy = false; lock(false); input.value = ''; if (cam) cam.value = '';
      document.getElementById('dd-ix-parse').disabled = false;
    }
  }
  input.addEventListener('change', function () { if (input.files[0]) read(input.files[0]); });
  if (cam) cam.addEventListener('change', function () { if (cam.files[0]) read(cam.files[0]); });
  // Drop zone (Rx Check, Dec 7 2026): drag a PDF or image onto #ms-rx-drop; dropping elsewhere never navigates away.
  var drop = document.getElementById('ms-rx-drop');
  function hasFiles(e) { var t = e.dataTransfer && e.dataTransfer.types; return t && Array.prototype.indexOf.call(t, 'Files') >= 0; }
  if (drop) {
    var depth = 0;
    drop.addEventListener('dragenter', function (e) { if (!hasFiles(e)) return; e.preventDefault(); depth++; drop.classList.add('is-over'); });
    drop.addEventListener('dragover', function (e) { if (!hasFiles(e)) return; e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; });
    drop.addEventListener('dragleave', function () { if (--depth <= 0) { depth = 0; drop.classList.remove('is-over'); } });
    drop.addEventListener('drop', function (e) {
      e.preventDefault(); depth = 0; drop.classList.remove('is-over');
      var f = e.dataTransfer && e.dataTransfer.files;
      if (f && f.length) read(f[0]);
    });
    window.addEventListener('dragover', function (e) { if (hasFiles(e)) e.preventDefault(); });
    window.addEventListener('drop', function (e) { if (hasFiles(e) && !drop.contains(e.target)) e.preventDefault(); });
  }
  box.addEventListener('paste', function (event) {
    var files = event.clipboardData && event.clipboardData.files;
    if (files && files.length) { event.preventDefault(); read(files[0]); }
  });
})();
