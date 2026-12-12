# C1446 · Explicit fibrations, certified interval, and the exact shape of the remaining constant

11 December 2026 · Lane `clebsch` · Card C1446 (open) · follows `2026-12-11-c1446-correspondence.md`

Tags: **[P]** proved here · **[L]** imported · **[C]** computed, exact (bundle) · **[Ci]** certified
interval · **[N]** numerical only · **[H]** heuristic.

## 0. Verdict

1. **$d_5=16P_0$ is still not proved.** The elliptic parameter of the $\Gamma_0(3)^+$ fibration
   (IV$^*$, IV$^*$, I$_6$ **with 3-torsion**) on $Y=X/S_5$ was not found. A two-step explicit chain
   reaches a fibration IV$^*$, IV$^*$, I$_6$, I$_1$, I$_1$ on $Y$ with the exact 2-form, but its
   Mordell–Weil group has no 3-torsion, so it is not the hypergeometric one (§4).
2. **The remaining constant is now exact (§2).** The candidate is equivalent [P, classical
   identities] to
   $$d_5=\tfrac4{25}\,(3\sqrt3-\sqrt2)\;{}_3F_2\!\Bigl(\tfrac13,\tfrac12,\tfrac23;1,1;\tfrac{12501-4914\sqrt6}{31250}\Bigr)
   =\tfrac4{25}(3\sqrt3-\sqrt2)\,a(e^{-2\pi\sqrt2})^2 ,$$
   and the predicted factorization is
   $$16=\underbrace{10}_{\text{period index}}\times\underbrace{\tfrac{2(3\sqrt3-\sqrt2)}{125}}_{\text{form constant}}
   \times\underbrace{\tfrac{100}{3\sqrt3-\sqrt2}}_{\text{Chowla–Selberg: }a(i\sqrt2)^2/P_0}.$$
   The first and third factors are proved (given the correspondence note's inputs). The second is
   the one number an explicit map must produce: $|\Phi_0|=\frac{2(3\sqrt3-\sqrt2)}{125}\pi^2a(i\sqrt2)^2$
   for the marked torus period of $\omega_Y$.
3. **Astra's factor of two is confirmed [C]** and folded in: $|\Phi_0|=2T$ at $\tau=i\sqrt2$ and
   $4T$ at $\tau=i/\sqrt2$. The two points are Galois conjugate under $\sqrt2\mapsto-\sqrt2$ and the
   predicted constants are conjugate too (§2).
4. **Certified interval [Ci]:** $T\in[0.2990369,\ 0.2991281]$, which contains $\pi^2D/20=0.2991058\ldots$
   and separates $|\Phi_0|=2T$ from $4T$ and any index $m,n$ up to the thousands (§1).
5. **Machine checks [C]:** fibre types of the $u$-fibration, the first 2-neighbour, Shioda's
   $\Gamma_1(8)$ surface (I$_8$, I$_8$, I$_4$, I$_2$, I$_1$, I$_1$) and the Rogers–Wan–Zucker surface
   (I$_4^*$, I$_2^*$, I$_4$, I$_2$) by Tate's table; $\det NS(Y)=-72$ and the root system of the frame
   by PARI (§3).

## 1. Certified interval for $T$ [Ci]

`bundle/certified_T.py` (Arb ball arithmetic through python-flint) integrates form (A$'$) of the
first report, $T=\int_0^{1/16}2K(k)\,db/\sqrt{3125C_+}$, on $[0,\frac1{20}-\epsilon]$ and
$[\frac1{20}+\epsilon,\frac1{16}]$ with $\epsilon=10^{-6}$ and the analytic branch
$\sqrt{\mathrm{disc}}=\pm(1-5u)(9-20u)^{3/2}/8$. The gap is bounded with
$K(m)\le\frac\pi2+\log(4/\sqrt{1-m})$, $1-m\ge s/|\beta|$ and $C_+\ge|\beta|/6250$:

| piece | enclosure |
|---|---|
| $[0,\frac1{20}-\epsilon]$ | $0.19186006359664770\pm3\cdot10^{-18}$ |
| $[\frac1{20}+\epsilon,\frac1{16}]$ | $0.107176906523926802\pm10^{-18}$ |
| gap (upper bound, lower bound 0) | $9.11\cdot10^{-5}$ |
| **$T$** | **$[0.29903697,\ 0.29912807]$** |

The gap bound uses padded endpoint values of $|\beta|$ on an interval of length $2\cdot10^{-6}$; it
is deliberately crude. Relative width $3\cdot10^{-4}$.

## 2. The two CM points, Astra's factor, and the exact target

**Lattice [C, `m3_lattice_check.out`; point raised by Astra, C1445].** In $U\oplus\langle6\rangle$
with $\omega=\Phi_0(\delta'+\tau\gamma-3\tau^2\delta)$:

| $\tau$ | algebraic class $v$ | primitive norm-12 vector | $p_2/\Phi_0$ | consequence of §2 of the correspondence note |
|---|---|---|---|---|
| $i\sqrt2$ | $-6\delta+\delta'$ | $6\delta+\delta'$ | 12 | $\lvert\Phi_0\rvert=2T$ |
| $i/\sqrt2$ | $-3\delta+2\delta'$ | $3\delta+2\delta'$ | 6 | $\lvert\Phi_0\rvert=4T$ |

In both cases $v^2=-12$, $v^\perp=\langle6\rangle\oplus\langle12\rangle$ and $NS(Y)=M_3\oplus\mathbf Zv$
is an orthogonal direct sum ($6\cdot12=72$). So the same K3 carries two inequivalent $M_3$
polarizations, hence two distinct families of $M_3$-type fibrations. The correspondence note's
statement "$\Phi_0=p_2/12$" holds only at $i\sqrt2$. Which point a given IV$^*$, IV$^*$, I$_6$
parameter realizes is read off from $\beta_0$ ($z_0=0.0149$ or $0.785$); the interval of §1
distinguishes the two.

**What the candidate predicts [N, 30 digits; `m3_prediction.out`].**
$$\frac{2T}{\pi^2a(i\sqrt2)^2}=\frac{2(3\sqrt3-\sqrt2)}{125},\qquad
\frac{4T}{\pi^2a(i/\sqrt2)^2}=\frac{2(3\sqrt3+\sqrt2)}{125},$$
the two roots of $390625X^2-5800X+16$ after squaring. Here $a(\tau)=\sum q^{m^2+mn+n^2}$.

**Equivalence of closed forms [P, from classical inputs].** With $x_0=(68-27\sqrt6)/500$,
$k=\sqrt2-1$: $a(i\sqrt2)^4(1+8x_0)=E_4(i\sqrt2)=(2K(k)/\pi)^4(1-k^2k'^2)$ and the radical identity
$\frac4{25}(3\sqrt3-\sqrt2)\sqrt{(1-k^2k'^2)/(1+8x_0)}=\frac{4k}{3}$ (exact: $1-k^2k'^2=15-10\sqrt2$,
$1+8x_0=\frac{36}{500}(29-6\sqrt6)$, $(3\sqrt3-\sqrt2)^2=29-6\sqrt6$, so both squares are $\frac{16}9(3-2\sqrt2)$). Hence
$D=\frac{16k}{3\pi^2}K(k)^2=\frac4{25}(3\sqrt3-\sqrt2)a(i\sqrt2)^2$, and by Clausen
$a(i\sqrt2)^2={}_3F_2(\frac13,\frac12,\frac23;1,1;z_0)$, $z_0=(12501-4914\sqrt6)/31250$. The series
converges like $0.0149^n$. Also $P_0=(3\sqrt3-\sqrt2)a(i\sqrt2)^2/100$.

**So the proof needs exactly this:** an isomorphism $Y\cong\mathcal E_{\beta_0}$ with
$-108\beta_0=z_0$ under which the marked torus period of $\omega_Y=db\wedge dC/y$ is
$\frac{2(3\sqrt3-\sqrt2)}{125}\pi^2a(i\sqrt2)^2$ up to sign. Then $d_5=\frac{20}{\pi^2}T=\frac{10}{\pi^2}|\Phi_0|$.

## 3. The Néron–Severi lattice by machine [C]

`bundle/lattice/nslat.py` builds $NS(Y)$ from the curves of the $u$-fibration (PARI HNF):
$\det=-72$, frame root system $A_5+A_3+E_7+A_2+A_1$ (so $T(Y)=\langle6\rangle\oplus\langle12\rangle$ as
in the correspondence note, now machine-checked).

- **All 2-neighbours of the $u$-frame** (every class of $W/2W$): no frame has the root count of
  $E_6^2A_5$.
- **All 3-neighbours up to the Weyl group** (`nbr3.out`): no $E_6+E_6$ either. But there are classes
  $D=3S+3F+w$ with $w\in3W^*$: isotropic of divisibility 3, with $D^\perp/D$ of determinant 8.
  These are genus-one fibrations on $Y$ **without section** whose Jacobian is the K3 with
  $T=\langle2\rangle\oplus\langle4\rangle$. So $Y$ is a 3-torsor over an elliptic fibration of the
  $\Gamma_1(8)$ = Rogers–Wan–Zucker surface. This is the lattice form of the 3-isogeny of the
  correspondence note, and an alternative concrete route (the Jacobian map multiplies the form
  norm by a computable factor).
- **Restricted breadth-first search** (`bfs_fixed.py`, 2-neighbours orthogonal to a fixed $A_5$):
  finds frames with roots $E_6+E_6+A_5$ two steps away, all with the root lattice saturated
  (`hits_torsion.out`), i.e. without 3-torsion. A run that insists on saturation index 3 was stopped
  by hand after the states listed in `lattice/bfs_fixed_A5.out` (depth up to five) with no hit.

Fibre tables [C, `tate_check.out`]: $u$-fibration III$^*$, I$_6$, I$_4$, I$_3$, I$_2$; first 2-neighbour
II$^*$, IV$^*$, I$_3$, I$_2$, I$_1$; $\Gamma_1(8)$ universal curve I$_8$ ($d=0,1$), I$_4$ ($d=\frac12$),
I$_2$ ($\infty$), I$_1$ ($8d^2-8d+1=0$), which settles the recalled cusp widths; Rogers–Wan–Zucker
I$_4^*$ ($k=-1$), I$_2^*$ ($\infty$), I$_4$ ($k=1$), I$_2$ ($k=0$). The last corrects the positions I
gave by hand in the correspondence note; the multiset, hence $\det T=8$, is unchanged.

## 4. An explicit two-step chain on $Y$ [C]

Model: $y^2=x(x^2+Ax+B)$, $A=-(500u^2-225u+27)/8$, $B=\frac{3125}4u^3(u-\frac14)^2$, with
$x=3125C$, $u=4b$, so $du\wedge dx/y=4\,\omega_Y$.

**Step 1** (class $\Theta_1+2\Theta_2+3\Theta_3+2\Theta_4+\Theta_5+2T+\Xi_0$, a IV$^*$ divisor).
$$t_1=\frac{(u-\frac14)^2/x-\frac{16}{675}}{u-\frac9{20}},\qquad Y_1^2=Q(u;t_1),\qquad du\wedge dx/y=-du\wedge dt_1/Y_1,$$
$Q=(2700t_1u-1215t_1+64)(2278125t_1^2u^3+108000t_1u^2-133650t_1u+21870t_1+1280u-252)/7873200$.
Fibres: III$^*$ ($t_1=0$), I$_4$ ($\frac{16}{135}$), I$_2$ ($\frac2{135}$), I$_1$, IV$^*$ ($\infty$).
Sections: $O=(u_0,0)$ with $u_0=\frac9{20}-\frac{16}{675t_1}$, and $P_\pm=(\frac9{20},\pm\frac{405t_1-16}{180\sqrt3})$.

**Step 2** (class $O+P_++$ three components of I$_4$ $+$ one of I$_2$, an I$_6$ divisor). With
$a=\frac{675}{16}t_1r$, $r=\frac{405t_1-16}{180\sqrt3}$,
$$f=\frac{Y_1+a(u-u_0)}{(u-u_0)(u-\frac9{20})},\qquad
t_2=\frac{f-c(t_1)}{t_1(t_1-\frac{16}{135})(t_1-\frac2{135})},$$
$c$ the quadratic with $c(0)=0$, $c(\frac{16}{135})=\frac{-40\sqrt3+40i}{27}$,
$c(\frac2{135})=\frac{5\sqrt3}{108}$. The level sets are $z^2=Q_4(t_1;t_2)$, a quartic over
$\mathbf Q(\zeta_{12})(t_2)$, and
$$du\wedge dx/y=\pm86400\;dt_2\wedge dt_1/\sqrt{Q_4}.$$
Discriminant in $t_2$ (`hop2_exact.py`): IV$^*$ at $0$ and at
$p=\frac{455625}{448}(-3\sqrt3+i)$, I$_6$ at $\infty$, two I$_1$.

**It is not the $\Gamma_0(3)^+$ fibration.** In the coordinate $t=t_2/(t_2-p)$ the two I$_1$ fibres
have product $(-188-32\sqrt3\,i)/2401\ne1$, whereas $y^2+txy+\beta t^2(t-1)^2y=x^3$ forces product 1.
The lattice agrees: the root lattice $E_6^2A_5$ is saturated in the frame, so the determinant is
$54h$ with a section of height $h=\frac43$ and no torsion. Its rank-19 deformation has $\det T=54$.
[H] That lattice should be $(U\oplus\langle2\rangle)(3)$: the family of K3 surfaces 3-isogenous to
$\mathrm{SI}(E\times E)$, which again points at the $\langle2\rangle\oplus\langle4\rangle$ surface.

How the parameters were found: $t_1$ from the pole divisor (verified by the fibre table); $t_2$
from the local behaviour of $f$ on the I$_4$ and I$_2$ fibres and at $t_1=0$, then confirmed by
exact factorization $N(t_1,m)=t_1^4e^2Q_4$. A first guess for $t_1$ (with $u^3/x$) gave a different
fibration (I$_2^*$, I$_1^*$, I$_6$, I$_2$, I$_1$); it is not used.

## 5. What remains, in order

1. **Locate the 3-torsion fibration.** Two concrete methods:
   - widen the breadth-first search with the saturation test (it found nothing with a fixed $A_5$; try a fixed $E_6$);
   - or split $NS(Y)=v^\perp\oplus\mathbf Zv$ directly: $v=12(O+2F)+12\xi$ with $\xi\in W^*$,
     $\xi^2=-\frac{25}{12}$ (finite enumeration in the dual frame), then search 2-neighbours inside
     $v^\perp$ (rank 17 frames, few classes). The second finds the class but not a short chain
     from the $u$-fibration; an explicit parameter then needs a chain of 2-neighbour steps as in §4.
2. **Compute the parameter and the form** by the method of §4 (each step is a pencil of bisections;
   the form transforms by an explicit constant), bring it to $y^2+txy+\beta t^2(t-1)^2y=x^3$, read
   $\beta_0$ and $\rho$, and compare with §2.
3. **Or use the torsor of §3:** the Jacobian of a divisibility-3 genus-one fibration is the
   Rogers–Wan–Zucker surface, where Theorem 5 of Rogers–Wan–Zucker is already a period evaluation.
4. The normalisation constant of the
   $\Gamma_1(3)$ fibre period.

## 6. Mystery ledger (refreshed after `ej`+`tt`)

1. **Open (central), sharpened.** One algebraic number: the form constant
   $\frac{2(3\sqrt3-\sqrt2)}{125}$ (or its conjugate at the other CM point). Gate: §5 items 1–2.
2. **Settled.** Astra's factor of two; the two CM points are the same K3 with conjugate constants
   (correspondence note Mystery 6).
3. **Settled.** The recalled $\Gamma_1(8)$ fibre types; fibre tables of the model surfaces.
4. **New, explained.** Why $3\sqrt3\pm\sqrt2$: its norm to $\mathbf Q$ is $27-2=25$, matching the
   $5^3$ in the denominator; the 5 of the five-sample problem enters only here.
5. **New, open.** The fibration of §4 has complex ($\mathbf Q(\zeta_{12})$) coefficients because the
   class contains one of two conjugate components. Whether the 3-torsion fibration is defined over
   $\mathbf Q(\sqrt6)$, as $\beta_0$ suggests, is not known.
6. **New, open.** The divisibility-3 isotropic classes: which genus-one fibrations they are
   geometrically, and whether the multiplication-by-3 map to the Jacobian gives the shortest proof.
7. **Unverified:** $T$ of the determinant-54 family.

## 7. Bundle additions and replay

From `notes/C1446/bundle/` (PARI through cypari2 because Ergodis has no HNF or short-vector
kernel; python-flint/Arb for interval arithmetic). Lattice jobs were run one at a time under
`systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=0` with the PARI stack capped in
`nslat.py`; an earlier uncapped parallel run was stopped for memory and is not part of the bundle.

```
uv run --with python-flint python certified_T.py > certified_T.out
uv run --with sympy python tate_check.py > tate_check.out
uv run --with sympy python m3_lattice_check.py > m3_lattice_check.out
uv run --with mpmath python m3_prediction.py > m3_prediction.out
uv run --with sympy python hop_chain.py > hop_chain.out
uv run --with cypari2 python hop2_exact.py > hop2_exact.out
cd lattice
uv run --with cypari2,networkx python nslat.py > nslat.out            # all 2-neighbours, ~1 min
uv run --with cypari2,networkx python nbrp.py 3 > nbr3.out
uv run --with cypari2,networkx python chain_info.py > chain_info.out
uv run --with cypari2,networkx python hits_torsion.py > hits_torsion.out
uv run --with cypari2,networkx python bfs_fixed.py A5 70 > bfs_fixed_A5.out   # long
cd .. && sha256sum -c SHA256SUMS
```
