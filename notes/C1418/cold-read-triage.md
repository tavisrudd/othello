# C1418 cold-read triage: chordal-conference-reconstruction

Date: 2026-12-09. Lane `clebsch`. Source report: notes/C1418/cold-referee-report.md (accept after
moderate revision). Commits: f93dffd8b (evidence, Makefile, flake), d7e62d46b (manuscript, PDF,
README, summaries), aa3f9896c (literature addendum), plus this file. Not exported, not tagged.

Validation: `taskset -c 0-2,4-14,16-23 ~/.claude/bin/run-quiet "nix develop . --command make check"`
from the paper directory: exit 0, six accepted evidence lines, zero Overfull/Underfull/LaTeX
warnings. AI disclosure, author line, license and citation blocks untouched (empty diff).

## New evidence

| Bundle                                              | Certifies                                                                                                   | Trust                                       |
|-----------------------------------------------------|-------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| verification/evidence/singular_members.{py,sing,json} | eliminant t(3t²+1)(5t²−9); Jacobian degrees 10, 6, 10 (radicals 10, 6, 5); chordal: dim 2, degree 4      | trusted execution of Singular 4.4.1 over ℚ  |
| same program, resultant part                        | Res(∂F) mod 2³¹−1 and 10⁹+7 = κ t¹⁰(3t²+1)¹⁰(5t²−9)²², degree 74 (order 6 at ∞)                             | exact modular arithmetic, stdlib Python     |
| verification/evidence/pinardin_zhang_coordinates.{py,json} | PZ action = Paley G under x_{i+1}↦i, x₆↦∞; s = −3(f₁+f₂); f₁−f₂ = −c_S; (6.4) ↔ 5b²=9a²; Y ↔ a²+3b²=0 | exact rational arithmetic                   |
| notes/C1418/checks/classical_frame_characters.py    | Sym³(Sym⁴)=12+8+6+4+0; 2I-invariants in Sym^n; Sym²W=1⊕A; W⊗W′=4⊕5; Sym³A^G dim 2                           | sympy, exact; not paper-facing evidence     |

Replay: `make check` (paper dir; Python 3.14.6 and Singular 4.4.1 from the paper flake's
`manuscript-cas` shell). Hashes: verification/sparse_shadow_export.sha256 and
notes/C1418/checks/SHA256SUMS. sympy was tried first for the elimination: a lex basis on one affine
chart ran >9 min without finishing (Singular: 6 s for the whole computation); Ergodis has no Gröbner
elimination kernel.

## Dispositions

| Comment                                   | Disposition                                                                                                                                       |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Major 1 (title, torsor weight)            | Partly. Section 5 demoted to subsection "The choice of chordal cubic" of Section 4, statements kept; intro paragraph cut to one sentence. Title unchanged: **awaits author**. |
| Major 2 (Open Problem 1 decidable)        | Done. New `prop:singular-members` (char 0, computer-assisted, trust boundary in its proof); `rem:five-cusps` replaced; Open Problem 1 now positive characteristic only. |
| Major 3 (Hankel lemma unused)             | Done. `lem:hankel-singular-locus` and its paragraph deleted. (Singular confirms the chordal Jacobian scheme is the reduced degree-4 curve; not stated.) |
| Major 4 (classical frame)                 | Done. `rem:binary-forms` after `thm:pencil`(b): plethysm, catalecticant, Klein f₁₂, Klein's B, Sym²W, W⊗W′, PZ quadric. Decompositions verified by characters. Refs added: Klein 1888, van Lint–Seidel 1966, Dolgachev CAG §9.4.4. Lemmens–Seidel and Hunt not added (Lemmens–Seidel unreachable; Hunt not needed). |
| Major 5 (Section 7 cohesion)              | Done. "One footing" paragraph, conclusion "halved and shifted" sentence and abstract tail removed; results kept, Section 7 intro subsection retitled "Two results on the conference matrix". |
| Major 6 (coda)                            | Not changed: verse, placement paragraph and end-matter order **await author**.                                                                     |
| Minor 1 (binary icosahedral lift)         | Done (−1 unique involution; G perfect makes projective ≅ linear).                                                                                  |
| Minor 2 (generate PSL₂(5))                | Done.                                                                                                                                             |
| Minor 3 (char-0 citation in char p)       | Done: irreducibility argument (reducible ⇒ singular along a surface) plus dim Sec = 3 (cone argument).                                            |
| Minor 4 (cross-frame constant)            | Done: ±ĉ_S/(10r) in orthonormal bases, stated in (4) and proved (κ_T² = 20/10⁴).                                                                   |
| Minor 5 (D_x injective on C)              | Done.                                                                                                                                             |
| Minor 6 (converse of triangle-cubic (i))  | Deferred: optional bridge to CTZ (7.4); not an error.                                                                                             |
| Minor 7 (Aut chordal "classical")         | Done: intro says the proofs are self-contained in all char ≠ 2, 3, 5.                                                                             |
| Minor 8 (social balance)                  | Checked against MSK v2: "jammed" is their non-strict notion; six-node state is 5-cycle positive, rest negative. Sentence corrected (old text had the sign pattern wrong) and the m ≡ 0 reason added. |
| Minor 9 (n ≡ 2 mod 4 source; i = j)       | Deferred (not a plain error).                                                                                                                     |
| Minor 10 (H¹ classical citation)          | Deferred (not a plain error; no verified source in hand).                                                                                         |
| Minor 11 (name lem:sextic)                | Done via `rem:binary-forms` (Klein's degree-six invariant; the design reading not added).                                                         |
| Minor 12 (absolute irreducibility reason) | Done.                                                                                                                                             |
| Minor 13 (locate Klein's cubic)           | Deferred; open problem kept (finite computation; card material).                                                                                  |
| Minor 14 (Dolgachev bib year)             | Deferred: published-volume details not verified from a consulted source.                                                                          |
| Minor 15 (slogans)                        | Done: both removed.                                                                                                                               |
| Minor 16 ("over ℂ" in abstract)           | Done.                                                                                                                                             |
| Style 4/7 (no strategy paragraph)         | Done: new subsection "Strategy" in the introduction.                                                                                              |
| Style 5 (abstract mechanism, contents tail) | Done: one mechanism sentence, no formulas; lattice/four-set tail removed (content kept in body and README Method). README lede matches. |
| Style 12 (Python pin, run time, tower)    | Done: Makefile uses `nix develop .#manuscript-cas`, TeX `.#manuscript` (was `..#`, broken standalone); paper flake.nix synced to canonical papers/flake.nix (same lock); versions and ~1 min run time in appendix and verification README; tower files moved to notes/C1418/checks/. |
| Style 14 (repeated Segre attribution)     | Done: the post-proposition sentence now refers back once.                                                                                         |
| Style 15 (H, M notation reuse)            | H reuse gone with the Hankel lemma; M reuse remains (deferred).                                                                                   |
| Style 19 (end matter)                     | **Awaits author** (order Conclusion → coda → appendix fixed by instruction).                                                                      |

## Awaiting the author

1. Title (referee Major 1 suggests retitling around the pencil and golden frame determinants).
2. Coda: verse, companion-placement paragraph, figure caption's Paper II claim (Major 6).
3. End-matter order (verification appendix after the coda).
4. papers/summary/README.md line 210 shared bullet still uses the old torsor emphasis; .zenodo.json
   metadata is release-time.
