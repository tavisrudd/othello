# C1412: classical spin-ground-state and orthogonal-coupling literature check

Date: 2026-12-09. Paper: `papers/conference-noise-metastability` (body.tex Sections 1-3 read:
model eq:model, spectral-defect identity eq:defect, Theorem thm:graph, Theorem thm:bridge).
Scope: bounded verification of two external-reviewer claims. No manuscript edits made.

## Summary

- Sources read at full text: **0**. Five arXiv PDFs fetched and cached; each was read in part
  (abstract, introduction, and the specific sections named below). Five further sources are
  metadata/abstract only.
- **Claim (1) (Gram matrices / extremal eigenspaces / subset rotations): CONFIRMED.**
  Schmidt and Luban (2003) bound classical ground energies by the extreme eigenvalue of the
  coupling matrix and describe "weakly symmetric" ground states whose spin-component rows are
  eigenvectors of that eigenvalue. Schmidt (2017, part I) proves all ground states "live on" an
  eigenspace of a dressed coupling matrix, parametrizes them by PSD Gram matrices
  `G = W Delta W^T`, `Delta >= 0`, and names "additional degeneracy", e.g. "independent rotations of
  a subset of spin vectors". Both place this in the Luttinger-Tisza / Lyons-Kaplan line.
  The paper should not present these devices as its own.
- **Claim (2) (deterministic orthogonal couplings, glassy landscapes, 1994): CONFIRMED, with scope.**
  Marinari-Parisi-Ritort II (1994) define the sine model (symmetric orthogonal coupling, Ising
  spins), a random orthogonal symmetric model, low-T spin-glass phase and "complex dynamical
  behavior"; Parisi-Potters (1995) study TAP metastable states for Ising spins with orthogonal
  couplings. All are **Ising** (spherical spins appear only as a computational device in
  Parisi-Potters); none treats XY/Kuramoto phases or low-noise diffusion.
- **Pre-emption:** no consulted source treats conference or Paley *signed* couplings, the
  order-10 ground-state graph (15 circles / doubled K6), the quartic junction mass law, the
  conductance/capacity reduction, or the Markov-chain limit. Closest structural analogues
  (inference, flagged below): MPR II's exact Ising ground state of the sine model is a binary
  (Legendre-sequence) eigenvector, and its geometric remark `O = 2P - 1` writes the energy through
  the projection of a sign vector onto an eigenspace, an Ising analogue of eq:defect.
- Kuramoto on *unsigned* Paley graphs exists (Medvedev-Tang 2014; Chiba-Medvedev-Mizuhara 2018,
  abstracts only); not the signed conference coupling.

## Sources

Cache = `/tmp/persistent/tavis/lit-search/` (manifest key; SHA-256 of the fetched PDF).

1. H.-J. Schmidt, M. Luban, "Classical ground states of symmetric Heisenberg spin systems",
   J. Phys. A 36 (2003) 6351-6378, doi:10.1088/0305-4470/36/23/306 (Crossref); arXiv
   cond-mat/0209157 (arXiv title "...symmetrical...").
   Version read: v2. Key `arXiv:cond-mat/0209157`,
   sha256 `536df69407a995f1ddd3046c7a54de3eb05e5a717e52f1dfce43ffc76acb31c6`.
   Depth: partial: abstract, Sec. 1 intro, Sec. 2 gauge discussion, Lemma 1, the
   "weakly symmetric" definition and Lemma 2 (text lines ~1-200, 418-470).
   Establishes: `N j_min <= E_min` (Lemma 1); a weakly symmetric state is one whose N x 3
   component matrix has all rows eigenvectors of J for one eigenvalue; weakly symmetric ground
   states belong to `j_min`. Focus: point-group-symmetric systems (polygons, polyhedra).
2. H.-J. Schmidt, "Theory of ground states for classical Heisenberg spin systems I",
   arXiv:1701.02489 (2017). Version read: v2. Key `arXiv:1701.02489`,
   sha256 `753fb81040f8e84402c2eab5b665364c4e122d596d42efcc71556b3c954e907c`.
   Journal version not checked (metadata not consulted).
   Depth: partial: abstract, Sec. I intro, references, Sec. II B (Gram matrices, Prop. 4,
   Def. 1 "living on S", ADE eq. (38)-(39), Prop. 6).
   Establishes: ground states built from eigenvectors of a "dressed J-matrix" (couplings plus
   Lagrange diagonal) at the maximum of its minimal eigenvalue; configurations of any dimension M
   (Ising M=1, coplanar M=2, ...); Gram matrices remove the O(M) degeneracy exactly (Prop. 4);
   `H = Tr(G J)`; Gram matrices of configurations on eigenspace S are `W Delta W^T`, `Delta >= 0`
   solving a linear "additional degeneracy equation"; additional degeneracy "for example, if
   independent rotations of a subset of spin vectors are possible" (AF bow tie example).
   Parts II-VI exist (arXiv 1707.02859, 1707.06512, 1710.00318, 2002.12705, 2005.10487; metadata
   only, not read).
3. J. M. Luttinger, L. Tisza, "Theory of dipole interaction in crystals", Phys. Rev. 70 (1946)
   954-964, doi:10.1103/physrev.70.954. Metadata only (Crossref; initials per Schmidt 2017 ref. [1]).
4. D. H. Lyons, T. A. Kaplan, "Method for determining ground-state spin configurations",
   Phys. Rev. 120 (1960) 1580-1585, doi:10.1103/physrev.120.1580. Metadata only (Crossref;
   initials per Schmidt 2017 ref. [2]).
5. T. A. Kaplan, N. Menyuk, "Spin ordering in three-dimensional crystals with strong competing
   exchange interactions", Philos. Mag. 87 (2007) 3711-3785, doi:10.1080/14786430601080229.
   Metadata only (Crossref title/authors/pages). "Kaplan and Menia" as named in the brief was
   **searched and not found** (arXiv `all:Menia`, Crossref); Menyuk is the nearest match. Whether
   this paper contains the "generalized Luttinger-Tisza method" was **not verified** (not read).
6. Z. Xiong, X.-G. Wen, "General method for finding ground state manifold of classical Heisenberg
   model", arXiv:1208.1512v2. Abstract only: translation-invariant infinite lattices, spiral
   theorem; not finite signed complete graphs.
7. E. Marinari, G. Parisi, F. Ritort, "Replica field theory for deterministic models: I. Binary
   sequences with low autocorrelation", J. Phys. A 27 (1994) 7615-7645,
   doi:10.1088/0305-4470/27/23/010; arXiv hep-th/9405148. Version: v1. Key
   `arXiv:hep-th/9405148`, sha256 `6fb0c96d4e0d77e04bde87ac4329aefa604737d5264441d1462c2b590a73e0cc`.
   Depth: abstract only. Binary (Ising) low-autocorrelation model, replica theory, number theory.
8. E. Marinari, G. Parisi, F. Ritort, "Replica field theory for deterministic models. II. A
   non-random spin glass with glassy behaviour", J. Phys. A 27 (1994) 7647-7668,
   doi:10.1088/0305-4470/27/23/011; arXiv cond-mat/9406074. Version: v1. Key
   `arXiv:cond-mat/9406074`, sha256 `60ff056066892cee39fc3090f3add3990bc0921cdd31dab51a4533308afdc15a`.
   Depth: partial: abstract, Sec. 1 (model eqs. (1)-(4)), Sec. 2 (Legendre ground state,
   eqs. (10)-(12)), Sec. 3 opening (eqs. (13)-(14)), eqs. (26)-(28).
   Establishes: sine model `S_x(sigma_y) = N^{-1/2} sin(2 pi x y / N) sigma_y`, `sigma = +-1`;
   for prime p = 4n+3 an explicit ground state from the Legendre sequence via Gauss sums; random
   model `H_O = sum O_xy sigma_x sigma_y` with O generic orthogonal symmetric; `O = 2P - 1` with
   P a projector, and the ground state read geometrically as the hypercube vertex nearest the
   subspace F; low-T spin-glass phase and complex dynamics.
9. G. Parisi, M. Potters, "Mean-field equations for spin models with orthogonal interaction
   matrices", J. Phys. A 28 (1995) 5267-5285, doi:10.1088/0305-4470/28/18/016; arXiv
   cond-mat/9503009. Version: v2. Key `arXiv:cond-mat/9503009`,
   sha256 `f285cecc03ddee23773a6d28dd850da074305fd1fa63ee80378b7f6c91a8a08f`.
   Depth: partial: abstract, intro, sine-model passage (eqs. (7)-(8)), grep for
   spherical/ground-state passages.
   Establishes: TAP metastable states for **Ising** spins with orthogonal couplings (random,
   fully frustrated hypercube, sine model); complexity extensive in `T_RSB < T < T_M`; spherical
   model used for the high-temperature expansion.
10. G. S. Medvedev, X. Tang, arXiv:1407.3990v3 (2014); H. Chiba, G. S. Medvedev, M. S. Mizuhara,
    arXiv:1805.03786v1 (2018). Abstracts only: Kuramoto on unsigned Paley (and other) graphs.

## Searches with no relevant hit (searched, found nothing)

- arXiv `abs:"conference matrix" AND (spin OR Kuramoto OR oscillators OR XY)`: 0 results.
- arXiv `abs:Paley AND (Kuramoto OR "XY model" OR "spin glass")`: only item 10 (unsigned graphs).
- arXiv/Crossref "Kaplan Menia" generalized Luttinger-Tisza: no record under that name.
- Not accessed: items 3-5 full text (paywalled; not attempted). This is "could not access /
  not attempted", not a negative.

## Inferences (mine, not stated by the sources)

- eq:defect is the Luttinger-Tisza / Schmidt-Luban Lemma 1 bound specialized to `C^2 = l^2 I`
  (sign flipped: E = -z*Cz/2 so the top eigenvalue of C plays j_min). With zero diagonal the
  dressed matrix at lambda = 0 is already optimal when the bound is attained, so "unit-modulus
  vectors in the +l eigenspace" is Schmidt's "configurations living on S" with M = 2.
- Theorem thm:graph's classification (15 quadrature circles, doubled K6 incidence) is an explicit
  solution of Schmidt's rank-<=2 additional-degeneracy problem for Paley(9); no consulted source
  computes it. The arc rotations `s_a cos tau + i s_b sin tau` are an instance of his "additional
  degeneracy".
- MPR's sine-model Legendre ground state and the paper's binary +l eigenvectors share a mechanism
  (a +-1 vector that is an eigenvector of a symmetric orthogonal coupling saturates the spectral
  bound); the sine matrix is not a +-1 matrix, so this is an analogy, not a pre-emption.
- Nothing consulted addresses the singular junction mass, capacity/conductance network, polynomial
  transition time, Poincare inequality, or Markov limit; claims (1)-(2) do not touch these.

## Proposed neutral wording

Location: body.tex Section 1 (sec:intro), paragraph at line 20, directly after the sentence ending
"...equivalent for signed complete graphs to $C^2=(n-1)I$." (before "Using thermal
fluctuations..."). Optionally add `\cite{luttingertisza,schmidtluban}` after "Each sign vector
saturates \eqref{eq:defect}" in the proof of Theorem thm:graph.

> The identity \eqref{eq:defect} is the Luttinger--Tisza eigenvalue bound for this coupling: the
> energy is bounded below by the extremal eigenvalue, and when the bound is attained the ground
> states are the unit-modulus vectors of the extremal eigenspace~\cite{luttingertisza,lyonskaplan,schmidtluban}.
> Schmidt developed this description in general, representing ground states by positive
> semidefinite Gram matrices of configurations living on an eigenspace and separating global
> rotations from additional degeneracies such as independent rotations of spin subsets~\cite{schmidt2017};
> Theorem~\ref{thm:graph} computes that degeneracy explicitly for the order-ten conference matrix.
> Symmetric orthogonal couplings, of which $C/\ell$ is one, were studied for Ising spins by
> Marinari, Parisi and Ritort and by Parisi and Potters, who found glassy behaviour without
> quenched disorder and, for the sine model, an exact binary ground state built from a Legendre
> sequence~\cite{mpr2,parisipotters}.

Bibliography (from consulted metadata only; style matches existing `\bibitem`s):

```latex
\bibitem{luttingertisza} J. M. Luttinger, L. Tisza, Theory of dipole interaction in crystals, \emph{Phys. Rev.} 70 (1946), 954--964, \url{https://doi.org/10.1103/PhysRev.70.954}.
\bibitem{lyonskaplan} D. H. Lyons, T. A. Kaplan, Method for determining ground-state spin configurations, \emph{Phys. Rev.} 120 (1960), 1580--1585, \url{https://doi.org/10.1103/PhysRev.120.1580}.
\bibitem{schmidtluban} H.-J. Schmidt, M. Luban, Classical ground states of symmetric Heisenberg spin systems, \emph{J. Phys. A} 36 (2003), 6351--6378, \url{https://arxiv.org/abs/cond-mat/0209157}.
\bibitem{schmidt2017} H.-J. Schmidt, Theory of ground states for classical Heisenberg spin systems I, preprint (2017), \url{https://arxiv.org/abs/1701.02489}.
\bibitem{mpr2} E. Marinari, G. Parisi, F. Ritort, Replica field theory for deterministic models. II. A non-random spin glass with glassy behaviour, \emph{J. Phys. A} 27 (1994), 7647--7668, \url{https://arxiv.org/abs/cond-mat/9406074}.
\bibitem{parisipotters} G. Parisi, M. Potters, Mean-field equations for spin models with orthogonal interaction matrices, \emph{J. Phys. A} 28 (1995), 5267--5285, \url{https://arxiv.org/abs/cond-mat/9503009}.
```

Caveats before use: items 3-4 are cited from metadata only; a cited-text check (at least the LT
bound statement in Lyons-Kaplan) is advised before release. Schmidt 2017's journal version was
not looked up; cite as preprint unless checked. The paper has no `\doi` macro; DOIs are given as `\url`.

## Integration (2026-12-09, main session)

Added to the introduction after the Marvel–Strogatz–Kleinberg sentence, citing `schmidtluban`,
`schmidt2017`, `mpr2` and `parisipotters` (all four read in part; see above). Luttinger–Tisza and
Lyons–Kaplan are **not** cited directly: only their metadata was consulted. The text attributes
the bound to them through Schmidt–Luban ("who trace it to ..."), which is a secondary attribution
at the depth Schmidt–Luban was read. The ledger is unchanged; the `thm:graph` row already says
the spectral-defect method is classical. Suggested by Astra (ChatGPT); verified here.
