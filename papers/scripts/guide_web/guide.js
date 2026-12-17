'use strict';
const byId=id=>document.getElementById(id);
const plates=[...document.querySelectorAll('article.nativePlate')];
const select=byId('pages'),dialog=document.querySelector('dialog'),view=byId('zoom');
const theme=byId('theme');
function setTheme(name){
  document.documentElement.dataset.theme=name;
  theme.textContent=name==='carbon'?'Atlas':'Carbon';
}
setTheme(localStorage.theme||'atlas');
theme.onclick=()=>setTheme(theme.textContent.toLowerCase());
for(const [i,p] of plates.entries())select.add(new Option(i+1,i+1));
byId('count').textContent='/ '+plates.length;
// Clebsch uses Unicode for display equations and italics for code symbols.
// Only process marked math. Leave captions, prose terms and SVG labels intact.
function typesetSymbols(node){
  const source=node.textContent.trim();
  if(!source)return;
  const tex=source.replaceAll('𝒰','\\mathcal{U}').replaceAll('²','^2')
    .replaceAll('Σₖ≠ᵢ,ⱼ','\\sum_{k\\ne i,j}')
    .replace(/[₀-₉ᵢⱼₖ]+/gu,s=>'_{'+[...s].map(c=>'0123456789ijk'['₀₁₂₃₄₅₆₇₈₉ᵢⱼₖ'.indexOf(c)]).join('')+'}')
    .replaceAll('−','-').replaceAll('·','\\cdot ').replaceAll('⋯','\\cdots ')
    .replaceAll('⇔','\\iff ').replaceAll('≤','\\le ').replaceAll('∞','\\infty ');
  const span=document.createElement('span');
  span.className='formula inline';
  if(source.includes('=['))span.classList.add('coordinates');
  span.textContent=node.parentElement.matches('strong')?'\\boldsymbol{'+tex+'}':tex;
  node.replaceWith(span);
}
for(const eq of document.querySelectorAll('.nativePlate .equation')){
  for(const italic of eq.querySelectorAll('i'))italic.replaceWith(italic.textContent);
  eq.normalize();
  for(const part of [eq,...eq.querySelectorAll('strong')])
    for(const node of [...part.childNodes])if(node.nodeType===3)typesetSymbols(node);
}
for(const term of document.querySelectorAll('.nativePlate p:not(.equation) i')){
  if(!/^(H[cer]?|[cehrs])$/.test(term.textContent))continue;
  const tail=term.nextSibling;
  const sub=tail?.nodeType===3&&tail.data.match(/^[₀-₉ᵢⱼₖ]+/u);
  if(sub){
    term.firstChild.appendData(sub[0]);
    tail.deleteData(0,sub[0].length);
  }
  typesetSymbols(term.firstChild);
}
// Plain Unicode indexed variables also occur in the Clebsch prose.
for(const p of document.querySelectorAll('.nativePlate p:not(.equation,.closing)')){
  for(const node of [...p.childNodes]){
    if(node.nodeType!==3)continue;
    // Keep an indexed point and its projective coordinates in one math run.
    const chunks=node.data.split(/(3c≤30|c≤10|\b[A-Za-z][₀-₉ᵢⱼₖ]+(?:=\[[A-Za-z][₀-₉ᵢⱼₖ]+(?::[A-Za-z][₀-₉ᵢⱼₖ]+)+\])?)/u);
    if(chunks.length===1)continue;
    const parts=chunks.map(t=>document.createTextNode(t));
    node.replaceWith(...parts);
    for(let i=1;i<parts.length;i+=2)typesetSymbols(parts[i]);
  }
}
for(const cell of document.querySelectorAll('.nativePlate table:not(:has(.positive)) tr:not(:first-child) td'))
  typesetSymbols(cell.firstChild);
for(const el of document.querySelectorAll('.formula')){
  guideMath(el);
}
const closeDefinition=bindGuideSymbols();
function go(n){
  if(n>=1&&n<=plates.length)location.hash='plate-'+n;
}
function fitEquations(active){
  for(const display of active.querySelectorAll('.formula.display')){
    display.style.fontSize='';
    if(display.scrollWidth>display.clientWidth)
      display.style.fontSize=Math.max(.86,(display.clientWidth-2)/display.scrollWidth)+'em';
  }
}
function show(){
  closeDefinition();
  const active=plates.find(p=>'#plate-'+p.dataset.plate===location.hash)||plates[0];
  for(const p of plates)p.hidden=p!==active;
  const n=plates.indexOf(active)+1;
  if(!active.hasAttribute('data-fitted'))fitEquations(active);
  select.value=n;
  byId('prev').disabled=n===1;
  byId('next').disabled=n===plates.length;
  document.title=active.querySelector('h1').textContent;
  window.scrollTo(0,0);
}
select.onchange=()=>go(+select.value);
byId('prev').onclick=()=>go(+select.value-1);
byId('next').onclick=()=>go(+select.value+1);
window.onhashchange=show;
document.fonts.ready.then(show);
window.addEventListener('keydown',e=>{
  if(e.target.tagName==='SELECT'||e.altKey||e.ctrlKey||e.metaKey)return;
  if(dialog.open){
    const keys={'+':'more','=':'more','-':'less','0':'fit'};
    if(Object.hasOwn(keys,e.key)){
      e.preventDefault();
      byId(keys[e.key]).click();
    }
    return;
  }
  const direction={ArrowLeft:-1,ArrowRight:1,j:1,k:-1,' ':e.shiftKey?-1:1};
  if(!Object.hasOwn(direction,e.key))return;
  e.preventDefault();
  go(+select.value+direction[e.key]);
});
let origin,scale;
function zoom(n){
  const svg=view.firstElementChild;
  if(!svg)return;
  const box=svg.viewBox.baseVal;
  scale=Math.min(8,Math.max(1,n));
  svg.style.width=Math.floor(scale*Math.min(view.offsetWidth,view.offsetHeight*box.width/box.height))+'px';
  byId('less').disabled=scale===1;
  byId('more').disabled=scale===8;
  view.scrollLeft=(view.scrollWidth-view.clientWidth)/2;
  view.scrollTop=(view.scrollHeight-view.clientHeight)/2;
}
for(const button of document.querySelectorAll('.drawing')){
  button.onclick=()=>{
    origin=button;
    const svg=button.querySelector('svg');
    button.style.height=button.offsetHeight+'px';
    view.append(svg);
    byId('figureTitle').textContent='Plate '+select.value+' · Figure '+button.id.split('-').pop();
    dialog.showModal();zoom(1);
  };
}
byId('less').onclick=()=>zoom(scale/2);
byId('more').onclick=()=>zoom(scale*2);
byId('fit').onclick=()=>zoom(1);
byId('close').onclick=closeDiagram;
view.onclick=()=>zoom(scale===8?1:scale*2);
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
dialog.oncancel=e=>{e.preventDefault();closeDiagram()};
function closeDiagram(){
  dialog.close();
  const svg=view.firstElementChild;
  svg.style.removeProperty('width');origin.append(svg);
  origin.style.removeProperty('height');origin.focus({preventScroll:true});
};
new ResizeObserver(()=>{if(dialog.open)zoom(scale)}).observe(view);
show();

function choice(before,title,choices,change){
  const label=document.createElement('label'),control=document.createElement('select');
  label.className='operation';
  label.append(title+' ',control);
  for(const [key,name] of choices)control.add(new Option(name,key));
  control.onchange=()=>change(control.value);
  before.before(label);
  return control;
}
for(const plate of plates){
  const graph=plate.querySelector('[data-arc]')?.closest('button');
  if(graph){
    const arcs=[...graph.querySelectorAll('[data-arc]')];
    const pairs=[...new Set(arcs.map(el=>el.dataset.arc))].sort();
    const numeral='₀₁₂₃₄₅₆';
    const change=pair=>{
      for(const path of arcs){
        const active=path.dataset.arc===pair;
        path.style.stroke=active?'var(--rust)':'color-mix(in srgb,var(--blue) 40%,var(--paper))';
        path.style.strokeWidth=active?'1.79329':'.59776';
      }
    };
    choice(graph,'Highlight both arcs',pairs.map(k=>[k,'s'+numeral[k[0]]+' ↔ s'+numeral[k[1]]]),change);
  }
  const states=plate.querySelector('.pairs');
  if(states){
    const data=JSON.parse(states.content.textContent);
    const fields=plate.querySelectorAll('.drawing,.caption');
    const graph=plate.querySelector('[data-pair]').closest('button');
    const change=pair=>{
      control.value=pair;
      fields.forEach((el,i)=>{
        if(el.matches('.drawing'))el.innerHTML=data[pair][i];
        else if(el.textContent.trim()!==data[pair][i]&&!el.querySelector('i'))el.textContent=data[pair][i];
      });
    };
    const control=choice(graph,'Matching pair',Object.keys(data).sort().map(k=>[k,k]),change);
    graph.addEventListener('click',e=>{
      const pair=e.target.closest('[data-pair]')?.dataset.pair;
      if(pair){e.stopImmediatePropagation();change(pair)}
    },true);
  }
}
