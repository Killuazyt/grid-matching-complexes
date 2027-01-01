import GridPresentation

/-! Every matching has exactly one listing in the chosen orientation. -/
namespace GridPresentation
open ColumnSpace (Words)
open ColumnSpace.Grid
open ColumnTransport (Mask)

theorem bound {n : Nat} {e : Edge} (h : e.2.2 ≤ n) :
    -3*(n : Int) ≤ key e ∧ key e ≤ 3*(n : Int)+2 := by
  have t := e.1.1.isLt
  unfold key
  split <;> omega

theorem right {n : Nat} {h : Mask} {e : Edge} (p : e ∈ horiz n h) :
    3*(n : Int)+2 < key e := by
  obtain ⟨r,_,rfl⟩ := horiz_mem.mp p
  simp [key,across]
  omega

theorem left {n : Nat} {v : ConeCodes.Lane} {e : Edge} (p : e ∈ vert n v) :
    key e < -3*(n : Int) := by
  obtain ⟨a,b⟩ := vert_height p
  have t := e.1.1.isLt
  rw [key,a,b,ite_eq_left rfl]
  omega

theorem sorted (n : Nat) (w : Words n) : (edges n w).Pairwise before := by
  induction n with
  | zero => exact List.Pairwise.nil
  | succ n ih =>
    obtain ⟨h,v,w⟩ := w
    have pv : (vert n v).Pairwise before := by cases v <;> simp [vert]
    have ph : (horiz n h).Pairwise before := by
      have k : ∀ b : Mask, (rows b).Pairwise (fun x y => x.val < y.val) := by
        decide +kernel
      rw [horiz,List.pairwise_map]
      apply (k h).imp
      intro r s lt
      simp only [before,key,across]
      omega
    rw [edges_step,List.pairwise_append,List.pairwise_append]
    refine ⟨pv,⟨ih w,ph,?_⟩,?_⟩
    · intro e a f b
      exact Int.lt_of_le_of_lt (bound (edges_below n w e a).2).2 (right b)
    · intro e a f b
      have y := left a
      unfold before
      rcases List.mem_append.mp b with u|u
      · exact Int.lt_of_lt_of_le y (bound (edges_below n w f u).2).1
      · have m := right u
        omega

theorem same_order {l t : Face} (p : l.Perm t) (s : l.Pairwise before)
    (r : t.Pairwise before) : l = t := by
  apply List.Perm.eq_of_pairwise _ s r p
  intro a b _ _ h w
  unfold before at h w
  omega

theorem complete (n : Nat) (l : Face) (a : matching n l) :
    ∃ t : Face, t.Perm l ∧ Legal n l.length t ∧
      ∀ u, u.Perm l → Legal n l.length u → u = t := by
  obtain ⟨w,p,m,_⟩ := unique_matching n l a
  exact ⟨edges n w,p,⟨m.1,sorted n w,m.2.2⟩,fun _ e h =>
    same_order (e.trans p.symm) h.2.1 (sorted n w)⟩

theorem represents {n : Nat} {q : Int} {l : Face} (h : Legal n q l) :
    ∃ w, edges n w = l := by
  obtain ⟨w,p⟩ := represent n l h.1
  exact ⟨w,same_order p (sorted n w) h.2.1⟩

theorem remains {n : Nat} {q : Int} {l : Face} (h : Legal n q l)
    {i : Nat} (hi : i < l.length) : Legal n (q-1) (l.eraseIdx i) := by
  have t := l.eraseIdx_sublist i
  refine ⟨matching_sub h.1 t,h.2.1.sublist t,?_⟩
  rw [h.2.2,List.length_eraseIdx,ite_eq_left hi]
  omega

#print axioms complete
#print axioms remains
end GridPresentation
