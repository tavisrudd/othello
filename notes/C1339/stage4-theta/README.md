# Stage 4a. The repeated Fano sum and the diagonal heights

**Proved from the cited geometric inputs.** For either marked cubic, the
generic sum of two Fano points in its intermediate Jacobian has two
ordered preimages. The reduced sum divisor has class \(3\theta\) and
Gauss degree 216. Each diagonal height reduces to an ambient logarithmic
mean and Néron–Tate terms. Both Abel–Jacobi-kernel corrections vanish
as heights by algebraic equivalence and correspondence adjunction.

## The generic fibre

At a skew pair the Fano tangent bundle theorem gives an addition
differential of rank four. Its image is the linear span of the two
lines under the projective tangent identification
\(X\subset\mathbf P(T_0J)\). The locus of intersecting pairs has
dimension at most three, so its image misses the general point of
\(D_+=F+F\). Consequently every preimage of a general smooth image
point gives a skew pair in its one tangent hyperplane. A general
hyperplane cuts a smooth cubic surface, and its 216 unordered skew
pairs form a finite étale cover with the action of \(W(E_6)\) on
the 27 lines. Equality of sums on this generic cover is a
monodromy-invariant equivalence relation. The cover before taking
unordered pairs maps onto the open of skew pairs in \(F^2\)
whose span cuts a smooth section. Thus the generic scheme fibres
of addition in characteristic zero are reduced and their block
sizes in the unordered cover are \(d_+/2\).
[Krämer, Theorem 9(2) and proof](https://arxiv.org/pdf/1501.00226v2)

The classical difference theorem gives
\(m_*(F\times(-F))=6\Theta\), with \(\Theta\) the distinguished
principal theta divisor. Inversion preserves the class of \(F\),
so \(d_+[D_+]=6\theta\). The principal class is primitive and
swapping the summands acts freely on the generic fibre. Hence
\(d_+\) is two or six, with unordered blocks of size one or three.
[Clemens–Griffiths, §13, as applied by Schreieder, Remark 23](https://www.math.uni-bonn.de/people/schreied/PropP.pdf#page=20)

**Native exact replay.** The stabilizer of one unordered skew pair
has orbit sizes \(1,5,10,10,20,20,20,30,40,60\). The block containing
that pair is a union of these orbits and cannot have size three.

**Independent check.** In the blowup basis \(h,e_1,\ldots,e_6\), fix
\(\{e_1,e_2\}\). Suppose its block has two other pairs. Permutations
of \(e_3,\ldots,e_6\) preserve the block, and their alternating
subgroup \(A_4\) fixes each other pair. Since \(A_4\) has no quotient
of order two, it fixes both lines of each pair individually. The
fixed classes are \(e_1,e_2,h-e_1-e_2,c_1,c_2\), with
\(c_i=2h-\sum_{j\ne i}e_j\). The line \(h-e_1-e_2\) meets all four
others in this list. Each other possible skew pair therefore
contains \(c_1\) or \(c_2\). Reflection in \(h-e_3-e_4-e_5\) fixes
the anchor and sends \(c_1,c_2\) to \(h-e_2-e_6,h-e_1-e_6\),
respectively, which are outside the fixed classes. This rules out
the block independently.

Thus \(d_+=2\), \(k=6/d_+=3\), and the Gauss fibre of the reduced
divisor has 216 distinct sums. The class \(3\theta\) determines the
numerical polarization. The line bundle of \(D_+\) can differ from
\(L^{\otimes3}\) by a class in \(\operatorname{Pic}^0(J)\).

## The theta ratio and its height

Let \(K=\mathbf Q(\sqrt{-11})\). For each positive marking let
\(F\subset J\) be the actual based Fano image and \(\bar L\) the
rigidified symmetric canonical theta bundle. Use \(h\) for the
Stage 1 Beilinson–Bloch pairing divided by \([K:\mathbf Q]\),
with its usual Chow-correspondence adjunction. Write \(W=(F-[-1]_*F)/2\).
Use \(L\) also for multiplication by the first Chern class, and
take the grade-one Lefschetz decomposition in rational Chow groups
\[
  x=W_{(1)}=x_0+Lx_1+L^2x_2,\qquad
  x_0\in P^3_{(1)},\quad x_1\in P^2_{(1)},\quad x_2\in P^1_{(1)}.
\]
The actual divisor cycle
\(S=m_*(F\times(F-[-1]_*F))=2D_+-6\Theta\) has trivial Chern class.
Its bundle lies in \(\operatorname{Pic}^0\). With
\(\iota=[-1]\) there is \(f\in K(J)^\times\) with
\[
 \operatorname{div}(f)=S+\iota^*S=2D_++2\iota^*D_+-12\Theta .
\]
Inversion sends the bundle of \(S\) to its inverse, and geometric
principality descends by Hilbert 90. The function is the ratio
of the squared sections for \(D_+\) and its inverse to the
twelfth power of the theta section, after trivializing the
resulting bundle. Put
\[
 M=\sum_v \frac{[K_v:\mathbf Q_{v|\mathbf Q}]}{[K:\mathbf Q]}
       \int\log|f|_v\,d\mu_{L,v},\qquad
 \mu_{L,v}=c_1(\bar L)_v^5/5!.
\]
This is a probability measure. The product formula removes the
scalar on \(f\), and height induction and inversion give
\(I=\widehat{\deg}(\bar L^5\mid S)/(5![K:\mathbf Q])=M/2\).
[Gubler–Hertel, Theorem 1.4.3](https://arxiv.org/pdf/1512.06574v2#page=15)

Write \(P=p_1^*\bar L+p_2^*\bar L\), \(Q=m^*\bar L-P\),
\(b_1=h(Lx_1,Lx_1)\), and \(b_2=h(L^2x_2,L^2x_2)\).
Expanding the signed pushforward gives
\(2Q^5+20P^2Q^3+10P^4Q\) on \(F\times F\).
Oddness in each factor permits replacing both copies of \(F\)
by \(W\).

For a term \(\bar L_1^a\bar L_2^b Q^k\), where \(a+b+k=5\),
use symmetry to take \(a\ge b\). Its heavy-leg Fourier pushforward
is
\[
  \widehat U_{a,k}
  ={p_2}_*\bigl(\bar L_1^a Q^k\mid W\times J\bigr)/k!.
\]
This particular adelic lift is admissible. At infinity the
first-factor differential degree is \(2a+k\ge5>4\), so its
curvature is zero. At a finite place use Gu's nef-model estimate
on \(F\times J\) and its inversion translate, with the extra
nef factors \(\bar L_1^a\). In the signed expansion of \(Q^k\)
via the two nef bundles \(n\bar L_1+n^{-1}\bar L_2\pm Q\),
omit the signs to bound its numerical norm on each special
component. The resulting bound is a generic intersection of
\(L_1^a(n L_1+n^{-1}L_2)^k\) with fixed ample test powers.
Only powers \(L_1^{a+j}\) with \(a+j\le2\) contribute.
Their powers of \(n\) are \(2j-k\le 4-2a-k<0\).
Gu's limiting argument therefore gives numerical
triviality on each special component. An empty sum gives
zero when \(a>2\).

By the arithmetic projection formula the monomial pairs
\(\widehat U_{a,k}\) against the lift
\(\bar L^b\cdot\mathcal W\). Since \(\widehat U_{a,k}\)
is admissible, replacing that lift by an admissible one of
\(L^bW\) leaves the pairing unchanged. The difference is in
the kernel of restriction to generic Chow, generated by
vertical and archimedean terms, which are orthogonal to
\(\widehat U_{a,k}\) by admissibility. The generic class of
\(\widehat U_{a,k}\) is the Fourier transform of the grade
\(1+a-b\) part of \(L^aW\). Height functoriality forces the
partner's grade to be \(1+b-a\). This grade is negative for
uneven splits and vanishes by Fourier inversion in
codimension three, with multiplication by \(L^b\) preserving
the grade. This justifies the vanishing at the arithmetic
level.

For the balanced term \(a=b\), Gu's Fourier self-height
has the sign \((-1)^{2-a}\), since \(L^aW\) has dimension
\(2-a\). Thus the coefficient of \(H_{\mathcal F}(Lx)\)
is negative. Together with the binomial and factorial
coefficients this gives
\[
\begin{aligned}
 I &=2H_{\mathcal F}(x)-2H_{\mathcal F}(Lx)
                         +\tfrac12 H_{\mathcal F}(L^2x),\\
 H_{\mathcal F}(x)&=-h(x_0,x_0)+b_1-b_2,\\
 H_{\mathcal F}(Lx)&=2b_1-6b_2,\qquad
 H_{\mathcal F}(L^2x)=-24b_2,\\
 I&=-2h(x_0,x_0)-2b_1-2b_2 .
\end{aligned}
\]
Proposition 5.3 uses \(h^0(L)=1\) and \(q=3,4,5\). The
inverse Lefschetz maps for \(q=4,5\) and the signs
\((-1)^q\) enter. With \(T=\operatorname{alb}(L^2W)\),
the canonical Poincaré biextension for degree-zero
zero-cycles gives \(H_{\mathcal F}(L^2x)=2\widehat h_L(T)\).
Hence \(b_2=-\widehat h_L(T)/12\).
[Gu, Theorems 1.3, 3.5, and 4.1, Example 1.4, and Propositions 5.2–5.3](https://arxiv.org/html/2609.33223v2)

## Correction terms and the paper cycles

**The \(LP^3\) height vanishes by adjunction.** The proof of
Collino–Naranjo–Pirola Proposition 5.4 gives that \(LW\) is
algebraically trivial. The restrictions of \(\Theta\) to
\(F\) and twice the incidence curve are homologous divisors
on \(F\), and the incidence Prym curve and its inverse are
translates. The same proposition gives the vanishing of the
primitive degree-three normal function. The Chow grade and
Lefschetz correspondences therefore give \(L^2x_1\) algebraically
trivial with zero Abel–Jacobi image. After a finite extension,
an algebraically trivial rational class is a sum of images
of degree-zero curve divisors under correspondences. If a
partner class has rationally zero Abel–Jacobi image, its
transpose images on those curves vanish in their rational
Picard groups by Abel's theorem. Apply this to
\(h(x_1,L^2x_1)=b_1\), using the algebraic triviality of
\(L^2x_1\) and the vanishing of the primitive degree-three
Abel–Jacobi image of \(x_1\). This uses height adjunction
and does not require \(x_1=0\) in rational Chow.
[Collino–Naranjo–Pirola, Proposition 5.4 and proof](https://arxiv.org/pdf/1109.1456v3#page=14)

Let \(u:J\to E^5\) be the star isogeny including its elliptic
transport, and \(p=u^*\Pi u_*/\deg u\) the self-adjoint projector
to the \(\operatorname{Sym}^5 h^1(E)\) type. The primitive part
has the orthogonal splitting
\[
 x_0=p x+e+r ,
\]
with \(e\) of \(h^1(E)(-2)\) type and \(r\) of
\(\operatorname{Sym}^3 h^1(E)(-1)\) type. These splits are
given by rational Chow correspondences via the isogeny,
elliptic Chow Künneth projectors and the tensor projectors for
elliptic \(h^1\). The exterior pairing on elliptic \(h^1\) is
the Tate motive and gives the Cauchy decomposition of
\(\Lambda^5(V\otimes h^1(E))\), with \(V\) the multiplicity
space. Duality pairs equal types. The \(\operatorname{Sym}^5\)
type occurs once and cup product by theta lands in types with
an additional exterior pairing, so \(p\) is primitive and
kills the lower Lefschetz summands.

**Point corrections.** Choose rational Chow-motive coordinates
on the copies of \(h^1(E)(-2)\) in the primitive summand.
Write \(\psi_a\) for insertion, \(\phi_a\) for the dual
projection, and set \(P_a=\phi_a(x_0)\in E(K)_\mathbf Q\).
Let \(G_{ab}=\psi_a^t\psi_b\) on \(h^1(E)\), a rational
scalar because \(E\) has no complex multiplication. With
\(\langle P,Q\rangle_E=\widehat h_E(P+Q)-\widehat h_E(P)
-\widehat h_E(Q)\), adjunction and the elliptic sign give
\(h(e,e)=-\sum_{a,b}G_{ab}\langle P_a,P_b\rangle_E\).
The point \(u(T)\) computes the other quadratic height, with
the form of \(L\) transported through \(u\). Both reduce to
rank-one regulators, since \(E(K)_\mathbf Q\) splits orthogonally
into the rational points of \(E\) and its \(-11\) twist.
This does not determine the points or imply their vanishing.
[LMFDB 176.a1](https://www.lmfdb.org/EllipticCurve/Q/176c2/)
[LMFDB 1936.c1](https://www.lmfdb.org/EllipticCurve/Q/1936.c1/)

**The primitive Abel–Jacobi-kernel height also vanishes.**
The primitive degree-five normal function of \(F\) is independent
of the base translation, so its image is fixed by the linear
\(A_5\) action. The multiplicity space of
\(\operatorname{Sym}^3 h^1(E)(-1)\) in degree five is
\(S_{(2,1,1,1)}V=\det(V)\otimes\mathfrak{sl}(V)\), by decomposing
\(V\otimes\Lambda^4V\). The determinant is trivial and \(V\) is
absolutely irreducible on \(A_5\), so this multiplicity space
has no invariants. This proves \(\operatorname{AJ}(r)=0\) rationally.

The same multiplicity argument takes place in rational Chow
motives: \(A_5\) acts on the ordinary multiplicity space \(V\),
and its average kills \(S_{(2,1,1,1)}V\) before realization.
Let \(e_{A_5}\) be the linear group average on \(J\). For every
\(g\) in the group, \(g_*F\) is a translate of \(F\), since the
original action on the based image is affine. Thus
\((1-e_{A_5})W\) is algebraically trivial. The grade-one and
Lefschetz projectors commute with the group action because the
linear automorphisms preserve the symmetric theta class.
Applying them and the \(\operatorname{Sym}^3\) projector shows
that \(r\) is algebraically trivial, as the average vanishes
on its isotypic component. Curve adjunction, as for \(b_1\),
now gives \(h(r,r)=0\). Bloch–Beilinson injectivity would
give vanishing in rational Chow, which the height identity
does not require.
[Collino–Naranjo–Pirola, Propositions 5.2 and 5.4](https://arxiv.org/pdf/1109.1456v3#page=13)

For either individual marking the formula is
\[
 h(p x,p x)=-\frac{M}{4}
       +\frac{1}{12}\widehat h_L(T)
       +\sum_{a,b}G_{ab}\langle P_a,P_b\rangle_E .
\]
With positive-sign marking collapse from Stage 4a item 1,
each Paper B half-trace of the full projected difference is
\(2u_*p x\). Its diagonal height is \(4\deg(u)\) times the
display by isogeny adjunction. This uses the theta polarization
on \(J\) and does not identify it with the transported product
polarization.

The remaining ambient archimedean quantity for each diagonal
is the Haar mean of \(\log|f|\) on its complex intermediate
Jacobian. Its finite terms use the same globally normalized
ratio. A normalized evaluable section and the correction
points still need construction. This ratio differs from the
one for the signed projector formula on \(E^5\).

## Replay and closeout

From the Othello root run the replay inside the pinned shell.

    nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-theta/replay.sh

The checker uses Rust 1.95.0 and the native Ergodis debug library
named in the wrapper. Set `ERGODIS_RLIB` to override it with a
matching build. It enumerates the 51,840 permutations generated
by six Picard reflections. It checks transitivity by orbit–
stabilizer and checks the orbit partition by an incidence rank
over \(\mathbf F_7\). A star connects the first vertex of each
orbit to the others. The incidence rank in any characteristic
equals the number of vertices less the number of components.
The proof takes the classical line model and Krämer's monodromy
theorem as inputs. It counts the Gauss fibre geometrically in
characteristic zero and uses a finite field for the rank check.
The separate [finite fibres replay](../stage4-sum-fibres/README.md) counts rational representations inside six specified hyperplane sections. Those controls complement the geometric degree proof.

| Question | Status |
|---|---|
| Could the sum have degree three after dividing by swap? | The reflection argument and exact stabilizer orbits exclude it. |
| Does the Lefschetz \(LP^3\) height need Bloch–Beilinson? | The incidence-curve calculation and height adjunction already give zero. |
| Does the primitive Abel–Jacobi-kernel height need Bloch–Beilinson? | No. The linear group average proves algebraic triviality, so curve adjunction gives zero. Its rational Chow vanishing remains open. |
| Can the ratio and its corrections be evaluated? | The divisor and formula are specified. The normalized theta section and correction points remain to be constructed. |
