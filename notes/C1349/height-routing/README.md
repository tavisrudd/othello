# Height-plan chart routing: arithmetic inputs only

From the Othello repository root:

```sh
nix develop path:$HOME/src/ergodis/nix -c bash notes/C1349/height-routing/replay.sh --native
bash notes/C1349/height-routing/replay.sh --check
```

Both modes were run. Actual fresh calculation order was native Ergodis, Evolve, then the independent Python standard-library Fraction checker. No other computation engine was used. The certificate checks rational parameter identities, residue/chart membership and valuations for the single specified parameter u=3/2. It computes no heights, frame constants, geometric extension or gate decision.

The native rational adapter uses exact reduced i128 fractions for these bounded inputs, with Ergodis FieldElement<Prime<11>> arithmetic for the exceptional-branch positive/negative controls. It checks z=261, w=81/29, c=1/58 and the supplied canonical base factors. The point-count/line routines are not run. The discriminant is computed from the supplied equation (-3024,-26136); its valuation at 29 is three. The checker does not independently run a minimal-model algorithm.

The two different targets are explicitly distinguished:

- j(E_z)=j(R_w), where E_z is the supplied curve and R_w is the reciprocal root curve transported to that common target.
- j(E_w)=j(R_z), the target for the AA family evaluated at w. This is different from j(E_z) at this parameter.

The formulas checked are j(E_x)=(x+27)(x+243)^3/x^3 and j(R_x)=(x+3)^3(x+27)/x. At primes 2,3, respectively, the target E_z has j-valuations (14,2), while E_w has (14,3). The certificate records their nonnegative valuations, the arithmetic input to a potential-good-reduction criterion; it does not construct good models. The other routing data are v2(z+27,w+27)=(5,5), v3(z,w)=(2,4), v29(z,w)=(1,-1), and (u,z,w) modulo 11=(7,8,10).

Evolve checks the finite normalized coordinate on 22 distinct rational lifts u=3/2+11j+121t, 0<=j<11. Training uses t=0 and holdout t=1, with feature e=(u²−5)/11 modulo 11. The true label means the normalized chart is defined and z=5−64/e is 8 modulo 11. The target unit is e=−1/4=8 modulo 11; each partition has one positive, one undefined-chart control e=0 and nine other-unit controls. Evolve learns e=8 with perfect holdout. This checks this finite set only, not the whole exceptional line. The separate static control u=7 has the same u residue 7 but e=4 and z=0 modulo 11, distinguishing parameter residue from normalized coordinate. The independent Fraction replay checks the rational lifts, labels and native transcript exactly because the native/Evolve interfaces do not independently certify the adapter's rational simplifications.

Replay is root-relative and creates scratch only within this directory, removing it and the temporary executable on exit. It caps compilation at 120 seconds, Evolve at 30 seconds and virtual memory at 4 GiB. Native artifacts must already exist; no core/library rebuild is performed. Override ERGODIS_RLIB and EVOLVE_RUNNER to use relocated files with identical hashes. Defaults are in the user's cache.

Pinned compiler: Rust 1.95.0, commit 59807616e1fa2540724bfbac14d7976d7e4a3860. native-env.sh enforces that compiler and these artifact SHA-256 values:

- Ergodis rlib: 7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066
- Evolve runner: 0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6

The shell/pin utility and Evolve orchestration pattern reuse C1356 verification implementation. The mathematical formulas reuse family-transfer inputs; input-SHA256SUMS separately pins those sources at accepted paper revision `36fd39db5`. Replay reads their exact blobs from Git revision `36fd39db5374ee1964a9fb2254f9b3b8263d18b5`, rather than the moving working tree. This notes-only replay therefore requires that revision in the local repository. Python files use Black 25.1.0; native.rs uses the pinned rustfmt. SHA256SUMS covers all durable files except itself; sizes.txt records byte counts of the other files. Portable replay recomputes and compares native.txt; native replay also reruns and compares Evolve.
