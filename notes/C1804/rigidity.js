'use strict';
function createGuide($,element,jump,root){
  const model=$('model'),choices=$('choices'),caption=$('caption');
  const lessons={
    holes:[2,'Which directions require three errors?','Projective plane',
      'Each open square is a column of the parity-check matrix. Join the six columns in pairs. Each chord covers twelve directions, including its endpoints. Add the chords and watch which points remain.',
      'After all fifteen chords, the twelve rings left over satisfy XZ = Y². For this example they form a conic. The rigidity theorem goes further. If the missed points of any six-arc over 𝔽₁₁ lie on a conic, the arc is a Clebsch hexagon up to projectivity.',
      'prop:decoding-oracle'],
    decode:[1,'How many nearest words are there?','Syndrome direction',
      'A syndrome is the vector left by the parity check. Choose a dot, use the arrow keys or try the examples below. Each error vector shown produces the chosen syndrome. Subtract it from a received word with that syndrome to obtain a nearest codeword.',
      'A square needs one column. Every other covered point needs two, with a choice of one pair per chord through it. At a ring no pair works. Every triple is a basis, so all twenty triples give different nearest corrections.',
      'def:hexagon'],
    triples:[3,'Where do three chords meet?','Pairings of six',
      'A point outside the hexagon cannot be on two chords sharing a vertex. Three chords through one point therefore pair up all six vertices. Step through the fifteen pairings.',
      'Ten pairings give a common point. These ten Brianchon points define the Clebsch hexagon among six-arcs. In the chord-defect identity each contributes one, leaving 22 − 10 = 12 uncovered directions over 𝔽₁₁.',
      'thm:conference-two-graphs'],
    signs:[9,'Which signs survive switching?','Conference matrix',
      'Choose a triple of positions. Its three highlighted entries multiply to the sign of its support. Switch any position to negate its row and column. Either zero or two highlighted factors change.',
      'The twenty triples split into two classes of ten. Complementary triples have opposite signs. Negating the whole matrix exchanges the classes, so the decoder determines the partition without choosing a positive class.',
      'thm:rigidity']
  };
  // Columns in manuscript order. Normalize each direction at its first nonzero entry.
  const A=[[1,10,0],[1,9,1],[1,4,7],[1,8,5],[0,1,4],[1,1,7]];
  const seq=n=>Array.from({length:n},(_,i)=>i),ids=seq(6);
  const points=seq(133).map(i=>i<121?[1,i%11,Math.floor(i/11)]:i<132?[0,1,i-121]:[0,0,1]);
  const mod=x=>(x%11+11)%11;
  const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x].map(mod);
  const dot=(a,b)=>mod(a.reduce((v,x,i)=>v+x*b[i],0));
  const det=(a,b,c)=>dot(a,cross(b,c));
  const extend=t=>ids.filter(i=>i>t[t.length-1]).map(i=>[...t,i]);
  const pairs=ids.flatMap(i=>extend([i])),triples=pairs.flatMap(extend);
  const lines=pairs.map(([a,b])=>cross(A[a],A[b]));
  const incidence=points.map(p=>seq(15).filter(i=>!dot(lines[i],p)));
  const matchings=pairs.flatMap(([a,b],i)=>a?[]:pairs.flatMap(([c,d],j)=>{
    if(j<=i||!c||b===c||b===d)return [];
    const k=pairs.findIndex(edge=>edge.every(v=>![a,b,c,d].includes(v)));
    return k>j?[[i,j,k]]:[];
  }));
  const B=['0+++++','+0++--','++0-+-','++-0-+','+-+-0+','+--++0'];
  const initial=()=>({count:15,index:0,leader:0,pairing:1,triple:0,mask:0,global:1});
  let state,scene,identify;
  function symbol(label,form,scope){
    const el=element('span',label);identify?.(el,form,scope);return el;
  }
  function row(cls='r-result'){
    const div=element('div','',cls);model.append(div);return div;
  }
  function button(box,name,fn,on){
    const b=element('button',name);
    if(on!==undefined)b.setAttribute('aria-pressed',on);
    b.onclick=()=>{
      const focus=b.matches(':focus-visible');
      const buttons=()=>[...$('reader').querySelectorAll('#model button,#choices button')];
      const i=buttons().indexOf(b);fn();draw();
      if(focus)buttons()[i]?.focus({preventScroll:true});
    };
    box.append(b);return b;
  }
  function step(name,fn){button(choices,name,fn)}
  function canvas(title,plane=false){
    const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    svg.setAttribute('viewBox',plane?'0 0 312 286':'0 0 306 258');
    svg.setAttribute('role','img');svg.setAttribute('aria-label',title);
    if(plane)svg.classList.add('plane');
    if(scene==='decode'){
      svg.classList.add('selectable');
      svg.setAttribute('tabindex','0');
      svg.setAttribute('role','slider');
      svg.setAttribute('aria-label','Syndrome direction');
      svg.setAttribute('aria-valuemin','0');
      svg.setAttribute('aria-valuemax','132');
      svg.setAttribute('aria-valuenow',state.index);
      svg.setAttribute('aria-valuetext',points[state.index].join(' : '));
      svg.onkeydown=e=>{
        const shift={ArrowRight:1,ArrowLeft:-1,ArrowUp:1,ArrowDown:-1,
                     Home:-state.index,End:132-state.index}[e.key];
        if(shift===undefined)return;
        e.preventDefault();
        state.index=Math.max(0,Math.min(132,state.index+shift));state.leader=0;
        draw();model.querySelector('svg').focus({preventScroll:true});
      };
    }
    model.append(svg);
    return (tag,props,label='')=>{
      const el=document.createElementNS(svg.namespaceURI,tag);
      Object.entries(props).forEach(([key,v])=>el.setAttribute(key,v));
      el.textContent=label;svg.append(el);return el;
    };
  }
  const blue='var(--blue)',red='var(--rust)',ink='var(--ink)';
  function plane(){
    const decoding=scene==='decode', count=decoding?15:state.count;
    const mark=canvas('121 affine directions and 12 at infinity. Rings mark directions outside the chord cover.',true);
    const missing=incidence.filter(arr=>!arr.some(i=>i<count)).length;
    mark('text',{x:141,y:14},'X = 1');
    mark('text',{x:296,y:14},'X = 0');
    mark('path',{d:'M278 22V284',stroke:'var(--rule)'});
    points.forEach((p,i)=>{
      const x=i<121?21+i%11*24:296,y=i<121?32+Math.floor(i/11)*24:30+(i-121)*22;
      const hits=incidence[i],vertex=hits.length===5,covered=hits.some(j=>j<count);
      const last=!decoding&&hits.includes(count-1);
      if(vertex)mark('rect',{x:x-6,y:y-6,width:12,height:12,fill:'none',stroke:blue,'stroke-width':2});
      if(!vertex||last)mark('circle',{cx:x,cy:y,r:last?4:covered?2.6:5,
        fill:last?blue:covered?'var(--muted)':'none',stroke:covered?'none':red,'stroke-width':1.8});
      if(decoding&&i===state.index)mark('circle',{cx:x,cy:y,r:10,stroke:ink,fill:'none','stroke-width':1.5});
      const hit=mark('rect',{x:x-11,y:y-11,width:22,height:22,fill:'transparent','data-point':i});
      const tip=document.createElementNS(hit.namespaceURI,'title');
      tip.textContent='['+p.join(' : ')+']';hit.append(tip);
      if(decoding)hit.onclick=()=>{state.index=i;state.leader=0;draw()};
    });
    if(decoding){decoder();return}
    row().append(count+(count===1?' chord · ':' chords · ')+missing+' missed directions');
    if(count===15)row().append('|',symbol('U(A)','\\cU(A)','paper-start'),'| = 12');
    for(const n of [1,5,10,15])button(choices,String(n),()=>state.count=n,n===count);
    step('Next chord',()=>state.count=count%15+1);
    caption.textContent='The latest chord joins columns '+pairs[count-1].join(' and ')+'. Its points are blue. The grid lists [1 : Y : Z] with Z increasing downwards. The right strip lists [0 : 1 : Z] and [0 : 0 : 1]. Finite lines can wrap across rows.';
  }
  function decoder(){
    const i=state.index,s=points[i],hits=incidence[i];
    const choicesOfSupport=hits.length===5?[[A.findIndex(v=>v.every((a,k)=>a===s[k]))]]:
      hits.length?hits.map(j=>pairs[j]):triples;
    const support=choicesOfSupport[state.leader];
    // Extend a support to a basis. Cramer's rule gives zero on the added columns.
    const basis=[...support,...ids.filter(k=>!support.includes(k))].slice(0,3);
    const columns=basis.map(k=>A[k]);
    const inv=seq(11).find(x=>mod(x*det(...columns))===1);
    const e=ids.map(k=>basis.includes(k)?mod(inv*det(...basis.map(j=>j===k?s:A[j]))):0);
    row().append(symbol('s','s','sec:intro'),' = ('+s.join(', ')+') · ',symbol('w(s)','w(s)','sec:intro'),' = '+support.length);
    row('coordinate').textContent='e = ('+e.join(', ')+')';
    const n=choicesOfSupport.length;
    row().textContent='Nearest error '+(state.leader+1)+' of '+n;
    for(const [size,label] of [[5,'Vertex'],[1,'One chord'],[2,'Two'],[3,'Three'],[0,'Deep hole']]){
      button(choices,label,()=>{
        do state.index=(state.index+1)%133;while(incidence[state.index].length!==size);
        state.leader=0;
      },size===hits.length);
    }
    if(n>1)step('Next error',()=>state.leader=(state.leader+1)%n);
    caption.textContent='The nonzero entries select column'+(support.length===1?' ':'s ')+support.join(', ')+'. Their weighted sum equals s modulo 11. The strip on the right contains the twelve directions with X = 0.';
  }
  function triplesView(){
    const k=state.pairing,edges=matchings[k];
    const mark=canvas('Six coordinates arranged schematically in a circle. The finite-plane intersection test appears below.');
    const xy=ids.map(i=>[153+102*Math.sin(Math.PI*i/3),129-102*Math.cos(Math.PI*i/3)]);
    edges.forEach((j,h)=>{
      const [a,b]=pairs[j], [x1,y1]=xy[a],[x2,y2]=xy[b];
      mark('line',{x1,x2,y1,y2,stroke:[blue,red,ink][h],'stroke-dasharray':['none','9 5','3 4'][h],'stroke-width':3});
    });
    xy.forEach(([x,y],i)=>{
      mark('circle',{cx:x,cy:y,r:16,fill:'var(--paper)',stroke:blue});
      mark('text',{x,y:y+6},i);
    });
    const [a,b,c]=edges.map(j=>lines[j]);
    const p=points.find(v=>!dot(v,a)&&!dot(v,b));
    const test=dot(c,p);
    row().textContent=edges.map(j=>pairs[j].join('')).join('  ·  ');
    row().textContent='First two meet at ['+p.join(' : ')+']';
    row('coordinate').textContent='Third line at this point = '+test;
    row().append('Pairing '+(k+1)+' / 15 · ',test?'three intersections':'one triple point');
    step('Previous',()=>state.pairing=(k+14)%15);
    step('Next pairing',()=>state.pairing=(k+1)%15);
    caption.textContent='The circle shows the pairing only. The first two lines are solid and dashed. Evaluate the third line modulo 11 using the cross product of its columns. Zero means all three meet. Across the fifteen pairings, ten give zero.';
  }
  function signs(){
    const t=triples[state.triple],other=ids.filter(i=>!t.includes(i));
    const sign=(i,j)=>i===j?0:(B[i][j]==='+'?1:-1)*state.global*
      ((state.mask>>i&1)===(state.mask>>j&1)?1:-1);
    const pm=x=>x>0?'+':x<0?'−':'0';
    const grid=row('matrix');
    for(const i of ids)for(const j of ids){
      const active=t.includes(i)&&t[(t.indexOf(i)+1)%3]===j;
      grid.append(element('span',pm(sign(i,j)),active?'selected':''));
    }
    const switches=row('r-switch');
    for(const i of ids)button(switches,i+'',()=>state.mask^=1<<i,Boolean(state.mask>>i&1));
    for(const [a,b,c] of [t,other]){
      const factors=[sign(a,b),sign(b,c),sign(c,a)];
      row().append(symbol('c','c_{ijk}','paper-start'),element('sub',''+a+b+c),
        ' = '+factors.map(v=>'('+pm(v)+'1)').join(' ')+' = '+pm(factors.reduce((x,y)=>x*y))+'1');
    }
    step('Next triple',()=>state.triple=(state.triple+1)%20);
    step('Negate matrix',()=>state.global*=-1);
    caption.replaceChildren('The six buttons switch positions 0 through 5 in ',symbol('B','B','paper-start'),
      '. The second product uses the complementary triple. The starting matrix is the paper’s displayed representative.');
  }
  function draw(){
    if(!scene)return;
    model.replaceChildren();choices.replaceChildren();
    ({holes:plane,decode:plane,triples:triplesView,signs})[scene]();
    step('Reset',()=>state=initial());
  }
  function show(key,claim,node){
    scene=profile.visuals[key];state=initial();
    $('number').textContent=node.number;
    $('page').href=pdf(node.page);$('page').textContent='Paper · p. '+node.page+' ↗';
    $('seeLean').hidden=!claim;
    if(claim){
      $('seeLean').href=url('lean/'+key);
      $('seeLean').textContent='Lean · '+claim.coverage.replaceAll('_',' ')+' ↓';
    }
    for(const a of root.querySelectorAll('.chapters a:not(#indexLink)')){
      if(scene&&profile.visuals[a.hash.slice(1)]===scene)a.setAttribute('aria-current','page');
      else a.removeAttribute('aria-current');
    }
    $('plate').hidden=!scene;
    model.closest('figure').hidden=!scene;
    if(!scene){
      $('guideTitle').textContent=node.title;
      $('text').replaceChildren(element('h3',node.title),element('p',claim.scope));
      return;
    }
    const [plate,title,heading,intro,lesson,next]=lessons[scene];
    $('guideTitle').textContent=title;$('figtitle').textContent=heading;$('kind').textContent='exact example';
    $('plate').href=doc+'visual_proof/guide.pdf#page='+(plate+1);
    $('plate').textContent='Visual guide · plate '+plate+' ↗';
    $('text').replaceChildren(element('h3',title),element('p',intro),element('p',lesson),
      jump(next,lessons[profile.visuals[next]][1]+' →'));
    draw();
  }
  return {show,identify(fn){identify=fn},save:()=>({...state}),restore(s){state={...s};draw()}};
}
