# Referee report

**Recommendation — Minor revision, with one mandatory clarification of the scope of an optimality assertion.**

**Mathematical assessment — The main theorem is correct.** I find the necessity argument convincing and the construction sufficient, including in residue characteristic two and when the residue characteristic of the coefficient field divides the degree. The common-Frobenius assertion for sums also withstands scrutiny. The assertion about the optimal number of representations chosen in advance is correct with uniformity in \(\ell\). Its fixed-\(\ell\) interpretation is false, and I give a counterexample below.

**Expository assessment — The manuscript needs revision.** Several of the most delicate steps are compressed into sentences that leave genuine mathematical work to the reader. There are also competing conventions for the fields and an insufficiently explicit distinction between two optimization problems.

## 1. Intended readership, question, result and boundaries

The intended reader is a specialist in representations of local Weil groups, local Langlands, and the construction of auxiliary local representations for automorphic applications. The manuscript assumes familiarity with Clifford theory, local class field theory, ramification, and ordinary and modular representation theory. It is unsuitable as an introduction to these subjects.

I understand the central question as follows. Fix an odd residue characteristic \(p\), a finite extension \(K/\mathbf Q_p\) with residue cardinality \(q\), its unramified quadratic extension \(E=K_1\), a positive even integer \(n\), and a prime \(\ell\ne p\). Given a finite set \(C\subset\overline{\mathbf F}_\ell^\times\), determine whether

\[
\forall B\subset\overline{\mathbf F}_\ell\text{ finite},
\quad
\exists\,(\rho,F)
\]

such that \(\rho\) is a finite-image irreducible representation of \(W_E\) of degree \(n\), has positive conjugate sign and absolutely irreducible reduction, and the residual eigenvalues \(\alpha_i\) of \(\rho(F^2)\) satisfy

\[
\alpha_i\notin B,\qquad
\alpha_i\alpha_j^{-1}\notin C\quad(i\ne j).
\]

Here \(F\) is an arithmetic Frobenius lift for \(K\). Eigenvalues are indexed with multiplicity. Both the representation and the lift may depend on the exclusions.

The proposed answer is an exact arithmetic criterion. Write
\[
n=p^a2^km,\qquad (m,2p)=1,
\]
and put
\[
t=\max\{0,k+1-v_2(q^2-1)\},\qquad
H_f=\operatorname{lcm}\bigl(2^tf,\operatorname{ord}_{m/f}(q^2)\bigr)
\quad(f\mid m).
\]
For \(h\ge1\), define
\[
R_\ell(h)=
\bigl(\mu_{h_{\ell'}}(\overline{\mathbf F}_\ell)\setminus\{1\}\bigr)
\ \cup\
\begin{cases}
\{1\}&\ell\mid h,\\
\varnothing&\ell\nmid h.
\end{cases}
\]
The answer is affirmative precisely when \(C\cap R_\ell(H_f)=\varnothing\) for some \(f\mid m\).

The mechanism has two genuinely different components. The obstruction comes from a square root, furnished by conjugate duality, of the permutation induced by \(F^2\) on suitably labelled wild-inertia constituents. The construction realizes the requisite permutation in a tame and wild extension tower, followed by sufficiently independent variation of character values on deep inertia.

The boundaries are important. This is a local existence and obstruction theorem. It does not establish a globalization theorem, a packet-membership assertion, or a Selmer-group consequence. It does not prescribe an arbitrary Frobenius lift in advance. The necessity statement requires conjugate self-duality, but permits either sign and dispenses with residual irreducibility. These boundaries are substantially right in `proof.org:3–16,31–36`.

## 2. Summary, contribution and significance

The main result is stronger than an existence construction. It identifies the exact obstruction to excluding residual Frobenius ratios while maintaining irreducibility. Its most interesting feature is that the obstruction involves a choice among several integers \(H_f\), which need not be comparable under divisibility.

The application to Peng's question is significant on the evidence of the supplied packet. Peng explicitly records the inability to construct supercuspidal \(B\)-avoiding good representations immediately before Lemma A.1.3 (`sources/2509.18615.txt:5064–5071`, PDF p. 51). The present construction supplies such representations in every positive even degree and removes the coefficient-prime restriction occurring in that lemma. It also explains why imposing the additional \(q^2\) exclusion can force a decomposition.

The principal contributions, in decreasing order of importance, are in my judgment:

1. The necessary and sufficient ratio criterion.
2. The construction of residually absolutely irreducible conjugate-orthogonal parameters with independently variable diagonal inertia.
3. The exact partition criterion for sums with a common Frobenius lift.
4. The arithmetic and optimization consequences.

The packet supports the relevance of the problem. I make no finding about priority or novelty outside the supplied material.

## 3. Correctness of the main theorem

### 3.1. Necessity

**Verdict — Correct.**

I reconstructed the argument independently, with particular attention to whether the permutation on wild types exists as asserted.

#### The two applications of Clifford theory

At `proof.org:75–88`, let \(I\) and \(P_0\) denote inertia and wild inertia, and write \(T=\rho(F^2)\). Since the inertia image is finite, its characteristic-zero representation is semisimple. Irreducibility forces transitivity on the \(I\)-isotypic constituents.

Fix one such constituent \(U\otimes L\), with \(L\) its multiplicity space. The stabilizer modulo inertia is generated by \(F^{2g}\). Its action has the form \(A_U\otimes A_L\), after choosing an intertwiner on \(U\). An eigenline of \(A_L\) gives a proper stable subspace of the constituent if \(\dim L>1\). Taking its translates contradicts irreducibility. This proves multiplicity one.

The same reasoning inside the finite inertia image applies to restriction to wild inertia, because the tame quotient is cyclic. The number \(d\) of distinct wild constituents within one parent is prime to \(p\), and each has degree \(p^b\). Hence
\[
n=gdp^b.
\]

The instruction to retain the parent in every label is essential. Forgetting it would make the subsequent pairing argument unjustified when isomorphic wild types occur in different inertia constituents. The manuscript correctly anticipates this problem.

#### The square-root permutation

At `proof.org:90–104`, choose a nondegenerate pairing satisfying
\[
B(\rho(x)v,\rho(FxF^{-1})w)=B(v,w).
\]
For an inertia type \(\sigma\), the type paired with it is the transported dual
\[
{}^F(\sigma^\vee)(x)=\sigma^\vee(F^{-1}xF).
\]
The same description applies to a wild constituent inside its uniquely paired parent. Multiplicity one gives a permutation \(A\) of the labelled constituents, and applying the operation twice gives transport by \(F^2\). Thus \(A^2\) is the permutation induced by \(T\).

On the \(g\) parents, \(A^2\) is a \(g\)-cycle. Consequently \(A\) commutes with this cycle and is a power of it. The equation \(2e\equiv1\pmod g\) forces \(g\) odd.

On the children of a fixed parent, transport by \(F^g\) acts on the tame generator through the \(q^g\)-power map. Duality commutes with transport. The affine return
\[
L(i)=q^gi+b_0\pmod d
\]
therefore follows.

I specifically checked the direction of transport here. Using the opposite convention for the type labels without changing the formula would produce an inverse multiplier. The convention above agrees with arithmetic Frobenius and with the construction later in the manuscript.

#### Excluding odd cycles

The argument at `proof.org:106–111` is sound. On an odd \(A\)-cycle of length \(j\), the return \(T^j\) preserves every constituent. The perfect pairings identify the return spectra on successive constituents with reciprocal spectra. Following an odd cycle forces reciprocal symmetry on a single constituent of odd dimension \(p^b\). A multiset of odd cardinality invariant under inversion contains \(1\) or \(-1\).

It follows that \(T\) has an eigenvalue whose \(2j\)-th power is one. The proposed obstructing set
\[
B_*=\bigcup_{1\le j\le n}\mu_{2j}
\]
suffices, including after reduction in characteristic two.

There is a small strengthening available. Since \(j\) is odd, \(A^2\) is transitive on this same cycle. The corresponding characteristic polynomial contains \(X^j-1\) or \(X^j+1\). Thus \(T\) already has an eigenvalue \(1\) or \(-1\). The smaller obstructing set \(\{1,-1\}\) suffices. The larger set in the paper is harmless.

#### The arithmetic obstruction

At `proof.org:113–131`, write \(g=p^cf\) with \(f\mid m\). Then \(d=2^km/f\). Let
\[
u=v_2(q-1),\qquad v=v_2(q+1).
\]

If \(t>0\), then \(k\ge u+v\). If \(2^u\mid b_0\), the equation
\[
(q^g-1)i\equiv-b_0\pmod{2^k}
\]
has a solution because \(g\) is odd. Its fibre modulo \(d\) has odd cardinality and is \(L\)-stable, contradicting the exclusion of odd cycles. Hence \(v_2(b_0)<u\).

For any return under \(L^{2r}\),
\[
L^{2r}(i)-i=
((q^g-1)i+b_0)\frac{q^{2gr}-1}{q^g-1}.
\]
The first factor has valuation \(v_2(b_0)\), while the second has valuation \(v+v_2(r)\). Consequently
\[
v_2(r)\ge k-v_2(b_0)-v\ge k+1-u-v=t.
\]
When \(t=0\) nothing is required at 2.

For each odd \(s\mid d\), one can choose \(i=0\) or \(1\) so that
\[
v_s((q^g-1)i+b_0)\le v_s(q^g-1).
\]
The property persists under changing that choice by a multiple of \(s\), so the Chinese remainder argument is legitimate. A return then forces \(m/f\mid q^{2gr}-1\).

The length of this \(T\)-orbit is \(gr\): one must first return to the parent and then return under the induced permutation of its children. It follows that
\[
2^tf\mid gr,\qquad
\operatorname{ord}_{m/f}(q^2)\mid gr.
\]
The conclusion \(H_f\mid gr\) is valid even when \(p\mid g\). No illicit division by the \(p\)-part of \(g\) occurs.

#### Passage to residual eigenvalues

The cyclic block matrix argument at `proof.org:133–139` gives the characteristic polynomial
\[
\det(X^hI-U)=\prod_c(X^h-c)
\]
on a cycle of length \(h\), where \(U\) is the return and the \(c\)'s are its eigenvalues with multiplicity.

The reduction of a factor \(X^h-c\) with \(c\) a unit has roots forming a coset of \(\mu_{h_{\ell'}}\), each with multiplicity \(\ell^{v_\ell(h)}\). This proves exactly the stated formula for \(R_\ell(h)\), including the repeated-index ratio \(1\). Divisibility \(H_f\mid h\) implies the required inclusion of ratio sets.

This part of the proof does not require semisimplicity after reduction. An objection based on failure of Maschke's theorem when \(\ell\mid n\) would therefore be misplaced.

### 3.2. Sufficiency

**Verdict — Correct, with a small repair to the counting explanation.**

#### The fields and the permutation

For clarity I write \(U_j/K\) for the unramified extension of degree \(j\), reserving \(E=U_2\).

At `proof.org:143–163`, the existence of a totally ramified cyclic \(P/K\) of order \(p^a\) follows from the free \(\mathbf Z_p\)-part of the principal units and local reciprocity. Killing a uniformizer and the Teichmüller subgroup gives the prescribed ramification. This includes the trivial case \(a=0\).

Put \(d=2^km/f\) and choose \(l\) as specified. The intersection of \(P\) with \(U_l(z)\), \(z^d=\pi\), is trivial. Indeed every nontrivial subextension of \(P/K\) is totally ramified of \(p\)-power degree, whereas the ramification index of the tame Galois extension \(U_l(z)/K\) is prime to \(p\). The argument remains valid when \(p\mid l\).

Thus the Galois group has the indicated commuting \(P\)-factor and tame relation. The fields
\[
M=PU_{2f}(z),\qquad X=PU_l(z)
\]
give
\[
H=\operatorname{Gal}(X/E),\quad
J=\operatorname{Gal}(X/M)=\langle\phi^{2f}\rangle,\quad
[H:J]=fdp^a=n.
\]
The element \(s=\phi^f\) lies outside \(H\), normalizes \(J\), and has square in \(J\). The proposed uniformizer has valuation \(xp^a+yd=1\) in \(M\) and is fixed by \(s\).

At `proof.org:165–181`, the element \(D=\tau^b\phi\) has the correct action on the maximal unramified subfield. It therefore admits an arithmetic Frobenius lift. On \(H/J\),
\[
A(gJ)=Dgs^{-1}J
\]
is well defined, and
\[
A^2(gJ)=D^2gJ.
\]
The coordinate formula in the manuscript follows from the tame relation.

The choice \(v_2(b)=\min(k,u)-1\) is possible because \(m/f\) is odd. On the indicated binary quotient, multiplication by \(q\) fixes the relevant digit before addition of \(b\) switches it. Hence all \(A\)-cycles have even length.

For \(A^{2r}\), the 2-adic displacement has valuation at least
\[
\min(k,u)-1+v+v_2(r).
\]
If \(k\le u\), the first two terms already suffice. If \(k>u\), the condition \(2^t\mid r\) suffices. The other coordinates return when \(f\mid r\) and \(q^{2r}\equiv1\pmod{m/f}\). Thus every \(A^2\)-cycle has length dividing \(H_f\).

This checks the boundary cases \(f=1\), \(m=1\), \(t=0\), and \(a=0\).

#### Independent character variation

The normal-basis argument at `proof.org:185–193` is particularly effective. The vector
\[
\beta=\sum_{j\in J}j\alpha-\sum_{j\in J}js\alpha
\]
is fixed by \(J\) and negated by \(s\). For distinct \(gJ\) in \(H/J\), the positive supports of \(g\beta\) in the normal basis are disjoint subsets of \(H\). Every negative support is outside \(H\). This proves independence even when \(p\mid |J|\).

The character in `proof.org:195–203` is well defined. The logarithm on principal units is a continuous homomorphism into \(M\), and its image is compact. The resulting character has finite \(p\)-power image. The extension to the other factors of \(M^\times\) is compatible with \(s\) because the uniformizer is \(s\)-fixed. The anti-invariance of \(\beta\) gives inversion by any lift \(S\) of \(s\).

One obtains
\[
\xi_N(S^2)=\xi_N(S^2)^{-1},
\]
since \(S\) centralizes its own square. Odd order forces \(\xi_N(S^2)=1\).

The point most likely to fail in an attempted construction of this kind is the assertion of *simultaneous* control of all the inducing conjugates. Here it is justified. Under local reciprocity, restriction from \(W_M\) to \(W_X\) corresponds to the norm \(X^\times\to M^\times\). For sufficiently deep \(y\in X\), the conjugate characters on a lift of \(\exp(y)\) consequently have the displayed trace formula at `proof.org:213–221`.

The map
\[
y\longmapsto
\left(\operatorname{Tr}_{X/\mathbf Q_p}(g\beta\,y)\right)_{gJ}
\]
is surjective over \(\mathbf Q_p\) by independence and the nondegenerate trace pairing. The image of a full lattice therefore contains \(p^c\mathbf Z_p^n\) for some fixed \(c\). This gives the full product
\[
\mu_{p^{N-c}}^n
\]
in the diagonal inertia image for \(N>c\).

The independent coordinates are stronger than merely having distinct inertia characters. They justify the later counting argument.

#### Irreducibility and sign

At `proof.org:204–211`, the coset pairing is independent of representatives because the two factors transform by inverse characters. Conjugation by \(S\) permutes the relevant cosets. Reindexing gives
\[
B(b,a)=\xi_N(S^2)^{-1}B(a,\rho(S^2)b)
       =B(a,\rho(S^2)b).
\]
This is precisely the positive Weil sign with the square-of-lift correction. Normalization of \(W_M\) by \(S\) suffices. Normality of \(W_M\) in \(W_E\) is unnecessary.

At `proof.org:225–230`, the monomial lattice is stable and the \(p\)-power diagonal subgroup has distinct coordinate characters in both characteristics. Its order is invertible in characteristic \(\ell\), so any invariant subspace decomposes into coordinate lines. Transitivity forces the subspace to be zero or everything.

This establishes absolute irreducibility in both characteristics without requiring \(\ell\) to be prime to the permutation-group order. Finiteness follows from the finite character image and finitely many monomial positions.

#### Varying the Frobenius lift

At `proof.org:234–248`, a representative of \(Ai\), for \(i=gJ\), can be taken to be \(FgS^{-1}\) at the Weil-group level. Direct substitution gives
\[
\chi_{Ai}(FxF^{-1})=\chi_i(x)^{-1}.
\]
Hence replacing \(F\) by \(xF\) multiplies the matrix of \(F^2\) on the left by the diagonal with entries
\[
d_i/d_{A^{-1}i}.
\]

Because every \(A\)-cycle is even, its two \(A^2\)-orbits are distinct and have the same length. The products of these multipliers on the two orbits are \(z\) and \(z^{-1}\). The full-product result permits independent choices for different pairs.

I obtain the same two cycle polynomials as the manuscript:
\[
X^h-cz,\qquad X^h-c'z^{-1}.
\]

There is a minor logical omission in the counting argument at `proof.org:250–258`. For a prohibited ratio \(r\) between these two cycles, the two directions give
\[
z^2=(c'/c)r^h
\quad\text{or}\quad
z^2=(c'/c)r^{-h}.
\]
A prohibited ratio need not fix a *single* value of \(z^2\). However, squaring is injective on the available group of \(p\)-power order because \(p\) is odd. Each direction therefore excludes at most one choice. The asserted bound of two is correct.

A forbidden entry excludes at most one choice on each cycle. Each earlier root and prohibited ratio exclude at most four choices, accounting for both directions and both cycles. Ratios internal to a cycle are already permitted by \(R_\ell(h)\subseteq R_\ell(H_f)\). Thus the stated sufficient bound
\[
p^{N-c}>2|B|+(2+4n)|C|
\]
is valid, with \(N>c\) understood.

This completes the sufficiency argument.

## 4. Consequences and extensions

### 4.1. Entry avoidance and unrestricted ratio avoidance

**Verdict — Both correct.** References: `proof.org:38–43`.

Entry avoidance is the case \(C=\varnothing\).

For arbitrary finite \(B\) and \(C\), the criterion succeeds exactly when some \(H_f=1\). Indeed, if every \(H_f>1\), each \(R_\ell(H_f)\) is nonempty, including when \(H_f\) is a pure \(\ell\)-power. Their finite union obstructs every choice.

Since \(2^tf\mid H_f\), equality to one requires \(t=0\) and \(f=1\), and the remaining condition is \(m\mid q^2-1\). This is equivalent to \(2n_{p'}\mid q^2-1\).

### 4.2. One forbidden ratio and the closed gcd formula

**Verdict — Correct.** References: `proof.org:44–48,56–71`.

For a nonidentity residue \(r\), membership in \(R_\ell(H)\) is equivalent to \(\operatorname{ord}(r)\mid H\). For \(r=1\), the correct replacement is \(\ell\mid H\). This distinction is indispensable.

The 2-part of the gcd is \(2^t\), because every \(H_f\) is divisible by it and \(H_m=2^tm\).

For \(s^b\parallel m\), let
\[
c_s=v_s(\operatorname{ord}_{s^b}(q^2)).
\]
The usual order-lifting formula for odd primes gives
\[
v_s(\operatorname{ord}_{s^{b-i}}(q^2))
=\max(0,c_s-i).
\]
This includes the unit modulus when \(i=b\). For \(v_s(f)=i\), the resulting lower bound for \(v_s(H_f)\) is \(\max(i,c_s-i)\). Taking all other prime powers of \(m\) into \(f\) attains the bound. Its minimum is \(\lceil c_s/2\rceil\).

I therefore recover exactly the displayed gcd. In particular, a squarefree odd factor cannot create an odd obstruction to a single ratio. If \(q^2\) reduces to one and \(\ell\nmid n\), the integer \(H_m\) is already prime to \(\ell\).

### 4.3. Numerical examples

**Verdict — Correct.** References: `proof.org:50–54,282–283,345–348`.

- In degree six, if \(p=3\), the required divisibility is \(4\mid q^2-1\). Otherwise it is \(12\mid q^2-1\). Both hold.
- In degree eight with \(q=3\), \(H_1=2\). For \(\ell=5\), the additional ratio is \(-1\), furnishing the asserted obstruction.
- In degree ten with \(q=3\), \(H_1=2\) and \(H_5=5\). Their gcd is one. In characteristic seven, excluding both \(-1\) and a primitive fifth root obstructs every choice. The fifth root is understood in the algebraic closure, as required.

The degree-ten example illustrates why the single-ratio gcd does not solve the finite-set problem.

### 4.4. Representations chosen in advance

**Verdict — Correct uniformly in \(\ell\). False if the claimed optimum is interpreted separately for every fixed \(\ell\).** References: `proof.org:261–283`.

The upper bound is sound. A choice of one induction for each distinct divisibility-minimal \(H_f\) suffices, since any admissible \(H_f\) has a minimal divisor among the listed integers. The character values can be chosen as complex roots of unity, and the diagonal variation survives every embedding and every reduction at \(\ell\ne p\). The bounds on the cardinalities of the exclusions allow \(N\) to be fixed in advance.

For a list required to work for all \(\ell\), the lower-bound argument is also correct. Choose one prime \(\ell\ne p\) larger than \(2n\) and every \(H_f\). For each minimal \(H\), prohibit a primitive \(H'\)-th root for every other minimal \(H'\). Incomparability makes this test admissible through \(H\).

Any solution has an intrinsic number \(g\) of inertia types and hence a fixed \(f=g_{p'}\). Necessity shows that every minimal divisor of the associated \(H_f\) must equal the tested \(H\). A representation satisfying one such test cannot satisfy another. This proves the uniform lower bound. Bounds of at least \(|B_*|\) on entries and the number of minimal members minus one on ratios suffice for this argument.

**The strongest substantive objection to the manuscript concerns the quantifier over \(\ell\).**

The paper begins by fixing \(\ell\). If the optimality assertion at lines 272–283 retains that convention, it is false. Consider
\[
q=3,\qquad n=50,\qquad \ell=5.
\]
Here \(t=0\), \(m=25\), and
\[
H_1=10,\qquad H_5=10,\qquad H_{25}=25.
\]
The distinct divisibility-minimal members are \(10\) and \(25\). In characteristic five, however,
\[
R_5(10)=\{1,-1\},\qquad R_5(25)=\{1\}.
\]
Every admissible \(C\) avoids \(1\). Consequently the single induction associated with \(H_{25}=25\), prepared with sufficiently large \(N\), handles every admissible test within the given bounds.

I tried to dispose of this objection by reading the paragraph in context. Lines 265–267 explicitly demand effectiveness for every coefficient prime and embedding, and lines 273–274 deliberately specialize to a large prime. These are strong grounds for accepting the uniform interpretation. The counterexample does not refute that interpretation. It exposes a scope ambiguity that the paper must remove.

**Minimal repair.** State the optimality assertion explicitly for a list required to serve all \(\ell\ne p\). For fixed \(\ell\), the exact answer is the number of distinct inclusion-minimal sets among
\[
\{R_\ell(H_f):f\mid m\}.
\]
The upper bound follows by choosing a representative of each such set. For the lower bound, given one minimal set \(S\), choose one element of \(S'\setminus S\) for each other minimal set \(S'\) and prohibit these elements. The same intrinsic-\(g\) argument separates the tests.

The specific rank-ten conclusion remains correct even at fixed \(\ell\).

### 4.5. Sums with prescribed degrees and a common lift

**Verdict — Correct.** References: `proof.org:285–334`.

Necessity follows immediately for an even part by restricting to that part and using the common obstructing \(B_*\). For an odd part, the reciprocal spectrum of \(T\) has a fixed point under inversion, so \(\pm1\) occurs.

The sufficiency argument deserves close examination. Separate constructions of the summands, each with its own successful lift, would not establish the result.

The proposed solution at lines 301–315 works. The cyclic wild extensions can be nested. Since the least common multiple \(D\) of the tame degrees is prime to \(p\), an arithmetic lift can be chosen to fix both the largest wild extension and a selected \(D\)-th root of \(\pi\), while acting arithmetically on the unramified splitting extension.

For each summand choose \(\delta\) of prime-to-\(p\) order with
\[
\delta^{q-1}=\zeta_d^b.
\]
Such a root lies in a finite unramified extension. Since \((\delta^d)^{q-1}=1\), one has \(\delta^d\in K^\times\). Therefore \(z=\delta y\) has \(d\)-th power a uniformizer of \(K\), and
\[
Fz=\zeta_d^b z.
\]
This supplies the required projection separately in each tower, without assuming independent choices of restrictions to intersecting Galois extensions.

The change-of-sign-lift identity at lines 316–319 is correct. For \(S'=hS\), the form
\[
B'(v,w)=B(v,\rho(h^{-1})w)
\]
has the required twisted invariance, and
\[
B'(w,v)=B(v,\rho(ShS)w)
       =B'(v,\rho((S')^2)w).
\]

I initially regarded the successive inertia variation at lines 321–329 as a possible fatal gap. Membership of \(x\) in the kernels of earlier representations does not, for an arbitrary representation, imply that replacing \(F\) by \(xF\) leaves the earlier matrices at \(F^2\) unchanged.

In the present setting the objection fails. For every earlier conjugate-self-dual representation \(\rho_j\),
\[
\rho_j(x)=1\ \Longrightarrow\
\rho_j(FxF^{-1})=1.
\]
This follows directly from the twisted perfect pairing. Hence
\[
\rho_j((xF)^2)=\rho_j(F^2).
\]
The manuscript should supply this calculation.

The intersection of these kernels with the inertia of the compositum is open of finite index in the current inertia group. Its image under the abelianization map is a finite-index, compact subgroup of the unit group, so it contains sufficiently deep principal units. The trace argument consequently survives with a possibly larger \(c\), which is fixed before choosing the new \(N\). No circular dependence occurs.

Finally, adjoining the earlier residual eigenvalues and their products and quotients with elements of \(C\) to the new forbidden entry set handles both directions of every cross ratio. Disjoint residual spectra imply inequivalence of the summands.

The common-lift theorem is therefore established.

### 4.6. Minimum number of summands

**Verdict — Correct, including sharpness.** References: `proof.org:336–348`.

The partition criterion immediately identifies the minimum with the minimum length of a partition into permitted even degrees. Degree two is always permitted.

For a singleton prohibited ratio, use its effective order \(h\), with \(h=\ell\) when the ratio is \(1\). If degree \(n\) fails, then
\[
h>1,\qquad h\mid 2^tm.
\]
If an odd prime divides \(h\), it divides \(n\) and cannot divide \(n-2\). Otherwise \(t>0\). Since \(v_2(q^2-1)\ge3\), this implies \(8\mid n\), and \(v_2(n-2)=1\). Thus the corresponding integer \(H_m\) in degree \(n-2\) is odd. In either case degree \(n-2\) passes.

The decomposition \(2+(n-2)\) is legitimate whenever it is needed, since degree two cannot itself fail. The degree-eight example establishes sharpness even under Peng's coefficient-prime restriction.

## 5. Companion argument and verification of the supplied sources

**Verdict — The sign translation is correct, subject to standard local Langlands and newform inputs.**

I checked the relevant displayed formulas against the PDFs, including the superscripts, residue-field bars, and parity exponents that are unreliable in the text extractions.

### Peng, 2509.18615v1

The relevant passages are PDF pp. 49–53.

- `sources/2509.18615.txt:4897–4916,4919–4926` gives the setting and the explicit Weil pairing (A.1). The PDF confirms that the second identity is
  \[
  \langle g,f\rangle=\langle f,\rho(s^2)g\rangle.
  \]
- Lines 5047–5065, PDF p. 51, give Definition A.1.2. Its second bullet is expressed on the supercuspidal representations \(\Pi_i\). Its Frobenius condition uses \(F^2\) under local Langlands.
- Lines 5069–5091, PDF pp. 51–52, confirm the extra exclusion of \(q^2\) from both the entries and the ratios with different indices. They also confirm the assumption \(\ell\nmid 2pr\) in Peng's lemma and the use of a sum of \(r\) two-dimensional irreducibles.

The anonymous manuscript interprets these requirements correctly.

There is a relevant problem in Peng's own printed proof. At `sources/2509.18615.txt:5150–5156`, PDF p. 52, the element \(\varphi=\tau c\) inverts each inducing character. On PDF p. 53, lines 5197–5209 of the extraction, \(F_0\) is described as lifting \(\varphi\), while \(tF_0\) for \(t\in I_E\) is then described as lifting \(c\). Multiplication by \(I_E\) cannot change the projection to \(\operatorname{Gal}(E/K)\).

More seriously, an actual lift of \(\varphi\) inverts the character and therefore has \(\xi_i(F^2)=1\), by the same odd-order argument used in the anonymous proof. Such lifts cannot furnish the asserted spectral variation. The natural correction is to use a Frobenius lift of the element fixing the ramified quadratic field and retain \(\varphi\) for the sign calculation. The subsequent variation formulas would still need to be checked with that correction.

**Classification — Source-level proof defect, independent of the anonymous theorem.** The anonymous construction separates the sign lift and the varying arithmetic lift and proves its own variation formula. Its validity does not depend on Peng's problematic calculation.

### Takanashi, 2204.08830

The relevant citations in `sign.org:12–14,24–25` are accurate.

- Lemma 4.1, `sources/2204.08830.txt:683–690`, PDF p. 16, gives the invariant-line argument.
- Lemma 4.3(i), lines 703–717, PDF p. 17, states the orthogonality result for the split matrix-algebra conjugating pair.
- Construction 2.10, lines 371–385, identifies the split case \(d=1,s=0\).
- Theorem 5.2, lines 987–995, PDF p. 22, has the formula
  \[
  c(G,G',\pi)=(-1)^{(n-1)ms}c(W_E,W_F,\sigma)^{ms}.
  \]
  The PDF confirms both exponents. Setting \(s=0\) makes the representation-side sign positive independently of the parameter-side sign.

The field involution is realized in the split normalizer by the \(K\)-linear operation of conjugating the coordinates of \(E^n\). It squares to one, so this application of Lemma 4.3(i) is legitimate.

### Mieda, 1603.04691

Mieda's definitions and newform discussion support the companion argument.

- `sources/1603.04691.txt:143–177`, PDF p. 4, gives the general parity convention.
- Lines 221–248, PDF pp. 5–6, establish invariance under changing the conjugating element.
- Lines 412–426, PDF pp. 7–8, distinguish \(t=1\) for the field involution on \(\mathrm{GL}_n\) from \(t=c^2\) for the Weil group.
- Lines 1365–1370, PDF p. 18, explicitly invoke the generic newform theorem and specify the last-row congruence subgroup with one-dimensional fixed space.

The argument at `sign.org:15–23` is valid. If \(v\) is a nonzero newvector, choose \(w\) with \(B(v,w)\ne0\). Averaging \(w\) over the stable compact subgroup preserves this pairing and produces a fixed vector. The restriction to the fixed line is consequently nondegenerate. Transposition is a scalar operation on the one-dimensional space of twisted invariant forms, and its scalar must be \(+1\).

One should use the smooth contragredient and its canonical bidual identification here. Under that convention the symmetric form gives precisely the isomorphism required by Definition A.1.2.

The distinction between the signs is real. For an additional check, twisting a conjugate-self-dual Weil parameter by the unramified quadratic character of \(W_E\) reverses its Weil sign, because that character takes \(F^2\) to \(-1\). The corresponding conjugate-self-dual supercuspidal representation still has positive representation-side sign.

The companion correctly avoids inferring the Weil sign from the GL sign.

## 6. Major comments requiring attention

### 1. Quantification of the advance-choice optimum

**Location:** `proof.org:3–12,261–283`.

**Classification:** Substantive ambiguity, with a false fixed-prime interpretation.

The degree-fifty example above disproves the fixed-prime version. Separate the uniform theorem from a fixed-prime theorem, or explicitly restrict the optimality assertion to uniform lists.

The phrase “even allowing arbitrary irreducibles” at line 273 should also specify the ambient class. The necessity theorem invoked in that paragraph assumes conjugate self-duality. The simplest repair is to say “arbitrary irreducibles in the class under consideration, of either sign.” A claim about unrestricted irreducibles would require an additional argument.

### 2. The main quantifiers should appear in the theorem

**Location:** `proof.org:6–12,31–36,263–270,287–293`.

**Classification:** Material expository defect.

The representation in the main theorem can be chosen after the exclusions. A single finite-image representation cannot handle all finite \(B\) without a cardinality bound, since the union of the spectra of all its possible Frobenius-square images is itself finite.

State the main quantifiers formally. Then state separately the bounded-list theorem, with the list chosen before the coefficient prime, embedding, and exclusions. Finally state the partition theorem with a single lift shared by all summands.

These are three different assertions, and their distinction is part of the mathematical content.

### 3. The ordered-ratio count

**Location:** `proof.org:250–258`.

**Classification:** Minor mathematical omission in a proof supporting the main theorem.

Insert both equations for \(z^2\) and invoke injectivity of squaring on the available odd-order group. The numerical bound stays unchanged.

### 4. Stability of earlier spectra under successive lift changes

**Location:** `proof.org:321–329`.

**Classification:** Omitted justification, repairable from hypotheses already present.

Insert the kernel-stability calculation from Section 4.5 of this report. Without conjugate self-duality, the inference made in this paragraph would not follow from kernel membership alone.

### 5. Integrate the GL conclusion into the main text

**Location:** `proof.org:14–16,38–39`; `sign.org:3–26`.

**Classification:** Presentation and dependency disclosure.

State the local Langlands normalization used for the application and record explicitly that the correspondence takes the constructed finite-image irreducibles to supercuspidals, preserves conjugation and contragredients, and takes the tempered isobaric sum to the direct sum of the parameters.

The separate sign argument is correct. In its present location, a reader could miss that the representation-side requirement of Peng's definition has been checked independently.

## 7. Minor comments on exposition and organization

1. **Conflicting field notation, `proof.org:3–4,143–160`.** The symbol \(K_1\) denotes the quadratic extension and is subsequently caught by the convention that \(K_i\) has degree \(i\). Read literally, the latter makes the index calculation wrong. Use \(E=K_1\) and \(U_i\) for the unramified degree-\(i\) extensions.

2. **Competing letters, `proof.org:152–160`.** Replace the ordinary letter \(l\) by \(L\) or another conspicuously different symbol. Confusion with \(\ell\) would make the requested divisibility conditions impossible in general.

3. **Transport convention, `proof.org:90–104`.** Define the transported representation explicitly. This makes the square-root permutation and the \(q^g\) multiplier checkable without guessing the convention.

4. **Return length, `proof.org:113–131`.** Specify that \(r\) is the least positive return time under \(L^2\) for the selected child. The current transition from a congruence for a return to the length of a cycle is unnecessarily abrupt.

5. **Logarithm, `proof.org:195–201,215–225`.** State that the logarithm takes values in the field and that only sufficiently deep ideals are used for the exponential argument. No assertion about its image being the full maximal ideal is needed in ramified fields.

6. **Induction models, `proof.org:204–214`.** Give the function transformation convention and one sentence identifying the right-translation model with the left-coset monomial basis.

7. **Lattice, `proof.org:225–230`.** Mention that a finite coefficient extension containing the finite character values supplies the stable integral lattice. The assertion over the algebraic closure then follows.

8. **Distinctness and residual irreducibility, `proof.org:289–293,329–333`.** Emphasize that residual absolute irreducibility is required of each summand. The sum itself is reducible whenever there is more than one summand.

9. **Infinite-dimensional duality, `sign.org:17–22`.** Replace “perfect” by “nondegenerate, inducing an isomorphism with the smooth twisted contragredient,” or define the intended use of “perfect.” An algebraic-dual interpretation would be inappropriate.

10. **Organization.** The manuscript would benefit from numbered theorem statements and separate lemmas for the inertia permutation, arithmetic bound, diagonal variation, and Frobenius counting. The current order is intelligible, but several corollaries are announced long before the machinery that establishes them.

## 8. Independent checks and limits of verification

In addition to the derivations above, I performed bounded finite computations of the arithmetic and permutation assertions, without using external data.

For residue cardinalities
\[
3,9,27,5,25,7,49,11,13,17,31
\]
and positive even degrees through \(128\), I enumerated the affine return permutations in the necessity argument for all relevant divisors, possible \(p\)-parts of \(g\), and translations modulo \(d\).

There were 48,292 such cases, of which 28,144 had no odd cycle. In every latter case a cycle furnished the required multiple of \(H_f\). I also checked the constructed permutations in 1,552 cases. Every conjugating cycle was even and every squared cycle had length dividing the proposed \(H_f\).

For the same residue cardinalities and even degrees through \(1024\), I checked 5,632 instances of the gcd formula, the unrestricted-ratio criterion, and the arithmetic underlying the \(2+(n-2)\) bound. These produced no counterexample. The fixed-prime optimality counterexample arose from separately testing the inclusion relations among the residual ratio sets.

These computations supplement the proofs. They do not verify the local-field construction experimentally.

I have independently checked the internal algebraic arguments, the sign identities, the numerical consequences, the relevant source statements, and the compatibility of their conventions. I have assumed the following standard background results:

- Local class field theory, including conjugation, norm compatibility and the identification of units with inertia in the abelianization.
- The structure of principal units, deep logarithm and exponential, and standard ramification theory.
- The normal basis theorem and the nondegenerate trace pairing.
- The degree theorem for finite \(p\)-groups and elementary characteristic-zero and cross-characteristic representation theory.
- Local Langlands for general linear groups with its usual compatibilities, genericity of supercuspidals, and the newform theorem invoked by Mieda.

The original proofs of these general background theorems were not independently established. In particular, the primary newform reference cited by Mieda is not among the supplied files. I verified the use of that input in the packet.

I have not verified Peng's global applications, the entirety of the external papers' arguments, or priority claims. None is required for the local criterion.

## 9. Editorial disposition

| Assertion | Verdict |
|---|---|
| Main necessary and sufficient avoidance criterion | Correct |
| Necessity for either conjugate sign without residual irreducibility | Correct |
| Entry avoidance in every even degree | Correct |
| Arbitrary simultaneous entry and ratio avoidance | Correct |
| Closed gcd test and the extra \(q^2\) exclusion | Correct |
| Numerical examples | Correct |
| Uniform advance-choice upper and lower bounds | Correct |
| Same advance-choice optimum at an individually fixed \(\ell\) | False in general, with an explicit corrected formula above |
| Prescribed partitions with one common lift | Correct |
| Minimum summand count and sharp two-summand bound | Correct |
| Companion GL sign argument | Correct under the stated standard inputs |

**I recommend minor revision.** The main mathematical result survives a deliberately adversarial reading. In particular, the potentially serious objections concerning repeated wild constituents, modular multiplicities, independent inertia variation, incompatible tame projections, and successive changes of a common lift can all be resolved from the construction.

The advance-choice ambiguity must be corrected before publication. The counting and kernel-stability arguments should also be made explicit. These repairs are local and require no change to the principal theorem. The manuscript's mathematical quality is appreciably higher than its current presentation suggests.
