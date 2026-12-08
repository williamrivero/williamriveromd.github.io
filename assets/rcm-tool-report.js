/* Renal Care Matters: "Report a bug or problem" link for the clinical tools.
   Markup (static, works without JavaScript):
   <aside class="rcm-tool-note" data-tool="Lab Interpreter"> ... <a class="rcm-report" href="/review#improve">…</a></aside>
   With JavaScript the link opens an email to the site team with the tool, page and browser filled in.
   The address is assembled here so it is not in the page source. Nothing is sent by this script. */
(function () {
  'use strict';
  function run() {
    var links = document.querySelectorAll('a.rcm-report');
    if (!links.length) return;
    var to = ['admin', 'renalcarematters.com'].join('@');
    var first = document.querySelector('[data-tool]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i], own = a.closest('[data-tool]') || first;
      var tool = (own && own.getAttribute('data-tool')) || document.title;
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
