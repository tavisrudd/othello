// compositional-recovery, visual guide plates 1–2. Each live helper can
// serve one request. The three minimal supports here are pairwise disjoint.
(() => {
  const root = document.querySelector('#repair-demo');
  if (!root) return;
  const target = 0b1011, other = 0b0110;
  const bits = n => n.toString(2).padStart(4,'0');
  const values = [target, target, other, target ^ other].map(bits);
  const roles = ['Copy', 'Copy', 'Data', 'Parity'];
  const supports = [[0], [1], [2, 3]];
  root.innerHTML = `
    <style>
      #repair-demo {container-type:inline-size; color:var(--ink)}
      #repair .helpers {display:grid; grid-template-columns:repeat(4,1fr)}
      #repair button {display:grid; justify-items:center; gap:3px; padding:6px 0;
        color:var(--blue); background:transparent; border:1px solid currentColor;
        margin:0 3%; font:clamp(14px,3.3cqw,16px)/1.3 var(--mono)}
      #repair button:focus-visible {outline:2px solid var(--ink); outline-offset:2px}
      #repair button:hover {background:color-mix(in srgb,currentColor 8%,transparent)}
      #repair button b {font:clamp(16px,4.5cqw,24px)/1.45 var(--mono)}
      #repair .drive-label {display:flex;gap:5px;align-items:center;font-size:clamp(12px,3cqw,16px)}
      #repair .drive-label::before {content:"";width:7px;height:7px;border-radius:50%;background:currentColor}
      #repair button[aria-pressed=false] .drive-label::before {background:transparent;outline:1px solid}
      #repair .junction {font:18px/1.2 var(--mono)}
      #repair .junction.target {width:76px;border-radius:0}
      #repair .recovered {text-align:center;margin-bottom:.7em;font:15px var(--mono)}
      #repair .xor {margin-top:1em;text-align:center;font:clamp(14px,3.8cqw,19px) var(--mono);color:var(--blue)}
      #repair button[aria-pressed=false] {color:var(--rust); border-style:dashed}
      #repair button[aria-pressed=false] b {text-decoration:line-through}
      #repair .wires {height:clamp(110px,25cqw,146px);position:relative}
      #repair .wires svg {display:block;width:100%;height:100%;fill:none}
      #repair path {stroke:var(--blue); stroke-width:2;vector-effect:non-scaling-stroke}
      #repair path.off {stroke:var(--muted);stroke-width:1;stroke-dasharray:4 5}
      #repair .junction {position:absolute;transform:translate(-50%,-50%);display:grid;
        place-items:center;background:var(--paper);border-radius:50%;border:2px solid;
        color:var(--blue);left:50%;top:80%;width:44px;height:44px}
      #repair .join {left:75%;top:31%;width:48px;height:36px;font-size:16px}
      #repair .junction.off {color:var(--rust);border-style:dashed}
      #repair .counts {display:flex;justify-content:space-around;gap:.5rem;
        border-block:1px solid var(--rule);padding:.6rem 0;text-align:center;
        font:clamp(14px,3.3cqw,16px)/1.3 var(--mono)}
      #repair .counts b {display:block;font:1.75rem/1.1 "STIX Two Text",serif;color:var(--blue)}
      #repair .explanation {font-size:1.15rem;line-height:1.45;margin:.75rem 0 0}
    </style>
    <div class="helpers" role="group" aria-label="Toggle storage drives">
      ${values.map((v,i) => `<button type="button" aria-pressed="true" aria-label="Drive ${i+1}, ${roles[i]}, ${v}">
        <span class="drive-label">D${i+1}</span><span>${roles[i]}</span><b>${v}</b><span>Online</span></button>`).join('')}
    </div>
    <div class="wires" aria-hidden="true">
      <svg viewBox="0 0 400 100" preserveAspectRatio="none">
        <path d="M50 0V80H200"/><path d="M150 0V28L200 80"/>
        <path d="M250 0V31H300"/><path d="M350 0V31H300"/>
        <path d="M300 31V80H200"/>
      </svg>
      <span class="junction join">XOR</span><span class="junction target"></span>
    </div>
    <div role="status" aria-atomic="true">
      <div class="recovered"></div>
      <div class="counts"><span><b></b>Min. reads</span><span><b></b>Parallel readers</span></div>
      <div class="xor"></div>
      <p class="explanation"></p>
    </div>`;
  const buttons = [...root.querySelectorAll('button')];
  const counts = root.querySelectorAll('.counts b');
  const live = buttons.map(() => true);
  function update() {
    const routes = supports.filter(route => route.every(i => live[i]));
    const pair = live[2] && live[3];
    const copies = Number(live[0]) + Number(live[1]);
    root.querySelectorAll('path').forEach((path,i) =>
      path.classList.toggle('off', !(i < 2 ? live[i] : pair)));
    root.querySelector('.join').classList.toggle('off', !pair);
    root.querySelector('.target').classList.toggle('off', !routes.length);
    counts[0].textContent = routes.length ? routes[0].length : '—';
    counts[1].textContent = routes.length;
    const result = root.querySelector('.target');
    result.textContent = routes.length ? bits(target) : '????';
    root.querySelector('.recovered').textContent = routes.length ? 'Block recovered' : 'Block unavailable';
    const xor = root.querySelector('.xor');
    xor.hidden = !pair;
    xor.textContent = values[2]+' XOR '+values[3]+' = '+bits(other ^ (target ^ other));
    const direct = copies === 2 ? 'Drives 1 and 2 can each serve a reader.' :
      `Drive ${live[0] ? 1 : 2} can serve one reader.`;
    root.querySelector('.explanation').textContent = !routes.length
      ? 'No copy is online and the parity route is broken. Restore either copy or both drives 3 and 4.'
      : !copies ? 'Both copies are offline. Drives 3 and 4 together reconstruct the missing block in two reads.'
      : direct + (pair ? ' Drives 3 and 4 together serve one more.'
                       : ' The fallback needs both drives 3 and 4.');
  }
  buttons.forEach((button,i) => button.addEventListener('click', () => {
    live[i] = !live[i];
    button.setAttribute('aria-pressed', String(live[i]));
    button.lastElementChild.textContent = live[i] ? 'Online' : 'Offline';
    update();
  }));
  update();
})();
