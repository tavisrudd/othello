# /// script
# dependencies = ["pymupdf>=1.25", "pylatexenc==2.10"]
# ///
"""Convert a trusted local guide to a native Reader preview and reusable fragments."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import guide_tex
import guide_symbols
from guide_author import inventory, review

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / 'summary/assets'
MATH = re.compile(r'\$([^$]+)\$|\\\((.*?)\\\)|\\\[(.*?)\\\]',re.S)


def text(value, tex):
    """Escape manuscript prose. Keep math payloads until KaTeX typesets the page."""
    def plain(part):
        if tex:
            part = part.replace(r"\'e",'é').replace(r'\quad','\u2003').replace('~','\u00a0')
            part = part.replace('---','—').replace('--','–').replace(r'\%','%')
            if re.search(r'[\\${}]', part):
                raise ValueError(f'unhandled prose markup {part[:110]!r}')
        return escape(part)
    pieces=[]
    end=0
    for m in MATH.finditer(value):
        pieces.append(plain(value[end:m.start()]))
        formula=m[m.lastindex]
        mode='display' if m[3] is not None else 'inline'
        pieces.append(f'<span class="formula {mode}">{escape(formula)}</span>')
        end=m.end()
    return ''.join(pieces)+plain(value[end:])


def svg_file(value, label):
    if 'aria-label=' not in value:
        value=value.replace('<svg ',f'<svg role="img" aria-label="{escape(label)}" ',1)
    root=ET.fromstring(value)
    for el in root.iter():
        if el.tag.split('}')[-1] in ('script','foreignObject','image','style'):
            raise ValueError('unexpected non-vector layer')
        for key,v in el.attrib.items():
            if key.startswith('on') or (key.endswith('href') and not v.startswith('#')):
                raise ValueError('nonlocal SVG content')
    for name,color in dict(ink='282820',blue='254c87',rust='ad3d28',muted='514f45',
                           rule='dedbd2',paper='f2eee3',gold='94712b').items():
        value=value.replace('var(--'+name+')','var(--'+name+',#'+color+')')
    return value


def render(page, folder, tex):
    n=page['number']
    fmt=lambda t:text(t,tex)
    columns={1:[],2:[]}
    lead,closing=[],[]
    title=page['title']
    if page.get('deck'):
        lead.append(fmt(page['deck']))
    figures=[]
    label=title
    previous_row=None
    for block in page['blocks']:
        kind=block['kind']
        value=block['value']
        col=block['column']
        row=block.get('row')
        if row!=previous_row:
            if previous_row:
                columns[previous_column].append('</div>')
            if row:
                columns[col].append('<div class="det-row">')
            previous_row,previous_column=row,col
        evidence=block.get('evidence')
        tag=f'<i>{fmt(evidence)}</i>' if evidence else ''
        if kind=='closing':
            closing.append(fmt(value))
        elif not col:
            if kind!='prose':
                raise ValueError(f'unexpected {kind} outside panel')
            lead.append(fmt(value))
        elif kind=='diagram':
            key=f'plate-{n}-figure-{len(figures)+1}'
            svg=svg_file(value,label)
            (folder/(key+'.svg')).write_text(svg)
            figures.append(dict(id=key,caption=label,column=col,line=block.get('line')))
            columns[col].append(f'<button class="drawing" id="{key}" aria-haspopup="dialog" '
                                f'aria-label="Enlarge diagram. {escape(label)}">{svg}</button>')
        elif kind=='heading':
            label=value
            columns[col].append(f'<h2><span>{fmt(value)}</span>{tag}</h2>')
        elif kind=='caption':
            columns[col].append(f'<p class="caption">{tag} {fmt(value)}</p>')
        elif kind in ('prose','equation'):
            content=fmt(value)
            if 'runs' in block:
                content=''.join('<br>' if run.get('break') else
                                '<strong>'+escape(run['text'])+'</strong>' if run['bold']
                                else '<i>'+escape(run['text'])+'</i>' if run['italic']
                                else escape(run['text']) for run in block['runs'])
            style=' class="equation"' if kind=='equation' else ''
            columns[col].append(f'<p{style}>{content}</p>')
        elif kind=='table':
            body=[]
            for i,cells in enumerate(value):
                content=''
                for j,cell in enumerate(cells):
                    tag='td' if i and j else 'th'
                    color={'+1':'positive','−1':'negative','-1':'negative'}.get(cell,'')
                    content+=f'<{tag} class="{color}">{fmt(cell)}</{tag}>'
                body.append('<tr>'+content+'</tr>')
            columns[col].append('<table>'+''.join(body)+'</table>')
        else:
            raise ValueError(f'unknown block {kind}')
    if not all(columns.values()) or len(closing)!=1:
        raise ValueError(f'incomplete plate {n}')
    panels=''.join('<section>'+''.join(items)+'</section>' for items in columns.values())
    fragment=(f'<article class="nativePlate" data-plate="{n}"><header><h1>{fmt(title)}</h1>'
              f'<p>{" ".join(lead)}</p></header><div class="panels">{panels}</div>'
              f'<p class="closing">{closing[0]}</p></article>')
    if page.get('states'):
        changes={}
        for pair,blocks in page['states'].items():
            if [b['kind'] for b in blocks]!=[b['kind'] for b in page['blocks']]:
                raise ValueError('state changed block sequence')
            changes[pair]=[svg_file(b['value'],title) if b['kind']=='diagram' else b['value']
                           for b in blocks if b['kind'] in ('diagram','caption')]
            if any(b!=a for b,a in zip(blocks,page['blocks']) if b['kind'] not in ('diagram','caption')):
                raise ValueError('unmapped interactive changes')
        payload=escape(json.dumps(changes,ensure_ascii=False))
        fragment=fragment.replace('</article>',f'<template class="pairs">{payload}</template></article>')
    (folder/f'plate-{n}.html').write_text(fragment)
    return fragment,dict(number=n,title=title,diagrams=figures)


def convert(source, out):
    source=source.resolve()
    if out.exists():
        raise ValueError(f'choose a new output directory: {out}')
    tex=source.suffix=='.tex'
    if tex:
        pages=guide_tex.extract(source)
        digest=sha256(guide_tex.expand(source,source.parent).encode()).hexdigest()
    else:
        import guide_clebsch
        pages=guide_clebsch.extract(source)
        digest=guide_clebsch.SOURCE
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        articles,records=zip(*(render(p,folder,tex) for p in pages))
        alias=source.parent.parent.name if tex else source.parent.name
        notation=guide_symbols.resolve(alias,[p['title'] for p in pages],source.with_name('notation.json'))
        source_name=source.relative_to(HERE.parents[1]).as_posix() if source.is_relative_to(HERE.parents[1]) else source.name
        runs=inventory(pages,tex)
        manifest=dict(alias=alias,math_runs=runs,guide_source=source_name,
                      source_sha256=digest,plates=records,notation=notation)
        (folder/'guide.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
        if notation:
            report=review(runs,notation['plates'],guide_symbols.paper_symbols(alias))
            (folder/'notation-review.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
        site=HERE/'guide_web'
        # Share the site's Atlas and Carbon variables without its global layout rules.
        css=(ASSETS.parent/'site.css').read_text()
        themes=re.findall(r'^:root(?:\[data-theme=carbon\])?\s*\{[^}]*\}',css,re.M)
        if len(themes)!=2:
            raise ValueError('Expected the two site theme blocks')
        (folder/'guide.css').write_text('\n'.join(themes)+'\n'+(site/'guide.css').read_text())
        shutil.copyfile(site/'symbols.js',folder/'symbols.js')
        shutil.copyfile(site/'guide.js',folder/'guide.js')
        for name in ('fonts.css','ibmplexmono-LICENSE.txt','stixtwotext-LICENSE.txt'):
            shutil.copyfile(ASSETS/name,folder/name)
        for name in re.findall(r'url\(([^)]+)\)',(folder/'fonts.css').read_text()):
            shutil.copyfile(ASSETS/name,folder/name)
        dist=ASSETS/'package/dist'
        for name in ('katex.min.js','katex.min.css'):
            shutil.copyfile(dist/name,folder/name)
        shutil.copytree(dist/'fonts',folder/'fonts')
        shutil.copyfile(dist.parent/'LICENSE',folder/'katex-LICENSE')
        html=(site/'guide.html').read_text().replace('@title',escape(pages[0]['title']))
        html=html.replace('@notation',json.dumps(notation,ensure_ascii=False).replace('<',r'\u003c'))
        (folder/'index.html').write_text(html.replace('@plates','\n'.join(articles)))
        shutil.copytree(folder,out)
    return len(pages),sum(len(p['diagrams']) for p in records)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path,help='trusted guide TeX or the Clebsch interactive source')
    parser.add_argument('--out',required=True,type=Path,help='new preview directory')
    args=parser.parse_args()
    plates,figures=convert(args.source,args.out)
    print(f'{plates} plates, {figures} vector diagrams, {args.out}/index.html')
