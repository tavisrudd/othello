# An Infinite-Dimensional Symmetric-Fifth Griffiths Group on the Fifth Power of 176c2

C1365 Stage 2 proof text, December 2026.

## Statement

Let $E$ be the elliptic curve $y^2=x^3-x^2-77x+289$ over $\mathbf Q$ (Cremona 176c2,
no complex multiplication). Let $\Pi$ be the symmetric-fifth projector on $E^5$ of
[B, Definition def:projector], and write $\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$
for the image of $\Pi$ on codimension-three cycles homologous to zero modulo
algebraic equivalence, with rational coefficients. Let $B$ be the second Fano cycle
of [B, Definition def:cycles-AB].

**Theorem (thm:tower).** Put $N_0=3$. There are codimension-three cycles
$\beta_N$ on $E^5$ with coefficients in $\mathbf Z_{(7)}$, one for each
$N\equiv0\pmod 3$ with $N\ge N_0$, such that $\beta_N$ is defined over a number field
of degree at most $2\cdot3^N$ with solvable Galois closure, and the classes of
$$B,\ \beta_{N_0},\ \beta_{N_0+3},\ \beta_{N_0+6},\ \dots$$
in $\Pi\operatorname{Griff}^3(E^5_{\overline{\mathbf Q}})_{\mathbf Q}$ are linearly
independent over $\mathbf Q$. The same holds in
$\Pi\operatorname{Griff}^3(E^5_{\mathbf C})_{\mathbf Q}$. In particular both groups
are infinite-dimensional.

The quotient $E_w$ at $w=-729/11$ has exact $3$-adic level $3$ (Proposition prop:serre-level).

*Trust boundary.* Every nonvanishing statement rests on one computer-assisted input
of [B]: the certificate $\Lambda_{23}(\mathrm{cl}\,B)\ne0$ [B, prop:independence],
with the smoothness of the marked reductions at 23 [B, lem:smoothness]. The new
arguments use exact finite computations at 7, 13 and 23, with the remaining deductions proved here.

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
$\beta_N$. In the 2-isogeny tower of Shnidman and Sweeting [SS, §13] this step uses
Nori's lemma, which places each new class in the eigenspace of a quadratic twist
character, together with a norm computation at a degree-one prime showing that the
new twist is independent of the earlier ones [SS, Lemmas 13.3–13.5]. In a cubic tower
the norm has odd degree and no longer kills the earlier twists. The argument here
uses no independence of characters.

## Sources and trust map

- [B] *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric
  Fifth Power of an Elliptic Curve*, papers/sym5-fano-selmer. Statements are cited by
  their LaTeX labels.
- [F] *Selmer Rank in a Symmetric Fifth-Power Family*, papers/sym5-fano-family.
- [SS] A. Shnidman, N. Sweeting, *Nonvanishing of modified diagonal classes via
  semistable reduction*, arXiv:2612.00336, §13 (context only; not used in proofs).
- [C] The computation notes/C1365/tower23.py with output tower23.json, replayed
  independently by notes/C1365/independent_replay.py (exact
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
| H^1(L,V) = 0 at good places away from 7  | reproved after [F, lem:away]     | lem:local-h1            |
| Alg. trivial classes have zero AJ image  | proved following [B, prop:griffiths]     | lem:aj-alg              |
| Period three; 493 points over F_529      | computational [C]                | lem:crater, lem:sibling |
| Level three of the image on $T_3(E_w)$    | proved below using two traces    | prop:serre-level, lem:transitive |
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

*Proof.* This is the good-reduction case of [F, lem:away], reproved here for an
arbitrary finite extension of $\mathbf Q_p$ and an arbitrary curve over it: the arithmetic Frobenius has eigenvalues of
absolute value $q^{1/2}\ne1$ on $V_R$, so $H^0=0$; $V_R^\vee(1)\cong V_R$ and local
duality give $H^2=0$; the Euler characteristic is zero, so $H^1=0$. The sequence
$0\to T_R\to V_R\to V_R/T_R\to0$ then gives the isomorphism, and restriction on
$H^1$ corresponds to the inclusion of invariants. The 7-torsion of $V_R/T_R$ is
$7^{-1}T_R/T_R\cong T_R/7T_R$, so the invariants vanish exactly when those of
$T_R/7T_R$ do. $\square$

**Lemma lem:torsion-free.** Let $L$ be a number field whose Galois closure over
$\mathbf Q$ is solvable. Then $H^0(L,T/7T)=0$, and $H^1(L,T)$ is torsion-free.

*Proof.* By [B, prop:image] $G_{\mathbf Q}$ acts on $E[7]$ through
$\mathrm{GL}_2(\mathbf F_7)$. Let $\widetilde L$ be the Galois closure of $L$ and $H$
the image of $G_{\widetilde L}$. It is normal in the full image, with solvable
quotient. The perfect group $\mathrm{SL}_2(\mathbf F_7)$ has trivial image in
that quotient. Thus $H$ and the image of $G_L$ contain $-I$, which acts by
$-1$ on the odd symmetric power and trivially on the determinant twist. This
gives $H^0(L,T/7T)=0$. The exact sequence
$0\to H^0(L,T)/7\to H^0(L,T/7T)\to H^1(L,T)[7]\to0$ gives the second claim; torsion
in $H^1(L,T)$ is 7-primary. $\square$

## 3. The crater at 23

Let $t$ be the Hauptmodul $(\eta(\tau)/\eta(3\tau))^{12}$ of $X_0(3)$. By
[B, §2, “Two elliptic curves”; F, rem:fricke], the root and quotient of the
degree-three family isogeny $\phi_t\colon R_t\to E_t$ have
$j(R_t)=J_3(t)=(t+27)(t+3)^3/t$ and $j(E_t)=J_1(t)=(t+27)(t+243)^3/t^3$.

*Moduli identification.* On the affine open $t(t-5)(t+27)\ne0$ both models are
elliptic curves, so $t\mapsto(E_t,\ker\widehat\phi_t)$ defines a map to $Y_0(3)$.
It extends to a morphism $\mu\colon\mathbf P^1\to X_0(3)$ of smooth projective
curves over $\mathbf Q$. As $j\circ\mu=J_1$ and both $J_1$ and the forgetful
map $j$ have degree four, $\mu$ has degree one and is an isomorphism. Thus $t$
indexes coarse moduli points equivariantly. On the good open their representatives
are $(E_t,C_t)$ with $C_t=\ker\widehat\phi_t$ and $E_t/C_t\cong R_t$.
The Fricke involution $(E,C)\mapsto(E/C,E[3]/C)$ is $t\mapsto729/t$,
because $t\mapsto(J_1(t),J_3(t))$ is birational onto its image and
$J_1(729/t)=J_3(t)$ [F, rem:fricke; checked in C]. All curves below are isogenous to
the non-CM curve $E$, so their $j$-invariants are not $0$ or $1728$ and their
automorphism groups are $\{\pm1\}$.

*Forward neighbours.* For a noncuspidal $t$ with $J_3(t)\ne0,1728$,
the four subgroups of order three on the quotient of the pair indexed by $t$
give the four points above $j=J_3(t)$. Removing the Fricke point gives
the roots of the monic cubic
$$g_t(X)=\frac{(X+27)(X+243)^3-J_3(t)X^3}{X-729/t},$$
where $729/t$ is the backtracking point. The only automorphisms are $\pm1$,
both preserving every subgroup. Thus distinct subgroups give distinct points of
$X_0(3)$, and the three non-backtracking subgroups give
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

*Proof.* For each $t'=3\pm7i$, [C] substitutes $t'$ in the coefficients of
$R_t$ displayed in §5, checks its discriminant is nonzero, and sums the quadratic
character over all $529$ possible abscissae. Including the point at infinity
gives $493$. The group law at sample points supplies a separate consistency check.
The trace of Frobenius over $\mathbf F_{529}$ is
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

**Proposition prop:serre-level.** In a basis adapted to the rational kernel
$C_w$, the image on $T_3(E_w)$ is the full inverse image of the upper
triangular group modulo three. Its least congruence level is $3$.

*Proof.* Set $h=1512/11$. The substitution $(x,y)\mapsto
(x/h^2+1/3,y/h^3)$ takes the quotient equation of [B, §2] at $w=-729/11$
to $y^2=x^3-x^2+3x+1$. Indeed the short coefficients of the latter are
$8/3,52/27$, and those of the former are $h^4(8/3),h^6(52/27)$.
At the good primes $7,13$, direct point counts give traces $-2,-4$.
The $3$-division polynomial $3x^4-4x^3+18x^2+12x-13$ has the four
distinct roots $0,5,6,12$ modulo $13$. These counts and substitutions are
certified in serre-level.json, with exact replay by serre-level.py.

Let $G$ be the image and $B_3$ the upper triangular group over $\mathbf F_3$.
The rational kernel puts $\bar G$ in $B_3$. At $7$, Frobenius has repeated
eigenvalue $-1$ modulo $3$ but is nonscalar: its discriminant $-24$ is
not divisible by $9$, as it would be for a scalar reduction. Its square
and cube therefore give a nontrivial unipotent and $-I$ modulo three.
Complex conjugation has determinant $-1$, so the image on the diagonal
has all four elements. With the unipotent this gives $\bar G=B_3$.

At $13$ the four roots are the abscissae of the four lines in $E_w[3]$,
so Frobenius fixes all four and is scalar modulo $3$. Its trace gives
the scalar $+1$. Thus $F_{13}=1+3M$ with $\mathrm{tr}(M)=-2$ and
$\det M=(13+1+4)/9=2$. Modulo $3$ its discriminant is $2$, so $\bar M$
preserves no line and its trace is nonzero. Let $W$ be the image of
$G\cap(1+3M_2(\mathbf Z_3))$ under $1+3X\mapsto\bar X$. This vector
space contains $\bar M$ and is stable under conjugation by $B_3$.
Write $D=\operatorname{diag}(1,-1)$, $e=e_{12}$, $f=e_{21}$ and
$U=1+e$. Project $\bar M$ to its $(-1)$-eigenspace part for
$\operatorname{Ad}D$, obtaining $Y=be+cf$ with $c\ne0$.
Then $UYU^{-1}-Y=c(D-e)$, whose $D$-even part gives $cD$.
Since $UDU^{-1}-D=e$ in characteristic three, $W$ contains $e,D,f$.
These span the traceless matrices. The nonzero trace of $\bar M$ gives
$W=M_2(\mathbf F_3)$.

For $n\ge1$, $(1+3^nX)^3\equiv1+3^{n+1}X\bmod 3^{n+2}$.
Thus all higher congruence layers are full. Successive lifting and
closedness of the Galois image now give $1+3M_2(\mathbf Z_3)\subset G$.
Since $B_3$ is proper, the asserted level is minimal. $\square$

**Construction.** Put $K_0=\mathbf Q$, $t_0=w$, $P_0=(23)$. Suppose $t_{N-1}\in K_{N-1}$
and a prime $P_{N-1}$ of $K_{N-1}$ with completion $\mathbf Q_{23}$ and
$t_{N-1}\equiv\bar t_{(N-1)\bmod3}\pmod{P_{N-1}}$ are given. The coefficients of
$g_{t_{N-1}}$ are integral at $P_{N-1}$ because $t_{N-1}$ is a unit there, and by
Lemma lem:crater(2) and Hensel's lemma
$$g_{t_{N-1}}=(X-a)\,q(X)\quad\text{over }(K_{N-1})_{P_{N-1}}=\mathbf Q_{23},$$
with $a\equiv\bar t_{N\bmod3}$ and $q$ irreducible, unramified, with roots reducing to
the two $\mathbf F_{529}$-roots. Let $g^\circ$ be the irreducible factor of $g_{t_{N-1}}$ over
$K_{N-1}$ that is divisible by $X-a$ over $\mathbf Q_{23}$, let $t_N$ be a root of
$g^\circ$, $K_N=K_{N-1}(t_N)$, and let $P_N$ be the prime of $K_N$ over $P_{N-1}$ given
by the embedding $t_N\mapsto a$. Then $(K_N)_{P_N}=\mathbf Q_{23}$ and
$t_N\equiv\bar t_{N\bmod3}\pmod{P_N}$. Every prime of $K_N$ above $P_{N-1}$ at which
$t_N$ reduces to a root of $q$ has completion the unramified quadratic extension
$\mathbf Q_{23^2}$; call such a prime a *sibling prime* $Q'_N$. When $g_{t_{N-1}}$ is
irreducible over $K_{N-1}$, exactly one sibling prime exists.

Since $t_N\equiv9\pmod{P_N}$ whenever $3\mid N$, Lemma lem:crater(2) gives
$$t_N\equiv w\pmod{P_N},\qquad N\equiv0\pmod 3. \tag{2}$$

**Moduli.** The residues $9,1,13$ avoid $0,5,-27$ modulo $23$, so the models of §3
are nonsingular along the chain. The chain $t_0,\dots,t_N$ is a non-backtracking path of 3-isogenies
$E'\to R_{t_0}\to R_{t_1}\to\dots\to R_{t_N}$, so (up to the identifications of
§3) it is a cyclic subgroup $\mathcal C_{N+1}\subset E'[3^{N+1}]$ of order $3^{N+1}$
with $\mathcal C_{N+1}\supset\mathcal C_N$, and
$E'/\mathcal C_{N+1}\cong R_{t_N}$ over $\overline{\mathbf Q}$. The bijection of §3 at
each step shows: an element of $G_{\mathbf Q}$ fixing $\mathcal C_{N+1}$ fixes
$t_0,\dots,t_N$; and an element fixing $t_0,\dots,t_{N-1}$ and $\mathcal C_N$ fixes
$t_N$ if and only if it fixes $\mathcal C_{N+1}$. In particular $\mathcal C_{N+1}$ is
$G_{K_N}$-stable, and the Galois closure $\widetilde K_N$ of $K_N$ lies in
$\mathbf Q(E'[3^{N+1}])$. Its Galois group is solvable since reduction modulo three has
image in the solvable group $\mathrm{GL}_2(\mathbf F_3)$ and the congruence
kernel is a $3$-group. Also
$[K_N:\mathbf Q]\le3^N$.

**Lemma lem:transitive.** Let $\ell_0\ge1$ with $\rho(G_{\mathbf Q})\supset1+3^{\ell_0}M_2(\mathbf Z_3)$
(here $\ell_0=1$ by Proposition prop:serre-level). For $N\ge\ell_0$, $G_{\widetilde K_{N-1}}$ acts transitively on the roots
of $g_{t_{N-1}}$; in particular $g_{t_{N-1}}$ is irreducible over
$\widetilde K_{N-1}$, and over every extension of $\widetilde K_{N-1}$ of degree prime
to three.

*Proof.* An element acting trivially on $E'[3^N]$ fixes every cyclic subgroup of
$E'[3^N]$, hence every conjugate of $\mathcal C_N$, hence every conjugate of
$t_0,\dots,t_{N-1}$; so $\rho^{-1}(1+3^NM_2(\mathbf Z_3))\subset G_{\widetilde K_{N-1}}$.
Let $x$ generate $\mathcal C_{N+1}$. For $h=1+3^NM$, $hx=x+u$ with
$u=3^NMx\in E'[3]$, and $u$ runs over all of $E'[3]$ as $M$ varies because $x$ is
primitive. The subgroups $\langle x+u\rangle$ are the cyclic subgroups of order
$3^{N+1}$ containing $\mathcal C_N=\langle3x\rangle$, three in number, which are the
three non-backtracking extensions. By the moduli bijection their $t$-values are the
three roots of $g_{t_{N-1}}$. A cubic with transitive Galois action stays irreducible
over an extension of degree prime to three. $\square$

## 5. Cycles on the tower

**Direct cycles.** For the two markings $s^2=t$ the based edge maps have the
same target $R_t$, given over $\mathbf Q(t)$ by [F, §2]:
$$R_t:\quad y^2=x^3-27(t-5)^2(t+3)(t+27)x+54(t-5)^3(t+27)(t^2+18t-27).$$
For each marking, $Z_s$ is the projected odd part of the proper image of the
Fano surface on $R_t^5$ [B, def:fano-cycle]. Conjugating the marking exchanges
$Z_s$ and $Z_{-s}$ on this fixed variety. Write $A_t$ for their half trace,
the cycle called $X_t$ in [F, “The Fricke involution and the two cycles”]. Finite pushforward along the
marking cover gives it over $\mathbf Q(t)$ with coefficients in $\mathbf Z_{(7)}$
and $\Pi A_t=A_t$. In the notation of [F], the twist by
$\delta(z)=(5z-729)/(z-5)$ enters the identification $R_{729/z}\simeq E_z^{\delta(z)}$
used to transport the reciprocal half trace. The direct half trace here uses the
displayed $R_t$ throughout, including at a nonsplit marking.

Let $U_{\rm dir}$ be the set of $t$ with $t\ne0$,
$R_t$ nonsingular, and conditions (U2)–(U4) of [F, §2] for the two markings $\pm s$.

**Lemma lem:smooth-locus.** Let $\mathcal K$ be a number field, $v$ a place of
$\mathcal K$ with completion $\mathcal K_v=\mathbf Q_{23}$, and $t\in\mathcal K$ a
$v$-adic unit with $t\equiv9\pmod v$. Then $t\in U_{\rm dir}(\mathcal K)$. Over
$\mathcal O_v=\mathbf Z_{23}$ the two markings $\pm s$ are defined, with residues
$\pm3$; the marked cubics, their Fano schemes, the curves $D_{\pm s}$ and $R_t$ are
smooth and proper; the edge maps extend; and $A_t$ extends to a relative cycle whose
special fibre is built by the same recipe from the reduced data at $t=9$.

*Proof.* We argue over the discrete valuation ring $\mathcal O_v$ only, as [F, §2]
does at $u=7$. Since $9$ is a nonzero square mod 23, Hensel's lemma puts both square
roots of $t$ in $\mathbf Z_{23}$, with residues $\pm3$. The marked cubic for each
marking is a cubic over $\mathcal O_v$ whose special fibre is the reduced cubic with
marking $\pm3$, which is smooth [B, lem:smoothness, residues $r\equiv\pm3$]. The
singular locus of a projective family is closed, and its image in
$\operatorname{Spec}\mathcal O_v$ is closed and misses the closed point, hence is
empty: the cubic is smooth over $\mathcal O_v$. Its Fano scheme of lines is then
smooth and projective over $\mathcal O_v$ [B, proof of thm:graph-functional, Step 1,
citing Altman–Kleiman (4.2)]. By the same argument the curve $D_{\pm s}$ and the root
curve $R_t$ are smooth over $\mathcal O_v$, their special fibres being nonsingular
[B, lem:smoothness; Lemma lem:crater(3)]; so $f_{\pm s}$ is separable with nonzero
constant term on the generic fibre. Condition (U2) for the markings holds on the
generic fibre because it holds on the special fibre: $\pm3\ne1$, $9\ne-3$, and the
quantity $\theta^2+3\theta+9$ for the recipe scalar $\theta=6/(h-1)$, which is
$3$ or $10$ mod 23, equals $4$ or $1$. For (U4), the lines on which the incidence recipe
is defined form an open subscheme of the Fano scheme; it meets the special fibre
[B, lem:smoothness], and an open subscheme of a flat $\mathcal O_v$-scheme that
meets the special fibre meets the generic fibre. This is (U2)–(U4) at $t$, and
$t\ne0$ with $R_t$ nonsingular, so $t\in U_{\rm dir}$.

For each marking, Weil extension gives a morphism from the smooth generic Fano
surface to $R_t$ agreeing with the edge formula on its incidence open
[B, def:edge-maps]. The abelian scheme $\mathcal R$ is the Néron model of $R_t$.
Since $\mathcal S$ is smooth over $\mathcal O_v$, each generic edge map extends
uniquely to $\mathcal S\to\mathcal R$ [B, thm:graph-functional, Step 1].
On the incidence open the formulas reduce to those for the cubic with marking
$\pm3$. The special Fano surface is geometrically connected by Altman–Kleiman,
*Foundations of the theory of Fano schemes*, Theorem 1.16(i). It is smooth,
hence geometrically integral, so the incidence open is dense. Separatedness
therefore identifies the extended and reduced maps on the whole fibre. Subtracting
the images of the common base line gives the relative based product $f^\flat$.

Define the relative image cycle by $f^\flat_*[\mathcal S]$, with the pushforward
multiplicity. Smoothness gives $i^![\mathcal S]=[S_{\rm sp}]$ with multiplicity one
for the special-fibre inclusion $i$. Refined pullback commutes with proper
pushforward (Stacks Project, Tag 0H4M), so its specialization is $(f^\flat_{\rm sp})_*[S_{\rm sp}]$.
Thus the incidence complement contributes no extra component. Inversion, the
relative projector and the half trace over the two markings commute with this
specialization [B, thm:graph-functional, Steps 1 and 7; F, §2]. $\square$

**Lemma lem:local-23 (Step 7 at a place with completion $\mathbf Q_{23}$).** Let $\mathcal K$,
$v$, $t$ be as in Lemma lem:smooth-locus, and identify $\mathcal K_v=\mathbf Q_{23}$. Then $R_t$ has good reduction at $v$ with reduction $R_9$, and
$$\operatorname{loc}_v\mathrm{cl}(A_t)=\inf\big(\mathrm{cl}(\bar A_9)\big)\in H^1(\mathbf Q_{23},T_{R_t}),$$
where $\bar A_9=\tfrac12(\bar Z_3+\bar Z_{-3})$ is the cycle on $R_9^5$ over
$\mathbf F_{23}$ built from the two reduced marked cubics, $T_{R_t}$ is identified with
$T_{R_9}$ by reduction, and $\inf\colon H^1(\mathbf F_{23},T_{R_9})\to H^1(\mathbf Q_{23},T_{R_t})$
is inflation. Moreover $\mathrm{cl}(\bar A_9)\ne0$, so $\operatorname{loc}_v\mathrm{cl}(A_t)\ne0$.

*Proof.* Lemma lem:smooth-locus constructs a relative cycle over $\mathbf Z_{23}$
with generic fibre $A_t$ and special fibre $\bar A_9$. Apply [B, proof of
thm:graph-functional, Step 7] to its class in $H^6(\mathcal R^5,\mathbf Z_7(3))$.
Restriction gives $\mathrm{cl}(A_t)$ on the generic fibre and $\mathrm{cl}(\bar A_9)$
on the special fibre. Proper base change identifies the cohomology of the abelian
scheme over the henselian ring with that of its special fibre. After applying
$\Pi$, the generic and special fibre classes lie respectively in
$H^1(\mathbf Q_{23},T_{R_t})$ and $H^1(\mathbf F_{23},T_{R_9})$ [B, prop:sym5-projector(2)],
compatibly with inflation. This is the displayed identity. It uses only the
completion $\mathcal K_v$, so it holds for every number field.

Apply it with $\mathcal K=\mathbf Q$, $t=w$: $\operatorname{loc}_{23}\mathrm{cl}(A_w)=\inf\mathrm{cl}(\bar A_9)$.
Here $A_w=D_w$ of [B, def:cycles-AB], because $\pm r_0$ are the two square roots of
$w$, and $B=(\kappa^{\times5})_*D_w$ for the isomorphism $\kappa=\kappa_0\circ\kappa_w$
over $\mathbf Q$ [B, lem:models], which has good reduction at 23 (its scales $24$ and
$c=-21/11$ are units). So $\operatorname{loc}_{23}\mathrm{cl}(B)=\bar\kappa_*\inf\mathrm{cl}(\bar A_9)$.
By [B, thm:graph-functional(1), Step 7] the functional $\Lambda_{23}$ is computed from
the class in $H^1(\mathbf F_{23},T)$ whose inflation is $\operatorname{loc}_{23}$, and
$\Lambda_{23}(\mathrm{cl}\,B)\ne0$ [B, prop:independence]. Hence
$\mathrm{cl}(\bar A_9)\ne0$, and inflation is injective. $\square$

**Transport.** Fix $N\equiv0\pmod3$. The quotient isogeny $E'\to E'/\mathcal C_{N+1}$
is defined over $K_N$; $E'/\mathcal C_{N+1}$ and $R_{t_N}$ have the same $j$-invariant,
not $0$ or $1728$, so there is $\Delta_N\in K_N^\times$ and an isomorphism
$\iota\colon R_{t_N}\to E'/\mathcal C_{N+1}$ over $F_N=K_N(\sqrt{\Delta_N})$. Let
$$\psi_N=\kappa\circ\pi_w\circ\widehat{q}_{N+1}\circ\iota\colon R_{t_N}\to E,$$
where $\widehat q_{N+1}$ is the dual of the quotient isogeny and
$\pi_w\colon E'\to E'/C_w\cong R_w$ is the quotient by $C_w=\mathcal C_1$. It is an
isogeny over $F_N$ of degree $3^{N+2}$. Put
$$\beta_N=\Pi(\psi_N^{\times5})_*A_{t_N},\qquad\beta_0=B .$$
($\iota$ is unique up to $\pm1$, and $[-1]$ acts by $-1$ on $\Pi$-classes, so $\beta_N$
is defined up to sign. Since $\Pi$ commutes with $\psi_{N*}$ on cohomology
[B, proof of thm:graph-functional, Step 7], the class is $\psi_{N*}\mathrm{cl}(A_{t_N})$.)
$F_N$ has degree at most $2\cdot3^N$ and solvable Galois closure. $\beta_N$ is
homologically trivial with $\Pi\beta_N=\beta_N$ (§1), and
$\mathrm{cl}(\beta_N)=\psi_{N*}\mathrm{cl}(A_{t_N})$ on $G_{F_N}$, with $\psi_{N*}$ a
$G_{F_N}$-isomorphism $T_{R_{t_N}}\to T$ because the degree is prime to seven.

**Proposition prop:nonvanishing.** For positive $N\equiv0\pmod3$:
1. $\operatorname{loc}_{P_N}\mathrm{cl}(A_{t_N})\ne0$ in $H^1(\mathbf Q_{23},T_{R_{t_N}})$;
2. $\operatorname{loc}_{Q'}\mathrm{cl}(A_{t_N})=0$ for every sibling prime $Q'$ of $K_N$.

*Proof.* (1) is Lemma lem:local-23 with $\mathcal K=K_N$, $v=P_N$, using (2) of §4.
At a sibling $Q'$, $t_N$ is integral as a root of a monic integral cubic, and
reduces to one of the two nonrational roots $t'$ of $g_{13}$. The equation of §5
over $(K_N)_{Q'}$ reduces coefficient by coefficient to the nonsingular equation
counted in Lemma lem:sibling. Its $493$ points over $\mathbf F_{529}$ therefore
give $H^1((K_N)_{Q'},T_{R_{t_N}})=0$ for the target of the direct half trace.
Only afterwards do we restrict this zero class to the quadratic transport field
and apply $\psi_{N*}$. This holds for either local square class of $\Delta_N$.
$\square$

## 6. Independence

**Lemma lem:aj-alg (argument of [B, prop:griffiths]).** Let $L$ be a number field and
$\gamma$ a codimension-three cycle on $E^5_L$ with coefficients in $\mathbf Z_{(7)}$ and
$\Pi\gamma=\gamma$. If some positive multiple of $\gamma$ is algebraically equivalent
to zero over $\overline{\mathbf Q}$, then $\mathrm{cl}(\gamma)=0$ in $H^1(L,V)$.

*Proof.* Clear denominators. Over a finite extension $L'/L$, the given multiple
is a sum $\sum_i\Gamma_{i*}\zeta_i$ of images of degree-zero divisors on smooth
projective curves $C_i$ [B, proof of prop:griffiths]. Each projected
correspondence induces
$$H^1(\overline C_i,\mathbf Q_7)(-2)\longrightarrow
\Pi H^5(\overline E^5,\mathbf Q_7)=\operatorname{Sym}^5 V_7(E)(-5).$$
In Betti cohomology the source has types $(3,2),(2,3)$. The target
$\operatorname{Sym}^5 H^1(E)$ is irreducible as a rational Hodge structure
because $E$ has no CM, and has a nonzero $(5,0)$ part. The image is thus zero.
By comparison the displayed map is zero. Twisting both sides by $(3)$ gives
$H^1(\overline C_i,\mathbf Q_7)(1)\to V$, the map carrying the Kummer class of
$\zeta_i$ to the rational Abel–Jacobi class of $\Pi\Gamma_{i*}\zeta_i$.
Hence the class of the multiple vanishes over $L'$. Corestriction composed
with restriction is $[L':L]$ on $H^1(L,V)$, so $\mathrm{cl}(\gamma)$ vanishes
over $L$ as well. $\square$

Let $\mathcal S=\{0\}\cup\{N\equiv0\pmod3:\ N\ge N_0\}$, where $N_0=3$ by Proposition prop:serre-level and Lemma lem:transitive. For $N\in\mathcal S$ let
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

*Proof.* *Primes.* By Lemma lem:transitive ($N\ge\ell_0$) and since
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
At $N=0$ the nonzero localization at $23$ in Lemma lem:local-23 gives
$\mathrm{cl}(B)\ne0$ in $H^1(\mathbf Q,T)$. Lemma lem:torsion-free implies
its rational class is nonzero, so Lemma lem:aj-alg gives $B\ne0$ in the
Griffiths group. Hence
$\{\beta_n:n\in\mathcal S\}$ is linearly independent: in a nontrivial relation, the
largest index with nonzero coefficient would place that $\beta_N$ in $W_{<N}$, or, if
that index is $0$, make $B$ zero.

Over $\mathbf C$: suppose $\sum c_n\beta_n$, a finite sum, is algebraically equivalent to zero on
$E^5_{\mathbf C}$ with rational $c_n$, not all zero. As in the second paragraph of the
proof of [B, prop:griffiths], the data are defined over a finitely generated subring
$R\subset\mathbf C$ containing a number field over which all $\beta_n$ are defined,
and specializing at a closed point gives a relation $\sum c_n\tau\beta_n\equiv0$ over
$\overline{\mathbf Q}$ for the embedding $\tau$ induced on that number field (the specialization of
$\beta_n$ at the closed point is $\tau\beta_n$). Since
$E$ and $\Pi$ are defined over $\mathbf Q$, applying $\tau^{-1}$ gives
$\sum c_n\beta_n\equiv0$ over $\overline{\mathbf Q}$, contradicting the first part.
$\square$

## 8. Remarks

*The two primes.* At the degree-one prime, (2) and Lemma lem:local-23
transfer the certificate of [B] at $23$. At its sibling the count $493$ forces
local vanishing before transport. Proposition prop:moving uses transitivity
over the earlier fields and global torsion-freeness to turn these local facts
into independence.

*Other fibres.* For rational $u$ integral at $23$ with $u\equiv7\pmod{23}$,
$z=(5u^2-729)/(u^2-5)\equiv-11$, $w=729/z\equiv9$, and the scale $c=3u/z$
of $R_w\simeq E_u$ is a unit. Thus the same marked reductions give the same
nonzero root class at $23$ and the same period-three path and sibling count.
For smooth fibres of [F] with $E_u$ non-CM and residual image containing
$\mathrm{SL}_2(\mathbf F_7)$, these observations supply the local inputs to
the same cubic-tower argument. Non-CM supplies both the Hodge argument and
an open $3$-adic image for the isogenous $E_w$, and the residual image supplies
Lemma lem:torsion-free. The permissible initial level may depend on the fibre.

*Notation.* $E'=E_w$ here is not the curve $E'$ of [B, thm:graph-functional, Step 7].

*Trust boundary (detail).* Proved here: §§1, 2, 4, 6, 7 and the deductions in §§3, 5. Imported:
[B, prop:image, prop:independence, lem:smoothness, lem:models, prop:sym5-projector,
thm:graph-functional Steps 1 and 7], [F, §2], Altman–Kleiman, Theorem 1.16(i),
and Stacks Project, Tag 0H4M. Lemma lem:aj-alg uses the Hodge argument of
[B, prop:griffiths]. Computational: Lemma lem:crater and the
count in Lemma lem:sibling, exact and independently replayed. The two point counts and four division-polynomial roots for
Proposition prop:serre-level have an independent exhaustive replay.
