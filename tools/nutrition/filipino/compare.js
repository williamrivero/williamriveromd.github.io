(() => {
  const root = document.getElementById('compare');
  const data = JSON.parse(document.getElementById('cmp-data').textContent);
  const sides = [...root.querySelectorAll('fieldset')].map(box => ({
    name: box.querySelector('.cmp-name'), form: box.querySelector('.cmp-form'),
    weight: box.querySelector('input'), detail: box.querySelector('.cmp-detail'),
    ref: box.querySelector('.cmp-ref')
  }));
  const missing = document.documentElement.lang === 'tl' ? 'Walang datos' : 'Not reported';
  const initial = root.dataset.initial.split(',');
  const fixed = Object.keys(data).length === 2;
  function showForm(s) {
    const d = data[s.form.value];
    if (fixed) {
      s.detail.closest('fieldset').querySelector('.cmp-fixed').textContent = d.name;
      s.detail.textContent = d.form;
      return;
    }
    s.detail.textContent = '';
    const measure = document.createElement('canvas').getContext('2d');
    const style = getComputedStyle(s.form);
    if (!measure) {s.detail.textContent=d.form;return;}
    measure.font = style.fontSize+' '+style.fontFamily;
    if (measure.measureText(d.form).width > s.form.clientWidth-40) s.detail.textContent=d.form;
  }
  window.addEventListener('resize',()=>sides.forEach(showForm));
  function setSide(s,id,weight) {
    const d = data[id];
    s.name.value = d.name;
    s.name.disabled = fixed;
    s.form.replaceChildren();
    for (const [key,row] of Object.entries(data)) {
      if (row.name === d.name) s.form.add(new Option(row.form,key));
    }
    s.form.value = id;
    s.form.disabled = s.form.options.length === 1;
    showForm(s);
    s.ref.textContent = d.source;
    s.ref.href = d.url;
    s.weight.value = weight ?? d.grams;
  }
  function update() {
    let valid = true;
    for (const s of sides) {
      const ok = s.weight.validity.valid && Number.isFinite(s.weight.valueAsNumber);
      s.weight.setAttribute('aria-invalid',String(!ok));
      valid = valid && ok;
    }
    root.querySelector('#cmp-error').hidden = valid;
    root.querySelector('#cmp-results').hidden = !valid;
    const switches = document.querySelectorAll('.food-language a');
    for (const a of switches) a.hash = valid ? sides.flatMap(s=>[s.form.value,s.weight.valueAsNumber]).join(',') : '';
    if (!valid) return;
    const columns = sides.map(s => [data[s.form.value],s.weight.valueAsNumber]);
    const same = columns[0][0].name === columns[1][0].name;
    const headers = root.querySelectorAll('thead th');
    columns.forEach(([d,g],i) => {
      headers[i+1].textContent = (i ? 'B · ' : 'A · ') + d.name + (same ? ' · '+d.form : '') + ' · '+g+' g';
    });
    root.querySelectorAll('tbody tr').forEach((row,j) => {
      // Integer hundredths per 100 g and half-gram servings, rounded half up.
      const amounts = columns.map(([d,g]) => d.values[j] === null ? null :
        Math.round(Math.round(d.values[j]*100)*Math.round(g*2)/200)/100);
      const max = amounts.includes(null) ? 0 : Math.max(...amounts);
      row.querySelectorAll('td').forEach((cell,i) => {
        const v = amounts[i];
        cell.querySelector('span').textContent = v === null ? missing : v+' '+row.dataset.unit;
        const bar = cell.querySelector('.cmp-track');
        bar.hidden = !max;
        bar.firstElementChild.style.width = (max ? v/max*100 : 0)+'%';
      });
    });
  }
  function load(ids,weights=[]) {
    sides.forEach((s,i)=>setSide(s,ids[i],weights[i]));
    update();
  }
  sides.forEach(s=>{
    s.name.onchange = () => {
      const id = Object.keys(data).find(key=>data[key].name===s.name.value);
      setSide(s,id);
      update();
    };
    s.form.onchange = () => {setSide(s,s.form.value);update();};
    s.weight.oninput = update;
  });
  root.querySelectorAll('[data-pair]').forEach(b=>b.onclick=()=>load(b.dataset.pair.split(',')));
  root.querySelector('#cmp-equal').onclick=()=>{sides.forEach(s=>s.weight.value=100);update();};
  root.querySelector('#cmp-reset').onclick=()=>load(initial);
  root.querySelector('#cmp-swap').onclick=()=>load(sides.map(s=>s.form.value).reverse(),sides.map(s=>s.weight.value).reverse());
  root.querySelector('#cmp-controls').hidden=false;
  const args = location.hash.slice(1).split(',');
  const known = id => Object.prototype.hasOwnProperty.call(data,id);
  if (args.length===4 && known(args[0]) && known(args[2]) && (!fixed || args[0]!==args[2])) load([args[0],args[2]],[args[1],args[3]]);
  else load(initial);
})();
