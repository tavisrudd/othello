# Height inputs at the fibre $u=3/2$

The arithmetic replay checks the recorded finite coefficients, the two
retained contours for each real entry, and their rational interval assembly.
It does not regenerate the specialized Fano geometry or the Green integrals.
This guide identifies those inputs and the conventions needed to use them.
The construction and its general height formulas are from [H]; the family,
reciprocal transport and named cycles are from [F].

## Cycles and normalization

Put

```math
 z=(5u^2-729)/(u^2-5),\qquad w=729/z,\qquad c=3u/z.
```

At the named fibre these are $261,81/29,1/58$. The common minimal target
is $E:y^2=x^3-3024x-26136$; its short-coordinate map divides by
$96^2,96^3$. Use both based markings $\pm\sqrt z$ for the direct
surface sum $V_A$, transported by the normalized Vélu three-isogeny, and
both $\pm27/\sqrt z$ for $V_B$, transported by the reciprocal
isomorphism dividing coordinates by $c^2,c^3$. These are proper
pushforward sums with multiplicity, not averages of the two markings.
Their signed projections are the named full-trace classes $A,B$, with
the half-trace identification for odd differences specified in [F].

For $N=2^5 5!=3840$, write
$\mathcal S=\sum_g\det(g)g_*$,
$T_{ij}=m_*(V_i\times\mathcal S V_j)$, and
$D_{ij}=T_{ij}+[-1]^*T_{ij}$.
The direct frame $F_A$ has zero finite geometric base orders and chordal
residue one. The primitive mixed frame $F_0$ has deck norm one and
abscissa norm $G^2$, with $G=P(u,Z)/P(-u,Z)$ primitive and free of
parameter factors. The reciprocal tensor frame satisfies
$\operatorname{Nm}_{\psi^{\times5}}F_B=F_A(w)$.
Clear its tensor power before taking orders and divide afterwards.

Valuations satisfy $v_p(p)=1$, also on coefficient extensions. With
probability Haar measure, the finite contribution is
$\nu_p(F)\log p/(2N)$, where
$\nu_p(F)=\int v_p(F)\,d\mu_p$; the real contribution is
$-(2N)^{-1}\int\log|F|\,d\mu_\infty$.
Pushforward of probability Haar under the one-way three-isogeny gives
$\nu(F_B)=\nu(F_A(w))/243$. The same factor applies at three and at
the real place.

## Finite-place coefficients

The entries in this table already include division by $2N=7680$.

| Place | $AA/\log p$ | $AB/\log p$ | $BB/\log p$ |
|---|---:|---:|---:|
| $2$ | $0$ | $0$ | $0$ |
| $3$ | $46656$ | $0$ | $384$ |
| $11$ | $0$ | $144$ | $0$ |
| $29$ | $0$ | $0$ | $-3040/9$ |
| Other primes | $0$ | $0$ | $0$ |

At two, both $z+27$ and $w+27$ have valuation five, so [H]'s closed
dyadic-disk formula gives zero diagonal means. At three the direct
type-II scalar is $C=537477120$. The fine-chart formula
$\nu_3(F_A(t))=2C\,v_3(t)/6$, at valuations two and four, gives
$358318080,716636160$. Divide the latter by $243$ before dividing
both by $7680$. The mixed means vanish on the circles
$v_2(u)=-1$ and $v_3(u)=1$: finite lists of based surface reductions
exclude horizontal zeros and poles of a generic good-model probe; its
valuation is constant on the circle, while deck reflection inverts its
norm. The support argument is essential to this use of deck symmetry.

At eleven, the section has
$(u^2-5)/11=-1/4$ and reductions
$(\bar u,\bar e,\bar z,\bar w)=(7,8,8,10)$.
It meets the positive exceptional component transversely. All four
marked cubics are smooth there, and the good fivefold's generic point
avoids the horizontal addition divisors. The primitive abscissa equation
has exceptional order $17694720$; its squared norm over the $32$
elliptic sheets gives $2\cdot17694720/(32\cdot7680)=144$.
The diagonal generic arithmetic orders are zero.

At twenty-nine the marked semistable comparison uses $z=s^2$ and
$s^2=9\cdot29$. The node lengths of
$(R_z,E_z,R_w,E_w)$ are $(2,6,6,2)$ in marking units. The labelled
geometric wall calculation gives reciprocal relative mean $253952/3$.
The absolute family-frame identity order is $-2678784$, fixed by the
zero generic arithmetic offset and the one-way norm. Thus its Haar mean
is $-7782400/3$, giving $-3040/9$. Direct and mixed means are zero.
An ordinary rational frame normalized to identity order zero instead
gives $496/45$; it requires a compensating change at the real place.
It cannot replace the displayed coefficient while retaining the recorded
real endpoints.

For every other prime, the four marked homogeneous pencils are smooth
and their based maps extend over the good elliptic model. The homogeneous
criterion includes the pencil's infinity chart at five. The omitted
parameter factors specialize to
$-11/4,-2871/4,-99/4$, where $2871=9\cdot11\cdot29$.
Proper addition images have dimension at most four in the fivefold, so
they miss its generic point; zero generic arithmetic frame orders then
give zero Gauss orders. These are specialization arguments, not an
inference from the displayed finite table.

## Green transport and retained contours

The diagonal potential $D(s)$, $s=1/u$, is chordal-normalized by
$D(0)=0$. A regular primitive starts at
$r=(u-\sqrt{27})^{1/6}=0$, reaches $u=7$, changes from the type-II
gauge to the infinity gauge, and is matched to the chordal anchor.
The corrected Chen expression includes
$-14580\log|1-27s^2|+82080\log|1-5s^2|$.
From the same matching state, detours of imaginary heights $1/12$
and $1/8$ reach $s=2/3$ and $s=1/18$. They establish respectively
the retained $AA=D(2/3)$ and $BB=D(1/18)/243$ inputs.

For the mixed entry, the ordered real roots at $X=u^2=0$ orient the
periods. Three integral monodromies calibrate the primitive through an
18-by-6 real system. Both marked systems are transported to seven;
their signed degree-three period matrix is
$\left(\begin{smallmatrix}0&-1\\3&-3\end{smallmatrix}\right)$,
acting on the reciprocal primitive by its transposed fifth symmetric
power divided by $243$. The elliptic cup is $4$, the period cup is
$8\pi i$, and the source carries $(2\pi i)^{-3}$.
The CM value at $u=i\sqrt{27}$ fixes the mixed constant. The corrected
potential includes
$(4860/\sqrt{27})\log|(u-\sqrt{27})/(u+\sqrt{27})|$.
The routes from seven through $7+3i,3/2+3i$, and through $4+4i$,
give the retained rectangle and triangle inputs at $3/2$.

Every subdivision must satisfy denominator and Cauchy-tail bounds, with
incoming errors propagated through periods, fifth powers, primitives,
Hodge solves and Chen integrals. The two contours agree at the stored
outward 18-decimal endpoints. They share the differential system,
initial conditions and ball implementation; they are not independent
implementations. The paper-local rational checker verifies those records
and adds the finite terms, giving

```math
231288910.339036595154\le
|H_{AA}H_{BB}-H_{AB}^2|
\le231288910.339036595155.
```

## Source and replay scope

The detailed specializations and transport driver are retained in the
[historical height supplement of H](https://github.com/tavisrudd/sym5-fano-heights/tree/6293ccaba3e651a5911dc1761e94d2445365e70b/verification/family-heights).
Its `proof/finite.org`, `small-primes.org`, `exceptional.org`,
`multiplicative.org` and `real.org` contain the arguments summarized here.
That source version also contains `verification/green/` and the nine
Green inputs pinned by the supplement's `dependencies.json`. Its driver
copies those adjacent public inputs; it does not require extraction from
another repository.

From a source checkout containing that historical supplement, its
documented full numerical replays are:

```sh
uv run --no-project --with-requirements verification/green/requirements.txt bash verification/family-heights/replay.sh --transport diagonal
uv run --no-project --with-requirements verification/green/requirements.txt bash verification/family-heights/replay.sh --transport mixed
uv run --no-project --with-requirements verification/green/requirements.txt bash verification/family-heights/replay.sh --transport assemble
```

They require python-flint 0.9.0; the recorded reference environment used
Python 3.12.12 and FLINT 3.6.0. The historical driver compares regenerated
bytes with retained certificates. It is absent from the streamlined
current height sources and is not invoked by this note's compact replay.
These commands describe the supplied historical implementation; no new
Green integration or geometric regeneration was performed for this guide.
The height records are consequently imported computer-assisted inputs to
the present arithmetic verification. Their geometric proofs and validated
integration bounds remain part of the stated trust boundary.

[H]: https://doi.org/10.5281/zenodo.24852205 "Tavis Rudd, Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve"
[F]: https://doi.org/10.5281/zenodo.24882643 "Tavis Rudd, Selmer Rank in a Symmetric Fifth-Power Family"
