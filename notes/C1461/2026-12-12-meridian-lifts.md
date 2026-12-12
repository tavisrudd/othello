# C1461 · Lift the meridians before reducing the lattice

12 December 2026. Private. Use odd $n\ge3$, unit powers, dimension two, positive masses with all subset sums distinct. Use the integral notation of `../C1459/2026-12-12-congruence.md` §§1–2 and the identification $x\mapsto 2\pi i\int_x\eta_s$ of `../C1460/2026-12-12-discrete-translations.md`. The full closed lattice is $\Lambda$. The orbit lattice $L$ is spanned by the $v_a=V^a u$, $u=\delta$, with $V_i$ the positive turns of the squared masses, $U=\prod V_i$ the positive turn in $1/s$. Write $T_v x=x+v(v,x)$, taking inverse meridians when necessary. Use left operators and write an affine element as $(g,c)$ acting by $x\mapsto gx+c$. We seek the lattice $K$ of shifts with linear part the identity. These statements use the C1458 geometry and C1459 closed results, without any uncut family in the mass variables.

**Marking.** Set $a=(\sum m_i)^2$, take $s_0=R^2>a$ on the upper bank and use residue denominator $S-s$. With the positive coarea orientation,
\[
 I(s)=\int_a^\infty h(t)\frac{dt}{t-s},\qquad I_+(s)-I_-(s)=2\pi i h(s).
\]
For the jump, subtract $h(s)$ locally and integrate the constant term on the two lips. Thus the physical direction in function coordinates is $2\pi i\int_\delta\eta_s$ with no extra factor of $s$. A positive turn of $1/s$ is clockwise in $s$. With left actions composition is $(g,c)(h,d)=(gh,c+gd)$.

## The actual generators

Take the base point $s_0=R^2$ with $R>\sum m_i$. Choose the germ $I$ continued to the upper bank of the physical slit. There are lifts
\[
      (T_u,\epsilon u),\qquad (T_{v_a},0)\quad
              (a\in\{0,1\}^n,\ 0<|a|<n),\qquad
      \widehat U=(U,\epsilon' Uu)
\]
where $\epsilon,\epsilon'\in\{\pm1\}$. Together they generate the affine image. In particular $K\subset L$. Conjugating the first generator by $\widehat U$ gives $(T_{Uu},\epsilon Uu)$.

To see the zero columns, move the masses in a subset $S$ by $m_i\mapsto e^{i\phi}m_i$ for $0\le\phi\le\pi$. This is a closed loop of squared masses. In the $r=\sqrt s$ plane the moving punctures other than zero are signed sums $A'+e^{i\phi}B'$ of the unrotated and rotated groups. The marked puncture is $r_*=A+e^{i\phi}B$ with every sign positive. The punctures remain distinct and nonzero. At the endpoints use subset-sum distinctness. In between, real linear independence of $1,e^{i\phi}$ reduces collisions to equal signed sums within each group, again impossible.

At each angle reach $r_*$ by going from $R$ vertically up to height $H>\sum m_i$, horizontally to the real part of $r_*$, then vertically down. No other puncture can intervene since the marked one has largest imaginary part, possibly tied. Close a small meridian and return. Squaring these based paths gives a continuous transport of meridians of the momentum plane. At the start this is the ordinary physical meridian. At the end the stem lies in the upper half of the $r$ plane except at its ends. Its square reaches $(A-B)^2$ without crossing the positive slit after departure. This remains true when $A-B<0$, because a purely imaginary $r$ squares to a negative real number. For a nonempty proper subset the endpoint lies strictly below the physical threshold. The positive integral is holomorphic there and along the projected stem, so the transported meridian fixes $I$.

In the closed family the transport at the fixed base point is $V^{\mathbf1_S}$, by the small parameter chamber and the section argument of C1458 Lemma `lem:fibre`. Thus the final linear meridian is the conjugate by this operator. This argument transports only closed cycles. It determines the uncut column separately on the final stem. At the physical threshold the column is $\pm u$ by the C1460 jump calculation. A clockwise circle in $s$ from the upper germ crosses the slit immediately and returns from above. The single jump is transported around that circle, giving $\pm Uu$ (equivalently base just above the slit and take the limiting stem). The linear part is $U$.

Taking just the positive real $A-B$ already gives every finite nonzero puncture. Upper access to those positive $r$ points can be deformed into the first quadrant and gives the standard upper stems in $s$. These meridians together with the circle at infinity generate, since the sole remaining finite puncture is zero. Consequently all shifts lie in $L$, which is stable by the linear generators. The conjugation assertion follows from $(1-T_{Uu})Uu=0$.

## Three edges

**The exact answer is $K=L=\mathbb Zu+\mathbb Z(2\gamma)$, of index two in $\Lambda$.** In C1459 §7 choose $b=2\gamma$ so that $v_a=u+|a|b$ on binary strings. The two zero-column directions $u+b,u+2b$ pair to $\pm2$. Conjugating the latter transvection by the former or its inverse supplies a zero-column transvection along $u$ since $2(u+b)-(u+2b)=u$. Comparison with the physical lift gives a pure shift by $u$. Its $U$-translate supplies $3b$ after subtracting $u$, and the transvection along $u+b$ supplies $2b$ after subtracting a multiple of $u$. Thus $b$ occurs as well. This proof does not use congruence approximation.

## A useful reduction of all word lifts modulo four

The linear part will be retained exactly. Reduce only the column modulo $4L$. For any $a\in\mathbb Z^n$ put
\[
 f(a)=\prod_i(1-a_i)+\prod_i a_i,\qquad
             D_a=(T_{v_a},\epsilon f(a)v_a).
\]
The affine image modulo $4L$ consists of words in the **binary** $D_a$ followed by a power of $\widehat U$.

Indeed the binary lifts have the displayed form even integrally. The subgroup they generate contains the prescribed $D_a$ at all integral indices by the same second difference as C1459. For adjacent indices write $x=v_a,y=v_{a+e_i}$, with scalar columns $\alpha,\beta$. Choose $\sigma=\pm1$ with $\sigma(y,x)=-2$. Conjugating the $x$ lift by the $\sigma$ power of the $y$ lift replaces $(x,\alpha)$ by $(x-2y,\alpha-2\beta)$ in the direction and scalar notation. Simultaneous sign reversal has no effect. Both $v_a$ and $f(a)$ are affine in each coordinate separately. This proves the claim in both directions on every coordinate line.

Conjugation by $\widehat U$ sends the direction to $Uv_a=v_{a+\mathbf1}$ and changes the scalar by $-\epsilon'(v_a,u)$. The Gram formula of C1459 gives
\[
 f(a+\mathbf1)-f(a)=\prod_i(a_i+1)-2\prod_i a_i+\prod_i(a_i-1)
                     =\pm(v_a,u).
\]
This number is even, so either sign agrees modulo four. Hence conjugation takes $D_a$ to $D_{a+\mathbf1}$ modulo $4L$, proving normality there and the word form. No exact sign choice or integral normality of this affine subgroup is required.

## Relative sign for the general finite test

For the higher-power test one can fix the relative sign by comparing two stems. This refinement is independent of the preceding modulo-four calculation. Put $\sigma=(-1)^{(n-2)(n-1)/2}$, so $(u,v_{e_i})=2\sigma$ by the Gram formula. Then $\epsilon=\sigma\epsilon'$. Thus one can use $\epsilon=1$, $\epsilon'=\sigma$ after reversing all columns if necessary.

Indeed take $i$ the smallest mass. Its single flip gives the second largest squared threshold since the smaller of the two subsums is at least this mass, with equality just for this split. Let the positive counterclockwise physical meridian have linear action $M=T_u^\lambda$, $\lambda=\pm1$. The positive-root upper stem to the second threshold gives direction $v_{e_i}$. The complementary stem to the negative root is homotopic in the upper half-plane of the root variable to the large upper semicircle from $R$ to $-R$ followed by upper access along the negative axis. In momentum this means the counterclockwise large circle followed by lower access. Lower access differs from upper access by prepending the clockwise physical meridian, since only the physical puncture intervenes. Small adjustments at the terminal point do not affect its vanishing line.

Accordingly the extra based path before the upper stem has transport $M^{-1}U^{-1}$ in the left convention. Pulling the vanishing line back to the base point gives
\[
                Uv_{-e_i}=\pm U M v_{e_i}.
\]
Indeed its other description is the complementary binary direction $v_{\mathbf1-e_i}$. The two integral vectors are primitive by unit intersection and transport. Now $v_{-e_i}=2u-v_{e_i}$, so comparison of the independent coefficients forces $\lambda=-\sigma$. The positive physical meridian crosses the slit from below to above on return, whereas the clockwise large circle crosses from above to below on departure. Along the regular lip the jump is the same transported coarea period, and $M$ fixes $u$. Thus the former has column $-\epsilon'u$ while the latter has column $\epsilon'Uu$. Taking the $\lambda$ power gives $\epsilon=-\lambda\epsilon'$ as claimed. With this sign the Gram identity above gives the integral formula $\widehat U D_a\widehat U^{-1}=D_{a+\mathbf1}$, even before reduction.
