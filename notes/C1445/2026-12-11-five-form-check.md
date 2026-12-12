# C1445 · Two exact targets for the five-sample pullback

Private, 11 December 2026. Read-only response to the C1446 correspondence note §§2, 4 and 6. The fibration and interval work belongs to C1446. This gives checks on its normalization. All implications below use the stated period model and do not identify a fibration.

## 1. A factor of two in the marked torus period

In $U\oplus\langle6\rangle$ write $\delta\cdot\delta'=1$, $\gamma^2=6$ with both plane generators null. Assume the period vector of the transported $\omega_Y$ is
\[
 \Phi_0(\delta'+\tau\gamma-3\tau^2\delta).
\]
Here $\Phi_0$ is the pairing with $\delta$, including any change of form. For $\tau=i\sqrt2$ the orthogonal algebraic class is $\delta'-6\delta$, and the primitive norm-12 generator of the transcendental plane is $v=\delta'+6\delta$. For $\tau=i/\sqrt2$ the two vectors instead are $2\delta'-3\delta$ and $v=2\delta'+3\delta$. Primitivity and completeness follow by solving the single linear orthogonality condition in the hyperbolic plane. In each case the other transcendental generator is $\gamma$.

Thus $p_2=\langle v,\omega_Y\rangle$ equals $12\Phi_0$ and $6\Phi_0$ respectively. Assuming C1446 §2's $\|\omega_Y\|^2=96T^2=|p_2|^2/6$, this gives $|\Phi_0|=2T$ and $4T$ respectively. The distinction applies to the marked period. The residue torus still needs to be identified with the marked class, or its index determined independently.

## 2. Exact pullback diagnostic

Use $k=\sqrt2-1$, $k'^2=1-k^2$, $K=K(k)$ in modulus convention, and $x_\mp=(68\mp27\sqrt6)/500$. Define $\rho$ by $\omega_Y=\rho\,dt\wedge dx/(2y+tx+\beta t^2(t-1)^2)$ in the model of §4. Suppose that the unit torus normalization gives $|\Phi_0|=4\pi^2|\rho|\,|a(\tau)|^2$ and that the modular evaluations of that section hold. Then the proposed $d_5=16kK^2/(3\pi^2)$ is equivalent to
\[
\begin{array}{c|c|c}
 \tau & x & |\rho|\\ \hline
 i\sqrt2 & x_- & (3\sqrt3-\sqrt2)/250\\
 i/\sqrt2 & x_+ & (3\sqrt3+\sqrt2)/250 .
\end{array}
\]
Indeed $2T=\pi^2 d_5/10$ and $|a|^2=\sqrt{E_4/(1+8x)}$. At the first point $E_4=(2K/\pi)^4(1-k^2 k'^2)$. At the second it is four times as large by weight-four inversion, so the factor two on the period cancels. Both give
\[
 |\rho|=\frac{k}{30}\sqrt{\frac{1+8x}{1-k^2 k'^2}}
        =\frac1{30}\sqrt{\frac{1+8x}{5}},
\]
using $1-k^2 k'^2=5k^2$. Finally $1+8x_\mp=(9\sqrt3\mp3\sqrt2)^2/125$. In particular the two predicted squares are conjugate in $\Q(\sqrt6)$. This is a necessary consistency check in those conventions, never input for choosing a map or proving an index.

## Mystery ledger · ej + tt

- Settled conditionally. Why a conjugation-compatible pair of squared form constants is possible despite a doubling of the marked period. Weight-four inversion supplies the compensating factor.
- Open on C1446. The geometric fibration, actual form multiplier and integral marking or period index. An abstract lattice isometry alone does not certify these. A model over a quadratic field may have its conjugate on the same surface over $\C$, so one should label the fibration as well as the unpolarized surface.
