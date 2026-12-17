'use strict';
function createGuide($,element,jump,root){
  const model=$('model'),choices=$('choices'),caption=$('caption');
  const lessons={
    holes:[2,'The fifteen chords miss twelve points on a conic','Projective plane',
      'Each numbered point is a column of the parity-check matrix. The hexagon shows which positions are paired. Join the six columns in pairs. Each chord covers twelve directions, including its endpoints. Add the chords and watch which points remain.',
      'After all fifteen chords, the twelve rings left over satisfy XZ = Y². For this example they form a conic. The rigidity theorem goes further. If the missed points of any six-arc over 𝔽₁₁ lie on a conic, the arc is a Clebsch hexagon up to projectivity.',
      'prop:decoding-oracle'],
    decode:[1,'Each deep hole has twenty nearest codewords','Syndrome direction',
      'A syndrome is the vector left by the parity check. Choose a dot, use the arrow keys or try the examples below. The six columns show a received word above a nearest codeword. Cycle through the corrections to see which positions change.',
      'A numbered point needs one column. Every other covered point needs two, with a choice of one pair per chord through it. At a ring no pair works. Every triple is a basis, so all twenty triples give different nearest corrections.',
      'def:hexagon'],
    triples:[3,'Ten of the fifteen pairings give concurrent chords','Pairings of six',
      'A point outside the hexagon cannot be on two chords sharing a vertex. Three chords through one point therefore pair up all six vertices. Step through the fifteen pairings.',
      'Ten pairings give a common point. These ten Brianchon points define the Clebsch hexagon among six-arcs. In the chord-defect identity each contributes one, leaving 22 − 10 = 12 uncovered directions over 𝔽₁₁.',
      'thm:conference-two-graphs'],
    signs:[9,'Switching preserves the sign of every triple','Conference matrix',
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
  const initial=()=>({inspect:false,count:15,index:0,leader:0,pairing:1,triple:0,mask:0,global:1});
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
    if(plane&&(scene==='decode'||state.inspect)){
      svg.classList.add('selectable');
      svg.setAttribute('tabindex','0');
      svg.setAttribute('role','slider');
      svg.setAttribute('aria-label','Syndrome direction');
      svg.setAttribute('aria-valuemin','0');
      svg.setAttribute('aria-valuemax','132');
      svg.setAttribute('aria-valuenow',state.index);
      svg.setAttribute('aria-valuetext',points[state.index].join(' : '));
      svg.onkeydown=e=>{
        const shift={ArrowRight:1,ArrowLeft:-1,ArrowUp:11,ArrowDown:-11,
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
  function hexagon(box,count,support){
    const edge=pairs[count-1],active=support||edge||[];
    const xy=ids.map(i=>[92+68*Math.sin(Math.PI*i/3),92-68*Math.cos(Math.PI*i/3)]);
    const mark=canvas('The six column indices. Highlighted positions '+active.join(', '));
    const svg=model.lastElementChild;
    svg.setAttribute('viewBox','0 0 184 184');
    box.append(svg);
    mark('circle',{cx:92,cy:92,r:68,stroke:'var(--rule)',fill:'none'});
    pairs.slice(0,count).forEach(([i,j],k)=>{
      const strong=support?active.length===2&&active.includes(i)&&active.includes(j):k===count-1;
      mark('line',{x1:xy[i][0],y1:xy[i][1],x2:xy[j][0],y2:xy[j][1],
        stroke:blue,'stroke-width':strong?4:1.5,opacity:strong?1:.32});
    });
    xy.forEach(([cx,cy],i)=>{
      mark('circle',{cx,cy,r:15,fill:active.includes(i)?blue:ink});
      mark('text',{x:cx,y:cy+6,style:'fill:var(--paper);font-size:20px'},i);
    });
    const label=support?'Change '+support.join(', '):count?'Chord '+edge.join('–'):'Six columns';
    box.append(element('div',label,'r-label'));
  }
  function plane(existing){
    const decoding=scene==='decode'||state.inspect, count=decoding?15:state.count;
    const selected=decoding?state.index:-1;
    const hits=incidence[state.index];
    const options=hits.length===5?[[A.findIndex(v=>v.every((a,k)=>a===points[state.index][k]))]]:
      hits.length?hits.map(j=>pairs[j]):triples;
    const support=decoding?options[state.leader]:null;
    const missing=incidence.filter(arr=>!arr.some(i=>i<count)).length;
    const wrap=row('r-charts'),side=element('div','','r-side');
    const mark=canvas('The projective plane modulo eleven. Pick a direction to decode.',true);
    const grid=model.lastElementChild;
    grid.setAttribute('viewBox','0 0 370 338');
    wrap.append(grid,side);
    hexagon(side,count,support);
    const heading=element('div','','r-count');
    side.append(heading);
    if(decoding){
      heading.append(symbol('Distance','w(s)','sec:intro'),' '+support.length,
        element('div',options.length+(options.length===1?' nearest word':' nearest words')));
    }else{
      heading.append(count+(count===1?' chord':' chords'),element('div',missing+' missed directions'));
      if(count===15)heading.append('|',symbol('U(A)','\\cU(A)','paper-start'),'| = 12');
    }
    mark('text',{x:155,y:17},'[1 : Y : Z]');
    mark('text',{x:337,y:17},'X = 0');
    mark('path',{d:'M302 24V334 M26 295H289',stroke:'var(--rule)'});
    for(let i=0;i<11;i+=2){
      mark('text',{x:36+24*i,y:315},i);
      mark('text',{x:13,y:282-24*i},i);
    }
    mark('text',{x:13,y:17},'Z');
    mark('text',{x:295,y:315},'Y');
    points.forEach((p,i)=>{
      const x=i<121?36+i%11*24:337,y=i<121?277-Math.floor(i/11)*24:i===132?320:277-(i-121)*24;
      const linesHere=incidence[i],vertex=linesHere.length===5;
      const multiplicity=linesHere.filter(j=>j<count).length;
      const latest=!decoding&&linesHere.includes(count-1);
      const circle=(r,fill,stroke='none',w=0,opacity=1)=>mark('circle',{cx:x,cy:y,r,fill,stroke,'stroke-width':w,'fill-opacity':opacity});
      if(vertex){
        const column=A.findIndex(v=>v.every((a,k)=>a===p[k]));
        circle(9,latest||support?.includes(column)?blue:ink);
        mark('text',{x,y:y+5,style:'fill:var(--paper);font-size:15px'},column);
      }else if(!multiplicity)circle(5.6,'none',red,1.8);
      else circle(3+multiplicity,blue,'none',0,.25+.23*multiplicity);
      if(latest)circle(11,'none',blue,1.5);
      if(i===selected)circle(11,'none',ink,2.4);
      const hit=mark('rect',{x:x-11.8,y:y-11.8,width:23.6,height:23.6,fill:'transparent','data-point':i});
      const tip=document.createElementNS(hit.namespaceURI,'title');
      tip.textContent='['+p.join(' : ')+']';hit.append(tip);
      hit.onclick=()=>{state.index=i;state.leader=0;state.inspect=true;draw()};
    });
    if(decoding){
      decoder(options);
      if(scene==='holes')step('Back to chords',()=>state.inspect=false);
      return;
    }
    if(existing){
      model.prepend(wrap);
      existing.children[0].disabled=count===0;
      existing.children[2].disabled=count===15;
      existing.children[3].textContent=count===15?'Clear':'All 15';
    }else{
      const controls=element('div','','r-range');
      const slider=element('input');
      slider.type='range';slider.min=0;slider.max=15;slider.value=count;
      slider.setAttribute('aria-label','Chords drawn');
      const adjust=n=>{
        state.count=n;
        // Keep the live range in place through pointer capture.
        for(const el of [...model.children])if(el!==controls)el.remove();
        plane(controls);
      };
      const less=button(controls,'−',()=>state.count--);
      less.setAttribute('aria-label','Remove a chord');less.disabled=!count;
      controls.append(slider);
      const more=button(controls,'+',()=>state.count++);
      more.setAttribute('aria-label','Add a chord');more.disabled=count===15;
      button(controls,count===15?'Clear':'All 15',()=>state.count=state.count===15?0:15);
      slider.oninput=()=>adjust(Number(slider.value));
      model.append(controls);
    }
    caption.textContent=count===15?'The twelve red rings satisfy XZ = Y² modulo 11. Select any point to decode a word.':
      count?'Blue rings mark the twelve points of the latest chord. Darker dots lie on more chords. Select a point to decode using all fifteen.':
      'The six numbered points are the columns. Add chords to cover the plane or select a point to decode.';
  }
  function decoder(options){
    const s=points[state.index],support=options[state.leader];
    // Extend a support to a basis. Cramer's rule gives zero on the added columns.
    function solve(indices){
      const basis=[...indices,...ids.filter(k=>!indices.includes(k))].slice(0,3);
      const columns=basis.map(k=>A[k]);
      const inv=seq(11).find(x=>mod(x*det(...columns))===1);
      return ids.map(k=>basis.includes(k)?mod(inv*det(...basis.map(j=>j===k?s:A[j]))):0);
    }
    const word=solve(options[0]),error=solve(support);
    const nearest=word.map((n,k)=>mod(n-error[k]));
    row('coordinate').append(symbol('Syndrome s','s','sec:intro'),' = ('+s.join(', ')+')');
    const cells=row('r-word');
    for(const [title,values] of [['Position',ids],['Received',word],['',error.map(n=>n?'↓':'·')],['Nearest',nearest]]){
      cells.append(element('span',title));
      values.forEach((n,k)=>cells.append(element('span',n,error[k]?'r-change':'')));
    }
    const n=options.length;
    row('r-counter').textContent='Nearest word '+(state.leader+1)+' of '+n;
    for(const [size,label] of [[5,'Vertex'],[1,'One chord'],[2,'Two'],[3,'Three'],[0,'Deep hole']]){
      button(choices,label,()=>{
        do state.index=(state.index+1)%133;while(incidence[state.index].length!==size);
        state.leader=0;
      },size===incidence[state.index].length);
    }
    if(n>1)step('Next nearest',()=>state.leader=(state.leader+1)%n);
    caption.textContent=(support.length===1?'One column gives this syndrome.':
      support.length===2?'Each chord through this point gives a different two-position correction.':
      'No pair reaches this point. Each of the twenty triples gives a different nearest word.')+
      ' Subtract ('+error.join(', ')+') modulo 11.';
  }
  function triplesView(){
    const k=state.pairing,edges=matchings[k];
    const [a,b,c]=edges.map(j=>lines[j]);
    const p=points.find(v=>!dot(v,a)&&!dot(v,b));
    const test=dot(c,p);
    const mark=canvas('Three pairs of columns. '+(test?'The three lines meet in three different points.':'All three lines meet at a single point.'));
    const svg=model.lastElementChild;
    svg.setAttribute('viewBox','0 0 306 218');
    // A schematic of incidence, with concurrence decided in the finite field.
    const y=test?156:108;
    const positions=[[53,28,253,188],[253,28,53,188],[23,y,283,y]];
    const xy=[];

    edges.forEach((j,h)=>{
      const [a,b]=pairs[j], [x1,y1,x2,y2]=positions[h];
      xy[a]=[x1,y1];xy[b]=[x2,y2];
      mark('line',{x1,x2,y1,y2,stroke:[blue,red,ink][h],'stroke-dasharray':['none','9 5','3 4'][h],'stroke-width':3});
    });
    xy.forEach(([x,y],i)=>{
      mark('circle',{cx:x,cy:y,r:16,fill:'var(--paper)',stroke:blue});
      mark('text',{x,y:y+6},i);
    });
    for(const [cx,cy] of test?[[153,108],[93,y],[213,y]]:[[153,108]]){
      mark('circle',{cx,cy,r:7,fill:red,stroke:'var(--paper)','stroke-width':2,'data-meeting':1});
    }
    row().textContent=edges.map(j=>pairs[j].join('')).join('  ·  ');
    row().textContent='First two meet at ['+p.join(' : ')+']';
    row('coordinate').textContent='Third line at this point = '+test;
    row().append('Pairing '+(k+1)+' / 15 · ',test?'three intersections':'one triple point');
    step('Previous',()=>state.pairing=(k+14)%15);
    step('Next pairing',()=>state.pairing=(k+1)%15);
    caption.textContent='The sketch shows incidence, with the intersections marked in red. The first two lines are solid and dashed. Evaluate the third line modulo 11 using the cross product of its columns. Zero means all three meet. Across the fifteen pairings, ten give zero.';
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
    $('guideTitle').textContent=title;$('figtitle').textContent=heading;$('kind').textContent=scene==='triples'?'incidence sketch':'exact example';
    $('plate').href=doc+'visual_proof/guide.pdf#page='+(plate+1);
    $('plate').textContent='Visual guide · plate '+plate+' ↗';
    $('text').replaceChildren(element('h3',title),element('p',intro),element('p',lesson),
      jump(next,lessons[profile.visuals[next]][1]+' →'));
    draw();
  }
  return {show,identify(fn){identify=fn},save:()=>({...state}),restore(s){state={...s};draw()}};
}
