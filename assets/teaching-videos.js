/* Teaching videos: plays a YouTube video in a pop-up. Nothing is requested from YouTube until the reader taps.
   Cards come from tools/watch/teaching_videos.py. Without this script (or <dialog>) the card is a plain YouTube link. */
(function () {
  if (window.__rcmYt) return; window.__rcmYt = 1;
  var CHANNEL = "https://www.youtube.com/@RenalCareMatters?sub_confirmation=1", dlg, from, pushed = false;
  function build() {
    dlg = document.createElement("dialog"); dlg.id = "ytl-dlg"; dlg.setAttribute("aria-labelledby", "ytl-dlg-t");
    dlg.innerHTML = '<div class="ytl-box"><div class="ytl-bar"><p id="ytl-dlg-t"></p><button type="button" class="ytl-close" aria-label="Close the video">×</button></div>' +
      '<div class="ytl-frame"></div><div class="ytl-links"><a class="ytl-open" target="_blank" rel="noopener">Watch on YouTube</a>' +
      '<a class="ytl-sub" target="_blank" rel="noopener" href="' + CHANNEL + '">Subscribe</a></div></div>';
    document.body.appendChild(dlg);
    dlg.querySelector(".ytl-close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", function () {
      dlg.querySelector(".ytl-frame").textContent = "";
      document.documentElement.style.overflow = "";
      if (from) try { from.focus({ preventScroll: true }); } catch (e) {}
      if (pushed) { pushed = false; try { history.back(); } catch (e) {} }
    });
    window.addEventListener("popstate", function () { if (dlg.open) { pushed = false; dlg.close(); } });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-ytl]");
    if (!a || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || !window.HTMLDialogElement) return;
    e.preventDefault(); if (!dlg) build(); from = a;
    var active = document.querySelector('[id^="glb-"].active'), lang = active ? active.id.slice(4) : "en";
    var f = document.createElement("iframe"), t = a.getAttribute("data-ytl-title");
    f.src = "https://www.youtube-nocookie.com/embed/" + a.getAttribute("data-ytl") + "?autoplay=1&rel=0&playsinline=1" +
      (lang === "tl" ? "" : "&cc_load_policy=1&cc_lang_pref=en");
    f.title = t; f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture"; f.allowFullscreen = true;
    f.referrerPolicy = "strict-origin-when-cross-origin";
    dlg.classList.toggle("ytl-v", a.hasAttribute("data-ytl-short"));
    dlg.querySelector(".ytl-frame").replaceChildren(f);
    dlg.querySelector("#ytl-dlg-t").textContent = t;
    dlg.querySelector(".ytl-open").href = a.href;
    dlg.showModal(); document.documentElement.style.overflow = "hidden";
    try { history.pushState({ ytl: 1 }, "", location.href); pushed = true; } catch (x) { pushed = false; }
  });
})();
