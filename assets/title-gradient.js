/* Contrast-aware gradients for page, section, and card titles. */
(() => {
  'use strict';
  const selector = 'h1,h2,h3,h4,h5,h6,[role="heading"],.glm-title,.bkf-name,.bkf-title,.rca-card-title,.rr-card-title';
  const rgb = value => value.match(/[\d.]+/g)?.map(Number);
  const brightness = c => .2126*c[0]+.7152*c[1]+.0722*c[2];
  function tone(title) {
    for (let el=title; el; el=el.parentElement) {
      const style=getComputedStyle(el);
      const gradient=style.backgroundImage;
      if (gradient.includes('gradient(')) {
        const colors=[...gradient.matchAll(/rgba?\([^)]+\)/g)].map(m=>rgb(m[0])).filter(c=>c.length<4||c[3]>.8);
        if(colors.length) return colors.reduce((sum,c)=>sum+brightness(c),0)/colors.length>145?'dark':'light';
      }
      const bg=rgb(style.backgroundColor);
      if(bg&&(bg.length<4||bg[3]>.8)) return brightness(bg)>145?'dark':'light';
    }
    for(let el=title;el;el=el.parentElement){
      const color=rgb(getComputedStyle(el).color);
      if(color&&(color.length<4||color[3]>0))return brightness(color)>145?'light':'dark';
    }
    return 'dark';
  }
  function apply(nodes) {
    nodes.forEach(el=>el.removeAttribute('data-rcm-title-tone'));
    const tones=nodes.map(tone);
    nodes.forEach((el,i)=>el.dataset.rcmTitleTone=tones[i]);
  }
  apply([...document.querySelectorAll(selector)]);
  new MutationObserver(()=>apply([...document.querySelectorAll(selector)])).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme','data-shade']});
  // Enhance titles added by filters or client-side rendering without rescanning on animation ticks.
  new MutationObserver(records=>{
    const added=new Set();
    for(const record of records) for(const node of record.addedNodes){
      if(node.nodeType!==1)continue;
      if(node.matches(selector))added.add(node);
      node.querySelectorAll(selector).forEach(el=>added.add(el));
    }
    if(added.size)apply([...added]);
  }).observe(document.body,{childList:true,subtree:true});
})();
