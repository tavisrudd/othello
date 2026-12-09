# Referee report: "All-Depth Griffiths Classes and Selmer Growth in a Symmetric Fifth Power" (`sym5_griffiths_all_depth.tex`, with `README.md`)

## 1. Summary and contribution

The paper studies $E=176\mathrm{c}2$ and the forward $3$-isogeny tower rooted at the parameter $w=-729/11$. It claims three results.

- **Kummer independence at every depth.** Section 2 shows that the transport squareclasses $\Delta_v$, for paths $v$ of depth $n$, are $\F_2$-independent for every $n\ge1$. The proof uses finite-state certificates modulo $p^2$ at the ordinary primes $17$, $43$ and $107$. A consequence is that the splitting-field Galois groups are the full signed-permutation groups $C_2^{3^n}\rtimes H_n$, and that each $U_n=\Ind\varepsilon_n$ is absolutely irreducible.
- **A nonvanishing detector at $p=43$, $\ell=17$.** Section 3 shows that $43$ is the unique prime outside $\{2,3,5,11\}$ at which the root parameter is its own next parameter. Two programs (C and Rust) enumerate all lines of the Fano surface fixed by twisted Frobenius over $\F_{43^2}$. Applying the trace functional imported from the companion paper on Fano surfaces gives the value $4\not\equiv0 \pmod{17}$.
- **Consequences.** Combining these with Bloch–Kato local comparison, the paper claims that $\Q\oplus\bigoplus_{n\ge1}U_n$ embeds in $\Griff^3(E^5_{\Qbar})^{\Sym^5}_\Q$ and in $\varinjlim_L\Hf(L,V_{17})$. It also claims lower bounds on Selmer dimensions over explicit fields, and some squareclass-only results: joint independence across depths and for the reverse orientation.

The main new contribution is the removal of the restriction $3\mid n$ from the companion paper on the isogeny tower (GriffithsTower). This removal depends on two things: a new detector at a period-one return prime, and Kummer witnesses that cover every depth.

## 2. Significance and scope

An explicit, infinite, Galois-structured subrepresentation of a Griffiths group over $\Qbar$, each of whose layers is detected in a Bloch–Kato Selmer group, would be a respectable result. However, the scope is narrow:

- It concerns a single curve.
- It rests on heavy computation.
- All geometric content is imported through the stated inputs (H1)–(H3) from companion preprints by the same author, which have not been refereed.

As written, the result is conditional on those inputs. The abstract and conclusion do not say so with enough prominence. Several items advertised in the abstract do not bear on the Griffiths-group claims:

- the "Artin-twist amplification" is a standard lemma;
- the two-sided reverse-orientation rank is a statement about squareclasses only;
- the cross-check at $p=653$ is not used anywhere.

The paper would suit a specialised venue if the gaps below are closed.

## 3. Correctness

**Checks that pass.** I recomputed the following by hand and found them correct:

- $g_z(z)=3{,}632{,}640=2^9\cdot3\cdot5\cdot11\cdot43$ and $g_w(w)=2^9 3^{19}\cdot5\cdot43/11^5$.
- $w\equiv8 \pmod{43}$, and $g_8\equiv(U-5)(U-8)(U-18)$ modulo $43$.
- $8$ is a nonsquare modulo $43$.
- $a_{43}=10$, $a_{43^2}=14$ and $\#E(\F_{43^2})=1836$.
- The Frobenius eigenvalues on $T/17T$ are $9^{-2},\dots,9^3$. None is $-1$ and exactly one is $1$, so Lemma 3.2 is correct for $E$.
- The cofactor $e=324$.
- The scaling unit $(q-1)^2/10\equiv11$ and the functional value $140\equiv4$.
- All four Lefschetz fixed-line counts, including the identity count $3{,}300{,}507$ and the total $13{,}682{,}408$.
- The orders $|B_{n+1}|=12\cdot3^{4n}$ and $|H_n|=2\cdot3^{3n-2}$; I recomputed the latter as a quotient by an explicit kernel.
- The covering of every residue class of $n$ by the witness primes in Theorem 2.4.
- The triangular elimination in Theorem 2.6(2), and the total $551{,}880$.
- The index-$3$ intersection of kernels in Proposition 5.1.
- The large-image argument modulo $17$: $a_3=-1$ is correct, and the discriminant $-11$ is a nonsquare modulo $17$.
- The local vanishing $H^1(F,V)=0$ for residue characteristic $p\neq\ell$.

**Gaps.** The following are genuine gaps. Details are in the major comments.

- **(a) Sign character at $43$.** This is the decisive gap. Lemma 3.2 proves that Frobenius acts trivially on $H^1(\F_{43^2},T)\cong\Z/17$. Consequently, any class on which a local involution acts by $-1$ vanishes at an inert place. The proof of Theorem 1.1 needs the following: $Z_{v_0}$, which carries the sign character $\varepsilon_{v_0}$, has a local class that is the restriction of a nonzero class in $H^1(\Q_{43},T)$. This holds only if $\Delta_{v_0}$ is a square in $\Q_{43}^\times$ under the chosen embedding. It also requires the anti-invariant cycle $Z_{v_0}$ to have the same local class as the detected "half-trace" of $X_{t_n}$. Neither fact is stated or checked. Moreover, the interior products $a(t_j)b(t_j)$ are squares only up to constants supported on $\{2,3,5,11\}$. These constants are units at $43$ but need not be squares there. So the local squareclass of $\Delta_{v_0}$ may depend on the parity of $n$, and the detector could fail for half of all depths.
- **(b) Lemma 2.3(2).** The stated reason is false: Frobenius need not act as a scalar on a cyclic $3^n$-kernel. The conclusion, that every path ending at $t_n\equiv5$ is $\F_p$-rational, is load-bearing. Without it the certificate may miss Frobenius-orbits of non-rational paths ending at $5$, and such orbits would change the "status one" count.
- **(c) Parity determination modulo $p^2$.** Reducing modulo $p^2$ determines $v_p(t_n-5)$ only when that valuation is at most $1$. The certificate must also assert $t_n\not\equiv5 \pmod{p^2}$ and $p$-integrality of $t_n$ (no reduction to a cusp). Neither is stated.
- **(d) The trivial summand $\Q$.** The paper needs $B\neq0$ in $\Griff$, needs $B$ to be fixed by $G_\Q$, and needs $\AJ_{17}(B)\neq0$. None of these is established or cited precisely at $\ell=17$. Since $X_w$ depends on a marking $\sqrt w\in\Q(\sqrt{-11})$, rationality of $B$ over $\Q$ is not evident.
- **(e) The reverse tower.** Theorem 5.2 uses squareclass formulas for reverse paths. Input (H2) is stated only for forward paths starting at $w$.

The remaining arguments are sound in outline: Corollary 2.5 (via Clifford theory), Theorem 4.1, Theorem 4.2, the passage from integral to rational classes (torsion-freeness from $-I$ in the image), and directness of the sum (pairwise non-isomorphic simple modules).

## 4. Exposition and organization

The organization is logical. The prose, however, is very dense:

- The abstract runs to a paragraph of technical detail.
- Notation collides repeatedly:
  - $L$ denotes fields, lines, and the invariant space;
  - $U$ denotes $U_n$, $U_h$ and $U_{45}$;
  - $w$ denotes the parameter and a place;
  - $k$ denotes the residue field and also appears in $k_s$.
- The terms "half-trace", "normalized" and "scaled" are used before they are defined.
- Standard facts are labelled as theorems, which inflates the list of contributions.
- The paper's verification table runs `bash replay.sh`. The README runs `make` targets.

## 5. Major comments

1. **Bridge from the detector to $Z_{v_0}$.**
   - State precisely which cycle the detector evaluates (the half-trace of $X_{t_n}$ at $\pm s$) and how it relates to the $\varepsilon_{v_0}$-isotypic cycle $Z_{v_0}$ of (H2).
   - Verify that $\Delta_{v_0}\in\Q_{43}^{\times2}$ under the embedding that defines $v_0$, for every $n$ (or for each parity of $n$). If it fails for some $n$, the main theorem fails at those depths, because Lemma 3.2 forces anti-invariant classes to vanish at an inert place.
   - Show that projecting to the $\varepsilon$-part does not cancel the detected class. In particular, subtract any $G_\Q$-invariant component of the kind carried by $B$.
2. **Rational endpoints and the certificate.**
   - Replace the proof of Lemma 2.3(2) with a correct argument, or extend the certificate to enumerate all paths over $\overline{\F}_p$, or at least over $\F_{p^k}$ with a proof that no other paths reach $5$.
   - State explicitly that the certificate checks $v_p(t_n-5)=1$ exactly when $t_n\equiv5 \pmod p$, and that $t_n$ is $p$-integral.
   - Define the finite state precisely: what is tracked, including multiplicities and orientation, and why the transition depends only on the state.
   - Explain why repetition of a state yields statuses for all $n$.
   - Record that $17$ and $107$ are ordinary for $E$, and define "nonspecial vertex".
3. **The trivial summand.** Prove, or cite by precise theorem number, that $B$ is defined over $\Q$, is nonzero in $\Griff$, and has $\AJ_{17}(B)\neq0$ in $\Hf(\Q,V_{17})$. If this is meant to follow from the detector at $t_0=w$, say so and run the sign analysis of Major comment 1 for $n=0$.
4. **Trust boundary.**
   - The abstract, the opening of the introduction and the conclusion should say that the main theorem is conditional on (H1)–(H3).
   - For (H1), give a citation or a computation for the full $3$-adic Borel image; this is checkable.
   - For (H3), state the specialization compatibility for Abel–Jacobi maps: homological triviality of the cycle over $\mathcal O$, and the equality of the unramified local class with the Abel–Jacobi class of the special fiber.
   - Either extend (H2) to the reverse tower or mark Section 5 as conditional on an additional input.
5. **Overclaims about independent verification.** The abstract says that two independent enumerations agree "at both conjugate markings". In fact the Rust code checks only $+s$, and the identity class is enumerated only at $+s$. Either run the Rust enumeration at $-s$ or correct the claim.

## 6. Minor comments

1. Section 1: the phrase "unconditionally on the tower path and transport model" is garbled. Say "conditional only on (H1)–(H2)".
2. Proof of Proposition 2.1: the parametrization by lines $\langle(1,c)\rangle$ with $c\in\Z/3^n$ is imprecise. Give the explicit Möbius action and the kernel computation, as is done in Proposition 5.1.
3. Remark 3.7:
   - $(2\,3)$ cannot lie in $\PGL_2(\F_5)$ acting on six points, because a sharply $3$-transitive group contains no transpositions. Clarify whether the notation refers to $S_5$ acting on five objects.
   - $h_3$ is already conjugate to $h_3^{-1}$ in $A_5$, so that example illustrates nothing.
   - The claim that $\tau$ negates $\rho_s$ is unproved.
   - Label the remark as a consistency check.
4. Proof of Theorem 1.1: the phrase "multiplies by a unit modulo 17" should be replaced by "induces an isomorphism $\Sym^5\phi_*$ on $17$-adic Tate modules, since $17\nmid3^n$".
5. Lemma 3.2 concerns $E$, but it is applied to $R_{t_n}$. State the transfer via the prime-to-$17$ isogeny, and check that $R_8$ is not a quadratic twist of $E$ modulo $43$. (The fact $\#R_8(\F_{43})\ni17$ suggests it is not, but say so.)
6. Proposition 3.3(3): justify the triangle identity on the special fiber, for instance because $\mathcal R[2]$ is finite étale over $\mathcal O$.
7. Theorems 4.1 and 4.2 are standard; recast them as lemmas with citations to Bloch–Kato §3 and Flach. Fix the sign convention for Hodge–Tate weights: the set $\{-m-1,\dots,m\}$ is inconsistent with the covariant normalization used elsewhere.
8. The step "$\AJ$ factors through $\Griff$" is only sketched. Cite a standard reference, and correct the phrase "coniveau $\ge2$ (level $\le1$)".
9. Bibliography:
   - The Nekovář entry merges two works; specify which one contains Theorem 3.1.
   - Cremona appears in the bibliography but is never cited in the text.
   - Verify the title of the Lilienfeldt paper and the arXiv identifier and section number for Shnidman–Sweeting.
10. Theorem 1.1(3):
    - Cite the exact theorem in OptimalFields.
    - Define "optimal": minimal among which fields?
    - Note the sanity check that $m_n(3^n)=[P_n:\Q]$.
11. Lemma 2.3(1): the clause "checked explicitly for $p\in\{\dots\}$" conflicts with (H2), which asserts the property for all $p$ outside the bad set. Reconcile them.
12. Proposition 5.1:
    - The Atkin–Lehner matrix normalizes the Borel subgroup in $\GL_2(\Q_3)$, not in $\GL_2(\Z/3^{n+1}\Z)$. Say so.
    - The proof shows $S_n^-\subset M_n$, so the field $\widetilde M_n$ appears unnecessary.
    - State explicitly that Section 5 makes no claim about Griffiths groups.
13. Proposition A.1 at $p=653$ is not used anywhere. Drop it or explain its purpose.
14. Theorem 2.6(1): specify which of $17$ and $107$ serves as the witness for each odd depth.
15. Define "status" relative to a fixed embedding $\Qbar\hookrightarrow\Qbar_p$, and note that the status does not depend on the embedding.
16. Table 1 lacks a row for $h=1$ at $-s$.
17. Unify the verification instructions (`replay.sh` versus `make`) between the paper and the README.
18. Shorten the abstract, and move the numerical detail into the introduction.

## 7. Recommendation

**Major Revision.**

The arithmetic and the computational verification are largely careful, and many numerical claims check out. However, the central deduction (the $43$-adic detector implies a nonzero class for $Z_{v_0}$ in Selmer at every depth) omits a local squareclass condition that Lemma 3.2 itself shows to be decisive. In addition, the lemma underpinning the all-depth Kummer certificates rests on an incorrect argument. Both points may be repairable by a short additional computation and a corrected proof. Until they are repaired, Theorem 1.1 is not established.
