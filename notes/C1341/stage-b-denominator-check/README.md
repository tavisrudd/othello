# All-prime denominator identities

From the Othello root:

    bash notes/C1341/stage-b-denominator-check/replay.sh

The replay uses exact polynomial and rational-function arithmetic. It
checks the generalized Weierstrass model and discriminant, the Gauss
units, the change to the polynomial frame, the Higgs coefficient, and
the source scale. It also reads the independently certified normalized
coefficient error and converts it to a raw middle-coefficient bound
using the fixed leading coefficient.

The replay verifies the numerical cutoff and algebraic identities.
The report explains which integral filtered cycle-class comparison
is needed to apply the denominator bound to the Fano class.
