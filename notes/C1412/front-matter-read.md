# Front-matter cold read: conference-noise-metastability (Kuramoto-landscape reader)

Scope read: brief, style guide, title, abstract, body.tex Section 1. Looked up only eq:defect and eq:K.

## 1. What the paper proves, and why
For ten identical Kuramoto oscillators coupled by the order-10 conference matrix, the ground-state set is a doubled K6 of thirty flat arcs through six binary states. Weak noise puts all stationary mass on those six states, and on the timescale eps^{-3/2} the visited valley converges (finite-dimensional laws, stationary or valley-restricted stationary start) to the symmetric walk on K6 with rate 2g/K. It is true because at a binary state four directions are only quartically confining, so its Gibbs weight (eps^{5/2} * eps^{4/4} = eps^{7/2}) beats an arc's (eps^4 per unit length); the arcs then act as resistors of conductance ~eps^5, and time = mass/conductance = eps^{-3/2}. (I had to supply the 5+4 split of the nine-dimensional quotient and the eps^5 myself; see 2 and 6.)

## 2. Stalls and unplaced terms
- "conductance of an arc set by the width of its tube ... eps^{7/2}/eps^5": eps^5 appears without derivation (eps times an eps^4 cross-section). Same paragraph: "weight of order eps^{7/2}" requires counting 5 stiff + 4 soft directions in a 9-dim quotient; never said.
- "Two constants enter: the conductance g ... and K": not said that g and K are the eps-free prefactors of eps^5 and eps^{7/2}, so "rate 2g/K" does not visibly connect to the key idea. Proof calls K a "mass"; intro calls it an "integral of e^{-q} for a quartic form q" (q undefined).
- "attains the spectral lower bound \eqref{eq:defect}" (Six oscillators): eq:defect, ell and P_- are defined only in Section 2. Also "C/\ell" in Related work: ell undefined.
- Proof of thm:main: "with $V=0$", "the generator \eqref{eq:chain}": V is introduced only in the next paragraph, eq:chain only in Section 7.
- "started from the equilibrium (capacitary) law on the boundary of one valley": metastability jargon, outside this reader's language.
- "nondegenerate quartic junctions" (abstract, general paragraph): no gloss.
- "harmonic mode counting" (physics term, unglossed); "thin horns" (evocative, unexplained); "projective degree count".
- "It is for sufficiently dense networks": had to re-read to resolve "It" = synchrony is the only stable state.
- "the cylinder $\widetilde A_i^\delta$" and "within a fixed distance of the energy minimum in the other five": "energy minimum" = the zero set? "five" only parses after counting 9-4.

## 3. Main Theorem: precision and strength
Precise and matches Scope: fd-convergence only, two named starts, no path/holding-time/point-start claims. Rate, holding time K/(10g), and 1/6+5/6 e^{-12gt/K} are mutually consistent. Minor: say explicitly the limit is independent of delta; say the "0" record has vanishing probability. Abstract gives g but not K, so the walk is not determined there; abstract general claim omits "flat torus". The "Six oscillators" arithmetic shows no *binary* ground state attains the bound for n=6, not that there is no network; "The difference is arithmetic" slightly overstates what that sentence proves. "exploratory numerics find none" is a hedge without a stated search domain (Scope) — state domain or drop.

## 4. Imitation / style-guide
No Strogatz signature phrases or feeling words; "hop like a random walker on a network of resistors" and "fails at its first step" are his principles, not his phrases. Fine.
Style guide (Sentence and paragraph discipline, canned moves): repeated corrective "not X but Y": "not at isolated states but along a connected network", "win by volume, not by energy", "not one unstable state but a connected network". Keep the key-idea one, rewrite the others.
Style guide (Two-track: one job per device): Lean companion and order-six trust level sit inside "Strategy of proof".
Style guide (Layered exposition / brief): capacitary-time sentence and uniform-integrability clause are verifier material in the front matter.

## 5. Paragraph jobs
1. SDE + Arrhenius expectation that fails. Good.
2. Conference matrix and the arc network; order parameter 2/5. Good.
3. Informal claim + notation for theorem. Good; valley definition heavy.
Thm + proof: proof cites V, eq:chain prematurely; reduce to a pointer list.
4. Holding time / capacitary time / eps V perturbation: three jobs; capacitary sentence belongs in Section on thm:time.
5. Key idea: the right job; missing exponent bookkeeping (above).
6. d > 2 threshold and generality. Good; Moessner sentence repeats Related work.
7. Six oscillators: contrast. Good; forward-references eq:defect.
8. Relation to synchronization theory: the paragraph this reader most wants; placed too late.
9. Scope: trust boundary. Good; UI clause is verifier detail.
10. Strategy of proof: good stages and named difficulty; Lean/census trust is a second job.
11. Related work (signed couplings, social balance, Luttinger-Tisza, Schmidt, Parisi): longest paragraph, mostly adjacent lineage; belongs largely in Section 2 next to eq:defect.
12. Related work (order by disorder): fine.
13. Related work (barrierless switching on graphs): verifier-facing but generous; acceptable.
14. Pointer to metastability methods: fine.

## 6. Three changes
1. Key idea: add the count. "The phases modulo rotation form a nine-dimensional torus. Near an arc, eight directions are stiff, so the arc carries weight of order eps^4 per unit length; at a binary state five are stiff and four quartic, giving eps^{5/2}·eps = eps^{7/2}. The conductance of an arc is eps times its cross-section, eps^5." And in the paragraph before the theorem: "g and K are the prefactors: an arc has conductance g eps^5 and a valley weight K eps^{7/2} (up to the same normalization)."
2. Remove forward references: in Six oscillators state the bound inline ("E >= -n ell/2 with ell = sqrt(n-1) the top eigenvalue of C, with equality iff (e^{i theta_j}) lies in that eigenspace"); introduce eps V before the proof or drop V and eq:chain from the intro proof; move the capacitary-time sentence out; gloss "nondegenerate quartic junction" once.
3. Reorder and trim for this reader: move "Relation to synchronization theory" to directly after the Key idea (fix "It is for sufficiently dense networks" -> "Synchrony is the only stable state for ..."); cut paragraph 11 to two sentences, moving the Luttinger-Tisza/Schmidt/Parisi lineage to Section 2; move the Lean and order-six trust sentences out of Strategy into one separate verification sentence.
