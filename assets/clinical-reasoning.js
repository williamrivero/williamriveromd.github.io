(function () {
  'use strict';
  document.documentElement.classList.add('rr-ready');
  var search = document.getElementById('rr-search');
  if (search) {
    var topic = document.getElementById('rr-topic'), role = document.getElementById('rr-role');
    var setting = document.getElementById('rr-setting'), fresh = document.getElementById('rr-new');
    var monthAgo = Date.now() - 30 * 864e5;
    var cards = Array.from(document.querySelectorAll('.rr-card'));
    function filter() {
      var q = search.value.trim().toLowerCase(), count = 0;
      cards.forEach(function (card) {
        var visible = (!q || card.textContent.toLowerCase().indexOf(q) !== -1) &&
          (!setting || !setting.value || card.dataset.category === setting.value) &&
          (!topic.value || card.dataset.topic === topic.value) &&
          (!role.value || card.dataset.roles.split('|').indexOf(role.value) !== -1) &&
          (!fresh || !fresh.checked || Date.parse(card.dataset.published + 'T00:00:00+08:00') >= monthAgo);
        card.hidden = !visible;
        if (visible) count++;
      });
      document.getElementById('rr-count').textContent = count + (count === 1 ? ' case' : ' cases');
      document.getElementById('rr-empty').hidden = count > 0;
    }
    search.addEventListener('input', filter);
    if (setting) setting.addEventListener('change', filter);
    topic.addEventListener('change', filter); role.addEventListener('change', filter);
    if (fresh) fresh.addEventListener('change', filter);
    document.getElementById('rr-reset').addEventListener('click', function () { search.value = ''; if (setting) setting.value = ''; topic.value = ''; role.value = ''; if (fresh) fresh.checked = false; filter(); search.focus(); });
    // ?for=<role>&new=1 deep links (Dec 10 2026): preselect the role and the New this month filter.
    var params = new URLSearchParams(location.search), wanted = params.get('for');
    if (wanted && role.querySelector('option[value="' + wanted.replace(/[^a-z-]/g, '') + '"]')) role.value = wanted;
    if (fresh && params.get('new') === '1') fresh.checked = true;
    if (role.value || (fresh && fresh.checked)) filter();
    // New-badge cards hide their badge after 30 days without a rebuild.
    cards.forEach(function (card) { var b = card.querySelector('.rr-new-badge'); if (b && Date.parse(card.dataset.published + 'T00:00:00+08:00') < monthAgo) b.hidden = true; });
  }
  var steps = Array.from(document.querySelectorAll('.rr-step'));
  steps.forEach(function (step) {
    var answers = step.querySelector('.rr-answer'), feedback = step.querySelector('.rr-feedback');
    answers.hidden = true; answers.open = false;
    step.querySelector('.rr-check').addEventListener('click', function () {
      var selected = step.querySelector('input:checked');
      feedback.hidden = false;
      if (!selected) { feedback.textContent = 'Choose an option first, or use “Read all explanations” to review the case.'; return; }
      var correct = selected.value === step.dataset.best;
      feedback.textContent = (correct ? 'Best supported answer. ' : 'Reconsider this choice. ') + selected.dataset.explanation;
      answers.hidden = false; answers.open = true;
    });
    step.querySelectorAll('input').forEach(function (input) { input.addEventListener('change', function () { feedback.hidden = true; answers.hidden = true; answers.open = false; }); });
  });
  var readAll = document.getElementById('rr-read-all'), restart = document.getElementById('rr-restart');
  if (readAll) readAll.addEventListener('click', function () { steps.forEach(function (step) { step.open = true; step.querySelector('.rr-answer').hidden = false; step.querySelector('.rr-answer').open = true; }); document.getElementById('rr-reading-status').textContent = 'All questions and explanations are open.'; });
  if (restart) restart.addEventListener('click', function () { steps.forEach(function (step, i) { step.open = i < 2; step.querySelectorAll('input').forEach(function (input) { input.checked = false; }); step.querySelector('.rr-answer').hidden = true; step.querySelector('.rr-answer').open = false; step.querySelector('.rr-feedback').hidden = true; }); document.getElementById('rr-reading-status').textContent = 'Case restarted. Your choices have been cleared.'; steps[0].querySelector('summary').focus(); });
  var print = document.getElementById('rr-print');
  var printState;
  var printDetails = Array.from(document.querySelectorAll('.rr-step,.ref-acc,.rr-resources,.glossary-acc,.hero-abstract,.rr-evidence-alt,.rr-answer'));
  window.addEventListener('beforeprint', function () { printState = printDetails.map(function (step) { var state = step.open; step.open = true; return state; }); });
  window.addEventListener('afterprint', function () { if (printState) printDetails.forEach(function (step, i) { step.open = printState[i]; }); });
  if (print) print.addEventListener('click', function () { window.print(); });
}());
