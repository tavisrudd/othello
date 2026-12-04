# Detecting the two Fano classes at seven

[Proved by exact finite computation] The projected units in Paper B's “Cycles and units” corollary have local rank zero at the prime with \((e,f)=(2,3)\) and rank two at the prime with \((e,f)=(21,2)\). At the second prime, rows 13 and 19 of the output matrix are \((3,1)\) and \((6,0)\). Their determinant is \(1\bmod 7\). The columns represent six times the projected classes. Six is invertible modulo seven.

## Replay

From the Othello repository root with PARI/GP 2.17.3 and GNU coreutils:

```sh
bash notes/C1339/local-log-probe/replay.sh
```

Set `PARI_GP` to the GP executable if needed. The driver checks four file hashes, verifies the integral-basis hash against Paper B and compares fresh output byte for byte. The inputs occupy 8,624 bytes, the GP calculation 2,958, the certificate 500 and the driver 569. The computation takes seconds.

## Inputs and verification

[Imported] The polynomial and four unit vectors use the absolute model and the ordered PARI integral basis in Paper B. The marking is the orbit of the first line in the deposited calculation at 65731. Its six residues determine the chosen generator amongst all six automorphisms. The script checks the orbit, order and norms. The following source files are in Paper B's verification directory at Othello revision `6aaa8c2a`.

| Source | SHA-256 |
|--------|---------|
| descent_models.json | bb77c40465583e8c26b2dbed5d33ec8408547be6c62833f7bcc587322b05e2c4 |
| selmer_unit_coordinates.json | 73a8e80a75f0e5383788dd417801d0c896466d6d04065bd2983320280c3eda92 |
| residue_markings.json | ea1c1ca40d88d040c3eae864f2abce07eb3be6baac69dfeb91c9f57a43b71d33 |

[Proved] At a prime \(\mathfrak P\) over seven with ramification index \(e\), set \(k=\lfloor e/6\rfloor+1\). The local logarithm identifies \(1+\mathfrak P^k\) with \(\mathfrak P^k\), so every unit in \(1+\mathfrak P^{k+e}\) is a seventh power. This makes the indicated finite quotient exact. For each cyclic factor of order divisible by seven in the ray residue unit group, reduce its discrete logarithm modulo seven. For each unit apply the inverse-character weights \(3^j\bmod7\) to the six marked conjugates. Multiply the resulting matrix by the two kernel vectors from Paper B. The computation uses only exact number-field and finite abelian-group arithmetic.

The [determinant-line report](../report--determinant-line-probe.org) proves how this rank passes to integral local cohomology and then to the exterior product of the Bloch–Kato logarithms. The residues in the certificate are finite-group coordinates. The individual de Rham coordinates of the two labeled classes remain undetermined.
