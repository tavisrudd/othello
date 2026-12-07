# C1384 report (worker claude-c1384, commits c49d5c31b, 0d3f3c415; recorded verbatim by the supervisor)

**1. Structure**
- §1 (main file): the cofinite theorem `thm:main` and the theorem at 7 `thm:main-seven`, the key idea, strategy and trust boundary, related work.
- §2 `proofmap.tex`: a table of steps and mechanisms, the proof chain, where the difficulty lies.
- §3 `setting.tex`: the family, admissibility, Abel–Jacobi classes at ℓ, the imported certificate machinery.
- §4 `torsor.tex`: the family class and its monodromy, with full proofs.
- §5 `integral.tex`: the integral Betti class η and the change of coefficient prime. I use "coefficient prime" throughout, not "regulator prime".
- §6 `criterion.tex`: Theorem A (Frobenius conditions at ℓ) and Theorem B, the Galois-image criterion in coset form.
- §7 `levelthree.tex`: the eight maximal subgroups at level 3 that avoid the certificate set.
- §8 `gonality.tex`: the affine monodromy gonality bound.
- §9 `largeprimes.tex`: non-surjective images for ℓ ≥ 37. The genus bounds are now proved directly by counting cosets, so no closed genus formulas are needed.
- §10 `cofinite.tex`: the proof of the cofinite theorem.
- §11 `seven.tex`: the curve of sections, the w-line, and the theorem at 7.
- §12 `trust.tex`: what is proved, imported and computed.
- §13: open problems, then the AI disclosure and bibliography.

**2. Theorems (stable labels; 46 statements in the claim map, all coverage absent)**
- **Headline:** `thm:main`; precise form `thm:cofinite-ell` (ℓ ≡ 3 mod 4, ℓ ≥ 37, ℓ ∉ P_η).
- **Theorem at 7, as a step:** `thm:seven` and `cor:seven-families`. Outside a finite set, the only rational j it misses lie on X₀(7), X_s⁺(7) and X_ns⁺(7).
- **Torsor:**
  - `lem:admissible`, `prop:edge-family`.
  - `lem:correspondences` gives the composition law with its own proof, which fixes the C1383 erratum.
  - `lem:relative-class`, `thm:family-class`, `lem:kodaira`, `lem:linear-monodromy`, `lem:sym5`, `thm:affine-monodromy`, `prop:c7`, `prop:local-seven`.
- **Change of prime:** `lem:torsion-free`, `lem:betti-class` (C1386 red-team item N10 applied), `prop:comparison`, `thm:almost-all-primes`.
- **Criterion:** `lem:sheets`, `lem:s4`, `thm:frobenius-conditions`, `thm:galois-image`, `cor:route`.
- **Level 3:** `lem:oriented`, `lem:even-order`, `lem:lifts`, `prop:local-classes`, `prop:complex-conjugation`, `thm:avoiders`. `prop:level-three` is stated as a new assembly (item N8).
- **Gonality:** `thm:gonality` (stated over ℂ), `prop:triangles-seven`, `cor:gonality-torsor`, `cor:bounded-degree`. Frey's rational-point hypothesis is met by a rational point over t = 5 (item N3).
- **Large primes:** `prop:serre-classification`, `prop:genus-bounds`, `cor:surjective`.
- **Curve of sections at 7:** `lem:mod3-cases`, `lem:sections`, `lem:equidistribution`, `thm:sections-genus`, `lem:w-line`.

**3. Imports**
- **Author:** only sym5-griffiths-density v0.7.0.
- **Non-author, used in proofs:**
  - SGA 4 XVI 4.1 and 1.6, XVIII 2.9 and 3.2.5; SGA 4½; Jannsen.
  - Colliot-Thélène–Skorobogatov §1.1.
  - Bosch–Lütkebohmert–Raynaud §1.2 Prop. 8.
  - Herfurtner Table 1, p. 322.
  - Stichtenoth Thm 3.11.3; Hurwitz 1893, p. 404.
  - Faltings 1983; Ellenberg–Hall–Kowalski Thm 9 (Frey).
  - Serre 1972 §§2.4–2.6; Rebolledo–Wuthrich; Sutherland–Zywina; Serre 1981.
- **Related work only:** Cadoret–Tamagawa I and II, Cadoret 2021, Dvornicich–Zannier, Hain–Matsumoto, Kerr–Tayou.
- **Read depths:** recorded in `notes/C1384/literature.md`. None of the 21 sources was read at full text; most were read in part at the cited place.
- **Corrections the literature check found, now applied:**
  - arXiv:1402.3498 is by Rebolledo–Wuthrich, not Baran.
  - The correct DOI for Serre 1972 is 10.1007/BF01405086. The shared literature cache still files it under the wrong DOI key; nothing was changed there.
  - The published Herfurtner paper has no §7.
  - The cycle-class passage in Colliot-Thélène–Skorobogatov is on pp. 6–7 of arXiv v2.
- **Novelty:** the paper makes no novelty claim, and the claim ledger has no novelty rows.

**4. Verification bundle** (`verification/`)
- **Layout:** three parts, `torsor/`, `level3/` and `prime/`, each with its own `SHA256SUMS`. Every file is git-tracked, and outputs are `.txt` or `.json`.
- **Replay:** one `replay.sh`, about 2.5 minutes; a `--full` mode adds the unpruned search, about 15 minutes.
- **Registries:** `imported-sources.json` (22 entries), `evidence.json` (13 bundles) and `claim-map.json`.
- **Scrubbing:** all card IDs and notes references are gone. Only four outputs changed: three lost superseded or out-of-scope content or one printed tag, and `jline-full.txt` changed only in the file name GAP prints in a warning. The rest are byte-identical to the source bundles.
- **Toolchain:** the flake's versions match the original runs (PARI/GP 2.17.3, GAP 4.15.1, Singular 4.4.1).

**5. Gate results**
- `make release-check` passes: replay, claims checker, and a clean build identical byte for byte to the tracked PDF.
- `check-claims.py` passes. It also scans the whole paper tree for card IDs and for reviewer, referee, red team, forecast, registered, "fixed before" and draft.
- `.zenodo.json` is in the paper root.
- `make full-check` was not run. Its output file was regenerated once with the same command (826 s).

**6. Labels of sym5-griffiths-density v0.7.0 to fix**

The manuscript prints these as `\Dens{label}`; replace each with its number once v0.7.0 is final:
- **Theorem-like statements:** def:certificate, def:good-residue, setup:global, lem:fano-projector, lem:frobenius-criterion, lem:integral-model, lem:local-tower, lem:moduli, lem:return, lem:spread, lem:transport, prop:chebotarev, prop:sibling-sign, prop:specialization, cor:loc23, thm:certificate.
- **Sections and appendices:** app:fano, subsec:fano, subsec:fano-recipe, subsec:sibling-sign, subsec:towers.
- **Equations:** eq:aj, eq:fano-rho, eq:kappa, eq:projector, eq:root-model.

The paper assumes C1387 states `def:certificate` with condition (1) as "p ≥ 5, p ∉ {7, ℓ}, p ≡ 2 mod 3". It also assumes `thm:certificate`, `lem:return` and `lem:frobenius-criterion` hold for a general coefficient prime ℓ. If C1387 words these differently, `setting.tex` needs a matching edit.

**7. Open items**
1. The Fable cold read and its repairs, followed by a paragraph-level style pass. `style-check.md` lists the rows still marked partly or open.
2. Sutherland–Zywina is cited for the moduli interpretation of modular curves after reading only the abstract. It needs a proper pinpoint before export.
3. The compatibility of Betti and ℓ-adic cycle classes rests on Colliot-Thélène–Skorobogatov, who give only a sketch reference. A direct proof for this cycle would remove the import.
4. Stichtenoth Thm 3.11.3 is confirmed only through two citing papers, and Frey's Prop. 2 only through reviews.
5. Theorem A step (5) and `lem:s4` use a description of X₀(9) (how its two maps relate to cyclic subgroups of order 9) without a cited source. The cold reader should test it against the companion paper's coordinates.
6. The optional Rust routes were not rerun after I renamed one JSON key in `genera.rs`.
7. No conceptual diagram yet.

