import ColumnConclusion
import ColumnHomology
import ColumnBijection
import ColumnGrading
import ColumnStart
import ColumnEnumerate
import ColumnNoDrop
import ColumnTransportVectors
import ColumnTransportTables
import ColumnCellular

/-!
The same tables which match the named models give a graded
retraction on integer vectors, for every input state and mask.
We also compare the next input vectors, reflected columns and
terminal homology on the full list of occurrences.
-/

namespace ThreeColumnData

theorem full_columns : ColumnMaps.Complete := ColumnMaps.complete evidence
theorem full_grading : ColumnMaps.Graded := ColumnMaps.graded evidence

theorem terminal_homology : ColumnBlank.StateHomology := ColumnBlank.state_homology evidence

theorem input_complex {s : ThreeRanks.St} {v : ColumnActions.Vec}
    (hv : ColumnBlank.Whole s v) : ColumnBlank.d s (ColumnBlank.d s v) = 0 :=
  ColumnBlank.d_squared evidence hv

theorem full_windows : ColumnWindow.Windows := ColumnWindow.windows evidence
theorem start_filling : ColumnStart.Start := ColumnStart.start evidence

theorem next_inputs : ColumnHandoff.Isomorphism :=
  ColumnHandoff.isomorphism evidence

theorem move_column (a : ColumnBranches.Block) (r : Int) :
    ColumnTransport.Vectors.Compatible a r :=
  ColumnTransport.Vectors.compatible evidence a r

theorem state_sum : ColumnSum.EveryLength := ColumnSum.full_sum evidence

open ColumnSpace (Retr block blocks)
open ColumnSpace.Cellular (translate front)

theorem cellular_column (a : ColumnBranches.Block) :
    Retr (translate (-1) (blocks (ColumnHandoff.step a)))
      (front (translate (-1) (block a))) :=
  ColumnSpace.Cellular.cells evidence all_models a

#print axioms cellular_column
#print axioms next_inputs
#print axioms move_column
#print axioms state_sum
#print axioms full_windows
#print axioms start_filling
#print axioms terminal_homology
#print axioms input_complex
#print axioms full_columns
#print axioms full_grading

end ThreeColumnData
