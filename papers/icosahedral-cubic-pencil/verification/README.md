# Verification guide

Each directory carries `SHA256SUMS`; `make hashes` checks them all and `make evidence` replays every
program and compares its output with the stored certificate byte for byte.

| Directory            | Program            | Certifies                                                                                                   | Replay (from the directory)                                                           |
|----------------------|--------------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| `dictionary`         | `dictionary.py`    | invariance of s and c; the invariant cubics form a pencil; (h−1)Σx³ + 6g₃ = hs + 3c; discriminant and Fricke identities | `uv run --no-project --with sympy==1.14.0 python -I dictionary.py --check`  |
| `theorem-a`          | `theorem_a.py`     | Theorem 3.2 (1)–(4) exactly over ℚ(ζ₅): tensors, Pfaffian identity, map, resultant, Wronskian, fibres, j = 71³/2160 | `uv run --no-project --with sympy==1.14.0 python -I theorem_a.py --check`   |
| `theorem-a`          | `check_modp.py`    | independent check modulo 11, 31, 41, 61, 71, 101, 131 by a different method                                 | `uv run --no-project python -I check_modp.py`                                          |
| `modular`             | `modular.py`       | Hauptmodul and Fricke identities, q-expansions, the class-number-one table                                 | `uv run --no-project --with sympy==1.14.0 python -I modular.py`                        |
| `modular`             | `fermat.py`        | the Fermat cubic is the member h = −√−3                                                                     | `uv run --no-project --with sympy==1.14.0 python -I fermat.py`                         |
| `modular`             | `pointcount.py`    | #X_h(𝔽_p) = 1 + p + p² + p³ − 5p·a_p(R_z) for 7 ≤ p ≤ 23 (evidence)                                         | `uv run --no-project --with numpy==2.5.4 python -I pointcount.py`                      |
| `modular`             | `lattice.py`, `cm27.py` | fixed subgroups and the z = 27 endomorphism order in the six-axis lattice model                       | `uv run --no-project --with sympy==1.14.0 python -I lattice.py` (likewise `cm27.py`)  |
| `klein`               | `klein.py`         | Klein's cubic is the member z = 5 + 8√−11, exactly over ℚ(ζ₁₁)                                              | `uv run --no-project --with sympy==1.14.0 python -I klein.py`                          |
| `klein`               | `klein_count.py`   | point-count cross-check over 𝔽₂₃ and 𝔽₃₁                                                                    | `uv run --no-project --with numpy==2.5.4 python -I klein_count.py`                     |
| `universal-section`  | `generic.gp`       | the torsor class is ±δ(P₂): the δ(P₂) cubic is irreducible over ℚ(h) and has a root in ℚ(ρ)                 | `gp -q -f generic.gp < /dev/null` (PARI/GP 2.17.3)                                     |
| `universal-section`  | `sections.gp`      | closed forms of P₁, P₂ and that they lie on R_z                                                             | `gp -q -f sections.gp < /dev/null`                                                     |

Programs without `--check` print their certificate; compare with the stored `.json` or `.out` file.
Trust boundary: SymPy and PARI/GP polynomial arithmetic and factorization are trusted executions.
