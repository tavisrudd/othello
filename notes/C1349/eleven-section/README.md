# Family heights at eleven on the fibre 3/2

The family-frame contributions at eleven are zero in both diagonal entries and $144\log 11$ in the mixed entry. The [proof](report.org) identifies the positive exceptional component, excludes the horizontal marked images at the good Gauss point, and gives the sign on the other sheet.

Run from the Othello checkout.

~~~sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/eleven-section/replay.sh --native
bash notes/C1349/eleven-section/replay.sh --check
~~~

The native run executes Ergodis, then Ergodis-Evolve, then the independent rational replay. Both modes compare their regenerated outputs byte for byte. The scripts bound compilation at 120 seconds, Evolve at 30 seconds and virtual memory at 4 GiB.

- **Section and model.** At $u=3/2$, the chart coordinates are $e=-1/4$, $z=261$, $w=81/29$ and $c=1/58$. The two residues of $t(t-5)(t+27)$ are 4 and 2. The short equation becomes $y^2=x^3-3024x-26136$ after dividing the coordinates by $96^2,96^3$. Its discriminant is a unit at eleven.
- **Marked smoothness.** [native.txt](native.txt) gives all four markings in $\mathbf F_{11}[\theta]/(\theta^2-2)$, the values of the support polynomial from Proposition 5.3, and specialized maximal-minor witnesses. The determinant polynomials are imported from the paper's [exceptional-open certificate](../../../papers/sym5-fano-heights/verification/exceptional-open/README.md). The check here evaluates them at the four marked parameters.
- **Norm and controls.** For the imported positive exceptional order $m=17694720$, the two divisions give $2m/32=1105920$ and $1105920/(2N)=144$. The negative section has the opposite sign. The seed $u=7$ reduces to the excluded point $z=0$. The [Evolve transcript](evolve.json) records 22 training and 22 holdout cases. Each set covers all eleven residues of $e$, with both candidate signs on each lift. The test requires the two open conditions and the correct sheet. The excluded $e$ residues are 0, 2 and 4.
- **Independent check.** [check.py](check.py) uses exact fractions and a separate implementation of arithmetic in the quadratic residue extension. It checks the parameter and curve identities, the marked evaluations and every finite label because the finite-field kernel and Evolve predicate alone cannot verify the rational identities. Statement 3 of the report proves the specialization for arbitrary sections on the smooth open.

[snapshot-SHA256SUMS](snapshot-SHA256SUMS) pins the source blobs at Othello revision 36fd39db5, including the published pencil certificate. [input-SHA256SUMS](input-SHA256SUMS) pins the [compiler and artifact validator](../height-routing/native-env.sh). The native replay uses Rust 1.95.0 in the pinned Nix shell and verifies both the Ergodis library and Evolve binary. For relocated identical artifacts, set ERGODIS_RLIB and EVOLVE_RUNNER. [SHA256SUMS](SHA256SUMS) covers the proof, sources and compact outputs. [sizes.txt](sizes.txt) gives their byte counts.
