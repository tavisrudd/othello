# C1375 detector-23: independent evaluation of Λ_23(cl B)

Date: 2026-12-06. Card C1375 (lane `cubic-threefolds`). Author: Claude sub-agent (Opus 5.5).

## Result

From the manuscript formulas alone, this bundle recomputes the detector at p = 23:

- raw rows at the w-markings: s = 3 gives (3,3,5,5,6); s = −3 (residue 20) gives (0,3,2,2,6);
- log_{G_R} λ_23(Z̄_s) = 4 in F_7 at both markings, both from the printed vector
  8·(5,5,2,0,1)·r and from a from-scratch evaluation of companion Theorem 3.2(3)
  (all 60 group elements, the κ route and the ℓ_S route);
- half trace 4·T_1 on R_9 : y² = x³ + 21x + 12, with κ(T_1) = (4,12) on E, so
  **Λ_23(cl B) = (0,6) ≠ O**, a point of order 7 on E(F_23), #E(F_23) = 21;
- control A (the z-markings s = ±9): rows (3,4,5,4,4) and (1,4,3,2,4), value 0, so Λ_23(cl A) = 0.

**Every number matches the companion.** The raw rows match Table 2. The full discrete logs mod 21
of all 16 class sums match the archived `marked-sums-k1/23-*.json`, and so do all 16 fixed-line
counts. The value matches Proposition 3.9 and Table 3. The detector vector I derived, (4,2,6,4,1),
equals the printed (5,5,2,0,1) plus 6·(1,3,3,3,0), so the two agree modulo the stated relation
vector, as companion Lemma 3.8 says they should. See `comparison.json`.

## What is computed (search domain and completeness)

For each marking s ∈ {3, −3} (source w, t = 9) and {9, −9} (source z, t = 12) mod 23:
θ = a_s = 6/(s−1), cubic V_s = {p_3 + θ g_3 = 0} ⊂ P(H) over F_23, and the class
representatives h ∈ {1, h_2, h_5, h_5', h_3} (one-line 012345, 013254, 024153, 045231, 120534).

1. **Fixed-line enumeration.** The lines L with hF(L) = L are exactly the F_23-rational lines of
   the twist P(U_h ∩ H), where U_h = {v ∈ K⁶ : h F(v) = v} and K = F_{23^{2n}}, n = ord h. This is
   Galois descent, using (hF)^n = F^n. The twisted cubic has F_23 coefficients, which the code
   asserts. Search domain: every point of P⁴(F_23) (292,561 points). For each point P on the
   cubic, every direction in the tangent hyperplane modulo P (553 directions) is tested with
   T(P,Q,Q) = 0 and G(Q) = 0. Each line is stored once by its 2×5 reduced row echelon key. Each
   lifted line is checked to lie on V (at 4 points) and to be fixed by hF.
2. **Completeness: Lefschetz count.** H¹(S̄) ≅ W ⊗ H¹(R̄) as an A_5 × Frobenius module, with
   H² = ∧²H¹ and H³ ≅ H¹(−1). This gives
   #Fix(hF) = 1 − aχ + (a²χ² − χ(h²)(a²−2p))/2 − p·aχ + p², where χ = χ_W(h) = #Fix_P(h) − 1 and
   a = a_23(R) = 3. The values are 375, 555, 588, 530 and 530 for h = 1, h_2, h_3, h_5 and h_5'.
   The enumeration finds exactly these counts at all four markings (20 of 20 cases). The formula
   is derived here; the manuscripts assert a Lefschetz count but do not print one. It presumes
   smoothness, which `smoothness.py` certifies independently: the Gröbner basis over F_23 of the
   five partials is primary to the irrelevant ideal at all four θ.
3. **Edge maps.** f_45 is evaluated by the incidence recipe (tower paper §2.1 and companion §2.3).
   Project from ℓ_0, intersect with Q_0 (over K, using square roots), normalize L_w = 1, set
   D_k = (u, (w+uy)/λ), apply ρ_s, and add. Each point is asserted to lie on D and on R_t. Then
   f_{i5} = f_45 ∘ g^{-1} with g(4) = i and g(5) = 5. If both choices of g are off the incidence
   open, the code tries −f_{5i}, then the triangle f_{ij} + f_{j5} (t_ij = 0 because #R(F_23) is
   odd). Every f_{i5} of every fixed line was evaluated; no line was skipped. Off-open attempts
   occur only for h = 1 and h_2; the counts are in `results.json` under `edge_eval_stats`.
4. **Sums and logs.** σ_{h,i} = Σ f_{i5}(L) is asserted to lie in R(F_23). log_{G_R} P = c where
   15P = c·T_1, G_R is the lexicographically first point of order 21, and T_1 = 15·G_R.
5. **Detector.** The code computes companion Theorem 3.2(3) from its formulas over F_7: I_0, c_h,
   τ_g, the invariant space L (dim 3), the forms m_{g,i} (rank 2), and D (in their span).
   σ is extended to all 60 elements by σ_{khk⁻¹,i} = σ_{h,k⁻¹i} − σ_{h,k⁻¹5}, with
   0 conflicts over all conjugators. The value is computed two ways: as 8Σκb, and through the
   ℓ_S system m_{g,i}(ℓ_S) = 4b_{g,i}. That system has 300 equations, is consistent at all four
   markings, and gives 2(p−1)²/10·D(ℓ_S). Both agree with 8·(5,5,2,0,1)·r.
6. **Transport.** The isomorphism κ = κ_0∘κ_w with c ≡ 19 (mod 23), deg κ = 1. The code checks
   that κ(T_1) lies on E: y² = x³ − x² − 77x + 289.

## Controls (all passed; values in `results.json` → `controls`)

| Control                                                       | Expected               | Obtained                                   |
|---------------------------------------------------------------|------------------------|--------------------------------------------|
| C1 repeated-label star (f05,f05,f25,f35,f45)                  | 0                      | D_star ≡ 0 on L, value 0                   |
| C1b swapped star (f15,f05,f25,f35,f45)                        | −4 = 3                 | 3                                          |
| C2 [−1]∘f (ρ sign flipped, full recomputation), s = 3 and −3  | 3; symmetric sum 0     | 3 and 3; sums 0                            |
| C2b ±s agreement                                              | equal                  | w: 4, 4; z: 0, 0                           |
| C3a class representative change (direct twisted enumeration)  | conjugation formula    | all 4 non-identity classes match           |
| C3b random change of line spanning vectors                    | same f values          | 200 evaluations, 0 mismatches              |
| C3c Weierstrass rescaling u = 5 with transported T_1          | same logs, value 4     | logs identical, value 4                    |
| C3d generator change G → 2G                                   | value × 1/2            | 2 (arithmetic only)                        |
| C4 model change: every f_{i5} by a triangle route f_ij + f_j5 | same logs, value 4     | identical, value 4 (22 of 12,890 line-edge evaluations had no triangle route; direct used there) |
| C4b pointwise f_ij + f_jk + f_ki = O                          | O                      | 72 tests, 0 failures                       |
| C5 Λ_23(A) zero (z-markings ±9)                               | 0                      | 0 at both markings                         |
| identity class σ_1 = 0 (companion asserts, does not enumerate) | 0                     | 0 at all four markings                     |
| relation r1+3r2+3r3+3r4 = 0                                   | 0                      | 0 at all four markings                     |

Not run: the Λ_97(B) zero, the other coefficient primes (ℓ = 11, 37), K2, and residue 13. Those
are control items (5)–(8) of claims-L-M-N.md §L; they lie outside p = 23 or need eligibility
changes. C1 and C3d are structural or arithmetic controls on the linear algebra, not on the
enumeration. C2, C3a, C3b, C3c and C4 exercise the enumeration and the edge maps.

## Independence (what is shared with the companion)

- **Shared:** the formulas (cubic, Φ_s, ρ_s, f_ij, Theorem 3.2(3), shapes, transport maps); the
  basis and labels (label order (∞,0,1,4,2,3), the x_i ↔ e_i − e_5 basis, h_2/h_5/h_5'/h_3, and
  the G_R and T_1 normalization); and the identity B = (κ^{×5})_* X_w. The manuscript's
  mathematics is not re-derived here: Theorem 3.2 and Lemmas 3.3 and 3.4 are taken as stated.
- **Not shared:** all code. Every module was written from the tex sources: tower paper
  `imported-geometry.tex` and companion `sections/02-fano-cycles.tex` and
  `03-independence.tex`. The enumerator is also different. The companion enumerates
  "k1"/"twist" lines; this bundle enumerates over the F_23-form of the twist with a point and
  tangent-direction search. The field arithmetic is my own (pure Python F_{23^N}, N ≤ 10).
  The linear algebra is my own (F_7 Gaussian elimination). The detector vector is derived here
  rather than imported. The identity class is enumerated, and σ is computed for all 60 elements.
- **Access record:** the companion code was never read. The companion's archived outputs and
  the verification README sign-convention section were first read at 2026-12-06T21:29Z, after
  `results.json` had been produced. They were used only to fill `compare.py`, which records
  their SHA-256 hashes and the companion commit 3dbbb37b. Earlier, only the verification
  directory listing had been seen.
- **Ambiguities met:** none blocking. Convention choices: one-line form means perm[i] = h(i);
  the action is (gv)_q = v_{g⁻¹q}; τ_g and c follow the text literally. The symbolic checks in
  `identities.py` confirm the cubic decomposition, Φ_s, that ρ_s lands on R_t, and Q_0. They
  also confirm that the orbit O of {∞,0,1} is the right one of the two triple orbits.

## What this does and does not certify

It certifies, by exhaustive finite computation, the fixed-line sums and raw rows at p = 23 for
the four markings. It also certifies the F_7 linear algebra of Theorem 3.2(3) and the transport
arithmetic. It does not certify the theorems that turn these numbers into Λ_23(cl B): Theorem
3.2(1) and (3), Lemma 3.4, and the Néron specialization of the edge maps. It also does not
certify that the incidence open at characteristic 0 specializes. Those are proof-reading items.
The trusted base is Python 3.13.18, NumPy 2.4.4 (integer arrays and small determinants) and
SymPy 1.14.0 (`identities.py`, `smoothness.py`).

## Tooling

Native Ergodis was checked first. It has no extension-field or elliptic-curve surface (its finite
fields stop at order 256), and its own documentation (`docs/computational-mathematics.md`,
"Where Ergodis fits") routes curves to a CAS. Ergodis-Evolve does not apply either: there is no
rule search here. This computation needs F_{23^10} arithmetic and elliptic-curve group laws, so I
used plain Python. I did not use PARI/Sage, to keep the trusted base small and the code
independent of the companion's toolchain.

## Files and replay

`a5.py`, `gf.py`, `geometry.py`, `detector_la.py`, `run.py`, `identities.py`, `smoothness.py`,
`compare.py`; outputs `results.json`, `identities.json`, `smoothness.json`, `comparison.json`;
`SHA256SUMS`; `replay.sh`.

```
cd ~/src/othello && bash notes/C1375/detector-23/replay.sh
```

The replay verifies SHA256SUMS, regenerates all four outputs in a temporary directory, and
compares them byte for byte. It takes about 4 minutes on a single core with under 1 GiB of
memory. It uses `nix shell` with python3 plus numpy and sympy. All outputs are deterministic:
sorted keys, no timestamps, and C3b uses a fixed seed (1375).
