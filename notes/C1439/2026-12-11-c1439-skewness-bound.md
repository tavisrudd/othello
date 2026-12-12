# C1439 · Closing the six-normal skewness ordinate and switching constant

11 December 2026 · Research theorem and finite certificate. No priority claim. This note finishes the chain in `2026-12-11-c1439-conference-segre.md` (CS), `2026-12-11-c1439-skewness-period.md` (SP), `2026-12-11-c1439-skewness-cycle.md` (SC), and `2026-12-11-c1439-skewness-odd-primes.md` (OP). Source comparisons are in those notes. No new external reading here.

For $G=m_3/m_2^{3/2}$, with divisor six in both centered moments of six iid standard normals, put $d=f_G(0)$ and
\[
 P=\prod_{a=1}^{119}\Gamma(a/120)^{(\frac{-120}{a})}.
\]
The exponent is the Kronecker character. The positive real values are
\[
 \boxed{ f_G(0)=\frac{P^{1/4}}{\sqrt{640}},\qquad
 m_\star=\frac{\pi^{9/2} P^{1/4}}{10\sqrt6},\qquad
 \frac{2g}{m_\star}=\frac{5\sqrt5}{4\sqrt\pi\,P^{1/4}} . }
\]
The last two are in the normalization of `conference-noise-metastability` used in CS. This concerns a single ordinate and the untilted rate to each other state.

**Why a short interval suffices.** SP converts the real projective integral to a K3 period. SC determines the integral dual vector, normalizes the two CM products, and proves rationality of the 24th power of the algebraic multiplier. OP determines every odd valuation. Consequently $(d\sqrt{640}/P^{1/4})^{24}$ is an integral power of two, including negative exponents. We prove it lies strictly between $1/2$ and $2$ by rational bounds independent of that arithmetic constraint. Hence $k=0$ in OP. The elementary estimates below have intentionally generous margins.

## 1. Sphere side

For uniform $u$ on the unit three-sphere of $U=\mathbf1^\perp\subset\mathbf R^5$ put $p_4=\sum u_i^4$, $Q=(13-20p_4)/8$ and $z=1-4Q/5=2p_4-3/10$. CS gives $d=\sqrt5\,\mathbf E(1/Q)/8$ since $|S^3|=2\pi^2$ and the radial integral contributes $1/(4Q)$. We have $0\le z\le1$ by $p_4\ge1/5$ and nonnegativity of $Q$. Outside the ten zero directions,
\[
 \frac1Q=\frac45\sum_{n=0}^{N-1}z^n+\frac{z^N}{Q},\qquad N=40 .
\]

**Polynomial part.** For independent standard real Gaussians $X_i$, compute formally $\mathbf E(\sum(X_i+T)^4)^k$ as a polynomial in $T$, using one independent auxiliary scalar with formal variance $-1/5$. In precise terms the last evaluation sends $T^{2j}$ to $(2j-1)!!(-1/5)^j$ and odd powers to zero. This gives the Gaussian moment for covariance $I-J/5$, by the exponential generating function, hence for the orthogonal projection onto $U$. The one-coordinate row has entry $\binom{4k}{2j}(4k-2j-1)!!$ at power $2j$. Combine five rows by binomial convolution in the moment order and ordinary convolution in $T$. Divide by $\mathbf E\|X_U\|^{4k}=4^k(2k+1)!$ for the sphere moment. The affine binomial transform gives the moments of $z$. The script checks the first two nonconstant moments of $p_4$ against direct Gaussian pairings and checks monotonicity and positivity through order 40.

**Remainder outside caps.** Around each of the ten unit directions $\pm(e_i-\mathbf1/5)/\sqrt{4/5}$ take angular radius $\arcsin(9/20)$. They are disjoint since the largest distinct dot product is $1/4$, smaller than the cosine of twice the radius. Outside, $M=\max u_i^2\le(4/5)(1-(9/20)^2)=319/500$. For $M\le1/2$ use $p_4\le M$. Otherwise use $p_4\le M^2+(1-M)^2$. Both give $Q\ge1/4$. The expectation of the outside tail is between zero and $4(4/5)^N$.

**Cap estimate.** In the cap of the positive first axis write $u=\sqrt{1-r^2}\,(4,-1,-1,-1,-1)/\sqrt{20}+r v$, where $v$ is a unit centered vector with $v_1=0$. For $0\le r\le9/20$ one obtains
\[
 Q=\tfrac52 r^2 w,\qquad
 w=1-(7/20+p_4(v))r^2+
      (2/\sqrt5)p_3(v)r\sqrt{1-r^2}.
\]
Here $p_4(v)\le3/4$ by projection onto the centered four-coordinate subspace, and $|p_3(v)|^2\le p_4(v)-1/4$ by subtracting the mean of the four squares before Cauchy–Schwarz. Thus the even part of $w$ is between $1-11r^2/10$ and one, and the absolute odd part is at most $13r/20$.

Put $\phi(r,w)=(1-2r^2w)^N/w$. The cap tail summed over all ten caps equals
\[
 \frac8\pi\int_0^{9/20}\frac{\mathbf E_v\phi(r,w)}{\sqrt{1-r^2}}\,dr
\]
by the area element $r^2dr\,d\sigma(v)/\sqrt{1-r^2}$. On the range in question $\phi$ decreases in both arguments and is convex in $w$, since both positive factors are decreasing convex functions of $w$. For a subinterval $[a,b]$ put $c=1-11b^2/10$, $h=13b/20$. Average over the pair $v,-v$. Convexity makes the average increase with the absolute displacement about its center, and $1/\sqrt{1-r^2}\le1+b^2$ here. Therefore the integrand without $8/\pi$ lies between
\[
 \phi(b,1),\qquad (1+b^2)\big(\phi(a,c-h)+\phi(a,c+h)\big)/2 .
\]
All comparison inputs have $w>0$ and $2r^2w<1$. The certificate uses 900 equal subintervals.

## 2. Gamma side

SC §5 gives
\[
 \frac{P}{640^2}=\frac{(4\pi)^4\,120^2\cdot30}{640^2}
 \prod_{a=1,2,3,5}
 \left[e^{-\pi\sqrt{30}/(3a)}
       \prod_{n\ge1}(1-e^{-2\pi n\sqrt{30}/a})^4\right].
\]
For $q=e^{-2\pi\sqrt{30}/a}$ the product before raising to the fourth power lies between $1-q/(1-q)$ and $1-q$. To bound $e^{-x}$ invert the Taylor polynomial for $e^x$ through degree 120 with upper remainder the final term times $x/(121-x)$ by a geometric majorant. All arguments are below 40. Use $3.14159265<\pi<3.14159266$ and integer square roots for every radical. Root enclosures and directed decimal rounding are rational throughout.

## 3. Certificate

The exact rational certificate implies
\[
 0.68766<d<0.69098,\qquad
 0.6891004<P^{1/4}/\sqrt{640}<0.6891012,\qquad
 0.951<(d\sqrt{640}/P^{1/4})^{24}<1.068 .
\]
This proves the claimed formulas using OP and CS. It also gives $|c_{13}c_{25}|=1/5$ in the differential convention of SC. There is no recognition of an algebraic number from decimals in this argument.

From the repository root, CPython 3.14.3 standard library with assertions enabled, no randomness or external input. All parameters are fixed in the script. The needed combination of signed-variance Gaussian moments, directed cap inequalities and eta-product enclosures has no direct Ergodis or Evolve kernel in the card toolchain. The card-local exact checker uses arbitrary-size integers and rational arithmetic. It tests the independent low-moment formulas described above and the root and interval inequalities. It does not verify the geometry or the valuation argument. Run

```sh
uv run --no-project python3 notes/C1439/2026-12-11-c1439-skewness-bound.py --check
```

Omit `--check` to regenerate the adjacent JSON. Its `poly` and `tail` rows bound the two terms of $\mathbf E(1/Q)$, `density` bounds $d$, `P_quarter_over_sqrt640` bounds the Gamma prediction, and `ratio_24` bounds their ratio to the power 24, all as rational strings. The output stores `k` only after the isolating inequalities pass.

| Adjacent file | Bytes | SHA-256 |
|---|---:|---|
| `2026-12-11-c1439-skewness-bound.py` | 4403 | `1589dc9b90435679e0656c8dfa0dce236842161b341a627788c00d521b8c9ee4` |
| `2026-12-11-c1439-skewness-bound.json` | 487 | `179beb4212aef756c539a60914b70a32c3e07e1c39d087a0959355ce81c4e139` |

## Mystery ledger

A separate cold reader checked the constants, independently replayed the certificate under CPython 3.14.3 and verified both hashes. The proof remains conditional on the stated companion inputs. The ej + tt pass asked whether one really needs a numerical CM identification or a computation at the wild prime. The independent interval and odd valuations remove both needs. There is no residual scalar in this chain, conditional on the preceding proofs. The value at other skewness arguments and priority in the statistics literature are separate questions.
