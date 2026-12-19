"""Published icosahedral pencil paper, including its multipart proofs."""
from pathlib import Path

import clebsch_series as series
from clebsch_series import KINDS

ROOT = Path.home() / 'src/math-papers/chordal-conference-reconstruction'
PDF = ROOT / 'chordal_conference_reconstruction.pdf'


def source_text():
    main = PDF.with_suffix('.tex').read_text()
    return main, main.split(r'\end{abstract}')[1].replace(
        r'\texorpdfstring{\(D_n^\vee\)}{the dual of Dn}',r'\(D_n^\vee\)')


def extract(source):
    return series.extract(source, PDF)


def article(dest):
    main, source = source_text()
    return series.article(dest, main, source, extract(source), feedback='Chordal-Conference',
                          symbol_file='chordal_symbols.tex', counts=(18,23), own_papers=5, pdf_path=PDF)
