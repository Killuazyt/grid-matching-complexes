import ColumnCellular
import ColumnTransportTables
import ColumnConclusion

namespace ColumnSpace.Cellular
open ColumnActions (Vec A)
open ColumnBranches (Block)
open ColumnMaps (degree Additive)
open ColumnModels (AllModels)
open ColumnTransport (Mask size sign coneSign multiplier)
open ColumnTransport.Vectors (Column incidence differential)
open ConeCodes (Lane part)
open ThreeColumnData (Evidence)
open Step (Appended asVector asColumn)

/-- Read a coefficient of the actual small-to-column section after the
orientation change. The total translation is a.shift + r. In particular
the deletion transport uses a.shift - 1 in cellular degree. -/
theorem section_entry (a : Block) (r : Int) (x : V Occ) (h : Mask) (v : Lane)
    (i c : Nat) :
    let z := ColumnEncoding.dec a.st (Step.includeSmall a.st (Step.collect a x))
    cross a (Step.forward a x)
      (ColumnTransport.reflect a.flip h,ColumnTransport.side a.flip v,i,c) =
    sign ((degree c + a.shift + r) * size h) *
      (multiplier (a.shift + r) a.flip h * (part (z h) v).val i c) := by
  have m := ColumnTransport.multiplier_comp r a.shift false a.flip h
  rw [Bool.false_xor,Int.add_comm r] at m
  dsimp only [cross,Step.forward,Step.outward,Step.place,asVector]
  rw [ColumnTransport.Vectors.moved,← m,← product a _ c r]
  simp only [ColumnTransport.Vectors.scaleV,ColumnTransport.rows_size,multiplier,
    Int.mul_assoc]
  rw [Int.mul_left_comm]

end ColumnSpace.Cellular

open ThreeColumnData (evidence all_models)
open ColumnSpace

theorem checked (a : ColumnBranches.Block) :
    Retr (blocks (ColumnHandoff.step a)) (T (block a)) :=
  ColumnSpace.next evidence all_models a

theorem checked_cellular (a : ColumnBranches.Block) (r : Int) :
    Good (Cellular.translate r (blocks (ColumnHandoff.step a))) ∧
    Good (Cellular.front (Cellular.translate r (block a))) ∧
    Retr (Cellular.translate r (blocks (ColumnHandoff.step a)))
      (Cellular.front (Cellular.translate r (block a))) :=
  Cellular.next evidence all_models a r

#print axioms checked
#print axioms checked_cellular
#print axioms ColumnSpace.Cellular.cells
#print axioms ColumnSpace.Cellular.product
#print axioms ColumnSpace.Cellular.section_entry
#print axioms ColumnSpace.Cellular.front_column
#print axioms ColumnTransport.Tables.commuting
#print axioms ColumnTransport.Tables.cone_commuting
#print axioms ColumnTransport.deletion
#print axioms ColumnTransport.chain
#print axioms ColumnTransport.sublevel
#print axioms ColumnTransport.orient_move
#print axioms ColumnTransport.to_cellular
#print axioms ColumnTransport.Vectors.block
#print axioms ColumnEncoding.dec_chain
#print axioms ColumnEncoding.enc_chain
#print axioms ColumnSpace.Step.outward_chain
#print axioms ColumnSpace.Step.laws
#print axioms ColumnSpace.next
