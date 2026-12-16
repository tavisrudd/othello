# Selected claim audit

Selected claim lem:layers · fragment · 6 declarations.

A finite word space with natural-valued weight. The two experiments give A marginals a,b on opposite sides of the cut and B marginals f,g with one-sided noise.

The zero-flip and one-flip probabilities coincide. On each middle layer, equal sums of constant masses give equal individual probabilities. Add the lower tail of g to the first experiment and the upper tail of f to the second. Sum the pointwise equality to obtain the common normalizer. The cut separates the two A supports.

The initial laws, permutation symmetry and noise-free copying by the channel require a realization on actual inputs. The proofs operate on the marginals. They do not prove the logarithmic lower bound, the full shortest-length claim or the entropy characterization.

Run from the Lean package.

~~~sh
python3 -B verification/review_claim.py lem:layers --types
~~~

This selected comparison uses the existing TeX label and its adjacent
proof. It leaves the manuscript unchanged. The hashes bind normalized
statement, proof, preceding context in finite.tex, public headers,
definition bodies and printed types. The type snapshots come from this
solution. The graph records manuscript dependencies in scope. After
reviewing any changed correspondence, use the reader's --refresh flag
to record digests. Run make formal for source checks and drift tests,
then make formal-audit with AXIOM_LOG from the guarded build.
