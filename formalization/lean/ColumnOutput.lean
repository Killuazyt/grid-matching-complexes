import ColumnLocal

/-! The reduced table output and the list of next occurrences in the
same ambient degree and mask. All maps are independent of these bounds. -/

namespace ColumnSpace.Step
open ColumnBranches (Block extend)
open ColumnActions (Vec)
open ColumnModels (family)
open ColumnMaps (Additive)
open ColumnTransport (rows)
open ColumnHandoff (step listing fuse splitVec)
open ColumnEnumerate (tupleOf listOf)
open ThreeColumnData (Evidence)

def SmallAt (a : Block) (U : Nat) (q : Int) := Small a.st (rows a.flip U) (q-a.shift)

def collect (a : Block) (v : V Occ) : Vec := fuse a.st (tupleOf a.st (chain v))

def disperse (a : Block) (x : Vec) : V Occ := flatten (listOf a.st (splitVec a.st x))

theorem collect_add (a : Block) : Additive (collect a) := by
  intro x y
  change fuse a.st (tupleOf a.st (chain x + chain y)) = _
  rw [ColumnEnumerate.tuple_add _ _ _,ColumnHandoff.fuse_add _ _ _]
  rfl

theorem disperse_add (a : Block) : Additive (disperse a) := by
  intro x y
  rw [disperse,ColumnHandoff.split_add _ _ _,ColumnEnumerate.list_add _ _ _]
  rfl

theorem rows_bound (b : Bool) {U : Nat} (h : U < 8) : rows b U < 8 :=
  (ColumnTransport.reflect b ⟨U,h⟩).isLt

theorem unshift (ev : Evidence) (a : Block) {U : Nat} (hu : U < 8)
    (q : Int) (v : V Occ) :
    (blocks (step a)).ok U q v ↔
      (blocks (listing a.st)).ok (rows a.flip U) (q-a.shift) v := by
  rw [all_entries,all_entries]
  apply forall_congr'
  intro i
  rw [entry,entry,step,List.getElem?_map]
  cases (listing a.st)[i]? with
  | none => rfl
  | some c =>
    simp only [Option.map_some]
    rw [reflect_ok ev hu,reflect_ok ev (rows_bound a.flip hu)]
    have e : rows c.flip (rows a.flip U) = rows (xor a.flip c.flip) U := by
      rw [Bool.xor_comm]
      exact ColumnTransport.rows_comp c.flip a.flip ⟨U,hu⟩
    dsimp only [extend]
    rw [e,Int.natCast_add,show q-(a.shift+c.shift : Int) = q-a.shift-c.shift by omega]

theorem step_d (a : Block) (q : Int) (v : V Occ) :
    chain ((blocks (step a)).d q v) = ColumnList.d (listing a.st) (chain v) := by
  change chain (flatten (ColumnList.d (step a) (chain v))) = _
  rw [chain_flatten]
  apply ColumnList.ext
  intro i
  simp only [ColumnList.d,step,List.getElem?_map]
  cases (listing a.st)[i]? <;> rfl

variable {a : Block} {U : Nat} {q : Int} {x : Vec} {v : V Occ}

theorem collect_ok (ev : Evidence) (hu : U < 8)
    (h : (blocks (step a)).ok U q v) : SmallAt a U q (collect a v) := by
  obtain ⟨l,p⟩ := (unshift ev a hu q v).mp h
  have t := ColumnEnumerate.tuple_level l
  exact ⟨ColumnHandoff.fuse_level t,
    ColumnHandoff.fuse_degree t (ColumnEnumerate.tuple_pure p)⟩

theorem disperse_ok (ev : Evidence) (hu : U < 8) (h : SmallAt a U q x) :
    (blocks (step a)).ok U q (disperse a x) := by
  apply (unshift ev a hu q _).mpr
  have t := ColumnHandoff.split_level h.1
  exact ⟨ColumnEnumerate.list_level t,
    ColumnEnumerate.list_pure (ColumnHandoff.split_degree h.1 h.2)⟩

theorem collect_disperse (h : SmallAt a U q x) : collect a (disperse a x) = x := by
  rw [collect,disperse,chain_flatten,ColumnEnumerate.tuple_list (ColumnHandoff.split_level h.1),
    ColumnHandoff.fuse_split h.1]

theorem disperse_collect (ev : Evidence) (hu : U < 8) (h : (blocks (step a)).ok U q v) :
    disperse a (collect a v) = v := by
  have l := ((unshift ev a hu q v).mp h).1
  rw [disperse,collect,ColumnHandoff.split_fuse (ColumnEnumerate.tuple_level l),
    ColumnEnumerate.list_tuple l,flatten_chain]

theorem collect_chain (ev : Evidence) (hu : U < 8) (h : (blocks (step a)).ok U q v) :
    collect a ((blocks (step a)).d q v) = smallD a.st (collect a v) := by
  have l := ((unshift ev a hu q v).mp h).1
  rw [collect,step_d,ColumnEnumerate.tuple_d,
    ColumnHandoff.fuse_chain ev (ColumnEnumerate.tuple_level l)]
  rfl

theorem disperse_chain (ev : Evidence) (h : SmallAt a U q x) :
    (blocks (step a)).d q (disperse a x) = disperse a (smallD a.st x) := by
  rw [← flatten_chain ((blocks _).d _ _),step_d,disperse,chain_flatten,
    ← ColumnEnumerate.list_d,← ColumnHandoff.split_chain ev h.1]
  rfl

#print axioms unshift
#print axioms collect_chain
#print axioms disperse_chain
end ColumnSpace.Step
