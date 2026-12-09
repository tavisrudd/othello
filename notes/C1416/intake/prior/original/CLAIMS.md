# Claim ledger

Status labels distinguish direct arithmetic replay, mathematical derivations in the memorandum, external hypotheses, and remaining open problems. “Derived” does not mean independently refereed or machine-verified.

| ID | Claim | Status | Evidence / dependency |
|---|---|---|---|
| P1 | Alternating geometric projector is the symmetric seventh-power realization, kills cohomological degree 8 | Derived | §1; Koszul sign and Chow correspondences |
| P2 | Primitive rational AJ vanishes on algebraic equivalence and on product-dominated threefolds | Derived | §1; functoriality, multiplicativity of first AJ, Hodge level |
| A1 | a_43 = 10; residual roots 1,9; determinant valuations 1,1; local groups C17 and C17² | Replayed | `local_43` in results.json; §2 |
| A2 | Restriction, corestriction and the +/− lines at 43 | Derived from A1 | Procyclic cohomology |
| A3 | p=653, ell=31 gives cyclic local target at both residue degrees, 20-step square return | Replayed | `local_653`, `paths.653`; §2, §6 |
| A4 | Residual images contain SL2 at 17 and 31, hence H^1 of the odd weight-seven lattice over solvable fields is torsion-free | Derived, numerical inputs replayed | §4; split multiplicative reduction at 11 and irreducible Frobenius at 3 or 13 |
| D1 | Triple graph contraction detects exactly the + descent line at 43 | Derived, arithmetic replayed | §3; Frobenius pairings, 35 words, 8 surviving terms |
| D2 | Explicit calibration cycle using P=(0,17) and three Frobenius graph differences has nonzero primitive integral specialization | Derived, arithmetic replayed | §3; elliptic Kummer and cup pairing; not a char-zero lift |
| D3 | 105 oriented matchings replace 5040 permutations | Replayed + Chow identity | §3; permutation signs and graph oddness |
| G1 | Sheet-parity difference in degree d>7 vanishes after primitive projector | Derived | §5; norm components, independent sheet flips, degree decomposition of addition on Chow motives |
| G2 | Standard étale Prym g^3_d route cannot produce a nonzero primitive rational AJ seed for d>6 | Derived | G1, inversion for even d, Castelnuovo for d=7; natural weighted difference (usual equal-degree image cycles); does not rule out arbitrary individual reducible components |
| G3 | X0(4224)/w11 has genus 369; Prym has E^8 as isogeny factor | Derived, arithmetic replayed | §5; Atkin–Lehner fixed-point test, oldforms, genus formula |
| G4 | Explicit eta quotient subsystem of degree 287 on that quotient | Derived, cusp data replayed | §5; two eta units, degeneracy maps; eliminated by G1, not a viable nonvanishing candidate |
| T1 | Hensel period-one path at 43; nonsquare marking, square twist | Replayed | `paths.43`; modular recurrence imported |
| T2 | Path model, root-curve transport, full single-layer Kummer group and |H_n| | Imported | Rudd all-depth Sym^5 manuscript, weight-independent hypotheses; certificates not audited here |
| T3 | Geometric local AJ compatibility and Bloch–Kato local conditions | Standard inputs, application derived | §4; the proposed cycle must supply compatible specialization |
| T4 | Compatible Sym^7 family with nonzero + descent detector | OPEN | No characteristic-zero seed or family established in this packet |
| T5 | All-depth Sym^7 Griffiths and Selmer injection | Conditional | P1, P2, D1, A4, T1–T4; irreducibility and distinct dimensions |
| O1 | Minimum degrees of the signed-permutation layer | Imported, arithmetic replayed | Rudd optimal-fields paper; assumes T5 for arithmetic consequences |
| O2 | [L:Q] < 2 * 2^r * r^3, Selmer rank >= r+1 | Conditional | T5, O1; only the exhibited layer is optimized |
| N1 | Nonstandard monodromy character of support <=7 as a candidate-screening rule | Derived necessary condition | §8; not sufficient for AJ nonvanishing |
| N2 | Analytic rank, L-derivative, full priority audit | NOT ESTABLISHED | No claims made |

## Suggested first external checks

1. Verify graph transpose and Tate normalizations in the local AJ correspondence. The unit/nonzero result is invariant under the remaining sign conventions.
2. Verify the norm-component flip and Chow-motive transposition argument for the parity obstruction, with the precise treatment of reducible special varieties. The theorem is deliberately formulated for the natural weighted parity cycles.
3. Independently replay the weight-independent modular and Kummer arithmetic from the previous manuscript before claiming an all-depth arithmetic theorem.
4. For any geometric candidate, compute a nonzero degree-zero group sum by refined intersections, checking integral specialization and descent rather than just a nonzero marked class.
