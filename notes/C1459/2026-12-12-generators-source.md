# C1459 · Goto’s generators and the positive sunset meridian

## Source and exact scope

Yoshiaki Goto, *The monodromy representation of Lauricella’s hypergeometric function* $F_C$, [arXiv:1403.1654v4](https://arxiv.org/abs/1403.1654v4), 2 April 2017. Printed page numbers coincide with PDF page numbers. Fact 2.2 and (2.1), p. 3, define the singular locus; §3, p. 4, defines its complement $X$. In Goto's notation $m$ is the number of variables (the sunset edge count $n$ here). Thus
$$
X=(\mathbb C^\times)^n\setminus\{R=0\},\qquad
R(x)=\prod_{\epsilon\in\{\pm1\}^n}\left(1+\sum_i\epsilon_i\sqrt{x_i}\right).
$$
Changing square-root signs permutes the factors. The topology in Theorem 5.2 is a statement about this space and uses no hypergeometric parameter hypothesis.

**Theorem 5.2 (p. 8), with the loops defined on pp. 7–8.** At $\dot x=(1/(2n^2),\ldots,1/(2n^2))$, the following $n+1$ based loops generate $\pi_1(X,\dot x)$ as a group.

- For $1\le k\le n$, $\rho_k$ multiplies the $k$th coordinate by $e^{2\pi i\theta}$, leaving the other coordinates fixed.
- For $\rho_0$, follow the real diagonal out from $\dot x$ to $(n^{-2}-\varepsilon)\mathbf 1$. Traverse $(n^{-2}-\varepsilon e^{2\pi i\theta})\mathbf 1$ for $0\le\theta\le1$, then retrace the access path. The starting point of the circle is on the near side, and the circle is counterclockwise in the complex diagonal coordinate. For $n\ge2$ Goto takes $0<\varepsilon<\min\{1/(2n^2), (n-2)^{-2}-n^{-2}\}$, interpreting the second bound as absent for $n=2$ since there is no second finite diagonal puncture. Remark 5.1 identifies the center as the nearest diagonal encounter with $R=0$.

For $n\ge2$ the theorem also gives $[\rho_i,\rho_j]=1$ for $1\le i,j\le n$ and $(\rho_0\rho_k)^2=(\rho_k\rho_0)^2$ for $1\le k\le n$. Remark 5.3, p. 8, cites a presentation by these relations for $n=2$. For general $n$ the cited theorem gives generation and relations, with no presentation assertion. Appendix A assumes $n\ge2$. In dimension one, $R=1-x_1$, so the loops about 0 and 1 with base point $1/2$ give the result directly by the free-group description of the twice-punctured plane.

**Appendix A (pp. 25–28).** On p. 25, the transverse projective line avoids the singular locus of the boundary, including the hyperplane at infinity. Its punctured complement surjects on $\pi_1(X)$ by the cited Zariski–Lefschetz theorem. The chosen affine slice $L_\varepsilon$ meets the coordinate divisors in $n$ distinct points and $R=0$ in $2^{n-1}$ points. Its finite puncture loops approach in the upper half of the slice coordinate plane. On p. 26, (A.1) identifies the coordinate images with $\rho_k$ and the first discriminant image $\eta_\varepsilon(\ell_{1\cdots1})$ with $\rho_0$. Lemma A.1(i) and (A.2) give the other discriminant images explicitly as $g\rho_0g^{-1}$, where $g=\prod_{k=1}^{n-1}\rho_k^{1-a_k}$ for the puncture indexed by $(a_1,\ldots,a_{n-1})\in\{0,1\}^{n-1}$. The deformation proving the conjugation rotates a fixed coordinate once positively and tracks the moving punctures and base point (pp. 27–28, Lemma A.2). Coordinate commutation can also be seen directly on the small product torus through $\dot x$, which lies in $X$ since $\sum_i\sqrt{|x_i|}<1$. The surjecting slice is an offset affine line. A ray through the origin has a single simultaneous coordinate encounter there, so the transverse-line surjection does not apply to that ray.

## Transfer to positive masses and the sphere

For any positive masses $m_i$, put $x_i=m_i^2/t$, $s=1/t$, and $T=(\sum_i m_i)^2$. A base point on the real ray with $t>T$ lies in the chamber $C_+=\{x_i>0,\ \sum_i\sqrt{x_i}<1\}$. The variables $u_i=\sqrt{x_i}$ identify $C_+$ with an open simplex. Transport from $\dot x$ within $C_+$ identifies the coordinate generators with the same coordinate windings at the new base point, by moving their radii within $\sum_i\sqrt{|x_i|}<1$. For the radial meridian, slide the access and the small transverse circle along this chamber and its boundary face $\sum_i\sqrt{x_i}=1$. On the positive part of that face exactly the all-minus factor of $R$ vanishes on the positive square-root branches. Its derivative on each positive radial line is nonzero. More explicitly one can interpolate the positive directions normalized by $\sum_i\sqrt{x_i}=1$, and along the interpolation use the radial scalar as the common transverse coordinate at 1. Compactness of the interpolating path permits a uniformly small circle and the approach along real radial scalars less than 1. This gives the based $\rho_0$ at the physical base point, with access from $s<1/T$ to the first radial discriminant point $s=1/T$. At an arbitrary base point of $X$, a chosen path transports the generating tuple. The literal real access and separate coordinate windings above use a base point in $C_+$. Inversion $t=1/s$ is locally holomorphic with nonzero derivative at $1/T$, so the loop is positive also about $t=T$, with real access from $t>T$.

**Which cycle.** Goto §7.4 (pp. 22–23) describes the positive real chamber for his twisted integral, bounded by $\sum_i x_i S_i=1$ and $\sum_i1/S_i=1$ in coordinates $S_i>0$. At the diagonal threshold these divisors become tangent at $S_i=n$, and his twisted chamber cycle $D_{1\cdots n}$ vanishes. This is a statement about the twisted chamber, whose two bounding divisors give a direct geometric comparison with the sunset torus fiber. For the physical family
$$
\bigl(\sum_i m_i y_i\bigr)\bigl(\sum_i m_i/y_i\bigr)=t,qquad [y]\in(\mathbb C^\times)^n/\mathbb C^\times,
$$
the common intersection of those divisors is the torus fiber under
$S_i=(\sum_j m_j/y_j)y_i/m_i$, with inverse $[y]=[m_i S_i]$. On the positive real torus, put $y_i=e^{q_i}$ and take $q$ modulo common translation. The left side is $\sum_i m_i^2+2\sum_{i<j}m_im_j\cosh(q_i-q_j)$, with unique positive minimum $T$ at $[y]=[1:\cdots:1]$ and positive definite Hessian on the quotient. Consequently the positive real level close to and above $T$ is the local vanishing sphere of real dimension $n-2$ for $n\ge2$. The positive meridian with this real access is the local Picard–Lefschetz loop for that sphere in the torus family. The loop orientation is fixed by the complex parameter, while the orientation of the sphere requires a separate convention.

The sphere comparison uses the torus equations and the local Morse model. Goto's generic-parameter twisted-homology representation does not identify the resonant integral compact sunset lattice or its pairing. Applying the generator statement to that lattice requires a local system on $X$ that restricts to the desired fixed-ray system. The theorem alone gives neither fixed-ray surjectivity nor a congruence image.

## Cache record

Read the shared cache README and queried `litcache.py get arXiv:1403.1654v4`. The versioned key missed and `litcache.py get arXiv:1403.1654` returned the cached PDF and extraction. The first page of the extraction identifies v4. Manifest URL `https://arxiv.org/pdf/1403.1654`, fetch date 2026-12-12, status `ok`, 29 pages, 356888 bytes, Poppler `pdftotext` via `nixpkgs#poppler-utils`. Consulted `/tmp/persistent/tavis/lit-search/text/arXiv_1403.1654.txt` at the cited pages. Recomputed SHA-256 on `/tmp/persistent/tavis/lit-search/pdf/arXiv_1403.1654.pdf` and matched the manifest.

`f095dcc63474ea0be18d6da1bba387ba78e4b4e3bc69926b5148b424ec8bb4c8`
