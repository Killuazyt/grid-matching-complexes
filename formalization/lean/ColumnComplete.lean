import ColumnConclusion
import ColumnBijection
import ColumnGrading

/-!
The same tables which match the named models give a graded
retraction on integer vectors, for every input state and mask.
For reflected states use the reflection argument of the paper.
-/

namespace ThreeColumnData

theorem full_columns : ColumnMaps.Complete := ColumnMaps.complete evidence
theorem full_grading : ColumnMaps.Graded := ColumnMaps.graded evidence

#print axioms full_columns
#print axioms full_grading

end ThreeColumnData
