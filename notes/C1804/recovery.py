"""Paper anchors shared by the proof explorer and the split reader."""
import re
from recovery_manuscript import ROOT


def profile():
    main = (ROOT/'compositional_recovery.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}(?:\[\d+\])?\{(.+)\}$', main, re.M))
    return dict(directory='../compositional-recovery/', pdf='compositional_recovery.pdf',
                macros=macros, start='thm:main',
                sections={'paper-start':'thm:main','sec:introduction':'thm:main',
                          'sec:recovery-equations':'thm:main',
                          'sec:relative-weights':'prop:associated-pair',
                          'sec:confinement':'thm:ungated-ranked-confinement'},
                visuals={'thm:main':'helpers', 'prop:associated-pair':'pair',
                         'thm:ungated-ranked-confinement':'outside',
                         'thm:minimal-support-confinement':'outside',
                         'prop:functional-label-separation':'alignment'})
