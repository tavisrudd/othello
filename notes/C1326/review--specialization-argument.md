# C1326 gate item 1: referee report on the specialization argument

Reviewed text: `notes/C1313/report--hilbert-siegel-parity.org` (as committed at HEAD 4d0d36c65).
Reviewer: independent cold read (Claude, Opus 5.5), 2026-12-03. No other review, and no
drafting conversation, was consulted. Check script: `notes/C1326/review/check_lattice.py`
(hashes in `notes/C1326/review/SHA256SUMS`).

## 1. Summary of the claim

Let `B` be a very general principally polarized abelian fourfold, give `B^2` the product
polarization, and let `phi = (1+sqrt5)/2` act by `M = [[0,1],[1,1]]`. In the connected
fine-level PEL component (real multiplication by `Z[phi]`, principal polarization) containing
this point, the very general member `X` is a simple abelian eightfold with
`Hdg^4(X,Z)/cl CH^2(X) = (Z/2)^2`. The generalization replaces `M` by a symmetric integral
`d x d` matrix `A` whose characteristic polynomial is irreducible modulo 2 (obtained by lifting
multiplication by a generator of `F_{2^d}` in a trace-orthonormal basis), and claims the very
general member of the corresponding `10d`-dimensional component is simple of dimension `4d`
with defect exactly `(Z/2)^d`, with no odd-primary part.

The proof has four ingredients: (a) the Engel–de Gaay Fortman–Schreieder (EdGFS) parity
theorem on a very general ppav fourfold; (b) specialization of algebraicity of a flat integral
class from the very general fibre to the special fibre `B^d`, followed by restriction to the
factors `B`; (c) a Mumford–Tate computation giving `rank Hdg^4 = d(d+1)/2` and
`End^0 = F`; (d) an explicit saturation computation showing that `D_i^2/2, D_i D_j` (for
`D_i` the divisors of a Z-basis of `R = Q[A] cap M_d(Z)`) form a Z-basis of `Hdg^4(X,Z)`,
so that divisor products already give an index-`2^d` sublattice.

## 2. Step-by-step verdicts

### 2.1 The external input — holds

Source read: arXiv 2507.15704v4 (1 Dec 2026), literature cache key `arXiv:2507.15704v4`,
SHA-256 `0b22fe30fa822e27c5baaa1b6573ee2647fc453fc2cf412d3e512bc9b48eb478` (matches the
hash recorded in the C1313 alternatives report). Also compared with the cached v3
(27 Mar 2026, key `arXiv:2507.15704`, SHA-256 `f0284c82...741ee`). Read depth: abstract,
Section 1.1 statement of Theorem 1.1 and Corollary 1.2.

Theorem 1.1 (v4, verbatim): "Let (X, Θ) be a very general principally polarized abelian
variety of dimension g ≥ 4. Let Z ∈ CH^c(X) be an algebraic cycle of codimension
2 ≤ c ≤ g − 1 and m an integer such that [Z] = m · [Θ]^c/c! ∈ H^{2c}(X, Z). Then m is even."
The v3 statement is equivalent. Corollary 1.2 gives, for `g in {4,5}` and `2 <= c <= g-1`,
`im cl^c = 2Z[Θ]^c/c!`.

Hypotheses as used: complex, very general in the moduli space `A_g` of ppav, `g = 4`,
integral cohomology, integral cycles (no effectivity). The report needs exactly
"`m theta_B^2/2` algebraic implies `m` even", which is Theorem 1.1 with `g = 4, c = 2`
directly. The report's detour (multiply by `theta_B` to get `3m` times the minimal curve
class, then apply the theorem to curves) is also valid, since `m theta^3/2 = 3m theta^3/3!`
and `theta` is algebraic, but it is unnecessary. Used as stated.

### 2.2 The special point lies in the stated PEL component — holds

`M^2 = M + I`, so `Z[M] = Z[phi] = O_F`, `F = Q(sqrt5)`. With the product principal
polarization the Rosati involution on `M_2(End B)` is transposition, so the symmetric `M` is
Rosati-fixed and `psi(Mx,y) = psi(x,My)`. `Z^2` is a free `O_F`-module of rank one
(cyclic vector `e_1`, `M e_1 = e_2`), so `H_1(B^2,Z) = O_F (x) H_1(B,Z)` is free of rank 8.
The dot product on `Z^2 = O_F` is `Tr(lambda x y)` with `lambda = (3 - phi)/5`; I checked
`lambda sqrt5 = phi - 1`, a unit, and both conjugates of `lambda` are positive. Hence
`psi = Tr_{F/Q}(lambda psi_F)` with `lambda` a totally positive generator of the inverse
different: a principally polarized RM datum of the standard type (and `Q(sqrt5)` has narrow
class number one, so there is no polarization-module ambiguity). The Kottwitz determinant
condition holds: each eigenline of `M` on `C^2` contributes a 4-dimensional summand of
`Lie(B^2)`. The point `B^2` is an honest point of the moduli space (not just of its
closure); it lies on the diagonal image of `A_4` in `H_4 x H_4`. Choosing any level-`n`
structure (`n >= 3`) and taking the connected component through it is legitimate.
Very generality of `B` in `A_4` is compatible: the diagonal is the image of a level cover
of `A_4`, and a very general point of `A_4` lifts. For general `d` the same holds for
`(B^d, A (x) 1)`; the base is the connected component of the corresponding (possibly
non-maximal-order) PEL Shimura variety, uniformized by `H_4^d`, of dimension `10d`.

### 2.3 Specialization — holds (standard; quantifiers in the right direction)

The argument is the standard one: over the connected smooth base `S` with projective
universal abelian scheme, the locus of `s` where a fixed flat integral class `alpha_s` is
the class of a difference of effective cycles is a countable union of images of proper
components of fibre products of relative Hilbert (or Chow) schemes; the class of the fibre
cycle is locally constant on each connected component, so each such image is closed
algebraic. If `alpha` is algebraic at a very general `s`, these countably many closed sets
cover the complement of a countable union of proper closed subsets, so by Baire one of them
is all of `S`; in particular `alpha` is algebraic at the special point `B^2`, for every `B`.
The report states exactly this ("a component realizing the class dominates the base and has
a point over `B^2`"). The quantifiers are used correctly: the lower bound is proved by
fixing each of the countably many bad triples `(a,b,c)`, showing its algebraicity locus is
a countable union of proper closed subsets (otherwise it would be algebraic at `B^2` with
`B` very general, contradicting EdGFS), and taking the countable union over triples. There
is no confusion between "very general point" and "every point". The restriction to the
factors `B x {0}` and `{0} x B` uses only pullback of cycle classes under a closed
embedding of smooth varieties. Restrictions: `U -> theta_B, theta_B`; `V = D_M -> 0, theta_B`
(the diagonal entries of `M`). Hence `a` and `a + 2b + c` (equivalently `a` and `c`) even.

### 2.4 Simplicity and the rational Hodge ring in degree four — holds, argument sketchy

The conclusion is correct: for a Hodge-generic point of a PEL Shimura variety of type C the
Mumford–Tate group is the defining group, with derived group `Res_{F/Q} Sp_8`; its
centralizer in `End_Q(V)` is `F`, so `End^0(X) = F`, a field, and `X` is simple (this is also
Shimura's classical result on the generic endomorphism algebra of type I families). Degree-4
invariants of `Sp_8^d` on `Lambda^4(V_1 + ... + V_d)` come from `Lambda^4 V_i` (one each)
and `Lambda^2 V_i (x) Lambda^2 V_j` (one each, `i < j`), giving rank `d(d+1)/2` (3 for
`d = 2`). The report's proof of the Mumford–Tate statement ("varying the complex structure in
one summand while fixing the other gives ... a noncentral connected normal subgroup") is a
compressed sketch; it should be replaced by the standard citation (generic MT group of a
Shimura variety equals `G`; or Shimura 1963 / Mumford's book for type I).

### 2.5 Upper bound and exactness — holds; recomputed independently

I recomputed the lattice from scratch (`check_lattice.py`, pure-Python exact Smith form,
cross-checked with PARI/GP `matsnf`). For `d = 2` with `M`, and for `d = 3, 4` with the
symmetric 0/1 matrices `[[0,0,1],[0,1,1],[1,1,0]]` and
`[[0,0,0,1],[0,0,1,0],[0,1,0,1],[1,0,1,1]]` (characteristic polynomials irreducible mod 2,
`Z[A]` saturated in `M_d(Z)`), the classes `D_i^2/2, D_i D_j` in `Lambda^4 H^1(B^d,Z)` have
all elementary divisors equal to 1 (saturated), and replacing `D_0^2/2` by `D_0^2` gives one
divisor 2 (sanity control). The parity matrix `N[k][i] = T_i[k][k] mod 2` has full rank `d`.
Combined with 2.4 this gives `Hdg^4(X,Z) = Z<D_i^2/2, D_i D_j>`; divisor products give the
sublattice `{all a_i even}` of index `2^d`; and the parity tests cut out the same sublattice
when `N` is invertible mod 2. So the cokernel is exactly `(Z/2)^2` for `d = 2` (lattice
`{a even, c even}` = span of `U^2, UV, V^2`). The report's general saturation argument (dual
functionals `phi_i (x) phi_j` read off coefficients on the tensor `T_i (x) T_j`, using two
distinct symplectic pairs of `B` and the torsion-freeness of `M_d(Z)/R`) is correct; I
checked the coefficient bookkeeping by hand (only `(p,q) = (1,2),(2,1)` contribute to
`e_1^k f_1^l e_2^m f_2^n`, giving `2 T[k,l] T[m,n]` for `D^2`).

### 2.6 Generalization and absence of odd-primary defect — holds

Invertibility of `N` mod 2: for symmetric `T` over `F_2`, `(T^2)_{kk} = sum_l T_{kl}^2 =
(T 1)_k`; `T -> T 1` is injective on the field `F_2[A]`, Frobenius is bijective, so
`T -> diag(T)` is a bijection `F_2[A] -> F_2^d`. Since the characteristic polynomial is
separable mod 2, `[O_F : Z[A]]` is odd, so `R/2R = F_2[A]` and (by saturation of `R`) a
Z-basis of `R` reduces to an `F_2`-basis of `F_2[A]` inside `M_d(F_2)`; hence `N` is
invertible. Existence of `A`: a nondegenerate non-alternating symmetric form over `F_2` has
an orthonormal basis, and multiplication by `x` is self-adjoint for `Tr(xy)`; confirmed
concretely for `d = 3, 4` by search. Odd-primary defect: since `D_i^2/2, D_i D_j` is a Z-basis
of the full Hodge lattice at every prime and `D_i^2, D_i D_j` are algebraic, the cokernel is
killed by 2; so no odd-primary part, and no analysis at odd primes of non-maximality is
needed. The third section of the report supersedes the faithfully flat `W`-argument of the
second section, which is correct but redundant.

## 3. Major issues

None. I found no gap that affects the statement.

## 4. Minor issues

1. Cite EdGFS Theorem 1.1 with `c = 2` directly and pin the version (v4, 1 Dec 2026, hash
   above). The curve-class detour should be dropped or labelled as an alternative.
2. Replace the Mumford–Tate sketch in Section 1 by a citation of the standard
   generic-MT/Shimura result for type I (totally real) PEL families.
3. Give a reference for the specialization lemma (countable union of closed algebraic
   subsets where a flat class is algebraic, e.g. Voisin, Hodge Theory and Complex
   Algebraic Geometry II) instead of re-deriving it in prose; mention explicitly that the
   universal abelian scheme over the fine-level component is projective over `S`.
4. State explicitly that the polarization is `Tr(lambda psi_F)` with
   `lambda = (3-phi)/5` a totally positive generator of the inverse different, so readers
   can see that the component is a standard principally polarized Hilbert–Siegel PEL datum.
5. Section 3 of the report has lost its LaTeX backslashes (`operatorname{Hdg}`,
   `Fcap M_d(mathbf Z)`, bare `[ ... ]` display delimiters); repair before reuse.
6. Phrase "the order `Z[A]` is maximal and unramified at two" should read "`Z[A]` is maximal
   at 2 and 2 is unramified in `F`" (both follow from separability of the characteristic
   polynomial mod 2).
7. The heading claim "very general member is simple" is fine, but the note should say that
   only `End^0(X) = F` is used, and that simplicity is a by-product.
8. The Colliot-Thélène–Voisin consequence (Theorem 3.7) was not part of this gate and was
   not checked beyond plausibility.

## 5. Verdict

Correct (with expository fixes only). The external obstruction is used exactly as stated in
EdGFS Theorem 1.1 (`g = 4`, `c = 2`); the special point `B^d` genuinely lies in the stated
principally polarized PEL component; the specialization runs in the correct direction for flat
integral classes and handles the countable family of bad triples properly; the Hodge lattice
in degree four has the claimed rank and Z-basis, which I recomputed independently for
`d = 2, 3, 4`; and the parity matrix is invertible mod 2, so the defect is exactly `(Z/2)^d`
with no odd-primary part. Gate item 1 passes. Gate item 2 (priority audit against EdGFS and
follow-ups) is separate and not addressed here.

## 6. Replay

```
python3 notes/C1326/review/check_lattice.py            # expect "ALL OK"
DUMP_GP=/path/prefix python3 notes/C1326/review/check_lattice.py
nix shell nixpkgs#pari --command gp -q -f /path/prefix-d2.gp   # nonzero divisors [1,1,1]
```
