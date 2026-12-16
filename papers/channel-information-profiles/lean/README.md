# Lean companion for channel-information-profiles

Selected claim lem:layers · fragment · 6 declarations.

The length is 2⌈1/δ⌉−3 and d ≤ δ. The two noisy laws agree on both middle layers word by word. Adding the opposite tails at both receivers gives equal normalized B laws and disjoint A supports.

For 0 < δ < 1/2 choose ℓ+2 = ⌈1/δ⌉ and d = 1/(ℓ+2). Supply the four initial word laws, their support restrictions, uniformity within weight layers and the binomial formulas for the two middle masses of each noisy law.

The initial laws, permutation symmetry and noise-free copying by the channel require a realization on actual inputs. The proofs operate on the marginals. They do not prove the logarithmic lower bound, the full shortest-length claim or the entropy characterization.

The import-only entry point is TavisRudd.Papers.ChannelInformationProfiles.PaperInterface.
Verification.AxiomAudit prints every public type and axiom list.
The package pins Lean v4.32.0-rc1 and Mathlib 571b8a8e54219b4d393f75f4b8653fac08197fcc.
The proofs use no project axioms or native decisions.

From the workspace root, replay a clean package with the guarded queue.

~~~sh
root=papers/channel-information-profiles/lean
ns=TavisRudd.Papers.ChannelInformationProfiles
lean/scripts/lean-build-queue.py build --lean-root "$root" --cores 20-23 --profile single --threads 1 --cache-mode require "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
# Set run to the printed run directory after the aggregate gate passes.
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
make -C "$root" formal formal-audit AXIOM_LOG="${logs[0]}"
~~~

Use the captured output of a fresh elaboration. Source checks alone cannot
establish kernel acceptance. See verification/README.md for the comparison.
