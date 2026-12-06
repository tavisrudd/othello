# An Infinite-Dimensional Symmetric-Fifth Griffiths Group on the Fifth Power of 176c2

C1365 Stage 2 proof text, December 2026.

## Statement

Let $E$ be the elliptic curve $y^2=x^3-x^2-77x+289$ over $\mathbf Q$ (Cremona 176c2,
no complex multiplication). Let $\Pi$ be the symmetric-fifth projector on $E^5$ of
[B, Definition def:projector], and write $\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$
for the image of $\Pi$ on codimension-three cycles homologous to zero modulo
algebraic equivalence, with rational coefficients. Let $B$ be the second Fano cycle
of [B, Definition def:cycles-AB].

**Theorem (thm:tower).** There are an integer $N_0\ge3$ divisible by three and
codimension-three cycles $\beta_N$ on $E^5$, one for each $N\equiv0\pmod 3$ with
$N\ge N_0$, such that $\beta_N$ is defined over a number field of degree at most
$2\cdot3^N$ with solvable Galois closure, and the classes of
$$B,\ \beta_{N_0},\ \beta_{N_0+3},\ \beta_{N_0+6},\ \dots$$
in $\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$ are linearly
independent over $\mathbf Q$. The same holds in
$\Pi\operatorname{Griff}^3(E^5_{\mathbf C})_{\mathbf Q}$. In particular both groups
are infinite-dimensional.

Any $N_0\ge3$ divisible by three works once $3^{N_0}$ is at least the level of the
3-adic image of an elliptic curve 3-isogenous to $E$ (Lemma lem:transitive); an
explicit value is not needed.

**Idea.** The cycles come from the Fano surfaces of the icosahedral pencil at the
points of a 3-isogeny tower on $X_0(3)$ starting at the point $w=-729/11$ that gives
$B$. Modulo 23 the tower can be steered along the horizontal 3-isogeny cycle of the
reduction of $E$, which has period three, so every third member reduces to the same
marked cubic as $B$ at a prime of degree one, and inherits the nonzero local class of
$B$ at 23. For independence, each new member $t_N$ has two Galois conjugates over
all earlier fields that reduce, at a sibling prime with residue field
$\mathbf F_{529}$, to a member of the family whose root curve is the twist with 493
points. Frobenius there has no eigenvalue one on $\operatorname{Sym}^5T_7(-2)$ modulo
seven, so the whole local cohomology group vanishes. A Galois element fixing every
earlier class but carrying the sibling prime to the degree-one prime therefore moves
$\beta_N$. In the 2-isogeny tower of Shnidman and Sweeting [SS, §13] the same step is
done with quadratic characters and a norm computation, which does not survive a
cubic tower; here no independence of characters is needed.

## Sources and trust map

- [B] *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric
  Fifth Power of an Elliptic Curve*, papers/sym5-fano-selmer. Statements are cited by
  their LaTeX labels.
- [F] *Selmer Rank in a Symmetric Fifth-Power Family*, papers/sym5-fano-family.
- [SS] A. Shnidman, N. Sweeting, *Nonvanishing of modified diagonal classes via
  semistable reduction*, arXiv:2612.00336, §13 (context only; not used in proofs).
- [C] The computation notes/C1365/tower23.py with output tower23.json (exact
  arithmetic in pure Python).
- Background theorems used without re-consultation: Serre's open image theorem for
  non-CM elliptic curves over $\mathbf Q$; Tate local duality and the local Euler
  characteristic formula; Hensel's lemma; the moduli interpretation of $X_0(3)$.

| Input                                    | Status                           | Where used              |
|------------------------------------------|----------------------------------|-------------------------|
| Mod-7 image of E is GL_2(F_7)            | imported [B, prop:image]         | lem:torsion-free        |
| Lambda_23(cl B) nonzero                  | imported [B, prop:independence]  | lem:local-23            |
| Step 7 of [B, thm:graph-functional]      | imported, restated               | lem:local-23            |
| Smooth marked reductions, r = +-3 mod 23 | imported [B, lem:smoothness]     | lem:smooth-locus        |
| Openness of U; relative cycles           | imported [F, Section 2], adapted | lem:smooth-locus        |
| H^1(L,V) = 0 at good places away from 7  | imported [F, lem:away]           | lem:local-h1            |
| Alg. trivial classes have zero AJ image  | imported [B, prop:griffiths]     | lem:aj-alg              |
| Period three; 493 points over F_529      | computational [C]                | lem:crater, lem:sibling |
| Serre's open image theorem               | background                       | lem:transitive          |
| Everything else                          | proved here                      |                         |

## 1. Conventions

$T_7$ is the covariant Tate module. For an elliptic curve $R$ over a field of
characteristic $\ne7$ put $T_R=\operatorname{Sym}^5T_7(R)(-2)$ and $V_R=T_R\otimes\mathbf Q_7$;
write $T=T_E$, $V=V_E$. By [B, prop:sym5-projector], for a cycle $Y$ with $\Pi Y=Y$ on
$R^5$ over a field $k$ the cycle is homologically trivial and its class
$\mathrm{cl}(Y)$ lies in $\Pi H^6(R^5,\mathbf Z_7(3))=H^1(k,T_R)$. An isogeny
$\psi\colon R\to R'$ of degree prime to seven, defined over $k$, induces a
$G_k$-isomorphism $\psi_*\colon T_R\to T_{R'}$, commutes with $\Pi$ [B, proof of
prop:reciprocal-pair], and satisfies $\mathrm{cl}(\psi^{\times5}_*Y)=\psi_*\mathrm{cl}(Y)$.

For a number field $L$, a prime $\mathfrak P$ of $L$, and a class $y\in H^1(L,M)$,
$\operatorname{loc}_{\mathfrak P}y\in H^1(L_{\mathfrak P},M)$ is the restriction to a
decomposition group at a chosen place of $\overline{\mathbf Q}$ above $\mathfrak P$.
Whether it vanishes does not depend on the choice. If $L/\mathbf Q$ is Galois and
$\sigma\in G_{\mathbf Q}$, conjugation by $\sigma$ and the action of $\sigma$ on $M$
give an isomorphism $H^1(L_{\mathfrak P},M)\to H^1(L_{\sigma\mathfrak P},M)$
carrying $\operatorname{loc}_{\mathfrak P}y$ to
$\operatorname{loc}_{\sigma\mathfrak P}(\sigma y)$. $\quad$(1)

## 2. Galois cohomology

**Lemma lem:local-h1.** Let $L$ be a finite extension of $\mathbf Q_p$, $p\ne7$, and
$R$ an elliptic curve over $L$ with good reduction. Then
$H^0(L,V_R)=H^1(L,V_R)=0$, and the connecting map gives an isomorphism
$(V_R/T_R)^{G_L}\to H^1(L,T_R)$, natural in $L$. Consequently, for a finite
extension $L'/L$, restriction $H^1(L,T_R)\to H^1(L',T_R)$ is injective, and
$H^1(L,T_R)=0$ if and only if $(T_R/7T_R)^{G_L}=0$.

*Proof.* Imported from [F, lem:away], whose good-reduction case is written for any
finite extension of $\mathbf Q_p$: the arithmetic Frobenius has eigenvalues of
absolute value $q^{1/2}\ne1$ on $V_R$, so $H^0=0$; $V_R^\vee(1)\cong V_R$ and local
duality give $H^2=0$; the Euler characteristic is zero, so $H^1=0$. The sequence
$0\to T_R\to V_R\to V_R/T_R\to0$ then gives the isomorphism, and restriction on
$H^1$ corresponds to the inclusion of invariants. The 7-torsion of $V_R/T_R$ is
$7^{-1}T_R/T_R\cong T_R/7T_R$, so the invariants vanish exactly when those of
$T_R/7T_R$ do. $\square$

**Lemma lem:torsion-free.** Let $L$ be a number field whose Galois closure over
$\mathbf Q$ is solvable, and $\chi$ a character of $G_L$ of order at most two. Then
$H^0(L,T/7T\otimes\chi)=0$, and $H^1(L,T\otimes\chi)$ is torsion-free.

*Proof.* By [B, prop:image] $G_{\mathbf Q}$ acts on $E[7]$ through
$\mathrm{GL}_2(\mathbf F_7)$. Let $\widetilde L$ be the Galois closure of $L$ and $N$
the image of $G_{\widetilde L}$, a normal subgroup with solvable quotient. Then
$N\cap\mathrm{SL}_2(\mathbf F_7)$ is normal in $\mathrm{SL}_2(\mathbf F_7)$; if it were
contained in $\{\pm1\}$, the quotient would map onto the simple group
$\mathrm{PSL}_2(\mathbf F_7)$, which is not solvable. So $N\supset\mathrm{SL}_2(\mathbf F_7)$.
On $T/7T\otimes\chi$ the group $\mathrm{SL}_2(\mathbf F_7)\cap\ker\chi$ acts through
$\operatorname{Sym}^5$ of the standard representation (the twists by the cyclotomic
character and by $\chi$ are trivial on it, and $\ker\chi$ has index at most two, so it
still contains $\mathrm{SL}_2(\mathbf F_7)$ because $\mathrm{SL}_2(\mathbf F_7)$ has no
subgroup of index two). $\operatorname{Sym}^5$ of the standard representation is
irreducible and nontrivial for $\mathrm{SL}_2(\mathbf F_7)$, since $5<7$. Hence the
invariants vanish, and
$0\to H^0(L,T\otimes\chi)/7\to H^0(L,T/7\otimes\chi)\to H^1(L,T\otimes\chi)[7]\to0$
gives the second claim. $\square$

## 3. The crater at 23

Let $t$ be the Hauptmodul $(\eta(\tau)/\eta(3\tau))^{12}$ of $X_0(3)$. By
[F, rem:fricke] the root curve $R_t$ and quotient curve $E_t$ of [F, §2] satisfy
$j(E_t)=J_1(t)=(t+27)(t+243)^3/t^3$ and $j(R_t)=J_3(t)=(t+27)(t+3)^3/t$, and
the family isogeny $\phi_t\colon R_t\to E_t$ has degree three. Thus a point
$t\in Y_0(3)(\overline{\mathbf Q})$ corresponds to the pair $(E_t,C_t)$ with
$E_t/C_t\cong R_t$, and the Fricke involution is $t\mapsto729/t$.

*Forward neighbours.* For $t\notin\{0,\infty\}$ with $j(R_t)\ne0,1728$, the points
$t'$ with $E_{t'}\cong R_t$ and $C_{t'}\ne\ker\phi_t$ (the non-backtracking
neighbours; $(R_t,\ker\phi_t)$ is the Fricke point $729/t$) are the
roots of the monic cubic
$$g_t(X)=\frac{(X+27)(X+243)^3-J_3(t)X^3}{X-729/t},$$
the omitted root $729/t$ being the Fricke (backtracking) point. Since
$\operatorname{Aut}(R_t)=\{\pm1\}$ preserves every subgroup, distinct 3-subgroups of
$R_t$ give distinct points of $X_0(3)$, and the three non-backtracking subgroups give
the three roots of $g_t$ bijectively and $G$-equivariantly for any $G$ fixing $t$.

At $w=-729/11$: $J_3(w)=j(E)=-199794688/1331$ and $R_w\cong E$ over $\mathbf Q$ by
$\kappa=\kappa_0\circ\kappa_w$ [B, lem:models]; $w\equiv9\pmod{23}$.

**Lemma lem:crater (computational [C]).**
1. $\#E(\mathbf F_{23})=21$, $a_{23}=3$, and the Frobenius discriminant is $-83$.
2. Put $\bar t_0=9$. For $i=0,1,2$ the reduction of $g_{\bar t_i}$ modulo 23 has
   three distinct roots: one root $\bar t_{i+1}\in\mathbf F_{23}$ and two
   $\mathbf F_{23}$-conjugate roots in $\mathbf F_{529}\setminus\mathbf F_{23}$; the
   Fricke point $729/\bar t_i$ is a fourth, distinct root of the quartic. The
   $\mathbf F_{23}$-roots are $\bar t_1=1$, $\bar t_2=13$, $\bar t_3=9=\bar t_0$.
3. The root models $R_{\bar t_i}$ are nonsingular with $21,21,27$ points over
   $\mathbf F_{23}$.

The period three in (2) is the class-group fact that the primes above 3 in
$\mathbf Q(\sqrt{-83})$ have order three ($h(-83)=3$; $(5+\sqrt{-83})/2$ has norm 27);
[C] checks both.

**Lemma lem:sibling (computational [C], then proved).** Let $t'\in\mathbf F_{529}$ be
either non-$\mathbf F_{23}$ root of $g_{13}$ modulo 23 ($t'=3\pm7i$, $i^2=-1$). The
root model $R_{t'}$ is nonsingular and $\#R_{t'}(\mathbf F_{529})=493$. Consequently,
if $L$ is a finite extension of $\mathbf Q_{23}$ with residue field $\mathbf F_{529}$
and $R$ is an elliptic curve over $L$ with good reduction isomorphic to $R_{t'}$,
then $H^1(L,T_R)=0$.

*Proof.* The count is [C] (a character sum, replayed by the group law: random points
are killed by 493 and not by 567). The trace of Frobenius over $\mathbf F_{529}$ is
$529+1-493=37$, so its eigenvalues on $R[7]$ are the roots of
$x^2-37x+529\equiv x^2-2x+4\pmod7$, namely $3$ and $6$. On $T_R/7T_R$ the eigenvalues
are $3^a6^{5-a}\cdot529^{-2}$, $0\le a\le5$, which are $\{3,5,6\}$ each twice; none is
$1$. Lemma lem:local-h1 gives $H^1(L,T_R)=0$. $\square$

The same computation on the crater gives eigenvalues $\{1,2,4\}$ each twice over
$\mathbf F_{23}$ for $R_9$, so there the local group is not forced to vanish (it
contains the nonzero class of Lemma lem:local-23). The 493-point curve is the twist of the
$\mathbf F_{529}$-isogeny class of $\bar E$, which has $567=7\cdot81$ points; with the
untwisted model the sibling group would not vanish.

## 4. The tower

Let $E'=E_w$, so that $E'/C_w\cong R_w\cong E$, and let
$\rho\colon G_{\mathbf Q}\to\mathrm{GL}_2(\mathbf Z_3)$ be the action on $T_3(E')$.

**Construction.** Put $K_0=\mathbf Q$, $t_0=w$, $P_0=(23)$. Suppose $t_{N-1}\in K_{N-1}$
and a prime $P_{N-1}$ of $K_{N-1}$ with completion $\mathbf Q_{23}$ and
$t_{N-1}\equiv\bar t_{(N-1)\bmod3}\pmod{P_{N-1}}$ are given. The coefficients of
$g_{t_{N-1}}$ are integral at $P_{N-1}$ because $t_{N-1}$ is a unit there, and by
Lemma lem:crater(2) and Hensel's lemma
$$g_{t_{N-1}}=(X-a)\,q(X)\quad\text{over }(K_{N-1})_{P_{N-1}}=\mathbf Q_{23},$$
with $a\equiv\bar t_{N\bmod3}$ and $q$ irreducible, unramified, with roots reducing to
the two $\mathbf F_{529}$-roots. Let $t_N$ be a root of $g_{t_{N-1}}$ in
$\overline{\mathbf Q}$, $K_N=K_{N-1}(t_N)$, with the embedding sending $t_N$ to $a$ at
a prime $P_N$ over $P_{N-1}$. Then $(K_N)_{P_N}=\mathbf Q_{23}$ and
$t_N\equiv\bar t_{N\bmod3}\pmod{P_N}$. Every prime of $K_N$ above $P_{N-1}$ at which
$t_N$ reduces to a root of $q$ has completion the unramified quadratic extension
$\mathbf Q_{529}$; call such a prime a *sibling prime* $Q'_N$. When $g_{t_{N-1}}$ is
irreducible over $K_{N-1}$, exactly one sibling prime exists.

Since $t_N\equiv9\pmod{P_N}$ whenever $3\mid N$, Lemma lem:crater(2) gives
$$t_N\equiv w\pmod{P_N},\qquad N\equiv0\pmod 3. \tag{2}$$

**Moduli.** The chain $t_0,\dots,t_N$ is a non-backtracking path of 3-isogenies
$E'\to R_{t_0}\to R_{t_1}\to\dots\to R_{t_N}$, so (up to the identifications of
§3) it is a cyclic subgroup $\mathcal C_{N+1}\subset E'[3^{N+1}]$ of order $3^{N+1}$
with $\mathcal C_{N+1}\supset\mathcal C_N$, and
$E'/\mathcal C_{N+1}\cong R_{t_N}$ over $\overline{\mathbf Q}$. The bijection of §3 at
each step shows: an element of $G_{\mathbf Q}$ fixing $\mathcal C_{N+1}$ fixes
$t_0,\dots,t_N$; and an element fixing $t_0,\dots,t_{N-1}$ and $\mathcal C_N$ fixes
$t_N$ if and only if it fixes $\mathcal C_{N+1}$. In particular $\mathcal C_{N+1}$ is
$G_{K_N}$-stable, and the Galois closure $\widetilde K_N$ of $K_N$ lies in
$\mathbf Q(E'[3^{N+1}])$, which has solvable Galois group. Also
$[K_N:\mathbf Q]\le3^N$.

**Lemma lem:transitive.** Let $k\ge1$ with $\rho(G_{\mathbf Q})\supset1+3^kM_2(\mathbf Z_3)$
(such $k$ exists by Serre's open image theorem, $E'$ having no complex
multiplication). For $N\ge k$, $G_{\widetilde K_{N-1}}$ acts transitively on the roots
of $g_{t_{N-1}}$; in particular $g_{t_{N-1}}$ is irreducible over
$\widetilde K_{N-1}$, and over every extension of $\widetilde K_{N-1}$ of degree prime
to three.

*Proof.* An element acting trivially on $E'[3^N]$ fixes every cyclic subgroup of
$E'[3^N]$, hence every conjugate of $\mathcal C_N$, hence every conjugate of
$t_0,\dots,t_{N-1}$; so $\rho^{-1}(1+3^NM_2(\mathbf Z_3))\subset G_{\widetilde K_{N-1}}$.
Let $P$ generate $\mathcal C_{N+1}$. For $h=1+3^NM$, $hP=P+u$ with
$u=3^NMP\in E'[3]$, and $u$ runs over all of $E'[3]$ as $M$ varies because $P$ is
primitive. The subgroups $\langle P+u\rangle$ are the cyclic subgroups of order
$3^{N+1}$ containing $\mathcal C_N=\langle3P\rangle$, three in number, which are the
three non-backtracking extensions. By the moduli bijection their $t$-values are the
three roots of $g_{t_{N-1}}$. A cubic with transitive Galois action stays irreducible
over an extension of degree prime to three. $\square$

## 5. Cycles on the tower

**Direct cycles.** For a point $t$ and a square root $s$ of $t$, let $Z_s$ be the
Fano cycle of the marked cubic $X_s$ on $R_t^5$ [B, def:fano-cycle; F, §2], and put
$A_t=\tfrac12(Z_s+Z_{-s})$, one half of the finite pushforward from the marking cover,
a cycle on $R_t^5$ over $\mathbf Q(t)$ with coefficients in $\mathbf Z_{(7)}$ and
$\Pi A_t=A_t$ [F, §2, "direct trace"]. Let $U_{\rm dir}$ be the set of $t$ with $t\ne0$,
$R_t$ nonsingular, and conditions (U2)–(U4) of [F, §2] for the two markings $\pm s$.

**Lemma lem:smooth-locus.** There is an open subscheme $\mathcal U$ of the affine
$t$-line over $\mathbf Z_{(23)}$, containing the closed point $(t=9,\ \mathrm{char}\ 23)$,
over which the marked cubics for $\pm\sqrt t$ are smooth, the curves $D_{\pm\sqrt t}$
and $R_t$ are smooth, the edge-map recipe is defined on a fibrewise dense open subset
of the relative Fano scheme, and $A_t$ extends to a relative cycle on
$\mathcal R^5_{\mathcal U}$. In particular, if $F$ is a number field, $v$ a place of
$F$ with residue field $\mathbf F_{23}$, and $t\in F$ is $v$-integral with
$t\equiv9\pmod v$, then $t\in U_{\rm dir}(F)$, and all these objects are defined and
smooth over the valuation ring $\mathcal O_v$.

*Proof.* Work over the marking curve $\mathcal M:s^2=t$, $t\ne0$, over
$\mathbf Z_{(23)}$, which is finite étale over the punctured $t$-line since 2 is
invertible. Each condition is open on $\mathcal M$ by the arguments of [F, §2, "The
open set U"], which use only properness and smoothness and apply verbatim over
$\mathbf Z_{(23)}$: the singular locus of the family of marked cubics is closed and
proper over $\mathcal M$; nonvanishing of the discriminants of $R_t$ and $f_{\pm s}$
and of the constant term of $f_{\pm s}$, and (U2), are open; where the cubic is
smooth the relative Fano scheme is smooth and proper [B, proof of
thm:graph-functional, Step 1], so the open locus of lines satisfying (U4) has open
image. Pushing the closed failure locus forward along the finite map
$\mathcal M\to\mathbb A^1$ gives $\mathcal U$. The closed point $t=9$ lies in
$\mathcal U$: its markings are $\pm3$, and smoothness, nonsingularity and the chart
condition for these reductions are [B, lem:smoothness] (the residues $r\equiv\pm3$);
(U2) holds since $\pm3\ne1$, $9\ne-3$, and $t^2+3t+9$ is $4$ and $1$ at the two scalars
$6/(\pm3-1)\equiv3,10\pmod{23}$; $R_9$ is nonsingular by Lemma lem:crater(3). The
relative cycle is the construction of [F, §2, "Relative cycles"] over $\mathcal U$.
For the last sentence, $\operatorname{Spec}\mathcal O_v\to\mathbb A^1_{\mathbf Z_{(23)}}$
sends the closed point into $\mathcal U$, and an open set contains every
generization of its points. $\square$

**Lemma lem:local-23 (Step 7 at a place with completion $\mathbf Q_{23}$).** Let $F$,
$v$, $t$ be as in the last sentence of Lemma lem:smooth-locus, and identify
$F_v=\mathbf Q_{23}$. Then $R_t$ has good reduction at $v$ with reduction $R_9$, and
$$\operatorname{loc}_v\mathrm{cl}(A_t)=\inf\big(\mathrm{cl}(\bar D)\big)\in H^1(\mathbf Q_{23},T_{R_t}),$$
where $\bar D=\tfrac12(\bar Z_3+\bar Z_{-3})$ is the cycle on $R_9^5$ over
$\mathbf F_{23}$ built from the two reduced marked cubics, $T_{R_t}$ is identified with
$T_{R_9}$ by reduction, and $\inf\colon H^1(\mathbf F_{23},T_{R_9})\to H^1(\mathbf Q_{23},T_{R_t})$
is inflation. Moreover $\mathrm{cl}(\bar D)\ne0$, so $\operatorname{loc}_v\mathrm{cl}(A_t)\ne0$.

*Proof.* By Lemma lem:smooth-locus the marked cubics, their Fano schemes, $R_t$ and
the edge maps are smooth over $\mathcal O_v=\mathbf Z_{23}$, with special fibres those
at $t=9$; the edge maps on the special fibre are the reduced recipe maps [B, proof of
thm:graph-functional, Step 1]. The residue $9$ is a nonzero square, so both markings
lie in $\mathbf Z_{23}$ with residues $\pm3$, and $A_t$ is the half-sum of two cycles
over $\mathbf Q_{23}$. Specialization from $\mathbf Q_{23}$ to $\mathbf F_{23}$ is
additive and commutes with proper pushforward [F, proof of lem:persistence, which
cites Stacks Tag 0H4M], so the reduction of $A_t$ is $\bar D$. Now repeat [B, proof of
thm:graph-functional, Step 7] over $\mathbf Z_{23}$: the class of the closure
$\mathcal A$ in $H^6(\mathcal R^5,\mathbf Z_7(3))$ restricts to $\mathrm{cl}(A_t)$ on the
generic fibre and to $\mathrm{cl}(\bar D)$ on the special fibre, the latter restriction
is an isomorphism by proper base change, and after applying $\Pi$ the two sides are
$H^1(\mathbf Q_{23},T_{R_t})$ and $H^1(\mathbf F_{23},T_{R_9})$ [B, prop:sym5-projector(2)],
compatibly with inflation. This is the displayed identity. It uses only the
completion $F_v$, so it holds for every number field.

Apply it with $F=\mathbf Q$, $t=w$: $\operatorname{loc}_{23}\mathrm{cl}(A_w)=\inf\mathrm{cl}(\bar D)$.
Here $A_w=D_w$ of [B, def:cycles-AB], because $\pm r_0$ are the two square roots of
$w$, and $B=(\kappa^{\times5})_*D_w$ for the isomorphism $\kappa=\kappa_0\circ\kappa_w$
over $\mathbf Q$ [B, lem:models], which has good reduction at 23 (its scales $24$ and
$c=-21/11$ are units). So $\operatorname{loc}_{23}\mathrm{cl}(B)=\bar\kappa_*\inf\mathrm{cl}(\bar D)$.
By [B, thm:graph-functional(1), Step 7] the functional $\Lambda_{23}$ is computed from
the class in $H^1(\mathbf F_{23},T)$ whose inflation is $\operatorname{loc}_{23}$, and
$\Lambda_{23}(\mathrm{cl}\,B)\ne0$ [B, prop:independence]. Hence
$\mathrm{cl}(\bar D)\ne0$, and inflation is injective. $\square$

**Transport.** Fix $N\equiv0\pmod3$. The quotient isogeny $E'\to E'/\mathcal C_{N+1}$
is defined over $K_N$; $E'/\mathcal C_{N+1}$ and $R_{t_N}$ have the same $j$-invariant,
not $0$ or $1728$, so there is $\Delta_N\in K_N^\times$ and an isomorphism
$\iota\colon R_{t_N}\to E'/\mathcal C_{N+1}$ over $F_N=K_N(\sqrt{\Delta_N})$. Let
$$\psi_N=\kappa\circ\pi_w\circ\widehat{q}_{N+1}\circ\iota\colon R_{t_N}\to E,$$
where $\widehat q_{N+1}$ is the dual of the quotient isogeny and
$\pi_w\colon E'\to E'/C_w\cong R_w$ is the quotient by $C_w=\mathcal C_1$. It is an
isogeny over $F_N$ of degree $3^{N+2}$. Put
$$\beta_N=(\psi_N^{\times5})_*A_{t_N},\qquad\beta_0=B .$$
$F_N$ has degree at most $2\cdot3^N$ and solvable Galois closure. $\beta_N$ is
homologically trivial with $\Pi\beta_N=\beta_N$ (§1), and
$\mathrm{cl}(\beta_N)=\psi_{N*}\mathrm{cl}(A_{t_N})$ on $G_{F_N}$, with $\psi_{N*}$ a
$G_{F_N}$-isomorphism $T_{R_{t_N}}\to T$ because the degree is prime to seven.

**Proposition prop:nonvanishing.** For $N\equiv0\pmod3$:
1. $\operatorname{loc}_{P_N}\mathrm{cl}(A_{t_N})\ne0$ in $H^1(\mathbf Q_{23},T_{R_{t_N}})$;
2. $\operatorname{loc}_{Q'}\mathrm{cl}(A_{t_N})=0$ for every sibling prime $Q'$ of $K_N$.

*Proof.* (1) is Lemma lem:local-23 with $F=K_N$, $v=P_N$, using (2) of §4. For (2),
$N-1\equiv2$, so $t_N$ reduces at $Q'$ to a non-$\mathbf F_{23}$ root $t'$ of $g_{13}$;
$t_N$ is integral at $Q'$ (root of a monic integral cubic), $R_{t_N}$ has good
reduction $R_{t'}$ there (Lemma lem:sibling), and $(K_N)_{Q'}=\mathbf Q_{529}$. Lemma
lem:sibling gives $H^1((K_N)_{Q'},T_{R_{t_N}})=0$. No property of the cycle at $Q'$ is
used. $\square$

## 6. Independence

**Lemma lem:aj-alg (argument of [B, prop:griffiths]).** Let $L$ be a number field and
$\gamma$ a codimension-three cycle on $E^5_L$ with coefficients in $\mathbf Z_{(7)}$ and
$\Pi\gamma=\gamma$. If some positive multiple of $\gamma$ is algebraically equivalent
to zero over $\overline{\mathbf Q}$, then $\mathrm{cl}(\gamma)=0$ in $H^1(L,V)$.

*Proof.* The first paragraph of the proof of [B, prop:griffiths] uses only that the
cycles are defined over a number field: over a finite $L'\supset L$ the multiple is
$\sum\Gamma_{i*}\zeta_i$; the class of $\Pi\Gamma_{i*}\zeta_i$ is the image of a Kummer
class under a map $H^1(\overline C_i,\mathbf Q_7)(-2)\to\operatorname{Sym}^5V_7(E)(-2)$
underlying a morphism of Hodge structures of types $(3,2),(2,3)$ into the irreducible
$\operatorname{Sym}^5H^1(E)$, which has a $(5,0)$ part since $E$ has no complex
multiplication; so it is zero, and restriction $H^1(L,V)\to H^1(L',V)$ is injective.
$\square$

Let $\mathcal S=\{0\}\cup\{N\equiv0\pmod3:\ N\ge N_0\}$, where $N_0\ge3$ is a multiple
of three with $N_0\ge k$ for $k$ as in Lemma lem:transitive. For $N\in\mathcal S$ let
$\mathcal L_{<N}$ be the Galois closure over $\mathbf Q$ of the compositum of $F_n$,
$n\in\mathcal S$, $n<N$ (with $F_0=\mathbf Q$), and put
$\mathcal L_{N-1}=\widetilde K_{N-1}\mathcal L_{<N}$. Since $F_n=K_n(\sqrt{\Delta_n})$ and
$\widetilde K_n\subset\widetilde K_{N-1}$,
$\mathcal L_{N-1}=\widetilde K_{N-1}\big(\sqrt{\tau\Delta_n}:\tau\in G_{\mathbf Q},\ n\in\mathcal S,\ 0<n<N\big)$,
a multiquadratic extension of $\widetilde K_{N-1}$, and every Galois conjugate
$\tau\beta_n$, $n\in\mathcal S$, $n<N$, is defined over $\mathcal L_{N-1}$.

**Proposition prop:moving.** Let $N\in\mathcal S$, $N>0$. There is
$\sigma\in G_{\mathcal L_{N-1}}$ with $\sigma\beta_N\ne\beta_N$ in
$\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$.

*Proof.* *Primes.* By Lemma lem:transitive ($N\ge k$) and since
$[\mathcal L_{N-1}:\widetilde K_{N-1}]$ is a power of two, $g_{t_{N-1}}$ is irreducible
over $\mathcal L_{N-1}$; it is the minimal polynomial of $t_N$ over $\mathcal L_{N-1}$,
and over $K_{N-1}$. Let $\mathfrak q_0$ be a prime of $\mathcal L_{N-1}$ above
$P_{N-1}$. The completion $(\mathcal L_{N-1})_{\mathfrak q_0}$ contains
$(K_{N-1})_{P_{N-1}}=\mathbf Q_{23}$, so over it $g_{t_{N-1}}=(X-a)q(X)$ as in §4,
with $q$ possibly splitting further. Primes of $M=\mathcal L_{N-1}(t_N)$ above
$\mathfrak q_0$ correspond to the irreducible factors over the completion: let
$\mathfrak M$ correspond to $X-a$ and $\mathfrak M'$ to a factor of $q$. Then
$\mathfrak M\cap K_N=P_N$ and $\mathfrak M'\cap K_N=Q'$ is the sibling prime, since
the primes of $K_N$ above $P_{N-1}$ are read off from the factorization over
$\mathbf Q_{23}$ in the same way. Let $\mathcal L$ be the Galois closure of
$\mathcal L_{N-1}F_N$, and choose primes $\mathfrak Q\mid\mathfrak M$ and
$\mathfrak Q'\mid\mathfrak M'$ of $\mathcal L$. Both lie above $\mathfrak q_0$, and
$\operatorname{Gal}(\mathcal L/\mathcal L_{N-1})$ is transitive on the primes above
$\mathfrak q_0$: choose $\sigma\in G_{\mathcal L_{N-1}}$ with
$\sigma\mathfrak Q'=\mathfrak Q$.

*Local classes.* Let $y\in H^1(\mathcal L,T)$ be the restriction of
$\mathrm{cl}(\beta_N)$, so $\sigma y$ is the restriction of $\mathrm{cl}(\sigma\beta_N)$.
On $G_{\mathcal L}\subset G_{F_N}$, $y=\psi_{N*}\,\mathrm{res}\,\mathrm{cl}(A_{t_N})$.
Hence $\operatorname{loc}_{\mathfrak Q'}y$ is $\psi_{N*}$ of the restriction from
$(K_N)_{Q'}$ to $\mathcal L_{\mathfrak Q'}$ of
$\operatorname{loc}_{Q'}\mathrm{cl}(A_{t_N})=0$ (Proposition prop:nonvanishing(2)), so
$\operatorname{loc}_{\mathfrak Q'}y=0$ and, by (1),
$\operatorname{loc}_{\mathfrak Q}(\sigma y)=0$. On the other hand
$\operatorname{loc}_{\mathfrak Q}y$ is $\psi_{N*}$ of the restriction from
$(K_N)_{P_N}=\mathbf Q_{23}$ to $\mathcal L_{\mathfrak Q}$ of a nonzero class
(Proposition prop:nonvanishing(1)). $R_{t_N}$ has good reduction over
$\mathcal L_{\mathfrak Q}$, so this restriction is injective (Lemma lem:local-h1), and
$\psi_{N*}$ is an isomorphism. Thus $\operatorname{loc}_{\mathfrak Q}y\ne0$, and
$\sigma y\ne y$.

*Griffiths.* The Galois closure of $\mathcal L$ is solvable (it lies in a
multiquadratic extension of $\mathbf Q(E'[3^{N+1}])$), so $H^1(\mathcal L,T)$ is
torsion-free (Lemma lem:torsion-free) and $\sigma y-y$ is nonzero in
$H^1(\mathcal L,V)$. If $\sigma\beta_N=\beta_N$ in
$\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$, Lemma lem:aj-alg
applied to $\gamma=\sigma\beta_N-\beta_N$ over $\mathcal L$ gives $\sigma y-y=0$ in
$H^1(\mathcal L,V)$, a contradiction. $\square$

## 7. Proof of Theorem thm:tower

$G_{\mathbf Q}$ acts on $\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$
because $E$ and $\Pi$ are defined over $\mathbf Q$. For $N\in\mathcal S$, $N>0$, let
$W_{<N}$ be the span of all $\tau\beta_n$, $\tau\in G_{\mathbf Q}$, $n\in\mathcal S$,
$n<N$. Each such cycle is defined over $\mathcal L_{N-1}$, so $G_{\mathcal L_{N-1}}$
fixes $W_{<N}$ pointwise, and by Proposition prop:moving $\beta_N\notin W_{<N}$.
The class of $\beta_0=B$ is nonzero [B, prop:griffiths]. Hence
$\{\beta_n:n\in\mathcal S\}$ is linearly independent: in a nontrivial relation, the
largest index with nonzero coefficient would place that $\beta_N$ in $W_{<N}$, or, if
that index is $0$, make $B$ zero.

Over $\mathbf C$: suppose $\sum c_n\beta_n$ is algebraically equivalent to zero on
$E^5_{\mathbf C}$ with rational $c_n$, not all zero. As in the second paragraph of the
proof of [B, prop:griffiths], the data are defined over a finitely generated subring
$R\subset\mathbf C$ containing a number field over which all $\beta_n$ are defined,
and specializing at a closed point gives a relation $\sum c_n\tau\beta_n\equiv0$ over
$\overline{\mathbf Q}$ for the embedding $\tau$ induced on that number field. Since
$E$ and $\Pi$ are defined over $\mathbf Q$, applying $\tau^{-1}$ gives
$\sum c_n\beta_n\equiv0$ over $\overline{\mathbf Q}$, contradicting the first part.
$\square$

## 8. Remarks

*Where the difficulty lies.* Nonvanishing along the tower is inherited, not
recomputed: (2) and Lemma lem:local-23 transfer the single certificate of [B] at 23.
The step that replaces the quadratic norm argument of [SS, proof of Thm 13.2] is
Proposition prop:moving, and its only arithmetic input is the point count 493 at the
sibling primes. The twist characters $\chi_{\Delta_N}$ are present but no independence
among them is used.

*Trust boundary.* Proved here: §§1, 2, 4, 6, 7 and the deductions in §§3, 5. Imported:
[B, prop:image, prop:independence, lem:smoothness, lem:models, prop:sym5-projector,
thm:graph-functional Steps 1 and 7, prop:griffiths], [F, §2, lem:away,
lem:persistence (specialization step)]. Computational: Lemma lem:crater and the
count in Lemma lem:sibling, exact and independently replayed. Background: Serre's open
image theorem, which enters only through the existence of $k$; an explicit $k$ would
make $N_0$ explicit.
