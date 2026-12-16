// Exact example from clebsch-rigidity/visual_proof/guide.pdf, plate 02.
(() => {
  const host = document.querySelector('#absence-demo');
  if (!host) return;

  const vertices = [[1,10,0], [1,9,1], [1,4,7], [1,8,5], [0,1,4], [1,1,7]];
  const chords = [];
  const letters = 'ABCDEF';
  const inset = document.querySelector('#chord-pairs');
  // Keep both drawings next to the slider when the columns stack.
  const stacked = matchMedia('(max-width: 960px)');
  const home = inset.parentElement;
  function arrange() {
    if (stacked.matches) host.before(inset);
    else home.querySelector('details').before(inset);
  }
  stacked.addEventListener('change', arrange);
  arrange();
  const corners = vertices.map((_,i) => {
    const angle = Math.PI*i/3 - Math.PI/2;
    return [105+78*Math.cos(angle),105+78*Math.sin(angle)];
  });
  function pairName([i,j]) { return letters[i]+letters[j]; }
  function drawHex(n, solution) {
    const current = solution?.support ?? chords[n-1]?.ends;
    const lines = chords.slice(0,n).map(({ends:[i,j]},k) => {
      const active = solution ? current.length===2 && current.includes(i) && current.includes(j) : k===n-1;
      const [x,y] = corners[i], [u,v] = corners[j];
      return `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}"
        stroke="var(--blue)" stroke-width="${active?3.5:1.6}" opacity="${active?1:0.4}"/>`;
    });
    const nodes = corners.map(([x,y],i) => `<g transform="translate(${x} ${y})">
      <circle r="14" fill="${current?.includes(i)?'var(--blue)':'var(--ink)'}"/>
      <text y="6" text-anchor="middle" fill="var(--paper)">${letters[i]}</text></g>`);
    inset.innerHTML = `<svg viewBox="0 0 210 210" role="img" aria-label="Six labelled vertices, ${n} chords drawn">
      <circle cx="105" cy="105" r="78" stroke="var(--rule)" fill="none"/>
      ${lines.join('')}${nodes.join('')}</svg>
      <div>${solution ? 'Change '+current.map(i=>letters[i]).join(', ') : current ? 'Chord '+pairName(current) : 'Six vertices'}<br>
      <span>${solution ? 'One nearest codeword' : current ? '12 points on the line' : '15 possible pairs'}</span></div>`;
  }
  vertices.forEach(([a,b,c], i) => {
    vertices.forEach(([d,e,f], j) => {
      if (j > i) chords.push({ends:[i,j], contains: ([x,y,z]) =>
        ((b*f-c*e)*x + (c*d-a*f)*y + (a*e-b*d)*z) % 11 === 0});
    });
  });

  // Residue chart [1:Y:Z] and the separate line at infinity.
  const points = [];
  for (let z = 0; z <= 10; z++) {
    for (let y = 0; y <= 10; y++) points.push([1,y,z]);
    points.push([0,1,z]);
  }
  points.push([0,0,1]);
  const marks = points.map(p => ({
    p, vertex: vertices.findIndex(v => v.every((n,i) => n === p[i])),
    lines: chords.map(line => line.contains(p)),
  }));

  host.innerHTML = `
    <svg viewBox="0 0 440 380" role="img" aria-label="Residue chart of the projective plane modulo eleven" style="font:16px var(--mono);fill:var(--muted)"></svg>
    <div style="display:flex;align-items:center;gap:10px;font:16px var(--mono)">
      <button type="button" aria-label="Remove one chord">−</button>
      <input type="range" min="0" max="15" value="15" aria-label="Chords drawn" style="min-width:0;flex:1;accent-color:var(--blue)">
      <button type="button" aria-label="Add one chord">+</button>
      <button type="button" style="padding:0 10px"></button>
    </div>
    <div role="status" aria-live="polite" aria-atomic="true" style="margin-top:10px"></div>`;
  const tip = document.createElement('div');
  tip.id = 'syndrome-definition';
  tip.setAttribute('role','tooltip');
  tip.hidden = true;
  tip.textContent = 'A syndrome is the result of checking a received word against the code’s rules. Here it’s three numbers. All zeros mean the word is valid. Otherwise, the numbers tell us which changes could fix it.';
  document.body.append(tip);
  let activeTerm;
  function hideTerm() {
    tip.hidden = true;
    activeTerm = null;
  }
  function showTerm(button) {
    activeTerm = button;
    tip.hidden = false;
    const box = button.getBoundingClientRect();
    const left = box.left + (box.width-tip.offsetWidth)/2;
    tip.style.left = Math.max(12,Math.min(left,document.documentElement.clientWidth-tip.offsetWidth-12))+'px';
    tip.style.top = (box.top > tip.offsetHeight+10 ? box.top-tip.offsetHeight-8 : box.bottom+8)+'px';
  }
  function bindTerms(container) {
    for (const button of container.querySelectorAll('.term')) {
      button.setAttribute('aria-describedby',tip.id);
      button.onpointerenter = e => { if (e.pointerType==='mouse') showTerm(button); };
      button.onpointerleave = e => { if (e.pointerType==='mouse' && activeTerm===button) hideTerm(); };
      button.onfocus = () => { if (button.matches(':focus-visible')) showTerm(button); };
      button.onblur = () => { if (activeTerm===button) hideTerm(); };
      button.onclick = () => showTerm(button);
    }
  }
  bindTerms(home);
  document.addEventListener('keydown', e => { if (e.key==='Escape') hideTerm(); });
  document.addEventListener('pointerdown', e => { if (e.target!==activeTerm) hideTerm(); }, {passive:true});
  window.addEventListener('scroll',hideTerm,{passive:true});
  window.addEventListener('resize',hideTerm);

  const svg = host.querySelector('svg');
  const slider = host.querySelector('input');
  const [prev,next,jump] = host.querySelectorAll('button');
  const status = host.querySelector('[role=status]');
  for (const button of [prev,next,jump]) {
    Object.assign(button.style, {minWidth:'42px', minHeight:'44px', border:'1px solid var(--rule)'});
  }

  const label = (x,y,text) => `<text x="${x}" y="${y}" text-anchor="middle">${text}</text>`;
  let frame = label(200,18,'[1:Y:Z]') + label(408,18,'X=0') + label(14,42,'Z') + label(14,367,'Y');
  frame += '<path stroke="var(--rule)" d="M375 29V378 M36 345H364"/>';
  for (let k = 0; k <= 10; k += 2) {
    frame += label(50+30*k,367,k) + label(14,335-28*k,k);
  }

  // A point stands for all nonzero multiples of its displayed syndrome.
  // Pick a smallest spanning set, then find its coefficients mod 11.
  // Three independent columns suffice for every remaining point.
  function example(mark) {
    const chord = mark.lines.indexOf(true);
    const support = mark.vertex >= 0 ? [mark.vertex] :
      chord >= 0 ? chords[chord].ends : [0,1,2];
    const word = Array(6).fill(0);
    function fit(i) {
      if (i === support.length) {
        return mark.p.every((target,k) =>
          support.reduce((s,j) => s+word[j]*vertices[j][k],0)%11 === target);
      }
      for (let a=1; a<=10; a++) {
        word[support[i]] = a;
        if (fit(i+1)) return true;
      }
      return false;
    }
    if (!fit(0)) throw Error('Invalid check columns');
    return {support,word};
  }
  const decoder = document.createElement('div');
  decoder.className = 'decoder';
  decoder.innerHTML = `<div class="choices" role="group" aria-label="Choose a syndrome by distance">
    <button>1 change</button><button>2 changes</button><button>3 changes</button>
    </div><div class="witness" aria-live="polite"></div>`;
  host.append(decoder);
  const choices = [...decoder.querySelectorAll('button')];
  const witness = decoder.querySelector('.witness');
  const distance = mark => mark.vertex>=0 ? 1 : mark.lines.includes(true) ? 2 : 3;
  choices.forEach((button, i) => {
    const group = marks.filter(m => distance(m) === i+1);
    let index = 0;
    button.onclick = () => {
      draw(15, group[index]);
      index = (index+1)%group.length;
    };
  });

  function showWord(mark, solution) {
    hideTerm();
    choices.forEach((button,i) => button.setAttribute('aria-pressed', String(!!mark && distance(mark)===i+1)));
    if (!mark) {
      witness.innerHTML = '<p>Pick a point or choose a distance to see a word. Decoding uses all 15 lines.</p>';
      return;
    }
    const {support,word} = solution;
    const count = support.length;
    const reason = count===1 ? 'A labelled point. One change suffices.' :
      count===2 ? `On line ${pairName(support)}, away from the six vertices. Two changes suffice and one cannot.` :
      'Deep hole. No pair spans this point, so even the closest codeword differs in three places.';
    const cells = word.map((n,i) => `<div class="${n?'changed':''}"><span>${letters[i]}</span>
      <b>${n}</b><span>${n?'↓':'·'}</span>0</div>`).join('');
    witness.innerHTML = `<div class="syndrome"><button type="button" class="term">Syndrome</button> [${mark.p.join(':')}]</div>
      <div class="word" aria-label="Received word ${word.join(' ')}. A nearest codeword is all zeros.">${cells}</div>
      <p>${reason}</p>`;
    bindTerms(witness);
  }
  svg.setAttribute('aria-label','Syndrome directions. Select a point to see a nearest codeword, or use the distance buttons below.');
  svg.addEventListener('click', event => {
    const cell = event.target.closest('[data-point]');
    if (cell) draw(15,marks[Number(cell.dataset.point)]);
  });

  function draw(n, selected) {
    const solution = selected && example(selected);
    drawHex(n, solution);
    showWord(selected, solution);
    slider.value = n;
    jump.textContent = n === 15 ? 'Reset' : 'All 15';
    prev.disabled = n === 0;
    next.disabled = n === 15;
    for (const button of [prev,next]) button.style.opacity = button.disabled ? '.4' : '1';
    let picture = frame;
    let missed = 0;
    for (const [index,mark] of marks.entries()) {
      const {p:[x,y,z],vertex,lines} = mark;
      const cx = x ? 50+30*y : 408;
      const cy = x || y ? 329-28*z : 365;
      const hits = lines.slice(0,n).filter(Boolean).length;
      if (!hits) missed++;
      const circle = (r,style) => `<circle cx="${cx}" cy="${cy}" r="${r}" ${style}/>`;
      if (vertex >= 0) {
        const fill = (selected ? solution.support.includes(vertex) : lines[n-1]) ? 'var(--blue)' : 'var(--ink)';
        picture += `<circle cx="${cx}" cy="${cy}" r="10.5" fill="${fill}"/>
          <text x="${cx}" y="${cy+5}" font-size="15" text-anchor="middle" fill="var(--paper)">${letters[vertex]}</text>`;
      } else if (!hits) {
        picture += circle(7,'fill="none" stroke="var(--rust)" stroke-width="2"');
      } else {
        picture += circle(4+hits,`fill="var(--blue)" fill-opacity="${0.25+0.23*hits}"`);
      }
      if (!selected && lines[n-1]) picture += circle(12,'fill="none" stroke="var(--blue)" stroke-width="1.6"');
      if (mark===selected) picture += circle(13,'fill="none" stroke="var(--ink)" stroke-width="2.5"');
      picture += `<circle cx="${cx}" cy="${cy}" r="14" fill="transparent" data-point="${index}" style="cursor:pointer"/>`;
    }
    svg.innerHTML = picture;
    const detail = selected ? 'Pick another point or try a different number of changes.' : n === 15
      ? 'The 12 deep-hole directions satisfy XZ = Y² modulo 11. Eleven lie in the square and one sits at the foot of the strip.'
      : n === 0
        ? 'The six labelled points are the starting points. Add a chord to see its twelve points.'
        : `The blue rings mark line ${pairName(chords[n-1].ends)}. Each new chord can pass through points already covered.`;
    status.innerHTML = `<div style="font:16px/1.6 var(--mono)">${n} / 15 chords · <span style="color:var(--rust)">${missed} missed</span></div>${detail}`;
  }
  slider.oninput = () => draw(slider.valueAsNumber);
  prev.onclick = () => draw(slider.valueAsNumber - 1);
  next.onclick = () => draw(slider.valueAsNumber + 1);
  jump.onclick = () => draw(slider.valueAsNumber === 15 ? 0 : 15);
  draw(15,marks.find(m => distance(m)===3));
})();
