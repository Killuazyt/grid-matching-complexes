import ColumnCounts
import ColumnRestriction
import logs.SingleJ7
import logs.SingleJ3
import logs.SingleD
import logs.SingleE
import logs.SingleG
import logs.SingleC0
import logs.A0
import logs.A1
import logs.A2
import logs.B0
import logs.B1
import logs.B2
import logs.C0
import logs.C1
import logs.C2
import sites.SingleJ7
import sites.SingleJ3
import sites.SingleD
import sites.SingleE
import sites.SingleG
import sites.SingleC0
import sites.A0
import sites.A1
import sites.A2
import sites.B0
import sites.B1
import sites.B2
import sites.C0
import sites.C1
import sites.C2

/-!
The generated modules consist of Lean theorems only. The public
runner creates them in a fresh directory, using lean_proof.py for
the matrix equations and lean_models.py for the named generators.
-/

namespace ThreeColumnData

theorem evidence : Evidence :=
  ⟨SingleJ7.certified, SingleJ3.certified, SingleD.certified, SingleE.certified,
   SingleG.certified, SingleC0.certified, A0.certified, A1.certified, A2.certified,
   B0.certified, B1.certified, B2.certified, C0.certified, C1.certified, C2.certified⟩

theorem inspected : ColumnModels.Inspected :=
  ⟨SingleJ7.examined, SingleJ3.examined, SingleD.examined, SingleE.examined,
   SingleG.examined, SingleC0.examined, A0.examined, A1.examined, A2.examined,
   B0.examined, B1.examined, B2.examined, C0.examined, C1.examined, C2.examined⟩

theorem all_equations : AllEquations := at_states evidence

theorem all_models : ColumnModels.AllModels := ColumnModels.model_correct inspected

theorem all_sublevels : AllSublevels := all_levels evidence

#print axioms all_equations
#print axioms all_models
#print axioms all_sublevels

end ThreeColumnData
