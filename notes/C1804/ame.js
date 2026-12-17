'use strict';
// Each pane owns a separate model. Only update the output while dragging.
function createGuide($,element,jump,root){
  const model=$('model'),choices=$('choices'),text=$('text');
  let scene,state,annotate,update;
  const lessons={
    round:[3,'Within distance ¼, an exact Clifford conversion exists','One rotated qutrit','exact example',
      'Give the first level of one qutrit a phase θ. Its marginal is maximally mixed, so the overlap with the original state has magnitude |2 + exp(iθ)| / 3.',
      'Here the identity is an exact Clifford correction at every angle. The theorem goes further. Within distance ¼ it guarantees an exact conversion even for two different stabilizer AME states, regardless of dimension or party count.'],
    cut:[1,'Every pair of sites is maximally mixed','Four qutrits','exact state',
      'Each of the nine terms has amplitude ⅓ and labels (x, y, x + y, x + 2y) modulo three. Choose a pair of sites. Each possible pair of values selects exactly one term.',
      'The complementary pair also distinguishes all nine terms. Tracing it out kills every cross term, leaving equal weights of 1/9. This verifies maximal mixing. The proposition then uses the stabilizer structure to recover all nine Weyl labels at each site of a triple.'],
    match:[2,'The two largest atoms must pair up','Independent labels','probability model',
      'Each cell is a product of the row and column probabilities. The outlined cells form the graph of a bijection. Its mass cannot exceed the largest probability in either margin.',
      'The proof gives graph mass at least 49/64. Both largest atoms must exceed ¾, so their joint mass exceeds 9/16. It cannot fit outside the graph. The example isolates this probability argument using three bins.'],
    encoder:[4,'Small average leakage bounds the error on every input','Error on every input','upper bound',
      'Average leakage measures how much of the maximally mixed input misses the target code. The polar factor converts this average into a bound on the distance between Choi states.',
      'For stabilizer AME encoders, leakage at most 1/32 puts that distance within ¼. After Clifford rounding, the compression argument bounds the operator error on every encoded input. The estimate is stronger from five outputs onward.'],
    path:[5,'Paths between distinct exact physical rays must leak','Two competing rates','analytic bound',
      'Translate the first endpoint to the identity. The mean trace defect starts at zero and ends at least at m/(2m−1), above ½. Continuity forces the path to cross every value in between.',
      'At radius two, the two lines meet at a = ⅕. Their common value is ⅘, giving the exponential base 16/25 after squaring. The peak bound also uses a separate radius for m = 2. It applies to any AME Choi state.'],
    components:[6,'Low-leakage paths preserve the rounded physical ray','Two rounded gates','logical alternatives',
      'For stabilizer AME encoders, round each endpoint of leakage at most 1/32 to an exact physical conversion. The two short rounding paths stay below ¼.',
      'With the same physical ray the paths can meet. With different rays, a low-leakage connection would join distinct exact endpoints below their compulsory peak. Agreement on the logical action alone does not suffice.']
  };
  const keys=Object.keys(profile.visuals);
  function symbol(label,form,scope){
    const el=element('span',label);annotate?.(el,form,scope);return el;
  }
  function range(name,label,min,max,step,token){
    const line=element('label','','ame-range'),input=element('input',''),out=element('output','');
    Object.assign(input,{type:'range',min,max,step,value:state[name]});
    input.setAttribute('aria-label',label);
    input.oninput=()=>{state[name]=+input.value;update()};
    line.append(token||label,input,out);choices.append(line);
    return out;
  }
  function button(box,label,fn){
    const b=element('button',label);b.onclick=()=>{fn();update()};box.append(b);return b;
  }
  function figure(title){
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    svg.setAttribute('viewBox','0 0 420 214');svg.setAttribute('aria-label',title);svg.setAttribute('role','img');
    model.append(svg);
    return (tag,attrs,label='')=>{
      const e=document.createElementNS(svg.namespaceURI,tag);
      for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);
      e.textContent=label;svg.append(e);return e;
    };
  }
  function line(draw,x1,y1,x2,y2,cls='rule'){
    return draw('line',{x1,y1,x2,y2,class:cls});
  }
  function result(){
    const el=element('div','','ame-result');model.append(el);return el;
  }
  function round(){
    const draw=figure('Two unit phases fixed, one rotated. The resultant divided by three is the state overlap.');
    const cx=104,cy=103,r=79;
    draw('circle',{cx,cy,r,class:'rule'});
    line(draw,cx-r,cy,cx+r,cy);line(draw,cx,cy-r,cx,cy+r);
    line(draw,cx,cy,cx+r,cy,'blue');
    const hand=line(draw,cx,cy,cx,cy,'rust');
    const tip=draw('circle',{r:5,class:'point'});
    draw('text',{x:104,y:207},'Phase of level 0');
    draw('text',{x:307,y:50},'Ray distance');
    const value=draw('text',{x:307,y:93,class:'value'});
    line(draw,220,122,394,122,'base');
    const bar=line(draw,220,122,220,122,'fill');
    line(draw,292.5,106,292.5,138,'rust');
    draw('text',{x:292.5,y:162},'¼');
    const out=range('angle','Phase angle',0,75,1,'θ');
    const note=result();
    update=()=>{
      const t=state.angle*Math.PI/180,x=cx+r*Math.cos(t),y=cy-r*Math.sin(t);
      hand.setAttribute('x2',x);hand.setAttribute('y2',y);tip.setAttribute('cx',x);tip.setAttribute('cy',y);
      const e=Math.sqrt(2-2*Math.hypot(2+Math.cos(t),Math.sin(t))/3);
      out.value=state.angle+'°';value.textContent='ε = '+e.toFixed(3);
      bar.setAttribute('x2',220+174*e/.6);
      note.textContent=e<=.25?'Within the guarantee':'Beyond the sufficient threshold';
      $('caption').textContent=e<=.25?'The squared correction here is '+(e*e).toFixed(4)+'. The theorem allows up to '+(4*e*e/3).toFixed(4)+'.':'The bound no longer decides the question. An exact correction still exists in this example.';
    };
  }
  const words=Array.from({length:9},(_,i)=>{const x=Math.floor(i/3),y=i%3;return [x,y,(x+y)%3,(x+2*y)%3]});
  function cut(){
    const names=['x','y','x + y','x + 2y'];
    const tabs=element('div','','ame-sites');model.append(tabs);
    const sites=names.map((name,i)=>button(tabs,name,()=>{
      if(!state.sites.includes(i))state.sites=[state.sites[1],i];
    }));
    const grid=element('div','','ame-grid');model.append(grid);
    const cells=words.map((_,i)=>button(grid,'',()=>state.cell=i));
    const answer=result();
    button(choices,'Next cut',()=>{
      const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
      state.sites=pairs[(pairs.findIndex(p=>p.every(i=>state.sites.includes(i)))+1)%6];
    });
    update=()=>{
      const [i,j]=[...state.sites].sort();
      sites.forEach((el,k)=>el.setAttribute('aria-pressed',state.sites.includes(k)));
      const ordered=words.slice().sort((a,b)=>3*(a[i]-b[i])+a[j]-b[j]);
      cells.forEach((el,k)=>{
        const w=ordered[k];
        el.setAttribute('aria-pressed',k===state.cell);
        el.replaceChildren(...w.map((n,t)=>element('span',n,state.sites.includes(t)?'observed':'')));
      });
      const w=ordered[state.cell];
      answer.textContent=names[i]+' = '+w[i]+' ,   '+names[j]+' = '+w[j]+'   →   |'+w.join('')+'⟩';
      $('caption').textContent='Rows give '+names[i]+', columns give '+names[j]+'. Select a cell to recover the whole term. Choose an unmarked site to change the pair.';
    };
  }
  function match(){
    const grid=element('div','','ame-mass');model.append(grid);
    const cells=Array.from({length:16},()=>element('span',''));grid.append(...cells);
    const answer=result(),out=range('mass','Largest atom',50,100,1);
    const b=button(choices,'',()=>state.shift=1-state.shift);
    update=()=>{
      const p=state.mass/100,v=[p,(1-p)/2,(1-p)/2];
      out.value=state.mass+'%';b.textContent=state.shift?'Match the modes':'Shift the matching';
      let sum=0;
      for(let i=0;i<3;i++){
        cells[i+1].textContent=cells[(i+1)*4].textContent=v[i].toFixed(3);
        for(let j=0;j<3;j++){
          const cell=cells[(i+1)*4+j+1],weight=v[i]*v[j],on=(i+state.shift)%3===j;
          cell.className=on?'hit':'miss';cell.style.setProperty('--mass',100*weight+'%');
          cell.textContent=weight.toFixed(3);if(on)sum+=weight;
        }
      }
      answer.textContent='Matched mass   '+sum.toFixed(4)+(sum>.75?' > ':' ≤ ')+'0.75';
      $('caption').textContent=state.shift?'The heaviest cell is excluded. The matching cannot carry more than three quarters.':sum>.75?'The heaviest row and column meet on the matching. Try shifting the matching by one column.':'The modes agree here, but the mass is too small to invoke the implication.';
    };
  }
  function encoder(){
    const draw=figure('Uniform upper bounds on operator error for three outputs and for five or more outputs');
    const bars=['3 outputs','5 or more outputs'].map((label,i)=>{
      const y=63+i*99;
      draw('text',{x:20,y:y-24,'text-anchor':'start'},label);
      line(draw,20,y,398,y,'base');
      return [line(draw,20,y,20,y,i?'fill':'warm'),draw('text',{x:398,y:y-24,'text-anchor':'end'})];
    });
    const out=range('leak','Average leakage',0,32,1,symbol('ℓ','\\ell','cor:uniform-encoder'));
    update=()=>{
      const ell=state.leak/1024;out.value=(100*ell).toFixed(2)+'%';
      bars.forEach(([bar,value],i)=>{
        const t=Math.PI*Math.sqrt(2*ell/(i?3:1));
        bar.setAttribute('x2',20+378*t);value.textContent=t.toFixed(3);
      });
      $('caption').textContent='Both bars use a scale from 0 to 1. The Choi distance is at most '+Math.sqrt(2*ell).toFixed(3)+'. The right end of the slider is leakage 1/32.';
    };
  }
  function path(){
    const draw=figure('The decreasing and increasing factors meet at mean trace defect one fifth.');
    const X=a=>36+690*a,Y=b=>184-180*(b-.4);
    line(draw,X(0),Y(.4),X(.5),Y(.4));line(draw,X(0),Y(.4),X(0),Y(1.3));
    line(draw,X(0),Y(1),X(.5),Y(.5),'blue');line(draw,X(0),Y(.5),X(.5),Y(1.25),'rust');
    for(const [a,t] of [[0,'0'],[.2,'⅕'],[.5,'½']])draw('text',{x:X(a),y:207},t);
    draw('text',{x:306,y:33,class:'red-label'},'(1 + 3a) / 2');
    draw('text',{x:304,y:169,class:'blue-label'},'1 − a');
    const here=line(draw,0,Y(.4),0,Y(1.3),'marker');
    const dots=['blue-dot','point'].map(cls=>draw('circle',{class:cls,r:5}));
    const resultLine=result(),aOut=range('cross','Mean trace defect',0,50,1,symbol('a','a(U)','sec:paths'));
    const mOut=range('half','Half the party count',2,15,1,symbol('m','m','sec:paths'));
    button(choices,'Balance at ⅕',()=>state.cross=20);
    update=()=>{
      const a=state.cross/100,m=state.half,values=[1-a,(1+3*a)/2];
      aOut.value=a.toFixed(2);mOut.value=m;
      here.setAttribute('x1',X(a));here.setAttribute('x2',X(a));
      dots.forEach((dot,i)=>{dot.setAttribute('cx',X(a));dot.setAttribute('cy',Y(values[i]))});
      resultLine.textContent='Squared factors   '+values.map(v=>(v*v).toFixed(3)).join('   ·   ');
      const bound=Math.max(.25,1-55/24*(16/25)**m);
      $('caption').textContent='For '+(2*m-1)+' outputs the guaranteed peak leakage is at least '+(Math.floor(bound*1000)/10).toFixed(1)+'%. This bound uses the compulsory crossing, regardless of the selected point.';
    };
  }
  function components(){
    const draw=figure('The alternatives for paths joining gates after rounding');
    line(draw,42,176,380,176);line(draw,42,110,380,110,'threshold');
    draw('text',{x:20,y:116},'¼');draw('text',{x:20,y:182},'0');
    const curve=draw('path',{class:'blue'});
    for(const x of [55,365])draw('circle',{cx:x,cy:169,r:5,class:'blue-dot'});
    const out=result(),same=button(choices,'Same ray',()=>state.same=true),distinct=button(choices,'Different rays',()=>state.same=false);
    update=()=>{
      same.setAttribute('aria-pressed',state.same);distinct.setAttribute('aria-pressed',!state.same);
      curve.setAttribute('d',state.same?'M55 169 Q135 126 210 176 Q270 128 365 169':'M55 169 Q125 -20 212 70 Q300 155 365 169');
      out.textContent=state.same?'A path exists below ¼':'Every path reaches at least ¼';
      $('caption').textContent='Schematic leakage, with endpoints at or below 1/32. The dashed line is the strict ceiling of ¼. The path shape is illustrative.';
    };
  }
  function show(key,claim,node){
    scene=profile.visuals[key];
    model.replaceChildren();choices.replaceChildren();text.replaceChildren();
    $('seeLean').hidden=!claim;
    if(claim){
      $('seeLean').href=url('lean/'+key);
      $('seeLean').textContent='Lean · '+claim.coverage+' ↓';
      $('status').textContent=node.number+' · '+claim.coverage.replaceAll('_',' ');
    }
    for(const a of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(a.hash==='#'+key)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
    }
    state={angle:25,sites:[0,1],cell:1,mass:90,shift:0,leak:32,cross:20,half:4,same:false};
    const plate=$('plate');
    plate.hidden=!scene;
    $('model').closest('figure').hidden=!scene;
    if(!scene){
      $('guideTitle').textContent=node.title;
      text.append(element('h3',node.title),element('p',claim.scope));
      update=()=>{};return;
    }
    const [page,title,figtitle,kind,intro,lesson]=lessons[scene];
    $('guideTitle').textContent=title;$('figtitle').textContent=figtitle;$('kind').textContent=kind;
    plate.href=doc+'visual_proof/guide.pdf#page='+(page+1);
    plate.textContent='Visual guide · plate '+page+' ↗';
    const next=keys[(keys.indexOf(key)+1)%keys.length];
    text.append(element('h3',title),element('p',intro),element('p',lesson),jump(next,lessons[profile.visuals[next]][1]+' →'));
    ({round,cut,match,encoder,path,components})[scene]();update();
  }
  return {show,identify(fn){annotate=fn},save:()=>({...state}),restore(s){Object.assign(state,s);update()}};
}
