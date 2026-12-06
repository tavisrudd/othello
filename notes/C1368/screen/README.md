# Third-fibre selection and prediction

From the Othello root, with PARI 2.17.3 and Singular 4.4.1:

```sh
nix shell nixpkgs#pari nixpkgs#singular -c bash notes/C1368/screen/replay.sh --native
```

`--native` runs the Ergodis character census before its Evolve holdout and then independently checks the local models, graph charts and prediction. Set ERGODIS_RPC and EVOLVE_RUNNER if the release RPC and debug hadamard programs are outside the paths in the script. The diagnostic tests the order filter on alternating, disjoint primes. The analytic kernel is never invoked. The shorter `--check` replays from stored native counts. GP and Singular can be selected with the GP and SINGULAR environment variables.

The native census gives the exact elliptic traces at smooth split primes through 4000. Evolve has no Tate algorithm, local isogeny classifier or algebraic-closure Jacobian dimension operation. After the native and Evolve steps, PARI handles minimal models, polynomial factorization and elliptic curve arithmetic. Singular checks all eight projective charts. The existing family verifier independently computes point counts over the two graph fields. The Python integer verifier reuses the heights note's exact five-row minor calculation; the rules fitted to the two comparison fibres are in the owning report. The native counts do not measure a cycle.

The published graph evaluator is connected through graphs.py and fibre.py. Once the supervisor approves the separate workload, compile the published line enumerator and run each signed marking separately. Here P, SOURCE and S are the corresponding row of geometry.json; the working directory for this example is the Othello root.

```sh
cc -O3 -std=c17 papers/sym5-fano-family/verification/fibre-9-5/graphs/support/enumlines.c -o "$WORK/enumlines"
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 sage -python notes/C1368/screen/graphs.py marking "$P" "$SOURCE" "$S" --binary "$WORK/enumlines" --workers 4
```

The prime screen, the local-model output and the eight chart certificates are sufficient for the lightweight replay. Graph sums, heights, periods and analytic values are separate steps.
