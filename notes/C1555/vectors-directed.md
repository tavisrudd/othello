## Verdict — passes, conditional on the stated inputs

The proof in `sign-vectors.org` (lines 5–125) establishes the claimed \(\gg H^2\) lower bound for **each of the eight compatible sign vectors in the original fixed field** \(F=\mathbf Q(\sqrt3,\sqrt{-11})\). I found no fatal gap. Two normalization and approximation details deserve explicit wording. There is also a substantive simplification that reduces the construction to **one matrix parameter and one toggle prime**.

### 1. Reduction and independence of the toggles

**Lines 17–46.** Accepting the earlier local calculations, the three-bit encoding is correct. Outside the exceptional set, the product of the four twisting factors is trivial, including at primes of odd conductor exponent. The third form contributes a locally constant factor to the original sign and nothing to the ratios. The seed product therefore determines the sole compatibility condition. The three recorded bits determine all four signs bijectively subject to that condition.

Both \(D\) and \(N\) have splitting field \(\mathbf Q(\sqrt5)\). The classes \(5,3,-11\) are independent in \(\mathbf Q^\times/\mathbf Q^{\times2}\), so imposing splitting in the first field leaves all four character pairs available, outside any finite exclusion.

**Lines 50–56, 73–85.** The singular-\(A\) construction survives simultaneous imposition. In `sign-progressions.org`, lines 148–180, the selected inputs avoid the kernel of \(A\) both directly and after \(T=BCD\). Consequently \(x_1,x_4\) genuinely reduce to \(Y\), without a hidden primitive division. The four unpaired tests have three versus two hits. All remaining tests pair, including the \(g\)-tests incident to these vertices.

The resulting columns
\[
(1,0,0),\quad(1,1,0),\quad(1,0,1)
\]
are independent. Crucially, the matrices are fixed **before** choosing the input residues. Any additional exceptional primes can therefore be controlled independently. There is no reciprocity obstruction to the eight combinations of input choices.

**Minor repair.** Explicitly require the near-identity conditions of `sign-progressions.org`, lines 188–201, at every initially prescribed place, including the real place. Weak approximation must accommodate these alongside the three singular prescriptions. This is possible and preserves the universal box quantifier.

### 2. Separation of the eight root pairs

**Lines 58–71.** The proposed deformation works. With the displayed matrices of the parity proof, the affine infinitesimal fields are
\[
U(z)=5-z^2,\qquad V(z)=729-5z^2.
\]
At either \(f\)-root, \(V=704\). At either \(g\)-root, \(U=-704/5\). Pullback introduces a common minus sign in each list.

For \(a=b=\epsilon,\ c=2\epsilon\), the relation gives \(d=\epsilon/3+O(\epsilon^3)\). The four \(f\)-motions have coefficients \(0,1,4/3,1/3\), and the four \(g\)-motions have coefficients \(0,1,3,2\), exactly as claimed. Different original roots remain separated by their constant terms. This proves the requisite nonempty Zariski open, which can be imposed simultaneously with the local open conditions.

### 3. Primitive representatives and character control

**Lines 81–95.** Let \(M_i\) be an integral vertex representative, \(v\) primitive, and \(c_i=\gcd(M_iv)\). Then \(c_i\mid\det M_i\), by the adjugate identity. Hence primitive normalization changes each quadratic value by an \(S\)-supported square and preserves every outside-\(S\) valuation.

For a raw quadratic value \(Q\), write \(k_p=v_p(Q)\). Its positive prime-to-\(S\) part has local expression at \(\ell=2,3,11\)
\[
\operatorname{sgn}(Q)\frac{Q}{\ell^{k_\ell}}
\prod_{p\in S\setminus\{\ell\}}p^{-k_p}.
\]
The required moduli are respectively \(4,3,11\). Local changes of primitive lift multiply the expression by a unit square, invisible to the quadratic characters. All other displayed factors are fixed after shrinking.

**Minor repair.** Say explicitly that local unit residues are fixed *up to squares*, and that the valuations of the primitive divisors \(c_i\) are fixed. Literal constancy of arbitrary primitive lifts is unnecessary.

### 4. Edge adjustment and counting

**Lines 97–125.** Exact valuation two at an edge prime is attainable by simple-root lifting modulo \(p^2\) followed by avoidance modulo \(p^3\). Similarity multipliers are units outside \(S\), and root separation excludes every other test. Thus the multiplicity character remains unchanged while the distinct-prime character changes by \(h(p)\) at exactly the two endpoints.

The incidence argument works coordinatewise. The target constant ratio vector has sum zero because there are eight vertices. A spanning path therefore suffices, using at most seven fresh primes.

The simultaneous sieve (`fixed-sign-field.org`, lines 144–167) tolerates these finitely many prescribed classes. Its tail estimate remains valid for the fixed quadratic list. Odd original-sign sum guarantees both signs on every surviving walk. Fixed height distortion and at most eight preimages give the asserted lower bounds separately.

The preliminary squarefree sieve can be omitted. Compute the baseline ratios formally with multiplicity, whose outside contributions pair, then sieve once after assigning the edge corrections.

### 5. Further simplification — one toggle suffices

Use the deformation itself throughout:
\[
a=b=t,\qquad c=2t,\qquad d=\frac{t}{3+1508t^2}.
\]
For \(t=m/n\) in lowest terms, clear denominators projectively. The four determinant forms are
\[
n^2-5m^2,\quad n^2-3645m^2,\quad n^2-20m^2,\quad
(3n^2+1508m^2)^2-3645m^2n^2.
\]
They are pairwise coprime over \(\mathbf Q\), as direct substitution verifies. Put their resultant primes into the initial set and impose near-identity conditions there.

At one large split prime with \(h=0\), prescribe \(t=1/u\bmod r\), where \(u^2=5\). Then \(cu=2\) and \(d=5t/1523\). The singular-\(A\) hypotheses hold outside finitely many primes. Choose the three-hit input.

At every other newly singular prime, exactly one step matrix is singular. Its two incoming vertices are obtained by invertible products avoiding that matrix. Choose the input so both incoming vertices avoid its form’s roots, excluding at most four residues. Both outgoing vertices then hit its image root. The contribution is even, and all other edges pair.

Thus the aggregate is automatically \((1,0,0)\). The verified deformation ensures generic root separation after excluding finitely many \(t\). This removes two toggles and the three-parameter genericity argument.

**Limits.** The audit assumes the earlier local formulas and positive seed product. It establishes neither equidistribution nor uniform constants in the prescribed boxes, and implies no analytic or Selmer vanishing.
