# Reduction of the Fano elliptic target at 29

The certificate enumerates the 29 affine classes [a:1] in order of
least nonnegative residue and the point [1:0]. Its columns give the
binary forms from C1358, their product, the discriminant of the short
Weierstrass equation, and its invariant c4, all reduced modulo 29.
At a zero of the discriminant, nonzero c4 certifies multiplicative
reduction throughout that residue disc. The 29-adic classification is
the only new numerical calculation in the report. The proof of failure
of local rigidity uses characteristic-zero tame lifts.

Run from the Othello root.

~~~sh
bash notes/C1359/verification/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1359/verification/replay.sh --native
~~~

The first command checks the manifests and every row with Python 3
integer arithmetic, including the discriminant identity before reduction.
The second regenerates both outputs byte for byte before the integer
check. It needs the compatible native library and Evolve executable
identified by SHA-256 in [native-env.sh](native-env.sh), and rustc
1.95.0 from the indicated toolchain. Their default locations are in
[run-native.sh](run-native.sh). Use ERGODIS_RLIB and EVOLVE_RUNNER for
installations in other locations.

The primary calculation used Ergodis field arithmetic, followed by
Evolve blind holdout in the worker session. The learner saw the value
of NDP and the independently evaluated zero-discriminant label. The
training set includes both D roots. The holdout contains both N roots
and infinity. Opposite finite residues stay together. This diagnostic
checks its predicate only on the finite table. The independent
integer-arithmetic check was added after both steps to verify the table
and its scaling without these compiled artifacts. The native result and
the integer check use the same curve model.

[input-SHA256SUMS](input-SHA256SUMS) pins the imported Othello texts
at the snapshot recorded in the replay. [SHA256SUMS](SHA256SUMS) and
[byte-counts.tsv](byte-counts.tsv) identify the generators, outputs,
and replay inputs.
