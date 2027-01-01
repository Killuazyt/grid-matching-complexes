import ColumnDistribute

/-! The two binary decompositions used to distribute over all occurrences. -/
namespace ColumnSpace
open ColumnBranches (Block)

def tail (v : V Occ) : V Occ := fun (i,x) => v (i+1,x)
def cons (a : V Cell) (v : V Occ) : V Occ := fun (i,x) =>
  match i with
  | 0 => a x
  | j+1 => v (j,x)

def consParts (a : Block) (l : List Block) :
    Parts (blocks (a::l)) (block a) (blocks l) where
  fst v := atOcc v 0
  snd := tail
  put := cons
  add_fst := by intro v w; rfl
  add_snd := by intro v w; rfl
  add_put := by intro u v w y; funext ⟨i,x⟩; cases i <;> rfl
  unique := by intro v; funext ⟨i,x⟩; cases i <;> rfl
  get := by
    intro U q v h
    exact ⟨all_entries.mp h 0,all_entries.mpr (fun i => all_entries.mp h (i+1))⟩
  make := by
    intro U q y z hy hz
    refine ⟨all_entries.mpr ?_,rfl,rfl⟩
    intro i
    cases i with
    | zero => exact hy
    | succ i => exact all_entries.mp hz i
  df := by intro q v; rw [at_d]; rfl
  ds := by
    intro q v
    apply occ_ext
    intro i
    change atOcc ((blocks (a::l)).d q v) (i+1) = _
    rw [at_d,at_d]
    rfl

def frontPart (n : Nat) (v : V Occ) : V Occ := fun (i,x) => if i < n then v (i,x) else 0
def suffix (n : Nat) (v : V Occ) : V Occ := fun (i,x) => v (n+i,x)
def stitch (n : Nat) (v w : V Occ) : V Occ := fun (i,x) =>
  if i < n then v (i,x) else w (i-n,x)

theorem frontPart_at (n : Nat) (v : V Occ) (i : Nat) :
    atOcc (frontPart n v) i = if i < n then atOcc v i else 0 := by
  funext x; by_cases e : i < n <;> simp [frontPart,atOcc,e]

theorem stitch_at (n : Nat) (v w : V Occ) (i : Nat) :
    atOcc (stitch n v w) i = if i < n then atOcc v i else atOcc w (i-n) := by
  funext x; by_cases e : i < n <;> simp [stitch,atOcc,e]

theorem suffix_at (n : Nat) (v : V Occ) (i : Nat) :
    atOcc (suffix n v) i = atOcc v (n+i) := rfl

theorem shifted_get (l r : List Block) (i : Nat) :
    (l++r)[l.length+i]? = r[i]? := by
  rw [List.getElem?_append_right (by omega),Nat.add_sub_cancel_left]

def appendParts (l r : List Block) : Parts (blocks (l++r)) (blocks l) (blocks r) where
  fst := frontPart l.length
  snd := suffix l.length
  put := stitch l.length
  add_fst := by
    intro v w
    funext ⟨i,x⟩
    by_cases e : i < l.length <;> simp [frontPart,e]
  add_snd := by intro v w; rfl
  add_put := by
    intro u v w t
    funext ⟨i,x⟩
    by_cases e : i < l.length <;> simp [stitch,e]
  unique := by
    intro v
    funext ⟨i,x⟩
    by_cases e : i < l.length
    · simp [stitch,frontPart,e]
    · simp [stitch,suffix,e,Nat.add_sub_of_le (Nat.le_of_not_lt e)]
  get := by
    intro U q v h
    constructor
    · apply all_entries.mpr
      intro i
      rw [frontPart_at,entry]
      by_cases e : i < l.length
      · have t := all_entries.mp h i
        rw [entry,List.getElem?_append_left e] at t
        rw [ite_eq_left e]
        exact t
      · rw [ite_eq_right e,List.getElem?_eq_none (Nat.le_of_not_lt e)]
    · apply all_entries.mpr
      intro i
      have t := all_entries.mp h (l.length+i)
      rw [entry,shifted_get] at t
      exact t
  make := by
    intro U q y z hy hz
    refine ⟨all_entries.mpr ?_,?_,?_⟩
    · intro i
      rw [stitch_at,entry,List.getElem?_append]
      by_cases e : i < l.length
      · rw [ite_eq_left e,ite_eq_left e]
        exact all_entries.mp hy i
      · rw [ite_eq_right e,ite_eq_right e]
        exact all_entries.mp hz _
    · apply occ_ext
      intro i
      rw [frontPart_at,stitch_at]
      by_cases e : i < l.length
      · rw [ite_eq_left e,ite_eq_left e]
      · have t := all_entries.mp hy i
        rw [entry,List.getElem?_eq_none (Nat.le_of_not_lt e)] at t
        rw [ite_eq_right e]
        exact t.symm
    · apply occ_ext
      intro i
      rw [suffix_at,stitch_at,ite_eq_right (by omega),Nat.add_sub_cancel_left]
  df := by
    intro q v
    apply occ_ext
    intro i
    rw [frontPart_at,at_d,at_d,frontPart_at]
    by_cases e : i < l.length
    · rw [ite_eq_left e,ite_eq_left e,List.getElem?_append_left e]
    · rw [ite_eq_right e,List.getElem?_eq_none (Nat.le_of_not_lt e)]
  ds := by
    intro q v
    apply occ_ext
    intro i
    rw [suffix_at,at_d,at_d,suffix_at,shifted_get]

end ColumnSpace
