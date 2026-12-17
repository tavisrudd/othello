"""Visual proof anchors for the stabilizer AME reader."""
import re
from ame_manuscript import ROOT


def profile():
    main = (ROOT/'main.tex').read_text()
    macros = dict(re.findall(r'^\\newcommand\{(\\\w+)\}\{(.+)\}$', main, re.M))
    return dict(directory='../ame-lu/', pdf='ame-lu.pdf', macros=macros,
                start='thm:quantitative-rounding',
                sections={'paper-start':'thm:quantitative-rounding',
                          'sec:introduction':'thm:quantitative-rounding',
                          'sec:dictionary':'prop:stabilizer-ame-support',
                          'sec:uniform-rounding':'thm:uniform-transport',
                          'sec:paths':'thm:path-barrier'},
                visuals={'thm:quantitative-rounding':'round',
                         'prop:stabilizer-ame-support':'cut',
                         'thm:uniform-transport':'match',
                         'cor:uniform-encoder':'encoder',
                         'thm:path-barrier':'path',
                         'cor:leakage-components':'components'})
