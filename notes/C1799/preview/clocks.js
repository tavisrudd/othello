// Ground arc r1 -> r2 from the visual guide, plate 1. The eight normal
// eigenvalues are from conference-noise-metastability/body.tex, lines 131–135.
(() => {
  const panel = document.querySelector('#clocks-demo');
  if (!panel) return;
  const face = (x,y,i) => `<g transform="translate(${x} ${y})">
    <circle r="29" fill="var(--paper)" stroke="var(--muted)" stroke-width="1"/>
    <path d="M0 -28v4M28 0h-4M0 28v-4M-28 0h4" stroke="var(--muted)"/>
    <g class="hand" fill="${i < 6 ? 'var(--rust)' : 'var(--blue)'}">
      <path d="M-2 2L-1.5 -17H-5L0 -24L5 -17H1.5L2 2Z"/><circle r="3.5"/>
    </g></g>`;
  const bars = Array.from({length:8}, (_,i) => {
    const y = 40+i*20+(i>=3?9:0)+(i>=6?9:0);
    return `<g transform="translate(357 ${y})">
      <path d="M0 0H116" stroke="var(--rule)" stroke-width="8"/>
      <rect y="-4" height="8" fill="${i<3 ? 'var(--rust)' : 'var(--blue)'}"/>
      <text x="128" y="5"></text></g>`;
  });
  panel.innerHTML = `<svg viewBox="0 0 530 220" role="img" aria-label="Ten clock hands and the eight restoring strengths along one arc">
    <text x="4" y="16">Ten phases</text><text x="355" y="16">Restoring strength</text>
    ${Array.from({length:9},(_,i)=> face(36+72*(i%3),58+66*Math.floor(i/3),i)).join('')}
    ${face(269,124,9)}${bars.join('')}</svg>
    <label for="arc">Move along one minimum-energy arc</label>
    <input type="range" id="arc" min="0" max="180" value="90" step="1">
    <div class="stops"><button data-angle="0">Junction A</button><button data-angle="90">Midpoint</button><button data-angle="180">Junction B</button></div>
    <p aria-live="polite"></p>`;
  const slider = panel.querySelector('input');
  const hands = panel.querySelectorAll('.hand');
  const strengths = panel.querySelectorAll('rect');
  function draw() {
    // Subtract the common phase τ so the reference oscillator stays upright.
    const angle = Number(slider.value);
    hands.forEach((hand,i) => hand.setAttribute('transform',
      'rotate(' + (i<3 ? 180-angle : i<6 ? -angle : 0) + ')'));
    const gap = 3*Math.sqrt(1-8/9*Math.sin(angle*Math.PI/180)**2);
    strengths.forEach((bar,i) => {
      const value = i<3 ? 3-gap : i<6 ? 3+gap : 6;
      bar.setAttribute('width', value*116/6);
      bar.nextElementSibling.textContent = value.toFixed(2);
    });
    const end = angle === 0 || angle === 180;
    slider.setAttribute('aria-valuetext', (angle/1.8).toFixed(1)+'% along the arc');
    panel.querySelector('p').textContent = end
      ? 'Five remain. Three restoring strengths have fallen to zero. Noise has more room to move here.'
      : 'All eight directions push back. Move to either end and watch the three rust bars shrink to zero.';
  }
  slider.oninput = draw;
  panel.querySelectorAll('button').forEach(button => button.onclick = () => {
    slider.value = button.dataset.angle;
    draw();
  });
  draw();
})();
