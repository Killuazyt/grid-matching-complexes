import ColumnEdges

/-!
Every endpoint-disjoint set of grid edges has a unique column word.
The input list can be in any order. Only its permutation class matters.
-/
namespace ColumnSpace.Grid
open ColumnTransport (Mask)
open ConeCodes (Lane)

theorem classify {n : Nat} {e : Edge} (h : edge (n+1) e) :
    edge n e ∨ e = upper n ∨ e = lower n ∨ ∃ r, e = across n r := by
  obtain ⟨⟨r,a⟩,⟨s,b⟩⟩ := e
  simp only [edge,inside,distance,upper,lower,across,Prod.mk.injEq,Fin.ext_iff] at h ⊢
  by_cases u : b ≤ n
  · left; omega
  by_cases v : a = b
  · right
    by_cases r0 : r.val = 0
    · left
      simp only [Fin.val_zero,show (1 : Row).val = 1 from rfl]
      omega
    · right; left
      simp only [show (1 : Row).val = 1 from rfl,show (2 : Row).val = 2 from rfl]
      omega
  · right; right; right
    exact ⟨r,by omega⟩

theorem new_row {r : Row} {h : Mask} (a : r ∉ rows h) :
    ∃ k : Mask, (rows k).Perm (r::rows h) := by
  have t : ∀ i : Row, ∀ b : Mask, i ∉ rows b →
      ∃ k : Mask, (rows k).isPerm (i::rows b) = true := by decide +kernel
  obtain ⟨k,p⟩ := t r h a
  exact ⟨k,List.isPerm_iff.mp p⟩

theorem vacant {n : Nat} {e : Edge} {t : List Edge} {h : Mask} {v : Lane}
    (a : touches e (1,n+1))
    (d : ∀ f ∈ t, disjoint e f)
    {l : List Edge} (p : (vert n v ++ (l ++ horiz n h)).Perm t) : v = .base := by
  have z : ¬occupies (n+1) 1 (vert n v) := by
    rintro ⟨f,hf,hx⟩
    exact d f (p.mem_iff.mp (List.mem_append.mpr (.inl hf))) _ a hx
  rw [vert_row] at z
  cases v <;> first | rfl | exact (z (by decide)).elim

theorem separate (n : Nat) (t : List Edge) (ht : matching (n+1) t) :
    ∃ (v : Lane) (l : List Edge) (h : Mask), matching n l ∧
      (vert n v ++ (l ++ horiz n h)).Perm t := by
  induction t with
  | nil => exact ⟨.base,[],0,by simp [matching],List.Perm.refl _⟩
  | cons e t ih =>
    obtain ⟨d,tail⟩ := List.pairwise_cons.mp ht.2
    obtain ⟨v,l,h,hl,p⟩ := ih ⟨fun f hf => ht.1 f (.tail _ hf),tail⟩
    rcases classify (ht.1 e (.head _)) with he|rfl|rfl|⟨r,rfl⟩
    · have a : matching n (e::l) := by
        constructor
        · intro f hf
          rcases List.mem_cons.mp hf with rfl|b
          · exact he
          · exact hl.1 _ b
        · apply List.pairwise_cons.mpr
          refine ⟨?_,hl.2⟩
          intro f hf
          exact d f (p.mem_iff.mp (by simp [hf]))
      refine ⟨v,e::l,h,a,?_⟩
      exact List.perm_middle.trans (.cons e p)
    · have a := vacant (.inr rfl) d p
      subst v
      exact ⟨.left,l,h,hl,.cons _ p⟩
    · have a := vacant (.inl rfl) d p
      subst v
      exact ⟨.right,l,h,hl,.cons _ p⟩
    · have nr : r ∉ rows h := by
        intro hr
        have t' := (across_mem n h r).mpr hr
        exact disjoint_ne (d _ (p.mem_iff.mp (by simp [t']))) rfl
      obtain ⟨k,hk⟩ := new_row nr
      have a : (horiz n k).Perm (across n r :: horiz n h) := hk.map (across n)
      refine ⟨v,l,k,hl,?_⟩
      exact (List.Perm.append_left _ (List.Perm.append_left _ a)).trans
        ((List.Perm.append_left _ List.perm_middle).trans
          (List.perm_middle.trans (.cons _ p)))

theorem represent (n : Nat) (l : List Edge) (h : matching n l) :
    ∃ w : Words n, (edges n w).Perm l := by
  induction n generalizing l with
  | zero =>
    have e : l = [] := by
      apply List.eq_nil_iff_forall_not_mem.mpr
      intro a ha
      have k := (h.1 a ha).1
      unfold inside at k
      omega
    subst l
    exact ⟨(),.refl _⟩
  | succ n ih =>
    obtain ⟨v,t,k,ht,p⟩ := separate n l h
    obtain ⟨w,pw⟩ := ih t ht
    exact ⟨(k,v,w), (List.Perm.append_left (vert n v) (pw.append_right (horiz n k))).trans p⟩

theorem old_excluded {n : Nat} {e : Edge} (w : Words n) (a : e.2.2 = n+1) :
    e ∉ edges n w := by
  intro he
  have b := (edges_below n w _ he).2
  omega

theorem across_present (n : Nat) (h : Mask) (v : Lane) (w : Words n) (r : Row) :
    across n r ∈ edges (n+1) (h,v,w) ↔ r ∈ rows h := by
  have a := old_excluded (e:=across n r) w rfl
  have b : across n r ∉ vert n v := by
    intro e
    have z := (vert_height e).1
    simp [across] at z
  rw [edges_step,List.mem_append,List.mem_append,across_mem]
  simp [a,b]

theorem vertical_present (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    (upper n ∈ edges (n+1) (h,v,w) ↔ v = .left) ∧
    (lower n ∈ edges (n+1) (h,v,w) ↔ v = .right) := by
  have a := old_excluded (e:=upper n) w rfl
  have b := old_excluded (e:=lower n) w rfl
  have c : upper n ∉ horiz n h := by simp [horiz,upper,across]
  have d : lower n ∉ horiz n h := by simp [horiz,lower,across]
  rw [edges_step]
  simp only [List.mem_append,a,b,c,d,or_false]
  cases v <;> simp [vert,upper,lower]

theorem unique_word (n : Nat) (u w : Words n) (p : (edges n u).Perm (edges n w)) :
    u = w := by
  induction n with
  | zero =>
    change (u : Unit) = w
    exact @Subsingleton.elim Unit _ u w
  | succ n ih =>
    obtain ⟨h,v,u⟩ := u
    obtain ⟨k,y,w⟩ := w
    have a : h = k := by
      apply rows_eq
      intro r
      rw [←across_present n h v u,←across_present n k y w]
      exact p.mem_iff
    have l : v = .left ↔ y = .left :=
      (vertical_present n h v u).1.symm.trans (p.mem_iff.trans (vertical_present n k y w).1)
    have r : v = .right ↔ y = .right :=
      (vertical_present n h v u).2.symm.trans (p.mem_iff.trans (vertical_present n k y w).2)
    have b : v = y := by cases v <;> cases y <;> simp_all
    subst k y
    rw [edges_step n h v u,edges_step n h v w,
      List.perm_append_left_iff,List.perm_append_right_iff] at p
    rw [ih u w p]

theorem level_full (n : Nat) (l : List Edge) : level n 7 l := by
  unfold level
  split
  · rfl
  · have b : ∀ r : Row, bit r &&& 7 = bit r := by decide +kernel
    exact fun r _ => b r

theorem face_full (n : Nat) (q : Int) (w : Words n) :
    face n 7 q w ↔ matching n (edges n w) ∧ q = (edges n w).length := by
  simp only [face,level_full,true_and]

/-- The bijection in size q is independent of the chosen listing of a matching. -/
theorem unique_matching (n : Nat) (l : List Edge) (hl : matching n l) :
    ∃ w : Words n, (edges n w).Perm l ∧ face n 7 l.length w ∧
      ∀ u : Words n, (edges n u).Perm l → u = w := by
  obtain ⟨w,p⟩ := represent n l hl
  exact ⟨w,p,(face_full _ _ _).mpr ⟨(matching_perm p).mpr hl,by rw [p.length_eq]⟩,
    fun u e => unique_word n u w (e.trans p.symm)⟩

def empty : (n : Nat) → Words n
  | 0 => ()
  | n+1 => (0,.base,empty n)

theorem empty_edges (n : Nat) : edges n (empty n) = [] := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change edges n (empty n) ++ [] = []
    rw [ih]
    rfl

theorem empty_unique (n : Nat) (w : Words n) :
    face n 7 0 w ↔ w = empty n := by
  rw [face_full]
  constructor
  · rintro ⟨_,h⟩
    have a : edges n w = [] := List.length_eq_zero_iff.mp (by omega)
    exact unique_word n w (empty n) (by rw [a,empty_edges])
  · rintro rfl
    simp [empty_edges,matching]

#print axioms unique_matching
#print axioms empty_unique
end ColumnSpace.Grid
