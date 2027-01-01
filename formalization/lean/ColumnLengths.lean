import ColumnClasses

/-!
Pass from the homology of one unshifted state to the ordinary
integral homology of all iterated raw columns.
-/
namespace ColumnSpace
open ColumnSum (Diagram Basis FreeOn)
open ColumnBranches (Block value weight)
open ColumnHandoff (iter)
open ThreeColumnData (Evidence)

def unshift (ev : Evidence) {a : Block} {q : Int} (x : Cycles (block a) q) :
    ColumnBlank.Cycles a.st (q-a.shift) :=
  ⟨vec x.val,((whole_ok ev).mp x.property.1).1, x.property.1.2,
    congrArg vec x.property.2⟩

theorem unshift_onto (ev : Evidence) (a : Block) (q : Int) :
    Function.Surjective (unshift ev (a:=a) (q:=q)) := by
  intro x
  refine ⟨⟨coords x.val, (whole_ok ev).mpr ⟨x.property.1,x.property.2.1⟩,?_⟩,?_⟩
  · exact congrArg coords x.property.2.2
  · exact Subtype.ext rfl

theorem unshift_rel (ev : Evidence) {a : Block} {q : Int}
    (x y : Cycles (block a) q) :
    Differs x y ↔ ColumnBlank.Differs (unshift ev x) (unshift ev y) := by
  have eq : q+1-a.shift = q-a.shift+1 := by omega
  constructor
  · rintro ⟨z,h,e⟩
    obtain ⟨l,p⟩ := (whole_ok ev).mp h
    rw [eq] at p
    exact ⟨vec z,l,p,congrArg vec e⟩
  · rintro ⟨w,l,p,e⟩
    rw [← eq] at p
    exact ⟨coords w,(whole_ok ev).mpr ⟨l,p⟩,congrArg coords e⟩

theorem shifted_basis (ev : Evidence) (a : Block) (q : Int) :
    Basis (diagram (block a) (block_good ev a) q) (value .ranks 0 q a) :=
  transport_basis (ColumnSum.state_basis ev a q) (unshift ev)
    (unshift_onto ev a q) (unshift_rel ev) (fun _ _ => Subtype.ext rfl)

theorem empty_basis (ev : Evidence) (q : Int) :
    Basis (diagram (blocks []) (blocks_good ev []) q) 0 := by
  refine transport_basis ColumnSum.zero_basis (fun _ => ()) ?_ ?_ (fun _ _ => rfl)
  · intro _
    exact ⟨zeroCycle _ (blocks_good ev []) q,rfl⟩
  · intro v w
    change Differs v w ↔ True
    refine ⟨fun _ => trivial,fun _ => ⟨0,(blocks_good ev []).ok_zero _ _,?_⟩⟩
    rw [empty v.property.1,empty w.property.1,add_zero ((blocks_good ev []).d_add _)]
    rfl

theorem list_basis (ev : Evidence) (l : List Block) (q : Int) :
    Basis (diagram (blocks l) (blocks_good ev l) q) (weight (value .ranks 0 q) l) := by
  induction l with
  | nil => exact empty_basis ev q
  | cons a l ih =>
    exact (consParts a l).pair_basis (blocks_good ev _) (shifted_basis ev a q) ih

def GridFree : Prop :=
  ∀ (n : Nat) (q : Int), FreeOn (diagram (grid n) (grid_good n) q)
    (ThreeRanks.count .ranks n (q-n) .J)

theorem lengths (ev : Evidence) (hs : Steps) : GridFree := by
  intro n q
  have h := (iteration ev hs n).basis (grid_good n) (list_basis ev (iter n) q)
  rw [ColumnHandoff.coefficient,ThreeRanks.normalized] at h
  simpa only [ThreeRanks.deg,Int.sub_zero] using ColumnSum.quotient h

#print axioms list_basis
#print axioms lengths
end ColumnSpace
