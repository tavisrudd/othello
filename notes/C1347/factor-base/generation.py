"""Enclose the strict prime-ideal generation test of BDF, Corollary 2.2."""
from pathlib import Path
from flint import arb, ctx

ctx.prec = 160
here = Path(__file__).parent
counts = [tuple(map(int, line.split())) for line in
          (here / "norms.txt").read_text().splitlines()]
if not counts or len(dict(counts)) != len(counts):
    raise ValueError("incomplete or duplicate norm input")

log_disc = 64*arb(2).log() + 49*arb(7).log() + 36*arb(11).log()
pi = arb.pi()
for cutoff in (6176, 6177):
    length = arb(cutoff).log()
    rhs = (log_disc - 48*(arb.const_euler() + (8*pi).log()) - 6*pi/2
           + (48*pi**2/2 + 24*arb.const_catalan())/length)
    lhs = arb(0)
    for norm, multiplicity in counts:
        assert norm >= 2 and multiplicity > 0
        power = norm
        while power < cutoff:
            lhs += (2*multiplicity*arb(norm).log()
                    * (1-arb(power).log()/length)/arb(power).sqrt())
            power *= norm
    margin = lhs-rhs
    if cutoff == 6177:
        assert margin > 0
    print(f"T={cutoff} prime-ideal count={sum(n for q,n in counts if q<cutoff)}")
    print(f"left minus right = {margin.str(18)}")
