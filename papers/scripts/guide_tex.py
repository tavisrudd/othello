"""Read White Atlas TeX layouts. Run only on trusted local guide sources."""
from collections import Counter
import math
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


# Balanced macro arguments, including nested groups and literal braces.
def group(text, pos):
    pos = re.compile(r'\s*').match(text, pos).end()
    if text[pos:pos+1] != '{':
        raise ValueError(f"expected braced argument at {text[pos:pos+50]!r}")
    depth = 1
    for m in re.compile(r'\\.|[{}]').finditer(text, pos+1):
        depth += (m[0] == '{') - (m[0] == '}')
        if not depth:
            return text[pos+1:m.start()].strip(), m.end()
    raise ValueError('unterminated TeX argument')


def expand(source, root, seen=()):
    if not source.is_relative_to(root) or source in seen:
        raise ValueError(f'external or recursive input {source.name}')
    text = re.sub(r'(?<!\\)%[^\n]*', '', source.read_text())
    def include(m):
        path = (root / m[1]).resolve()
        if not path.suffix:
            path = path.with_suffix('.tex')
        return expand(path,root,seen+(source,))
    return re.sub(r'\\input\s*\{([^{}]+)\}', include, text)


# Preserve whole illustration environments, including loops, labels and macros.
TOKEN = re.compile(r'\\begin\{(fig|drawing|tikzpicture)\}.*?\\end\{\1\}|'
                   r'\\(?:newcommand|renewcommand)\*?\s*\{\\\w+\}(?:\[.*?\]){0,2}|'
                   r'\\(?:plate|heading|kicker|sub|captionline|takeaway|closing)\b|'
                   r'\\(?:begin|end)\{panel\}',re.S)


def parse(source):
    text = expand(source.resolve(),source.resolve().parent)
    pre, body = text.split(r'\begin{document}',1)
    body = body.split(r'\end{document}')[0]
    for name in ('nextpanel','gap'):
        if re.search(r'\\newcommand\{\\'+name+r'\}\s*\{\s*\\end\{panel\}', pre):
            body = re.sub(r'\\'+name+r'\b',lambda _:r'\end{panel}\begin{panel}',body)
    if r'\newcommand{\finish}' in pre and r'\end{panel}\takeaway' in pre:
        body = re.sub(r'\\finish\b',lambda _:r'\end{panel}\takeaway',body)
    pages, snippets = [], []
    pos = column = 0
    active = False
    def block(kind, value, **extra):
        pages[-1]['blocks'].append(dict(kind=kind,value=value,column=column,**extra))

    def prose(t):
        if not pages:
            return
        t = re.sub(r'\\(?:hfill|vfill|noindent)\b|\\setlength\{\\drawinggap\}\{[^}]+\}|\\vspace\*?\{[^}]+\}', ' ', t)
        for part in re.split(r'\\(?:smallskip|medskip|bigskip|par)\b|\n\s*\n', t):
            if part.strip():
                if not active:
                    raise ValueError(f'unmapped text outside a panel: {part[:65]!r}')
                block('prose',part.strip())

    while m := TOKEN.search(body,pos):
        prose(body[pos:m.start()])
        cmd = m[0]
        pos = m.end()
        if cmd.startswith((r'\newcommand',r'\renewcommand')):
            _,pos = group(body,pos)
            snippets.append(body[m.start():pos])
        elif m[1]:
            if not pages:
                continue
            if not active:
                raise ValueError('unmapped diagram')
            pic = cmd[len(r'\begin{drawing}'):-len(r'\end{drawing}')] if m[1]=='drawing' else cmd
            if m[1]=='fig':
                pic = r'\begin{minipage}{.483\linewidth}'+pic+r'\end{minipage}'
            snippets.append(r'\begin{preview}'+pic+r'\end{preview}')
            block('diagram','',groundgraph=bool(re.fullmatch(r'\s*\\groundgraph\{[.0-9]+\}\s*',pic)),line=body.count('\n',0,m.start())+1+pre.count('\n'))
        elif cmd==r'\begin{panel}':
            if not pages:
                continue
            if active:
                raise ValueError('nested panels')
            active=True
            column+=1
        elif cmd==r'\end{panel}':
            active=False
        else:
            name=cmd[1:]
            argc={'plate':4,'heading':4,'kicker':2,'sub':2,'captionline':1,'takeaway':1,'closing':2}[name]
            args=[]
            for _ in range(argc):
                arg,pos=group(body,pos)
                args.append(arg)
            if name in ('plate','heading'):
                number,subject,title,deck=args
                if int(number)!=len(pages)+1 or active:
                    raise ValueError('unexpected plate order')
                pages.append(dict(number=int(number),subject=subject,title=title,deck=deck,blocks=[]))
                column=0
            elif not pages:
                continue
            elif name in ('kicker','sub'):
                block('heading',args[0],evidence=args[1])
            elif name=='captionline':
                evidence = ''
                caption=args[0]
                if caption.startswith(r'\argumentlabel'):
                    evidence,end=group(caption,len(r'\argumentlabel'))
                    caption=caption[end:].strip()
                block('caption',caption,evidence=evidence)
            else:
                column=0
                block('closing',args[0])
    prose(body[pos:])
    if not pages or active:
        raise ValueError('no complete numbered plates')
    for page in pages:
        if {b['column'] for b in page['blocks']}!={0,1,2} or page['blocks'][-1]['kind']!='closing':
            raise ValueError(f"check panels and takeaway on plate {page['number']}")
    return pages,pre,snippets


COLORS = {'282820':'ink','000000':'ink','254c87':'blue','ad3d28':'rust',
          '514f45':'muted','94712b':'gold','ffffff':'paper','f0f0ef':'rule'}


def vector(page, prefix):
    svg=page.get_svg_image(text_as_path=True)
    if '<image' in svg:
        raise ValueError('raster layer in TikZ figure')
    svg=re.sub(r'\b(id="|xlink:href="#|url\(#)',lambda m:m[0]+prefix+'-',svg)
    def color(m):
        key=m[2].lower()
        if key in COLORS:
            css='var(--'+COLORS[key]+',#'+key+')'
        else:
            # xcolor tints of a palette colour mixed with white.
            for code,name in COLORS.items():
                a=bytes.fromhex(code)
                b=bytes.fromhex(key)
                if max(a)==255:
                    continue
                ratio=sum(255-v for v in b)/sum(255-v for v in a)
                if 0<ratio<1 and all(abs(255-(255-x)*ratio-y)<2 for x,y in zip(a,b)):
                    css=f'color-mix(in srgb,var(--{name},#{code}) {ratio:.1%},var(--paper,#fff))'
                    break
            else:
                return m[0]
        return f'{m[1]}="{css}"'
    return re.sub(r'(fill|stroke)="\#([0-9a-fA-F]{6})"',color,svg)


def ground_graph(svg):
    # Recover the signed vertices from the endpoints, clockwise from the top.
    pairs=Counter()
    def edge(m):
        d=re.search(r' d="M([^"]+)"',m[0])[1]
        xy=[float(x) for x in re.findall(r'-?(?:\d+\.?\d*|\.\d+)',d)]
        if len(xy)!=8 or 'C' not in d:
            raise ValueError('check ground graph arcs')
        def vertex(x,y):
            v=math.atan2(x,y)*3/math.pi
            if abs(v-round(v))>1e-4:
                raise ValueError('check vertex position')
            return str(round(v)%6+1)
        key=''.join(sorted((vertex(*xy[:2]),vertex(*xy[-2:]))))
        pairs[key]+=1
        return m[0].replace('<path ',f'<path data-arc="{key}" ',1)
    svg=re.sub(r'<path [^>]* stroke="[^"]+"[^>]*>',edge,svg)
    if pairs!=Counter({f'{i}{j}':2 for i in range(1,7) for j in range(i+1,7)}):
        raise ValueError('expected two ground arcs per pair')
    return svg


def extract(source):
    import pymupdf
    pages,pre,snippets=parse(source)
    drawings=[b for p in pages for b in p['blocks'] if b['kind']=='diagram']
    if not drawings:
        return pages
    tex=pre+r'''
\usepackage[active,tightpage]{preview}
\setlength{\PreviewBorder}{2pt}
\begin{document}\color{ink}\sizeat{10.5}{12.6}
'''+'\n'.join(snippets)+r'\end{document}'
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        (root/'figures.tex').write_text(tex)
        result=subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=batchmode','figures.tex'],
                              env={**os.environ,'openin_any':'p','openout_any':'p'},cwd=root,
                              capture_output=True,timeout=90)
        if result.returncode:
            log=(root/'figures.log').read_text(errors='replace')
            raise ValueError('figure compilation failed '+log[log.find('!'):][:400])
        with pymupdf.open(root/'figures.pdf') as doc:
            if len(doc)!=len(drawings):
                raise ValueError('figure count differs from source')
            for i,b in enumerate(drawings):
                b['value']=vector(doc[i],f'fig{i+1}')
                if b['groundgraph']:
                    b['value']=ground_graph(b['value'])
    return pages
