'use strict';
// The guide is instantiated separately for each split. Numbers are one-based
// plate numbers (the PDF also has a cover). Related plates provide context.
function createGuide($,element,jump,root){
  const related={
    'prop:generic-spectral-connection-splitting':3,'lem:A0preserve':4,
    'prop:rank2-rigidity':6,'prop:residue-discriminant-exponents':4,
    'lem:faithful-center-base-change':7,'prop:atomic-lowdim':8,
    'prop:universal-rank-two-residue':5,'prop:cubic-block-data':3,
    'thm:marker-ledger':2,'prop:qdm-operation-ledgers':2,'cor:threefold-marker':9,
    'cor:v14-one-step':10,'cor:voisin-separation':1,'cor:fermat-separation':1,'cor:coprime-separation':1
  };
  const guide=doc+'visual_proof/';
  const model=$('model'),choices=$('choices'),text=$('text');
  let page,step,annotate;
  function button(label,action){
    const control=element('button',label);
    control.onclick=action;
    choices.append(control);
    return control;
  }
  function plate(n){
    page=n;
    $('plate').href=guide+'guide.pdf#page='+(n+1);
    $('plate').textContent='Guide · plate '+n;
  }
  function browse(n){
    plate(n);
    $('plateExpand').href=$('plate').href;
    const caption=profile.plates[n-1];
    const img=element('img','');
    img.src=guide+'pages/page-'+(n+1)+'.png';
    img.alt=caption;
    const link=element('a','');
    link.href=$('plate').href;link.setAttribute('aria-haspopup','dialog');
    link.append(img);
    model.replaceChildren(link);
    $('caption').textContent=caption;
    $('kind').textContent=n+' / '+profile.plates.length;
    choices.firstChild.disabled=n===1;
    choices.lastChild.disabled=n===profile.plates.length;
  }
  const stages=[
    ['X','One block counts',3,
     'The even quantum operator has two simple eigenlines and a single rank-two block at zero. Only the rank-two block can pass this test.',
     'Its modified residue has exponents −1/6 and −5/6. Their difference is 2/3, so they remain distinct modulo integers.','prop:universal-rank-two-residue'],
    ['X × ℙ¹','Two copies survive',9,
     'The two eigenlines of the projective line each give a copy of the cubic’s rank-two block. Both copies pass the same exponent test.',
     'The product calculation starts at the small quantum point. The persistence argument keeps the two contributions when the parameters vary.','lem:special-projective-line'],
    ['ℙ⁴','Projective space gives zero',9,
     'All five eigenlines are simple. There is no rank-two block to count.',
     'A birational map would preserve the count. The stabilized cubic gives two and projective space gives zero, so the fourfold cannot be rational.','prop:atomic-lowdim']
  ];
  function diagram(i){
    step=i;
    const [label,,n,caption]=stages[i];
    plate(n);
    // Width denotes dimension, not numerical spacing of eigenvalues.
    const rows=i===2?[[1,1,1,1,1]]:Array.from({length:i+1},()=>[1,2,1]);
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    svg.setAttribute('viewBox','0 0 480 214');
    svg.setAttribute('role','img');
    svg.setAttribute('aria-label',label+' · '+caption);
    function draw(tag,attrs,content){
      const el=document.createElementNS(svg.namespaceURI,tag);
      for(const [k,v] of Object.entries(attrs))el.setAttribute(k,v);
      if(content)el.textContent=content;
      svg.append(el);
      return el;
    }
    rows.forEach((row,r)=>{
      let x=i===2?20:44;
      const y=rows.length===1?68:24+r*88;
      row.forEach(rank=>{
        const width=i===2?80:rank===2?188:92;
        draw('rect',{x,y,width,height:70,class:rank===2?'counted':'simple'});
        draw('text',{x:x+width/2,y:y+29,class:'rank'},'rank '+rank);
        const label=draw('text',{x:x+width/2,y:y+56},rank===2?'−⅙    −⅚':'—');
        if(rank===2)annotate?.(label,'R_X');
        x+=width+10;
      });
    });
    model.replaceChildren(svg);
    $('kind').textContent='Count = '+[1,2,0][i];
    annotate?.($('kind'),'I_{\\mathrm{exp}}');
    $('caption').textContent=caption;
    for(const [j,b] of [...choices.children].entries()){
      b.setAttribute('aria-pressed',i===j);
      text.children[j].open=i===j;
    }
  }
  function show(key,claim,node){
    $('guideTitle').textContent=key===firstKey?'One extra coordinate leaves the cubic threefold irrational':node.title;
    for(const link of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(link.hash==='#'+key)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current');
    }
    if(key==='prop:atomic-lowdim'){
      $('scope').append(' The index labels this a fragment. The published caution describes a conditional deduction from supplied center data.');
    }
    $('seeLean').href=url('lean/'+key);
    $('seeLean').textContent=claim.coverage==='fragment'?'Lean fragment ↓':'Conditional deduction in Lean ↓';
    $('status').textContent=node.number+' · '+claim.coverage.replaceAll('_',' ');
    choices.replaceChildren();text.replaceChildren();
    for(const key of ['symbol','form'])delete $('kind').dataset[key];
    $('kind').removeAttribute('aria-label');
    step=null;
    $('plateExpand').hidden=key===firstKey;
    if(key===firstKey){
      $('figtitle').textContent='Rank-two blocks';
      stages.forEach(([label,title,,caption,body,ref],i)=>{
        button(label,()=>diagram(i));
        const item=element('details',''),summary=element('summary',title);
        summary.onclick=e=>{e.preventDefault();diagram(i)};
        item.append(summary,element('p',body),jump('node/'+ref,nodes[ref].number+' · '+nodes[ref].title+' →'));
        text.append(item);
      });
      diagram(1);
    }else{
      $('figtitle').textContent='Related guide plate';
      button('← Previous',()=>browse(page-1));
      button('Return to plate',()=>browse(related[key]));
      button('Next →',()=>browse(page+1));
      browse(related[key]);
      text.append(element('h3',node.title),element('small','Scope of the formalization'),element('p',claim.scope));
      for(const ref of node.uses)text.append(jump('node/'+ref,nodes[ref].number+' · '+nodes[ref].title+' →'));
    }
  }
  return {show,identify(fn){annotate=fn},save:()=>({page,step}),restore:s=>s.step===null?browse(s.page):diagram(s.step)};
}
