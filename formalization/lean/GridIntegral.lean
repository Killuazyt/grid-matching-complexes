import ColumnNext
import ColumnRanks
import ColumnFaces
import ColumnConclusion

/-!
Unconditional assembly. No argument to the following declarations
is a hypothesis on the transition tables or the initial cases.
-/
namespace ThreeColumnData
open ColumnSpace

theorem all_steps : Steps := ColumnSpace.next evidence all_models

theorem grid_retraction (n : Nat) :
    Retr (blocks (ColumnHandoff.iter n)) (grid n) :=
  iteration evidence all_steps n

theorem actual_grid_basis : GridBasis := all_bases evidence all_steps

theorem actual_grid_homology : GridFree := lengths evidence all_steps

theorem grid_formula : IntegralFormula := formula actual_grid_basis

theorem grid_at_ten : Ten := exact_ten actual_grid_basis

theorem grid_threshold (n : Nat) : (∀ q, NontrivialAt n q ↔ q = n) ↔ n < 10 :=
  single_range actual_grid_basis n

theorem no_extra_identifications {n : Nat} {q : Int} (x y : Cycles (grid n) q) :
    cls x = cls y ↔ Differs x y := cls_iff actual_grid_basis x y

theorem grid_diagonal (k : Nat) :
    ColumnSum.FreeOn (representatives (10*k) (11*(k : Int))) (2^k) :=
  highest actual_grid_basis k

#print axioms all_steps
#print axioms grid_retraction
#print axioms actual_grid_homology
#print axioms grid_formula
#print axioms grid_threshold
#print axioms grid_at_ten
#print axioms grid_diagonal
#print axioms no_extra_identifications
end ThreeColumnData
