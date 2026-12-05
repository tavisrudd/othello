# Draft email to Walter Gubler (heights note)

Status: draft for Tavis to edit and send. Fill in the DOI after the
Zenodo release. Attach or link the draft PDF.

---

To: Walter Gubler (Universität Regensburg)
Subject: Beilinson–Bloch heights of two Fano cycles on E^5: request for a specialist look

Dear Professor Gubler,

I am writing to ask whether you would be willing to look at a short draft
on arithmetic heights of codimension-three cycles, where your work on
non-archimedean local heights and tropical methods bears directly on the
finite-place computation.

The setting: E is the elliptic curve 176c2, y^2 = x^3 - x^2 - 77x + 289.
In a companion preprint I show that two cycles A, B on E^5, built from the
Fano surfaces of lines on two icosahedral cubic threefolds, give a Z_7
basis of the integral Bloch–Kato Selmer lattice of Sym^5 T_7(E)(-2), and
that L(Sym^5 E, s) vanishes to order exactly two at s = 3.

The draft computes the Beilinson–Bloch height matrix of A and B with
Künnemann's pairing. The finite contribution is (496/45) log 11 in one
diagonal entry and zero elsewhere, obtained from Gu's height formula,
cancellation on a good dyadic model, and intersection multiplicities on the
Tate skeleton at 11. The archimedean means are computed by a one-variable
Green transport along a genus-zero family covering X_0(3), checked against
an exact CM relation and a real arc on which the mixed height vanishes.
The resulting regulator, divided into the independently computed
L''(Sym^5 E, 3)/(2 Omega), is 1/(2^13 11^3) to 31 significant digits. That
agreement is numerical evidence for the conjectural leading-term formula,
not a proof.

The points where a specialist's judgment would help most are:

1. the use of Gu's formula and the Tate-skeleton multiplicities at 11,
   including the exceptional-line intersection that gives the mixed
   correction;
2. the comparison of diagonal Gauss orders through bad reduction at 3
   and 11;
3. whether the normalization of the pairing (Künnemann, divided by the
   degree of the field of definition) is used consistently with the
   leading-term formula.

The draft is public at DOI 10.5281/zenodo.24852205 (https://doi.org/10.5281/zenodo.24852205). The computations are reproducible from
the accompanying verification tree. Any comments, however brief, would be
very welcome, and I would of course be glad to acknowledge them.

With best regards,
Tavis Rudd
