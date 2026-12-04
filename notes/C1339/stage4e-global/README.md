# Global height cross-check on the actual elliptic factor

We tested the normalization on the pullback of the rational function x from the first factor of E⁵ with its product polarization. For E = 176c2 take its minimal equation y²=x³−x²−77x+289 and P=(0,17). The divisor of x is (P)+(−P)−2(O). Each place's product Haar mean equals the corresponding one-factor mean. The global mean equals 2 times the canonical height of P with respect to O. This follows either by arithmetic height induction on E, or by expanding c₁(L)⁵/5! on the product for the pullback of this divisor.

All finite means vanish. At good primes x is a unit at the special-fibre generic point. At 2 the good reduction coordinates of Stage 4a give x=3+u²X with v₂(u)>0. At 11 the generic point of the identity component has v(x)=0; the interiors of the split Tate skeleton reduce to the node of the minimal Weierstrass model. The abscissa of the node is 8 modulo 11, so all interior values also have v(x)=0. Finite extension to split the torus preserves the degree-normalized mean.

Using the odd elliptic theta function and the Dedekind eta function, the mean-zero Green function is

    λ(z)=π Im(z)²/Im(τ) − log|θ₁(z,τ)| + log|η(τ)|.

At a curve parameter u with x(u)=0, two different anchors give log|x(z)|+λ(z−u)+λ(z+u)−2λ(z) = 2.100765963024384 at the displayed precision. The period inputs are rounded; ball arithmetic on those inputs provides a numerical cross-check. Independently, exact duplication to [2¹⁰]P gives an interval for twice the canonical point height centered at 2.100765964200497 with rigorous radius below 0.00000700. The numerical mean lies in that interval.

For the tail bound write x=X/Y in primitive integral coordinates, and F,G for the degree-four homogeneous duplication polynomials. Their coefficient sums give the upper bound 9552 on the unit max-norm sphere. The two affine Bézout identities in the replay, cleared by R=85184, give integral combinations of F,G equal to R X⁷ and R Y⁷ after homogenization. Hence gcd(F(X,Y),G(X,Y)) divides R, and the lower height estimate uses the larger Bézout coefficient sum 3594242358. In particular |h(x(2Q))−4h(x(Q))|≤log 3594242358. Summing the geometric tail after ten doublings gives the recorded radius. In this convention h(x)/4ⁿ tends to twice the height for O.

This control uses the actual curve, the finite reduction models, and a function with a known divisor. The analogous signed Fano-divisor heights have no independently evaluated global values in this stage. FLINT and exact symbolic Bézout coefficients supplement the native theta-section recovery for this real elliptic-height check.

Replay from Othello:

    (cd notes/C1339/stage4e-global && sha256sum -c SHA256SUMS && uv run --with python-flint==0.8.0 --with sympy==1.14.0 python control.py | diff -u output.txt -)
