# Restricting a cocycle to a monodromy kernel

Start with `Translations.full_image_of_neg_one` in
`TavisRudd/Papers/Sym5FanoFamily/PaperFacing/Translations.lean`.
Suppose a group acts irreducibly on a vector space over an odd prime
field. Fix a homomorphism q through which the action factors. If an
element z acts by −1 and q(z) commutes with the image of q, every
representative of a nonzero first cohomology class takes **every**
vector as a value on ker q.

Of 2 selected proof passages, 2 are fragments. The companion concerns
the algebraic steps in the proofs of `thm:cofinite` and
`thm:division-degree`. Neither conclusion is formalized in full.

## Where the kernel matters

In the geometric argument (“The two classes” in the proof of
`thm:cofinite`), q records elliptic monodromy. The kernel
acts trivially on the symmetric power. The theorem gives the entire
translation group for a single nonzero residual combination. It takes
irreducibility for the acting group, nonvanishing and the scalar lift
as inputs. To apply simplicity for the monodromy image one must identify
that image. Constructing
the covers and deducing geometric connectedness are separate steps.

In the division argument q records the action on the **full** Tate
module, even when the coefficients of the cocycle have been reduced.
The kernel of the residual action of the absolute Galois group can
strictly contain the full Tate-module kernel. Detecting a class only
on that larger kernel would not suffice.
Apply `Restriction.exists_nonzero_on_kernel` to a nonzero combination
of the two residual classes. This excludes vanishing on the full
Tate-module kernel. The two-copy argument also needs separation by
a scalar combination and the integral lifting step. These remain
outside this proof. The Lean statements use ordinary group cohomology.
They do not construct the continuous Galois representations or cocycles.

## Proof and conventions

Write t(gh) = ρ(g)t(h) + t(g). If t vanishes on ker q, it agrees on
the two products zg and gz because their images agree. When ρ(z)
acts by a scalar a, this gives

    (a − 1)t(g) = ρ(g)t(z) − t(z).

For a − 1 a unit, the witness for the inhomogeneous coboundary is
(a − 1)⁻¹t(z), hence −t(z)/2 at a = −1. This calculation works over
a commutative ring. It needs no central lift upstairs. When the kernel
acts trivially, every coboundary vanishes there and
`Restriction.class_eq_iff_agree` detects equality of classes.

With trivial kernel action, `Translations.kernelHom` is the restriction
of t to ker q as a homomorphism to the additive group.
Conjugating n in the kernel by g sends t(n) to ρ(g)t(n). Its image
is therefore a stable additive subgroup. Over the prime field this
subgroup is a subspace. Irreducibility forces it to be the whole
space as soon as it contains one nonzero vector. Over an extension
of the field with p elements, additivity alone would only give a
prime-field subspace.

## Verification

The common namespace is `TavisRudd.Papers.Sym5FanoFamily`. The public
entry point is `PaperInterface`, and the separate module
`Verification.AxiomAudit` requests the type and axiom dependencies of
each of the nine declarations. All nine use only `propext`,
`Classical.choice` and `Quot.sound`. See `verification/README.md` for the
paper comparison. Use Python 3.11 or later from the paper directory.

```bash
python3 -B lean/verification/check_formal_artifact.py --source-only
python3 -B lean/verification/review_claim.py thm:cofinite --types
python3 -B lean/verification/review_claim.py thm:division-degree --types
python3 -B lean/verification/test_formal_artifact.py
```

The package pins Lean `v4.32.0-rc1` and Mathlib
`571b8a8e54219b4d393f75f4b8653fac08197fcc`. For a clean replay
with the development repository's guard and Nix environment, start
at the repository root on a host with the indicated cores available.

```bash
paper=papers/sym5-fano-family
ns=TavisRudd.Papers.Sym5FanoFamily
lean/scripts/lean-build-queue.py build --lean-root "$paper/lean" \
  --cores 20-23 --profile single --threads 1 --foreground 3600 \
  --error-lines 8 --cache-mode require \
  "$ns.PaperInterface" "$ns.Verification.AxiomAudit"
```

Require successful completion including the aggregate trace check.
Set `run` to the absolute run directory reported by the queue. The
checker needs the complete standard output of a fresh elaboration
of the audit module against the built interface.

```bash
logs=("$run"/logs/"$ns.Verification.AxiomAudit.quiet"/*/*/stdout.log)
test "${#logs[@]}" -eq 1 && test -f "${logs[0]}" &&
  (cd "$paper" && python3 -B lean/verification/check_formal_artifact.py \
    --axiom-log "${logs[0]}")
```

The stored types are snapshots of this solution. A match detects drift
and does not establish agreement with an independently authored target.

The same source checks, tests and log comparison are available as
Make targets. From the paper directory with an absolute audit log
path, run

```bash
make -C lean formal
make -C lean formal-audit AXIOM_LOG="$AXIOM_LOG"
```

These targets use Nix by default. Set `PYTHON=python3` when using a
local interpreter. Neither target runs Lean.
