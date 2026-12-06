# Referee report: infinite-dimensional symmetric-fifth Griffiths group

This is the gpt-6-astra cold read of proof.md as of a5c2a9eeb.

1. **Summary and contribution.** The draft constructs infinitely many independent classes in the symmetric-fifth summand of \(\operatorname{Griff}^3(E^5)\), for \(E=176c2\), over both \(\overline{\mathbf Q}\) and \(\mathbf C\). The cycles have fields of definition of degree at most \(2\cdot3^N\), with solvable Galois closure.

   The substantive new argument is Proposition prop:moving. At each selected tower level, the same cycle has a nonzero integral Abel–Jacobi localization at one prime and zero localization at a sibling prime. A Galois element fixing the earlier fields exchanges these primes and therefore moves the new Griffiths class. This avoids proving independence of quadratic twist characters.

2. **Significance and scope.** Relative to the cited papers, this is a substantial extension from finitely many classes to an infinite-dimensional Griffiths group on a fixed, explicitly specified abelian variety. The arithmetic construction is quite economical: the new finite computation is small, and the nonvanishing is inherited from the existing certificate at 23.

   The comparison with [SS, §13] is accurate. Its proof uses Nori’s character-eigenspace statement and a quadratic norm argument; the present moving-primes argument supplies a different independence mechanism. I have not conducted a broader literature or priority investigation.

3. **Correctness assessment.** I find the principal theorem convincing, conditional on the explicitly imported geometric and computational results of [B]. I found no obstruction to the construction or the independence argument. Several statements require local corrections, listed below, but none requires a new mathematical ingredient.

   In particular, the following potentially delicate steps work:

   - Good reduction gives \(H^1(L,V_R)=0\), while integral local cohomology identifies with \((V_R/T_R)^{G_L}\). Consequently restriction is injective even after extensions whose degrees are divisible by seven.
   - The principal congruence subgroup at level \(3^N\) acts transitively on the three nonbacktracking extensions. Irreducibility survives the multiquadratic extension containing the earlier cycle fields.
   - The sibling localization vanishes before transport. Its restriction remains zero even if the larger local field subsequently acquires nonzero cohomology.
   - The nonzero integral global difference becomes nonzero rationally by global torsion-freeness. The proof correctly avoids claiming that its nonzero local class survives rationalization.
   - The final passage from a moving class to independence, including the span of all earlier conjugates, is valid. The specialization argument over \(\mathbf C\) also works.

4. **Required corrections and exact repairs.**

   **(a) Correct the Tate twists in lem:aj-alg (§6).** The displayed map
   \[
   H^1(\overline C_i,\mathbf Q_7)(-2)
   \longrightarrow \operatorname{Sym}^5V_7(E)(-2)
   \]
   has mismatched twists. The correspondence map used in [B] is
   \[
   H^1(\overline C_i,\mathbf Q_7)(-2)
   \longrightarrow
   \Pi H^5(\overline E^5,\mathbf Q_7)
   =\operatorname{Sym}^5V_7(E)(-5).
   \]
   This is the map whose Betti realization has source types \((3,2),(2,3)\) and target \(\operatorname{Sym}^5H^1(E)\). Its vanishing follows by the stated Hodge argument. Twisting both sides by \((3)\) gives
   \[
   H^1(\overline C_i,\mathbf Q_7)(1)\longrightarrow V,
   \]
   which is the map acting on the Kummer classes. Making these two steps explicit repairs the lemma.

   **(b) Correct the domain of the model-defined moduli map (§3).** The models \(R_t,E_t\) are not elliptic curves everywhere on the \(t\)-line minus \(\{0,\infty\}\). As [B, §2] states, their discriminants vanish also at \(t=5,-27\).

   Define the model-based map first where \(t(t+27)(t-5)\ne0\), then extend the induced rational map between the smooth projective modular curves. Its degree-one argument identifies the resulting coordinate on \(X_0(3)\). Formulate the global neighbor correspondence through this coarse moduli identification, using the displayed Weierstrass models only where nonsingular. The selected tower parameters are safe: their residues \(9,1,13\) modulo 23 avoid \(0,5,-27\).

   **(c) Repair one group-theoretic sentence in lem:torsion-free (§2).** If \(H\cap\mathrm{SL}_2(\mathbf F_7)\subset\{\pm1\}\), it is not necessary, and is generally incorrect, to say that \(\mathrm{GL}_2(\mathbf F_7)/H\) maps onto \(\mathrm{PSL}_2(\mathbf F_7)\). Instead it contains the nonsolvable subgroup
   \[
   \mathrm{SL}_2(\mathbf F_7)/(H\cap\mathrm{SL}_2(\mathbf F_7)),
   \]
   which itself has \(\mathrm{PSL}_2(\mathbf F_7)\) as a quotient. This contradicts solvability and establishes the desired conclusion.

   **(d) Restrict or remove the “Generality” assertion (§8).** Its four listed inputs do not suffice for the proof as written. The global torsion-freeness input, obtained here from the full mod-seven image, is missing. Moreover, the argument preserving transitivity after adjoining earlier quadratic transport fields uses the tower prime being odd; the stated allowance \(\ell\ne7\) includes \(\ell=2\), where that coprimality argument fails. Suitable compatible family models, specialization, and transport properties are also required.

   The simplest repair is to describe these as ingredients suggesting extensions, rather than state that the conclusion follows from the four inputs alone. Alternatively, give a precise conditional proposition with the missing hypotheses.

   **(e) Align the base case with the advertised trust boundary (§7).** The proof cites the full [B, prop:griffiths] to establish \(B\ne0\), although that proposition proves a stronger assertion using additional detector information. To keep the promised dependence on the single certificate at 23 explicit, derive this base case directly: lem:local-23 gives a nonzero integral global class of \(B\); lem:torsion-free over \(\mathbf Q\) makes it nonzero rationally; corrected lem:aj-alg excludes algebraic triviality. No additional certificate is needed.

5. **Exposition and organization.** The architecture is effective. The opening idea, dependency table, and separation of the prime construction, local classes, and Griffiths-group argument make a technically involved proof readable. Proposition prop:moving deserves to remain the central named result.

   Minor improvements:

   - Cite [B, §2, “Two elliptic curves”] for \(E_t\) and \(\phi_t\); [F, §2] primarily uses the parameter \(u\), making the present notation unnecessarily difficult to reconstruct.
   - Explain in one sentence why \(\mathbf Q(E'[3^n])/\mathbf Q\) is solvable: reduction modulo three has solvable image in \(\mathrm{GL}_2(\mathbf F_3)\), and the congruence kernel is a 3-group.
   - Once the mod-seven image contains \(\mathrm{SL}_2(\mathbf F_7)\), invariants in the odd symmetric power vanish already because \(-I\) acts as \(-1\). This optional simplification avoids invoking irreducibility.
   - Describe the group-law computation as a secondary consistency check; the exhaustive character sum supplies the unconditional point count.

6. **Sources and computations actually checked.** I read the complete submitted proof and checked:

   - [B]: the root and quotient models and discriminants; model identifications; projector and Fano-cycle definitions; the definition of \(B\); graph-functional Steps 1 and 7; the smoothness statement; the detector value for \(B\) at 23; the mod-seven image proof; and the proof of geometric independence.
   - [F]: §2’s cycle construction, open conditions, relative cycles, and Fricke description; the local-cohomology argument; and the specialization argument in lem:persistence.
   - [SS]: §13’s tower construction, Lemmas 13.3–13.5, and the independence proof.
   - [C]: both Python programs. I reran `tower23.py` in a temporary directory and obtained an exact byte-for-byte match with the supplied `tower23.json`. I also ran `independent_replay.py`; it reproduced the chain \(9\to1\to13\to9\) and both sibling counts \(493\).

   I did not independently rebuild [B]’s original geometric certificates or reprove its entire graph-functional theorem. Those remain imported inputs, as the draft allows.

7. **Editorial recommendation.** **Accept after minor mathematical revisions**, conditional on acceptance of the stated inputs from [B]. The principal contribution and its proof survive the corrections above. The Tate-twist formula and moduli domain should be fixed before circulation, and the unsupported generality assertion should be narrowed. A further substantive proof campaign is not needed for the specific theorem stated at the beginning.
