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
  const splits = document.querySelectorAll('.split');
  for (const button of splits) {
    button.onclick = () => {
      for (const other of splits) other.setAttribute('aria-pressed', String(other === button));
      document.querySelector('.middle svg').innerHTML = button.querySelector('svg').innerHTML;
      document.querySelector('output').textContent = button.getAttribute('aria-label');
    };
  }
  splits[0]?.click();
  if (window.renderMathInElement) renderMathInElement(document.querySelector('main'), {throwOnError:false});
});
