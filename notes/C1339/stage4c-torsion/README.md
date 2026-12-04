# Global torsion in the normalized leading term

**Proved.** For $T_\ell=\operatorname{Sym}^5 T_\ell(E)(-2)$, the global
invariants of $D_\ell=(T_\ell\otimes\mathbf Q_\ell)/T_\ell$ and of the
corresponding discrete module for $T_\ell^\vee(1)$ each have order two
at $\ell=2$ and order one at every odd prime. The product of the two
global torsion orders in the denominator of the
[normalized formula](../normalization.org) is $4$.

## Frobenius bounds

Each group of invariants embeds in the kernel of $1-F_p$ on the
discrete module for each good $p\ne\ell$. When the determinant is
nonzero this kernel has order
$\ell^{v_\ell(\det(1-F_p))}$ by Smith normal form over
$\mathbf Z_\ell$. Let $\alpha,\beta$ be the eigenvalues on the Tate
module, with $\alpha\beta=p$, and let $s_j=\alpha^j+\beta^j$.
The representation in the normalized formula has eigenvalues
$p^{-2}\alpha^{5-i}\beta^i$ for $0\le i\le5$. Pairing $i$
with $5-i$ gives
$$
\det(1-F_p)=p^{-6}\prod_{i=0}^{2}
    igl(p^2(1+p)-p^i s_{5-2i}\bigr).
$$
On the actual Tate dual the eigenvalues are $p$ divided by those on
the primal, the same multiset.

For $E\colon y^2=x^3-x^2-77x+289$, counting affine solutions and
adding the point at infinity gives $5$ and $28$ points at $3$
and $19$. The traces are $-1$ and $-8$. The determinant values
are $1340/27$ and $70659904/6859$ with numerator gcd $4$.
At coefficient prime $3$ use $p=19$, which has unit determinant
there, and at coefficient prime $19$ use $p=3$, also a unit.
Thus the only possible torsion is at $2$, and either global
torsion group embeds in the corresponding module killed by $4$.

## The image modulo four

The two-division cubic reduces modulo $3$ to a cubic with values
$1,2,1$ at $0,1,2$. Frobenius at $3$ therefore permutes the
nonzero two-torsion points as a three-cycle. The discriminant is
negative, so complex conjugation gives a transposition. These
permutations generate $\operatorname{GL}_2(\mathbf F_2)$.

By the [split Tate calculation at 11](../inertia-at-11/README.md),
inertia acts on the rank-two Tate module by a transvection of parameter
$3$ in a Tate basis. Modulo $4$, its square is $1+2E_{12}$
where $E_{12}$ is the elementary upper off-diagonal matrix. The
kernel of reduction from $\operatorname{GL}_2(\mathbf Z/4)$ is
the additive group $1+2M_2(\mathbf F_2)$. Conjugation factors through
the reduction modulo $2$. Conjugates of $E_{12}$ include
$E_{21}$ and the all-ones matrix. These span the trace-zero
subspace. The cube of Frobenius at $3$ is in the reduction kernel
and has determinant $3^3\equiv3\pmod4$. Since
$\det(1+2X)\equiv1+2\operatorname{tr}(X)\pmod4$, its image
completes the kernel. This proves that the full image on $E[4]$
is $\operatorname{GL}_2(\mathbf Z/4)$.

## Invariants on the two integral lattices

The twist $(-2)$ is trivial modulo $4$ because the cyclotomic
character takes values in $(\mathbf Z/4)^\times$. The dual twist
$(1)$ contributes $\det(g)$. Use the basis $x^{5-i}y^i$.
The three matrices with actions $U\colon y\mapsto y+x$,
$S\colon x\leftrightarrow y$, and $J\colon x\mapsto-x$,
fixing the variable not displayed, belong to the full image.

On the dual, the fixed-vector equation is
$\operatorname{Sym}^5(g)^t f=\det(g)f$. The determinant is $-1$ for
both $S$ and $J$. Thus on the primal a swap-fixed vector has the shape
$(a,b,c,c,b,a)$, and on the dual it has the shape $(a,b,c,-c,-b,-a)$.
In either shape the $J$ equation forces $a,b,c$ to be even. With
coordinates numbered from zero, the primal $U$ equations at
coordinates $4$ and $1$ give $a=c=0$. The dual transpose equations at
coordinates $1$ and $3$ give $a=0$ and $c=b$. In each case the nonzero
candidate survives every matrix in the group by the finite check
below, and has order two.

## Replay

From the Othello root, check the bundle hashes and reproduce the exact
certificate with Python 3.

```sh
(cd notes/C1339/stage4c-torsion && sha256sum -c SHA256SUMS)
python3 notes/C1339/stage4c-torsion/replay.py | diff - notes/C1339/stage4c-torsion/certificate.json
```

The script counts solutions directly over the two displayed finite
fields, computes the determinant by the trace recurrence, and tests
all $4^6$ vectors on both lattices using the full 96-element group.
An independent kernel-size check uses the native Ergodis prime-field
rank driver from the [inertia bundle](../inertia-at-11/README.md).
For each permissible residue vector modulo $2$, it counts lifts by
comparing the native ranks of the coefficient and augmented systems.
Use the core's pinned Nix shell and select a compiler-compatible
core library if the displayed cached library has changed.

```sh
nix develop ~/src/ergodis/nix -c bash -c '
  set -eu
  directory=$(mktemp -d)
  trap '\''rm -r "$directory"'\'' EXIT
  library="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
  rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$library")" --extern "ergodis=$library" notes/C1339/inertia-at-11/native.rs -o "$directory/rank"
  python3 notes/C1339/stage4c-torsion/replay.py --native-rank-driver "$directory/rank" | diff - notes/C1339/stage4c-torsion/certificate.json
'
```
