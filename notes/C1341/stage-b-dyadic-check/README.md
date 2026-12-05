# Dyadic gluing finite checks

From the Othello root, use a compiler matching the Ergodis library.

    nix develop ~/src/ergodis/nix -c bash notes/C1341/stage-b-dyadic-check/replay.sh

Set ERGODIS_RLIB to reuse a different compatible library artifact. The replay
reuses the native C1339 rank driver for each orbit-span and centralizer rank.
The driver source and replay inputs are covered by the checksum list.

The exact checks compare the Tao matrix's Gram and Smith data, enumerate both
kernel eigenspaces over the field with four elements, and check the factor
through zeta-1 at three. Symbolic polynomial arithmetic checks the torsion
discriminant and irreducibility controls, the reciprocal 3-line, the formal
2-torsion polynomial and the regular-cover parameter. The report supplies the
arguments passing from these finite checks to the finite flat group schemes.
