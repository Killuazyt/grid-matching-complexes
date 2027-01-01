import ColumnDeletion

/-!
Entrywise comparison of the exact differential of grid n with the
augmented simplicial boundary on the ordered list of matching edges.
-/
namespace ColumnSpace.Grid
open ColumnTransport (Mask size bits erase coneSign sign)
open ColumnTransport.Vectors (incidence)
open ConeCodes (Lane)
open Classical
variable {A : Type}

noncomputable def atom (x : A) : V A := fun y => if x = y then 1 else 0

noncomputable def atRow (l : List (A × Int)) (y : A) : Int :=
  (l.map fun t => if t.1 = y then t.2 else 0).sum

theorem atRow_append (l t : List (A × Int)) (y : A) :
    atRow (l++t) y = atRow l y + atRow t y := by simp [atRow,List.sum_append]

theorem sum_zero {l : List A} {f : A → Int} (h : ∀ x ∈ l, f x = 0) : (l.map f).sum = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [List.map_cons,List.sum_cons,h a (.head _),ih (fun x e => h x (.tail _ e))]
    rfl

theorem select {l : List A} (hl : l.Nodup) {x : A} (hx : x ∈ l) (f : A → Int)
    (hf : ∀ a ∈ l, a ≠ x → f a = 0) : (l.map f).sum = f x := by
  induction l with
  | nil => contradiction
  | cons a l ih =>
    obtain ⟨ha,h⟩ := List.nodup_cons.mp hl
    rw [List.map_cons,List.sum_cons]
    rcases List.mem_cons.mp hx with rfl|h'
    · rw [sum_zero (l:=l) (f:=f) (by
        intro b hb
        exact hf b (.tail _ hb) (by rintro rfl; contradiction)),Int.add_zero]
    · have ne : a ≠ x := by rintro rfl; contradiction
      rw [hf a (.head _) ne,ih h h' (fun b hb => hf b (.tail _ hb)),Int.zero_add]

theorem word_eq (n : Nat) (h k : Mask) (v u : Lane) (w y : Words n) :
    @Eq (Words (n+1)) (h,v,w) (k,u,y) ↔ h = k ∧ v = u ∧ w = y := by
  change @Eq (J (Words n)) (h,v,w) (k,u,y) ↔ _
  simp only [Prod.mk.injEq]

theorem slice_atom (n : Nat) (h k : Mask) (v u : Lane) (w : Words n) :
    slice (atom (A:=Words (n+1)) (h,v,w)) k u =
      if h = k ∧ v = u then atom w else 0 := by
  funext y
  simp only [slice,atom]
  by_cases a : h = k <;> by_cases b : v = u <;> simp [word_eq,atom,a,b]

theorem oldDegree_step (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    oldDegree (edges (n+1) (h,v,w)).length h v = (edges n w).length := by
  rw [length_step n h v w,oldDegree]
  omega

theorem cone_at_atom (n : Nat) (h k : Mask) (v u : Lane) (w y : Words n) :
    coneAt (grid n) (edges (n+1) (h,v,w)).length (atom (A:=Words (n+1)) (h,v,w)) k u y =
      (if v = .base then 0 else if h = k ∧ Lane.base = u then atom w y else 0) +
      (if h = k ∧ v = u then coneSign v * (grid n).d (edges n w).length (atom w) y else 0) := by
  by_cases a : h = k
  · subst k
    cases v <;> cases u <;>
      simp [coneAt,slice_atom,oldDegree_step,coneSign,add_zero ((grid_good n).d_add _)]
  · cases u <;> simp [coneAt,a,slice_atom,add_zero ((grid_good n).d_add _)]

theorem deletion_at_atom (n : Nat) (h k : Mask) (v u : Lane) (w y : Words n) :
    deletion (edges (n+1) (h,v,w)).length (atom (A:=Words (n+1)) (h,v,w)) k u y =
      if v = u ∧ w = y then coneSign v * incidence (edges n w).length h k else 0 := by
  unfold deletion
  rw [select (List.nodup_finRange 8) (List.mem_finRange h) _
      (fun a _ ha => by simp [slice_atom,Ne.symm ha])]
  by_cases b : v = u
  · subst u
    by_cases c : w = y <;> simp [slice_atom,oldDegree_step,atom,c]
  · simp [b,slice_atom]

theorem cone_atRow (n : Nat) (h k : Mask) (v u : Lane) (w y : Words n) :
    atRow (coneTerm n h v w) (k,u,y) =
      if v = .base then 0 else if h = k ∧ Lane.base = u then atom w y else 0 := by
  by_cases a : h = k <;> by_cases c : w = y <;>
    cases v <;> cases u <;> simp [atRow,coneTerm,word_eq,a,c,atom]

theorem old_atRow (n : Nat) (h k : Mask) (v u : Lane) (l : List (Words n × Int)) (y : Words n) :
    atRow (l.map (oldTerm n h v)) (k,u,y) =
      if h = k ∧ v = u then coneSign v * atRow l y else 0 := by
  induction l with
  | nil => simp [atRow]
  | cons a l ih =>
    simp only [atRow,List.map_cons,List.sum_cons] at ih ⊢
    rw [ih]
    by_cases s : h = k <;> by_cases t : v = u <;> by_cases c : a.1 = y <;>
      simp [oldTerm,word_eq,s,t,c,Int.mul_add]

theorem hor_atRow (n : Nat) (h k : Mask) (v u : Lane) (w y : Words n) :
    atRow ((bits h).zipIdx.map (horTerm n h v w)) (k,u,y) =
      if v = u ∧ w = y then coneSign v * incidence (edges n w).length h k else 0 := by
  unfold incidence
  generalize (bits h).zipIdx = l
  induction l with
  | nil => simp [atRow]
  | cons a l ih =>
    simp only [atRow,List.map_cons,List.sum_cons] at ih ⊢
    rw [ih]
    by_cases s : erase h a.1 = k <;> by_cases t : v = u <;> by_cases c : w = y <;>
      simp [horTerm,word_eq,s,t,c,Int.mul_add]

theorem differential_terms (n : Nat) (w y : Words n) :
    (grid n).d (edges n w).length (atom w) y = atRow (terms n w) y := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨h,v,w⟩ := w
    obtain ⟨k,u,y⟩ := y
    change (coneAt (grid n) (edges (n+1) (h,v,w)).length
        (atom (A:=Words (n+1)) (h,v,w)) k u y +
      deletion (edges (n+1) (h,v,w)).length (atom (A:=Words (n+1)) (h,v,w)) k u y) = _
    erw [cone_at_atom,deletion_at_atom,terms,atRow_append,atRow_append,
      cone_atRow,old_atRow,hor_atRow,ih,Int.add_assoc]

theorem read_unsigned (n : Nat) (l : List (Words n × Int)) (y : Words n) :
    atRow l y = atRow (l.map (readTerm n)) (edges n y) := by
  unfold atRow
  rw [List.map_map]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t _
  have e : edges n t.1 = edges n y ↔ t.1 = y :=
    ⟨fun h => unique_word n _ _ (List.Perm.of_eq h),fun h => congrArg _ h⟩
  simp only [Function.comp_def,readTerm,e]

def boundary (l t : List Edge) : Int :=
  ((List.range l.length).map fun i => if l.eraseIdx i = t then (-1:Int)^i else 0).sum

theorem matrix (n : Nat) (w y : Words n) :
    (grid n).d (edges n w).length (atom w) y = boundary (edges n w) (edges n y) := by
  rw [differential_terms,read_unsigned,simplicial_terms]
  simp only [atRow,boundary,List.map_map,Function.comp_def]

#print axioms differential_terms
#print axioms matrix
end ColumnSpace.Grid
