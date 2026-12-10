# C1422: first-release style-guide check, icosahedral-cubic-pencil

Date: 2026-12-09. Required by papers/style-guide.md ("A new paper ends its first release round with an
item-by-item check against every section of this guide, recorded in its card"). Checked against
revision 0e69e27fb + layout fixes 6dc5eb104 + README earlier-work alignment. Inputs: cold reads 1 and 2
(notes/C1422/cold-read-1.md, cold-read-2.md), visual check (visual-check.md).

| Guide section                         | Status | Evidence / note |
|---------------------------------------|--------|-----------------|
| Stylistic model                       | pass   | Central idea visible on page 1–2 (headline paragraph, "The idea"); calm tone; no advertising adjectives (grep clean). |
| Governing principles                  | pass   | Object, question and result lead; literature and verification follow; claims at true strength after cold reads 1–2 (B(i) stated as a Galois-module isomorphism; B(iii) as equality of torsor classes). |
| Layered exposition                    | pass   | Audience named (primary: cubic-threefold/equivariant geometers; adjacent: arithmetic geometers). Glosses at first use: chordal, five-cusp, Hauptmodul, descent map, instanton bundle, golden/exotic. Conventions paragraph in §2. |
| Two-track architecture                | pass   | Problem / mechanism ("The idea") / exact proof / verification boundary (§1.3, Appendix A) separated; proof roadmap before Theorem 3.2 says what to retain and what to skip. |
| Introductions and abstracts           | pass   | Abstract answers the four diagnostics; headlines lead, implications stated, no proof details or list ending (Tavis's request). "We prove". README lede identical in substance to the abstract. Opening sequence: object, headline, theorems, idea, strategy/trust, earlier work. Nothing cut from earlier abstracts is lost from the body (map formula, branch locus, Hauptmodul, κ(P₂) all in §§3–5). |
| Programme papers                      | pass   | No series banner or ordinal in front matter; series poem, map and ordinals only in the unnumbered coda; companions named by title at first mention; "this paper" used. |
| README math                           | pass   | Unicode only; no \operatorname or macros; braces n/a. |
| README DOI and citation hygiene       | n/a    | No deposit yet: README has no DOI badge and no pre-deposit disclaimer. Add the concept badge + "Originally published" line after Tavis creates the deposit. |
| Theorem and proof architecture        | pass   | Semantic labels throughout (thm:, prop:, lem:, cor:, rem:, eq:, tab:, fig:, imp:); no \tag, no typed numbers (grep clean). Imported results (I1)–(I3) named before use; finite steps identified. |
| Computational and formal evidence     | pass   | Appendix A table: statement → program, exactness, independent checks, toolchain versions, fixed seed; trusted-execution boundary stated once. No Lean. |
| AI assistance disclosure              | pass   | Verbatim standard form; diffed against chordal-conference-reconstruction: identical. README copy identical. |
| No process details                    | pass   | Grep for reviewer/referee/red team/forecast/registered/fixed before/draft/card/gate: only the disclosure's "drafting". Verification headers cleaned (1601e4994). |
| Literature, novelty, tone             | pass   | Theorem-level citations; Tschinkel–Zhang §7 credited for the two-dimensional Hom space; Hartlieb credited for the conclusions of the Siegel-locus statement, Lemma 5.5 correction stated neutrally; novelty stated once in "Earlier work"; README earlier-work aligned. |
| Terminology and notation              | pass   | One symbol per role after cold read 2 (ξ binary quartic, Ξ(ρ), θ/ι in the Siegel proof, Σ surface, T = μ₃⁵/μ₃, χ order-3 character, L lattice, κ descent). Title in title case; date "December 2026". |
| Figures, tables, exact data           | pass   | Hexagon programme map with caption stating its job; tables captioned, floats placed (visual check: no must-fix; should-fix items applied in 6dc5eb104). |
| Sentence and paragraph discipline     | pass   | No "load-bearing", no "Moreover/Furthermore", no canned contrasts (grep + read). |
| Conclusions and open problems         | pass   | §7 "Conclusion and open problems": conceptual bridge (one invariant H¹(A₅, H₁(J,ℤ))), proved boundaries (existence by computation; no geometric map), general mechanism stated as what the proof gives, four concrete problems with context. |
| Revision and review protocol          | pass*  | Statement/section-opening read; two fresh Fable cold reads with journal reports (R&R → accept after minor revision); visual inspection by sub-agent; clean build, 0 warnings. *Blind before/after comparison by two audiences (step 7) not run. |
