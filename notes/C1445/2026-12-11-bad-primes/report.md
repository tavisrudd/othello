# C1445 · Independent checks of the six-sample congruences

11 December 2026. Read Tavis's entire skewness_agent_handoff_ed9d71a.md (SHA-256 `0af0dcbe4c38c8f3298bc4cb483640d1ad1e2220da7866c11e564c58c823430c`) and accompanying verify_bad_prime_images.py. The input handoff is pinned to v0.3.0. Its §2 target was proved independently in skewness-distribution v0.4.0, §12, DOI 10.5281/zenodo.25114681. No computational evidence is needed in that proof. These are additional private checks.

## Equivalence and results

Write an element in the splitting $V_1,V_2,S_3,S_4$ as $(M,S)$ with column action $(x,r)\mapsto(Mx,r+Sx)$. The published quotient row on this basis is $(2,5,4,-11)$ modulo ten. Thus
\[
 (4,-11)S=-(2,5)(M-I)\pmod {10}.
\]
Modulo two this gives $s_2=(0,1)(M-I)$, modulo five $s_1+s_2=(2,0)(M-I)$. At level $N$ retain just the equations at primes dividing $N$. Passing to the inverse limit of Theorem 12.1 proves exactly the stated adelic description with no extra hypotheses at higher powers or common conditions across primes. This compares with the reductions of the integral strict group. It says nothing about injectivity of the abstract profinite completion. In particular there is no need for a separate Gaussian elimination lemma at two or five.

| modulus | plane | pure shears | image | index |
|---:|---:|---:|---:|---:|
| 2 | 6 | 4 | 24 | 4 |
| 4 | 48 | 64 | 3072 | 4 |
| 3 | 24 | 81 | 1944 | 1 |
| 9 | 648 | 6561 | 4251528 | 1 |
| 5 | 120 | 25 | 3000 | 25 |
| 25 | 15000 | 15625 | 234375000 | 25 |

## Replay

In `notes/C1445/2026-12-11-bad-primes`. CPython 3.13.18, standard library only, no optimization or random choices.

```sh
set -eo pipefail
sha256sum -c SHA256SUMS
wc -c verify_bad_prime_images.py check_lifts.py supplied.txt lifts.json
python3 -I -B verify_bad_prime_images.py | cmp - supplied.txt
python3 -I -B check_lifts.py | cmp - lifts.json
```

Bytes in that order are 1646, 3430, 184 and 1093. SHA256SUMS covers all four files. The unchanged user script performs exhaustive breadth-first enumeration under the five right multiplications until its queue empties for 2, 3, 5. Its word $B_0^4DB_0 C^2$ has plane identity and rows $(1,4),(4,1)$ modulo five. The requested source replay is Python. For the independent check the needed operation is a finite-module Schreier transversal with basis changes and divided shear rows over prime-power rings. The Ergodis and Evolve search interfaces do not supply that group operation, so the card-local checker implements it directly.

The second script starts from the binomial formula for the cycles and eliminates $V_5$. It changes basis by full matrix multiplication and checks the coinvariant upper bound on each generator. It exhausts only the plane group by left multiplication, checking its cardinality against $p^{3k-2}(p^2-1)$. For each retained pair of words $(X,Y)$ of equal plane action, $X^{-1}Y$ is a pure shear. The saved two rows are its exact residues. Words are products in written order with B denoting $B_0$, empty word identity. For kernel rows $(u,v)$ the allowed coordinates are $(u,v/2)$ at two, $(u,(u+v)/5)$ at five and $(u,v)$ at three. Drop trivial factors at the first powers. The witnesses span the allowed kernel modulo $p$ times that kernel by row reduction. Thus they generate it, since a finite abelian $p$-group equal to $p$ times itself is trivial. In particular the check at 25 does not store 234375000 group elements. A development attempt with right transitions and left differences gave too few witnesses. Pairing left transitions with left differences fixed the convention. The generator formula, changes of basis, elementary group-order formula, modular arithmetic and Python are the trust boundary. Neither finite check proves the unlimited assertion. The first powers cross-check each other and all six cases agree with the published proof.

## Mystery ledger · ej + tt

Settled. The apparent choice of coordinates for the two bad primes disappears upon using the cyclic coinvariant. At first powers ambient reduction hides a divided shear coordinate, so the second-power checks reduce inside the permitted kernel. No remaining finite verification gap in the six listed moduli. The situation at larger sample sizes is separate.
