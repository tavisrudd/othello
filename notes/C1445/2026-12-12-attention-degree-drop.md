# C1445 · Two different degree drops on the same toric model

12 December 2026. Private deduction from the priority comparison, supplementary to `2026-12-12-attention-order-degree.md`. Access details for the comparison are in `2026-12-12-attention-priority.md`. No priority assertion.

## One more token than a simplex

Assume $r\ge1$ and there are $r+2$ distinct projected logits of gap rank $r$. Anchor and use the intrinsic lattice of the order note, so $a_i=a_1+g\cdot m_i$ and the $m_i$ generate the gap lattice with $m_1=0$. Write $h$ for either primitive integral generator of the one-dimensional kernel with columns $(1,m_i)$. Set
\[
 D=\sum_{h_i>0} h_i,\qquad
 \lambda_i=\frac1{\prod_{j\ne i}(a_i-a_j)}.
\]
For tied values and arbitrary positive masses $p_i$, the degree in the highest derivative of the minimum-order relation is exactly
\[
 \boxed{\quad D-\mathbf 1\left\{\prod_i(\lambda_i/p_i)^{h_i}=1\right\}.\quad}
\]
This includes zero entries of $h$. The condition is unchanged by common rescaling of the masses. Negative signs in $\lambda_i$ matter. The differential order remains $r$.

**Proof.** In the unscaled coordinates $X_i=wz^{m_i}$, the projective image closure is the hypersurface
$X^{h_+}-X^{h_-}=0$. Indeed all monomial relations are multiples of this one by grouping monomials with equal exponent and factoring differences of powers. Both terms have degree $D$. Distinct points exclude $D=1$.

The order note identifies derivative degree with the function-field degree of the projection whose rows are $(p_i a_i^j)_i$, $0\le j\le r$. Its center is the point $u=[\lambda_i/p_i]$, by the leading coefficient in Lagrange interpolation on $r+2$ nodes of polynomials of degree at most $r$. Every entry is nonzero. Hence the center lies on the hypersurface precisely under the displayed product condition. If it lies there, it is smooth since a partial derivative in any coordinate with $h_i\ne0$ is nonzero on the torus.

The projection is dominant by algebraic independence of the first $r$ normalized moments. A general fibre is cut out on a line through the center. The line has intersection degree $D$ and, if the center belongs, it meets the center with multiplicity one since a general direction is not tangent. No other point is removed from a general fibre by restricting to the dense torus, since the boundary away from the center has dimension at most $r-1$. The generic degree is therefore $D$ or $D-1$. Equivalently one can count roots over the rational function field of the target, where separability holds. This proves the formula.

## A four-token control in both directions

Take $0,1,b,1+b$ for irrational $b>1$, and order the corresponding square coordinates as $00,10,01,11$. Then $h=(1,-1,-1,1)$ and $D=2$. Define $R=p_{00}p_{11}/(p_{10}p_{01})$. The derivative degree drops from two to one exactly at
\[
 R=\frac{(b-1)^2}{(b+1)^2}.
\]
In contrast, the likelihood projection of the scaled square has rows $p_i(1,m_{i1},m_{i2})$ written as columns. Its center is $[h_i/p_i]$, so the same line computation gives a drop precisely at $R=1$. This is also the square case of the toric likelihood comparison in the audit.

| Positive weights in that order, up to normalization | Derivative degree | Generic complex likelihood degree |
|---|---:|---:|
| $1,1,1,1$ | 2 | 1 |
| $b-1,b+1,b+1,b-1$ | 1 | 2 |

Thus generic volume agrees while neither exceptional set contains the other. The degree-one entry in the second row says that the second derivative is rational in the preceding jet. It does not lower the order to one.

**Mystery ledger · ej + tt.** With one more token than a simplex the center is one point, forcing the defect to be at most one and giving a direct sign-sensitive test at every positive specialization. For more tokens the center is positive dimensional. A meeting can have excess dimension or multiplicity, and merely detecting incidence need not compute the lost degree. No further extension or public claim is assumed here.
