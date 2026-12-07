# C1387 report (worker claude-c1387, commit f1f5f78a9; recorded verbatim by the supervisor)

## 1. What changed

ℓ is fixed at the start of Section 2. The paper names which statements hold for every ℓ ∤ 30, and says ℓ = 7 is taken in Section 2.3, the rest of Sections 5–8 and Appendix C. T_R is now Sym⁵T_ℓ(R)(−2), V_R = T_R⊗Q_ℓ, cycle groups have Z_(ℓ) coefficients, and the cycle class is ℓ-adic. No label was renamed or removed.

**Existing statements now proved for general ℓ** (statement digests refreshed after review; at ℓ = 7 each reads as before):
- `def:certificate` now defines an ℓ-certificate:
  - Condition (1) is p ≥ 5, p ≠ ℓ, p ≡ 2 mod 3.
  - Condition (4) lives in H¹(F_p, Sym⁵T_ℓ(R_w̄)(−2)).
  - "Certificate" means 7-certificate.
  - A note after the definition says condition (1) implies p ≠ 7, so `def:good-residue` applies unchanged.
- `lem:transport`: characteristic ≠ ℓ, and ℓ ∤ deg ψ gives a lattice isomorphism.
- `lem:sign`: the identity holds in CH³ ⊗ Z_(ℓ).
- `lem:local-h1`: requires p ≠ ℓ; the pro-ℓ quotient of inertia is Z_ℓ(1).
- `prop:specialization`: residue characteristic ≠ ℓ, Λ = Z/ℓ^μ, coefficients α_i ∈ Z_(ℓ).
- `lem:torsion`: dim K_L[ℓ] ≤ 6, from the rank six of Sym⁵.
- `lem:return`: now stated for a good residue at a prime p ≠ ℓ; ±1/2 ∈ Z_(ℓ).
- `thm:certificate`: stated for ℓ-certificates with Z_(ℓ) coefficients. In the proof, [−1] acts on Sym⁵T_ℓ, ℓ ∤ 3^m, and ζ_V is taken over Q_ℓ.
- `lem:fano-projector`: holds for every ℓ ∤ 30 because 5! is a unit in Z_ℓ. The Fano cycles have Z[1/30] coefficients.
- `lem:frobenius-criterion`: now over a number field K, with A = T/ℓT, places v ∤ ℓ, and the field K_b (written Q_b when K = Q).

**Changes inside proofs only:**
- `lem:aj` and `lem:integral-amplification` use ℓ; ±1 stay distinct in F_ℓ^× because ℓ is odd.
- `lem:separation` and `prop:sibling-sign` now compare 3-adic representations, which needs only p ≠ 3. This frees the letter ℓ.
- In the `prop:propagation` proof, "R[ℓ] for ℓ = 2, 3, ℓ′" becomes R[2], R[3], R[ℓ′].

**New labels:**
- `lem:T-at-ell` is the j = 1728 clause from cofinite.md Theorem 3.4. If ℓ ≡ 3 mod 4, p ≥ 5, p ≠ ℓ, Frobenius on C[ℓ] has distinct eigenvalues in F_ℓ, and the trace a is nonzero, then no curve over F_p with trace a has j = 1728. The proof: Frobenius of such a curve lies in Z[i], so a²−4p = −4y², which cannot be a nonzero square mod ℓ. The paper says the lemma is not used at 7, where the certificates verify (T) by parity or p ≡ 3 mod 4.
- `lem:frobenius-return` is cofinite.md Lemma 3.2a. When t has a good residue at a place v over p ≠ ℓ, loc_v(cl(X_t) mod ℓ) is the inflation of cl(X̄_w̄) mod ℓ, K_b is unramified at v, and loc_v b ≠ 0 gives condition (4).

**Other edits:**
- **Introduction:** one paragraph before the proof map saying the machinery holds for any ℓ ∤ 30 and the results use ℓ = 7. The abstract is unchanged.
- **Proof map:** the certificate paragraph says each listed statement holds for every ℓ, and the tower bullet names `lem:T-at-ell`. The "Density one" paragraph starts with ℓ = 7 and names `lem:frobenius-return`, and the torsion bullet now speaks of ℓ-torsion.
- **Notation table:** a new row for ℓ. The caption lists the other local uses of the letter: a summation prime in `lem:sieve`, an arbitrary prime in Appendix B, an element of 𝓛 in Appendix C.
- **Section 5 opener, dependency table, Limits:**
  - Section 5 now opens by setting ℓ = 7.
  - The dependency-table row reads "certificates (for every coefficient prime ℓ ∤ 30)".
  - Limits now says no ℓ-certificate with ℓ ≠ 7 is exhibited.
- **README Method:** one sentence saying step 2 holds for any ℓ ∤ 30 and all results use ℓ = 7.
- **Claim ledger:** new row C17. Rows C1–C16 are unchanged in substance; the table was only re-padded for alignment.
- **Imports registry:** the conventions of `basechange`, `continuous-class`, `cycleclass`, `nos` and `local` are restated for ℓ.
- **Annotation fix:** I removed `\uses{cor:loc23}` from `lem:frobenius-criterion`. The lemma itself never used it; the paragraph after it does.

## 2. Every 7-dependent place and how it is now handled

| Place | Handling |
|---|---|
| Π, eq:aj, `lem:fano-projector` | Z_(ℓ) coefficients, characteristic ≠ ℓ |
| `lem:transport`, `lem:sign`, `lem:local-h1`, `lem:aj`, 𝓗_R | ℓ in place of 7 |
| `prop:specialization`, `lem:return` | p ≠ ℓ, Λ = Z/ℓ^μ, ±1/2 ∈ Z_(ℓ) |
| `lem:torsion`, `lem:integral-amplification` | K_L[ℓ] has dimension ≤ 6; ℓ odd |
| `lem:separation` (red team N2) | 3-adic comparison |
| `thm:certificate` proof (N2: [−1] on Sym⁵T_7, ζ_V over Q_7) | Sym⁵T_ℓ, Q_ℓ, ℓ ∤ 3^m |
| `lem:aj` (N2) | ℓ-adic comparison |
| `def:good-residue` and the §3.2 standing hypothesis (N2: p ≠ 7) | Kept verbatim. This is not a coefficient condition, and it is implied by p ≡ 2 mod 3. |
| Condition (T), j = 1728 clause | (T) itself does not involve ℓ; new `lem:T-at-ell` covers the eigenvalue route with ℓ ≡ 3 mod 4 |
| `lem:frobenius-criterion` | general ℓ and number field K; `lem:frobenius-return` added |
| Section 2.3, `rem:local-group`, `rem:cross-check`; Sections 5–8, (G0), `prop:653` | ℓ = 7, unchanged |
| Appendix C (N2: stays 7-adic, c₇ ≠ 0) | unchanged, ℓ = 7 |
| `lem:fano-W` over F_7 | unchanged; only its Q case is used |

## 3. Gate results on `f1f5f78a9`

- **`make check`:** passed. It verified 62 statements, 19 imports and 11 evidence entries, and the ledes and AI disclosures match.
- **`make release-check`:** passed. The clean rebuild matches the committed PDF byte for byte (SHA-256 `f09b41fb…3b196`), with no LaTeX warnings.
- **`make detector-check`:** passed. All replays reproduced, including both certificates and the Singular and PARI/GP second routes.
- **SHA256SUMS:** every entry under `verification/` is git-tracked.
- **Process-word grep** on the .tex files and README: the only hit is "drafting" in the required AI disclosure. The ledger also contains its own row ID C13, which is not a card reference.

## 4. For Tavis or the supervisor

1. Theorem B in coset form (cofinite.md Theorem 3.3) is not stated in this paper. It is the parallel paper's Galois-image criterion, which C1384 treats as that paper's headline advance, and this paper has no use for it. Only its arithmetic companion, the j = 1728 clause, is here as `lem:T-at-ell`. If the parallel paper should instead cite Theorem B from this paper, that is a scope decision.
2. I left the abstract unchanged and did not ask about it. The general-ℓ statement is a tool for the parallel paper, and every result here is at ℓ = 7, so I do not think it belongs in the abstract.
3. Three steps are still open. The fresh Fable cold read is still to run. The v0.7.0 export to `~/src/math-papers/` needs the supervisor's word under PROTOCOL. The `notes/C1387/report.md` file still needs to be written and committed from the content above, because the harness refused it.
4. No incidental discovery-track observation came up.

The generalization went through at every step without needing a new hypothesis, apart from the ℓ ≡ 3 mod 4 congruence in `lem:T-at-ell`.
