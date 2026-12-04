# Theorem adoption map

This map is internal. It records the results owned by this paper and separates
the four imported companion-paper dependencies.

| Result | Owner/status | Exact boundary | Evidence |
|---|---|---|---|
| `thm:lu-lc-rigidity`, `cor:transversal-clifford`, `lem:pauli-phase-correction` | Paper I; imported with citation | arbitrary additive stabilizer `AME(2m,q)`, every prime power, `m>=2` | companion manuscript and its named formal cores; no Paper II certificate |
| `thm:minimum-support-transitions` | Paper I; imported with citation | stabilizer `AME(2m,q)`; `(m+1)`-party subgroups project bijectively and span, and local-Clifford equivalence is trace-symplectic transition equivalence | companion manuscript; the atlas terminals are outside this paper's formal closure |
| `thm:association-css` | Paper II; adopted | equal-phase linear half-rate MDS--CSS states, fixed parties, all prime powers | conceptual proof; Loewy no-cut theorem, additive conductor and imported rigidity; Lean proves the signed complementary-coordinate identity and equivalence with equality of all principal minors, the exact MDS cut-rank formula and irreducibility, as well as cross-ratio normalization and principal-minor covariance. Lean also derives marked code equivalence up to orthogonal duality from either similarity branch. The ground-field biconditional includes the independent code-to-tensor converse. Only the tensor-to-code implication takes Loewy reconstruction as an explicit hypothesis. Lean proves the classical orbit equivalence for each prescribed Frobenius power and for the whole prime-field Galois group. Lean constructs the fixed-party unitary from a marked twist or dual twist for any half-dimensional linear code over a finite field, and proves the Fourier dual-state identity. The reverse quantum implication uses the manuscript conductor and rigidity proof |
| `thm:dictionary` | Paper II; adopted | linear `[6,3,4]_q` code/six-arc/CSS/AME dictionary | conceptual proof; unconditional Lean dictionary |
| `prop:diagonal-multiplier-line` | Paper II; adopted | every finite field and exact half-dimensional MDS pair | conceptual MDS proof; unconditional Lean multiplier-space theorem |
| `thm:diagonal-isodual-transversal-group` | Paper II headline; adopted | odd prime `q`, `m>=2`, linear `[2m,m,m+1]_q` MDS code, fixed parties | conceptual construction and imported Clifford exclusion; conditional exact-carrier Lean interface |
| `lem:six-arc-self-association`, `thm:logical-phase` | Paper II; adopted | odd-prime-field six-arcs | manuscript Gale/conic proof and conditional logical-phase interface |
| `thm:lc-pencil`, `cor:lu-lc-pencil`, `lem:holonomy-orbit-formula` | Paper II; adopted | projective/monomial over odd finite fields; LC/LU over odd primes on the admitted non-GRS locus; `cor:pencil-frobenius-orbits` treats odd prime powers up to Frobenius | exact symbolic quotient, ten-orbit holonomy formula, independent certificate replay, imported rigidity |
| `prop:frobenius-sector-divisors` | Paper II; adopted | every odd finite field and field automorphism; scalar divisors alone do not classify extension-field orbits | unconditional Lean scalar algebra |
| `lem:cross-ratio-field`, `prop:additive-conductor` | Paper II; adopted | every finite field, equal-parameter linear MDS codes, `1<=k<n` | conceptual proof; certificate replay on listed codes; Lean pending |
| `thm:additive-label-groups`, `cor:prime-power-transversal-group` | Paper II; adopted | every prime power, linear `[2m,m,m+1]_q` MDS code, fixed coordinates; the corollary composes with the imported rigidity and makes no splitting claim for `p=2` | conceptual proof; exact label-group enumeration and explicit unitary model on listed codes; Lean pending |
| `prop:pencil-hermitian-gale`, `prop:pencil-semilinear-intertwiners` | Paper II; adopted | regular non-GRS locus over odd fields; these divisors alone do not give the fixed-party orbit classification | symbolic nine-entry linear system; full-locus replay over eight odd extension fields; Lean pending |
| `lem:coset-syndrome-charts`, `prop:clebsch-x-syndrome`, `rem:clebsch-x-syndrome-boundary` | Paper II worked application; adopted | `q=11`, generalized-X sector with stated projective and group boundaries | manuscript composition, unconditional syndrome Lean core, cited Clebsch theorem |
| `thm:fixed-copy-boundary` | Paper II; adopted | irreducible regular code charts, each fixed copy degree | conceptual contraction-rank proof |
| `lem:conic-matchings` | Paper II appendix; adopted | six points on a conic over an odd field; concurrency of the three matching lines | manuscript proof; no certificate and no Lean terminal |
| `thm:lu-h3-grs`, `thm:q13-lu`, `lem:transport-double-cosets`, `thm:transport-divisor` | Paper II appendices; adopted | exact domains in their statements | concurrence theorem, double-coset reduction, representative determinants, and independent certificate replay |
| `thm:h3-party-extension` | Paper II appendix; adopted | odd prime reductions of the integral icosahedral sextuple that remain non-GRS six-arcs | explicit integral lifts and an exact `S_5` complement |
| Supplementary party-extension examples | supplement only; not a paper theorem | exactly six listed rows | certificate-checked complements; abstract splitting consequences in Lean |

The paper imports exactly four companion-paper results: the arbitrary-additive
rigidity theorem, the transversal Clifford no-go, the Pauli phase-correction
lemma, and the minimum-support atlas. It cites them and does not reprove them,
and it claims no ownership of them.

It excludes Paper I's quantitative rounding and cleaning estimates, partial-Weyl
recognition, two-uniform discreteness and stability, and the robust symplectic
atlas entirely; none of those enters any statement here.

The exact Lean declarations behind each row are in `formalization-ledger.md`.
