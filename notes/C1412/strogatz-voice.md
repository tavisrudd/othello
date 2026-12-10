# How Strogatz's best papers are written: a voice note for the conference-noise-metastability rewrite

Purpose: ground the rewrite of the front matter (title, abstract, introduction, main theorem,
key-idea paragraph) and section openings of `papers/conference-noise-metastability` in the
actual prose of Strogatz and his rigorous-synchronization coauthors. Every quotation below was
copied from the extracted text of the paper named; page numbers are the arXiv/journal page.

Use: principles, not phrases. `paper-brief.md` ("Appeal to him, do not ape him") governs; where a
recommendation below conflicts with it or with `papers/style-guide.md` (theorem placement, words of
feeling), those win. The Gibbs-measure gloss in Section 5 uses another normalization; the paper's is
proportional to exp(-U/ε-V).

## 1. Sources actually read

| Paper                                                                                                                                       | Key / source                                                         | Parts read                                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------|
| A. Townsend, M. Stillman, S. H. Strogatz, "Dense networks that do not synchronize and sparse ones that do", Chaos 30, 083142 (2020)           | arXiv:1906.10627v4                                                   | Full text (abstract, lay paragraph, Secs. I–V)                                   |
| M. Kassabov, S. H. Strogatz, A. Townsend, "Sufficiently dense Kuramoto networks are globally synchronizing", Chaos 31, 073135 (2021)          | arXiv:2105.11406v1 (lit cache, sha256 cb25a266...223d)               | Abstract, lay paragraph, Secs. I–III opening, Theorem 5 and proof, Sec. VI        |
| M. Kassabov, S. H. Strogatz, A. Townsend, "A global synchronization theorem for oscillators on a random graph", Chaos 32, 093119 (2022)        | arXiv:2203.03152v1                                                   | Abstract, lay paragraph, Secs. I–III opening, Theorem 11, Sec. VI, Discussion     |
| S. H. Strogatz, "From Kuramoto to Crawford: exploring the onset of synchronization in populations of coupled oscillators", Physica D 143, 1–20 (2000) | Published PDF (course-site copy)                                     | Abstract, Secs. 1–3.4, 5, 8 end, 9 opening, 11 (Daido exponent passage)          |
| R. E. Mirollo, S. H. Strogatz, "Synchronization of pulse-coupled biological oscillators", SIAM J. Appl. Math. 50, 1645–1662 (1990)            | Published PDF (SIAM scan copy)                                       | Abstract, Sec. 1, Sec. 3 opening (intuitive account and proof roadmap), Sec. 4 opening |
| D. J. Watts, S. H. Strogatz, "Collective dynamics of 'small-world' networks", Nature 393, 440–442 (1998)                                     | Published PDF (course-site copy)                                     | Abstract paragraph and first page                                                |
| D. M. Abrams, S. H. Strogatz, "Chimera states for coupled oscillators", Phys. Rev. Lett. 93, 174102 (2004)                                   | arXiv:nlin/0407045v1                                                 | Full text                                                                        |

Not read: Wiley, Strogatz, Girvan, "The size of the sync basin", Chaos 16, 015103 (2006). It is not
on arXiv and no open copy was found; nothing below describes it. (The brief's arXiv id 2105.11512
for the 2021 paper is wrong; the paper is arXiv:2105.11406.)

## 2. The rigorous group, paper by paper

### 2.1 Townsend–Stillman–Strogatz 2020 (TSS), "Dense networks that do not synchronize and sparse ones that do"

Abstract, sentence by sentence (p. 1):
1. Known fact, stated as a guarantee: "For any network of identical Kuramoto oscillators with
   identical positive coupling, there is a critical connectivity above which the system is
   guaranteed to converge to the in-phase synchronous state, for almost all initial conditions."
2. The gap: "But the precise value of this critical connectivity remains unknown."
3. History as a ladder of numbers (79.29% in 2018, 78.89% in 2019), with names and years.
4. Their claim, hedged: "Here, by focusing on circulant networks, we find clues that the critical
   connectivity may be exactly 75 percent."
5. A small concrete improvement (68.18% to 68.28%).
6. Turn to the opposite regime; question; "We prove a partial result".
7. What is missing, stated plainly: "To finish the proof, one also needs to rule out all other
   candidate attractors. We have done this for n = 8 ... but the problem remains open for larger n."
8. Closing moral that echoes the title: "Thus, even for systems as simple as Kuramoto oscillators,
   much remains to be learned about dense networks that do not globally synchronize and sparse ones
   that do."

Lay paragraph (Chaos format, bold block before Sec. I): opens with the physical point "The dynamics
of a system of oscillators can be profoundly affected by its wiring diagram", gives the two
known extremes (all-to-all synchronizes; a ring supports twisted states, defined in one clause:
"phases differ by a constant amount from one to the next around the ring"), poses the question
"Under what conditions can we be sure...?", and ends on applications (clocks, sensors, radios).

Main result placement: there is no formal theorem. Conjectures and the partial result are stated
in prose in the introduction; the computations live in Secs. III–IV. Notation before the first
claim: one equation (the model, Eq. (1)) and one definition (connectivity mu = minimum degree over
n-1). Defined terms are introduced in words before symbols: "We say that a system of oscillators
globally synchronizes if...".

Key idea: a picture (Fig. 1, six circulant networks) and the phrase "razor's edge": "networks
... which lie on the razor's edge of being able to avoid global synchrony" (p. 1). The degenerate
case is described in exactly the terms our paper needs: "that twisted state has all negative
eigenvalues, apart from four zero eigenvalues which render linear analysis insufficient" (p. 1).
The slow escape is quantified, not hand-waved: "it takes an algebraically long time of O(ε^{-1}) to
escape that neighborhood before settling into the synchronous state. This super-slow escape time
hints that these networks are poised at criticality." (Sec. III.A, p. 4.)

Proof signposting: "To see this, use (5) and the identity..." (p. 3); "To prove this, we need to
show that each Jacobian ... has at least one strictly positive eigenvalue" (p. 5). Goal first,
then the computation.

Limitations: blunt, sometimes rueful. "Simulations show that, sadly, this twisted state is weakly
unstable. We had hoped it would be stable" (p. 1). "Unfortunately, we have not been able to improve
on the lower bound with just twinning" (p. 4). "The lesson is that a brute-force search quickly
becomes computationally hopeless. A new idea is needed." (Sec. IV, p. 5.) Discussion opens "Much
remains to be learned..." and ends with applications.

Length and tone: about 6 pages; first person plural; short declarative sentences; occasional
emotion words ("sadly", "tantalizingly", "remarkable networks", "a surprise").

### 2.2 Kassabov–Strogatz–Townsend 2021 (KST21), "Sufficiently dense Kuramoto networks are globally synchronizing"

Abstract (p. 1): (1) "Consider any network of n identical Kuramoto oscillators in which each
oscillator is coupled bidirectionally with unit strength to at least µ(n−1) other oscillators."
(2) Defines the threshold in words, with both sides. (3) "The precise value of the critical
connectivity remains unknown, but it has been conjectured to be µc = 0.75." (4) Prior bounds with
names and years. (5) "In this paper, we prove that µc ≤ 0.75 and explain why this is the best upper
bound that one can obtain by a purely linear stability analysis." Five sentences; the result is a
single number; the second half of the last sentence says what the method cannot do.

Lay paragraph: "The Kuramoto model of coupled oscillators offers an ideal playground for exploring
how the structure of a network affects the dynamics it can display." Then: "Even in this
minimalist setup, mysteries abound." The result in words ("if every oscillator is connected to at
least 75% of the others, the system globally synchronizes, regardless of the details of its wiring
diagram"), the method in one sentence ("trigonometric identities and optimization arguments ...
involving the first two moments of the oscillator phase distribution"), then what remains open.

Introduction: opens "Coupled oscillators often synchronize spontaneously." Then states the expected
picture and immediately undercuts it: "One expects that dense networks are more inclined to be
globally synchronizing ... But trusting intuition here can be dangerous." (p. 1), backed by two
counterexamples in one sentence (trees; dense networks with patterns). The model is justified
physically before it is written ("By going into a rotating frame ... phase-locked states in the
original frame correspond to equilibrium states in the rotating frame"), and the gradient structure
is used to dismiss complications: "we do not need to concern ourselves with the possibility of more
complicated invariant sets like limit cycles, tori, or strange attractors." Before the proof begins,
the limits of the method are flagged: "any attempt to show µc < 0.75 with linear analysis (in the
style of our argument) is most likely futile" (p. 2).

Main theorem: Theorem 5, Sec. V, page 5 of 6: "If µ̃ > 3/4, then the only stable equilibrium is the
all-in-phase state." One line. Everything else is a lemma. The headline was already stated in
words three times (abstract, lay paragraph, intro) before it appears formally.

Key idea: geometric. The order parameter is "the centroid of the oscillators' positions on the unit
circle" (Sec. III); lemmas are introduced by what they will do ("The resulting inequality ... play[s]
a crucial role in our proof").

Proof signposting: "Finally, we are ready to prove our main result." Heuristic sections are
labelled as such: "We will roughly sketch an argument here without attempting to make it precise."
(Sec. VI.)

Limitations: Sec. VI ends with a speculative picture ("a minefield of patterns on their own
razor's edge of stability") and a clear statement of belief versus proof: "We believe that such
networks do not support linearly stable patterns ... but we are currently unable to rule them out
rigorously."

### 2.3 Kassabov–Strogatz–Townsend 2022 (KST22), "A global synchronization theorem for oscillators on a random graph"

Abstract: (1) "Consider n identical Kuramoto oscillators on a random graph." (2) Specifies the
random graph in words. (3) Defines "globally synchronizing". (4) Poses the question as a question:
"Is there a critical threshold for p above which global synchrony is extremely likely but below
which it is extremely rare?" (5) What is suspected. (6) Prior result. (7) "Here we improve that
result by showing that p ≫ log²(n)/n suffices." (8) A concrete, finite-size number: "there is more
than a 99.9996% chance that a random network with n = 10^6 and p > 0.01117 is globally
synchronizing."

Introduction: broad motivation in one paragraph (biology, physics, "beyond-Moore's law" devices,
gradient descent), then "In such settings, global issues come to the fore." The conjecture is
stated with the authors' stance: "Ling et al. conjectured, and we agree with them, ..." The gap
is quantified: "we come within a factor of log(n)". A paragraph explains why simulation cannot
settle the question ("their basins might be minuscule but could nevertheless have positive
measure"). There is a dedicated Sec. II, "Overview of our proof strategy", one page before any
lemma: "The key to our proof is to establish conditions on these two spectral norms that force any
stable equilibrium to have phases that lie within a half-circle."

Main theorem: Theorem 11, Sec. V, page 7 of 9, with three technical hypotheses; it is followed by a
one-sentence reading: "Theorem 11 shows that a graph's global synchrony can be ensured by the size
of ‖∆A‖ and ‖∆L‖ alone." The word "Remarkably" introduces this structural point in Sec. I.

Computer assistance and limits: candid. "Our computer program can be turned into a proof ...
However, writing the proofs down is unwieldy" (Sec. VII.A). "These improvements also provide good
evidence—but not a proof—that ..." The Discussion closes with "it is a future challenge to write
down a formal proof."

## 3. Classics, for voice

- From Kuramoto to Crawford (2000). Abstract ends "It is a lovely winding road, with excursions
  through mathematical biology, statistical physics, ...". Sec. 1 opens with a person and a
  document, not a definition. The order parameter is introduced as a picture: "imagine a swarm of
  points running around the unit circle" and "the population acts like a giant oscillator" (Sec.
  3.2). Sec. 3.4 is titled "Puzzles": "These numerical results cry out for explanation." Surprises
  are framed against an explicit wrong guess: "That was a big surprise — the obvious guess was that
  β = 1/2, the square-root scaling familiar from pitchfork and Hopf bifurcations" (Sec. 11).
  Open problems are dated and flat: "As of March 2000, there are no rigorous convergence results
  about the finite-N behavior of the Kuramoto model." Rigor is motivated by a concrete paradox (the
  K = 0 case with r(t) dense in [0,1], Sec. 5.1).
- Mirollo–Strogatz (1990). The introduction opens with a quoted eyewitness description of
  fireflies; the main result appears in the abstract and is repeated verbatim in Sec. 1 and Sec. 4:
  "for almost all initial conditions, the population evolves to a state in which all the
  oscillators are firing synchronously." Before the N-oscillator proof: "Before beginning the
  analysis, we give an intuitive account of the way that synchrony develops" (positive feedback:
  groups "absorb" others), then a two-part proof roadmap naming Theorems 3.1 and 3.2, then "The
  argument appears somewhat technical, but is based on simple ideas involving the volume-expansion
  properties of the return map." Discussion: "In retrospect it may seem obvious ... On the other
  hand, we might well have imagined that the system could remain in a state of perpetual
  disorganization", and it says which assumption is essential (concavity) and what fails without it.
- Watts–Strogatz (1998). Abstract: the usual dichotomy ("completely regular or completely random"),
  the claim that reality lies between, the tunable model, the finding as a paradox resolved ("highly
  clustered, like regular lattices, yet have small characteristic path lengths, like random
  graphs"), a coined name, real examples. Body: "These limiting cases might lead one to suspect
  that large C is always associated with large L ... On the contrary, Fig. 2 reveals ...".
- Abrams–Strogatz (2004). Opens with myth ("In Greek mythology, the chimera ..."), then sharp
  negations to establish novelty: "Nothing like this has ever been seen for identical oscillators.
  It cannot be ascribed to ... Furthermore, it has nothing to do with ...". "In this Letter we
  explain where the chimera comes from and pinpoint the conditions that allow it to exist." Studies
  "the simplest system that supports a chimera state"; chooses a cosine kernel because it "allows
  the model to be solved analytically".

## 4. Cross-cutting voice rules for the rewrite

1. Open with the phenomenon or the question, not the formalism. Every paper read starts with a plain
   physical sentence ("Coupled oscillators often synchronize spontaneously.") or a concrete
   "Consider ..." setup.
2. State the result in words, at least twice, before the formal theorem. Formal theorems are short
   and arrive late (KST21 Theorem 5 on p. 5; KST22 Theorem 11 on p. 7). Notation before the headline
   claim is one model equation plus one or two definitions given in words ("We say that ... if ...").
3. Build surprise against a named expectation: "One expects ... But trusting intuition here can be
   dangerous"; "the obvious guess was ..."; "These limiting cases might lead one to suspect ... On
   the contrary". Then give the reason in one sentence.
4. Give a picture: oscillators as points on the unit circle, the order parameter as a centroid,
   networks drawn as figures, a mechanism in plain words (groups "absorbing" other oscillators).
5. Quote numbers. Thresholds, constants, finite-size probabilities, exponents: the abstracts carry
   specific values (75%, 0.6828, 99.9996%, O(ε^{-1})).
6. Name the minimal model and justify the choice ("the simplest version of the model", "the
   simplest system that supports ...", "allows the model to be solved analytically").
7. Separate proof from evidence from belief, in words: "We prove", "we find clues", "good evidence—
   but not a proof", "We believe ... but we are currently unable to rule them out rigorously".
8. Say what the method cannot do, early (KST21 intro: linear analysis is "most likely futile"
   below 0.75).
9. Signpost proofs by purpose: "To see this, ...", "The key to our proof is ...", "Finally, we are
   ready to prove our main result." A one-page "Overview of our proof strategy" is acceptable.
10. End on what remains: "Much remains to be learned ...", "A new idea is needed.", "it is a future
    challenge ...".

Vocabulary they use (all seen in the texts read): identical oscillators; phase-locked state;
equilibrium; stable equilibrium; in-phase / all-in-phase state; anti-synchronized / "nearly in
anti-sync"; twisted state; pattern ("the network supports a pattern"); globally synchronizing;
almost all initial conditions; set of measure zero; basin; attractor; competing attractor; gradient
system; rotating frame; order parameter; Jacobian, eigenvalues, zero eigenvalues; linear stability
analysis / "linear analysis insufficient"; weakly (nonlinearly) unstable; razor's edge; "continuous
families of ... equilibria"; clusters; wiring diagram; local minima / global minimum (KST22, via
gradient descent).

What they avoid (absent from every paper read): measure-theoretic or stochastic-process
machinery in front matter; undefined acronyms; long notation blocks before the result; claims of
generality the proof does not support; adjectives that are not backed by a number or a figure.
"Energy landscape" does not occur in the texts read; "gradient system" plus "local minima" is how
they invoke it. Noise is absent from all seven papers read (Sakaguchi's stochastic frequencies are
mentioned in passing in Kuramoto-to-Crawford), so every noise concept must be introduced from
scratch.

## 5. Translation table: our vocabulary to theirs

| Our term                            | What a Strogatz-group reader recognises                                                                                     | Gloss needed?                                                                                                     |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| energy / potential V                | "the gradient system ... (1) is a gradient system"; minus the sum of couplings times cosines                                | No, but write the energy explicitly once                                                                          |
| ground-state set / plateau set      | "continuous families of equilibria" (TSS Sec. IV); "phase-locked states with zero energy"                                    | One clause: "a connected network of zero-energy phase-locked states"                                              |
| arc                                 | "a one-parameter family of phase-locked states"                                                                              | One clause on first use                                                                                           |
| binary state                        | "each oscillator in phase or in antiphase" (cf. "nearly in anti-sync", KST21 Sec. VI); two antipodal clusters              | No                                                                                                                |
| valley                              | "basin" / "well around a stable equilibrium"                                                                                | No, but say "isolated stable equilibrium" for the six-oscillator control                                          |
| quartic junction                    | "zero eigenvalues which render linear analysis insufficient" (TSS); "degenerate minimum"                                    | Yes: "where several arcs cross, the energy is flat to fourth order in more than two directions"                     |
| Gibbs measure                       | none; physicists know "Boltzmann distribution"                                                                              | Yes: "the long-run distribution of the noisy oscillators, proportional to exp(-2V/ε²)"                           |
| entropic / volume selection         | physicists: "order by disorder" or "entropic selection"; not in the texts read                                               | Yes: "noise favours the states with the most room around them, not the lowest energy"                            |
| capacity                            | "conductance" of a resistor; KST22 already uses the graph Laplacian and "diffusion on graphs"                                | Yes: "the effective conductance of the arc, as in an electrical network"                                         |
| Dirichlet form                      | none                                                                                                                         | Keep out of the front matter; in the body, "the energy of a flow" with one clause                                 |
| Markov-chain limit                  | "random walk on the six states" / "hopping"                                                                                 | No                                                                                                                |
| finite-dimensional distributions    | none                                                                                                                         | Yes, or avoid: "at any finite set of times, the state statistics converge to those of the random walk"           |
| metastability / exit time           | "switching", "noise-induced transitions"; physicists: Arrhenius / Kramers law                                               | Use "switching"; name Arrhenius for the six-oscillator contrast                                                   |
| ε^{-3/2} timescale                  | TSS: "algebraically long time of O(ε^{-1})" for escape from a degenerate twisted state                                       | No; cite the TSS phrase as the deterministic cousin                                                               |
| conference matrix                   | none; a "signed coupling matrix" with attractive and repulsive links                                                         | Yes: "a symmetric ±1 coupling matrix C with zero diagonal and C² = 9I"                                            |

## 6. Recommendations for our abstract and introduction

1. Use the KST abstract skeleton: "Consider ten identical Kuramoto oscillators coupled by a signed
   conference matrix ..." (setup in words); the expected behaviour; "Here we prove ..."; the
   numbers (six states, thirty arcs, ε^{-3/2}, √30π⁴/96); one sentence on why; one sentence on the
   six-oscillator contrast. Keep it to roughly six sentences and no probabilistic terms.
2. Build the introduction around a named wrong expectation, in the "trusting intuition here can be
   dangerous" / "the obvious guess was" mould: one expects weak noise to pick the lowest-energy
   states and to switch between them on an Arrhenius (exponential) timescale. Both expectations
   fail: the selection is by volume, and the switching has no barrier and is polynomial in 1/ε. Say
   so in two short sentences, then give the reason.
3. Hook into their own open thread: TSS found twisted states with zero eigenvalues "which render
   linear analysis insufficient" and an "algebraically long" O(ε^{-1}) escape. Our junctions are a
   noise-driven, rigorous version of the same razor's-edge degeneracy. One sentence citing TSS and
   KST21 makes the paper legible to this reader as part of their program.
4. Give the picture before the formalism: oscillators on the unit circle split into two antipodal
   clusters; the six binary states as nodes and the thirty arcs as edges of a doubled K6 (a figure
   in the introduction); the arcs as resistors and the switching as a random walk through a resistor
   network. State "conductance √30π⁴/96" as a number a physicist could check.
5. State the main theorem in words in the lay-style opening and again at the end of the
   introduction; place the formal theorem after the model section, with no more notation than the
   energy, ε, and the six-state graph. Keep "Dirichlet form", "capacity", and "finite-dimensional
   distributions" out of the abstract and introduction; use the glosses in Sec. 5.
6. Present the six-oscillator system as the control, in the Watts–Strogatz "on the contrary"
   rhythm: isolated minima, positive eigenvalues, Arrhenius switching. The contrast isolates the
   cause (more than two soft directions meeting at a junction), as Mirollo–Strogatz isolate
   concavity.
7. Separate proved, computed, and believed claims in words, and say early what the method does not
   cover (for example other n, or other signed couplings), ending the paper with concrete open
   problems in the "A new idea is needed" register.
8. Tone: first person plural, short declarative sentences, numbers instead of adjectives, at most
   one or two words of feeling ("surprisingly", "remarkably") each placed where the reader's
   expectation is overturned.
