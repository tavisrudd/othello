'use strict';
function createGuide($,element,jump,root){
  const model=$('model'),text=$('text');
  let scene;

  function show(key,claim,node,renderMath){
    scene=profile.visuals[key];
    const lesson=profile.scenes[scene];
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
      mountBarrier(model,scene);
      text.innerHTML=lesson.text;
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
  return {show,save,restore,identify(){}};
}
