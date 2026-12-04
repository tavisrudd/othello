# Verifying the finite matrix and using the recognition test

The [computational referee packet](referee/README.md) provides a versioned
archive, integrity checks, public dependency build instructions, a claim-to-file
map and the exact theta row and column witnesses. The archive omits the PDF.

From the paper directory run `make check` or `python3 verification/check.py`. The portable part requires Python 3.11 or later with its standard library. It verifies file hashes, theorem statements and their evidence links, then performs the following independent arithmetic checks in a few seconds.

- Read all 11,520 labelled rows (three pairs times 3,840 signed permutations) of the compressed wall table. Recompute the permutation characters, check that each signed permutation occurs exactly once for each pair, and sum all 357,120 support contributions. The results before normalization are 0, 0 and 329121792. Division by \(4\cdot243\cdot4\cdot7680\) gives the last height coefficient \(496/45\). This checks aggregation from recorded rows. It assumes the geometric cells, weights and row generation.
- Row-reduce the retained theta evaluation matrices at 31 independently of the native generator. On both cubics the selected sheet gives rank 14 on actual line sums and 15 with the ambient rows. The other sheet gives rank 15 on the line sums. Both displayed normalized residue vectors annihilate all line-sum rows and are detected by an ambient row. The lifted cofactor formula uses the geometric existence of the invariant section in characteristic zero. Neither matrix ranks nor the projective coefficient specification fix a real metric scale.
- Regenerate the two smoothness tests at 23 on the CM fibre; compare their canonical JSON output to the retained certificate.
- Regenerate the interval arithmetic for the Néron periods and scaled coefficient from the companion paper’s derivative interval.
- Run the exact recognition comparator against synthetic positive, negative, boundary and ambiguous intervals, including the prespecified two-tier schedule. To supply a measured interval for the absolute determinant, run:

```sh
python3 verification/test-regulator.py LOW HIGH --height 100
python3 verification/test-regulator.py LOW HIGH --height 1000
```

Substitute positive rational or decimal endpoints. The height-1000 command preserves the original width for the 29 earlier centers and uses the narrower width only at the 462 new centers. `HIT` identifies a unique band containing the interval. `MISS` excludes this bounded list only; partial overlap and multiple intersections are reported separately. The regulator has no measured interval yet.

## Geometric inputs shipped with the note

At release the standalone repository **sym5-fano-heights** will be the public home of the manuscript and this supplement. In the research checkout the commands below run from `papers/sym5-fano-heights/`. In the standalone repository they run from its root. The bundled inputs and replay generators are covered by the accompanying SHA-256 manifest. Build the public Ergodis dependency and set `ERGODIS_RLIB` as described in the referee packet before running the native commands below.

```sh
(cd verification && sha256sum --strict -c SHA256SUMS)
python3 verification/crossing-example.py
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/wall/plane-witness.sh
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/wall/replay.sh --offsets
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/wall/control.sh --sample
nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/theta/replay.sh --line-inputs
bash verification/theta/replay.sh
```

These commands cover three boundaries between geometry and the tabulated arithmetic.

- The first native wall witness computes the residue Grassmannian Jacobian, Hensel jet and five elliptic reductions for the plane of offset 42000. The offsets replay generates the component incidences and 45 squares from the marked lines. The portable crossing replay locates that plane in square 31, solves the interior intersection and obtains +128 in the third support sum. The single-row native control computes the other crossings and all 31 anchor values in the same row using scalar determinants. The portable example also calculates the separate three-division correction −216.
- For all 62 reciprocal orbit representatives on the same squares, use `nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/wall/control.sh --all`. The independent scalar solver checks every support on each representative. For regeneration of the entire retained table use `nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/wall/replay.sh --full`. These longer commands use `choom` and take `HEIGHT_WORKERS=1` by default (maximum twelve). Agreement between two counters tests the intersections on the supplied charts. The proof in the manuscript establishes coverage and multiplicity of the charts.
- The native theta command regenerates the sampled Grassmannian lines, the minor positions, and the two residual cofactor vectors. The final command uses `uv`, SymPy 1.14.0 and python-flint 0.9.0 to reconstruct both row matrices from the lines, including the good-reduction embedding, torsion coordinates and descent multipliers specified by `theta/descent.py`. It compares the selected sheet’s accepted sample IDs. These calculations specify the algebraic kernel projectively via the lifting argument. The comparison with the complex fits and their unmeasured absolute scales remains separate.

The Rust sources use the Ergodis matrix library. In the Nix compiler shell set `ERGODIS_RLIB` to the absolute path of a compiled Ergodis rlib built with that compiler if the default build path is unavailable. The first two commands and `python3 verification/check.py` require no Rust build or earlier checkout. Full native replay needs the public Ergodis checkout and build specified in the referee packet; the source registries describe the historical evidence below.

## Geometry and full regeneration

The [replay index](replay-index.org) describes the original independent runs, deferred generators, platforms, tool versions, seeds and controls. Its original in the research checkout is [notes/C1339/stage5-replay-index.org](../../../notes/C1339/stage5-replay-index.org), at commit `d8245ee19`. The [family proof](../../../notes/C1339/report--family-height-probe.org) and [real-arc check](../../../notes/C1339/report--banana-sunrise-probe.org) extend that index through `599129d11`. These links and the following commands assume the Othello checkout. The portable inputs in this directory suffice to rerun the arithmetic listed above independently of that checkout.

From the Othello root:

```sh
python3 notes/C1339/stage5-replay/check.py
nix develop ../ergodis/nix -c bash notes/C1339/stage4-marking/replay.sh --check
nix develop ../ergodis/nix -c bash notes/C1339/stage4-finite/dyadic-replay.sh
nix develop ../ergodis/nix -c bash notes/C1339/stage4-weights/full-replay.sh --check
nix develop ../ergodis/nix -c bash notes/C1339/stage4e-section/replay.sh --check
nix develop ../ergodis/nix -c bash notes/C1339/stage4d-recognition/replay.sh
```

The first command verifies stored bytes. The full weight run is a separate computation of about 1.7 core-hours on the reference host. Follow the [theta recovery instructions](../../../notes/C1339/stage4e-section/README.md) for the chart, descent and lifting stages, including the evaluation row sampling modes. The stored-rank check reads those rows. The generators need a compatible native library and its Nix compiler. The 62-orbit check recomputes the second diagonal with another integer implementation on the same geometric inputs. Both methods rely on the chart coverage, slope and multiplicity arguments in the manuscript.

[Arithmetic factor proofs and inputs](../../../notes/C1339/report--leading-term-precision.org) · [period and target interval](../../../notes/C1339/report--bsd-recognition.org) · [atlas of numerical controls](../../../notes/C1339/report--level-three-diagonals.org). Costs and fitted complex values are empirical or conditional. No numerical run here measures a target entry or provides a leading-term equality. No Lean proof is asserted.

## Statement coverage

The [claim map](claim-map.json) pins all thirteen theorem-like statements in the manuscript, including its open problem. Each records absent formal coverage. The [dependency graph](dependency-graph.dot) lists the authored statement-level dependencies, imports, and arithmetic bundles. The dependency checker covers statements, not all steps inside their proofs. The [source registry](imported-sources.json) records conventions, and the [evidence registry](evidence.json) identifies the arithmetic checks and their inputs.
