import ColumnList

/-!
A physical slot (part, position) and an index in the ordered list of
occurrences denote the same copy. Index the slots before forgetting
their positions, since equal block descriptions can occur many times.
-/
namespace ColumnEnumerate
open ColumnHandoff ColumnList
open ColumnActions (Vec preserve_zero)
open ColumnMaps (Additive)
open ThreeRanks (St)

def listOf (s : St) (w : Tuple) : Chain := ⟨fun i =>
  match (copies s)[i]? with
  | none => 0
  | some e => w.atPart e.1 e.2⟩

def tupleOf (s : St) (v : Chain) : Tuple := ⟨fun a p =>
  if Copy s a p then v.val ((copies s).idxOf (a,p)) else 0⟩

theorem index_at {s : St} {i : Nat} {a : Part} {p : Nat}
    (h : (copies s)[i]? = some (a,p)) :
    Copy s a p ∧ (copies s).idxOf (a,p) = i := by
  refine ⟨(contains s a p).mp (List.mem_of_getElem? h), ?_⟩
  obtain ⟨b,e⟩ := List.getElem?_eq_some_iff.mp h
  rw [←e]
  exact (distinct s).idxOf_getElem i b

theorem at_index {s : St} {a : Part} {p : Nat} (h : Copy s a p) :
    (copies s)[(copies s).idxOf (a,p)]? = some (a,p) := by
  have b := List.idxOf_lt_length_of_mem ((contains s a p).mpr h)
  rw [List.getElem?_eq_getElem b,List.getElem_idxOf b]

theorem block_at {s : St} {i : Nat} {a : Part} {p : Nat}
    (h : (copies s)[i]? = some (a,p)) :
    (listing s)[i]? = some (dest s a) := by
  simp only [listing,List.getElem?_map,h,Option.map_some]

theorem absent {s : St} {i : Nat} (h : (copies s)[i]? = none) :
    (listing s)[i]? = none := by
  simp only [listing,List.getElem?_map,h,Option.map_none]

theorem list_at {s : St} {i : Nat} {a : Part} {p : Nat}
    (h : (copies s)[i]? = some (a,p)) (w : Tuple) :
    (listOf s w).val i = w.atPart a p := by simp only [listOf,h]

theorem tuple_at {s : St} {i : Nat} {a : Part} {p : Nat}
    (h : (copies s)[i]? = some (a,p)) (v : Chain) :
    (tupleOf s v).atPart a p = v.val i := by
  obtain ⟨hp,e⟩ := index_at h
  simp only [tupleOf,hp,ite_true,e]

theorem list_add (s : St) : Additive (listOf s) := by
  intro u v
  apply ColumnList.ext
  intro i
  cases h : (copies s)[i]? <;> simp only [val_add,listOf,h] <;> rfl

theorem tuple_add (s : St) : Additive (tupleOf s) := by
  intro u v
  apply tup
  intro a p
  change _ = (tupleOf s u).atPart a p + (tupleOf s v).atPart a p
  by_cases e : Copy s a p <;> simp only [tupleOf,e,↓reduceIte,val_add] <;> rfl

theorem list_zero (s : St) : listOf s 0 = 0 := by
  apply ColumnList.ext
  intro i
  cases h : (copies s)[i]? <;> simp only [listOf,h,val_zero] <;> rfl

theorem tuple_zero (s : St) : tupleOf s 0 = 0 := by
  apply tup
  intro a p
  simp only [tupleOf,val_zero,ite_self]
  rfl

theorem list_level {s : St} {U : Nat} {w : Tuple} (h : AtLevel s U w) :
    Level (listing s) U (listOf s w) := by
  intro i j x e
  cases z : (copies s)[i]? with
  | none => simp [listOf,z] at e
  | some r =>
    obtain ⟨a,p⟩ := r
    rw [list_at z] at e
    obtain ⟨⟨_,hx⟩,m⟩ := h a p j x e
    exact ⟨_,block_at z,hx,m⟩

theorem tuple_level {s : St} {U : Nat} {v : Chain} (h : Level (listing s) U v) :
    AtLevel s U (tupleOf s v) := by
  intro a p j x e
  by_cases hp : Copy s a p
  · have z := at_index hp
    rw [tuple_at z] at e
    obtain ⟨b,hb,hx,m⟩ := h _ j x e
    rw [block_at z] at hb
    cases hb
    exact ⟨⟨hp,hx⟩,m⟩
  · simp [tupleOf,hp] at e

theorem list_pure {s : St} {q : Int} {w : Tuple} (h : AtDegree s q w) :
    Pure (listing s) q (listOf s w) := by
  intro i b hb
  cases z : (copies s)[i]? with
  | none => rw [absent z] at hb; contradiction
  | some r =>
    obtain ⟨a,p⟩ := r
    rw [block_at z] at hb
    cases hb
    rw [list_at z]
    exact h a p

theorem tuple_pure {s : St} {q : Int} {v : Chain} (h : Pure (listing s) q v) :
    AtDegree s q (tupleOf s v) := by
  intro a p
  by_cases hp : Copy s a p
  · have z := at_index hp
    rw [tuple_at z]
    exact h _ _ (block_at z)
  · simp [tupleOf,hp,ColumnMaps.Pure]

theorem list_d (s : St) (w : Tuple) :
    listOf s (diff s w) = d (listing s) (listOf s w) := by
  apply ColumnList.ext
  intro i
  cases z : (copies s)[i]? with
  | none => simp only [listOf,z,d,absent z]
  | some r =>
    obtain ⟨a,p⟩ := r
    simp only [listOf,z,d,block_at z,diff,Target]

theorem tuple_d (s : St) (v : Chain) :
    tupleOf s (d (listing s) v) = diff s (tupleOf s v) := by
  apply tup
  intro a p
  by_cases hp : Copy s a p
  · have z := at_index hp
    simp only [diff,tuple_at z,d,block_at z,Target]
  · simp [tupleOf,hp,diff,preserve_zero]

theorem list_tuple {s : St} {U : Nat} {v : Chain} (h : Level (listing s) U v) :
    listOf s (tupleOf s v) = v := by
  apply ColumnList.ext
  intro i
  cases z : (copies s)[i]? with
  | none =>
    apply ColumnActions.ext
    intro j x
    simp only [listOf,z,ColumnActions.val_zero]
    symm
    apply Classical.byContradiction
    intro ne
    obtain ⟨a,ha,_⟩ := h i j x ne
    rw [absent z] at ha
    contradiction
  | some r =>
    obtain ⟨a,p⟩ := r
    rw [list_at z,tuple_at z]

theorem tuple_list {s : St} {U : Nat} {w : Tuple} (h : AtLevel s U w) :
    tupleOf s (listOf s w) = w := by
  apply tup
  intro a p
  by_cases hp : Copy s a p
  · have z := at_index hp
    rw [tuple_at z,list_at z]
  · simp [tupleOf,hp,only_active h hp]

#print axioms list_tuple
#print axioms tuple_list
#print axioms list_d
#print axioms tuple_d
end ColumnEnumerate
