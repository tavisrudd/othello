// A scene belongs to one figure. Multiple companion panes can be open at once.
function mountBarrier(host,scene,annotate=()=>{}) {
  if(scene==='cayley') return barrierSaddles(host,annotate);
  const el=id=>host.querySelector('#'+id);
  const {PI,cos,sin,sqrt}=Math, blue='var(--blue)', rust='var(--rust)', muted='var(--muted)';
  const line=(x,y,X,Y,c=muted,w=1,dash='')=>
    `<path d="M${x} ${y}L${X} ${Y}" stroke="${c}" stroke-width="${w}" stroke-dasharray="${dash||'none'}" fill="none"/>`;
  const circle=(x,y,r,c,fill='none',dash='')=>
    `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${c}" stroke-width="1.6" stroke-dasharray="${dash||'none'}"/>`;
  const dot=(x,y,c=rust,r=5)=>circle(x,y,r,'var(--paper)',c);
  const label=(x,y,t,c='var(--ink)')=>`<text x="${x}" y="${y}" fill="${c}" text-anchor="middle">${t}</text>`;
  const curve=(fn,c,w=2)=>`<polyline fill="none" stroke="${c}" stroke-width="${w}" points="${Array.from({length:201},(_,i)=>fn(i/200).join(',')).join(' ')}"/>`;
  const vector=(x,y,r,a,c,hollow=false)=>{
    const X=x+r*cos(a),Y=y-r*sin(a);
    return line(x,y,X,Y,c,2.5)+circle(X,Y,4,c,hollow?'var(--paper)':c);
  };
  if(scene==='split'){
    const redraw=()=>{
      const s=el('s').value/1000;
      el('sval').value=s.toFixed(3)+' rad';
      let g=circle(135,137,102,muted);
      [s,1.398278*s,s,0].forEach((b,i)=>{
        const a=i*PI/2;
        g+=label(135+124*cos(a),143-124*sin(a),'ABCW'[i]);
        g+=vector(135,137,102,a-b,blue);
        if(i!==3) g+=vector(135,137,102,a+b,rust,true);
      });
      el('phases').innerHTML=g+dot(135,137,blue,4)+label(336,81,'Separation',muted)
        +label(336,119,'A, C   ·   2s',blue)+label(336,151,'B   ·   2ωs',rust)+label(336,183,'W   ·   0');
      annotate();
    };
    el('s').oninput=redraw; redraw();
  } else if(scene==='pass'){
    let free=true;
    const redraw=()=>{
      const l=el('lambda').value/100, cost=t=>2*t*t-(free?t**4:0);
      el('lval').value=l.toFixed(2);
      const xy=(u,v)=>[205+93*u,163-93*v];
      let g=line(52,163,358,163)+line(205,15,205,311)+label(371,168,'u')+label(218,21,'v')
        +circle(205,163,93*sqrt(2),muted,'none','5 4');
      for(const c of [.2,.45,.7,.9,.98]){
        g+=curve(t=>{
          const a=2*PI*t,r=free?sqrt(2*c/(1+sqrt(1-c*sin(2*a)**2))):sqrt(c);
          return xy(r*cos(a),r*sin(a));
        },blue,1.15);
      }
      if(free){
        g+='<rect x="112" y="70" width="186" height="186" stroke="'+blue+'" stroke-width="2" fill="none"/>';
        for(const u of [-1,1]) for(const v of [-1,1]) g+=dot(...xy(u,v),blue);
      } else g+=circle(205,163,93,blue);
      el('well').innerHTML=g+line(205,163,...xy(1.5,1.5),rust,2.5)+dot(...xy(l,l),rust,6)
        +label(186,184,'0')+label(357,87,'(1, 1)',muted);
      const X=t=>40+t*225,Y=v=>90-v*(free?73:17);
      el('profile').innerHTML=line(40,10,40,134)+line(40,90,388,90)+line(40,Y(1),380,Y(1),muted,1,'4 4')
        +label(20,Y(1)+5,'1')+label(20,96,'0')+label(265,127,'1')+label(396,96,'λ')
        +line(265,90,265,Y(cost(1)),muted,1,'3 3')+curve(t=>[X(t*1.5),Y(cost(t*1.5))],blue,2.5)
        +dot(X(l),Y(cost(l)),rust,6);
      el('cost').textContent='Cost '+cost(l).toFixed(3).replace('-','−')+' · '+(free?
        (l<1?'The path climbs toward the dashed circle.':l===1?'The diagonal reaches the lowest crossing at the saddle.':cost(l)<0?'The path has dropped below its starting energy.':'Past the saddle, the cost falls.'):
        'Holding w fixed raises the crossing cost from 1 to 2. The diagonal keeps climbing.');
      for(const id of ['free','fixed']) el(id).setAttribute('aria-pressed',String(free===(id==='free')));
      annotate();
    };
    el('free').onclick=()=>{free=true;redraw()};
    el('fixed').onclick=()=>{free=false;redraw()};
    el('lambda').oninput=redraw; redraw();
  } else if(scene==='sync'){
    const redraw=()=>{
      const a=el('theta').value*PI/180;
      el('tval').value=el('theta').value+'°';
      let g='';
      [-a,PI/2-2*a,PI-3*a,3*PI/2].forEach((angle,i)=>{
        const x=55+100*i;
        g+=circle(x,42,33,muted)+vector(x,42,30,angle,i===3?rust:blue)+label(x,99,'ABCW'[i]);
      });
      const xy=t=>[48+319*t,124+62*sin(t*PI/2)**3];
      el('clocks').innerHTML=g+line(48,124,367,124)+line(48,124,48,186)+label(26,129,'0')
        +label(26,192,'−1')+label(60,208,'0°')+label(363,208,'90°')
        +curve(xy,blue,2.5)+dot(...xy(2*a/PI),rust,6);
      annotate();
    };
    el('theta').oninput=redraw; redraw();
  }
}
