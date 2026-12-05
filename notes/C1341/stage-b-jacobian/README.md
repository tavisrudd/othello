# Jacobian-ring span replay

From the Othello root, run with a compiler matching the Ergodis library.

    nix develop ~/src/ergodis/nix -c bash notes/C1341/stage-b-jacobian/replay.sh

Set ERGODIS_RLIB to reuse a different compatible Ergodis artifact.
The Python generator forms the actual cubic at t=3 on the sum-zero
hyperplane and enumerates projective points until ten independent
gradient-fibre differences are certified. The native driver performs
all matrix reductions and computes the socle annihilator.

The certificate records the degree-six ideal rank, the dimension of the
dual degree-five quotient, the rank of the pencil multiplication map
and the number of independent rank-two directions. These are statements
about the pure variation.
