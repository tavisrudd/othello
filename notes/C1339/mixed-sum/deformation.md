# A diagonal-deformation control with an escaping projected value

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

The exact replay retains multiplicity two at the projected value zero. Projecting before extracting the lowest deformation coefficient gives multiplicity three, because one escaping source point also projects to zero.

Take the affine ideal $(u(u-1),v)$ over the rational numbers, with output $x=v$. Its two points $(0,0)$ and $(1,0)$ both project to zero. Use the diagonal deformation
\[
u^2-u+t u^3=0,\qquad v+t v^2=0,
\]
and form the characteristic determinant of multiplication by $S=\alpha u+\beta v$, with $\alpha,\beta$ independent. The standard monomials are $1,u,u^2,v,uv,u^2v$. From the substitutions $u^3=q(u-u^2)$ and $v^2=-qv$, where $q=1/t$, the checker builds the multiplication matrix. It checks three specialized ranks over $\mathbf F_{23}$ using native Ergodis before taking the symbolic determinant over the integers.

Independently, the roots in $u$ are zero and the two roots of $u^2+qu-q=0$. The roots in $v$ are zero and $-q$. This gives the factorization
\[
T(T+\beta q)\big(T^2+\alpha q T-\alpha^2 q\big)
\big((T+\beta q)^2+\alpha q (T+\beta q)-\alpha^2 q\big).
\]
The checker compares the full factorization with the symbolic determinant. The lowest $t$ coefficient is the coefficient of $q^4$,
\[
\alpha\beta^2(\alpha+\beta)\,T(T-\alpha).
\]
Four branches escape and two remain finite. Dividing by the coefficient of the highest power of $T$ in this lowest $t$ coefficient gives the monic finite polynomial $T(T-\alpha)$. Setting the auxiliary source weight $\alpha$ to zero then gives $T^2$.

In contrast, setting $\alpha=0$ in the full determinant first gives $T^3(T+\beta q)^3$. Its lowest coefficient is $\beta^3T^3$ at $t^{-3}$, so normalization would retain a spurious extra factor $T$. The escaping branch has $u$ with a pole and $v=0$. The output alone cannot detect it.

## Scope of the determinant step

For a square affine system $F_1,\ldots,F_n$ with finite special fiber, deform by adding $t u_i^{d_i}$ to equation $i$, with $d_i>\deg F_i$. In a total degree monomial order the deformed leading monomials over the field of Laurent series are $u_i^{d_i}$, which are pairwise coprime. Thus the substitutions terminate and the standard monomial box gives the multiplication basis. Around each finite special point the equations and $t$ form a system of parameters in a regular local ring. They are a regular sequence, so $t$ is a nonzerodivisor on the deformed quotient there. The completed local quotient is finite free over the power series base, of rank equal to the local special-fiber length. This identifies the bounded branches with their multiplicities.

After extension to an algebraically closed valued field, the determinant is the product of $T-S$ over the deformed points with their algebra lengths. Give each source variable and output an independent coefficient in $S$. Any branch with a pole in one of these coordinates then has a pole in $S$, since the coefficients of the maximal pole order cannot cancel identically. Such a factor contributes only its leading scalar to the lowest $t$ coefficient. The bounded branches contribute $T-S(0)$ to that coefficient. Dividing by its leading coefficient in $T$ removes the product of escaping scalars. The source weights can then be set to zero, preserving the multiplicities of finite points with the same output. Regular output functions are bounded along bounded source branches. To apply this argument to rational functions defined on a chosen open, an inverse variable for the denominator can be included with the corresponding equation.

## Replay

Run `bash notes/C1339/mixed-sum/deformation-replay.sh --check "$ERGODIS_RLIB"` from the repository root using the native library compiled with the replay compiler. Rust 1.95.0 generated the certificate. The source, wrapper and certificate contain 5208, 633, 222 bytes, respectively. The rank checks use $(q,\alpha,\beta,T)=(1,2,3,0),(1,2,3,1),(1,0,3,0)$ over $\mathbf F_{23}$. The symbolic determinant and the product formula are exact integer polynomial calculations. The replay tests this finite fixture and the order of valuation, normalization and specialization.
