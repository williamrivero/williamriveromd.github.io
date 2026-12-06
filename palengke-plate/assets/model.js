/* Palengke Plate meter model: pure math, no DOM. Teaching game; all values are illustrative. */
(function(root,factory){
  const core=factory();
  if(typeof module==='object'&&module.exports) module.exports=core;
  if(root) root.PP=core;
})(typeof window!=='undefined'?window:globalThis,function(){
  'use strict';
  const PHOS_WEIGHT={additive:0.9,animal:0.5,plant:0.3};
  const PREP={leach:{k:0.7},rinse:{na:0.7},noSauce:{dropSauce:true},halfSabaw:{fluid:0.5,na:0.5}};
  const REQUIRED_MEALS=['breakfast','lunch','dinner'];
  const METERS=['k','phos','na','fluid','protein'];

  // One food with the allowed preps applied. Preps the food does not list are ignored.
  function effective(food,prepIds){
    const allowed=(prepIds||[]).filter(id=>PREP[id]&&(food.preps||[]).includes(id));
    let k=food.k,fluid=food.fluid,sauce=food.sauceNa||0,naFactor=1;
    for(const id of allowed){
      const p=PREP[id];
      if(p.k) k*=p.k;
      if(p.fluid) fluid*=p.fluid;
      if(p.na) naFactor*=p.na;
      if(p.dropSauce) sauce=0;
    }
    const w=PHOS_WEIGHT[food.phosClass]??0;
    return {k,phosListed:food.phos,phosAbsorbed:food.phos*w,na:(food.na+sauce)*naFactor,fluid,protein:food.protein};
  }

  function totals(plate,foodsById){
    const t={k:0,phos:0,na:0,fluid:0,protein:0};
    for(const it of plate){
      const e=effective(foodsById[it.foodId],it.preps);
      t.k+=e.k;t.phos+=e.phosAbsorbed;t.na+=e.na;t.fluid+=e.fluid;t.protein+=e.protein;
    }
    return t;
  }

  // Compared as total*100 vs target*pct so boundary values stay exact (no float drift).
  function capZone(total,target){
    if(target==null) return 'green';
    if(total*100<=target*100) return 'green';
    if(total*100<=target*115) return 'amber';
    return 'red';
  }
  function proteinZone(total,target){
    if(target==null) return 'green';
    if(total*100>target*120) return 'red';
    if(total*100<target*90) return 'amber';
    return 'green';
  }
  function zones(t,targets){
    return {
      k:capZone(t.k,targets.k),phos:capZone(t.phos,targets.phos),na:capZone(t.na,targets.na),
      fluid:capZone(t.fluid,targets.fluid),protein:proteinZone(t.protein,targets.protein)
    };
  }

  function canServe(plate){
    const missing=REQUIRED_MEALS.filter(m=>!plate.some(it=>it.meal===m));
    return {ok:missing.length===0,missing};
  }

  // 0 = not servable, rule broken, or a red meter; 1 = no red; 2 = also protein green; 3 = also no amber and 3+ stalls.
  function stars(plate,foodsById,profile){
    if(!canServe(plate).ok) return 0;
    const rules=profile.rules||[];
    const foods=plate.map(it=>foodsById[it.foodId]);
    const hasFlag=f=>foods.some(x=>(x.flags||[]).includes(f));
    if(rules.includes('noRaw')&&hasFlag('raw')) return 0;
    if(rules.includes('noTacrolimusFruit')&&hasFlag('tacrolimus')) return 0;
    const z=zones(totals(plate,foodsById),profile.targets);
    const vals=METERS.map(m=>z[m]);
    if(vals.includes('red')) return 0;
    if(z.protein!=='green') return 1;
    const stalls=new Set(foods.map(x=>x.stall));
    if(!vals.includes('amber')&&stalls.size>=3) return 3;
    return 2;
  }

  return {PHOS_WEIGHT,PREP,effective,totals,zones,canServe,stars};
});
