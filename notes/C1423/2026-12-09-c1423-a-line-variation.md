# C1423: the a-line variation of the Sym7 twist branch

**Lane**: `cubic-threefolds` · card C1423 · parent C1416 · 2026-12-09

## Result

Let S_t be the Γ₀(3) family of C1416 (`notes/C1416/intake/followup/FOLLOWUP.md` §1;
j = (t+27)(t+3)³/t, fibres I₁ at 0, II at −27, I₃* at ∞) and let
M₇(a) = H¹(P¹, j_*(Sym⁷V ⊗ L_{t−a})). As a varies, M₇(a) is the quadratic middle
convolution MC₋₁(Sym⁷V): a local system on P¹_a ∖ {0, −27, ∞}.

Computed (exact over Q; the Lie algebra rank is a certified lower bound mod 2⁶¹−1):

| Quantity                        | Value                                                    |
|---------------------------------|----------------------------------------------------------|
| rank                            | 14                                                       |
| local monodromy at a = 0        | J(−1,7) ⊕ 1⁷                                             |
| local monodromy at a = −27      | ζ₃ (×3), ζ₃⁻¹ (×3), J(1,2)², 1⁴                          |
| local monodromy at a = ∞        | J(1,7) ⊕ (−1)⁷                                           |
| determinants at 0, −27, ∞       | −1, +1, −1                                               |
| invariant bilinear forms        | one, symmetric, nondegenerate                            |
| Lie algebra of Zariski closure  | dimension ≥ 91 = dim so(14), hence equal                 |

Hence the geometric monodromy group of the a-line variation is the full orthogonal group
O(14): its identity component is SO(14) and it contains determinant −1 elements.

The a = 0 type J(−1,7) ⊕ 1⁷ independently confirms the topological collision computation of
FOLLOWUP §4 (a single J(−1,7) block plus the rank-7 main limiting part). C1416's proof review
(`notes/C1416/review--proof-audit.md`, target E) reached the same block by a cocycle argument.

## Consequences for the Sym7 branch search

1. **Determinant character.** The geometric determinant is ramified exactly at a = 0 and
   a = ∞, so det M₇(a) is the quadratic character of Q(√a) up to a constant twist. Every
   available normalization check agrees with det = χ_{Q(√a)} itself: the normalized Frobenius
   determinant is −1 at p = 7 (a = 5; (5/7) = −1), +1 in the 11-sectors (a = 5;
   (5/11) = +1), −1 at p = 5 for the redesigned branch ((2/5) = −1), and at the real place
   det(c) = sgn(a) (trace −1−sgn(a) on rank 14 gives 6/8 or 7/7 eigenvalue splits). This is a
   consistency check, not a proof of the constant.
2. **Forced Tate eigenvalues.** An orthogonal transformation of even rank with determinant −1
   has both +1 and −1 as eigenvalues. So at every good prime with (a/p) = −1 the normalized
   Frobenius has a "Tate eigenvalue" automatically, which is half of all primes. The packet's
   screens at 5 and 7 are of this kind, and at 11 the odd-rank (7 + 7) sectors force it
   (independently found by the C1416 proof review). The three screens carry essentially no
   evidence for the redesigned branch.
3. **Hodge locus is atypical.** F⁴M₇(a) has dimension 8, so a rational class in F⁴ imposes
   6 conditions, while the base is 1-dimensional. With full O(14) monodromy there is no
   structural reason for any a to carry a rational (4,4) class. Such points would be
   atypical intersections in the Zilber–Pink sense (Baldi–Klingler–Ullmo), expected to be
   finite and not locatable by any screen we have. Picking rational branches by hand and
   screening them is therefore a low-value search.
4. **One decisive test remains cheap to interpret.** For the redesigned branch
   a = −367470340996483/10923150590361: a ≡ 9 (mod 13), (a/13) = +1, and a² ≢ 729 (mod 13),
   so p = 13 has predicted determinant +1 and no Atkin–Lehner self-correspondence. A
   normalized eigenvalue 1 at 13 is not forced, and heuristically appears with probability
   of order 1/13. C1425 is that test: a missing eigenvalue kills the branch, and a present one
   would be the first real piece of evidence. The next such primes are 19, 29 and 31.

## Replay

From `notes/C1423`: `make check` (about 16 s). It reruns `mc_monodromy.py` (SymPy via `uv`,
pinned to cores 0-2,4-14,16-23), compares with `mc_monodromy.json` byte-for-byte, and verifies
`SHA256SUMS`. Inputs: the SL₂(Z) tuple g₀ = [[1,1],[0,1]], g₋₂₇ = [[2,1],[−3,−1]],
g_∞ = (g₀g₋₂₇)⁻¹, λ = −1, random seed 20261209 for the conjugating words. Ergodis is not used:
it has no matrix-group or local-system kernels.

Trust boundary:
- A triple in SL₂ with these three local classes is rigid, so the tuple is the family's
  monodromy up to simultaneous conjugation over C. Sign conventions in the convolution kernel
  (t − a against a − t) change M₇(a) by a constant twist and do not affect geometric monodromy.
- The Lie algebra bound is rigorous: ranks mod a prime are lower bounds for ranks over Q, and
  the closure preserves the nondegenerate form, so dim ≤ 91.
- Not certified: the constant in the determinant character (item 1), and the absence of
  special points (item 3 is a heuristic and a search-design verdict, not a theorem).

Independent cross-check: the a = 0 local type against FOLLOWUP §4 and the C1416 review;
Euler-characteristic rank 14 against the packet's dim M₇ = 2m.

## Mystery ledger

| Feature                                   | Status after the ej+tt pass                                                |
|-------------------------------------------|----------------------------------------------------------------------------|
| det M₇(a) = χ_{Q(√a)} exactly             | Open. Gap: the constant twist; four normalization checks agree. Owner: C1425 (its det at 13 is a fifth check) |
| Special a with rational (4,4) classes     | Open, no owner. Atypical; no construction or screening principle known     |
| ζ₃ eigenvalues at a = −27                  | Settled: λ·ζ₆^{±1} with λ = −1 on the order-6 local monodromy              |

Vibe check: the a-line route is mostly closed. It has full monodromy, the Hodge points are
atypical, and the screens were parity artefacts. One sharp falsification test at 13 remains.
