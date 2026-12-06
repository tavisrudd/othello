# The period and leading-term comparison at 3/2

The integral symmetric-fifth period lies in [0.0000025945151716406368805321653369541662, 0.0000025945151716406368805321653369541663]. The quotient lies in [0.0165996662656953503, 0.0166120275306880102]. Both 289/17400 and 405/29³ survive the necessary arithmetic tests. [Derivation and limitations](report.org) · [Bounds and candidate list](comparison.json)

Run from the Othello root.

```sh
bash notes/C1349/period-comparison/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/period-comparison/replay.sh --native
GP=/path/to/pari-2.17.3/bin/gp bash notes/C1349/period-comparison/replay.sh --pari
```

The portable replay needs Python 3. It recomputes the rational AGM and Machin bounds, interval division, split Tate lattice index, residual arithmetic tests and bounded search. The native replay also runs the Ergodis discriminant and ordered-root checks, then the Evolve disjoint sign holdout. The seed validator checks the pinned Rust compiler, Ergodis library and Evolve executable. The code uses rational fixed-point endpoints because the native finite-field kernel and Evolve predicate do not implement the real elliptic period integral with a certified AGM error. PARI 2.17.3 supplies Tate's algorithm and the elliptic twist rank bounds, which those routines also do not implement. Its independent floating-point periods agree with the certified intervals. Each replay uses a 4 GiB virtual-memory limit. [Arithmetic inputs](input-SHA256SUMS) · [Local checks](invariants.txt) · [PARI output](local.txt)

The derivative summary is a byte-for-byte copy of the merged C1624 gate-fibre value.json (SHA-256 fb5eecaf9065a1f897a3e514dec29fa4f5dc255ced8c10962202e98ae7bd5de6). Its source verification commands are below, in the Ergodis private repository. The comparison replay consumes the certified enclosure and the accepted C1349 regulator. [Derivative snapshot](derivative.json) · [Full-trace regulator](../arch-transport/regulator.json)

```sh
cd "$HOME/src/ergodis-private"
sha256sum -c notes/C1624/gate-fibre/SHA256SUMS
python3 notes/C1624/gate-fibre/verify-summary.py
```
