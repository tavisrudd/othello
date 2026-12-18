'use strict';
function createGuide($,element,jump,root){
  let key,budget=16;
  const steps=profile.visuals, keys=Object.keys(steps);
  function sample(){
    let p=2,b=1;
    for(let n=3;n<=budget;n++){
      const d=Math.floor(2*n/5)+1;
      if(n*b>p*d){p=n;b=d}
    }
    $('choices').querySelector('output').textContent=budget;
    $('caption').textContent='With at most '+budget+' points, the best ratio below 5/2 is '+p+'/'+b+'. A grid of '+p+' points attains it.';
  }
  function show(id,claim,node){
    key=id;
    const step=steps[key],page=step.plate+1;
    $('number').textContent=node.number;
    $('page').href=pdf(node.page);$('page').textContent='Paper · p. '+node.page+' ↗';
    $('guideTitle').textContent=step.title;
    $('figtitle').textContent='Plate '+step.plate;
    $('kind').textContent='Enlarge plate';
    for(const a of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(a.hash.slice(1)===key)a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    }
    const link=element('a',''),img=element('img','');
    link.href=doc+'visual_proof/pages/page-'+(profile.guidePages?.[page-1] ?? page)+'.png';
    link.setAttribute('aria-haspopup','dialog');
    img.alt=step.alt;img.src=link.href;link.append(img);
    $('model').replaceChildren(link);
    $('plate').href=doc+'visual_proof/'+(profile.guidePDF ?? 'guide.pdf')+'#page='+page;
    $('plate').textContent='Visual guide · plate '+step.plate;
    $('choices').replaceChildren();$('caption').replaceChildren();
    if(step.budget){
      const label=element('label','Point budget '),slider=element('input','');
      slider.type='range';slider.min=5;slider.max=32;slider.value=budget;
      slider.oninput=()=>{budget=Number(slider.value);sample()};
      label.append(element('output',''),slider);$('choices').append(label);sample();
    }
    const next=keys[(keys.indexOf(key)+1)%keys.length];
    $('text').replaceChildren(element('h3',step.title),element('p',step.intro),
      element('p',step.lesson),jump(next,steps[next].title+' →'));
  }
  return {show,identify(){},save:()=>({budget}),restore(state){
    if(!state||!steps[key]?.budget)return;
    budget=state.budget;$('choices').querySelector('input').value=budget;sample();
  }};
}
