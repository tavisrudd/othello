'use strict';
(()=>{
const desk=$('desk'), paper=$('paperText'), companion=$('companion'), scroller=$('compScroll');
const small=matchMedia('(max-width:720px)');
const headings=[...paper.querySelectorAll('h1,h2')];
const contexts=[...paper.querySelectorAll('[data-for],h1,h2')];
let pinned=false, current, mode='visual', restoreMode='visual', reference, pending=false;
const macros={'\\R':'\\mathbb{R}','\\C':'\\mathbb{C}','\\Z':'\\mathbb{Z}','\\one':'\\mathbf{1}',
  '\\diag':'\\operatorname{diag}','\\tr':'\\operatorname{tr}','\\supp':'\\operatorname{supp}',
  '\\M':'\\mathcal{M}','\\Q':'\\mathcal{Q}','\\D':'\\mathcal{D}','\\E':'\\mathcal{E}',
  '\\dd':'\\,\\mathrm{d}','\\dvol':'\\,\\mathrm{d}\\mathrm{vol}'};
const layouts=document.querySelectorAll('.layouts [data-layout]');
const actions=companion.querySelectorAll('[data-pane]');
// Retain the top paragraph through changes in line wrapping.
let place;
function remember(){
  if(!paper.clientWidth)return;
  const rect=paper.getBoundingClientRect();
  const top=rect.top+Math.min(40,rect.height/3);
  const el=document.elementFromPoint(rect.left+rect.width*.5,top)?.closest('p,h1,h2,h3,figure,li,.equation,[data-for]');
  if(el&&paper.contains(el))place={el,delta:el.getBoundingClientRect().top-rect.top};
}
function restore(){
  if(place&&paper.clientWidth)paper.scrollTop+=place.el.getBoundingClientRect().top-paper.getBoundingClientRect().top-place.delta;
}
function layout(which){
  remember();
  desk.dataset.layout=small.matches&&which==='side'?'stack':which;
  $('divider').setAttribute('aria-orientation',desk.dataset.layout==='stack'?'horizontal':'vertical');
  for(const btn of layouts)btn.setAttribute('aria-pressed',btn.dataset.layout===desk.dataset.layout);
  $('swap').hidden=['paper','notes'].includes(which);
  restore();
}
for(const btn of layouts)btn.onclick=()=>layout(btn.dataset.layout);
$('swap').onclick=()=>desk.classList.toggle('reverse');
small.addEventListener('change',()=>layout(desk.dataset.layout));
layout(small.matches?'stack':'side');
const bar=$('divider');
function divide(n){
  remember();
  const value=Math.max(25,Math.min(75,Math.round(n)));
  desk.style.setProperty('--split',value+'%');
  bar.setAttribute('aria-valuenow',value);
  restore();
}
bar.onpointerdown=e=>bar.setPointerCapture(e.pointerId);
bar.onpointermove=e=>{
  if(!bar.hasPointerCapture(e.pointerId))return;
  const r=desk.getBoundingClientRect();
  divide(100*(desk.dataset.layout==='stack'?(e.clientY-r.top)/r.height:(e.clientX-r.left)/r.width));
};
bar.ondblclick=()=>divide(50);
bar.onkeydown=e=>{
  if(!e.key.startsWith('Arrow'))return;
  e.preventDefault();
  divide(+bar.getAttribute('aria-valuenow')+(['ArrowUp','ArrowLeft'].includes(e.key)?-3:3));
};
function pin(on){
  pinned=on;
  $('lock').setAttribute('aria-pressed',on);
  $('lock').textContent=on?'Unpin':'Pin';
}
$('lock').onclick=()=>{pin(!pinned);if(!pinned)follow()};
function scrollToElement(box,target){
  box.scrollTop+=target.getBoundingClientRect().top-box.getBoundingClientRect().top-20;
}
function jumpPaper(id){
  const target=$(id);
  if(!target||!paper.contains(target))return;
  if(desk.dataset.layout==='notes')layout(small.matches?'stack':'side');
  scrollToElement(paper,target);
  const address=new URL(location.href);
  address.hash=id;
  history.replaceState(null,'',address);
  follow();
}
function pane(which){
  mode=which;
  if(which!=='ref')restoreMode=which;
  companion.dataset.pane=which;
  for(const btn of actions)btn.setAttribute('aria-pressed',btn.dataset.pane===which);
  scroller.scrollTop=0;
  if(which==='lean')terms();
  if(which==='links')index();
}
function select(id,which){
  const featured=Object.hasOwn(claims,id);
  if(featured&&chapter!==id.slice(4))show(id.slice(4));
  if(current!==id)highlight();
  if(current!==id||picked!==id){
    $('query').value='';
    inspect(id);
  }
  current=id;
  for(const el of contexts)el.classList.toggle('active',el.dataset.for===id);
  const n=nodes[id];
  $('locate').textContent=n.number+' · '+n.title;
  $('locate').title='Find this statement in the paper';
  $('fullProof').hidden=!featured;
  if(featured)$('fullProof').hash=chapter;
  for(const btn of actions)btn.hidden=!featured&&['visual','lean'].includes(btn.dataset.pane);
  pane(featured?which:'links');
}
$('locate').onclick=()=>jumpPaper(current);
function follow(){
  if(!paper.clientHeight)return;
  const top=paper.getBoundingClientRect().top+Math.min(125,paper.clientHeight*.29);
  const above=el=>el.getBoundingClientRect().top<=top;
  const h=headings.findLast(above)||headings[0];
  activeSection(h);
  if(pinned||mode==='ref')return;
  const context=contexts.findLast(above)||headings[0];
  let key=context.dataset.for;
  if(!key){
    if(['paper-start','sec:intro','sec:geometry'].includes(context.id))key='thm:graph';
    else if(context.id==='sec:bridge')key='thm:bridge';
    else key=contexts.slice(contexts.indexOf(context)+1).find(el=>el.dataset.for)?.dataset.for;
  }
  if(key&&key!==current)select(key,claims[key]&&mode==='links'?'visual':mode);
}
paper.onscroll=()=>{
  if(pending)return;
  pending=true;requestAnimationFrame(()=>{pending=false;follow()});
};
function excerpt(target){
  const id=target.id, copy=element('div','','citation-copy');
  const group=target.matches('h1,h2')?target.nextElementSibling:target;
  copy.append(...[...group.childNodes].map(el=>el.cloneNode(true)));
  for(const el of copy.querySelectorAll('[id]'))el.removeAttribute('id');
  const heading=target.matches('h1,h2')?target.textContent:id.startsWith('bib-')?'Reference '+(Array.from(target.parentNode.children).indexOf(target)+1):'From the paper';
  return {copy,heading};
}
function showReference(id){
  const target=$(id);
  if(!target||!paper.contains(target))return;
  reference=id;
  const box=$('citation'), {copy,heading}=excerpt(target);
  const go=element('button','Go to passage →');
  go.onclick=()=>{pane(restoreMode);jumpPaper(id)};
  const back=element('button','← Back to companion');
  back.onclick=()=>{pane(restoreMode);follow()};
  box.replaceChildren(back,element('h3',heading),copy,go);
  if(nodes[id]){
    const links=element('button','See connections →');
    links.onclick=()=>select(id,'links');
    box.append(links);
  }
  pane('ref');
}
for(const btn of actions)btn.onclick=()=>{
  const which=btn.dataset.pane;
  if(which==='ref')showReference(reference||current);
  else {pane(which);follow()}
};
function openResult(id,which){
  if(desk.dataset.layout==='paper')layout(small.matches?'stack':'side');
  pin(false);
  select(id,which);
  jumpPaper(id);
}
for(const el of paper.querySelectorAll('.statement')){
  const key=el.id;
  const row=element('div','','jumpbar');
  const opts=claims[key]?['visual','lean','links']:['links'];
  for(const type of opts){
    const title={visual:'Explore visually',lean:'Lean · '+nodes[key].coverage,links:'Connections'}[type];
    const btn=element('button',title);
    btn.onclick=()=>openResult(key,type);
    row.append(btn);
  }
  const proof=element('button','Proof ↓');
  proof.onclick=()=>jumpPaper('proof-'+key);
  row.append(proof);
  el.append(row);
}
const toc=$('toc'),contents=$('contents'),menu=$('sectionList'),peek=$('peek');
const mouse=matchMedia('(hover:hover) and (pointer:fine)');
let closeTimer,hoverTimer,previewTimer,previewLink;
function closeMenu(){
  clearTimeout(hoverTimer);clearTimeout(closeTimer);
  menu.hidden=true;
  contents.setAttribute('aria-expanded','false');
}
function openMenu(){
  clearTimeout(closeTimer);clearTimeout(hoverTimer);hidePreview();
  menu.hidden=false;
  contents.setAttribute('aria-expanded','true');
  const selected=menu.querySelector('[aria-current]');
  if(selected)menu.scrollTop=selected.offsetTop-menu.clientHeight/3;
}
for(const heading of headings){
  const link=jump(heading.id,heading.id==='paper-start'?'Title & abstract':heading.textContent);
  link.onclick=e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey)return;
    e.preventDefault();e.stopPropagation();closeMenu();
    if(mode==='ref')pane(restoreMode);
    contents.focus({preventScroll:true});
    jumpPaper(heading.id);
  };
  menu.append(link);
}
function activeSection(h){
  if(contents.dataset.key===h.id)return;
  contents.dataset.key=h.id;
  for(const link of menu.children){
    if(link.hash.slice(1)===h.id){
      link.setAttribute('aria-current','location');
      contents.textContent=link.textContent;
    }else link.removeAttribute('aria-current');
  }
}
toc.onpointerenter=e=>{
  clearTimeout(closeTimer);
  if(mouse.matches&&e.pointerType==='mouse'&&menu.hidden)hoverTimer=setTimeout(openMenu,120);
};
toc.onpointerleave=e=>{
  clearTimeout(hoverTimer);
  if(e.pointerType==='mouse'&&!menu.contains(document.activeElement))closeTimer=setTimeout(closeMenu,550);
};
contents.onclick=()=>menu.hidden?openMenu():closeMenu();
toc.onkeydown=e=>{
  if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return;
  e.preventDefault();
  if(menu.hidden)openMenu();
  const links=[...menu.children],i=links.indexOf(document.activeElement);
  const next=e.key==='Home'?links[0]:e.key==='End'?links.at(-1):i<0?menu.querySelector('[aria-current]'):links[(i+(e.key==='ArrowDown'?1:-1)+links.length)%links.length];
  next?.focus();
};
toc.onfocusout=e=>{if(!toc.contains(e.relatedTarget))closeMenu()};
document.addEventListener('pointerdown',e=>{
  if(!toc.contains(e.target))closeMenu();
  if(!peek.contains(e.target))hidePreview();
});
document.addEventListener('keydown',e=>{
  if(e.key!=='Escape')return;
  hidePreview();
  if(!menu.hidden){closeMenu();contents.focus({preventScroll:true})}
});
function hidePreview(){
  clearTimeout(previewTimer);
  previewLink?.removeAttribute('aria-describedby');
  previewLink=null;
  peek.hidden=true;
}
function preview(link){
  const target=$(link.hash.slice(1));
  if(!target||!paper.contains(target)||target.contains(link)||!menu.hidden)return;
  hidePreview();
  const {copy,heading}=excerpt(target);
  copy.inert=true;
  const label=target.classList.contains('equation')?'Equation '+target.lastElementChild.textContent:heading;
  peek.replaceChildren(element('small',label),copy);
  peek.hidden=false;peek.scrollTop=0;
  const r=link.getBoundingClientRect(),w=peek.offsetWidth,h=peek.offsetHeight;
  peek.style.left=Math.max(10,Math.min(r.left-22,innerWidth-w-10))+'px';
  peek.style.top=(r.bottom+h+18<innerHeight?r.bottom+8:Math.max(10,r.top-h-8))+'px';
  link.setAttribute('aria-describedby','peek');
  previewLink=link;
}
paper.addEventListener('pointerover',e=>{
  if(!mouse.matches||e.pointerType!=='mouse')return;
  const link=e.target.closest('a[data-ref]');
  if(!link||link===previewLink)return;
  clearTimeout(previewTimer);
  previewTimer=setTimeout(()=>preview(link),170);
});
function leavePreview(){
  clearTimeout(previewTimer);
  previewTimer=setTimeout(hidePreview,240);
}
paper.addEventListener('pointerout',e=>{if(e.target.closest('a[data-ref]'))leavePreview()});
peek.onpointerenter=()=>clearTimeout(previewTimer);
peek.onpointerleave=leavePreview;
paper.addEventListener('focusin',e=>{
  if(e.target.matches('a[data-ref]:focus-visible')&&mouse.matches)preview(e.target);
});
paper.addEventListener('focusout',hidePreview);
paper.addEventListener('scroll',hidePreview,true);
window.addEventListener('resize',hidePreview);
function binding(e){
  const link=e.target.closest('a');
  if(!link||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  hidePreview();
  if(!link.hash||link.origin!==location.origin||link.pathname!==location.pathname)return;
  e.preventDefault();
  const id=link.hash.slice(1);
  if($(id)&&paper.contains($(id))){
    if(link.closest('.statement h3')&&paper.contains(link))openResult(id,claims[id]?'visual':'links');
    else if(link.closest('.equation')&&paper.contains(link))jumpPaper(id);
    else{
      if(desk.dataset.layout==='paper')layout(small.matches?'stack':'side');
      showReference(id);
    }
    return;
  }
  const [type,key,name]=id.split('/');
  if(type==='lean'){
    if(key!==chapter)openResult('thm:'+key,'lean');
    $('term').value='';
    pane('lean');declaration(name);
    scrollToElement(scroller,$('signature'));
    if(name&&$('proof-'+current)){
      const passage=passages.get(name);
      highlight(passage);
      scrollToElement(paper,passage||$('proof-'+current));
    }
  }else if(type==='node'){
    if(nodes[key].page)openResult(key,'links');
    else {inspect(key);pane('links')}
    scrollToElement(scroller,$('map'));
  }else if(type==='graph'||type==='bridge')openResult('thm:'+type,'visual');
}
desk.addEventListener('click',binding);
// These are editorial correspondences with individual proof passages.
const passages=new Map();
function connect(key,position,title,name){
  const paragraph=$('proof-'+key).querySelectorAll(':scope > p')[position];
  const button=element('button',title+' · Lean ↗','lean-step');
  paragraph.after(button);
  passages.set(name,paragraph);
  button.onclick=()=>{
    if(desk.dataset.layout==='paper')layout(small.matches?'stack':'side');
    pin(false);select(key,'lean');declaration(name);scrollToElement(scroller,$('signature'));
    highlight(paragraph);
  };
}
function highlight(p){
  paper.querySelector('.focused')?.classList.remove('focused');
  p?.classList.add('focused');
}
connect('thm:graph',0,'Energy along the circle','phaseEnergy_quadratureCircle');
connect('thm:graph',1,'The rectangle argument','rectangleGroundState_onCircle');
connect('thm:bridge',0,'Squared coupling identity','switchedCoupling_cos_two_mul_sq');
const start=()=>jumpPaper(location.hash.slice(1)||'paper-start');
window.addEventListener('hashchange',start);
select('thm:graph','visual');
document.addEventListener('DOMContentLoaded',()=>{
  for(const heading of paper.querySelectorAll('.written h4')){
    const lead=heading.nextElementSibling;
    if(lead?.tagName==='P')lead.prepend(heading,' ');
  }
  renderMathInElement(paper,{macros,throwOnError:false,strict:false});
  renderMathInElement($('text'),{throwOnError:false});
  start();
  document.fonts.ready.then(()=>{
    // Only unbreakable runs wider than the available line need local scrolling.
    const runs=[...paper.querySelectorAll('.math.inline')].map(el=>({
      el,width:Math.max(...[...el.querySelectorAll('.katex-html>.base')].map(b=>b.offsetWidth))
    })).filter(item=>item.width>140);
    function fit(){
      const limits=runs.map(({el})=>el.parentElement.clientWidth || el.closest('[data-for],li,figure')?.clientWidth);
      runs.forEach(({el,width},i)=>el.classList.toggle('wide-inline',width+6>limits[i]));
    }
    fit();
    new ResizeObserver(fit).observe(paper);
    start();
  });
});
})();
