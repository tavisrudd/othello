## Verdict

**Pass under the supplied manuscript inputs.** `finite-odd.org` validly replaces the joint-monodromy argument in `06c-integral-reciprocity.tex:60–112`. Its general one-\(\ell\) bound is correct. In fact, the particular avoiding element supplied by this manuscript gives a stronger result: **the residual odd constraint costs no additional precision at all**.

The replacement should retain the manuscript’s bad-place clearing, finite exclusions and verification of the place conditions.

### 1. Detection on the elliptic kernel

`finite-odd.org:13–35` is sound. The required hypotheses are available in `06b-packet-comparison.tex:80–84,145–153` and `06a-fano-class-29.tex:11–16,133–149`. In particular the computation at \(71\) detects the original class modulo \(29\), before bad-place clearing.

Restriction to \(F\) is injective modulo \(\ell\) since corestriction multiplies by four. The prime-to-\(\ell\) part of a lift of \(-I\) is an involution \(u\) with \(u-I\) invertible, whence \(u=-I\). Its action on the twisted fifth symmetric power is \(-1\). The central cocycle identity therefore kills residual \(H^1\) of the elliptic image.

Inflation–restriction gives nonzero restriction to \(K\). Since the determinant supplies the cyclotomic character, \(K\) acts trivially on \(T\). Thus \(z(K)\) is a closed additive subgroup, stable under the elliptic image. Residual irreducibility and Nakayama give \(z(K)=T\).

For the general divisibility formulation, specify division **in cohomology** and choose a representative of the resulting primitive class. The application already has \(s=0\).

### 2. Exponent and conjugate kernels

`finite-odd.org:37–51,77–88` is correct. Write \(r\) for the residual odd action and take, from the outset,
\[
H=K\cap\ker r\cap\ker r^g,\qquad
r^g(k)=r(gkg^{-1}).
\]
This resolves a genuine issue for an action defined only on \(G_F\), since
\[
(kg)^2=k(gkg^{-1})g^2.
\]
Killing \(r(k)\) alone does not formally kill the second factor. Polarized conjugate duality can make the second kernel redundant on \(K\), but the intersection avoids needing that identification.

Every element of either residual image has \(\ell\)-part of its order at most \(\ell\), by the unipotent Jordan bound. The exponent of the product uses a least common multiple, so there is **one factor, not two**. If the image exponent is \(N\), additivity gives \(NT\subseteq z(H)\), hence \(\ell T\subseteq z(H)\).

### 3. A stronger bound in this packet

The avoiding lift supplies more than the proposed argument uses. By `06b-period.tex:263–275,385–392`, the normalized residual odd square has seven distinct eigenvalues, six of order \(13\) and one equal to \(1\).

Take the prime-to-\(29\) lift \(g\) as proposed. Its integral elliptic image has order dividing \(28\), because its reduction has distinct roots \(5,20\) and the congruence kernel is pro-\(29\). Consequently \(g^{28}\in K\). In both residual odd factors its image equals that of \(g^2\), since \(14\equiv1\bmod13\).

Put \(N=(r,r^g)(K)\), and choose a Sylow \(13\)-subgroup \(S\) containing this regular element. Each projection of \(S\) is simultaneously diagonalizable: irreducible representations of a finite \(13\)-group in characteristic \(29\) have degrees powers of \(13\), and the available dimension is seven. The regular element distinguishes seven lines in each factor. Consequently \(N_N(S)\) lies in a product of monomial groups and has order prime to \(29\).

Now \(T/z(H)\) is a finite \(29\)-group quotient of \(N\). Its kernel \(D\) contains \(S\). The Frattini argument gives
\[
N=D\,N_N(S),
\]
so this quotient is trivial. **Therefore \(z(H)=T\).** This strengthening uses the specific order-\(13\) spectrum, beyond the general rank bound.

### 4. Translation, normalization and quantifiers

`finite-odd.org:55–75` correctly uses the unsquared sign. The roots \(5,20\) on the elliptic module give, after the determinant twist,
\[
13,23,5,20,22,1,
\]
whose squares are \(24,7,25,23,20,1\) modulo \(29\). The simple squared fixed line has sign \(+1\). Prime-to-\(29\) averaging splits it integrally. Thus
\[
Pz((kg)^2)=2P(z(g)+z(k)).
\]
Coboundaries disappear under this projection.

Writing \(e_\ell=v_\varpi(\ell)\), the proposed general bound is
\[
c\le v_\varpi(b)+(s+1)e_\ell.
\]
The loss is one **\(\ell\)**, potentially several uniformizers. With the strengthening above one can choose a unit before multiplication, giving exactly
\[
c=v_\varpi(b)+s e_\ell,
\]
and here \(s=0\). The supplied inputs do not specify a numerical valuation for \(b\).

Fix \(g,k,c\) once, then for **every** \(m>a+h_0+h_1+c\) take the finite even affine quotient at precision \(m\), the quadratic quotient and the normal core of the residual odd kernel. Chebotarev permits degree-one representatives outside the reserved finite sets, with a choice of Frobenius representative realizing the prescribed element. The elliptic determinant preserves the required cyclotomic congruence. The local pairing consequently loses exactly \(c\) from the detected singular exponent, as in `06c-coordinate.tex:215–223`.

### 5. Does odd precision grow?

No odd congruence to the auxiliary lift at precision \(m\) or \(L\) is used.

- `06c-odd.tex:99–107,171–185` uses residual exclusions for the moving comparison.
- `06c-incidence.tex:91–96,127–132,269–287` gets \(L\ge m\) from the even pair. The odd factors require units, established residually.
- `06b-packets.tex:249–265,433–436` gives the normalization: arithmetic twisting by three contributes \(p^6\), leaving even roots \(p\alpha\) and odd roots \(\alpha\). Reciprocal pairing reconciles the inverse convention.
- `06c-odd.tex:73–97,201–221` and `06c-coordinate.tex:79–106,129–145` use the fixed integral odd operator and the genuinely trivial global summand. Residual separation excludes the complement.

One wording repair to `finite-odd.org:94–100` is worthwhile. The exact local central root alone does not establish the global trivial projection. Explicitly invoke the assumed global splitting on \(B_*\).

**Scope.** This conclusion is conditional on the supplied geometric, packet and compatibility statements. The replacement genuinely eliminates the original joint Lie-algebra argument while preserving the required quantifiers and, in this example, improving the stated loss.
