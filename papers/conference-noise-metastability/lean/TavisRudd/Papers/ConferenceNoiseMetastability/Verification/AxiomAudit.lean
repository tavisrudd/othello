import TavisRudd.Papers.ConferenceNoiseMetastability.PaperInterface

/-!
# Axiom audit

Prints the Lean axiom dependencies of every public terminal exported by
`TavisRudd.Papers.ConferenceNoiseMetastability.PaperInterface`.
-/

open TavisRudd.Papers.ConferenceNoiseMetastability

#print axioms orderTenConference_diag
#print axioms orderTenConference_symm
#print axioms orderTenConference_sq
#print axioms orderTenConference_mul_binaryEigenstate
#print axioms binaryEigenstate_gram
#print axioms binaryEigenstate_outer
