# C1460 · Actual loops fixing all closed periods

12 December 2026. Private deduction from C1455 and C1458, with C1459 used only for three edges. It does not assume a computation of the discrete affine group.

## Statement

Use the positive uncut integral $I$, the momentum variable $s$, and the closed period space $V$ of `../C1455/2026-12-12-uncut-affine.md`. Put $h=n-2$. For $n\ge3$ identify the saturated period lattice $M$ of `../C1458/sunset/sunset-monodromy.tex` with the functions
\[
              x\longmapsto 2\pi i\int_x\eta_s ,
\]
where $\eta_s$ is the residue with denominator $S-s$. This map on the period summand is injective by simplicity and the nonzero real period. Complexifying gives $V$. Write $\Gamma$ for the closed image, $U$ for positive local transport at $1/s=0$, and $c(g)=I^g-I$ for the translation column of a loop. Use a left action, so $c(gg')=c(g)+g c(g')$ with the linear action on the right.

**Claim.** When $n\ge4$, $d\ge4$ and $\Gamma$ has finite index in the integral isometry group of $M$, the image of the loops acting trivially on $V$ is a subgroup of finite index in $M$ under $c$. The same holds for $n=3$ when $-1\in\Gamma$. In particular this holds for all $n\ge3$ with distinct subset sums of the masses, by C1458 Theorem `th:main` and C1459 `2026-12-12-congruence.md` (three edges, conjugate to $\Gamma_0(2)$). The affine image then has finite index in $M\rtimes\Gamma$. This does not assert a splitting or compute the index.

## Two geometric inputs

1. Every $c(g)$ lies in $M$. Take based lollipops around all finite punctures. The positive branch is holomorphic off $[a,\infty)$, $a=(\sum m_i)^2$. All other finite geometric punctures are below $a$, by the signed-sum description, and extra ordinary points can be filled in. Choose the stems off the slit. The only generator with a jump goes around $a$. Crossing the slit once just above threshold adds up to sign $2\pi i$ times the coarea density, continued along the return stem. Indeed on a regular subinterval subtract the analytic density at $s$ from the numerator of its Cauchy integral. The remainder extends and the constant numerator gives the logarithmic jump. The density is the period of the positive vanishing sphere $\delta$ by C1458, in the gauge **without** the factor $s$. That sphere belongs to $M$. The cocycle law proves integrality for all words.
2. Choose a based loop $u$ with linear part $U$. With $e=\gamma$ the crossing class at that base point,
\[
 Ue=e,\qquad (U-1)^h x=\pm n!(x,e)e,\qquad
                     (c(u),e)\ne0 .                                    \tag{1}
\]
The middle identity is C1458 `eq:top`. The last follows from $(U-1)^h c(u)=(u-1)^{n-1}I\ne0$ by C1455 §5. Only nonvanishing is needed. For $h>0$ the fixed vector $e$ is isotropic by the middle identity. All changes of lift by a closed solution preserve the last pairing.

## Proof by the stabilizer of a single line

Suppose the translation kernel vanishes. Then $c$ descends to a cocycle on $\Gamma$. We will contradict (1) inside rational linear algebra. All finite-index uses below concern the **closed** image. For an integral isometry some positive power lies in $\Gamma$ by finiteness of the coset set.

**Alternating form.** In dimension two use $-1\in\Gamma$. Commuting it with $U$ gives $2c(U)=(1-U)c(-1)$, orthogonal to $e$. The same argument works whenever $-1$ belongs to the group.

In dimension at least four choose a nontrivial power $T$ in $\Gamma$ of the transvection $x\mapsto x+(x,e)e$. For every integral $v\perp e$ independent of $e$, a nonzero transvection power $T_v$ belongs to $\Gamma$ and commutes with $T$. Thus
\[
              (T_v-1)c(T)=(T-1)c(T_v)\in\mathbb Qv\cap\mathbb Qe=0 .
\]
These $v$ span $e^\perp$ (take also $v+e$), so $c(T)$ is on the line of $e$. Commuting $U$ with $T$ now gives $(T-1)c(U)=(U-1)c(T)=0$, impossible.

**Symmetric form.** Work over $\mathbb Q$. Choose an isotropic $f$ with $(e,f)=1$ and write $W=\langle e,f\rangle^\perp$, of dimension $d-2\ge2$. This uses the dimension condition in the claim. For $x\in W$ the isometries
\[
 N_x e=e,\qquad N_x w=w-(w,x)e\ (w\in W),\qquad
 N_x f=f+x-\tfrac12(x,x)e
\]
satisfy $N_xN_y=N_{x+y}$. The $x$ with $N_x\in\Gamma$ contain a full lattice, since a common multiple clears the linear and quadratic denominators in an integral basis and $\Gamma$ has finite index. Denote their additive group by $D$. For $A$ the induced isometry of $e^\perp/\mathbb Qe=W$ under $U$, conjugation by $U$ takes $N_x$ to $N_{Ax}$, directly from the formulas (equivalently write $U=N_z\operatorname{diag}(1,A,1)$). Hence $AD=D$.

Put $\beta(x)=(c(N_x),e)$. Apply the cocycle to the commuting pair $N_x,N_y$ and take the $W$ component. It gives $\beta(y)x=\beta(x)y$, so $\beta=0$ because $D$ spans at least two dimensions. Consequently the $W$ component of $c(N_x)$ is additive in $x$, say $Bx$ for a rational linear map $B$ (extend from a rational basis and clear denominators). Compare the columns of $UN_x=N_{Ax}U$ in $W$. They give
\[
               ABx=BAx+(c(U),e)Ax .
\]
Right multiply by $A^{-1}$ and take the trace. The left commutator difference has trace zero, contradicting (1).

**Scope of the dimension condition.** In dimension three the trace argument requires another hypothesis, as a one-dimensional radical does not force $\beta=0$. The case $n=4$, $d=3$ occurs for four equal masses. It is omitted from the general finite-index assertion above. Distinct subset sums at $n=4$ give $d=6$. For $n\ge6$ even, $d\ge5$.

**Conclusion.** A nonzero translation yields its full $\Gamma$-orbit by conjugation. The rational span is all $M_\mathbb Q$ by closed irreducibility, so the subgroup has full rank and finite index. Projection onto $\Gamma$ is onto by definition, proving the affine index assertion. In the two-edge normalization $(u-1)I=4\pi iG_0$ already exhibits a nonzero pure translation.

## What is still missing

An exact lattice index, explicit short words, and a treatment of thin closed images are separate problems. The rank-three symmetric case requires a different test. No result here depends on arithmeticity of an affine group supplied by an external theorem.
