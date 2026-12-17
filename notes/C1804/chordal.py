"""Paper anchors shared by the proof explorer and the split reader."""
import re
from chordal_manuscript import ROOT


def profile():
    main = (ROOT/'chordal_conference_reconstruction.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}(?:\[\d+\])?\{(.+)\}$', main, re.M))
    return dict(directory='../chordal-conference-reconstruction/', pdf='chordal_conference_reconstruction.pdf',
                macros=macros, start='thm:pencil',
                sections={'paper-start':'thm:pencil', 'sec:introduction':'thm:pencil',
                          'sec:two-graphs':'lem:conference-pair',
                          'sec:golden':'thm:frame-determinant',
                          'sec:pencil':'prop:singular-members',
                          'sec:reconstruction':'thm:reconstruction'},
                visuals={'thm:pencil':'pencil', 'prop:singular-members':'pencil',
                         'lem:conference-pair':'signs','lem:triangle-cubic':'signs',
                         'lem:aligned-four-sets':'balance',
                         'thm:frame-determinant':'volumes'})
