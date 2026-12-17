'use strict';
function createGuide($,element,jump,root){
  const model=$('model'),text=$('text');
  let scene, identify;
  const scope={split:'sec:branch',pass:'sec:pass',sync:'sec:pass',orbit:'sec:skewness',cayley:'sec:appendix'};
  const tex={τ:'\\tau','h₀':'h_0',ω:'\\omega',λ:'\\lambda',θ:'\\theta',ρ:'\\rho_*'};
  // Only annotate literal labels in this illustration. SVG redraws replace
  // the label nodes, so attach the bindings again on each slider change.
  function annotate(){
    if(!identify)return;
    const walker=document.createTreeWalker(model,NodeFilter.SHOW_TEXT);
    const labels=[];
    for(let n; n=walker.nextNode();){
      if(n.parentElement.closest('[data-symbol],output,[role=status]'))continue;
      if(n.parentElement.closest('svg')&&!n.parentElement.matches('text'))continue;
      if(/[A-Za-zωλθρτ]/.test(n.data))labels.push(n);
    }
    for(const n of labels){
      const svg=n.parentElement.matches('text'), pieces=[];
      let end=0;
      for(const m of n.data.matchAll(/(?<![A-Za-z])(?:h₀|[ABCWbstuvwxyzYdωθλρτ])(?![A-Za-z])/g)){
        const symbol=svg?document.createElementNS(n.parentElement.namespaceURI,'tspan'):document.createElement('span');
        const form=scene==='cayley'&&m[0]==='d'?'\\widetilde d':tex[m[0]]||m[0];
        if(!identify(symbol,form,scope[scene]))continue;
        symbol.textContent=m[0];
        pieces.push(n.data.slice(end,m.index),symbol);
        end=m.index+m[0].length;
      }
      if(end)n.replaceWith(...pieces,n.data.slice(end));
    }
  }

  function show(key,claim,node,renderMath){
    scene=profile.visuals[key];
    const lesson=profile.scenes[scene];
    const plate={split:1,pass:key==='sec:pass'?3:2,sync:5,cayley:4}[scene];
    $('plate').hidden=!plate;
    if(plate){
      $('plate').href=doc+'visual_proof/guide.pdf#page='+(plate+1);
      $('plate').textContent='Visual guide · plate '+plate;
    }
    $('number').textContent=node.number;
    $('page').href=pdf(node.page);
    $('page').textContent='Paper · p. '+node.page+' ↗';
    $('seeLean').hidden=!claim;
    if(claim){
      $('seeLean').href=url('lean/'+key);
      $('seeLean').textContent='Lean · '+claim.coverage.replaceAll('_',' ')+' ↓';
    }
    for(const a of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(scene && profile.visuals[a.hash.slice(1)]===scene)a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    }

    const title=lesson?.title || node.title;
    $('guideTitle').textContent=title;
    model.hidden=!lesson;
    model.replaceChildren();
    if(lesson){
      // The profile contains trusted markup from the local guide templates.
      model.innerHTML=lesson.figure;
      text.innerHTML=lesson.text;
      mountBarrier(model,scene,annotate,text);
      text.prepend(element('h3',title));
    }else{
      text.replaceChildren(element('h3',title),element('p',claim?.scope || ''));
    }
    renderMath(text);
  }

  // Each companion pane restores its own copy of the figure.
  const ranges=()=>Array.from(model.querySelectorAll('input[type=range]'));
  const choices=()=>Array.from(model.querySelectorAll('[aria-pressed]'));
  const pressed=el=>el.getAttribute('aria-pressed')==='true';
  function save(){
    return {scene,values:ranges().map(el=>el.value),buttons:choices().map(pressed)};
  }
  function restore(state){
    if(!scene || state?.scene!==scene)return;
    choices().forEach((el,i)=>{
      if(state.buttons[i] && !pressed(el))el.dispatchEvent(new MouseEvent('click',{bubbles:true}));
    });
    ranges().forEach((el,i)=>{
      if(state.values[i]===undefined || el.value===state.values[i])return;
      el.value=state.values[i];
      el.dispatchEvent(new Event('input',{bubbles:true}));
    });
  }
  return {show,save,restore,identify(fn){identify=fn;annotate()}};
}
