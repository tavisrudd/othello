# C1418: major-revision plan for chordal-conference-reconstruction

Lane: `clebsch`. Date: 2026-12-09. Planning document only; no manuscript edits.

Inputs read in full: `CLAUDE.md`, `papers/style-guide.md`, `notes/C1414/cold-referee-report.md`,
`papers/chordal-conference-reconstruction/chordal_conference_reconstruction.tex`, its `README.md`
and `verification/README.md`. Pinardin–Zhang (arXiv:2508.11496v1) read at `partial` depth from the
literature cache (key `arXiv:2508.11496`, SHA-256 `c0279ed4…b976`): §6 opening, Lemma 6.3
(orbit list), §6.2 through (6.6).

Author decisions taken as fixed:

1. The paper becomes fully self-contained. No statement, definition or proof step depends on
   `clebsch-rigidity` (RuddRigidity2026), `clebsch-factorization` (RuddFactorization2026),
   `clebsch-passages` (RuddPassages2026) or `q13-passant-code` (RuddPassant2026). Companions appear
   only as context in the coda.
2. The main theorem is stated at its true strength.
3. Order at the end: Conclusion, unnumbered series coda, Appendix A (verification), AI assistance
   disclosure, bibliography.

Out of scope here because a concurrent pass owns them: six-node status consistency across
manuscript, README and guide; the five small proof gaps; the Gillespie citation pin; make-target and
terminal-line consistency; process narration. This plan refers to statements by label only and
says where the restructure interacts with those fixes.

---

## 0. Summary

The referee is right on every major point, and the central one is stronger than the referee
claimed. The invariant pencil Π is spanned by the Segre cubic s and the conference triangle cubic
c, the chordal cubics are exactly √5·s ± 3c, and there is a one-line reason: with P_r = (I + S/r)/2
the golden idempotent of the order-six conference matrix S (r² = 5), Cauchy–Binet gives

    Σ_{|T|=3} det(P_r)_T · x_T = (5s + 3r·c)/300,

so each chordal cubic is the determinant of the frame operator Σ x_ω v_ω v_ωᵀ of the six
equiangular lines (icosahedron axes) in a golden eigenspace W_r. The conference cubic is the
determinant of the cross frame Σ x_ω v_ω ⊗ v'_ω on W_r ⊗ W_{−r}, and the Segre cubic is the sum of
the two chordal determinants. These identities hold over any field of characteristic not 2, 3 or 5;
√5 is needed only to make the chordal members rational. The "residual C₂-torsor" is the torsor of
square roots of 5 (equivalently, the sign of the Segre component), and Galois conjugation acts on
the chordal pair as the outer involution does.

Recommended package: rebuild the paper around four theorems (pencil, golden frame determinants,
chordal/conference forms at true strength, what each cubic determines), keep the six-point
identity and the lattice theorem as two short sections tied to the same golden operator, delete
the groupoid apparatus and all companion-dependent statements from the body, and move companion
placement to the coda. Section 4 gives the outline and abstract.

---

## 1. Diagnosis

### 1.1 Checks run for this plan

All scripts are in `notes/C1418/checks/`. They are planning evidence only, not paper evidence.
Replay from that directory with `uv run --no-project --with sympy python -I <script> [primes]`.
The model is G = PSL(2,5) acting on P¹(F₅) = {0,…,4,∞} with the Paley Seidel matrix, coordinates
x₀,…,x₄ on the augmentation and x₅ = −Σx_i.

| Script        | SHA-256 prefix   | What it checks                                                                          | Outcome                                                                             |
|---------------|------------------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| `checkA.py`   | 31d9ac6e6599fb8e | S² = 5I; σ is G-invariant, an outer τ negates σ; dim Π = 2 over ℚ; τs = s, τc = −c      | all true; ⟨s, c⟩ = Π over ℚ                                                         |
| `checkA.py`   | (same)           | cross frame det(V_T)·det(V'_T) / σ_T, orthonormal bases of W_{±√5}                      | constant −1 for all 20 triples                                                      |
| `checkA.py`   | (same)           | s singular at the ten Segre points, c not; c singular at frame points, s not            | as stated; s(p_ω) = −120, c(Segre point) = −8                                       |
| `checkB.py`   | 1af7bfebec63d6cc | Σ_T det(P_r)_T x_T = λ(r s + 3c) over ℚ(√5), r = ±√5                                    | exact, λ = r/300; det(P_r)_T = 1/20 + σ_T r/100                                     |
| `checkC.py`   | 53bf44bfc44987df | every F_p-point where ∇s ∧ ∇c = 0, sorted by pencil member, p ∈ {7,11,13,17,19,29,31}   | see table below                                                                     |
| `checkD.py`   | abf77af4d1e2ed3a | annihilator L^⊥ of the cross-frame image in W* ⊗ W'* has no nonzero rank-one tensor     | true over ℚ(√5) (Gröbner basis has pure powers of all four variables)               |
| `checkE.py`   | e4e20e8d827d1747 | char 11, Hankel model: G ⊂ PSL₂(11), stabilizer in PSL₂(11) of the second chordal cubic | order 60 (= G); pencil members with 12, 12, 10, 6 singular F₁₁-points               |
| `checkF.py`   | 501ee65193d2faa1 | Pinardin–Zhang (6.3)–(6.4) in their coordinates                                         | s = −3(f₁+f₂), c = f₁ − f₂, their chordal members satisfy (b/a)² = 9/5 in a·s + b·c |
| `klein.py`    | 505ac9639019e4c1 | singular F₁₁-points of Klein's cubic Σ z_i² z_{i+1}                                     | exactly one                                                                         |
| `identity.py` | 9d2eb0d1aa6538dd | Σ_pairs m(xy)² = 16a + n(n−1)(n−2)(6−n)/6 on random two-graphs, n = 5..10               | holds                                                                               |

Singular F_p-points of members of the pencil (`checkC.py`; member written s + t·c):

| p  | √5 ∈ F_p | p mod 3 | s  | c | chordal members (count each) | other singular members       |
|----|----------|---------|----|---|------------------------------|------------------------------|
| 7  | no       | 1       | 10 | 6 | none rational                | t = 3, 4: five points each   |
| 11 | yes      | 2       | 10 | 6 | t = 2, 9: 12 each            | none                         |
| 13 | no       | 1       | 10 | 6 | none rational                | t = 2, 11: five points each  |
| 17 | no       | 2       | 10 | 6 | none rational                | none                         |
| 19 | yes      | 1       | 10 | 6 | t = 6, 13: 20 each           | t = 5, 14: five points each  |
| 29 | yes      | 2       | 10 | 6 | t = 5, 24: 30 each           | none                         |
| 31 | yes      | 1       | 10 | 6 | t = 15, 16: 32 each          | t = 14, 17: five points each |

The chordal t-values are exactly t = 3/r with r² = 5, i.e. members ∝ r·s + 3c, with p + 1 singular
F_p-points (a rational normal quartic). The extra five-point members satisfy t² = −1/3 at every
p ≡ 1 (mod 3) tested (solved by CRT from the four primes), so they are the members c ± √−3·s,
defined over ℚ(√−3). Their singular points are the two 5-point orbits Σ₅, Σ'₅ (fixed lines of the
A₄ subgroups on which A₄ acts through a cube-root-of-unity character; V₅|A₄ = ω ⊕ ω̄ ⊕ 3). These
are the orbits of Pinardin–Zhang Lemma 6.3. They are not in the manuscript or the referee report.

### 1.2 The pencil is never identified (referee M1)

True, and the referee's formula is correct. Verified: Π = ⟨s⟩ ⊕ ⟨c⟩ is the τ-eigendecomposition
over ℚ (`checkA`); chordal members are r·s ± 3c over ℚ(√5) exactly (`checkB`), and as F_p
singular-point counts at p = 11, 19, 29, 31 (`checkC`); the Pinardin–Zhang chordal members are the
same pair after matching bases (`checkF`). Their coordinates are this paper's augmentation
coordinates (their quadric Σ_{i≤j} x_i x_j is Q₀ with Gram I + J), so the match needs no change of
model: their f₁ − f₂ is the triangle cubic and −3(f₁ + f₂) is the Segre cubic. The source states
existence of two chordal members over ℂ; "exactly two" and the √5·s ± 3c form are not stated there.

What the referee did not see: the Cauchy–Binet frame-determinant identity in §0 gives a
characteristic-free proof of the chordal identification and explains every constant. The paper's
"8" is 2r with r = 4 = √5 in F₁₁; the normalization α² = 8² is α² = 20. The F₁₁ statement
h = 2s + 7c_B is the case r = 4 of h ∝ r·s + 3c.

Answer to the referee's Klein question: no. Klein's cubic reduced mod 11 has exactly one singular
F₁₁-point (`klein.py`), while a chordal cubic over F₁₁ has twelve. Not for the paper; recorded so
the question is closed.

### 1.3 Main theorem formally thin (referee M2)

True. Morphisms in `def:three-groupoids` are pairs (τ, ±P_τ) because six frame points rigidify the
projectivity; there are four normalized chordal forms {±h, ±τh}, all defined over the base field;
N × {±1} (order 240) acts transitively with stabilizer G. Hence 𝒞_ch(K) ≃ 𝒞^L_conf(K) ≃
𝒢_met(K) ≃ BA₅ and 𝒞_conf(K) ≃ BS₅ for every K, and K plays no role. The real content is the
bijection {±h, ±τh} → {±c} × {L, τL} together with the matrix of τ on Π. In s, c coordinates the
four normalized chordal forms are ε₁(5/3)s + ε₂ r c (ε₁, ε₂ = ±1, fixed r); the conference
companion (τ − 1)h/(2r) = −ε₂c forgets ε₁; the residual involution h ↦ −τh flips ε₁ only. So the
"residual C₂-torsor" is the sign of the Segre component, or, with the Segre component fixed, the
choice of a square root of 5.

Part (iii) of `thm:intrinsic-companion-classification` is a statement about other papers and is
not a mathematical assertion in the paper's own terms. `thm:global-negation-frobenius`'s
"Cartesian square of torsors" has singletons in its bottom row; its content is the equivariant
bijection {[B], [−B]} → {ω, ω²}.

### 1.4 "Recover" overstated (referee M3)

True as written: with G and its action on A₀ retained, Ω₀ = Syl₅(G) and the frame points (the
unique D₁₀-fixed points, since χ₅|D₁₀ contains the trivial character once) are determined by
representation theory alone, so nothing is recovered from the chordal cubic. A recovery statement
needs less input. Two are now in reach and checked:

1. The unmarked conference cubic X_c = V(c) determines everything. Its singular set is the six
   frame points (node exactness from the concurrent fix); a projective automorphism permutes them,
   and six points in general position in ℙ⁴ form a frame, so Aut(X_c) ⊂ Sym(Ω) acting by
   permutation matrices; a permutation preserves V(c) iff it maps the two-graph [S] to [±S], i.e.
   lies in N. So Aut(X_c) = N ≅ S₅, G = [N, N], and X_c determines Ω, G, Π, the Segre member and
   the unordered chordal pair.
2. The chordal cubic alone does not: Aut(X_h) = PGL₂ (it preserves its singular quartic, which
   spans ℙ⁴). With an icosahedral subgroup Γ ⊂ Aut(X_h) given, everything follows. The unordered
   pair of chordal cubics should determine G as their common stabilizer (char 0: a closed subgroup
   of PGL₂ containing A₅ is A₅ or PGL₂, and PGL₂ is excluded because the PGL₂-invariant cubics on
   binary quartics form one line, the catalecticant). Char 11 evidence: inside the unique PSL₂(11)
   containing G, the stabilizer of the second chordal cubic has order 60 (`checkE`).

### 1.5 Not self-contained (referee M4)

True. The undefined or imported items, by label:

| Location                                              | Dependence on companions                                                            | Disposition (Section 2)                             |
|-------------------------------------------------------|-------------------------------------------------------------------------------------|-----------------------------------------------------|
| intro paragraph after the main theorems               | H₃ matching, W, μ₃, W₅, H_M, "bridge datum"                                         | delete from body; one coda paragraph                |
| `prop:paper-ii-placement` and its proof               | companion quotient, reduced-pivot basis, T, U, coefficient vector                   | coda remark + appendix replay, or drop              |
| `prop:nodes-mod-eleven`                               | Hessian evaluation imported from `clebsch-rigidity`                                 | replaced by in-paper proof (R5)                     |
| `prop:special-orbit`, last sentence                   | "the original six-set X_M"                                                          | delete                                              |
| `prop:outer-pencil-action`                            | h defined as the companion generator; coefficient 9 read from companion coordinates | replaced by Theorem A(a) (R3)                       |
| `lem:two-chordal-lines`                               | existence of one chordal line taken from `prop:paper-ii-placement`                  | existence from Theorem B (R4)                       |
| `thm:intrinsic-companion-classification`(iii)         | "returns all retained source data of the three companion papers"                    | delete                                              |
| paragraph after `lem:six-point-alignment-recognition` | theorem "Aligned-design faithfulness" of `clebsch-passages`                         | coda, or replace by the general-n identity          |
| `sec:source-return`, `cor:source-by-source-return`    | entire section                                                                      | delete; one coda sentence                           |
| `sec:residual-markings`                               | C₃-marking of `q13-passant-code`                                                    | coda; `lem:frobenius-orbit-commutant` moves with it |
| `thm:normalization-residue-intro`, first sentence     | "recovered six-set … distinguishes"                                                 | delete (R7)                                         |
| Appendix A                                            | checker imports companion module                                                    | relabel as coda evidence (Section 4.4)              |

The conference cubic c_B, one of the two title objects, is never written down. Fixed by R1.

### 1.6 Six-node status (referee M5)

Owned by the concurrent pass. Interaction with this plan: Theorem B gives a characteristic-uniform
route to "exactly six ordinary nodes". The rank-one points of the cross-frame image L ⊂ W ⊗ W' are
exactly the six frame points (every three v_ω are independent because det(P_r)_T ≠ 0), and
∇(det∘M)(x) = 0 forces adj M(x) ∈ L^⊥. Since L^⊥ contains no rank-one tensor (`checkD`, over
ℚ(√5); a structural proof is still needed), a singular point has rank M(x) ≤ 1. If the structural
step is found, it supersedes the Gröbner certificate; if not, the concurrent fix's status stands.
Either way the statement must be stated once, in the body, with the same status in all three
documents.

### 1.7 Lattice theorem context (referee M7)

Correct but unsituated. The polynomial φ² − φ − (n−2)/4 is the minimal polynomial of
(1 + √(n−1))/2, and n ≡ 2 (mod 4) gives n − 1 ≡ 1 (mod 4), so Z[φ_B] is the order
Z[(1+√(n−1))/2] (the maximal order when n − 1 is squarefree) and D_n^∨ is the least module over it
containing Zⁿ. The mod-8 dichotomy is exactly "2 inert (n − 1 ≡ 5 mod 8) or split (n − 1 ≡ 1
mod 8)". At n = 6, φ_B is the golden operator and the referee's quasilattice remark applies: the
P-, F- and I-type icosahedral hyperlattices and their τ-scaling behaviour are classical
(Elser; Rokhsar–Wright–Mermin; Levitov–Rhyner; Moody–Patera; Conway–Sloane on icosians; Baake–Grimm,
*Aperiodic Order* vol. 1). Not read here: every one of these is `abstract/metadata only` at best
(from memory, via the referee). A priority audit is required before any "to our knowledge"
sentence (U7). New observation for this plan: at n = 6 the two eigenspaces of φ_B are exactly the
spaces W_{±r} carrying the chordal frame determinants, so the lattice section and the cubic
sections share one operator.

---

## 2. Repairs

Each repair lists new statements (draft LaTeX), proof route, deletions, and the referee comment it
closes. Labels are new semantic identifiers.

### R1. Definitions inside the paper (closes M4, minor 6, minor 17)

```latex
\begin{definition}[Icosahedral six-point data]\label{def:icosahedral-data}
Let $K$ be a field with $\operatorname{char}K\notin\{2,3,5\}$. Let $\Omega$ be a six-element
set, $G\le\operatorname{Sym}(\Omega)$ a transitive subgroup isomorphic to $A_5$, and
$N=N_{\operatorname{Sym}(\Omega)}(G)$, so that $N\cong S_5$ and $[N:G]=2$. Put
\[
 A=\Bigl\{x\in K^{\Omega}:\textstyle\sum_\omega x_\omega=0\Bigr\},\qquad
 Q(x)=\sum_\omega x_\omega^2,\qquad
 \Pi=\Sym^3(A^*)^G,
\]
where $x_\omega$ also denotes the restriction of the coordinate function to $A$. The
\emph{Segre cubic} is $s=\sum_\omega x_\omega^3\in\Pi$, and the \emph{frame points} are
$p_\omega=[\mathbf 1-6e_\omega]\in\PP(A)$.
\end{definition}

\begin{definition}[Conference two-graphs and triangle cubics]\label{def:triangle-cubic}
A \emph{Seidel matrix} on $\Omega$ is a symmetric matrix $S$ with zero diagonal and off-diagonal
entries $\pm1$; it is a \emph{conference matrix} if $S^2=5I$. Its \emph{triple sign}
$\sigma_S(\{x,y,z\})=S_{xy}S_{yz}S_{zx}$ depends only on the switching class
$[S]=\{DSD: D=\operatorname{diag}(\pm1)\}$, the \emph{two-graph} of $S$. The \emph{triangle cubic}
of $S$ is
\[
 c_S=\sum_{\{x,y,z\}\subset\Omega}\sigma_S(\{x,y,z\})\,x_xx_yx_z\Big|_A .
\]
\end{definition}
```

`lem:conference-pair` is restated for (Ω, G): exactly two conference two-graphs on Ω are
G-invariant, namely [S] and [−S], and N ∖ G exchanges them; hence c_{−S} = −c_S and τc_S = −c_S
for τ ∈ N ∖ G. Proof: the referee's count (S₆ acts transitively on the twelve labelled conference
two-graphs with stabilizer a transitive A₅; there are six such subgroups; each fixes 12/6 = 2
classes, and S ↦ −S commutes with S₆). Coordinate with the concurrent gap fix if it already
rewrote this proof. Name the frame points once as the unique D₁₀-fixed points (χ₅|D₁₀ ∋ 1 once).
Notation: use S for the order-six conference matrix throughout (the lattice section keeps B for
general n, or switches to S; pick one, see R9).

### R2. Hankel lemma at natural generality (closes referee 3.2 note; supports R4)

Restate `lem:hankel-singular-locus` over any field with char ∉ {2, 3}: the saturated Jacobian ideal
of the catalecticant H = det(z_{i+j}) equals the ideal of the rational normal quartic. The printed
proof already works (the 3 in A + 3B is the only constant). Keep the proof verbatim otherwise.

### R3. The pencil theorem (closes M1; replaces `prop:outer-pencil-action`)

```latex
\begin{theorem}[The icosahedral cubic pencil]\label{thm:pencil}
In the setting of Definitions~\ref{def:icosahedral-data} and~\ref{def:triangle-cubic}, let $S$ be a
$G$-invariant conference matrix on $\Omega$.
\begin{enumerate}[label=\textup{(\alph*)}]
\item $\Pi=Ks\oplus Kc_S$, and every $\tau\in N\setminus G$ acts on $\Pi$ by $s\mapsto s$,
  $c_S\mapsto-c_S$.
\item A nonzero $f=as+bc_S\in\Pi_{\overline K}$ defines a cubic singular along a curve if and only
  if $5b^2=9a^2$, that is, $[f]=[rs+3c_S]$ with $r^2=5$. Each such cubic is singular exactly along
  a rational normal quartic curve, and the two such members are exchanged by $N\setminus G$.
\item $V(s)$ has exactly ten singular points, the ordinary nodes
  $[\mathbf 1_I-\mathbf 1_{\Omega\setminus I}]$ with $|I|=3$; $V(c_S)$ has exactly six singular
  points, the ordinary nodes $p_\omega$.
\end{enumerate}
\end{theorem}
```

Proof route. (a) dim Π = 2 by the character computation already in the paper (valid for
char ∤ 60, Brauer characters equal ordinary characters); s is S₆-invariant, c_S is G-invariant and
τ-anti-invariant by R1; they are independent (c_S vanishes nowhere on the Segre points: c_S(Segre
point) = ±8 while s vanishes to second order there). (b) "if" is Theorem B; "only if" is the
existing at-most-two argument of `lem:two-chordal-lines` (two faithful projective 2-dimensional
representations of A₅, Sym⁴ of either is V₅, Schur), now with existence supplied by Theorem B.
(c) Segre: classical, five-line proof on the hyperplane (∇s ∝ 1 iff all x_ω² equal). Conference:
from the concurrent node fix, or via Theorem B(3).

What is deleted: `prop:outer-pencil-action` (its three coefficients and the basis (c_B, h)), the
coefficient normalization [x₀²x₁]c_B = 1 (c_S is now normalized by definition), the scheme-theoretic
"two reduced points" claim of `lem:two-chordal-lines` (not used anywhere; if kept, use the
referee's Reynolds-averaging tangent argument and address separability of the orbit map). The
monomial order 𝓜 and all F₁₁ matrices leave the body.

### R4. Golden frame determinants: the mechanism (closes M1 "explain the 8"; new)

```latex
\begin{theorem}[Golden frame determinants]\label{thm:frame-determinants}
Let $S$ be a $G$-invariant conference matrix on $\Omega$ and $r\in\overline K$ with $r^2=5$. Put
$P_r=\tfrac12(I+r^{-1}S)$, $W_r=P_r\overline K^{\Omega}$ and $v_\omega=P_re_\omega$.
\begin{enumerate}[label=\textup{(\arabic*)}]
\item $P_r$ is a symmetric idempotent of rank three, $\overline K^{\Omega}=W_r\perp W_{-r}$, and
  every three of the vectors $v_\omega$ are linearly independent.
\item The map $x\mapsto X_r(x)=\sum_\omega x_\omega\,v_\omega\otimes v_\omega$ is a
  $G$-equivariant isomorphism from $A_{\overline K}$ onto the traceless symmetric tensors
  $\Sym^2_0W_r$, and in an orthonormal basis of $W_r$
  \[
   \det X_r(x)=\sum_{T\in\binom\Omega3}\det(P_r)_T\,x_T=\frac{5s+3r\,c_S}{300}.
  \]
\item The cubic $V(5s+3rc_S)$ is the secant variety of the rational normal quartic
  $R_r=\{[w\otimes w]: w\in W_r,\ w\cdot w=0\}$ and is singular exactly along $R_r$.
\item In orthonormal bases of $W_r$ and $W_{-r}$, $\det\bigl(\sum_\omega x_\omega\,v_\omega\otimes
  P_{-r}e_\omega\bigr)$ is a nonzero multiple of $c_S$, and with $h_r=5s+3r\,c_S$,
  \[
   s=\tfrac1{10}\,(h_r+h_{-r}),\qquad c_S=\tfrac1{6r}\,(h_r-h_{-r}).
  \]
\end{enumerate}
\end{theorem}
```

Proof route. (1) S² = 5I gives P_r² = P_r and tr P_r = 3. (2) Cauchy–Binet: det(V diag(x) Vᵀ)
= Σ_T x_T det(V_T)², and det(V_T)² = det(P_r)_T in an orthonormal basis. The 3 × 3 Gram
determinant is 1/20 + σ_T r/100 (since |(P_r)_{xy}| = 1/(2r) off the diagonal), and on A,
e₃(x) = s/3. Equivariance: G preserves [S], so each g acts by a signed permutation D_gP_g
commuting with S; signs cancel in v ⊗ v. Trace: tr(v_ω ⊗ v_ω) = (P_r)_{ωω} = 1/2, so A maps to
traceless tensors; injective because A is irreducible. (3) On traceless symmetric 3 × 3 matrices the
gradient of det is the adjugate modulo the identity; rank 2 gives a rank-one adjugate, not a
multiple of I; rank one gives adjugate 0. Singular points are the traceless rank-one tensors w ⊗ w
with w·w = 0. Scheme structure: over K̄ choose an isotropic basis so that Sym²₀W_r ≅ Sym⁴U and det
becomes a multiple of the catalecticant; then R2 applies. (4) Cauchy–Binet again;
det(P_r)_T·det(P_{−r})_T = 1/500 for every T, so |det V_T · det V'_T| is constant and its sign is
−σ_T (`checkA`; a two-line sign argument is needed in the text). The last display is arithmetic.

Remarks to include: over ℚ(√5) the conic w·w = 0 on W_r has no real point in either real
embedding (P_r is positive semidefinite there), so R_r has no rational point: it is a twisted form
of the rational normal quartic, split over every finite field. The "8" of the old
`prop:outer-pencil-action` is 2r with r = 4 in F₁₁.

Literature: Cauchy–Binet for frame operators and the conference-matrix description of six
equiangular lines in ℝ³ (Lemmens–Seidel; van Lint–Seidel) are classical. Whether the identification
"G-invariant chordal cubic = determinant of the icosahedral frame operator" appears in print is
unknown. Needs a priority audit (U2).

### R5. Main theorem at true strength (closes M2; replaces `thm:intrinsic-companion-classification`)

```latex
\begin{theorem}[Chordal forms and conference forms]\label{thm:chordal-conference}
In the setting of Theorem~\ref{thm:pencil}, fix $\tau\in N\setminus G$ and write $f=f^++f^-$ with
$f^+\in Ks$ and $f^-\in Kc_S$ for the $\tau$-eigencomponents of $f\in\Pi$.
\begin{enumerate}[label=\textup{(\alph*)}]
\item The chordal forms in $\Pi_{\overline K}$ with Segre component $5s$ are exactly
  $h_r=5s+3r\,c_S$ for the two square roots $r$ of $5$. The map $r\mapsto[h_r]$ is a bijection from
  the square roots of $5$ onto the two chordal members of the pencil, and $\tau$ acts on it by
  $r\mapsto-r$.
\item On each chordal line $L$, $f\mapsto f^-=\tfrac12(f-\tau f)$ is a linear isomorphism
  $L\to Kc_S$. A nonzero $c\in Kc_S$ is the conference component of exactly two chordal forms, $f$
  and $-\tau f$, which lie on different chordal lines; they differ exactly in the sign of the Segre
  component.
\item If $5\notin K^{\times2}$, no member of $\PP(\Pi)(K)$ is chordal. The chordal members are
  defined over $K(\sqrt5)$, and the nontrivial element of $\Gal(K(\sqrt5)/K)$ acts on chordal forms
  as $\tau$. The Segre and conference components of a chordal form are, up to the scalar $\lambda$
  in $f=\lambda h_r$, $K$-rational.
\item The group $N\times\{\pm1\}$, acting on $\Pi$ by permutation and global sign, acts
  transitively on the four normalized chordal forms $\{\pm h_r,\pm h_{-r}\}$ with stabilizer
  $G\times1$, and $(\tau,-1)$ acts as the residual involution $f\mapsto-\tau f$ of~(b).
\end{enumerate}
\end{theorem}
```

Proof route. (a) is R3(b) with Theorem B(2). (b) linear algebra in the basis (s, c_S):
f = λ(5s + 3rc_S), −τf = λ(−5s + 3rc_S). (c) Galois sends r to −r and fixes s, c_S. (d) N permutes
coordinates and fixes s, so it preserves h_r iff it fixes c_S, i.e. lies in G; global sign negates.

A following remark replaces `sec:groupoids` entirely: "In categorical language, the action
groupoid of N × {±1} on the normalized chordal forms is equivalent to BA₅, and on {±c_S} to BS₅;
forgetting the chordal line is the quotient by the involution f ↦ −τf. Nothing depends on the base
field." It also records the dictionary to the previous version: over F₁₁ with r = 4, the old
normalization (q − 1)h = 8c_B is (τ − 1)h = −2f⁻ with f⁻ = −r c and the sign conventions of the old
basis. Keep the four-row fibre table only if it still reads cleanly with the new notation; the
Klein-four action is part (d).

Deleted: `def:metric-chordal-shadow`, `def:three-groupoids`, `prop:strict-rigidity`, the
"dependency lattice" subsection, the uq-action paragraph, `cor:selected-line-bridge` (absorbed in
(b)), `cor:stabilizer-stratified-base-change` (absorbed: all statements are over K), the words
"neutral", "actual", "literal", "retained", "carrier", "shadow", "package", "bridge".

### R6. "Recover": what each cubic determines (closes M3)

```latex
\begin{theorem}[What the cubics determine]\label{thm:cubics-determine}
Work over $\overline K$.
\begin{enumerate}[label=\textup{(\alph*)}]
\item The group of projective automorphisms of $X_c=V(c_S)\subset\PP(A)$ is $N$, acting by
  permutations of $\Omega$. Consequently $X_c$ alone determines $\Omega$ as its singular set, $G$
  as $[\Aut X_c,\Aut X_c]$, the pencil $\Pi$, the Segre cubic as the member of $\PP(\Pi)$ other than
  $[c_S]$ that is fixed by $\Aut X_c$, and the unordered pair of chordal cubics.
\item The projective automorphism group of a chordal cubic $X_h$ is $\PGL_2$, acting through its
  singular quartic $R$. A chordal cubic does not determine $G$; for every icosahedral subgroup
  $\Gamma\le\Aut X_h$, the frame points are the unique fixed points of the subgroups $D_{10}$ of
  $\Gamma$, and each lies off $X_h$, at the weight-zero point of the corresponding Sylow
  $5$-subgroup relative to its two fixed points on $R$.
\item The fixed-point scheme $Z_5=\coprod_{P\in\mathrm{Syl}_5(G)}R^P$ is finite étale of degree
  $12$, the stabilizer map $Z_5\to\Omega$ is the quotient $G/C_5\to G/D_{10}$, and $Z_5$ is split
  over $K$ iff $\mu_5\subset K$. Over $\F_q$ one has $R(\F_q)=Z_5(\F_q)$ iff $q=11$.
\end{enumerate}
\end{theorem}
```

Proof route. (a) as in §1.4 item 1. (b) Aut(X_h) preserves R, which spans ℙ⁴, so it lies in
Aut(R) = PGL₂; the converse is that PGL₂ preserves the secant variety. Weight-zero point: in
Sym⁴U with the fixed points of P at 0 and ∞, the C₅-eigenlines are the monomials z^{4−i}w^i with
distinct weights; the D₁₀-fixed one is z²w², and H(0,0,1,0,0) = −1 ≠ 0. (c) the referee's short
argument (an element of order 5 in PGL₂ has two fixed points; two Sylow 5-subgroups generate G,
which has no fixed point on ℙ¹), plus: R(F_q) has q + 1 points and Z₅(F_q) has 12 points if
q ≡ 1 (mod 5) and none otherwise; equality forces q = 11. This replaces `prop:special-orbit` and
says precisely what is special about 11 (referee 2(c)).

The common-stabilizer statement for the chordal pair is U4; include it only with a proof.

Abstract and title wording: replace "recover the same marked six-axis carrier" by the exact
statements above (abstract draft in §4.3).

### R7. Lattice section (closes M7, minor 30–37)

1. Delete the first sentence of `thm:normalization-residue-intro` ("canonically distinguishes …");
   split the remainder: the general-n statement stays as `thm:conference-saturation`; the n = 6
   module statements are cited by label in the introduction instead of restated.
2. Restate `thm:conference-saturation` with the ring: "D_n^∨ is the least Z[φ_B]-submodule of ℚⁿ
   containing Zⁿ; Z[φ_B] ≅ Z[(1+√(n−1))/2]; D_n^∨/2D_n^∨ is a module over
   Z[(1+√(n−1))/2]/2, which is F₄ if 2 is inert in ℚ(√(n−1)) and F₂ × F₂ if 2 splits." Drop
   "normalized" from the hypothesis (switching-independent) and note that "symmetric" is automatic
   up to equivalence for n ≡ 2 (mod 4) (Delsarte–Goethals–Seidel); keep "symmetric" in the
   statement and add the remark.
3. Rank: the author decides between Theorem and Proposition. Recommendation: Proposition, since the
   proof is five lines (referee M7 asks for the decision).
4. `prop:commutator-heart`: add the signed-lift sentence and fix "commutes with B" (concurrent
   gap pass may already do this; check before editing).
5. `thm:global-negation-frobenius`: replace the Cartesian square by the bijection
   {[S], [−S]} → {ω, ω²}, equivariant for N/G and Frobenius.
6. Connect to the cubic sections in one sentence: at n = 6 the eigenspaces of φ_S are W_{±r}.
7. Priority boundary sentence for n = 6 waits for the quasilattice audit (U7).

### R8. Companion material to the coda (closes M4; author decision (a), (c))

Coda (unnumbered, directly after the Conclusion) holds, as context only and with no claim used in
the body:

- the programme map figure and its caption (ordinals allowed only here);
- one paragraph: the matching-quotient cubic moment of `clebsch-factorization` lies on one chordal
  line of Π (replayed in Appendix A, which certifies only this coda remark);
- one paragraph: `clebsch-rigidity` and `clebsch-passages` start from conference data; the
  aligned-design faithfulness theorem of `clebsch-passages` (seven points sharp) as context for the
  six-point identity;
- one paragraph: the C₃ Frobenius marking of `q13-passant-code`, with
  `lem:frobenius-orbit-commutant` demoted to a sentence or remark there.

Companion bibliography entries get their Zenodo DOIs (the README already lists them: clebsch-rigidity
10.5281/zenodo.21652792, clebsch-factorization 10.5281/zenodo.21682217, clebsch-passages
10.5281/zenodo.21682515, q13-passant-code 10.5281/zenodo.21783970). Bibliography entries carry
titles, not ordinals. The verse: see open question Q4.

### R9. Notation and vocabulary (closes the referee's Section 4 list)

One role per symbol. Proposed assignments: S the order-six conference (Seidel) matrix; B only in
the general-n lattice section (or S there too); s Segre cubic; c_S triangle cubic; h_r chordal form;
H catalecticant; R_r singular quartic; W_r golden eigenspace; P_r golden idempotent; φ_S golden
operator; L the lattice Zⁿ only; M the module D₆^∨/2D₆^∨ only; Ω, A, Q without subscript zero;
labels 0..5 everywhere with one-line or cycle notation declared once. Drop every private adjective
listed in the referee report. MSC: 14J30, 14J70, 14L30, 05B20, 05E30, 20C20, 11H06.

---

## 3. Upgrades beyond repair

| ID  | Upgrade                                                                                                                         | Value  | Risk   | Cost   | Priority audit needed                                                                                             |
|-----|---------------------------------------------------------------------------------------------------------------------------------|--------|--------|--------|-------------------------------------------------------------------------------------------------------------------|
| U1  | Uniform statement: Theorems A–C over any field of characteristic not 2, 3, 5 (√5 only for rationality of chordal members)       | high   | low    | low    | no (scope statement); Pinardin–Zhang over ℂ is cited                                                              |
| U2  | Golden frame determinants (R4): chordal = det on Sym²₀W_r; conference = cross-frame det; Segre = sum                            | high   | low    | low    | yes: "invariant chordal cubic as icosahedral frame determinant"; equiangular-lines and Cauchy–Binet are classical |
| U3  | Full singular-member census: s, c, the two chordal members, and the two five-nodal members c ± √−3·s on Σ₅, Σ'₅                 | medium | medium | medium | yes: Pinardin–Zhang, Cheltsov–Tschinkel–Zhang, Cheltsov–Shramov book                                              |
| U4  | Common stabilizer of the two chordal cubics is G; of the unordered pair is N                                                    | high   | medium | medium | yes, light                                                                                                        |
| U5  | Residual involution = sign of Segre component = square roots of 5; Galois acts as τ (R5(c))                                     | medium | low    | free   | no                                                                                                                |
| U6  | Why 11: R(F_q) = Z₅(F_q) iff q = 11; Z₅ split iff μ₅ ⊂ K (R6(c))                                                                | medium | low    | free   | no                                                                                                                |
| U7  | Lattice: Z[φ_S] as a quadratic order, 2-splitting, n = 6 as the golden operator; quasilattice context                           | medium | low    | low    | yes, required before any n = 6 priority sentence                                                                  |
| U8  | General-n aligned four-set identity Σ m² = 16a + n(n−1)(n−2)(6−n)/6                                                             | medium | low    | free   | yes: equivalent to tr S⁴ ≥ n(n−1)² (Iranmanesh–Askari Farsangi, α = 4); coherent-quadruple counts (Taylor)        |
| U9  | Icosahedral-invariant reading: Π = ⟨det X, κ(X)⟩ on traceless symmetric 3 × 3 matrices                                          | low    | low    | low    | attribution only (Klein; Meyer on icosahedral harmonic invariants)                                                |
| U10 | Open problems: Paley analogues for PSL₂(q) on q + 1 points; char 5; twisted forms; discriminant multiplicity at chordal members | low    | none   | low    | no                                                                                                                |
| U11 | Sharper title and abstract (§4.3)                                                                                               | high   | low    | free   | no                                                                                                                |

Notes per upgrade:

- **U1.** Every statement in Theorems A–C and R6(a)–(b) uses only |G| = 60 invertible, 2 and 3
  invertible for the Hankel lemma and for s, and S² = 5I. Characteristic 3 kills s on A
  (Σx³ = (Σx)³ = 0); characteristic 5 kills r; characteristic 2 breaks the symmetric-form steps.
  Uniform in p means: the theorems hold over Z[1/30, √5]-algebras that are fields; state it this
  way, not as a scheme over Z[1/30].
- **U2.** This is the conceptual centre the referee asked for, and it is stronger than the referee's
  suggested proof (exhibiting the Veronese curve): it exhibits the chordal cubic as a determinant,
  which gives the singular locus, the PGL₂ symmetry and the constants at once.
- **U3.** Evidence: `checkC` at p = 7, 13, 19, 31. Proof route in characteristic 0: a G-invariant
  cubic with isolated singularities has at most ten singular points (classical bound for cubic
  threefolds), and its singular set is a union of G-orbits of size ≤ 10 in ℙ(A). The orbit sizes
  available are 5 (two orbits, A₄ acting by ω or ω̄), 6 (frame points, D₁₀ trivial character) and
  10 (Segre points, S₃); the A₄ and D₁₀ and S₃ computations are character inner products. Each
  orbit imposes a linear condition with a unique solution in Π. Non-isolated singularities: G has
  no fixed point and no invariant proper subspace, so no member is a cone or reducible; a cubic
  threefold singular along a curve is classified (Cheltsov–Marquand–Tschinkel–Zhang), and with
  the A₅ constraint only the rational normal quartic survives. Positive characteristic needs the
  ten-point bound in characteristic p, which must be checked or the statement restricted.
  Consistency check, unverified: the discriminant of cubic threefolds has degree 80; if the pencil
  meets it transversally at the nodal members, 80 = 10 + 6 + 5 + 5 + 2m forces multiplicity m = 27
  at each chordal member. Record this as a mystery, not a claim.
- **U4.** Characteristic 0 proof in §1.4 item 2. Characteristic p ≥ 7: the stabilizer is finite or
  PGL₂; the finite overgroups of A₅ in PGL₂(F̄_p) are PSL₂(q) and PGL₂(q); for p = 11 exactly one
  PSL₂(11) contains G (count 22·60/1320 = 1 using N_{PGL₂(F̄)}(A₅) = A₅ and that PGL₂(11) fuses
  the two A₅ classes of PSL₂(11)), and it stabilizes the second chordal cubic only on G
  (`checkE`). Still to prove: that any A₅ in PSL₂(11^k) lies in a subfield PSL₂(11) (true by
  Dickson's classification, cite precisely). With U4, R6 becomes a genuine reconstruction theorem:
  the conference cubic alone, or the two chordal cubics together, determine the icosahedral
  configuration; one chordal cubic does not.
- **U5, U6.** Free consequences; they also answer referee 2(c) on what is special to F₁₁.
- **U7.** Search terms for the audit: "icosahedral quasicrystal hyperlattice τ-invariant D6",
  "P F I icosahedral module inflation τ³", "icosians D6 lattice golden", "conference matrix lattice
  quadratic order"; forward citations of Chapman (2001). Record read depth per
  `notes/literature-audit-conventions.md`.
- **U8.** Two-line proof (count the six pairs of triples inside each four-set; aligned four-sets
  contribute 6, the others −2). Consequences: n = 6 is the unique order where the correction term
  vanishes, which explains the boundary; for n ≥ 6 the number of aligned four-sets is at least
  n(n−1)(n−2)(n−6)/96, with equality iff S is a conference matrix. This is equivalent to the α = 4
  case of the cited power-sum bound, so present it as a combinatorial reformulation, not as new.
- **U9.** Optional remark; do not let it grow.
- **U10.** Open-problems paragraph in the Conclusion (style guide asks for a small number of
  concrete problems): (1) for the Paley two-graph on q + 1 points with PSL₂(q), does the triangle
  cubic have nodes exactly at the frame points, and what is the invariant cubic space? (2) the
  characteristic-5 degeneration; (3) the discriminant multiplicity 27 (U3 note).

---

## 4. Recommended package

### 4.1 Contents

Repairs R1–R9 in full. Upgrades U1, U2, U5, U6, U7 (ring and 2-splitting; the quasilattice
sentence only after audit), U8 (as a remark under the six-point lemma), U11. Upgrade U4 in
characteristic 0 with the char-11 statement as a remark if the Dickson step is cited cleanly.
Upgrade U3 as a remark with the census evidence and the characteristic-0 proof sketch, promoted to
part of Theorem A only if the ten-point bound and the CMTZ step are written out and checked.

Effect: the paper roughly halves in length, as the referee predicted; the body has no F₁₁
matrices, no groupoids and no companion vocabulary.

### 4.2 New section outline

1. **Introduction.** Object (icosahedral six-point data, the pencil). Theorems A, B, C, D stated on
   pages 1–2 (pencil; frame determinants; chordal and conference forms; what the cubics determine).
   Key-idea paragraph (golden idempotent and Cauchy–Binet). Scope and literature: Pinardin–Zhang
   for the pencil over ℂ; Cheltsov–Marquand–Tschinkel–Zhang for chordal cubics; Segre cubic;
   six-nodal cubic threefolds; Rauschning–Slodowy for the golden eigenspaces (shortened to a
   remark-sized paragraph, separating what they state from what is deduced); Goethals–Seidel and
   Bussemaker–Mathon–Seidel for the two-graph. Secondary results (six-point identity, lattice).
2. **Six points, two-graphs and the triangle cubic.** R1 definitions, `lem:conference-pair`,
   frame points, `lem:six-point-alignment-recognition` with the general-n remark (U8).
3. **The golden idempotent and frame determinants.** Theorem B with proof; the Hankel lemma (R2) as
   the scheme-theoretic step; twisted forms over ℚ(√5).
4. **The pencil.** Theorem A with proof; nodes of s and c_S; singular-member census remark (U3).
5. **Chordal and conference forms.** Theorem C; the categorical remark; Galois.
6. **What the cubics determine.** Theorem D; Z₅ and the role of 11; common stabilizer (U4).
7. **The golden operator on D_n^∨.** `prop:common-heart`, `thm:conference-saturation` (R7),
   n = 6: `prop:commutator-heart`, `prop:extension-line`, `thm:global-negation-frobenius` as a
   bijection.
8. **Conclusion and open problems.** Restate the bridge (one operator, three cubics, one lattice);
   three open problems (U10).

Unnumbered coda (programme context, R8). Appendix A: verification and trust boundary. AI assistance
disclosure (verbatim, untouched). Bibliography.

### 4.3 Title and abstract

Title options (author's choice; the concept DOI is unaffected by a title change):

1. *The Icosahedral Cubic Pencil: Segre, Conference and Chordal Cubics as Golden Frame Determinants*
2. *Chordal and Conference Cubics in the Icosahedral Pencil*
3. *Chordal and Conference Cubics: Golden Frame Determinants and the Lattice D₆^∨*

Draft abstract (trim before use; every statement cut from the old abstract must stay clear in the
body, and the README lede must follow it in substance):

> Let A₅ act transitively on a six-element set Ω, and let Π be the pencil of A₅-invariant cubic
> forms on the four-dimensional projective space of the augmentation module, over any field of
> characteristic other than 2, 3 and 5. We prove that Π is spanned by the Segre cubic
> s = Σ x_ω³ and the triangle cubic c of the invariant conference two-graph, that the outer
> automorphism fixes s and negates c, and that the members singular along a curve are exactly the
> two chordal cubics √5·s ± 3c. The mechanism is the golden idempotent (I + S/√5)/2 of the order-six
> conference matrix S: each chordal cubic is the determinant of the frame operator of the six
> icosahedral axes in one eigenspace, and c is the determinant of the cross frame between the two.
> Consequently a chordal form is determined by its conference component and a square root of 5,
> Galois conjugation acts on the chordal pair as the outer automorphism, and the conference cubic,
> whose six nodes are the points of Ω, determines the whole configuration. We also prove that a
> two-graph on six points has no four-set of constant triple sign exactly when its Seidel matrix
> satisfies S² = 5I, and that for a symmetric conference matrix of order n ≡ 2 (mod 4) the least
> (I + S)/2-stable lattice containing Zⁿ is D_n^∨, whose reduction modulo 2 is an F₄- or
> F₂ × F₂-module as 2 is inert or split in ℚ(√(n−1)); at n = 6, S ↦ −S acts on the binary heart
> by Frobenius.

Old-abstract items and where they survive: "conference cubic with six isolated nodes" (Theorem A),
"projectively isomorphic to neither" (one sentence after Theorem A; no longer in the abstract,
per referee minor 2), "mutually inverse reconstruction functors" (Theorem C(b), stated as a
bijection), "residual C₂-torsor distinct from the global-negation torsor" (Theorem C(b)–(c) and the
remark after `thm:global-negation-frobenius`), F₁₁ (Theorem D(c) and the coda).

### 4.4 Evidence-program changes

Coordinated changes (do together, then rerun the paper's `make check` and update both READMEs):

| Item                                                                                           | Change                                                                                                                                                                                                                                                                                                                                                                                                   |
|------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `evidence/paper_ii_chordal_axis.py` and `.json`                                                | Rename (ordinal in filename) to `companion_placement.py`; schema `paper-v-chordal-axis-v2` becomes e.g. `chordal-conference-placement-v3`; terminal `CHECK OK (NO_MATCH)` becomes `CHECK OK (PLACEMENT_REPLAYED)`; scope note: certifies the coda remark only, trusted execution of pinned companion code, not "independent". If the author drops the coda placement remark, remove the checker instead. |
| `generate_sparse_shadow_export.py`, `sparse_shadow_export.json`, `sparse_shadow_export.sha256` | Update `AXIS_PATH` and any schema strings; regenerate; the docstring says "Paper V" (ordinal; rename). No other paper's verification tree references this paper's axis file (checked with a bounded search of the four companion verification directories).                                                                                                                                              |
| `evidence/determinantal_presentation.py`                                                       | Becomes the replay of Theorem B(4) and the rank-one locus; rename to `cross_frame_determinant.py` with a new schema; status "replay of a proved statement".                                                                                                                                                                                                                                              |
| new `evidence/frame_determinants.py`                                                           | Exact check over ℚ(√5) (Fraction pairs, standard library): dim Π = 2, τ-action, Σ_T det(P_r)_T x_T = (5s + 3rc)/300, Segre relation, cross-frame sign −σ_T. Replay evidence for Theorems A(a) and B(2), not a premise.                                                                                                                                                                                   |
| new `evidence/pencil_census.py` (if U3 kept)                                                   | F_p singular-member census for a stated prime list; illustrative evidence for the U3 remark only, with the exact searched domain stated.                                                                                                                                                                                                                                                                 |
| new `evidence/chordal_pair_stabilizer.py` (if U4)                                              | Char 11: stabilizer of the second chordal cubic inside PSL₂(11).                                                                                                                                                                                                                                                                                                                                         |
| `evidence/conference_node_completeness.*`                                                      | Unchanged unless the structural L^⊥ argument (§1.6) is completed; status wording owned by the concurrent pass.                                                                                                                                                                                                                                                                                           |
| `evidence/icosahedral_stabilizer_tower.*`                                                      | Certifies nothing in the paper; remove from the released tree or from the guide (author decision; overlaps the concurrent process-narration pass).                                                                                                                                                                                                                                                       |
| `Makefile` `evidence` target                                                                   | New checker list and terminal lines; README and verification guide tables follow.                                                                                                                                                                                                                                                                                                                        |
| label renames                                                                                  | `prop:paper-ii-placement` leaves the body (coda remark `rem:companion-placement`); `thm:intrinsic-companion-classification` replaced by `thm:chordal-conference`; `thm:normalization-residue-intro` removed; `cor:stabilizer-stratified-base-change` removed. No external file references these labels (bounded search of the export generator found none).                                              |

Repository rule: computations should use native Ergodis first. The paper's existing evidence is
standard-library Python and the new checks are small exact polynomial identities over ℚ(√5) and
F_p; if Python is kept, record the reason in the card per `CLAUDE.md`. Each new checker follows
`notes/research-reproducibility-conventions.md` (script, certificate, replay command, hashes,
committed together).

Mirror: the paper is released (`~/src/math-papers/chordal-conference-reconstruction` presumably);
synchronization happens after the monorepo revision validates, per
`notes/export-and-mirror-conventions.md`. A cold referee read of the revised manuscript is required
before release (fresh Fable or Astra agent, journal-style report).

---

## 5. Risks and open questions for the author

Risks:

1. **Priority.** The frame-determinant identity (U2), the singular-member census (U3) and the
   n = 6 lattice statement (U7) may be in print. Pinardin–Zhang, the Cheltsov–Shramov icosahedral
   book and Cheltsov–Tschinkel–Zhang on singular cubic threefolds are the likely places for the
   pencil facts; the quasicrystal literature for the lattice. No novelty wording before the audit.
2. **Scope shift.** After revision the F₁₁ reconstruction is a corollary, not the headline. The
   title "Reconstruction and a Residual C₂-Torsor" no longer describes the main theorem.
3. **Positive characteristic gaps.** U3 needs the ten-singular-point bound in characteristic p;
   U4 needs Dickson's overgroup step cited exactly. Fallback: state both in characteristic 0 and
   give the finite-field evidence as remarks.
4. **Node exactness.** Theorem A(c) depends on the concurrent node fix or on a structural proof
   that L^⊥ has no rank-one tensor (§1.6). The checked fact is over ℚ(√5) only.
5. **Coordination with the concurrent pass.** Its edits land on labels this plan deletes
   (`prop:nodes-mod-eleven`, `rmk:node-count-complete`, `lem:two-chordal-lines`,
   `prop:paper-ii-placement`). Run the revision after that pass is committed and carry its repaired
   proofs into the new sections rather than redoing them.
6. **Series consistency.** Companion papers may describe this paper as reconstructing a "marked
   six-axis carrier". Their own descriptions are foreign-lane text; list any mismatches for the
   author, do not edit them.

Open questions:

- **Q1.** Title: one of the §4.3 options, or keep the current title?
- **Q2.** Keep the companion placement at all (coda remark plus appendix replay), or drop it and
  its checker?
- **Q3.** Rank of the lattice result: Theorem or Proposition?
- **Q4.** The coda verse: the referee calls it out of register for a journal. Keep, shorten or
  drop? (It is the author's text; no agent edits it without instruction.)
- **Q5.** Include U3 (five-nodal members c ± √−3·s) in Theorem A, as a remark, or not at all?
- **Q6.** Include U4 (common stabilizer of the chordal pair) in the paper, and in which
  characteristic range?
- **Q7.** Notation: S throughout (lattice section included), or S for n = 6 and B for general n?

Mystery ledger (planning-stage):

| Feature                                         | Status                                                                              |
|-------------------------------------------------|-------------------------------------------------------------------------------------|
| Constant 8 in the old main theorem              | settled: 8 = 2√5 in F₁₁                                                             |
| Why F₁₁                                         | settled: R(F_q) = Z₅(F_q) iff q = 11                                                |
| Two further singular members over ℚ(√−3)        | evidenced at four primes; proof route in U3; owner: revision task                   |
| Discriminant multiplicity 27 at chordal members | open; inferred only from 80 = 10 + 6 + 5 + 5 + 2m under a transversality assumption |
| No rank-one tensor in L^⊥ (structural reason)   | open; computational over ℚ(√5) only                                                 |
| Klein cubic mod 11 vs chordal cubic             | settled negative: one singular F₁₁-point                                            |
