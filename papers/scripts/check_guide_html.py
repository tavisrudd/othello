"""Exercise exported local guide bundles in Chromium without a web server."""
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

CHECK = r"""
<script>
addEventListener('load',async()=>{
 const errors=[];
 const check=(ok,msg)=>{if(!ok)errors.push(msg)};
 try{
 await document.fonts.ready;
 const q=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
 const ids=all('[id]').map(el=>el.id);
 check(new Set(ids).size===ids.length,'duplicate IDs');
 for(const use of all('use'))check(document.getElementById(use.href.baseVal.slice(1)),'SVG reference');
 for(const f of all('.formula'))check(f.querySelector('.katex')&&!f.querySelector('.katex-error'),'math '+f.textContent.slice(0,64));
 check(!q('.katex-html [style*="rgb(204, 0, 0)"]'),'unknown math command');
 if(q('.det-row')){
   check(all('.det-row').length===3&&all('.det-row').every(r=>r.querySelectorAll('.drawing').length===2),'determinant rows');
   for(const result of ['22 − c','B² = 5I'])
     check(all('.equation strong').some(s=>s.querySelector('annotation')?.textContent.replace(/\{\\htmlData\{symbol=\d+\}\{([^{}]+)\}\}/g,'$1').includes(result.replace('²','^2').replace('−','-'))&&s.querySelector('.boldsymbol,.mathbf')),'emphasis '+result);
 }
 for(const eq of all('.equation'))check(getComputedStyle(eq).textAlign==='center','equation alignment');
 const seen=new Set();
 const targets=all('.katex-html [data-symbol]');
 for(const theme of ['atlas','carbon']){
   setTheme(theme);
   for(const [i,article] of plates.entries()){
     go(i+1);show();
     check(!article.hidden,'navigation');
     check(document.body.scrollWidth<=innerWidth+1,'overflow '+(i+1));
     for(const target of article.querySelectorAll('.katex-html [data-symbol]')){
       const id=+target.dataset.symbol;
       if(seen.has(id))continue;
       seen.add(id);
       target.click();
       const card=q('#symbolCard');
       check(!card.hidden&&card.textContent.includes(guideSymbols[id].entry.title),'definition '+id);
       check(!card.querySelector('.katex-error,[style*="rgb(204, 0, 0)"]'),'definition math '+id);
       closeDefinition();
     }
     for(const btn of article.querySelectorAll('.drawing')){
       check(btn.querySelector('svg').getBoundingClientRect().height>1,'missing vector '+btn.id);
       btn.click();
       check(dialog.open&&view.querySelector('svg'),'zoom '+btn.id);
       const w=view.firstElementChild.getBoundingClientRect().width;
       const press=key=>dialog.dispatchEvent(new KeyboardEvent('keydown',{key,bubbles:true}));
       press('+');
       check(view.firstElementChild.getBoundingClientRect().width>w,'size '+btn.id);
       press('-');
       check(view.firstElementChild.getBoundingClientRect().width===w,'zoom out '+btn.id);
       byId('close').click();
       check(btn.querySelector('svg'),'restore '+btn.id);
     }
     const choices=article.querySelector('.operation select');
     if(choices)for(const opt of choices.options){
       choices.value=opt.value;
       choices.dispatchEvent(new Event('change'));
       if(article.querySelector('[data-arc]')){
         const arcs=[...article.querySelectorAll('[data-arc]')].filter(p=>p.style.stroke==='var(--rust)');
         check(arcs.length===2&&arcs.every(p=>p.dataset.arc===opt.value),'ground arc '+opt.value);
       }else check(article.innerText.includes('Pair '+opt.value+' meets'),'pair '+opt.value);
     }
   }
 }
 for(const item of guideSymbols)
   check(seen.has(item.id),'unused '+item.scope+' '+item.form);
 }catch(e){errors.push(String(e.stack).slice(0,200))}
 document.body.textContent=JSON.stringify({errors:errors.slice(0,4),n:errors.length,bindings:guideSymbols.length,hits:document.querySelectorAll(".katex-html [data-symbol]").length});
});
</script>
"""


def check(folder):
    page=(folder/'index.html').read_text()
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        file=root/'check.html'
        file.write_text(page.replace('<head>','<head><base href="'+folder.resolve().as_uri()+'/">')
                        .replace('</body>',CHECK+'</body>'))
        for width in (390,1280):
            proc=subprocess.run(['chromium','--headless','--disable-gpu','--no-first-run',
                '--disable-background-networking','--host-resolver-rules=MAP * ~NOTFOUND',
                '--user-data-dir='+str(root/'profile'),'--window-size='+str(width)+',940',
                '--virtual-time-budget=18000','--dump-dom',file.as_uri()],
                capture_output=True, text=True, timeout=75,check=True)
            body=re.search(r'<body>(.*?)</body>',proc.stdout,re.S)
            if not body or not body[1].startswith('{'):
                raise ValueError(f'{folder.name} incomplete browser test')
            record=json.loads(unescape(body[1]))
            print(folder.name,width,record,flush=True)
            if record['n']:
                raise ValueError('check failed')


if __name__=='__main__':
    if not sys.argv[1:]:
        raise SystemExit('Pass one or more converted guide directories')
    for arg in sys.argv[1:]:
        check(Path(arg))
