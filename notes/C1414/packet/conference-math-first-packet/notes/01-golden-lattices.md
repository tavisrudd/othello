# Golden-conjugate lattice geometry and quasicrystal reconstruction

**Status:** established ingredients, exact cross-identifications and candidate inverse algorithms. Not a new crystallographic classification. Source comparison: Rauschning–Slodowy (2002), pp. 688–689; Zappa et al. (2014), §3; density-wave study (2025), Eqs. (2)–(3). See `LITERATURE_AUDIT.md`.

## 1. Same operator, not merely analogous symmetry

Choose the normalized real symmetric order-six conference matrix B, so B²=5I. Put P±=(I±B/√5)/2 and Φ=(I+B)/2. The two projectors have rank three, and Φ has eigenvalues τ=(1+√5)/2 and −τ⁻¹. Consequently Φ²=Φ+I and Φ³=2I+B. The two eigenspaces are the physical and perpendicular space of the standard six-dimensional cut-and-project realization, with an overall scale and possible exchange of the spaces. The six vectors √2 P₊eᵢ form a unit equiangular tight frame; their Gram matrix is I+B/√5.

In the coordinate convention used here, the three lattice modules are Z⁶, D₆={x∈Z⁶:∑xᵢ even}, and D₆* = Z⁶+Z·1/2. The FCC convention in some crystallographic texts is a rescaled D₆. A face-centred direct lattice has a body-centred reciprocal lattice; do not conflate their indexed diffraction rules.

On Z⁶, Φ is not integral because all entries of I+B are odd. Φ²=I+Φ is also nonintegral, whereas Φ³ is integral with determinant −1. On the least Φ-stable over-lattice D₆*, Φ is integral and unimodular, and by symmetry and duality the same is true for D₆. These are statements about lattice-module automorphisms. An arbitrary decorated model set need not itself be exactly self-similar under the corresponding inflation; the window and decoration matter. The tau³ and tau scalings are classical crystallographic data.

The 2025 paper gives twice its Eq. (3) scaling matrix minus I as

```
 0 -1  1  1  1 -1
-1  0  1  1 -1  1
 1  1  0  1  1  1
 1  1  1  0 -1 -1
 1 -1  1 -1  0  1
-1  1  1 -1  1  0
```

The script verifies its square, constructs a signed-permutation equivalence to normalized Paley order six (zero-based permutation (0,1,3,4,2,5) and signs (1,−1,1,1,1,−1), with the convention of the code), and checks the integral Φ action in the basis (e₁,…,e₅,1/2·1). It also checks its action on the dual lattice. This establishes actual coincidence of the operators, not just similar eigenvalues. It is an attribution witness, not a novelty result.

## 2. The rational conjugacy-class carrier and its reduction

Rauschning–Slodowy construct a 6-dimensional module from one of the two conjugacy classes C of 12 elements of order five in A₅. Inversion pairs the elements inside C. On odd functions, an adjacency operator Δ sums values at elements whose product with a given element has order three. Choose one element per inversion pair, giving a signed six-axis basis. Its entries are

Bᵢⱼ = 1_{ord(gᵢgⱼ)=3} − 1_{ord(gᵢgⱼ⁻¹)=3}.

Their operator commutes with A₅ and satisfies Δ²=5I. The other conjugacy class is canonically reached by g↦g². This map takes each inverse pair to an inverse pair and commutes with A₅ conjugation. `check_slodowy.py` enumerates the 60 even permutations, builds the two operators in the matched inverse-pair basis and verifies B′=−B, B²=5I and the signed conjugation action. This is a direct exact calculation from the earlier construction, not a claim the earlier paper explicitly states the signed equation. It considerably lowers the plausible novelty of any *unmarked* golden sign exchange.

The lattice D₆* is stable under all signed permutations. Its mod-two reduction M has dimension six over F₂. Φ satisfies its irreducible golden polynomial mod 2, giving F₄ scalars. The current Chordal paper identifies the commutator heart H=[A₅,M], dimension four over F₂, with the permutation augmentation heart; the quotient is a trivial F₄ line. It already cites Bleher for the abstract nonsplit module classification. Our independent finite check of the crystallographic matrix recovers the order-60 signed subgroup, a four-dimensional heart, no nonzero fixed vector, and the augmentation image; the relation Φ_{−B}=1−Φ_B reduces to Φ̄². The no-fixed-vector check confirms nonsplitting for this realization, since a trivial quotient splitting would give a fixed vector. The script is not a substitute for the manuscript's general proofs or classification of the simple heart.

**Priority conclusion:** rational operator and conjugate representations, lattice types and golden sign exchange are classical or immediate consequences. In addition to Bleher, acknowledge the rational carrier literature. The meaningful remaining comparison is the specific marked reconstruction of the F₄ action on the common heart, together with its exact relation to the separate chordal-line torsor. The general n root-weight saturation and mod-eight dichotomy need their own literature comparison; the n=6 example alone does not subsume them.

## 3. A useful arithmetic obstruction for diffraction indexing

The physical projection of a rank-six lattice is dense as a module; peak positions alone at finite precision cannot guarantee unique indices. However, a bound on internal-space norm gives a cheap separation certificate.

For nonzero x∈Z⁶ let a=xᵀx, b=xᵀBx. Then

```
||P₊x||²=(a+b/√5)/2,
||P₋x||²=(a−b/√5)/2,
||P₊x||² ||P₋x||²=(5a²−b²)/20.
```

Both projections are nonzero because no nonzero rational vector lies in either irrational eigenspace. Thus 5a²−b² is a positive integer and the product is at least 1/20. If x∈(1/2)Z⁶, apply the same bound to 2x, giving product ≥1/320. This deliberately loose Diophantine bound is classical in spirit; the useful feature is its simple certificate in conference coordinates.

Suppose candidate reciprocal indices u,v in L⊂(1/2)Z⁶ each have internal projected norm ≤R. Then ||P₋(u−v)||≤2R. Distinct indices have physical separation ≥1/(2√320 R). Therefore, two indices cannot both lie within physical tolerance δ of one peak if 2δ<1/(2√320 R). If L⊂Z⁶, replace 320 by 20. This is in normalized projector units; actual lattice scales and experimental coordinate transforms must be applied. The internal bound cannot be inferred from position alone. Weak peaks may have large internal coordinates. If no physically justified R is known, the certificate does not establish identifiability.

### A proposed exact indexing experiment

1. Generate finite labelled reciprocal modules for the primitive and two centred types with bounded physical and internal radii. Use a declared window/intensity model. Use the known reciprocal/direct convention.
2. Apply unknown rotations, scales, finite strain, missing peaks and measurement noise. Compare conventional six-index least squares or search with interval-certified candidate enumeration in Q(√5), using the separation bound as a rejection/uniqueness witness.
3. Explore parity/extinction and lattice-index tests to distinguish candidate lattice types. Absence of peaks may reflect weak intensities, systematic extinction or noise; sparse peak positions alone do not prove a centring type. Global sign changes, conjugate embeddings and unlabelled observations may leave gauge ambiguities. State exactly what is recoverable.
4. Seek sparse labelled observables of orientation that correspond to the actual reconstruction invariants of the portfolio. Recovering B from abstract alignment does not mean an X-ray experiment measures that alignment.
5. Compare to published crystallographic indexing software and robust integer-relation methods. Require improvement in rejection cost, ambiguity certification, or data sufficiency, not rediscovery of six-index diffraction.

## 4. A concrete physical dataset and open dynamical question

Takakura et al. (2025) studied meteoritic icosahedrite by synchrotron X-ray diffraction and report a six-wave phason modulation with roughly 20 nm wavelength and perpendicular-space polarization. This is an unusually direct physical occurrence of the complementary-axis geometry. It offers an empirical target for modelling six-axis phason strain and satellite peaks. Obtain the actual supplementary files/data access information and crystallographic conventions; no measurements are included here.

The next question is whether the arithmetic orientation carrier or the singular-energy approach can yield cheaper inference of phason modulations, their interaction coefficients, and possibly reduced flip dynamics. Static diffraction alone does not measure transition rates; dynamics needs time-resolved scattering or a validated microscopic model. Do not apply the oscillator quartic theorem without deriving its hypotheses from that material model. More generally, Zappa–Twarock's links to capsid geometry offer another natural place to seek the same six-axis representation, but the biological dynamics and structural data are separate research programmes.
