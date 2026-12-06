# Real height transport at the fibre 3/2

The absolute height determinant of the two named full traces at this fibre lies in **[231288910.339036595154, 231288910.339036595155]**. The global matrix is negative definite.

The calculation follows the two marked Fano normal functions in the family frames. The direct diagonal starts from the chordal normalization, the mixed entry from the CM normalization, and the reciprocal diagonal uses the direct value at 18 divided by 243. Two contours reach each new endpoint. [Proof and numerical bounds](report.org) · [Full-trace finite matrix](../finite-matrix/report.org)

Run the portable arithmetic check or the native route check from the Othello root.

```sh
bash notes/C1349/arch-transport/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/arch-transport/replay.sh --native
```

The native Ergodis calculation checks the contour data and reciprocal arguments. The exact checker verifies the induced action on the cup. Ergodis-Evolve then tests the crossing predicate on held-out cases. The route calculation also gives rational distance bounds. The analytic step needs complex ball periods, validated Taylor integration with incoming-error propagation, and complex Hodge solves. The existing Ergodis ball routines provide elementary operations. The heights note supplies the validated solver for the differential system used here. [Route data](route.json) · [Pinned source hashes](source-SHA256SUMS)

To recompute the analytic certificates, set `GREEN_PYTHON` to a Python interpreter with python-flint 0.9.0, or use `python3` with that package installed. The reference computation used Python 3.12.12 and FLINT 3.6.0. Run each command from the Othello root. The script extracts its mathematical inputs from Git revision 85026e5ee after verifying the source hashes.

```sh
bash notes/C1349/arch-transport/replay.sh --transport diagonal
bash notes/C1349/arch-transport/replay.sh --transport mixed
bash notes/C1349/arch-transport/replay.sh --transport assemble
```

With uv installed, the dependencies can also be supplied by prefixing a replay command with `uv run --no-project --with-requirements papers/sym5-fano-heights/verification/green/requirements.txt`.

On the reference host, the diagonal transport took about eight minutes and the mixed transport about three and a half minutes. The assembly takes less than a second.

The diagonal and mixed certificates store exterior integer endpoints in units of 10⁻¹⁸ and the step counts for each path. The final certificate stores the global entries and the determinant in units of 10⁻¹². The portable checker uses Python fractions and explicit positive logarithm series to verify the final enclosure independently of Arb. Each analytic invocation is single-process, has a 650-second solver limit and uses a shell limit of 4 GiB of virtual memory. [Diagonal paths](diagonal.json) · [Mixed paths](mixed.json) · [Global enclosure](regulator.json) · [Independent arithmetic](check.py)
