# Graph independence at the fibre $`u=3/2`$

The two graph evaluations on $`E:y^2=x^3-3024x-26136`$ give the matrix
```math
\begin{pmatrix}4&3\\0&5\end{pmatrix}
\quad\text{over }\mathbf F_7.
```
The rows correspond to primes 167 and 223. The columns correspond to
the rational Fano cycles $`A,B`$. The determinant is 6 modulo seven.
The target generators of order seven are the lexicographically first
affine points of that order, $`(13,83)`$ and $`(0,63)`$, respectively.
[Row certificate](rows.json)

## Replay

Run from this directory using Bash, Python 3, GNU coreutils, a C17 compiler,
PARI/GP, Singular, and SageMath with NumPy. The tested versions on
x86-64 Linux were GCC 15.3.0, Python 3.14.8 for the short checks, PARI/GP
2.17.3, Singular 4.4.1, and SageMath 10.9 with Python 3.13.18 and
NumPy 2.4.4. The commands use the executables on PATH by default.
Set the environment variables PYTHON, CC, GP, SINGULAR or SAGE to
select alternatives. The marked replay uses two workers by default.
Set GRAPH_WORKERS=1 to run it serially.

    bash replay.sh check
    bash replay.sh domains
    bash replay.sh marking 167 z 42
    bash replay.sh all

The short check verifies the SHA-256 manifest, regenerates the geometric
certificate and transports, then regenerates both graph rows from the
stored marked sums. The geometry checker takes the marked
finite-field models, uses Singular for the bad-locus dimensions and GP
for the incidence charts, and checks the elliptic point counts with
both direct enumeration and PARI. The transport checker compares the
two group maps against independent PARI isogeny and group arithmetic.
The row assembly evaluates the determinant and tests all 49 coefficient
pairs in $`\mathbf F_7^2`$.

The domain replay regenerates the 32 fixed-line domains for the eight
markings and four nonidentity classes per marking. It checks that each
enumerated line lies on the descended cubic by evaluating the cubic at
four distinct points on the line. The count of distinct reduced
echelon representatives attains the Lefschetz count for the independently
checked elliptic trace. The output binds each domain by the SHA-256 of
its sorted ten-byte echelon representatives. The domains contain
1,247,964 lines counted across markings and classes.
[Geometry](geometry/certificate.json) · [Line domains](lines.json)

A marking replay regenerates all four exact graph sums and compares its
output byte for byte to the corresponding JSON. The full replay checks
the following eight markings, plus the published seed case at $`23,z,9`$.
At $`167,z,-42`$ it also uses the prior paper's Python line enumerator
and checks the fast incidence evaluation against the reference edge
calculation wherever the fast chart applies.

| Prime | Source | Markings |
| ---: | :--- | :--- |
| 167 | $`z`$ | $`42,-42`$ |
| 167 | $`w`$ | $`108,-108`$ |
| 223 | $`z`$ | $`22,-22`$ |
| 223 | $`w`$ | $`133,-133`$ |

## Marked inputs and normalization

The parameters are $`z=261`$ and $`w=81/29`$. At each test prime both
markings split and the elliptic group order has seven-adic valuation
one. The marked evaluator reconstructs the five star coordinates from
conic incidences, checks extra edges and a transverse chord where the
chart applies, checks Frobenius compatibility, and sums the results.
The records contain 388,000 transverse chord checks. At 167 the root
has full rational two-torsion. Doubling the edges removes their
two-torsion ambiguity, and multiplying the seven-primary logarithms
by four restores the normalization. The selected affine generator
has exact order seven, independently of whether the full group is cyclic.

The fixed-line detector at both primes is $`(0,2,2,5,3)`$, in the
order used in the prior paper. The row assembly uses the factor eight
from the cup form and the inversion difference. It transports the
first source by nine times the normalized degree-three Vélu map and
the second by the reciprocal isomorphism of scale $`1/58`$. The two
markings are traced with coefficient $`1/2=4\bmod 7`$, and the common
quotient is identified with the minimal model using scale 96.
The assembly checks the resulting rows by applying the transport
scalars directly to the raw graph logarithms as well.
[Transport control](transport/control.json)

The stored marked-sum outputs are the eight original computations.
The public replay was checked by regenerating the geometry, transport,
rows, all 32 line domains and the prior-paper seed marking. The full
replay command is provided for separate regeneration of every marking.

The inference uses the specialization and fixed-line evaluation theorem
in Section 3 of *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the
Symmetric Fifth Power of an Elliptic Curve*,
including its isogeny transport and geometric hypotheses. The
computations verify the two named graph evaluations and their
independence. They do not give a complementary Selmer upper bound or
an analytic-order computation for this fibre.
[Prior paper source and references](previous-paper/README.md)

The manifest covers the replay inputs, sources and outputs. Byte counts in
byte-counts.tsv exclude the two inventory files.
