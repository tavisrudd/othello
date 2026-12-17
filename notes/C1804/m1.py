"""Manuscript-specific paths, TeX vocabulary and guide captions for the second reader."""
import re
from m1_manuscript import ROOT


def profile():
    main = (ROOT/'cubic_stabilization_m1.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$', main, re.M))
    plates = re.findall(r'^\[!\[Plate \d+\. (.+?)\]\(visual_proof/pages/page-\d+.png\)', (ROOT/'README.md').read_text(), re.M)
    assert len(plates) == 11 and macros[r'\PP'] == r'\mathbf P'
    return dict(directory='../cubic-stabilization-m1/', pdf='irrationality_after_one_stabilization.pdf',
                macros=macros, plates=plates, start='thm:every-cubic',
                sections={'paper-start':'thm:every-cubic', 'sec:introduction':'thm:every-cubic',
                          'sec:cubic-proof':'prop:universal-rank-two-residue',
                          'sec:blowup-centers':'prop:atomic-lowdim',
                          'sec:split-basis':'prop:cubic-block-data'})
