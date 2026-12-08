# How individual claims are tracked, checked and audited

This is a guide to the programme's claim-level research infrastructure, followed by two concrete examples from the focal papers. It is based on the repository at revision `dc8fdef39a6cb55a899dc6437dae104d07efde1d`; it reports what the files say at that snapshot. This archaeology did **not** run the papers' gates, build Lean or replay the mathematical computations. The underlying sources are identified in `data/evidence.tsv` under CT01–CT12.

## Why attach metadata to individual claims?

A paper is not one indivisible verification object. One theorem may have a conceptual proof; a lemma may use a cited theorem under particular hypotheses; another result may depend on a finite computation; a Lean file may formalize only a conditional core. A reader needs to know which support applies to *which* claim.

## From claim-map drift to a source check

The formal-annotation conventions record an actual drift incident: a manuscript restructure replaced a headline theorem’s proof while its separate coverage row remained unchanged and continued to describe the previous argument. In response, the documented system puts stable identifiers and coverage declarations in the manuscript source itself. A checker follows them to the claim map and the registries for imported results and computational evidence. `cubic-stabilization-m1` is the reference implementation. The conventions do not identify the date of the incident or adoption. [CT01]

For example, if an edit changes the normalized statement of an annotated theorem while leaving its claim-map digest untouched, the checker flags the mismatch for review. The same applies to a changed formal terminal signature. These checks detect specific kinds of artifact drift; they do not automatically catch a changed proof whose statement and terminal signatures remain the same. Authored dependency annotations help expose proof dependencies but can themselves be incomplete. Assessing the mathematical correspondence still requires review. [CT01,CT08]

CT01 records the problem and the response in the pinned December 8 conventions. It does not provide a dated adoption history or identify the first edit that prompted the system.

## What metadata is recorded

In that paper's source, theorem-like statements can carry invisible machine-readable annotations. They print no extra text in the typeset article but give the checking tools stable identifiers to follow. [CT01,CT08]

| Annotation | What it records | Where details are kept |
|---|---|---|
| `coverage` | The strength of the Lean correspondence: `absent`, `fragment`, `conditional_deduction`, or `complete`. | The paper's claim map. |
| `lean` | Names of the formal declarations, called reviewer terminals, associated with the statement. | The claim map and formal reviewer interface. |
| `uses` | Other manuscript statements on which a statement or proof depends. | Semantic labels in the same manuscript. |
| `proves` | Which statement a proof establishes when the proof is placed elsewhere. | The manuscript's semantic labels. |
| `imports` | External theorems or other cited results the argument uses. | An imported-source registry. |
| `evidence` | A named computational bundle on which a claim or proof rests. | A computational-evidence registry. |

A *semantic label* is a stable name such as `thm:every-cubic`: it is meant to survive changes in the theorem's printed number. Details live in the corresponding map or registry, not inside a long annotation argument. The dependency graph is generated from authored annotations; it does not automatically discover every dependence in the prose. [CT01,CT08]

The four formal-coverage labels are deliberately different:

- **Absent:** no registered formal terminal for the statement.
- **Fragment:** a formal result covers a weaker or surrogate version, not the whole manuscript claim.
- **Conditional deduction:** the formal conclusion matches the intended conclusion under explicit supplied premises; those premises may contain substantial unformalized mathematics.
- **Complete:** the result is formalized from the manuscript's stated hypotheses.

A label is a statement about the recorded formal correspondence; it does not in itself prove the manuscript is correct. In particular, a conditional formal theorem can correctly check the logic of a deduction while taking its hardest geometric inputs as assumptions. [CT01]

### Claim maps, source registries and evidence registries

A `claims.json` row records a statement's label, coverage, formal declarations, objects, hypotheses, conclusion and cautions. It also stores digests: compact hashes identifying a normalized version of the manuscript statement and normalized signatures of the formal terminals. If the statement or a terminal signature changes, the recorded digest must be reviewed and updated. The digest does not say whether the claim is true; it catches certain changes in the artifacts that were previously matched. [CT01,CT03,CT08]

An **imported-source registry** records, for a cited result, the bibliography key, precise theorem or page, how the paper uses it, and conventions such as hypotheses, sign, normalization or category—together with how the manuscript matches each convention. A **computational-evidence registry** records what a bundle is meant to establish, its tracked checksum manifest, and replay commands. These records make the boundary of each input inspectable; the existence of a citation or registry entry alone does not prove it has been applied correctly. [CT01,CT05,CT07]

### Audit tooling and its limits

The paper's source-level correspondence checker reads the manuscript annotations, claim map and registries. The documented gate rejects, among other things, mismatched coverage or terminal lists, unresolved statement or registry identifiers, missing source conventions, a computational bundle without a manifest or replay command, changed statement/terminal digests, and a stale generated dependency graph. The graph represents statements, imported inputs and evidence as nodes, with different edge styles for different recorded relationships. [CT01,CT08,CT12]

The paper's verification README says `make check` runs a **source-only** Lean correspondence check, a deterministic manuscript build and warning checks; it explicitly says that this check **does not build Lean**. It also says source-only checking does not establish that a formal declaration elaborates. Separate formal build and axiom-audit steps have their own boundaries. The source checker cannot decide whether every mathematical proof is valid, whether an imported theorem's matching-conventions text is actually correct, or whether a claimed relationship in the prose is complete. Digests do not cover all prose between theorem environments. A missing graph edge means no edge was recorded, not that no dependency exists. This packet did not rerun the gate. [CT01,CT08]

At the pinned snapshot the verification README reports **79 claim rows: 25 absent, 27 fragmentary, 26 conditional and one complete**. This is a reported inventory of the paper's formal correspondence, not a percentage of the paper proved or a fresh result of this archaeology. [CT08]

## Worked trace: the one-stabilization theorem

Consider the actual statement labelled `thm:every-cubic`:

1. **Manuscript claim.** The introduction states that for every smooth complex cubic threefold `X`, `X × P¹` is irrational. Immediately beside it the source records `coverage{conditional_deduction}` and names two Lean terminals. A casual “Lean verified this theorem” would omit the crucial coverage qualification. [CT02]
2. **Per-claim formal record.** The corresponding row in `lean/verification/claims.json` repeats the label and terminals, then specifies the objects, hypotheses, conclusion and cautions. It says the formal deduction works with an abstract marker, assumed factorization and blowup formulas, vanishing for low-dimensional centers, and other supplied inputs. It explicitly says the formal development does **not** construct the cubic quantum D-module, prove the geometric comparison or center vanishing, or supply weak factorization. Those remain inputs to the formal theorem. The row also contains the statement and terminal digests. [CT03]
3. **Recorded argument and imported input.** The proof appears later, marked `proves{thm:every-cubic}`. It records four manuscript dependencies and imports weak factorization and a quantum-product source. The mathematical sketch is that a recorded invariant is two on `X × P¹` and zero on projective four-space; birational invariance would contradict rationality. The imported-source entry for weak factorization identifies the particular theorem and matches its characteristic-zero/projective hypotheses to the manuscript's setting. [CT04,CT05]
4. **Audit boundary.** The source checker can compare the annotations, registry entries and digests with their declared records. It cannot replace the mathematical check of the unformalized geometric inputs, the validity of the imported theorem's use, or the correspondence between the formal objects and the informal ones. This paper's verification README explains that distinction. [CT01,CT08]

This trace concerns the **headline one-stabilization claim**. It would be misleading to attach an unrelated computation to that claim merely because the same paper has computational evidence elsewhere.

## A separate computational claim in the same paper

The proof of a later Fano-family endpoint proposition carries `evidence{fano-matrices}`. The evidence registry identifies the bundle's role: exact checks on small quantum matrices and related reconstructions, with independent calculations and source comparisons. It names a `SHA256SUMS` manifest and several check commands. The registry also explicitly says that **no geometric theorem is checked by that bundle** and that geometric periods and reconstruction remain imported. Thus the system can connect a specific proof step to a specific finite check while retaining a clear boundary around it. This is a different claim from the headline theorem traced above. [CT06,CT07]

## The companion pattern in `sym5-fano-selmer`

At the same snapshot, `sym5-fano-selmer` used a **claim, proof and novelty ledger**, rather than being presented as having the full formal-annotation implementation. Its table identifies manuscript labels, a short claim, proof status, review and controls, and whether the claim depends on computation. For the Selmer-basis theorem, the ledger marks the proof computer-assisted and points to controls; it also records that the paper had no Lean formalization at that snapshot. The accompanying verification README maps named statements to specific witness files and maps individual proof steps to programs. The supplement makes distinctions between exact checks, rigorous numerical bounds and other executions. [CT09–CT11]

A concrete chain for the Selmer-basis claim is therefore: **manuscript statement → claim/proof/review row → named witness and program map → recorded scripts, outputs and checksums → independently recorded controls where available**. This is different from saying a script alone proves the entire theorem: the proof also uses geometric and arithmetic arguments, cited results and a justification that the finite data represent the intended classes. [CT09,CT10,B13]

## What a reader can and cannot verify from this packet

The examples above reproduce the labels, types of metadata, the headline theorem's stated formal boundary, the Fano bundle's declared scope and the Selmer ledger's trust categories. The packet does not copy the complete claim maps, certificates, scripts, Lean project, papers or session archive. An independent reader with only this packet can understand the audit architecture and see which evidence was cited; a reader needs the pinned sources and appropriate toolchains to inspect the full entries, run the original gates or challenge the mathematics directly.
