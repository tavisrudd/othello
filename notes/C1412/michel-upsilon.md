# C1412: Michel's interaction matrix for the order-six landscape

Scope: referee report 6, Major 8 (`notes/C1412/cold-referee-report-6.md`). Checks the use of
L. Michel, "About small eigenvalues of the Witten Laplacian", arXiv:1702.01837 v4
(Pure Appl. Anal. 1 (2019) 149-206) in `sec:six` of
`papers/conference-noise-metastability/body.tex`, and drafts a replacement proposition and
proof. No manuscript file was edited.

Sources: cached text `/tmp/persistent/tavis/lit-search/text/arXiv_1702.01837.txt` ("txt L")
and PDF `/tmp/persistent/tavis/lit-search/pdf/arXiv_1702.01837.pdf` (pages rendered at 110 dpi
and read where super/subscripts matter: pp. 11, 12, 13, 23, 32, 33, 43, 44, 46, 47, 53, 54).
Page numbers below are the arXiv v4 page numbers.

## Verdict

The paper's claim and its constant are correct:

- the 20 small eigenvalues of `-L_{eps,0}` are `0` and `kappa mu_k e^{-DeltaE/eps}(1+O(eps))`,
  `k=1..19`, where `mu_k` are the nonzero eigenvalues of the **full** dodecahedral graph
  Laplacian `3I - A_G` (not the Dirichlet Laplacian grounded at the root);
- `kappa = |lambda_-(H_s)|/(2 pi) * sqrt(det H_m / |det H_s|)`, with `H` the Hessian of `E`
  on the quotient, is exactly Michel's squared edge weight after the substitution
  `phi = E/2`, `h = eps` and division by `h`;
- eq:sixgap `lambda_1 ~ (3 - sqrt5) kappa e^{-DeltaE/eps}` holds, with multiplicity three.

Numerical re-check (scratch script `six_check.py`, numpy, not a paper artifact): at the minimum
`z=(1, w̄, w̄, 1, w, w)`, `w=e^{i pi/3}`: `E=-6`, gradient `0`, `det H_m = 9.0000` (5 nonzero
Hessian eigenvalues; the zero mode is the rotation direction). At the saddle
`theta=(0, pi/2, pi, -pi/2, -alpha, alpha)`, `cos alpha=a`, `sin alpha=b`: `E=-5.96887066353`
`= -sqrt(13+16 sqrt2)`, gradient `0`, Hessian eigenvalues
`{-0.233593, 1.173653, 2.937980, 3.824581, 4.235121}`, `|lambda_-| = 2-2a = 0.2335930`,
`|det H_s| = 13.0466197` equal to the product `(2-2a)(2+2b)(12ab)(2a^2-2b^2+2a+2b)`, and
`kappa = 0.0308782150`. Michel's `c^2` computed directly with `phi=E/2` gives the same number.

The caller's hypothesis "Upsilon = c B^T restricted to the 19 non-root columns, so a reduced
(Dirichlet) Laplacian" is **not** Michel's construction for type II classes; see section 2.

## 1. Michel's objects for this landscape

Framework (Sec. 2, p. 6, txt L292-296): `X` a compact manifold without boundary (or `R^d`),
`phi` smooth Morse, `Delta_phi = -h^2 Delta + |grad phi|^2 - h Delta phi` (2.1). Intro (1.3),
p. 3, txt L126-131: the Kramers-Smoluchowski equation `d_t rho - h Delta rho - 2 div(rho grad phi) = 0`
becomes `h d_t rho~ + Delta_phi rho~ = 0` under `rho = e^{-phi/h} rho~`.

Conjugation. With `d_{phi,h} = e^{-phi/h} h d e^{phi/h}` one has
`e^{phi/h} Delta_phi e^{-phi/h} = h(-h Delta + 2 grad phi . grad)`. With `phi = E/2`, `h = eps`
the right side is `eps(-eps Delta + grad E . grad) = eps(-L_{eps,0})`, and `v -> e^{-phi/h} v`
is unitary from `L^2(e^{-E/eps} dvol)` onto `L^2(dvol)`. Hence
`spec(-L_{eps,0}) = eps^{-1} spec(Delta_phi)`. Michel's (1.3) is the same statement (its
generator `h Delta - 2 grad phi . grad` is `L_{eps,0}` for `phi=E/2`, `h=eps`).
Barrier: `S = phi(s) - phi(m) = DeltaE/2`, so `2S/h = DeltaE/eps`.

Landscape. `X = T^6/S^1` with the horizontal flat metric is a flat 5-torus (`d=5`). By
thm:six-census the critical points of `E` below the saddle level are the 20 minima only.

| Michel object | definition (location) | value here |
|---|---|---|
| ssp, `V^(1)` | Def. 2.1, p. 7, txt L368-375: index-1 `s` whose two local descending pieces lie in different components of `{phi < phi(s)}` | all 30 saddles (see below) |
| `Sigma`, `sigma_1` | Sec. 2.1, txt L380-383: ssv's, plus fictive `sigma_1=+inf` | `sigma_1=inf`, `sigma_2 = E_s/2`; `N=2` |
| root `m̲ = m_{1,1}` | p. 7-8, txt L384: "any global minimum (not necessarily unique)"; (2.4) p. 10, `U̲^(0) = U^(0) \ {m̲}` (underlined, p. 11 image) | any one of the 20 minima |
| `E_{2,j}`, `m_{2,j}` | p. 8, txt L422-426: components of `{phi<sigma_2}` not containing `m̲`, with their minima | the 19 other wells and minima |
| `sigma(m)`, `S(m)` | Sec. 2.2, txt L555-558 | `sigma=sigma_2`, `S = DeltaE/2` for the 19; `S(m̲)=inf` |
| `E(m)` | (2.5), txt L564 | the well of `m` (component of `{phi<sigma_2}`) |
| `H(m)` | (2.6), txt L571: `{m' in E(m) ∩ U^(0): phi(m')=phi(m)}` | `{m}` |
| `E_-(m)`, `m̂(m)`, `Ê(m)` | (2.7)-(2.10), p. 10-11, txt L573-591 | `E_-(m) = {phi<sigma_1} = X`; `m̂(m) = m̲` (the unique minimum in `X` with `sigma > sigma_2`); `Ê(m)` = root well |
| type I/II | Def. 2.3, p. 11: type II iff `phi(m̂(m)) = phi(m)` | all 19 non-root minima type II; the root is not classified |
| `Omega_sigma`, relation `R` | (2.11)-(2.13), p. 11: `Omega_{sigma_2}` = 19 wells ∪ root well; `m R m'` iff same `sigma` and a chain of sets in `Omega_sigma` with **closures** meeting (overlines visible only in the image) | one class `alpha`, `U_alpha^(0) = U̲^(0)` (19 minima), connected via saddle points on well closures; `Cl(m̲) = {m̲}` = the excluded class `alpha̲` (p. 12) |
| `A̲`, `q_alpha` | p. 12 | `A̲ = {alpha}`, `q_alpha = 19` |
| `p(alpha)` | (2.16), p. 13: `#S(U_alpha^(0))` | 1 |
| `alpha` type | Def. 2.7, p. 12 | II |
| `G(alpha)`, `V_alpha^(1)` | (3.1)-(3.2), txt L1083-1090: ssp at level `sigma(alpha)` in `∪ closure E(m)` | all 30 saddles |
| `Ŭ_alpha^(0)` = `Û_alpha^(0)` | (3.3) txt L1104; p. 23: equal when `U^{(0),II}_alpha ≠ ∅`; (3.10) `Û^{(0),II}_alpha = U^{(0),II}_alpha ∪ {m̂}` | **all 20 minima** (19 + root) |
| `m1(s), m2(s)` | Lemma 3.3, txt L1130-1137: `m1 in U_alpha`, `m2 in Ŭ_alpha`, `s` on both boundaries, unique up to order | the two endpoints of edge `s`; for the 3 edges at the root, `m2(s)=m̲` |
| `Ĥ_alpha(m)` | (3.12), txt L1452ff: `H(m)` for `m in U_alpha`; `{m' in Ê(alpha) ∩ U^(0): phi(m')=phi(m̂)}` for `m̂` | `{m}` for every `m`, including the root |
| `h_phi(m)` | (4.7), p. 32: `(sum_{m' in Ĥ_alpha(m)} |det Hess phi(m')|^{-1/2})^{-1/2}`; `= |det Hess phi(m)|^{1/4}` when `H(m)={m}` | `(det H_m/2^5)^{1/4} = (9/32)^{1/4}` at all 20 |
| `h_phi(s)` | p. 32: `|det Hess phi(s)|^{1/4}` | `(|det H_s|/2^5)^{1/4}` |
| `lambdâ_1(s)` | p. 32: the negative eigenvalue of `Hess phi(s)` | `lambda_-(H_s)/2 = -(1-a)` |
| `T^alpha` | Def. 3.7 and (3.20), p. 23: `T^alpha in M(U_alpha, Û_alpha)`, a `(q_alpha+1) x q_alpha` isometry with range `(R theta_0^alpha)^perp`, `theta_0^alpha(m) ∝ 1/c(m,h)` (3.11) | `20 x 19`; leading term an isometry onto the orthogonal complement of the constants, since `c(m,h)`'s leading term `gamma_0 = pi^{-d/4} h_phi` is constant |
| `Omega^alpha` | (4.10), p. 33: `Omega^alpha f(m) = e^{-S(m)/h} f(m)` | `e^{-DeltaE/(2 eps)} I_19` |

Separating saddles (Michel's Def. 2.1, not checked in the current text). Because the only
critical points of `E` below `E_s` are the 20 nondegenerate minima, Morse theory shows that
`{E < E_s}` has 20 components, each a well around one minimum. The descending trajectories
of each saddle end at two distinct minima (edges of the simple graph `G(10,2)`), so each of
the 30 saddles is separating, and two minima share at most one saddle.

## 2. Upsilon and the bookkeeping

Theorem 7.1 (p. 46): for `alpha in A̲` with `p(alpha)=1` and all of `U_alpha^(0)` type II,
`L^alpha` has exactly `q_alpha` singular values `rho_{alpha,mu}(h) = h^{1/2} zeta_{alpha,mu}(h) e^{-S_{nu_1}/h}`,
`zeta ~ sum h^r zeta_{alpha,mu,r}`, and `zeta_{alpha,mu,0}` (`mu=1..q_alpha`) are the nonzero
singular values of
`Upsilon^alpha in M(Û_alpha^(0), V_alpha^(1))`,
`Upsilon_{s,m} = pi^{-1/2} |lambdâ_1(s)|^{1/2} (h_phi(m1)/h_phi(s) delta_{m,m1(s)} - h_phi(m2)/h_phi(s) delta_{m,m2(s)})`,
`s in V_alpha^(1)`, `m in Û_alpha^(0)` (indices confirmed in the image; same matrix as (5.20)-(5.22), p. 43).

Here, since all `h_phi(m)` are equal and all saddles are symmetry-equivalent,
`Upsilon_{s,m} = c (delta_{m,m1(s)} - delta_{m,m2(s)})`,
`c^2 = |lambdâ_1|/pi * h_phi(m)^2/h_phi(s)^2 = (1-a)/pi * sqrt(9/|det H_s|) = kappa`.
So `Upsilon = sqrt(kappa) B^T`, `B in R^{20 x 30}` the oriented vertex-edge incidence matrix of
`G` (`B_{m,s} = +1` at `m1(s)`, `-1` at `m2(s)`), with **all 20 columns, the root included**.
Then `Upsilon^* Upsilon = kappa B B^T = kappa (3I - A_G) = kappa Delta_G`, which is Michel's (7.1)
graph Laplacian on `Û_alpha^(0)` scaled by `kappa`. Its kernel is the constants (G connected),
so it has exactly 19 nonzero eigenvalues `kappa mu_k`, matching `q_alpha = 19`.

Why not the Dirichlet Laplacian. `L^alpha = L̃^alpha T^alpha Omega^alpha` (Lemma 4.3 and (4.10),
pp. 32-33), with `L̃^{alpha} ~ h^{1/2}(Upsilon + O(h))` (Lemma 4.4; `L̃^{alpha,0} = Upsilon`, p. 44).
The type II quasimodes are combinations of the 19 non-root wells **and the root well**
(`T^alpha` is `20 x 19`), orthogonalized against `theta_0^alpha` (here the constants), so the
relevant spectrum is that of `Upsilon` on the complement of its kernel; that kernel is exactly
`{h_phi(m) x_m = const}` (txt L2947-2961). Deleting the root column gives the grounded
Laplacian, whose 19 eigenvalues only interlace with those of `Delta_G` (its lowest lies
at about `0.1006`, versus `3-sqrt5 ≈ 0.7639`; numpy check on G(10,2)), so it would give a
gap smaller by a factor of about 7.6.
That one-column structure belongs to type I classes (Theorem 7.2, `upsilon_1` entries,
hypergraphs), not to this case.

Eigenvalues. `M^alpha = L^{alpha,*} L^alpha` (Theorem 5.8, p. 44) has eigenvalues
`rho_{alpha,mu}^2 = h e^{-2S/h} zeta_{alpha,mu}(h)^2`, and Theorem 2.8 (p. 13) gives
`spec(Delta_phi) ∩ [0, eps_0 h] = ∪_{alpha in A} spec(M^alpha)(1+O(e^{-c/h}))`; the root class
contributes the exact eigenvalue `0` (`e^{-phi/h}` in the kernel, p. 6). Hence
`lambda_k(Delta_phi) = h e^{-DeltaE/h} (kappa mu_k + O(h))`, and dividing by `h = eps`,
`lambda_k(-L_{eps,0}) = kappa mu_k e^{-DeltaE/eps} (1+O(eps))`, `k=1..19`. The count of
exactly 20 eigenvalues in `[0, eps_0 h]` for `Delta_phi` (p. 6, txt L318-322) becomes exactly
20 in `[0, eps_0]` for `-L_{eps,0}`.

Theorem 1.1 reconciliation. Theorem 1.1 (p. 4) is a heuristic special case stated on `R^d`
under the normalization `Hess phi = ±1` eigenvalues, and says `b_{k,0}` "are exactly the
nonzero eigenvalues of the graph G". By Theorem 7.1 with that normalization `c^2 = 1/pi`,
so `b_{k,0} = mu_k/pi`; the 1/pi is absorbed into "the graph" in Theorem 1.1, and the worked
example (7.5), p. 53, writes `b_n ≃ (h/pi) sum b_{n,k} h^k` with its own `e^{-2S/h}`
bookkeeping. Cite Theorem 7.1 (as the paper does), not Theorem 1.1, for constants. Theorem 1.1
and Theorem 7.1 agree that the full Laplacian's nonzero eigenvalues appear. (The (7.5) example
also refers to an "Assumption H(1,2)" that v4 never defines; irrelevant here.)

Constants kept: `DeltaE`, `a`, `b`, the `|det H_s|` factorization, `|lambda_-(H_s)| = 2-2a`,
`kappa ≈ 0.0308782`, the characteristic polynomial and `3 - sqrt5` (multiplicity 3) are all
consistent with the check above.

## 3. Draft LaTeX

Replaces the second paragraph of `sec:six` (from "By Theorem~\ref{thm:six-census} the only
local minima" through eq:sixgap). The first paragraph and the closing sentence stay. Note on
annotations: following `notes/formal-annotation-conventions.md`, `\uses` in the statement is
the conceptual dependency, and the proof repeats `\uses` and carries `\imports` as at
body.tex `thm:graph`/`Bovier:capacitary-identity`. Registry key `Michel:witten-laplacian`
exists in `verification/imported-sources.json`. The claim map will need a row for
`prop:six-arrhenius` (coverage `absent`) when this is integrated.

```latex
On the quotient $\mathbb T^6/S^1$, a flat $5$-torus, let $L_{\varepsilon,0}=\varepsilon\Delta-\nabla E\cdot\nabla$ be the generator \eqref{eq:generator} with $U=E+6$ and $V=0$. Write $H_m$ and $H_s$ for the Hessians of $E$ on the quotient at a minimum and at an index-one saddle, $\lambda_-(H_s)$ for the negative eigenvalue of $H_s$, and $\Delta_G=3I-A_G$ for the Laplacian of the dodecahedral graph $G$ on the $20$ minima, with eigenvalues $0=\mu_0<\mu_1\le\cdots\le\mu_{19}$.

\begin{proposition}[Order-six Arrhenius law]\label{prop:six-arrhenius}%
\coverage{absent}%
\uses{thm:six-census}%
There is $\varepsilon_0>0$ such that for $0<\varepsilon\le\varepsilon_0$ the operator $-L_{\varepsilon,0}$ has exactly $20$ eigenvalues in $[0,\varepsilon_0]$. They are $0=\lambda_0<\lambda_1\le\cdots\le\lambda_{19}$ with
\[
 \lambda_k=\kappa\,\mu_k\,e^{-\Delta E/\varepsilon}\bigl(1+O(\varepsilon)\bigr),\qquad
 \kappa=\frac{|\lambda_-(H_s)|}{2\pi}\sqrt{\frac{\det H_m}{|\det H_s|}},\qquad k=1,\ldots,19.
\]
In particular the spectral gap satisfies
\begin{equation}\label{eq:sixgap}
 \lambda_1\sim (3-\sqrt5)\,\kappa\, e^{-\Delta E/\varepsilon},
\end{equation}
and $\lambda_1=\lambda_2=\lambda_3$ to leading order.
\end{proposition}

The proof applies Michel's generalized Eyring--Kramers theorem for Morse functions whose minima and saddles need not satisfy the generic assumption of Helffer--Klein--Nier~\cite{michel}. In his labelling one global minimum is chosen as a root and every other minimum is classified relative to it. The only input from this paper is the landscape of Theorem~\ref{thm:six-census}; the content of the proof is the identification of Michel's interaction matrix with a multiple of the incidence matrix of $G$.

\begin{proof}
\emph{Reduction to the Witten Laplacian.} Put $\phi=E/2$ and $h=\varepsilon$, and let $\Delta_\phi=-h^2\Delta+|\nabla\phi|^2-h\Delta\phi$ be the semiclassical Witten Laplacian on functions in Michel's normalization~\cite[(2.1)]{michel}. A direct computation gives $e^{\phi/h}\Delta_\phi e^{-\phi/h}=h(-h\Delta+2\nabla\phi\cdot\nabla)=\varepsilon(-L_{\varepsilon,0})$, and $v\mapsto e^{-\phi/h}v$ is unitary from $L^2(e^{-E/\varepsilon}\dvol)$ onto $L^2(\dvol)$. Hence the spectrum of $-L_{\varepsilon,0}$ is $\varepsilon^{-1}$ times that of $\Delta_\phi$. The function $\phi$ is Morse on the compact manifold $\mathbb T^6/S^1$, which has no boundary, so Michel's framework applies~\cite[Section~2]{michel}. In particular $\Delta_\phi$ has exactly $20$ eigenvalues in $[0,\varepsilon_0h]$, the lowest equal to $0$; this gives the count in the statement.

\emph{Michel's labelling.} By Theorem~\ref{thm:six-census} the only critical points of $E$ below the saddle level $E_s=-6+\Delta E$ are the $20$ nondegenerate minima. By Morse theory the sublevel set $\{E<E_s\}$ therefore has $20$ components, one well around each minimum. The two descending trajectories of each saddle end at the two distinct endpoints of an edge of $G$, so every saddle is separating in Michel's sense~\cite[Definition~2.1]{michel}, the separating saddle values are the single value $\sigma_2=E_s/2$ together with the fictive value $\sigma_1=+\infty$, and two minima share at most one saddle. Choose any minimum $\underline m$ as the root $m_{1,1}$. The other $19$ minima are the minima $m_{2,j}$ of the wells not containing $\underline m$. For each of them $\sigma(m)=\sigma_2$, its height is $S(m)=\sigma_2-\phi(m)=\Delta E/2$, and the component of $\{\phi<\sigma_1\}$ containing it is the whole torus, so its associated minimum is $\hat m(m)=\underline m$. Since $\phi(\hat m(m))=\phi(m)$, each non-root minimum is of type~II~\cite[Definition~2.3]{michel}. The closures of the $20$ wells meet at the saddles and $G$ is connected, so the $19$ non-root minima form one equivalence class $\alpha$~\cite[Definition~2.5]{michel}, of type~II, with $p(\alpha)=1$~\cite[(2.16)]{michel}; the root forms the excluded class $\{\underline m\}$. All $30$ saddles lie in $\mathcal V^{(1)}_\alpha$, the augmented set $\widehat{\mathcal U}^{(0)}_\alpha$ consists of all $20$ minima, root included, and for each saddle $s$ the points $m_1(s),m_2(s)$ are the two endpoints of the corresponding edge, with $m_2(s)=\underline m$ on the three edges at the root~\cite[Lemma~3.3]{michel}.

\emph{The interaction matrix.} Every set $\widehat H_\alpha(m)$ is $\{m\}$, so Michel's weights are $h_\phi(m)=|\det\operatorname{Hess}\phi(m)|^{1/4}=(\det H_m/2^5)^{1/4}$ at every minimum, including the root, and $h_\phi(s)=(|\det H_s|/2^5)^{1/4}$ at every saddle; the negative eigenvalue of $\operatorname{Hess}\phi(s)$ is $\hat\lambda_1(s)=\lambda_-(H_s)/2$~\cite[(4.7)]{michel}. Theorem~7.1 of~\cite{michel} applies to $\alpha$ and concerns the matrix $\Upsilon^\alpha$ with rows indexed by the saddles and columns by $\widehat{\mathcal U}^{(0)}_\alpha$,
\[
 \Upsilon^\alpha_{s,m}=\pi^{-1/2}|\hat\lambda_1(s)|^{1/2}\Bigl(\frac{h_\phi(m_1(s))}{h_\phi(s)}\delta_{m,m_1(s)}-\frac{h_\phi(m_2(s))}{h_\phi(s)}\delta_{m,m_2(s)}\Bigr).
\]
Because the weights are equal across minima and across saddles, and the dimensional factors $2^{-5}$ cancel in the ratio,
\[
 \Upsilon^\alpha=\sqrt\kappa\,B^\top,\qquad
 \Bigl(\frac{|\hat\lambda_1(s)|}{\pi}\,\frac{h_\phi(m)^2}{h_\phi(s)^2}\Bigr)^{1/2}
 =\Bigl(\frac{|\lambda_-(H_s)|}{2\pi}\sqrt{\frac{\det H_m}{|\det H_s|}}\Bigr)^{1/2}=\sqrt\kappa ,
\]
where $B\in\R^{20\times30}$ is the incidence matrix of $G$ oriented by $s\mapsto(m_1(s),m_2(s))$: $B_{m,s}=1$ if $m=m_1(s)$, $-1$ if $m=m_2(s)$, and $0$ otherwise. Each minimum lies on three edges and adjacent minima share exactly one, so
\[
 \Upsilon^{\alpha,*}\Upsilon^\alpha=\kappa\,BB^\top=\kappa\,(3I-A_G)=\kappa\,\Delta_G .
\]
The root column is part of $\Upsilon^\alpha$: the type~II quasimodes of the class combine the non-root wells with the root well, so the full Laplacian $\Delta_G$ appears, not the Laplacian grounded at $\underline m$. Since $G$ is connected, the kernel of $\Delta_G$ is spanned by the constants and the nonzero singular values of $\Upsilon^\alpha$ are $\sqrt{\kappa\mu_k}$, $k=1,\ldots,19$, which is the number $\#\mathcal U^{(0)}_\alpha=19$ required by the theorem.

\emph{From singular values to eigenvalues.} By~\cite[Theorem~7.1]{michel} the interaction matrix $\mathscr L^\alpha$ has exactly $19$ singular values $\rho_{\alpha,k}(h)=h^{1/2}\zeta_{\alpha,k}(h)e^{-\Delta E/(2h)}$, where $\zeta_{\alpha,k}$ has a classical expansion with leading term $\sqrt{\kappa\mu_k}$. By~\cite[Theorems~5.8 and~2.8]{michel} the nonzero small eigenvalues of $\Delta_\phi$ are the eigenvalues $\rho_{\alpha,k}(h)^2$ of $\mathcal M^\alpha=\mathscr L^{\alpha,*}\mathscr L^\alpha$, up to a factor $1+O(e^{-c/h})$, and the excluded root class contributes the eigenvalue $0$. Thus the eigenvalues of $\Delta_\phi$ are $h\,\kappa\mu_k\,e^{-\Delta E/h}(1+O(h))$, and dividing by $h=\varepsilon$ gives the formula for $\lambda_k$. The smallest nonzero root of the characteristic polynomial $\lambda(\lambda-5)^4(\lambda-3)^4(\lambda-2)^5(\lambda^2-6\lambda+4)^3$ of $\Delta_G$ is $\mu_1=3-\sqrt5$, a triple root, which gives \eqref{eq:sixgap}.
\uses{thm:six-census}%
\imports{Michel:witten-laplacian}%
\end{proof}

The rate $\kappa e^{-\Delta E/\varepsilon}$ is the Eyring--Kramers rate across a single saddle, so Proposition~\ref{prop:six-arrhenius} says that, to leading order, the slow spectrum is that of the symmetric random walk on the dodecahedron that jumps along each edge at this rate. With the saddle coordinates $a=\tfrac12(\sqrt{2\sqrt2-1}+\sqrt2-1)$ and $b=\tfrac12(\sqrt{2\sqrt2-1}-\sqrt2+1)$ of Appendix~\ref{app:six}, the Hessian factorization gives $\det H_m=9$, $|\lambda_-(H_s)|=2-2a$ and
\[
 |\det H_s|=(2-2a)(2+2b)(12ab)(2a^2-2b^2+2a+2b),
\]
whence $\kappa\approx0.0308782$.
```

Integration notes for the drafted text:
- The sentence "Because the minima are nondegenerate with `det H_m=9` ..." in paragraph one can
  stay; `det H_m=9` is repeated in the closing paragraph only for the `kappa` evaluation and
  may be dropped there.
- The old paragraph's Michel sentences ("concerns a Morse function ... type-II minima, those
  whose associated deeper minimum lies at the same level", "Every minimum has height ... for
  every class", "Every minimum is global, so each is of type II", "Conjugating ...") are all
  superseded by the proof.
- If the order-six evidence bundle (`six-mode-dodecahedron`) certifies the Hessian data
  (`det H_m`, `lambda_-(H_s)`, `|det H_s|`), add `\evidence{six-mode-dodecahedron}%` to the
  proof; not checked here.
- `imported-sources.json` entry `Michel:witten-laplacian` is accurate as written; its
  `matched` field could add "the root column is retained (type II), so Upsilon^* Upsilon =
  kappa times the full graph Laplacian".

## 4. Other defects in the current `sec:six` use of Michel

1. "Every minimum is global, so each is of type II": violates Michel's convention. Type is
   defined only on `U̲^(0)`, the minima other than the chosen root, through
   `phi(m̂(m)) = phi(m)` (Def. 2.3); the root is not classified. (Referee Major 8.)
2. "a class ... consists of type-II minima, those whose associated deeper minimum lies at the
   same level": `m̂(m)` is not "deeper"; (2.8) gives only `phi(m̂(m)) <= phi(m)`, and type II
   is the equality case.
3. "so `p(alpha)=1` for every class": there is exactly one class in `A̲` (the 19 non-root
   minima); the root class `{m̲}` is excluded and has `S = +inf`.
4. The separating-saddle hypothesis (`V^(1)` = all 30 saddles, Def. 2.1) is used but never
   checked; it needs the Morse-theory sentence in the draft (and the simple-graph fact that
   two minima share at most one saddle, which is what makes `Upsilon` an incidence matrix).
5. "Every minimum has height `DeltaE/2`": the root's Michel height is `+inf`; only the 19
   non-root minima have `S = DeltaE/2`.
6. The operator `L_{eps,0}` is defined in `eq:generator` with `U=E+15` for ten oscillators;
   the order-six section uses it on `T^6/S^1` without restating `U=E+6` (harmless for the
   spectrum, but undefined as written).
7. "Conjugating `eps(-L_{eps,0})` by `e^{-E/(2 eps)}`" leaves the direction ambiguous; the
   correct identity is `e^{-phi/h}(eps(-L)) e^{phi/h} = Delta_phi`, plus the unitary change of
   weighted space. The draft states it.
8. The error term is never stated; Michel gives a classical expansion, so the relative error is
   `O(eps)` (not `O(e^{-c/eps})`, which applies only to the passage from `M^alpha` to
   `Delta_phi`). The draft states `1+O(eps)`.
9. The multiplicity three of `lambda_1` (triple root `3-sqrt5`) is not mentioned; it matters
   for reading `lambda_1` as "the" gap mode.
10. Theorem 1.1 of Michel, if a reader checks it, drops the `1/pi` that Theorem 7.1 carries; the
    paper correctly cites Theorem 7.1, and the draft pins all constants to it.
