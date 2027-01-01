import ColumnBoundary

/-!
Every actual face has the inherited order and exactly its incidence
sign. Distinct indices cannot give the same face of a matching.
-/
namespace ColumnSpace.Grid
variable {A : Type}

theorem erase_distinct {l : List A} (h : l.Nodup) {i j : Nat}
    (lt : i < j) (hj : j < l.length) : l.eraseIdx i ≠ l.eraseIdx j := by
  intro e
  have a := congrArg (fun x => x[i]?) e
  simp only [List.getElem?_eraseIdx,Nat.lt_irrefl,↓reduceIte,lt,
    List.getElem?_eq_getElem (by omega : i+1 < l.length),
    List.getElem?_eq_getElem (by omega : i < l.length),Option.some.injEq] at a
  have := h.getElem_inj.mp a
  omega

theorem erase_unique {l : List A} (h : l.Nodup) {i j : Nat}
    (hi : i < l.length) (hj : j < l.length) (e : l.eraseIdx i = l.eraseIdx j) : i = j := by
  rcases Nat.lt_trichotomy i j with a|a|a
  · exact (erase_distinct h a hj e).elim
  · exact a
  · exact (erase_distinct h a hi e.symm).elim

theorem boundary_at {l : List Edge} (h : l.Nodup) {i : Nat} (hi : i < l.length) :
    boundary l (l.eraseIdx i) = (-1:Int)^i := by
  unfold boundary
  rw [select List.nodup_range (List.mem_range.mpr hi) _ (by
    intro j hj ne
    exact ite_eq_right (fun e => ne (erase_unique h (List.mem_range.mp hj) hi e)))]
  simp

theorem boundary_off {l t : List Edge} (h : ∀ i, i < l.length → l.eraseIdx i ≠ t) :
    boundary l t = 0 := by
  apply sum_zero
  intro i hi
  exact ite_eq_right (h i (List.mem_range.mp hi))

theorem matching_sub {n : Nat} {a b : List Edge} (h : matching n b) (e : a.Sublist b) :
    matching n a := ⟨fun x hx => h.1 x (e.subset hx),h.2.sublist e⟩

theorem level_sub {n U : Nat} {a b : List Edge} (h : level n U b) (e : a.Sublist b) :
    level n U a := by
  unfold level at *
  split at h
  · next z => rw [ite_eq_left z]; exact h
  · next z =>
    rw [ite_eq_right z]
    rintro r ⟨x,hx,p⟩
    exact h r ⟨x,e.subset hx,p⟩

theorem level_perm {n U : Nat} {a b : List Edge} (e : a.Perm b) :
    level n U a ↔ level n U b := by
  simp only [level,occupies,e.mem_iff]

theorem atom_ok (n : Nat) {U : Nat} (hU : U < 8) (q : Int) (w : Words n) :
    (grid n).ok U q (atom w) ↔ face n U q w := by
  rw [grid_ok n hU]
  constructor
  · exact fun a => a w (by simp [atom])
  · intro a y hy
    by_cases e : w = y
    · subst y; exact a
    · simp [atom,e] at hy

/-- For every deletion there is a unique target word with exactly that
ordered face. This also proves the sign on each nonzero matrix entry. -/
theorem oriented_face (n : Nat) {U : Nat} {q : Int} {w : Words n}
    (hw : face n U q w) {i : Nat} (hi : i < (edges n w).length) :
    ∃ y : Words n, edges n y = (edges n w).eraseIdx i ∧ face n U (q-1) y ∧
      (grid n).d q (atom w) y = (-1:Int)^i ∧
      ∀ t : Words n, (edges n t).Perm ((edges n w).eraseIdx i) → t = y := by
  obtain ⟨y,_,e⟩ := face_at n w hi
  obtain ⟨m,r,rfl⟩ := hw
  refine ⟨y,e,?_,?_,?_⟩
  · rw [face,e]
    have sl := (edges n w).eraseIdx_sublist i
    exact ⟨matching_sub m sl,level_sub r sl,by rw [List.length_eraseIdx,ite_eq_left hi]; omega⟩
  · rw [matrix,e,boundary_at (nodup m) hi]
  · intro t p
    rw [←e] at p
    exact unique_word _ _ _ p

theorem zero_off_faces (n : Nat) (w y : Words n)
    (h : ∀ i, i < (edges n w).length → (edges n w).eraseIdx i ≠ edges n y) :
    (grid n).d (edges n w).length (atom w) y = 0 := by rw [matrix,boundary_off h]

theorem empty_boundary (n : Nat) : (grid n).d 0 (atom (empty n)) = 0 := by
  funext y
  have a := matrix n (empty n) y
  rw [empty_edges] at a
  exact a

theorem augmentation (n : Nat) {w : Words n} (h : (edges n w).length = 1) :
    (grid n).d 1 (atom w) (empty n) = 1 := by
  have a := matrix n w (empty n)
  rw [empty_edges,h] at a
  have one : ∃ e, edges n w = [e] := List.length_eq_one_iff.mp h
  obtain ⟨e,x⟩ := one
  rw [x] at a
  exact a

#print axioms oriented_face
#print axioms zero_off_faces
#print axioms augmentation
end ColumnSpace.Grid
