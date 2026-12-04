# Complex Fano surface sampling

The sampler draws from the degree-16 graph-line cover of the projective plane of hyperplanes through the universal base line. It supplies the based \(w\)-star on the minimal model \(E:y^2=x^3-x^2-77x+289\) and its holomorphic derivatives at either conjugate \(w\) marking. Chart failures raise an exception on the original draw.

## Graph fibers and elliptic coordinates

With \(x=Aa+Bb\), write \(y,w\) as linear forms in \(a,b\). The cubic gives four quadratic equations in their four coefficients. See [the line-algebra report](../mixed-sum/line-algebra.md) for the degree and generic reducedness of the cover.

For generic \((A,B)\), the generalized eigenvectors of the two symmetric matrices of the \((y,w)\) pencil are orthogonal for both forms. Congruence by the eigenvector matrix therefore diagonalizes the pencil. The resulting coefficient forms \(u,v\) give a new binary basis, in which the equations are
\[
u(\alpha u+\beta v)^2+v(\gamma u+\delta v)^2
=p_0u^3+p_1u^2v+p_2uv^2+p_3v^3.
\]
There are two choices each for \(\alpha^2=p_0\) and \(\delta^2=p_3\). For each choice,
\[
(p_1-\gamma^2)^2+8\alpha^2\delta\gamma-4\alpha^2p_2=0,
\qquad \beta=(p_1-\gamma^2)/(2\alpha).
\]
Newton corrections in the original coordinates refine the 16 solutions. The sampler checks their residuals and pairwise separation. When the diagonal pencil is ill-conditioned, continuation from the explicit \(A=B=0\) quartics follows all 16 solutions to the drawn parameters, including a detour if the radial path fails.

The implicit derivative solves \(J_{\rm graph}\,\partial_{(A,B)}\text{graph}=-J_{\rm base}\). The sampler differentiates [the exact edge rational formulas](../mixed-sum/chart-circuit.py) by the product and quotient rules. It uses the translation-invariant differential \(dx/(2y\Omega)\) on the minimal model. Point coordinates subtract the indexed base points from [the translation calculation](../mixed-sum/base.md).

## Sampling and local density

`sample_surface(s, rng, omega)` returns `(points, dz, base)`. The first two arrays each have shape `(5, 2)`. The columns are \(x,y\) and \(\partial z/\partial A,\partial z/\partial B\), respectively. The last array holds \(A,B\). Two ratios of independent complex Gaussian coordinates to a third give the Fubini–Study base law. Against \(d\Re A\,d\Im A\,d\Re B\,d\Im B\), its density is
\[
\frac{2}{\pi^2(1+|A|^2+|B|^2)^3}.
\]
The sampler chooses a sheet independently with probability \(1/16\).

`sample_surface_mixture(s, rng, omega)` adds a fourth return value, the local mixture density with respect to the same volume on the sampled sheet. It selects a frame uniformly from the 60 elements of \(\operatorname{PSL}_2(\mathbf F_5)\). The inverse frame restores the global label order before evaluation of the five based edge maps. The derivatives and density use the sampled frame's parameters. For a translated projection with normal \(h(A,B)\) given by the cross product of the two projected line vectors, the Fubini–Study density in these parameters is \(2|\det(h,h_A,h_B)|^2/(\pi^2\|h\|^6)\). This follows by differentiating the affine ratios \(h_0/h_2,h_1/h_2\). The sampler averages over the group and divides by 16. Each frame density divided by 16 integrates to one by its degree-16 covering, so the mixture has mass one.

## Replay

Run from the Othello root.

```sh
uv run --offline --with numpy==2.5.4 --with sympy==1.14.0 python notes/C1339/height-integrals/surface_check.py
sha256sum -c notes/C1339/height-integrals/surface.sha256
```

The check tests 128 paired fibers across the conjugate markings and 256 mixture draws. The largest scaled graph and elliptic residuals were \(4.09\times10^{-16}\) and \(1.27\times10^{-11}\), respectively. The minimum relative separation among the 16 sheets was \(0.136\). The checker compares the quartic and continuation solutions, differentiates neighboring lines using real and imaginary finite differences, and independently transforms mixture outputs and densities to the fixed global chart. Integrating one frame density against the mixture gave \(0.882\pm0.107\), with one sample standard error. The certificate records the floating-point checks.
