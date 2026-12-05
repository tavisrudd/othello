# Signed corners and absolute orders

The forty-five partial squares have side length two on a target of period six. The two labelled plane offsets at opposite corners determine both edge signs. For each pair, the native checker reads the geometric incidence record, tests the four possible signs modulo six, reconstructs both intermediate corners, and checks saturation by two-row minors. For each of the fifteen planes it tests the line with equation X + 2Y + 4Z = 0 in paired coordinates over the residue field. The line misses all ten sign nodes and lies in just one matching plane. This identifies its geometric and arithmetic component labels in statement 4 of the proof. [Incidence records](corners-incidences.txt) · [Native output](corners-native.txt)

Ergodis-Evolve trains on the first 23 boxes and holds out the other 22, testing all four sign choices on each box. Its exact predicate is zero opposite-corner coordinate mismatches. The independent portable replay reconstructs the corners with the paper's bounded checker and verifies every label. [Holdout](corners-evolve.json) · [Pinned sources](corners-pins.json)

For the worked crossing, the gcds of the maximal minors are 144 for the slope matrix and 9 for half that matrix. Their product divided by three gives jump 432. The five geometric signed sums aggregate to 329121792, giving reciprocal valuation mean 253952/3 relative to the identity. The one-way norm divides the direct family mean at infinity by 243. Subtracting the relative mean fixes the reciprocal identity order at −2678784. The checker also verifies the target orientation on both minimal equations and the folding coordinate 28x + 363. [Proof of the transfer and normalization](report.org) · [Exact calculations](corners-check.py) · [Results](corners.json)

Both modes of [replay.sh](replay.sh) include this check. To run it alone from the Othello root use either command below.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/tate29/corners.sh --native
bash notes/C1349/tate29/corners.sh --check
```
