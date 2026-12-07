# C1384 abstract proposal (cold read 2: major comment 1, minor comment 16)

Status: proposal for Tavis. Not applied to `sym5_griffiths_exceptional.tex` or the README lede.
The README lede repeats the abstract, so the same two edits apply to its second paragraph.

## Edit 1 (major comment 1: conditionality on the companion paper)

Old (last sentence of the abstract):

> The proof rests on a computer-assisted local certificate from earlier work, on exact finite
> group computations, and on Faltings' theorem.

New:

> The results are proved relative to earlier work, whose certificate machinery for a general
> coefficient prime and computer-assisted local certificate they use; the proof also rests on exact
> finite group computations and on Faltings' theorem.

## Edit 2 (minor comment 16: "for large such ℓ")

Old:

> For such \(\ell\), a gonality bound for curves with affine monodromy shows that only finitely many
> fibres of degree at most four vanish, and for large such \(\ell\) only finitely many rational
> \(j\) have non-surjective image.

New:

> For such \(\ell\), a gonality bound for curves with affine monodromy shows that only finitely many
> fibres of degree at most four vanish, and for such \(\ell\equiv3\pmod4\) with \(\ell\ge23\) only
> finitely many rational \(j\) have non-surjective image.

(The precise range of Corollary `cor:surjective` is ℓ ≥ 37 or ℓ ∈ {23, 31}; every prime
ℓ ≡ 3 mod 4 with ℓ ≥ 23 is in it, and that is the range Theorem `thm:cofinite-ell` uses.)

## Full abstract after both edits

We prove that for all but finitely many rational numbers \(j\), and for every elliptic curve
\(E\) over a number field with \(j\)-invariant \(j\), the symmetric-fifth summand of the rational
Griffiths group of codimension-three cycles on \(E^5\) is infinite-dimensional, both over
\(\overline\Q\) and over \(\C\). The finite exceptional set is not effective. The mechanism is a
family of Abel--Jacobi classes: over the modular curve \(X_0(3)\), the classes of Fano-surface
cycles reduced modulo a prime \(\ell\) form a torsor under the symmetric fifth power of the
\(\ell\)-torsion, whose monodromy is the full affine group whenever the torsor is nontrivial, and
a Galois-image criterion converts a nonzero fibre of this torsor into local certificates for every
curve whose mod-\(\ell\) image is surjective. An integral Betti class shows that the torsor is
nontrivial for all \(\ell\) outside a finite set that is not computed. For such \(\ell\), a
gonality bound for curves with affine monodromy shows that only finitely many fibres of degree at
most four vanish, and for such \(\ell\equiv3\pmod4\) with \(\ell\ge23\) only finitely many
rational \(j\) have non-surjective image. At the prime \(7\) the same method reaches every
rational \(j\) outside a finite set and three modular curves of level \(7\). The results are
proved relative to earlier work, whose certificate machinery for a general coefficient prime and
computer-assisted local certificate they use; the proof also rests on exact finite group
computations and on Faltings' theorem.

## Decision (Tavis, 2026-12-07)

Not applied. Abstract unchanged: the conditionality on the companion and the l thresholds are body details (both already in the body).
