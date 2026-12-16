const root = document.documentElement;
const media = matchMedia('(prefers-color-scheme: dark)');
function theme() {
  root.dataset.theme = localStorage.theme || (media.matches ? 'carbon' : 'atlas');
  const control = document.querySelector('#theme');
  if (control) control.textContent = root.dataset.theme === 'atlas' ? '◐ Carbon' : '◑ Atlas';
}
theme();
media.onchange = theme;
addEventListener('DOMContentLoaded', () => {
  theme();
  document.querySelector('#theme').onclick = () => {
    localStorage.theme = root.dataset.theme === 'atlas' ? 'carbon' : 'atlas';
    theme();
  };
  if (document.querySelector('.wheel')) setupExperiment();
  if (window.renderMathInElement) renderMathInElement(document.querySelector('main'), {throwOnError:false});
});

function setupExperiment() {
  const splits = document.querySelectorAll('.split');
  const shift = document.querySelector('#shift');
  const center = document.querySelector('.middle svg');
  const curve = document.querySelector('#curve');
  const marker = document.querySelector('#marker');
  let signs;

  function readings(t) {
    const values = signs.slice();
    values[1] += t;
    values[2] -= t;
    return values;
  }
  // The two changes cancel, so these observations are already centered.
  function skewness(t) {
    const values = readings(t);
    const moment = k => values.reduce((sum,x) => sum + x ** k, 0) / values.length;
    return moment(3) / moment(2) ** 1.5;
  }
  const point = t => [6 + 112*t, 39 - 52*skewness(t)];
  const signed = (n, digits) => (n < -1e-12 ? '−' : n > 1e-12 ? '+' : '') + Math.abs(n).toFixed(digits);

  function update() {
    const t = Number(shift.value);
    const [x,y] = point(t);
    marker.setAttribute('cx', x);
    marker.setAttribute('cy', y);
    document.querySelector('#amount').value = t.toFixed(2);
    document.querySelector('#readings').innerHTML = readings(t).map((value,i) =>
      '<span style="color:var(--' + (signs[i] === 1 ? 'rust' : 'blue') + ')">' +
      signed(value, 2) + '</span>').join('');
    const pair = signs[1] + signs[2];
    const reason = !t ? 'Three of each sign balance exactly.' :
      pair === 0 ? 'Opposite colours keep all three pairs balanced.' :
      pair > 0 ? 'Two reds give a positive sum of cubes.' :
      'Two blues give a negative sum of cubes.';
    document.querySelector('#result').innerHTML =
      '<strong>Skewness ' + signed(skewness(t), 4) + '</strong> · ' + reason;
  }

  for (const button of splits) {
    button.onclick = () => {
      for (const other of splits) other.setAttribute('aria-pressed', String(other === button));
      signs = Array.from({length:6}, (_,i) => button.dataset.red.includes(i+1) ? 1 : -1);
      center.innerHTML = button.querySelector('svg').innerHTML;
      center.setAttribute('viewBox','-9 -9 118 118');
      for (let i=0; i<6; i++) {
        const angle = i*Math.PI/3;
        const label = document.createElementNS(center.namespaceURI, 'text');
        label.setAttribute('x', 50+44*Math.sin(angle));
        label.setAttribute('y', 50-44*Math.cos(angle)+3.6);
        label.textContent = i+1;
        center.append(label);
      }
      const color = signs[1] !== signs[2] ? 'var(--ink)' : signs[1] > 0 ? 'var(--rust)' : 'var(--blue)';
      curve.setAttribute('stroke', color);
      marker.setAttribute('fill', color);
      curve.setAttribute('d', 'M' + Array.from({length:101}, (_,i) => point(i/100).join(',')).join('L'));
      update();
    };
  }
  shift.oninput = update;
  splits[0].click();
}
