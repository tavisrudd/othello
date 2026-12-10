# Equivariant Pfaffian Presentations of the Icosahedral Cubic Pencil

Tavis Rudd · December 2026

[Manuscript (PDF)](icosahedral_cubic_pencil.pdf) · [TeX source](icosahedral_cubic_pencil.tex) · [Verification guide](verification/README.md)

**The cubic threefolds invariant under the icosahedral group A₅, acting irreducibly on ℙ⁴, form a pencil X_t = {s + t·c = 0} spanned by the Segre cubic s and the six-nodal conference cubic c. We prove that every member, singular or not, is the Pfaffian of a skew 6×6 matrix of linear forms equivariant for the binary icosahedral group acting on Sym⁵ of its natural representation. These matrices form a projective line, which maps to the pencil by the explicit cubic map t = 3ρ(ρ² + 3)/(5 − 9ρ²), branched exactly over the two chordal and the two five-cusp members; a smooth member has exactly three such presentations and no others. For a smooth member over a field of characteristic zero, these three presentations are a torsor under the A₅-fixed subgroup of the intermediate Jacobian, a group scheme of order three with the Galois module structure of the kernel of the dual of a three-isogeny φ: R_z → E_z; here z = 9/t² is a Hauptmodul for X₀(3). Over ℚ(t) the torsor class is, up to sign, the descent image of an explicit section of R_z. We also prove that the intermediate Jacobian of every smooth member is isogenous over its field of definition to R_z⁵, and that the Fermat and Klein cubics are exactly the members at the complex multiplication points z = −3 and z = 5 ± 8√−11.**

## Method

The equivariant skew matrices are written down once in the binary model of the icosahedral group, as transvectants with Klein's invariant form of degree twelve, and their Pfaffian is translated to the six-point coordinates. The torsor theorem combines the count of presentations with Beauville's correspondence between Pfaffian presentations and instanton bundles and with the Iliev–Markushevich–Druel description of the instanton moduli space inside the intermediate Jacobian: an equivariant presentation is a fixed point of an affine A₅-action, so the presentations form a torsor under the fixed subgroup. Its Galois character is read off from the discriminant of the fibre cubic, and it equals the character of the kernel of the dual isogeny.

## Earlier work

Ballard, Duncan and Zhang stated the Pfaffian property of the smooth members as expected. Tschinkel and Zhang proved it for the Klein, Segre and six-nodal cubics under larger groups. Hartlieb proved that the intermediate Jacobians are isogenous to fifth powers of elliptic curves and lie on a special curve. The complex multiplication of the Fermat and Klein Jacobians is due to Roulleau, van Geemen and Yamauchi, and Adler.

## Verification

| Claim                                                                    | Status                                                            | How to check |
|--------------------------------------------------------------------------|-------------------------------------------------------------------|--------------|
| Coordinates of the pencil, discriminant and Fricke identities            | exact replay (SymPy)                                              | `make check` |
| Equivariant Pfaffian identity, the map, branch values, fibres            | exact replay over ℚ(ζ₅); independent check modulo seven primes    | `make check` |
| Hauptmodul identities and the class-number-one table                     | exact replay; q-expansions to q⁴¹                                  | `make check` |
| Fermat and Klein locations; Klein's member at 11                         | exact replay over ℚ(√−3) and ℚ(ζ₁₁); point-count cross-check      | `make check` |
| Torsor class equals ±κ(P₂) over ℚ(h); P₁ excluded                        | exact factorization over ℚ(ρ); specializations (PARI/GP)          | `make check` |
| Torsor theorem, classification of presentations, equivariant Siegel locus | proved in the manuscript, with cited results on instanton bundles | reading      |

From the paper directory, `make check` verifies the hashes, replays the evidence programs and builds the manuscript. TeX comes from the paper's Nix flake; the evidence programs use `uv` with pinned SymPy 1.14.0 and NumPy 2.5.4, and PARI/GP 2.17.3 from nixpkgs.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with proof
exploration, literature research, exact computation, verification, and
manuscript drafting and revision. The author checked the resulting arguments,
computations, code, and cited sources, reviewed and edited all AI-assisted
material, and assumes responsibility for all content.

## License

CC BY 4.0. See LICENSE.
