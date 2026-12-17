"""Extract the nine printed plates of the private Clebsch interactive guide.

Pass build.py, its directory, or interactive.html to extract(). Requires a
local Chromium. Only the pinned standalone edition is executed. No remote
resources, original controls, scripts or external styles accompany the SVGs.
The source uses Unicode mathematics. Matrices and tables become TeX displays.
"""
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

SOURCE = '3586c86b31a5d14bf763534a8016237c02320aa9b9b6b19ef9e97d0583661d82'
COUNTS = [2, 2, 3, 2, 3, 6, 3, 3, 2]

# Walk only the printed columns. Preserve the determinant comparisons, which
# the source displays instead of the two user-selectable figures in print.
COLLECT = r"""
<script>
(()=>{
  const all=(e,s)=>[...e.querySelectorAll(s)];
  function text(e) {
    const copy=e.cloneNode(true);
    all(copy,'.argument').forEach(a=>a.remove());
    all(copy,'br').forEach(br=>br.replaceWith(' '));
    return copy.textContent.replace(/\s+/gu,' ').trim();
  }
  const result=all(document,'.atlas .plate').map(p=>{
    const number=Number(text(p.querySelector('.label')).split('/')[1]);
    const title=text(p.querySelector('h1')),blocks=[];
    let column=0;
    function add(kind,value,element){
      const evidence=element?.querySelector('.argument')?.textContent;
      blocks.push({kind,value,evidence,column});
    }
    function walk(e){
      if(e.matches('.control,.screenonly'))return;
      if(e.matches('svg')){
        const copy=e.cloneNode(true);
        if(!copy.hasAttribute('aria-label'))
          copy.setAttribute('aria-label',all(copy,'text').map(text).join(' · '));
        add('diagram',new XMLSerializer().serializeToString(copy));
      }else if(e.matches('h2'))add('heading',text(e),e);
      else if(e.matches('.cap,.cp-status'))add('caption',text(e),e);
      else if(e.matches('.cp-legend'))add('legend',all(e,'span').map(text));
      else if(e.matches('table'))add('table',all(e,'tr').map(r=>all(r,'th,td').map(text)));
      else if(e.querySelector(':scope > .cp-matrix')){
        const rows=all(e,'.cp-matrix > span').map(r=>text(r).split(' '));
        add('matrix',[text(e).split('=')[0].trim(),rows]);
      }else if(e.matches('p,.eq'))add('prose',text(e));
      else if(e.matches('div')&&e.childElementCount)
        [...e.children].forEach(walk);
      else throw Error('Unrecognized block '+e.localName);
    }
    walk(p.querySelector('.lead'));
    all(p,'.cols > .col').forEach((e,i)=>{column=i+1;walk(e)});
    column=0;
    add('closing',text(p.querySelector('.take')));
    return {number,title,blocks};
  });
  document.body.replaceChildren(document.createTextNode(JSON.stringify(result)));
})();
</script>
"""


def _render(content):
    with TemporaryDirectory(prefix='clebsch-') as root:
        page = Path(root) / 'guide.html'
        page.write_text(content.replace('</body>', COLLECT+'</body>'), encoding='utf-8')
        proc = subprocess.run([
            'chromium', '--headless', '--disable-gpu', '--no-first-run',
            '--disable-background-networking', '--no-proxy-server',
            '--host-resolver-rules=MAP * ~NOTFOUND', '--user-data-dir='+root+'/profile',
            '--dump-dom', page.as_uri()
        ], capture_output=True, encoding='utf-8', timeout=45, check=True)
    match = re.search(r'<body[^>]*>(\[.*\])\s*</body>', proc.stdout, re.S)
    if not match:
        raise ValueError('Clebsch plate collection failed: '+proc.stderr[-200:])
    return json.loads(unescape(match[1]))


# Ochre carries a separate mathematical meaning on the matchings. Keep it
# distinct from rust and cobalt and adapt its lightness to the ink colour.
PAINT = {
    '#282820': 'var(--ink)', '#254c87': 'var(--blue)', '#ad3d28': 'var(--rust)',
    '#94712b': 'color-mix(in srgb, #ad8125 82%, var(--ink))',
    '#514f45': 'var(--muted)', '#f0f0ef': 'var(--rule)',
    '#ffffff': 'var(--paper)', 'white': 'var(--paper)',
    '#596b85': 'color-mix(in srgb, var(--blue), var(--muted))',
    '#78806f': 'color-mix(in srgb, var(--muted) 78%, var(--paper))',
    '#a6a69e': 'color-mix(in srgb, var(--ink) 48%, var(--paper))',
    '#edf1f7': 'color-mix(in srgb, var(--blue) 11%, var(--paper))',
    '#f2e9d8': 'color-mix(in srgb, #ad8125 20%, var(--paper))',
    '#f4e4df': 'color-mix(in srgb, var(--rust) 14%, var(--paper))',
    '#f0f7f5': 'color-mix(in srgb, var(--blue) 6%, var(--paper))',
    '#f9fbfa': 'var(--paper)',
    **{c: 'color-mix(in srgb, var(--ink) 21%, var(--paper))'
       for c in ('#dadad4', '#d9d8d0', '#d5d5ce')},
    'none': 'none', 'transparent': 'transparent',
}


def _diagram(svg):
    root = ET.fromstring(svg)
    if not root.get('viewBox') or not root.get('aria-label'):
        raise ValueError('Missing diagram dimensions or label')
    for node in root.iter():
        if node.tag.split('}')[-1] not in {
                'svg', 'line', 'rect', 'ellipse', 'g', 'title', 'polygon',
                'circle', 'text', 'polyline'}:
            raise ValueError(node.tag)
        if any(k == 'id' or k.startswith('on') or 'href' in k for k in node.attrib):
            raise ValueError('Nonlocal or interactive SVG')
        if 'style' in node.attrib and node.get('style') != 'fill:'+node.get('fill', ''):
            raise ValueError('Unexpected SVG style')
    svg = re.sub(r' (?:style|data-point|data-pair|class)="[^"]*"', '', svg)
    svg = re.sub(r' (stroke|fill)="([^"]+)"',
                 lambda m: f' {m[1]}="{PAINT[m[2].lower()]}"', svg)
    return svg.replace('<svg ', '<svg font-family="STIX Two Text, serif" ', 1)


def _tex(cell):
    return cell.replace('−', '-').replace('φ', r'\varphi ')


def _display(block):
    if block['kind'] == 'matrix':
        name, rows = block['value']
        prefix = _tex(name)+'='
        begin, end = r'\begin{pmatrix}', r'\end{pmatrix}'
    else:
        rows = block['value']
        prefix = ''
        begin, end = r'\begin{array}{'+'c'*len(rows[0])+'}', r'\end{array}'
        if rows[0] == ['Concurrence', 'Surviving equation']:
            rows[0] = [r'\text{'+s+'}' for s in rows[0]]
    if any(len(r) != len(rows[0]) for r in rows):
        raise ValueError('Ragged matrix')
    body = r' \\ '.join(' & '.join(map(_tex, row)) for row in rows)
    return r'\['+prefix+begin+body+end+r'\]'


def extract(source: Path) -> list[dict]:
    """Use the initial printed state, excluding the unnumbered cover."""
    path = source if source.is_dir() else source.parent
    data = (path / 'interactive.html').read_bytes()
    if sha256(data).hexdigest() != SOURCE:
        raise ValueError('Review changed Clebsch executable HTML before rendering')
    plates = _render(data.decode())
    if [p['number'] for p in plates] != list(range(1, 10)):
        raise ValueError('Check Clebsch plate order')
    for p, count in zip(plates, COUNTS):
        blocks = p['blocks']
        if sum(b['kind'] == 'diagram' for b in blocks) != count:
            raise ValueError(f"Diagram count on plate {p['number']}")
        for b in blocks:
            if b['kind'] == 'diagram':
                b['value'] = _diagram(b['value'])
            elif b['kind'] in ('matrix', 'table'):
                b['value'] = _display(b)
                b['kind'] = 'prose'
            elif b['kind'] == 'legend':
                marks = ['■', '◯', 'small dot', 'large dot', '◆']
                b['value'] = ' · '.join(f'{m} {s}' for m, s in zip(marks, b['value'], strict=True))
                b['kind'] = 'caption'
            if not b['value'] or (b['kind'] == 'heading' and not b.get('evidence')):
                raise ValueError(f"Missing block content on plate {p['number']}")
    return plates
