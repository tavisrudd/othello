# C1374: sibling point counts over F_529 with native Ergodis

**Claim.** For the forward cubics g_t of the 23-adic 3-isogeny tower at the residues t = 9, 1, 13,
the nonrational roots modulo 23 are 1±7i, 9±6i and 3±7i in F_529 = F_23[i]/(i²+1). The root model
R_t of the tower paper (eq. root-model) is nonsingular at each and has

| step t | siblings | #R(F_529) | trace over F_529 |
|--------|----------|-----------|------------------|
| 9      | 1±7i     | 567       | −37              |
| 1      | 9±6i     | 493       | 37               |
| 13     | 3±7i     | 493       | 37               |

E' = 176c1 has trace 3² − 2·23 = −37 over F_529, so the transport characters at the siblings of
depths ≡ 2, 0 (mod 3) are nontrivial and those at depths ≡ 1 are trivial.

**Method.** Native Ergodis `PrimeQuadraticCharacter` (modulus 23). For a ∈ F_529,
χ_529(a) = χ_23(N a); so Σ_{x∈F_529} χ_529(x³+Ax+B) is the sum over x0 ∈ F_23 of the Ergodis
census over x1 ∈ F_23 of the degree-six F_23-polynomial N(f(x0 + x1 i)). The driver itself does the
F_529 arithmetic and the exhaustive root search (529 candidates per quartic), because Ergodis finite
fields have order at most 256. Ergodis-Evolve was not used: it refines abstractions of solver
searches, and an exhaustive character census has no search to refine.

**Replay** (from the Othello root, inside `nix develop ~/src/ergodis/nix`, rustc 1.95.0):

```sh
bash notes/C1374/ergodis-siblings/replay.sh "$ERGODIS_RLIB"
```

`ERGODIS_RLIB` is a native Ergodis library built by that compiler (here
`~/.cache/ergodis/target/ergodis-private/release/deps/libergodis-ec1a4cab75a864ea.rlib`, Ergodis
commit 17785ddd). The script checks `SHA256SUMS`, compiles `siblings.rs`, and compares its output
byte for byte with `siblings.json`. Run time is under a millisecond.

| file          | bytes | SHA-256                                                          |
|---------------|-------|------------------------------------------------------------------|
| siblings.rs   | 4653  | 3a0f8051444f8bd00b933c837a96bb47ab371e752e805711340d8132dca43e69 |
| siblings.json | 601   | 93d85cb3bdf75fca23379c4c305823c2a57a453f1e8271c8d8c034fa9803a134 |

**Independent replay.** The paper package recomputes the same counts by direct enumeration of all
529 abscissae with its own F_529 arithmetic and the Euler criterion in F_529
(`papers/sym5-griffiths-tower/verification/arithmetic/transport.py`, run by
`bash papers/sym5-griffiths-tower/verification/replay.sh`); it also checks the square classes of
the transport products against these trace signs. The paper package uses the standard library
only, so that the published repository replays without the Ergodis library.

**Not certified here.** Nothing about global classes; the counts are finite-field facts about the
displayed models.
