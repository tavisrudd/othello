# C1375 response to cold referee read 3 (sym5-griffiths-density)

2026-12-06. Answers `notes/C1375/coldread-3.md` (Fable, minor revision). Title and abstract
unchanged: no error found in either. README title and lede now spell the field as ℚ (notation only;
see Exposition). Tower paper pinned at its release v0.4.0: tag `v0.4.0` = commit
`0cab4b17352ce1a40ea09700cd64f2c7a906c613` (confirmed through the GitHub API; mirror HEAD, read-only),
version DOI 10.5281/zenodo.24888529 (Zenodo API, record 24888529, `version: v0.4.0`), concept DOI
10.5281/zenodo.24886193. Its title at v0.4.0 is "Induced Galois Representations in the
Symmetric-Fifth Griffiths Group of an Elliptic Curve"; the intro, `refs.bib` and the detector-23
README now use it (the old title belonged to commit 77a0596).

## Summary of the revision

1. New committed checks in the default replay: `arithmetic/velu.py` (φ_t, J₃, J₁) and
   `cross-check-23/linalg.py` (second implementation of Prop C.9(1) Φ_s, (2), (4), with controls);
   in the `--detector` replay: `cross-check-23/smoothness.sing` (Singular smoothness, Segre-cubic
   control). Every finite statement of Prop cert-computation now has two implementations.
2. Lemma B.3 (`lem:fano-h1`) proves the A₅-equivariance directly; Lemma B.5 (`lem:cert-degree`) has
   separate pinpoints for the polarization, the transport of Prop 13.1 and A₅-invariance of 𝓔.
3. Lemma 3.12 (`lem:return`) reproduces the openness of the relative incidence locus and the
   étale-descent construction of the symmetric recipe sum.
4. Trust paragraph and Table 1 rewritten: what Appendix B changes relative to Selmer §2, the tower
   dependency chain, two implementations, which checks have one, which classical inputs are
   secondhand, which remarks are not used.

## Major comments

**M1 (self-containedness).**
- φ_t, J₃, J₁: `velu.py` checks that the Vélu map φ_t(x,y) = (x + v/D + u/D², y(1 − v/D² − 2u/D³)),
  D = x − x₀, x₀ = 3d(t+27), v = 6x₀²+2A, u = 4(x₀³+Ax₀+B), carries R_t to E_t (polynomial identity in
  ℤ[x,t], degree ≤ 9 in x, ≤ 18 in t, checked on a 13 × 40 integer grid, which proves it), and
  j(R_t) = J₃, j(E_t) = J₁, disc R_t (degree ≤ 16, 40 points). A perturbed B' fails the identity
  (sanity check, not committed). §2.2 now states the normalization φ_t*(dx/y) = dx/y and points to
  App A, which writes the map out. In the default replay.
- Dependency chain stated in the trust paragraph, Table 1 and the proof of `prop:specialization`:
  tower Prop 3.7's proof uses Selmer Prop 2.6 (Π kills rows b ≠ 5) = our Lemma B.7 (checked in the
  v0.4.0 text, proof of Prop 3.7, "kills every row b ≠ 5 [27, Proposition 2.6]"); tower Lemma 3.4
  rests on φ_t and J₃, J₁ (its §2.1 cites them from Selmer §2.2), now checked here. So the two tower
  imports bring in nothing further from the Selmer paper.
- "The arguments are those of [26, §2]" replaced (App B intro): construction from Selmer §2; proofs
  follow it except Lemma B.3 (tangent bundle theorem + direct equivariance; Selmer uses the
  Griffiths residue) and Lemma B.5 (nonconstancy and normalization for every admissible marking;
  Selmer relies on the computed calibration, its Lemma 3.3).
- Statement numbers re-checked against v0.4.0 (PDF text of the mirror at 0cab4b1): Lemma 3.2
  (image GL₂(𝔽₇)), Lemma 3.4 (coordinate, Fricke, g_t indexing), Prop 3.7 (specialization), Lemma 3.8
  (return at 23) all match. Our restatement of Prop 3.7 adds "geometrically connected fibres", a
  stronger hypothesis than v0.4.0 needs; harmless. Lemma 3.8 is cited only for its argument.

**M2 (Lemma B.3/B.5 sources).**
- Equivariance proved directly: the Albanese functoriality makes the Gauss map equivariant, so
  Σ_g = g⁻¹ψ dg♯ ψ⁻¹ preserves every plane L̂; ∧²Σ_g fixes every Plücker point of S, and S spans
  P(∧²V) [CG Lemma 10.2], so ∧²Σ_g, hence Σ_g, is scalar; the scalar character of the perfect A₅ is
  trivial. This uses Plücker nondegeneracy instead of the referee's "fixes every line ⇒ fixes the
  cubic" route, which needs a density statement on points lying on two lines that CG states only in
  passing. Roulleau Prop 12 kept as a pointer; its import entry `aut-compat` removed.
- Polarization: J(V) principally polarized by the intersection form [CG (3.7), Lemma 3.4];
  Abel–Jacobi map via the family of lines [CG §4]; isomorphism [CG Thm 11.19]; Prop 13.1 (stated on
  J(V)) transported through 11.19. A₅-invariance of 𝓔: g preserves the intersection form on H³ and
  the Abel–Jacobi map, defined through the family of lines, commutes with g.
- Read depth: all pinpoints from the cached CG scan (cache `10.2307/1970801`, SHA-256 `6cfe96ec…`),
  §3 through (3.7), §4 opening, Lemma 10.2, 11.19, 13.1, §12.

**M3 (Lemma 3.12).** Reproduced in the proof: lines meeting ℓ₀ are a closed set (proper image);
over the complement, Y = π(L) ∩ Q₀ is finite flat of degree 2 (smooth conic contains no line); étale
locus open; L_w = 0 at a point of Y is a finite image of a closed set; the complement is the domain
𝒰; on Y the functions u, r are regular, so φ = ρ_s∘D is a morphism; the norm of r cuts out the
incidence open; étale-locally Y splits and the order-independent sum descends to Tr φ: 𝒰 → ℛ. The
comparison with the Néron extension now uses Tr φ and density of the generic fibre of 𝒰.

**M4 (computational trust).**
- Sentence after Prop C.9 corrected. Computation (`linalg.py`): the σ-extension is well defined
  only for vectors of shapes (r₁,r₁,r₂,r₂,0), (r₃,0,0,0,0), (r₄,0,0,0,0), (r₅,r₅,r₅,0,0); on those,
  solvability ⇔ r₁ + 3r₂ + 3r₃ + 3r₄ = 0 in 𝔽₇ (one relation; r₅ unseen). Survives: h₃ vector zeroed
  (N_s = 1 at both markings), τ_g with g for g⁻¹ (N_s = 5), gh for hg (N_s = 5), scalar 4 for 2
  (N_s = 6). Detected: h₂, h₅ or h₅′ vector zeroed; all 120 single-entry changes per marking (h₂, h₃:
  30/30 by shape; h₅, h₅′: 24 by shape, 6 by the relation). The referee's four survivals and values
  are confirmed. **Refinement of the referee's claim:** solvability is not broken "only" by h₅ and h₂
  changes; it also detects h₅′ changes and any zeroed h₂/h₅/h₅′ vector, and most single-entry changes
  are caught by the shape constraint before solvability. The paper now states the relation and the
  controls and says N_s itself is checked only by the two implementations.
- Second implementations: `cross-check-23/linalg.py` (standard library; A₅ from PSL₂(𝔽₅), 𝓛 as the
  image of the averaging operator — a different method from a nullspace over generators; Φ_s mod 23
  from its defining formula: 21v³+6v²+12v+2 and 8v³+2v²+v+15, discriminants 3 and 9, constant term
  −α; rank I₀ = 45, dim 𝓛 = 3, rank m = 2, D ∈ span; N₃ = N₋₃ = 5) and
  `cross-check-23/smoothness.sing` (Singular std of the Jacobian ideal: dim 0, vdim 32 at θ = 3, 10;
  control θ = 0, the Segre cubic, dim 1). The replay also checks that the orbit of triples written in
  the Singular script equals the one computed by `linalg.py`. Singular added to the flake's
  `detector` shell (already in the manuscript shell).
- One implementation remains, stated in the paper: polynomial identities (density23, velu), the
  sibling-sign checks and the data at 653 (sibling.py).

**M5 (sources).** Mumford replaced by Milne, *Abelian Varieties* v2.0, Theorem 5.16 (seesaw), read
at the source (cache `author:Milne-AV-2008`, SHA-256 `f5ca4e63…`), applied over the second factor.
Collino (torsion-freeness) and Silverman App. A (rational CM j-invariants): not reachable (no cached
or legitimate free copy); secondhand. The trust paragraph now says both are "cited without a
pinpoint checked against the original", Collino "in the form recalled in [Beauville §3]";
`imported-sources.json` carries `read_depth` fields for these and the seesaw; the literature record
moves Mumford to "consulted and not cited" (36 works cited, no metadata-only entry).

## Minor comments

1. Prop 3.8 (`prop:sibling-sign`): p ≥ 7, with the reason; the two places that read condition (5) as
   ς = −1 now say "when p ≥ 7 and J₁(w̄) ≠ J₁(5)" (Def 4.1 allows p = 5).
2. "ten of the twenty residues of each of their cycles" (intro, §7 twice). The old "half of the
   other residues" was also numerically wrong (19 others).
3. Verified (θ+6)(θ²−3θ−9) = 54s(5−t)/(s−1)³. The redundant conditions are removed from the
   admissible and good-residue definitions, with the identity stated after the admissible one;
   `lem:return` now derives α and the constant term −α as units.
4. `lem:spread`: closed locus L_w = 0 added, with a pointer to `lem:return`.
5. Proof of Thm 1.1: for the j-statement, the last assertion of Thm 4.2 carries the property from a
   curve over ℚ to every curve over a number field with that j.
6. Lemma C.3/C.4: the markings are the integers s = ±3; C.3(1) says s is admissible in ℚ; C.4's
   comparison goes through S over ℚ ⊂ ℂ (smooth proper base change, invariance under extension of
   algebraically closed fields, comparison).
7. Beauville Prop 2 is now quoted as the integral statement (pullback along the Albanese map
   injective with image of index two; checked in the cached text, lines "Proposition 2. The maps a^!
   … are injective and their images have index 2"), rational isomorphism deduced. The separate
   remark on the index was folded into the proof (Prop C.9 is now C.8 in the PDF).
8. BST: "show that a Sym³-projected cycle on E³, for certain E over ℚ, has infinite order in the
   Griffiths group over Q̄, from a computation with Frobenius at one prime of good reduction and a
   torsion-freeness condition at a second [Thm 4.8]". **Note on the referee's wording:** the
   recorded text of Thm 4.8 concludes infinite order in Griff²(W_{a,Q̄}); the nonvanishing in (1) is
   of a class in H¹(G_ℚ, …). So the Griffiths conclusion is over Q̄, not over ℚ.
9. `rem:crater`: no curve in the class has j = 0 (trace 0 as p ≡ 2 mod 3) or 1728 ((T)), so the
   component is ordinary and avoids 0, 1728, as Sutherland Thm 7 assumes.
10. Key-idea sentence rewritten ("The 7-torsion of H¹(L, Sym⁵T₇(−2)) has dimension at most six …").
11. `lem:sieve`(1): the coset counts include axis pairs; the proof now says they number
    O(α₄/d⁴ + α₆/d⁶ + 1) per coset and are absorbed in the error term, matching the separate
    O(X^{1/2}) count of axis pairs. (The condensed report gives only "axis pairs"; this is the gap
    found on rereading.)
12. Lemma 3.2 field B → K, class x → ζ; Thm 4.2 proof x → ζ, rational class y → ζ_V. Cor C.2 and
    (2.x) loc23: ȳ → b̄₂₃.
13. Confirmed: Remarks 2.9 and C.11 (now C.10) are not in Table 1; the trust paragraph now names
    Remarks 2.8, 2.9, 6.2, C.10 as citing companion results and not used.
14. `enumerate.py` uses `random.Random(20261206)` only for spot checks (400 identity checks, 200
    table checks); enumeration exhaustive, output seed-independent (`identity_self_checks` records
    the count 400). Stated in its docstring and the verification README.
15. The z ↦ 2z paragraph moved after Lemma B.2 (general s); Rem C.10 (`rem:cert-gamma`) points there.

## Exposition

- README: title, lede and citation use ℚ, ℂ, E⁵ (Unicode) and $`\overline{\mathbb Q}`$ for Q̄
  (double-struck, matching ℚ; GitHub-supported). `check-claims.py` lede normalization extended
  (ℚ, ℂ, ⁵, \mathbb, and `$` stripped on both sides); the lede check passes. Title words unchanged.
- "Ergodis" removed from `verification/README.md` and the `enumerate.py` docstring (replaced by the
  seed note). No other public file mentions it.
- `claim-ledger.md`: excluded from export in `papers/repositories.toml` ("private proof and priority
  ledger"); absent from the public mirror `~/src/math-papers/sym5-griffiths-density` (git ls-files);
  no manuscript or README text quotes it.
- Renames: field B (Lemma 3.2), ȳ (Cor C.2), and the auxiliary map in Lemma B.3 named Σ_g (not B).

## Artifacts (SHA-256, bytes)

- `arithmetic/velu.py` 3870 `8120c1a14ef264f4630b20dd5c17a54b9c870aec3aeddb5928de67b92eb421ca`
- `arithmetic/velu.json` 217 `e11ce3d41756ca4224d402166bfdd01df7ff3f07e4590cee5d999d1cfad51f61`
- `cross-check-23/linalg.py` 21380 `895ad83e3980e8fc45fd331ae1707c5709efc0e8bb944e9a079b666618e17875`
- `cross-check-23/linalg.json` 4408 `f3a925ba901c8286642d217265363d5d4583865cb8ab488c3ffd161f34c3bd50`
- `cross-check-23/smoothness.sing` 1345 `0f7eceb4ec491ddf5a47297b79143e9090505c4d0625176c2707f96a09d5d377`
- `cross-check-23/smoothness.out` 84 `0929822d17c07916f8583b4d103c9ded052255ffef0b9d39e8f5c7c85c70965e`
- `fixed-lines-23/enumerate.py` 34838 `caa0b3e1bc0a29c4fb4712d866c4944b6abdb25ca6dfbd3f381adc4bf5cdca2d`
  (docstring only; `fixed-lines.json` unchanged)
- Evidence entry `crosscheck23` (both replay commands); `identities` role now includes velu.py.
  Replay: `bash verification/replay.sh` (≈36 s), `make detector-check`.

## Gates

- `make -C papers/sym5-griffiths-density`: exit 0, no warnings or overfull boxes; 41 pages (was 39).
- `make release-check`: exit 0; 42 statements, 19 imports, 7 evidence entries; ledes and disclosure
  match; PDF byte-identical to a clean build (SHA-256 `5fac8b72…6936`).
- `make detector-check`: exit 0 (run once); Λ₂₃(cl B) = (0,6), all controls, N₃ = N₋₃ = 5; default
  replay incl. velu, linalg and the second enumeration; Singular smoothness (both cubics smooth,
  Segre control singular).

## Surfaces updated

`sym5_griffiths_density.tex` (intro tower title, key idea, trust paragraph, Table 1, BST, §7, App A),
`cycles.tex`, `machinery.tex`, `certificates.tex`, `applications.tex`, `appendix-fano.tex`,
`appendix-certificate.tex`, `refs.bib` (RuddTower v0.4.0), PDF, `README.md`, `flake.nix`,
`verification/{README.md, replay.sh, check-claims.py, claim-map.json, evidence.json,
imported-sources.json, detector-23/README.md}`, new `verification/arithmetic/velu.{py,json}`, new
`verification/cross-check-23/`, `fixed-lines-23/enumerate.py` and both affected `SHA256SUMS`,
`claim-ledger.md` (C1, C2, C8, C10), `literature-audit.md` (CG, Milne, Roulleau, Mumford, counts).
