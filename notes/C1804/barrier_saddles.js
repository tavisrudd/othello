// Section 4. At each corner of the projected limiting well, w = −uv.
// Number corners by the position of −3 in d, hence of +2 among Y₁,…,Y₄.
function barrierSaddles(host,annotate=()=>{}) {
  const corners = [[-1,-1],[-1,1],[1,1],[1,-1]].map(([u,v]) => {
    const w = -u*v;
    const d = [u+v+w,u-v-w,-u-v+w,-u+v-w];
    return {u,v,w,d,Y:[...d.map(x => -1-x),2,2]};
  });
  const positions = Array.from({length:6}, (_,i) =>
    [270+66*Math.sin(i*Math.PI/3),95-66*Math.cos(i*Math.PI/3)]);
  const signed = x => x < 0 ? '−'+(-x) : '+'+x;
  const tuple = values => '('+values.map(signed).join(', ')+')';
  host.innerHTML = `
    <p>Corner <i>j</i> puts −3 in slot <i>j</i> of the rescaled differences. That slot joins 5 and 6 in the positive triple. Slots 1–4 correspond to d₀–d₃ in the paper.</p><div style="display:flex;justify-content:space-between;align-items:baseline;gap:1em">
      <span>Select a corner.</span>
      <i style="color:var(--muted);white-space:nowrap">local argument</i>
    </div>
    <svg viewBox="0 0 360 254" role="group" aria-label="Four limiting saddles and their sign partitions"
         style="width:100%;max-width:435px;margin:.2em auto;display:block;font:var(--svg) 'STIX Two Text',serif;text-anchor:middle;fill:var(--ink)">
      <path d="M31 39H143V151H31Z" stroke="var(--blue)" stroke-width="1.6"
            fill="var(--blue)" fill-opacity=".055"/>
      <path d="M12 95H151m-5 -4 5 4 -5 4M87 168V20m-4 5 4 -5 4 5"
            fill="none" stroke="var(--muted)" stroke-width="1.1"/>
      <text x="128" y="86" font-style="italic">u</text>
      <text x="101" y="22" font-style="italic">v</text>
      <circle cx="87" cy="95" r="3" fill="var(--ink)"/>
      <path d="M165 95H187m-6 -5 6 5 -6 5" stroke="var(--ink)" stroke-width="1.4" fill="none"/>
      <circle cx="270" cy="95" r="66" stroke="var(--rule)" stroke-width="1.5" fill="none"/>
      <g data-shapes aria-hidden="true"></g>
      ${corners.map(({u,v,w},i) => `
        <g role="button" tabindex="0" aria-label="Corner ${i+1}, u ${u}, v ${v}, w ${w}"
           transform="translate(${87+56*u} ${95-56*v})" style="cursor:pointer">
          <rect x="-26" y="-26" width="52" height="52" fill="transparent"/>
          <circle r="15" stroke="var(--blue)" stroke-width="1.8"/>
          <text y="6">${i+1}</text>
        </g>`).join('')}
      <g data-values aria-hidden="true"></g>
    </svg>
    <div role="status" aria-atomic="true" style="text-align:center;color:var(--blue)"></div>
    <div style="margin-top:.65em">At each limiting saddle, <i>w</i> = −<i>u</i><i>v</i>. For <i>h₀</i> = 1, the map <i>d</i> ↦ −1 − <i>d</i> sends −3 to +2 and +1 to −2. Append +2 twice. The six entries of <i>Y</i> and their cubes each sum to zero.</div>
    <div style="margin-top:.65em;padding-top:.55em;border-top:1px solid var(--rule);color:var(--muted)">Physical skewness tends to zero near the saddles. The 3∶1 ratio holds in the rescaled differences. At the physical saddles, |<i>z</i>| is of order √τ times |<i>x</i>| or |<i>y</i>|.</div>`;
  const buttons = [...host.querySelectorAll('g[role=button]')];
  function select(index) {
    const {u,v,w,d,Y} = corners[index];
    const group = sign => Y.flatMap((y,i) => sign*y>0 ? [i] : []);
    const blue = 'var(--blue)', rust = 'var(--rust)';
    buttons.forEach((button,i) => {
      button.setAttribute('aria-pressed',String(i===index));
      button.querySelector('circle').setAttribute('fill',i===index?rust:'var(--paper)');
      button.querySelector('circle').setAttribute('stroke',i===index?rust:blue);
      button.querySelector('text').setAttribute('fill',i===index?'var(--paper)':blue);
    });
    host.querySelector('[data-shapes]').innerHTML = [1,-1].map(sign => {
      const color = sign>0?rust:blue;
      const points = group(sign).map(i=>positions[i].join(',')).join(' ');
      return `<polygon points="${points}" stroke="${color}" stroke-width="2.25"
               stroke-dasharray="${sign>0?'none':'6 3'}" fill="${color}" fill-opacity=".075"/>`;
    }).join('')+positions.map(([x,y],i) => `
      <circle cx="${x}" cy="${y}" r="13" fill="${Y[i]>0?rust:blue}"/>
      <text x="${x}" y="${y+6}" fill="var(--paper)">${i+1}</text>`).join('');
    host.querySelector('[data-values]').innerHTML = `
      <text x="10" y="192" style="text-anchor:start">(u, v, w) = ${tuple([u,v,w])}</text>
      <text x="350" y="192" style="text-anchor:end">+ solid · − dashed</text>
      <path d="M8 203H352" stroke="var(--rule)"/>
      <text x="20" y="224" font-style="italic">d̃</text>
      <text x="20" y="248" font-style="italic">Y</text>
      ${Y.map((y,i) => `<g fill="${y>0?rust:blue}" transform="translate(${62+52*i} 0)">
        ${i<4?`<text y="224">${signed(d[i])}</text>`:''}
        <text y="248">${signed(y)}</text></g>`).join('')}`;
    host.querySelector('[role=status]').textContent =
      'Positive positions '+group(1).map(i=>i+1).join(', ')+' · Negative positions '+group(-1).map(i=>i+1).join(', ');
    annotate();
  }
  buttons.forEach((button,i) => {
    button.onclick = () => select(i);
    button.onkeydown = e => {
      if(e.key==='Enter'||e.key===' '){e.preventDefault();select(i)}
    };
  });
  select(2);
}
