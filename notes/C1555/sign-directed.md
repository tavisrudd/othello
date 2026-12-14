# Adversarial audit of `sign-progressions.org`

**Verdict — PASS for the universal parity lemma. PASS for the application conditional on the stated curve identification and imported local constancy theorem.** I found no obstruction to positive lower density of both signs in every fixed nonempty open local box. There is a minor overstatement in the introductory explanation.

## 1. Universal parity lemma

**Quantifiers and support (lines 42–62).** Enlarging \(S\) is legitimate. Each removed prime contributes a function of the primitive projective reduction, hence becomes constant on refinement. Outside the enlarged set, the resultant condition ensures disjoint divisibility tests. The additional sign-function hypothesis survives successive refinements. Neither irreducibility nor independence of the quadratic splitting fields is required.

**Matrix relation (66–112).** Direct multiplication confirms
\[
U_f^2=\operatorname{disc}(f)I,\qquad
\det(x,U_fx)=2f(x).
\]
The latter identity also proves the similarity formula since \(I+aU_f\) commutes with \(U_f\). Rescaling \(U_f\) preserves the argument.

The anticommutator is \(\operatorname{tr}(UV)I\). In the reversed products the cubic terms agree individually after using the scalar squares. The quadratic difference has coefficient \(cd+ad-bc+ab\). Moreover
\[
(VU)^2-(UV)^2=\gamma(VU-UV),
\]
since \(VU\) and \(UV\) multiply in either order to \(\alpha\beta I\). Thus (92), (96) and the eight stated edge maps are correct, including when \(\gamma=0\).

At a prime of integral invertibility a primitive vector stays primitive locally. Global denominator clearing and subsequent primitive normalization change the resulting local vector only by a unit. This justifies cancellation for *distinct* prime divisors.

**Exceptional prime (116–155).** In the diagonal basis, no common root forces \(wt\ne0\). Substitution gives
\[
T_{12}/w=d(1+cu+2bcuv)+b(1-cu)=0,
\qquad T_{21}/t=2cu(b-d).
\]
The fractional linear map defining \(d\) has nonzero determinant up to sign \( (cu)^2-1\). All exclusions on \(b\) therefore have uniformly bounded cardinality, including when \(v=0\).

Consequently \(T\) fixes \(X\) and sends \(Y\) off both roots. Both choices avoid the kernel of \(A\) at **both** applications, \(Ax\) and \(ATx\). This is the critical primitive-normalization check. No division by the singular reduction of \(A\) occurs. The unpaired tests give exactly three versus two hits. Every other contribution cancels modulo two.

**Minor correction (33–38).** The total number of hits need not change by one. For example take \(f=st,\ g=s^2-t^2\), \(U=\operatorname{diag}(1,-1)\), \(V\) the coordinate swap, and residue parameters \((1,9,2,3)\) at any prime \(r>23\). Then
\[
T=\begin{pmatrix}-24&0\\24&80\end{pmatrix}.
\]
The admissible initial reductions \([1:0]\) and \([1:2]\) give five and two total hits respectively, because a paired \(g\)-test also changes. Replace “by one” with “by an odd number,” or specify the unpaired tests. The proof already uses the correct invariant.

## 2. Lifting and density

**Lines 159–200.** The hierarchy \(c/a\to0\), with \(a,b\) small, makes the denominator in (165) approach one. Weak approximation accommodates the independent residue requirements at \(r\). Including the real place ensures rational invertibility.

After fixing the matrices, the exceptional support consists of finitely many denominator and determinant primes. Even at these primes, each projective transformation followed by projective reduction is locally constant. A common refinement fixes every vertex reduction simultaneously. This handles arbitrary primitive rescaling, including cancellation of common prime powers. The two input boxes consequently have opposite eightfold products.

The Möbius main term and \(O_M(H\log H)\) error are correct for a primitive residue class and a polygonal sector inside the upper half unit square. The eight maps have bounded height expansion and fibres of size one individually. Dividing by eight and replacing \(H\) by \(H/C_0\) proves the claimed bound for **all sufficiently large** \(H\). The implied constant can depend on the box.

## 3. Reciprocal Fano application

**Lines 204–232.** The matrices give \(\alpha=5,\beta=3645,\gamma=754\). At 19 I obtain denominator \(11\), \(d=2\), determinants \(0,4,-4,13\), and
\[
T=\begin{pmatrix}14&10\\0&15\end{pmatrix}\pmod {19}.
\]
Thus \(T(9)=4,\ T(0)=7\), confirming the example. Prescribing 19 causes no obstruction.

**Model and multiplicative primes (238–263).** The polynomial discriminant identity checks. Substitution uses
\[
d=-704b^2/D,\quad z+27=32P/D,\quad z+243=8R/D.
\]
Division by \((b/D)^{4,6,12}\) gives the displayed scaling and discriminant exponents. The sign of \(B_E\) is essential and cannot be inferred from the discriminant alone.

The pairwise elimination constants are \(704,22,594\), supported inside \(S\). All the displayed residues of \(R,P,S_0\) check. In particular
\[
-c_6=864B_E\equiv -22PS_0
\quad\text{modulo squares}.
\]
This gives classes \(1,5\) at \(D,N\) respectively, with \(5\) necessarily square in the latter case. Both reductions are split multiplicative. The dimension-six special representation contributes \((-1)^5=-1\), independently of valuation.

**Potentially good primes (264–291).** Scaling gives valuations at least \(k/3,0,0\) for the new linear coefficient, constant coefficient and discriminant, respectively, with the last two exactly zero. The inertia order is correctly \(6/\gcd(6,k)\).

For preserved characters, inverse-pair duality gives \(\chi(-1)^9\). For interchanged characters, normalized Frobenius squares to \(-I\) on each odd pair. The exponent-one and exponent-five systems are isomorphic and self-dual with determinant one, so their signs cancel. The scalar middle pair supplies precisely \(\chi_4(p)^k\). This covers all four possible inertia orders.

**Global assembly (293–320).** The absolute value, real sign, removed 2-power and odd exceptional valuations are all necessary bookkeeping. Primitive local unit squares preserve the required residue modulo four. Local constancy at \(S\) then gives the required constant multiplier. At \(u=7\), \((D,N,P)=(44,-484,22)\), confirming good reduction at 29.

## Simplification and limits

Dirichlet and quadratic reciprocity at lines 116–119 can be eliminated entirely. For discriminant \(\delta\), choose \(M\) divisible by every forbidden and sufficiently small prime. Any prime divisor of \(|1-\delta M^2|>1\) avoids them and makes \(\delta\) a nonzero square.

I restricted review to `sign-progressions.org`. The external curve definition, cited local constancy proposition and imported seed-class assertions remain unverified inputs. The proof establishes lower density by rational height for projective local conditions, without establishing equidistribution, integer-parameter variation or independent congruences on normalized numerator-denominator pairs.
