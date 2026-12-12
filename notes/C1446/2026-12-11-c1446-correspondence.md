# C1446 · Correspondence pass: the cycle is eliminated, the form comparison is located

11 December 2026 · Lane `clebsch` · Card C1446 (open) · follows
`2026-12-11-c1446-conjecture3-followup.md`

Tags: **[P]** proved here · **[L]** imported · **[C]** computed (bundle) · **[H]** heuristic or
hand-derived, not machine-checked · **[C1445]** read-only input from the parallel card.

## 0. Verdict

1. **$d_5=16P_0$ is not proved.** No explicit correspondence with exact pullback of the 2-form was
   completed.
2. **New, proved (given [C1445] and Brandhorst–Hashimoto): the real cycle no longer needs tracking.**
   Because $T(X)=\langle10\rangle\oplus\langle20\rangle$ has rank two and $[M_0]$ is the norm-10
   generator, the Riemann relation gives
   $$d_5=\frac{1}{\pi^2}\Bigl(\int_X\omega_0\wedge\bar\omega_0\Bigr)^{1/2},\qquad\text{equivalently}\qquad
   \int_{\mathbf C^2}\frac{d^2b\,d^2c}{|\Delta(b,c)|}=6\,T^2 .$$
   The second form is checked numerically to $3\cdot10^{-11}$ (§1). So Conjecture 3 is now a statement
   about the $L^2$ norm of one holomorphic 2-form. Any dominant rational map to a surface of known
   volume, with the pullback of the form computed, finishes the proof. No image of a cycle is needed.
3. **The target surface is identified.** $Y=X/S_5$ has $T(Y)=\langle6\rangle\oplus\langle12\rangle$
   (§2). Hence $Y$ is the Shioda–Inose surface of $E_{i\sqrt2}\times E_{3i\sqrt2}$, it is the
   elliptic modular surface of an index-two **noncongruence** subgroup of $\Gamma_1(6)$, and it is
   3-isogenous to the K3 with $T=\langle2\rangle\oplus\langle4\rangle$. That K3 is both Shioda's
   $\Gamma_1(8)$ surface and the Rogers–Wan–Zucker surface (§3). The total degree from $X$ is
   $120\cdot3$. The follow-up's "5-isogenous partner" picture is corrected: the 3 is the norm of
   $1+\sqrt{-2}$, and no elliptic fibration of $Y$ itself is congruence-modular.
4. **A shorter route than $\Gamma_1(8)$ is located (§4).** $Y$ is the member at $\tau=i\sqrt2$ of
   the $\Gamma_0(3)^+$ (lattice $U\oplus\langle6\rangle$) family, whose torus period is
   ${}_3F_2(\tfrac13,\tfrac12,\tfrac23;1,1;z)$ by a one-line residue computation. At the CM point
   $z_0$ is a root of $62500z^2-50004z+729$, inside the disc of convergence. With that fibration made
   explicit on $Y$, the proof closes with a discrete ambiguity $\{\sqrt2/m,\ 1/n\}$ in the period
   index, which a rough certified interval for $d_5$ resolves.
5. **What is missing:** one explicit elliptic parameter on $Y$ (the fibration IV$^*$, IV$^*$,
   I$_6$ with 3-torsion). It is not supported on the curves of the known fibration (§5), so it
   needs a search in the full Néron–Severi lattice followed by a Riemann–Roch computation.

## 1. The volume identity

**Proposition 1 [P, given C1445].** Let $\omega_0$ be C1445's residue on $X$ and $M_0=X(\mathbf R)$.
Then $\bigl(\int_{M_0}\omega_0\bigr)^2=5\int_X\omega_0\wedge\bar\omega_0$, hence
$d_5=\pi^{-2}\|\omega_0\|_{L^2}$.

*Proof.* $[\omega_0]\in T(X)\otimes\mathbf C$. Write $[\omega_0]=x e_1+y e_2$ with $e_1^2=10$,
$e_2^2=20$, $e_1\cdot e_2=0$ [L: Brandhorst–Hashimoto, as quoted in C1445]. Then
$\omega_0^2=0$ gives $10x^2+20y^2=0$, so $|y|^2=|x|^2/2$ and
$\int\omega_0\wedge\bar\omega_0=10|x|^2+20|y|^2=20|x|^2$. By [C1445] $[M_0]=e_1$, so
$\int_{M_0}\omega_0=10x$, which is real. Therefore $(\int_{M_0}\omega_0)^2=100x^2=5\cdot20|x|^2$. The
density formula $d_5=\int_{M_0}\omega_0/(\pi^2\sqrt5)$ [C1445] finishes. ∎

**Corollary 2 [P].** With $T=\iint_{\mathcal P}db\,dc/\sqrt\Delta$ of the first report and
$I_4=\int_{\mathbf C^2}d^2b\,d^2c/|\Delta(b,c)|$, one has $I_4=6T^2$.

*Proof.* The map $X\to\mathbf C^2$, $x\mapsto(e_4,e_5)$ in the chart $w=1$, has degree 120.
Comparing $\int_{M_0}\omega_0=20\sqrt5\,T$ with the 120 chambers over $\mathcal P$ gives
$\omega_0=\frac{\sqrt5}{6}\,\pi^*(db\wedge dc/\sqrt\Delta)$ on $M_0$, hence on $X$. For
$\omega=h\,dz_1\wedge dz_2$ one has $\omega\wedge\bar\omega=4|h|^2dV$. So
$\int_X\omega_0\wedge\bar\omega_0=\frac5{36}\cdot120\cdot4\,I_4=\frac{200}3I_4$. Proposition 1 and
$d_5=20T/\pi^2$ give $400T^2=\frac{200}3I_4$. ∎

**Numerical test [C].** `bundle/volume_check.py` integrates $A(b)=\int d^2c/|\Delta|
=4|\operatorname{Re}(K\bar K')|/(3125|C_+|)$ over the $b$-plane and uses $T=\pi^2D/20$:

| panel order | $I_4$ | $I_4/T^2$ |
|---|---|---|
| 40  | 0.53678589443853 | 5.99999999772 |
| 80  | 0.53678589463987 | 5.99999999997 |
| 160 | 0.53678589463956 | 5.99999999997 |

This uses the candidate value $D$ for $d_5$, so it tests Proposition 1 and the candidate together.
It is an independent confirmation that the real class has norm 10 in a lattice of determinant 200.

**Restated target.** Conjecture 3 $\iff I_4=\frac6{25}\bigl(\int_0^1K(k)\,dk/\sqrt{1+k}\bigr)^2
\iff\|\omega_0\|^2=256\,\pi^4P_0^2$.

For any dominant rational $\Phi:X\dashrightarrow S$ with $\Phi^*\omega_S=r\,\omega_0$,
$\|\omega_0\|^2=\deg\Phi\cdot\|\omega_S\|^2/|r|^2$. So the integer 16 is
$\sqrt{\deg\Phi}\,\|\omega_S\|/(|r|\pi^2P_0)$: (degree) × (form constant) × (norm of the model form),
with no cycle index.

## 2. The quotient $Y=X/S_5$ and its lattice

The invariants of the twisted action in the chart $w=1$ are $b$, $C=c^2$ and $y=cV$ ($V$ the
Vandermonde), so $Y:\ y^2=C(3125C^2+\beta C+\gamma)$. Put $\omega_Y=db\wedge dC/y$. Then
$\pi^*\omega_Y=\frac{12}{\sqrt5}\omega_0$, $2T=\int_{S_R}\omega_Y$ for the doubled region
$S_R=\{0\le b\le\frac1{16},\,0\le C\le C_-\}$, and $\|\omega_Y\|^2=16I_4=96T^2$.

**Fibres [C + H].** In $y^2=x(x^2+Ax+B)$ with $A=-q(u)/8$, $B=3125u^3(4u-1)^2/64$,
$A^2-4B=-(5u-1)^2(20u-9)^3/64$ (`two_neighbor_hop.out`), the fibres are I$_6$, I$_4$, I$_2$, I$_3$
at $u=0,\frac14,\frac15,\frac9{20}$ and III$^*$ at $\infty$ (Euler number 9 and $j(\infty)=1728$,
which excludes I$_3^*$). This settles the first report's Mystery 6 except for a Tate-algorithm
run.

**Mordell–Weil [P].** The rank is 0. The 2-torsion section $T=(0,0)$ meets I$_6$, I$_4$, III$^*$
off the identity component and I$_2$, I$_3$ on it (height $4-\frac32-1-\frac32=0$). A 3-torsion
section would need local contributions summing to 4 from I$_6$ and I$_3$ only, at most
$\frac43+\frac23$. Without 3-torsion the 3-part of the discriminant group stays $(\mathbf Z/3)^2$,
so $T=3T'$ with $\det T'=32/|\mathrm{tors}|^2$. Order 4 would give an even form of determinant 2,
which does not exist. So the group is $\mathbf Z/2$.

**Proposition 3 [P, given the fibre table].** $T(Y)=\langle6\rangle\oplus\langle12\rangle$.

*Proof.* $\det NS=-6\cdot4\cdot2\cdot3\cdot2/4=-72$. The 3-part of the discriminant group is
$(\mathbf Z/3)^2$ (from $A_5$ and $A_2$; the glue is 2-torsion). So $T=3T'$ with $T'$ even positive
of determinant 8, and $T'=\langle2\rangle\oplus\langle4\rangle$ is the only such form. ∎

Consequences:

- Complex conjugation acts on $T(Y)$ by $\pm\operatorname{diag}(1,-1)$, since $\pm e_1,\pm e_2$ are
  the only vectors of norms 6 and 12. With $p_i=\langle e_i,\omega_Y\rangle$ one has
  $p_2=\pm i\sqrt2\,p_1$ and the period group of $\omega_Y$ is
  $\mathbf Zp_1/6+\mathbf Zp_2/12$, with $\|\omega_Y\|^2=|p_1|^2/3=|p_2|^2/6$.
- $\|\omega_Y\|^2=96T^2$ then reads $2T=|p_2|/12$: **$2T$ is the generator of the period group in
  its own real direction.** Any other exactly evaluated period $\Phi$ of $\omega_Y$ on that line
  gives $2T=|\Phi|/n$, and on the other line $2T=\sqrt2\,|\Phi|/(2m)$, with integers $m,n$. This is
  the discrete ambiguity a certified interval can close.
- The Shioda–Mitani pair of $T(Y)$ is $(i\sqrt2,\ 3i\sqrt2)$: $Y=\mathrm{SI}(E\times E_3)$ with
  $E=\mathbf C/\mathbf Z[\sqrt{-2}]$ and $E_3$ of conductor 3 ($j\in\mathbf Q(\sqrt6)$).

## 3. Where $Y$ sits among modular surfaces [P for the lattices, L for uniqueness by $T$]

All identifications below use that a K3 with $\rho=20$ is determined by its oriented $T$
(Shioda–Inose). Fibre tables for the model surfaces are standard or hand-derived [H].

| surface | fibration | torsion | $\det T$ | $T$ |
|---|---|---|---|---|
| $Y$ | III$^*$, I$_6$, I$_4$, I$_3$, I$_2$ | $\mathbf Z/2$ | 72 | $\langle6\rangle\oplus\langle12\rangle$ |
| $S_6$: $\Gamma_1(6)$ surface, double cover branched at the cusps of widths 1, 2 | I$_6^2$, I$_3^2$, I$_4$, I$_2$ | $\mathbf Z/6$ | 72 | $\langle6\rangle\oplus\langle12\rangle$ |
| $Z=S_6/(3\text{-torsion})$ | I$_{12}$, I$_6$, I$_2^2$, I$_1^2$ | $\mathbf Z/6$ | 8 | $\langle2\rangle\oplus\langle4\rangle$ |
| Shioda's $\Gamma_1(8)$ surface | I$_8^2$, I$_4$, I$_2$, I$_1^2$ | $\mathbf Z/8$ | 8 | $\langle2\rangle\oplus\langle4\rangle$ |
| Rogers–Wan–Zucker $z^2=(1+k)(1-t^2)(1-k^2t^2)$ | I$_4^*$, I$_2^*$, I$_4$, I$_2$ | $(\mathbf Z/2)^2$ | 8 | $\langle2\rangle\oplus\langle4\rangle$ |

- The follow-up's Mystery 5 is settled: $T(S_{\Gamma_1(8)})=\langle2\rangle\oplus\langle4\rangle$
  follows from the determinant, since it is the only even positive binary form of determinant 8.
- $Y\cong S_6$, and $Z\cong S_{\Gamma_1(8)}\cong$ the Rogers–Wan–Zucker surface. So
  $X\to Y\cong S_6\to Z$ has degree $120\cdot3$, and Rogers–Wan–Zucker's Theorem 5 is a period
  evaluation on $Z$ in a third fibration.
- The index-two subgroup of $\Gamma_1(6)$ for $S_6$ has cusp widths $2,4,6,6,3,3$. If it were
  congruence its level would be 12, but there is no weight-3 form with CM by $\mathbf Q(\sqrt{-2})$
  on $\Gamma(12)$ [H, sketch: the nebentypus $\chi_{-8}\cdot\eta$ would need conductor dividing
  12, so $\eta$ has conductor 8 and the level acquires a power of 2 beyond what 144 allows; not
  written out]. So it is noncongruence. The same holds for $Z$'s $\Gamma_1(6)$ fibration.
  [H: recalled list of index-24 torsion-free genus-0 congruence groups] Among elliptic modular K3
  surfaces of congruence groups only the $\Gamma_1(8)$ one has CM by $\mathbf Q(\sqrt{-2})$. This
  explains why every fibration found so far is noncongruence (follow-up Mystery 4), and why a direct
  Eichler-integral substitution for $d_5$ cannot exist on $Y$.
- A route through $\Gamma_1(8)$ needs two changes of fibration (on $Y$ to the $\mathbf Z/6$ one, on
  $Z$ to the $\Gamma_1(8)$ or Rogers–Wan–Zucker one) around one explicit 3-isogeny. The form is
  preserved by the isogeny in Weierstrass coordinates, and $\|\cdot\|^2$ divides by 3.

## 4. The hypergeometric route through $\Gamma_0(3)^+$

**The family [P for the period, H for the lattice].** $\mathcal E_\beta:\ y^2+txy+\beta t^2(t-1)^2y=x^3$
has discriminant $\beta^3t^8(t-1)^6\bigl(t-27\beta(t-1)^2\bigr)$: fibres IV$^*$, IV$^*$, I$_6$,
I$_1$, I$_1$ and a 3-torsion section, so $NS\supseteq U\oplus E_6^2\oplus A_5$ with $\mathbf Z/3$
glue, of rank 19 and determinant 6, and $T=U\oplus\langle6\rangle$. The fibre period of
$y^2+a_1xy+a_3y=x^3$ is $\frac{2\pi}{a_1}{}_2F_1(\frac13,\frac23;1;27a_3/a_1^3)$ up to the standard
constant, and on $|t|=1$ with $108|\beta|<1$
$$\oint\frac{dt}{t}\sum_n\frac{(3n)!}{n!^3}\frac{\beta^n(t-1)^{2n}}{t^n}
=2\pi i\sum_n\frac{(3n)!\,(2n)!}{n!^5}(-\beta)^n
=2\pi i\;{}_3F_2\bigl(\tfrac13,\tfrac12,\tfrac23;1,1;-108\beta\bigr)
=2\pi i\;{}_2F_1\bigl(\tfrac13,\tfrac23;1;x\bigr)^2,$$
with $-108\beta=4x(1-x)$ (Clausen plus the quadratic transformation). With $x=c^3/a^3$ in the
Borweins' cubic theta functions this is $a(q)^2$.

**Where $Y$ is [P, lattice].** In $U\oplus\langle6\rangle$ with basis $\delta,\delta',\gamma$
($\delta\cdot\delta'=1$, $\gamma^2=6$) the period is $\Phi_0(\delta'+\tau\gamma-3\tau^2\delta)$.
At $\tau=i\sqrt2$ the algebraic class is $v=-6\delta+\delta'$ ($v^2=-12$) and
$v^\perp=\langle\gamma,\ 6\delta+\delta'\rangle=\langle6\rangle\oplus\langle12\rangle=T(Y)$, with
periods $6i\sqrt2\,\Phi_0$ and $12\Phi_0$. So $Y\cong\mathcal E_{\beta_0}$ for a $\beta_0$ over
$\tau=i\sqrt2$ or $i/\sqrt2$ (both give this lattice; an explicit map decides), and the torus
period $\Phi_0=\langle\delta,\omega\rangle$ is $p_2/12$: the same generator as $2T$ in §2.

**CM data [C, `m3_point.out`].** $j=8000$ gives $(8x^2-8x+27)(1000x^2-272x+1)=0$.
At $\tau=i\sqrt2$: $x_0=(68-27\sqrt6)/500$, and $z_0=4x_0(1-x_0)=0.01485\ldots$ is a root of
$62500z^2-50004z+729$. At $\tau=i/\sqrt2$ one gets the conjugates ($z_0=0.785\ldots$). Both lie in
the disc of convergence. $E_4=a^4(1+8x)$ is confirmed to 40 digits at both points, so
$a(\tau_0)^4=E_4(\tau_0)/(1+8x_0)$ and $E_4(i\sqrt2)=(2K/\pi)^4(1-k^2k'^2)$ at the classical singular
modulus $k=\sqrt2-1$. This is the origin of $K(\sqrt2-1)^2$ in $D$.

**Proof scheme this gives.**

1. Find $t_M\in\mathbf C(Y)$ realizing the fibration IV$^*$, IV$^*$, I$_6$ with 3-torsion, bring it
   to the normal form above, and read off $\beta_0$ and $\rho$ with
   $\omega_Y=\rho\,dt\wedge dx/(2y+txy'+\dots)$. This is finite algebra, checkable by substitution.
2. $\Phi_0=\rho\,(2\pi i)^2\cdot$(constant)$\cdot a(\tau_0)^2$ by the residue computation; decide
   $\tau_0$ by crude bounds on $x_0$.
3. $2T\in\{|\Phi_0|/n,\ \sqrt2|\Phi_0|/(2m)\}$ by §2. A certified interval for $T$ of relative
   width below a few percent (already far exceeded numerically, not yet in interval arithmetic)
   fixes the index.
4. Chowla–Selberg in the classical form $K(\sqrt2-1)$ gives the Gamma value.

Every step tracks the form only. The integer 16 would come out as
$|\rho|\times$(the index $n$ or $m$)$\times$(the algebraic factor $\sqrt{(1-k^2k'^2)/(1+8x_0)}$ and
the constants of steps 2 and 4).

## 5. Explicit fibrations found on $Y$ [C]

Curves used: the components of the fibres of the $u$-fibration, the zero section $O$ and $T$
(`fibration_search.py` lists every affine Dynkin configuration among them).

- **A 2-neighbor step.** $t=x/(u-\frac14)$, $w=u-\frac14$, $\mathsf Y=y/w$:
  $$\mathsf Y^2=t\Bigl[\tfrac{3125}{256}w(4w+1)^3+tA(w+\tfrac14)+t^2w\Bigr],\qquad
  \omega_Y=\pm\,dt\wedge dw/\mathsf Y .$$
  Discriminant $\propto t^8(2t+5)^2(16t-135)^3(432t-3125)$: fibres IV$^*$, I$_2$, I$_3$, I$_1$ and
  II$^*$ at $\infty$, with a section of height 4 (`two_neighbor_hop.out`). Its rank-19 deformation
  has $NS=U\oplus E_8\oplus E_6\oplus A_2\oplus A_1$ and $T=U(3)\oplus\langle2\rangle$, the
  $\Gamma_0(3)$ lattice. It is a quadratic twist at $0,\infty$ of a rational elliptic surface with
  fibres II, IV, I$_3$, I$_2$, I$_1$. No closed period formula was derived for it.
- **Other 2-neighbor fibres seen:** I$_{12}$, I$_3^3$, I$_2$, I$_1$ with $\mathbf Z/3$
  (sections at components 0, 4, 8); IV$^*$, I$_5^*$, I$_3$, I$_2$ (extremal, determinant 72);
  II$^*$, I$_2^*$, I$_3$, I$_2$, I$_1$.
- **Not seen:** the fibre IV$^*$+IV$^*$+I$_6$. On $Y$ that fibration has an extra section of
  height 12, so its fibres are not supported on the listed curves. The only $M_3$-type fibre
  visible is I$_{10}^*$ (with $A_2+A_1$ disjoint), at fibre degree 4.
- **The follow-up's step 1 (torsion test on the cubic pencil) was not run.** It is superseded: by
  §1 no chain needs to close.

## 6. Remaining gaps, in order

1. The elliptic parameter $t_M$ of §4 step 1 (or, alternatively, the two changes of fibration of
   §3). Suggested method: compute $NS(Y)$ from the $u$-fibration, search for a primitive isotropic
   nef class whose orthogonal root system is $E_6^2A_5$, then Riemann–Roch as in Kumar's
   neighbor method. Sage or PARI will be needed for the lattice search; Ergodis has no
   lattice-enumeration kernel.
2. The constant in the fibre-period normalisation of §4 and the identification of the torus class
   $\delta$ with a primitive vector (used only up to the index $n$, which step 3 absorbs).
3. A certified interval for $T$ (interval arithmetic on form (A$'$) of the first report).
4. Machine check of the fibre tables of §3 and a source check of the congruence-group list.
5. Inputs not re-derived: $T(X)$ (Brandhorst–Hashimoto) and $[M_0]=e_1$ (C1445). Corollary 2's
   numerical test supports both.

## 7. Mystery ledger (refreshed after `ej`+`tt`)

1. **Open (central), narrowed.** The 16 is now $\|\omega_0\|/(\pi^2P_0)$, a norm, not a period
   index times a form constant. Gate: §6 item 1.
2. **Settled.** Why no cycle bookkeeping is needed: rank-two $T$ and Proposition 1.
3. **Settled.** Follow-up Mystery 5 ($T$ of the $\Gamma_1(8)$ surface) and first-report Mystery 6
   (fibres of $Y$, up to a Tate run).
4. **Settled in substance.** Follow-up Mystery 4 (all fibrations noncongruence): forced by the CM
   field and the level, §3.
5. **Explained, conditional on §4.** Why $K(\sqrt2-1)^2$: $E_4(i\sqrt2)=a^4(1+8x_0)$ on the
   $\Gamma_0(3)^+$ family.
6. **Open, new.** Two CM points ($i\sqrt2$, $i/\sqrt2$) of the $\Gamma_0(3)^+$ curve carry the same
   $T$. Which one is $Y$, and what the other is as a polarized surface, is undecided.
7. **Open, new.** $I_4=6T^2$ expresses $d_5^2$ as a Petersson-type norm. Whether the full density
   $f_5(t)^2$ has a similar $L^2$ description on $X_t$ (rank-three $T$, so no) or only the centre
   does is a structural question for C1445's lane; logged, not pursued.
8. **Unverified recollections:** cusp widths of $\Gamma_1(8)$, the congruence-group list, the
   normalisation constant of the $\Gamma_1(3)$ fibre period.

## 8. Bundle additions and replay

From `notes/C1446/bundle/`:

```
for n in 40 80 120 160; do uv run --with numpy python volume_check.py $n; done > volume_check.out
uv run --with sympy python two_neighbor_hop.py > two_neighbor_hop.out
uv run --with networkx python fibration_search.py | sort | uniq -c > fibration_search.out
uv run --with mpmath,sympy python m3_point.py > m3_point.out
sha256sum -c SHA256SUMS
```

`volume_check.py` is double precision (limit about $10^{-10}$); it is a test, not a certificate.
Ergodis was not used: complex quadrature, symbolic discriminants and subgraph matching are outside
its kernels. No new literature was fetched; all [L] items are as in the first report plus
Brandhorst–Hashimoto via C1445.
