# C1446 follow-up · Conjecture 3 with absolute bookkeeping: status after the narrowed pass

11 December 2026 · Lane `clebsch` · Card C1446 (open) · follows `2026-12-11-c1446-d5-closed-form.md`

Tags: **[P]** proved here · **[L]** imported · **[C]** computed (bundle) · **[H]** heuristic ·
**[C1445]** read-only input from the parallel card.

## 0. Verdict

1. **Conjecture 3 is not proved.** No comparison that tracks both the differential and the real cycle
   was found. No explicit correspondence with the level-8 side was constructed. The closed form
   $d_5=\Gamma(\frac18)\Gamma(\frac38)/(6\pi\Gamma(\frac58)\Gamma(\frac78))$ is still conditional on it.
2. **The multiplier, stated without normalization artifacts.** Let $P_0=\int_0^\infty f(iy)\,dy=L(f,1)/(2\pi)$,
   the cusp-to-cusp Eichler period of $f=\eta(\tau)^2\eta(2\tau)\eta(4\tau)\eta(8\tau)^2$. Then
   $$\textbf{Conjecture 3}\iff d_5=16\,P_0\iff\int_{M_0}\omega_0=16\,\pi^2\sqrt5\,P_0,$$
   where $M_0$ is the real cycle (primitive, norm 10 in $T(X)=\langle10\rangle\oplus\langle20\rangle$
   [C1445]) and $\omega_0$ is C1445's residue with $f_5(0)=\pi^{-2}5^{-1/2}\int_{M_0}\omega_0$.
   The "1/5" of the first report is an artifact of the normalization $T=\pi^2d_5/20$. The absolute
   target is the integer 16, together with the factors $\pi^2\sqrt5$ that come from the residue and
   the Euclidean volume.
3. **New, proved:** the disk form $d_5=\frac{2}{3\pi^2}\iint_{c^2+d^2<1,\ |G|>|H|}\frac{dc\,dd}{\sqrt{G^2-H^2}}$
   with two explicit cubics $G,H$ (§2). Through it, the Nikulin quotient of $X$ by the double transposition
   $(12)(34)$ is a quadratic base change of an explicit rational elliptic surface, a cubic pencil with
   nine real base points (§3).
4. **Inputs used and not re-derived [C1445]:**
   - the proof of the §3.3 moment recurrence for all $k$, its minimal width, and the absolute-moment
     identity: `notes/C1445/2026-12-11-moment-order-and-five.md`, commit a66a80a7b;
   - the symmetric square and the discriminant-10 Shimura equation, with $z=9/(10w)$ and the centre at
     CM discriminant $-8$: `notes/C1445/2026-12-11-full-distribution.md` §§7–7.1;
   - the primitive norm-10 real cycle: `notes/C1445/five-sample-geometry.md`.

   The moment and ODE successor that the first report proposed is withdrawn.

## 1. Bookkeeping of the target [P]

The first report gives $D=8L(f,1)/\pi$ (from Rogers–Wan–Zucker Theorem 5 plus the functional
equation). So $D=16\cdot L(f,1)/(2\pi)=16P_0$. Also $P_0=-i\int_0^{i\infty}f(\tau)\,d\tau$ is a period
of $f(\tau)\,d\tau\wedge dz$ on Shioda's elliptic modular surface over the cusp-to-cusp cycle.

C1445's normalization $f_5(0)=\pi^{-2}5^{-1/2}\int_{M_0}\omega_0$ gives the second equivalence. In the
other normalizations used so far:

| quantity | relation to $d_5$ | conjectured value |
|---|---|---|
| $T$ (first report, discriminant fibration) | $d_5=20T/\pi^2$ | $T=\frac15\int_0^1K(k)\,dk/\sqrt{1+k}$ |
| $J_2$ (disk form, §2) | $d_5=2J_2/(3\pi^2)$ | $J_2=6\int_0^1K(k)\,dk/\sqrt{1+k}$ |
| $\int_{M_0}\omega_0$ (C1445) | $d_5=\int_{M_0}\omega_0/(\pi^2\sqrt5)$ | $16\pi^2\sqrt5\,P_0$ |

Every rational in this table is fixed by elementary changes of variables except one: the 16 (or
$\frac15$, or 6) itself.

## 2. The disk form [P, numerically replayed]

Use the orthonormal coordinates on $H_5$
$$a=\tfrac{x_1-x_2}{\sqrt2},\quad b=\tfrac{x_3-x_4}{\sqrt2},\quad c=\tfrac{x_1+x_2-x_3-x_4}2,\quad
d=\tfrac{x_1+x_2+x_3+x_4-4x_5}{\sqrt{20}}.$$
Then $p_3=\frac{3}{2\sqrt5}\bigl[\sqrt5\,c(a^2-b^2)+d(a^2+b^2+c^2-d^2)\bigr]$. This is a direct
expansion: $y_1^3+y_2^3=2m^3+3ma^2$ with $m=c/2+d/\sqrt{20}$, and similarly for $y_3,y_4$.

On $S^3$ write $a+ib=re^{i\varphi}$ with $r^2=1-c^2-d^2$. The Hopf-type coordinates $(c,d,\varphi)$
carry the measure $dc\,dd\,d\varphi$. On the sphere
$$\tfrac{2\sqrt5}{3}p_3=G\cos2\varphi+H,\qquad G=\sqrt5\,c(1-c^2-d^2),\quad H=d(1-2d^2).$$
For $|H|<|G|$ the equation $\cos2\varphi=-H/G$ has four solutions, each with
$|\partial_\varphi|=2\sqrt{G^2-H^2}$. Therefore
$$2\pi^2p_5(0)=\int_{S^3}\delta(p_3)=\frac{2\sqrt5}{3}\iint\frac{4\,dc\,dd}{2\sqrt{G^2-H^2}}$$
and $d_5=p_5(0)/\sqrt5=\frac{2}{3\pi^2}J_2$.

`bundle/disk_check.py` replays this by a fourth independent method, with no elliptic functions. It
agrees with $D$ to $2\cdot10^{-6}$ (quadrature-limited, because the integrand has logarithmic edges
at $c$ with $-640c^6+1000c^4-355c^2+8=0$). It also confirms $J_2=6\int_0^1K/\sqrt{1+k}$ to the same
accuracy.

## 3. The cubic-pencil structure [P for the algebra, C for the invariants]

The involution $\nu=(12)(34)$ is $\varphi\mapsto\varphi+\pi$, which is symplectic on $X$. Its quotient
is the double plane $M^2=G^2-H^2=(G-H)(G+H)$, a double cover of $\mathbf P^2_{c:d:w}$ branched along
two cubics. Put $\mu=G/H$. On the cubic $E_\mu=\{G=\mu H\}$ one has $M=\pm H\sqrt{\mu^2-1}$, so:

- The quotient is the base change of the rational elliptic surface $S=\{G-\mu H=0\}\to\mathbf P^1_\mu$
  along $\mu=\frac12(s+s^{-1})$, branched over the smooth fibres $\mu=\pm1$.
- The nine base points $(0,0)$, $(0,\pm\frac1{\sqrt2})$, $(\pm1,0)$, $(\pm\frac1{\sqrt2},\pm\frac1{\sqrt2})$
  are all real.
- Since $dc\wedge dd=-H\,d\mu\wedge\omega_\mu$ with $\omega_\mu=dc/\partial_d(G-\mu H)$,
  $$J_2=\int_{|\mu|>1}\frac{d\mu}{\sqrt{\mu^2-1}}\int_{E_\mu(\mathbf R)\cap\{c^2+d^2<1\}}|\omega_\mu|
  =\int\frac{ds}{s}\,\Pi\bigl(\mu(s)\bigr).$$

**Invariants [C, SymPy].** Project $E_\mu$ from $(0,0)$. This gives
$y^2=(\mu m-\sqrt5)(2\mu m^3-\sqrt5m^2-\sqrt5)$, with
$$j(E_\mu)=-\frac{40000\,(3\mu^2+1)^3}{\mu^2(\mu^2-5)^2(27\mu^2+5)},\qquad
\operatorname{disc}\propto\mu^2(\mu^2-5)^2(27\mu^2+5).$$

- Sending the rational root to infinity gives the Weierstrass cubic $(\nu-5)x^3-20x^2-25x-10$ in
  $\nu=\mu^2$, up to a constant twist.
- The singular fibres are $I_2$ at $0$ and at $\pm\sqrt5$, $I_1$ at $\pm i\sqrt{5/27}$, and type IV
  at $\infty$ (Euler number 12).
- As a function of $\nu$, $j$ has degree 4 with cusp widths $\{1,2,1\}$. Level 2 would force the index
  to divide 6, so this projective monodromy is noncongruence. That is the same obstruction the first
  report met for the discriminant fibration.

**What blocks the period evaluation.** The fibre chain is the arc of $E_\mu(\mathbf R)$ inside the
disk, which runs between base points: sections of $S$. So $\Pi(\mu)$ is an incomplete elliptic
integral, and becomes a rational multiple of a complete period only if the differences of the base-point
sections are torsion. This was not checked, and it is the next concrete test (§5, step 1).

## 4. Lattice heuristic for where the integers come from [H]

- $T(X)=\langle10\rangle\oplus\langle20\rangle=(\langle2\rangle\oplus\langle4\rangle)(5)$.
- The Shioda–Mitani pair of $T(X)$ is $\tau_1=i\sqrt2$, $\tau_2=5i\sqrt2$: $E_1$ has CM by
  $\mathbf Z[\sqrt{-2}]$ and $j=8000$, and $E_2$ has CM by the conductor-5 order, with class number 6,
  so $j(E_2)\notin\mathbf Q$.
- Recalled and not checked: $\langle2\rangle\oplus\langle4\rangle$ is the transcendental lattice of
  Shioda's elliptic modular surface for $\Gamma_1(8)$. Its form is $f\,d\tau\wedge dz$, and its real
  periods are integer multiples of $P_0$.

Under that recollection, $X$ is a "5-isogenous" partner of the $\Gamma_1(8)$ modular surface. A
correspondence realizing $T(X)\cong T(S_{\Gamma_1(8)})(5)$ would carry $M_0$ to an integral class and
$\omega_0$ to an algebraic multiple of $f\,d\tau\wedge dz$. The 16 would then be the product of that
multiple and the cycle index, after the $\pi^2\sqrt5$ normalization. This is a structural guess, not
a computation.

Numerics cannot replace it. The 100-digit agreement singles out $f$ among its quadratic twists only
heuristically.

## 5. Precise list of what remains

1. **Torsion test.** Compute the Mordell–Weil group of $S$ (rank 3 expected from $A_2+3A_1$). Decide
   whether the arcs of $E_\mu(\mathbf R)\cap$disk close up as integral fibre cycles modulo torsion.
   If they do, $J_2$ becomes a single integral of a complete period over the $s$-line.
2. **Correspondence.** Construct an explicit dominant rational map or correspondence $\Phi$ between $X$
   (or the double plane $M^2=G^2-H^2$) and either Shioda's $\Gamma_1(8)$ surface or
   $\operatorname{Km}(E_1\times E_2)$. Compute $\Phi^*$ of the form exactly, with all powers of 2, $\pi$
   and $\sqrt5$.
3. **Cycle image.** Compute $\Phi_*[M_0]$ in the target's $H_2$ and its pairing with the target form,
   giving an integer times $P_0$.
4. **Certified interval.** Only if steps 2–3 leave a finite ambiguity (for example a power of 2 from
   the degree of $\Phi$), close it with a certified interval for $d_5$ in the style of
   `papers/skewness-k3/bounds.tex`. The existing $10^{-100}$ agreement is far more than any such gap
   needs, but it is not certified.

## 6. Mystery ledger (refreshed)

1. **Open (central).** The integer 16 in $d_5=16P_0$. Gate: steps 2–3 of §5.
2. **Settled.** The "1/5" was an artifact of normalization (§1). The first report's Mystery 1 is
   restated as item 1 here.
3. **Settled by C1445.** The moment recurrence, the order-3 ODE and the absolute-moment identity (the
   first report's Mystery 5).
4. **Open.** Both natural fibrations found so far (the discriminant one and the cubic pencil) have
   noncongruence $j$-maps. Is there a congruence fibration on $X$ or its Nikulin quotients? Gate:
   Kneser–Nishiyama enumeration for the extremal quotient $Y$.
5. **Open.** The recalled $T(S_{\Gamma_1(8)})=\langle2\rangle\oplus\langle4\rangle$ needs a source
   check before §4 is used for anything.

## 7. Bundle addition

`bundle/disk_check.py` → `bundle/disk_check.out`
(`uv run --with mpmath python disk_check.py > disk_check.out`, about 10 minutes). `bundle/pencil_invariants.py` → `bundle/pencil_invariants.out`
(`uv run --with sympy python pencil_invariants.py > pencil_invariants.out`) gives the discriminant,
$j(\mu)$, the Weierstrass cubic and the double-root locus of §3. `SHA256SUMS` was regenerated.
