// Guide spellings are explicitly scoped to a plate or one of its columns.
const notation=JSON.parse(document.getElementById('notation').textContent);
const guideSymbols=[];
for(const [scope,bindings] of Object.entries(notation.plates||{}))
  for(const [form,entry] of Object.entries(bindings))
    guideSymbols.push({scope,form,entry,id:guideSymbols.length});

function guideMath(el){
  const plate=el.closest('article').dataset.plate;
  const section=el.closest('section');
  const panel=section?plate+'.'+(section.previousElementSibling?2:1):null;
  const scope=new Map();
  const block=el.closest('p,h2,table');
  const index=section&&block?[...section.querySelectorAll('p,h2,table')].indexOf(block)+1:0;
  for(const key of [plate,panel,index?panel+'.'+index:null])
    for(const item of guideSymbols)
      if(item.scope===key)scope.set(item.form,item.id);
  const forms=[...scope.keys()].sort((a,b)=>b.length-a.length);
  const input=el.textContent;
  let tex='';
  for(let i=0;i<input.length;){
    const rest=input.slice(i);
    const word=rest.match(/^[A-Za-z]+/)?.[0];
    const form=forms.find(f=>{
      if(!rest.startsWith(f)||input[i-1]==='_')return false;
      const after=rest[f.length]||'';
      if(after==='_')return false;
      if(/[A-Za-z]$/.test(f)&&/[A-Za-z]/.test(after))
        return f.length===1&&word&&[...word].every(c=>scope.has(c));
      return true;
    });
    if(form){
      const power=form.includes('_')?rest.slice(form.length).match(/^\^(?:\{[^{}]*\}|[0-9])/)?.[0]||'':'';
      tex+='{\\htmlData{symbol='+scope.get(form)+'}{'+form+power+'}}';
      i+=form.length+power.length;
    }else{
      const token=rest.match(/^\\(?:begin|end|text|operatorname|mathrm|mathbb|mathcal|mathsf|mathbf|mathfrak)(?:\{[^{}]*\}|\s+[A-Za-z])|^\\[a-zA-Z]+|^_\{[A-Za-z0-9]+\}|^_[a-zA-Z0-9]|^[a-zA-Z]+/)?.[0]||rest[0];
      tex+=token;i+=token.length;
    }
  }
  katex.render(tex,el,{throwOnError:false,displayMode:el.classList.contains('display'),
    macros:{'\\s':'\\mathsf{s}'},strict:false,
    trust:ctx=>ctx.command==='\\htmlData'&&Object.keys(ctx.attributes).length===1&&
      /^\d+$/.test(ctx.attributes['data-symbol'])&&!!guideSymbols[ctx.attributes['data-symbol']]});
}

function bindGuideSymbols(){
  const card=document.createElement('aside');
  card.id='symbolCard';
  card.hidden=true;
  card.setAttribute('aria-label','Symbol definition');
  document.body.append(card);
  const macros={'\\Q':'\\mathcal{Q}',...notation.macros};
  let current,pinned=false,leave;
  function close(){
    clearTimeout(leave);
    current?.removeAttribute('aria-describedby');
    current=null;pinned=false;card.hidden=true;
  }
  function later(){if(!pinned)leave=setTimeout(close,220)}
  function math(parent,tex,options=macros){
    const span=document.createElement('span');
    katex.render(tex,span,{throwOnError:false,macros:{...options}});
    parent.append(span);
  }
  function line(tag,text){
    const el=document.createElement(tag);
    text.split('$').forEach((s,i)=>i%2?math(el,s):el.append(s));
    card.append(el);
    return el;
  }
  function reveal(target,pin=false){
    if(pinned&&!pin)return;
    close();
    const {entry,form,scope}=guideSymbols[target.dataset.symbol];
    current=target;pinned=pin;
    target.setAttribute('aria-describedby',card.id);
    card.replaceChildren();
    const dismiss=document.createElement('button');
    dismiss.textContent='×';dismiss.setAttribute('aria-label','Close definition');
    dismiss.onclick=close;
    card.append(dismiss);
    const heading=line('h3','');
    math(heading,form,{'\\s':'\\mathsf{s}'});
    heading.append('  '+entry.title);
    line('p',entry.meaning);
    if(entry.limits)line('p',entry.limits);
    if(entry.source){
      const link=line('a',entry.origin+' ↗');
      link.href='https://tavisrudd.github.io/math-papers-summary/paper/'+notation.slug+'/read/#'+entry.source;
      link.target='_blank';link.rel='noopener';
    }else line('small','Guide · plate '+scope.split('.')[0]);
    card.hidden=false;
    const r=target.getBoundingClientRect();
    card.style.left=Math.max(8,Math.min(innerWidth-card.offsetWidth-12,r.left-15))+'px';
    const top=r.bottom+card.offsetHeight+16<innerHeight?r.bottom+7:r.top-card.offsetHeight-7;
    card.style.top=Math.max(8,Math.min(innerHeight-card.offsetHeight-8,top))+'px';
  }
  for(const target of document.querySelectorAll('.katex-html [data-symbol]')){
    const item=guideSymbols[target.dataset.symbol];
    target.tabIndex=0;
    target.setAttribute('aria-label',item.entry.title);
    target.onpointerenter=e=>{if(e.pointerType==='mouse')reveal(target)};
    target.onpointerleave=later;
    target.onfocus=()=>reveal(target);
    target.onblur=later;
    target.onclick=()=>pinned&&target===current?close():reveal(target,true);
    target.onkeydown=e=>{
      if(e.key==='Enter'){e.preventDefault();target.click()}
    };
  }
  card.onpointerenter=()=>clearTimeout(leave);
  card.onpointerleave=later;
  document.addEventListener('pointerdown',e=>{
    if(!card.contains(e.target)&&!current?.contains(e.target))close();
  },true);
  window.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&current){e.stopImmediatePropagation();e.preventDefault();close()}
  },true);
  window.addEventListener('scroll',close);
  window.addEventListener('resize',()=>{
    if(current&&pinned)reveal(current,true);
    else close();
  });
  return close;
}
