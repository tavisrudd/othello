'use strict';
function createGuide($,element,jump,root){
  const model=$('model'),choices=$('choices'),text=$('text');
  const examples={
    helpers:['Two helpers recover the bit after both copies fail', 'Three repairs of u',1,
      'Switch off the two copies of u. The last two helpers still recover the lost bit because v + (u + v) = u.',
      'Recording only the cheapest repairs discards this fallback. With unit capacities, the three disjoint supports can also serve three requests at once.',
      'prop:associated-pair'],
    pair:['Adding a kernel vector preserves the repair', 'Sixteen coefficient vectors',3,
      'Read each bit from left to right as a switch for one helper. Add their columns over the binary field. Only the rows giving 0 or u belong to the target space.',
      'The four choices giving zero form the kernel. Add any of them to a choice giving u and the answer stays u. These two rows are the two cosets of the kernel in the helper code.',
      'thm:minimal-support-confinement'],
    outside:['Minimal repairs stay inside an independent block', 'Two independent blocks',7,
      'A local copy recovers u for a cost of one. The cheapest way to add an outside contribution that cancels is to take two copies of the same bit from the other block.',
      'This gives an equation using three helpers. Remove the outside pair and the repair still works. Independent blocks cannot supply a missing direction in the target block, so no minimal repair needs an outside helper.',
      'prop:functional-label-separation'],
    alignment:['Identical local prices can hide different repair costs', 'Two encoders over 𝔽₄',5,
      'The first coordinate is the target. The two encoders have columns (1, 1, ω) and (1, 1, ω²). Each has the same local repair and the same list of prices once the labels are erased.',
      'The outer code pairs s with sω. Pick a row and follow its two costs. For s = 1 the first encoder supplies ω directly. The second must add 1 and ω². The zero label costs three for either encoder.',
      'thm:main']
  };
  const exampleScope='proof-prop:functional-label-separation';
  const field=['0','1','ω','ω²'], names=['0','u','v','u + v'];
  const helpers=[1,1,2,3];
  let state,scene,annotate;
  function symbol(label,form,scope='sec:introduction'){
    const span=element('span',label);
    annotate?.(span,form,scope);
    return span;
  }
  function button(box,label,action,pressed){
    const el=element('button',label);
    if(pressed!==undefined)el.setAttribute('aria-pressed',pressed);
    el.onclick=()=>{
      const index=[...$('reader').querySelectorAll('#model button,#choices button')].indexOf(el);
      const keyboard=el.matches(':focus-visible');
      action();draw();
      if(keyboard)$('reader').querySelectorAll('#model button,#choices button')[index]?.focus({preventScroll:true});
    };
    box.append(el);
    return el;
  }
  function row(cls){
    const line=element('div','',cls);
    model.append(line);return line;
  }
  const bits=n=>n.toString(2).padStart(4,'0');
  function total(mask,columns){
    return columns.reduce((sum,c,i)=>sum^((mask>>i)&1?c:0),0);
  }
  function repairs(){
    const top=row('helper-row');
    helpers.forEach((value,i)=>{
      const off=!!(state.failed&(1<<i));
      const b=button(top,'',()=>state.failed^=1<<i,off);
      const index=element('small','');
      index.append(symbol('h'+'₁₂₃₄'[i],'h_'+(i+1)));
      b.append(index,symbol(names[value],names[value].replaceAll(' ','')),element('small',off?'failed':'online'));
      b.title=off?'Restore helper '+(i+1):'Fail helper '+(i+1);
    });
    const paths=row('repair-paths');
    let count=0;
    for(const [mask,label] of [[1,'h₁'],[2,'h₂'],[12,'h₃ + h₄']]){
      const live=!(state.failed&mask);
      const path=element('div','',live?'live':'offline');
      path.append(element('span',label),element('span',live?'↓':'×'),symbol('u','u'));
      paths.append(path);
      if(live)count++;
    }
    button(choices,'Fail both copies',()=>state.failed=3);
    button(choices,'Restore all',()=>state.failed=0);
    if(state.failed===3)row('calculation').textContent='v + (u + v) = u';
    if(state.failed===11)row('calculation').textContent='f(v) = 0     ·     f(u) = 1';
    button(choices,'Leave only v',()=>state.failed=11);
    $('caption').textContent=state.failed===11?'The surviving helper supplies only v. Taking the u coefficient gives zero on every available sum and one on the target. This certifies failure.':count?count+' disjoint repair'+(count===1?' remains.':'s remain.')+' Choose a helper to toggle its availability.':'Recovery is impossible. Restore a copy or both members of the pair.';
  }
  function quotient(){
    const mask=state.mask;
    const result=total(mask,[...helpers].reverse());
    for(let value=0;value<4;value++){
      const line=row('cosets '+(value<2?'inside':'beyond'));
      line.append(symbol(names[value],names[value].replaceAll(' ','')));
      for(let n=0;n<16;n++){
        if(total(n,[...helpers].reverse())===value)button(line,bits(n),()=>state.mask=n,mask===n);
      }
    }
    const selected=helpers.flatMap((v,i)=>mask&(8>>i)?['('+names[v]+')']:[]);
    row('calculation').textContent=(selected.join(' + ')||'Empty sum')+' = '+names[result];
    for(const [label,meaning] of [['K','zero row'],['D','first two rows'],['W','{0, u}']]){
      const token=symbol(label,label+'_P','sec:relative-weights');
      token.append(element('sub','P'));
      const item=element('span','');
      item.append(token,' · '+meaning);
      choices.append(item);
    }
    $('caption').textContent=['The zero row is the kernel. These coefficients cancel.','This vector recovers u. The first two rows together form the helper code.','This sum lies outside the target space.','This sum lies outside the target space.'][result]+' Select any bit string to inspect its sum.';
  }
  function outside(){
    const use=state.outside;
    const line=row('blocks');
    for(const [label,formula,price] of [['Target block','u',1],['Outside block',use?'w + w':'0',use?2:0]]){
      const block=element('div','');
      block.append(element('small',label),element('span',formula),element('small',price+' helper'+(price===1?'':'s')));
      line.append(block);
    }
    row('calculation').textContent=use?'u + (w + w) = u':'u = u';
    button(choices,use?'Remove outside pair':'Add outside pair',()=>state.outside=!use);
    $('caption').textContent=use?'Cost 3. The outside bit w occurs twice. Both copies cancel over the binary field.':'Cost 1. The very same answer survives without either outside helper.';
  }
  // With the target column fixed to 1, local helpers must sum to s + 1.
  // The external block has all three columns available, including a repeated 1.
  function witness(label,last){
    if(!label)return [];
    return label===1||label===last?[label]:[1,last];
  }
  function alignment(){
    const labels=state.labels;
    const head=row('align-head');
    if(labels)head.append(symbol('s','s',exampleScope),symbol('sω','s\\omega',exampleScope));
    else head.append(element('span','Prices'));
    head.append(symbol('I₁','I_1',exampleScope),symbol('I₂','I_2',exampleScope));
    if(!labels)head.className='prices';
    if(!labels){
      for(const [name,values] of [['local','0, 1, 2'],['outside','1, 1, 2']]){
        const line=row('prices');line.append(element('span',name),element('span',values),element('span',values));
      }
      $('caption').textContent='Both encoders offer the same sorted prices. Which outside price goes with a local cost of zero? Reveal the labels to find out.';
    }else{
      for(const s of [1,2,3]){
        const ext=s%3+1;
        const line=button(model,'',()=>state.s=s,state.s===s);
        line.className='aligned';
        for(const n of [s,ext])line.append(n===1?element('span','1'):symbol(field[n],n===2?'\\omega':'\\omega^2',exampleScope));
        for(const last of [2,3]){
          const a=witness(s^1,last).length,b=witness(ext,last).length;
          line.append(element('span',a+' + '+b+' = '+(a+b)));
        }
      }
      const s=state.s,external=s%3+1;
      const sums=[2,3].map(last=>witness(external,last).map(v=>field[v]).join(' + '));
      row('calculation').textContent='Outside   ·   I₁ uses '+sums[0]+'   ·   I₂ uses '+sums[1];
      $('caption').textContent='Each row adds local and outside costs. The column minima are 1 and 2. Select a row to see how each encoder supplies '+field[external]+'.';
    }
    button(choices,labels?'Erase labels':'Reveal labels',()=>state.labels=!labels);
  }
  function draw(){
    model.replaceChildren();choices.replaceChildren();
    ({helpers:repairs,pair:quotient,outside,alignment})[scene]();
  }
  function show(key,claim,node){
    scene=profile.visuals[key];
    state={failed:0,mask:8,outside:true,s:1,labels:true};
    const [title,heading,page,intro,lesson,next]=examples[scene];
    $('guideTitle').textContent=title;
    $('figtitle').textContent=heading;
    $('kind').textContent='exact example';
    $('plate').href=doc+'visual_proof/guide.pdf#page='+(page+1);
    $('plate').textContent='Visual guide · plate '+page+' ↗';
    $('seeLean').hidden=!claim;
    if(claim){
      $('seeLean').href=url('lean/'+key);
      $('seeLean').textContent='See the exact sequence in Lean ↓';
    }
    for(const a of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(profile.visuals[a.hash.slice(1)]===scene)a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    }
    const onward=jump(next,examples[profile.visuals[next]][0]+' →');
    text.replaceChildren(element('h3',title),element('p',intro),element('p',lesson),onward);
    draw();
  }
  return {show,identify(fn){annotate=fn},save:()=>({...state}),restore(s){state={...s};draw()}};
}
