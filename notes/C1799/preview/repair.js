// compositional-recovery, visual guide plates 1–2. Each live helper can
// serve one request. The three minimal supports here are pairwise disjoint.
(() => {
  const root = document.querySelector('#repair-demo');
  if (!root) return;
  const values = ['u', 'u', 'v', 'u + v'];
  const supports = [[0], [1], [2, 3]];
  root.innerHTML = `
    <style>
      #repair {container-type:inline-size; color:var(--ink)}
      #repair .helpers {display:grid; grid-template-columns:repeat(4,1fr)}
      #repair button {display:grid; justify-items:center; gap:3px; padding:6px 0;
        color:var(--blue); background:transparent; border:1px solid currentColor;
        margin:0 3%; font:clamp(14px,3.3cqw,16px)/1.3 var(--mono)}
      #repair button:focus-visible {outline:2px solid var(--ink); outline-offset:2px}
      #repair button:hover {background:color-mix(in srgb,currentColor 8%,transparent)}
      #repair button i,#repair .junction {font:italic 1.55rem/1.25 "STIX Two Text",serif}
      #repair button[aria-pressed=false] {color:var(--rust); border-style:dashed}
      #repair button[aria-pressed=false] i {text-decoration:line-through}
      #repair .wires {height:clamp(110px,25cqw,146px);position:relative}
      #repair .wires svg {display:block;width:100%;height:100%;fill:none}
      #repair path {stroke:var(--blue); stroke-width:2;vector-effect:non-scaling-stroke}
      #repair path.off {stroke:var(--muted);stroke-width:1;stroke-dasharray:4 5}
      #repair .junction {position:absolute;transform:translate(-50%,-50%);display:grid;
        place-items:center;background:var(--paper);border-radius:50%;border:2px solid;
        color:var(--blue);left:50%;top:80%;width:44px;height:44px}
      #repair .join {left:75%;top:31%;width:32px;height:32px;font-style:normal}
      #repair .junction.off {color:var(--rust);border-style:dashed}
      #repair .counts {display:flex;justify-content:space-around;gap:.5rem;
        border-block:1px solid var(--rule);padding:.6rem 0;text-align:center;
        font:clamp(14px,3.3cqw,16px)/1.3 var(--mono)}
      #repair .counts b {display:block;font:1.75rem/1.1 "STIX Two Text",serif;color:var(--blue)}
      #repair .explanation {font-size:1.15rem;line-height:1.45;margin:.75rem 0 0}
    </style>
    <div class="helpers" role="group" aria-label="Available helpers">
      ${values.map((v,i) => `<button type="button" aria-pressed="true" aria-label="Helper ${i+1}, ${v}">
        <span>H${i+1}</span><i>${v}</i><span>On</span></button>`).join('')}
    </div>
    <div class="wires" aria-hidden="true">
      <svg viewBox="0 0 400 100" preserveAspectRatio="none">
        <path d="M50 0V80H200"/><path d="M150 0V28L200 80"/>
        <path d="M250 0V31H300"/><path d="M350 0V31H300"/>
        <path d="M300 31V80H200"/>
      </svg>
      <span class="junction join">+</span><span class="junction target">u</span>
    </div>
    <div role="status" aria-atomic="true">
      <div class="counts"><span><b></b>Min. helpers</span><span><b></b>Parallel repairs</span></div>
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
      path.classList.toggle('off', !(i < 4 ? live[i] : pair)));
    root.querySelector('.join').classList.toggle('off', !pair);
    root.querySelector('.target').classList.toggle('off', !routes.length);
    counts[0].textContent = routes.length ? routes[0].length : '—';
    counts[1].textContent = routes.length;
    const direct = copies === 2 ? 'Each copy alone recovers u.' :
      `H${live[0] ? 1 : 2} alone recovers u.`;
    const sum = 'With binary addition, v + (u + v) = u.';
    root.querySelector('.explanation').textContent = !routes.length
      ? 'No repair remains. Restore a copy of u or switch on both H3 and H4.'
      : !copies ? 'Only H3 and H4 together recover u. ' + sum
      : direct + (pair ? ' H3 and H4 can serve another request together. ' + sum
                       : ' The two-helper repair needs both H3 and H4.');
  }
  buttons.forEach((button,i) => button.addEventListener('click', () => {
    live[i] = !live[i];
    button.setAttribute('aria-pressed', String(live[i]));
    button.lastElementChild.textContent = live[i] ? 'On' : 'Off';
    update();
  }));
  update();
})();
