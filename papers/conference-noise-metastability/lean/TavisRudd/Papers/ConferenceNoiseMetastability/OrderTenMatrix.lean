/-!
# Order-ten signed symmetric conference matrix

Defines the order-ten signed symmetric conference matrix `orderTenConference`
associated with the `3 × 3` grid plus apex, together with its six binary `+3`
eigenstates `binaryEigenstate`, and proves the finite integer matrix identities:
- `orderTenConference_diag` and `orderTenConference_symm`;
- `orderTenConference_sq` (`C^2 = 9 I_10`);
- `orderTenConference_mul_binaryEigenstate` (`C V = 3 V`);
- `binaryEigenstate_gram` (`V^T V = 12 I_6 - 2 J_6`);
- `binaryEigenstate_outer` (`V V^T = 6 I_10 + 2 C`).

Scope and trust boundary: all theorems in this module are proved by Lean kernel
reduction (`decide`) over finite index sets `Fin 10` and `Fin 6`, with no
external certificates, custom axioms, or unverified compiler evaluation. Analytic Laplace, capacity,
Poincaré, and Markov-chain results reside in the accompanying manuscript.
-/

namespace TavisRudd.Papers.ConferenceNoiseMetastability

/-- The `3 × 3` grid coordinates of indices `1, ..., 9` in `Fin 10`. -/
def gridCoord (k : Fin 10) : Option (Fin 3 × Fin 3) :=
  if h : k.val = 0 then
    none
  else
    let m := k.val - 1
    some (⟨m / 3, by omega⟩, ⟨m % 3, by omega⟩)

/-- Entry `(i, j)` of the order-ten signed symmetric conference matrix `C`. -/
def orderTenConference (i j : Fin 10) : Int :=
  if i = j then
    0
  else
    match gridCoord i, gridCoord j with
    | none, _ => 1
    | _, none => 1
    | some (a, b), some (c, d) =>
        if a = c || b = d then 1 else -1

/-- The six binary `+3` eigenstates of `orderTenConference`: three row vectors
    followed by three negated column vectors. -/
def binaryEigenstate (idx : Fin 6) (k : Fin 10) : Int :=
  if h : idx.val < 3 then
    match gridCoord k with
    | none => 1
    | some (a, _) => if a.val = idx.val then -1 else 1
  else
    let j := idx.val - 3
    match gridCoord k with
    | none => -1
    | some (_, b) => if b.val = j then 1 else -1

/-- Sum over all `Fin 10` indices. -/
def sumFin10 (f : Fin 10 → Int) : Int :=
  (List.finRange 10).foldl (fun acc k => acc + f k) 0

/-- Sum over all `Fin 6` indices. -/
def sumFin6 (f : Fin 6 → Int) : Int :=
  (List.finRange 6).foldl (fun acc k => acc + f k) 0

/-- Diagonal entries of `orderTenConference` vanish. -/
theorem orderTenConference_diag :
    ∀ i : Fin 10, orderTenConference i i = 0 := by
  decide

/-- `orderTenConference` is symmetric. -/
theorem orderTenConference_symm :
    ∀ i j : Fin 10, orderTenConference i j = orderTenConference j i := by
  decide

/-- Conference identity `C^2 = 9 I_10`. -/
theorem orderTenConference_sq :
    ∀ i j : Fin 10,
      sumFin10 (fun k => orderTenConference i k * orderTenConference k j) =
        if i = j then 9 else 0 := by
  decide

/-- Each column of `binaryEigenstate` is a `+3` eigenvector of `orderTenConference`. -/
theorem orderTenConference_mul_binaryEigenstate :
    ∀ (idx : Fin 6) (i : Fin 10),
      sumFin10 (fun k => orderTenConference i k * binaryEigenstate idx k) =
        3 * binaryEigenstate idx i := by
  decide

/-- Simplex Gram identity `V^T V = 12 I_6 - 2 J_6`. -/
theorem binaryEigenstate_gram :
    ∀ a b : Fin 6,
      sumFin10 (fun k => binaryEigenstate a k * binaryEigenstate b k) =
        if a = b then 10 else -2 := by
  decide

/-- Outer-product identity `V V^T = 6 I_10 + 2 C`. -/
theorem binaryEigenstate_outer :
    ∀ i j : Fin 10,
      sumFin6 (fun a => binaryEigenstate a i * binaryEigenstate a j) =
        (if i = j then 6 else 0) + 2 * orderTenConference i j := by
  decide

end TavisRudd.Papers.ConferenceNoiseMetastability
