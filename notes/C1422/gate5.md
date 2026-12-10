# C1422 gate 5: exact certificates for the Fermat and Klein parameters

Date: 2026-12-09. Lane `clebsch`. Card C1422, gate 5. No manuscript was edited.
Bundle: notes/C1422/gate5/ (`klein.py`, `klein.json`, `klein_count.py`, `klein_count.json`,
`SHA256SUMS`). The Fermat certificate is notes/C1422/gate4/fermat.py (gate4.md §3.1).

**Gate result: PASS.** Both parameters are certified by exact computation.

| Member         | Parameter                                          | Certificate              |
|----------------|----------------------------------------------------|--------------------------|
| Fermat cubic   | h = −√−3, z = −3, t² = −3                          | gate4/fermat.py (exact)  |
| Klein's cubic  | z = 5 + 8√−11 (and its conjugate), t = (4 ∓ √−11)/9 | gate5/klein.py (exact)  |

Convention: √−11 is the Gauss sum Σ_{k mod 11} ζ₁₁^{k²}, which equals i√11.

## 1. Klein's cubic (`klein.py`, exact over ℚ(ζ₁₁))

1. **PSL₂(11).** On odd functions on 𝔽₁₁ (basis e_x = δ_x − δ_{−x}, x = 1..5), u = [[1,1],[0,1]] acts
   by T = diag(ζ^{c x²}) and w by S_{yx} = ζ^{xy} − ζ^{−xy}. The Weil relation (TS)³ = scalar holds
   exactly for c ∈ {5, 6}, and c = 5 is used. l = w u w⁻¹ acts by L = S T S⁻¹. This is the
   five-dimensional projective representation of PSL₂(11).
2. **The invariant cubic.** Among cubics with F∘T ∝ F and F∘L ∝ F there is exactly one, up to
   scale. Its monomials are x_a² x_{s(a)} with s a 5-cycle. Rescaling the coordinates (the exponent
   matrix 2I + P_s has determinant 33 ≠ 0) turns it into Klein's form Σ xᵢ² x_{i+1}. So the
   identification with Klein's cubic is a direct computation and needs no citation.
3. **A₅ < PSL₂(11).** a = ulu (order 2) and b = u²l⁶ (order 3) have ab of order 5, so together they
   generate A₅ (subgroup order 60 checked). The matrices are normalized by the W₅ character: trace 1
   on involutions and −1 on elements of order three. After normalization they satisfy a² = b³ = I
   exactly.
4. **Intertwiner.** In the permutation model W (sum-zero hyperplane, PSL₂(𝔽₅) on ℙ¹(𝔽₅)), the
   matching pair (a_W, b_W) gives a one-dimensional intertwiner space P W → ℂ⁵, with det P ≠ 0.
   So the A₅ inside PSL₂(11) acts on ℂ⁵ as W₅.
5. **Location.** The cubic G(y) = F(Py) lies exactly in the pencil
   α Σx³ + β Σ_O x_ix_jx_k. With h = 1 + 6α/β, the script finds (z − 5)² = −704 and z − 5 = +8√−11,
   that is z = 5 + 8√−11 and t² = 9/z = (5 − 8√−11)/81.

The other conjugacy class of A₅ in PSL₂(11) gives the conjugate point, z = 5 − 8√−11, because
Klein's cubic is defined over ℚ and complex conjugation exchanges the two classes. This agrees with
the C1421 location (scoping-report §3.2, checks 2 and 4, evidence there) and with gate 4 §3: a
Heegner pair of discriminant −11 on X₀(3), exchanged by Fricke.

## 2. Independent check (`klein_count.py`, brute-force point counts)

X_h and Klein's cubic K are isomorphic over 𝔽̄_p. So over 𝔽_p, K is the twist of X_h by some
g ∈ PSL₂(11), and #K(𝔽_p) = 1 + p + p² + p³ − p·χ₅(g)·a_p(R_z), where χ₅ ∈ {5, 1, −1, 0} on rational
classes.

| p  | #K(𝔽_p) | a_p(R_z) | #X_h(𝔽_p), every admissible h        | χ₅(g) matching |
|----|---------|----------|---------------------------------------|----------------|
| 23 | 13755   | −9       | 13755 (h = 5, 10, 13, 18)             | 5 (g = 1)      |
| 31 | 30784   | −5       | 31559 (h = 8, 15, 16, 23)             | 0 (order 5)    |

At p = 23 the point counts agree outright, with a non-zero trace, so the reductions are isomorphic
over 𝔽₂₃. At p = 31 the counts are consistent with a twist by an element of order five. Every
#X_h(𝔽_p) also matches the gate-4 prediction from R_z⁵. The check shares only `count_X` and
`count_R` with gate4/pointcount.py and nothing with `klein.py`.

## 3. Certificates

Working directory notes/C1422/gate5/. SymPy 1.14.0 (exact arithmetic in QQ<ζ₁₁> via DomainMatrix) and
NumPy 2.5.4. Ergodis was not used, for the reason given in gate4.md §6.

| File               | Bytes | Replay (prefix `taskset -c 0-2,4-14,16-23 uv run --no-project`)          |
|--------------------|-------|-----------------------------------------------------------------------------|
| `klein.py`         | 11753 | `--with sympy==1.14.0 python -I klein.py > klein.json`                     |
| `klein.json`       | 968   | output (replayed byte-identically)                                         |
| `klein_count.py`   | 2817  | `--with numpy==2.5.4 python -I klein_count.py > klein_count.json`          |
| `klein_count.json` | 1183  | output, verdict PASS (imports gate4/pointcount.py, hashed in gate4/SHA256SUMS) |
| `SHA256SUMS`       |       | `sha256sum -c SHA256SUMS`                                                  |

**Certified.**

- The Weil relation for the chosen c.
- Uniqueness and shape of the invariant cubic.
- The A₅ generators and their orders.
- The one-dimensional intertwiner.
- Membership in the pencil, and the exact value of z.

**Not certified.**

- That ⟨T, L⟩ has projective image exactly PSL₂(11). It is implied by the Weil construction and the
  checked relation, but the group was not enumerated.
- The conjugate class. This rests on the complex-conjugation argument above, not on a computation.

## 4. Open, and the next step

1. theorem-a.md item 3: is ρ = (−2 ± √−11)/3 the PSL₂(11)-equivariant presentation? The tools are
   now in place. Restrict the even Weil part (dimension six) to the 2.A₅ of step 3, intertwine with
   Sym⁵U, and read off ρ.
2. Aut(X₂₇) (gate4.md §3.2), which is open after the Wei–Yu correction.

With gates 1–5 passed, C1422's acceptance is met: Theorem A holds and was not found in print. The
next step is the paper directory under `papers/` (allowed by the card after gate 2). That is a new
deliverable, so it needs the task owner's go-ahead.

Mystery ledger: nothing new. The Weil parameter c ∈ {5, 6} = {−1/2, 1/2} mod 11 is the
standard normalization ψ(±x²/2), so it is not a mystery. Discovery track: no entry.
