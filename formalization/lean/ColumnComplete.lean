import ColumnConclusion
import ColumnHomology
import ColumnBijection
import ColumnGrading
import ColumnStart

/-!
The same tables which match the named models give a graded
retraction on integer vectors, for every input state and mask.
For reflected states use the reflection argument of the paper.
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

#print axioms full_windows
#print axioms start_filling
#print axioms terminal_homology
#print axioms input_complex
#print axioms full_columns
#print axioms full_grading

end ThreeColumnData
