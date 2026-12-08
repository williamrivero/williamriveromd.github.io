/* Renal Care Matters: "Report a bug or problem" link for the clinical tools.
   Markup (static, works without JavaScript):
   <aside class="rcm-tool-note" data-tool="Lab Interpreter"> ... <a class="rcm-report" href="/review#improve">…</a></aside>
   With JavaScript the link opens an email to the site team with the tool, page and browser filled in.
   The address is assembled here so it is not in the page source. Nothing is sent by this script. */
(function () {
  'use strict';
  function run() {
    var notes = document.querySelectorAll('.rcm-tool-note');
    if (!notes.length) return;
    var to = ['admin', 'renalcarematters.com'].join('@');
    for (var i = 0; i < notes.length; i++) {
      var n = notes[i], a = n.querySelector('a.rcm-report');
      if (!a) continue;
      var tool = n.getAttribute('data-tool') || document.title;
      var page = location.origin + location.pathname;
      var ua = navigator.userAgent || '';
      var body = [
        'Tool: ' + tool,
        'Page: ' + page,
        'Browser: ' + ua.slice(0, 180),
        '',
        'What I did (what I typed or uploaded, without names or other personal details):',
        '',
        '',
        'What I expected:',
        '',
        '',
        'What happened instead:',
        '',
        ''
      ].join('\n');
      a.href = 'mailto:' + to + '?subject=' + encodeURIComponent('Problem report: ' + tool) +
        '&body=' + encodeURIComponent(body);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
