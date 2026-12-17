"""The visual itinerary for the six-observation skewness paper."""
from skewness_manuscript import macros


def profile():
    sections = dict(intro='thm:central-density', sphere='prop:spherical-density',
                    residue='prop:absolute-residue', cycle='prop:real-cycle',
                    cm='prop:cm-scale', odd='prop:odd-valuations', bounds='lem:intervals')
    scenes = dict(intro='window', sphere='quartic', residue='resolve',
                  cycle='lattice', cm='primes', odd='primes', bounds='bounds')
    visuals = {sections[key]: name for key, name in scenes.items()}
    visuals.update({'cor:corner':'nodes', 'prop:cm-descent':'primes',
                    'eq:odd-power-of-two':'bounds'})
    return dict(directory='../skewness-k3/', pdf='main.pdf', start=sections['intro'],
                sections={'paper-start':sections['intro'],
                          **{'sec:'+k:v for k,v in sections.items()}},
                visuals=visuals, macros=macros(), products=['hd','dD','rs','tp','sw','xy','ma','nb'])
