"""Read the pilot's LaTeX into one navigable article, retaining PDF labels."""
import re
import subprocess
from html import escape

import illustrations
import numbering
import notation
import paper_routes  # notation adds papers/scripts to the path
import json

ROOT = numbering.ROOT


def link_local_paper(match, site):
    """Link our bibliography titles only when both page title and DOI agree."""
    entry = match[0]
    title = re.search(r'T\.\sRudd, <em>([^<]+)</em>', entry)
    doi = re.search(r'href="(https://doi.org/[^"]+)"', entry)
    if title and doi:
        for page in paper_routes.pages(site/'paper', '*/index.html'):
            source = page.read_text()
            if f'<h1>{title[1]}</h1>' in source and doi[0] in source:
                return entry.replace(title[1], f'<a href="paper/{page.parent.name}/">{title[1]}</a>', 1)
    return entry


def article(dest):
    labels = numbering.extract()
    figures = iter(illustrations.extract(dest))
    source = (ROOT/'body.tex').read_text()
    main = (ROOT/'main.tex').read_text()
    title = re.search(r'\\title\{(.*?)\}', main, re.S)[1].replace('\\\\\n', ' ')
    author = re.search(r'\\author\{(.*?)\}', main)[1]
    date = re.search(r'\\date\{(.*?)\}', main)[1]
    abstract = main.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
    bib = re.findall(r'^\\bibitem\{([^}]+)\}', source, re.M)
    markup = []

    def mark(html, block=True):
        markup.append(html)
        tag = f'READERTAG{len(markup)}END'
        return '\n\n'+tag+'\n\n' if block else tag

    def ref(m):
        kind, key = m.groups()
        n = labels[key]['number']
        text = f'({n})' if kind == 'eqref' else n
        return mark(f'<a href="#{key}">{text}</a>', False)

    def cite(m):
        note, keys = m.groups()
        tail = ', '+note.replace('~',' ').replace('--','–') if note else ''
        links = [f'<a href="#bib-{k}">{bib.index(k)+1}</a>' for k in map(str.strip,keys.split(','))]
        return mark('['+', '.join(links)+escape(tail)+']', False)

    def section(m):
        name, key = m.groups()
        if key:
            name = labels[key]['number']+' '+name
        else:
            key = name.lower().replace(' ','-')
        return mark(f'<h2 id="{key}">{name}</h2>')

    def equation(text):
        match = re.search(r'\\label\{([^}]+)\}', text)
        key = match[1]
        tex = text.replace(match[0],'').strip()
        n = labels[key]['number']
        # Only split independent top-level expressions. Never divide a
        # matrix, a grouped formula or a pair of variable-size delimiters.
        parts = tex.split(r'\qquad')
        if any(r'\begin' in t or t.count('{')!=t.count('}') or
               t.count(r'\left')!=t.count(r'\right') for t in parts):
            parts = [tex]
        spans = ''.join(f'<div>\\[{escape(t.strip())}\\]</div>' for t in parts if t.strip())
        return mark(f'<div class="equation" id="{key}"><div class="expressions">{spans}</div>'
                    f'<a href="#{key}">({n})</a></div>')

    def align(m):
        return ''.join(equation(row.replace('&','')) for row in m[1].split(r'\\'))

    proofs = set()
    previous = None

    def statement(m):
        nonlocal previous
        kind, name, key, body = m.groups()
        if kind == 'proof':
            override = re.search(r'\\proves\{([^}]+)\}',body)
            key = override[1] if override else previous
            assert key and key not in proofs, key
            proofs.add(key)
            head = name or 'Proof'
            opening = f'<div class="written" id="proof-{key}" data-for="{key}"><h4>{head}.</h4>'
            closing = '<span class="qed" aria-label="End of proof">□</span></div>'
        else:
            previous = key
            head = f'{kind.title()} {labels[key]["number"]}'
            opening = (f'<div class="statement" id="{key}" data-for="{key}"><h3>'
                       f'<a href="#{key}">{head}</a> {name}</h3>')
            closing = '</div>'
        return mark(opening)+body+mark(closing)

    raw = source.split(r'\begin{thebibliography}')[0]
    raw = raw.rstrip().removesuffix('\\begingroup\n\\raggedright\n\\small')
    raw = raw.replace(r'\appendix','')
    raw = re.sub(r'\\begin\{(figure|table)\}.*?\\end\{\1\}',lambda m:mark(next(figures)),raw,flags=re.S)
    raw = re.sub(r'\\(eqref|ref)\{([^}]+)\}',ref,raw)
    raw = re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
    raw = re.sub(r'\\section\*?\{([^}]+)\}(?:\\label\{([^}]+)\})?', section, raw)
    raw = re.sub(r'\\begin\{(lemma|proposition|theorem|proof)\}(?:\[([^]]+)\])?(?:\\label\{([^}]+)\})?%?(.*?)\\end\{\1\}',statement,raw,flags=re.S)
    assert proofs == {k for k,v in labels.items() if v['kind'] in ('theorem','lemma','proposition')}
    raw = re.sub(r'\\(?:uses|imports|coverage|evidence|lean|proves)\{[^}]*\}%?', '', raw)
    raw = re.sub(r'\\begin\{equation\}(.*?)\\end\{equation\}',lambda m:equation(m[1]),raw,flags=re.S)
    raw = re.sub(r'\\begin\{align\}(.*?)\\end\{align\}',align,raw,flags=re.S)
    raw = re.sub(r'\\item\[([^]]+)\]',r'\\item \\textbf{\1} ',raw)
    raw = re.sub(r'\\paragraph\{([^}]+)\}',r'\\textbf{\1} ',raw)
    raw = mark(
        f'<h1 id="paper-start">{escape(title)}</h1><p class="byline">{author} · {date}</p>'
        '<div class="reader-feedback">Experimental reader · '
        '<a href="mailto:tavis@damnsimple.com?subject=Reader%20feedback%20%E2%80%94%20Noise%20Chooses%20Six%20States">'
        'Email feedback</a></div><h4>Abstract</h4>'
    )+abstract+raw
    raw += mark('<h2 id="references">References</h2><ol class="bibliography">')
    for key, entry in re.findall(r'\\bibitem\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',source,re.S):
        raw += mark(f'<li id="bib-{key}">')+entry+mark('</li>')
    raw += mark('</ol>')
    converted = subprocess.run(['pandoc','-f','latex','-t','html','--mathjax','--wrap=none','--fail-if-warnings'],
                               input=raw, text=True, capture_output=True)
    if converted.returncode:
        raise ValueError(converted.stderr[:500])
    html = re.sub(r'<p>(READERTAG\d+END)</p>', r'\1', converted.stdout)
    # Some headings contain a cross-reference, so expand in reverse order.
    for i, block in reversed(list(enumerate(markup,1))):
        token = f'READERTAG{i}END'
        if html.count(token)!=1:
            raise ValueError(f'Lost marker {token} for {block[:90]}')
        html = html.replace(token,block)
    assert all(html.count(f'id="{key}"')==1 for key in labels)
    html = re.sub(r'<li id="bib-[^"]+">.*?</li>',
                  lambda m: link_local_paper(m, dest.parents[2]), html, flags=re.S)
    assert len(bib)==html.count('<li id="bib-')
    disclosure = source.split(r'\section*{AI assistance disclosure}')[1].split(r'\begingroup')[0]
    html = re.sub(r'(<h2 id="ai-assistance-disclosure">.*?</h2>\s*)<p>.*?</p>',
                  lambda m: m[1]+'<p>'+escape(disclosure.strip(), quote=False)+'</p>', html, flags=re.S)
    # Catch dropped cross-references, citations and custom hypothesis tags.
    assert html.count('href="#bib-') == sum(len(keys.split(',')) for keys in
        re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}', source))
    assert len(re.findall(r'href="#(?:eq|fig|lem|tab|thm|prop|app|sec):',html)) == (
        len(re.findall(r'\\(?:eqref|ref)\{',source)) +
        sum(v['kind'] in ('equation','lemma','theorem','proposition') for v in labels.values()))
    assert html.count('<li><p><strong>(') == source.count(r'\item[')
    assert escape(disclosure.strip(), quote=False) in html
    symbols = json.dumps(notation.glossary(labels),ensure_ascii=False).replace('</',r'<\/')
    return html + f'<script id="notation" type="application/json">{symbols}</script>'
