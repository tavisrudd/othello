"""Reader anchors for the released Clebsch code manuscript."""
import re
from rigidity_manuscript import ROOT


def profile():
    main = (ROOT/'clebsch_rigidity.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$',main,re.M))
    return dict(directory='../clebsch-rigidity/',pdf='clebsch_rigidity.pdf',
                macros=macros,start='thm:rigidity',
                sections={'paper-start':'thm:rigidity','sec:intro':'thm:rigidity',
                          'sec:hexagon':'def:hexagon','sec:chord-defect':'lem:chord-defect',
                          'sec:rigidity':'thm:rigidity','sec:code':'prop:decoding-oracle',
                          'sec:support-bipartition':'prop:invariant-support-bipartition',
                          'sec:conference-two-graphs':'thm:conference-two-graphs'},
                visuals={'thm:rigidity':'holes','prop:deep-holes-conic':'holes',
                         'prop:decoding-oracle':'decode','def:hexagon':'triples',
                         'lem:chord-defect':'triples','cor:decoder-brianchon':'triples',
                         'prop:invariant-support-bipartition':'signs',
                         'thm:conference-two-graphs':'signs'})
