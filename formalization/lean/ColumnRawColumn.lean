import ColumnRawTypes

/-! The full column differential on Vectors.Column in the unshifted
basis. Bit deletion can only shrink the horizontal mask. -/
namespace ColumnEncoding
open ColumnActions (Vec Cone A Live Level)
open ColumnTransport (Mask bits erase coneSign label)
open ColumnTransport.Vectors (Column incidence differential)
open ColumnMaps (degree Additive)
open ConeCodes (mask Lane part)
open ThreeColumnData (Evidence)
open ThreeRanks (St)

/-- A row has at most three kinds of terms. The old X action is taken
on precisely the selected horizontal and vertical copy. -/
theorem d_row (s : St) (z : Column) (i : Nat) (a : Addr) :
    old (differential s 0 z) i a =
      (if a.v = .base then
        old z i {a with v := .left} + old z i {a with v := .right} else 0) +
      coneSign a.v * ((A s .X (part (z a.h) a.v)).val i a.old +
        ((List.finRange 8).map fun k =>
          incidence (degree a.old) k a.h * old z i {a with h := k}).sum) := by
  rw [old,ColumnTransport.Vectors.differential_part]
  rcases a with ⟨x,h,v⟩
  cases v <;>
    simp only [old,ColumnTransport.Vectors.incoming,
      ColumnActions.boundary,ColumnActions.val_add,ColumnActions.val_neg,
      Int.add_zero,coneSign,reduceCtorEq,↓reduceIte,part,Int.neg_one_mul,Int.one_mul] <;> omega

private theorem sum_add {α : Type} (l : List α) (f g : α → Int) :
    (l.map fun x => f x + g x).sum = (l.map f).sum + (l.map g).sum := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons,List.sum_cons,ih]
    omega

theorem d_add (s : St) : Additive (differential s 0) := by
  intro z w
  apply column_ext
  intro i a
  have p : part ((z+w) a.h) a.v = part (z a.h) a.v + part (w a.h) a.v :=
    ColumnMaps.part_sum _ _ _
  simp only [old_add,d_row,p,ColumnActions.preserve_sum,ColumnActions.val_add,
    Int.mul_add,sum_add]
  split <;> omega

theorem d_zero (s : St) : differential s 0 0 = 0 := by
  apply column_ext
  intro i a
  have e := congrArg (fun z => old z i a) (d_add s 0 0)
  change old (differential s 0 0) i a = old (differential s 0 0 + differential s 0 0) i a at e
  rw [old_add] at e
  rw [old_zero]
  omega

theorem sum_zero {α : Type} (l : List α) (f : α → Int) (h : ∀ a ∈ l, f a = 0) :
    (l.map f).sum = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [List.map_cons,List.sum_cons,h _ (by simp),ih (fun x hx => h _ (by simp [hx])),
      Int.zero_add]

theorem lower_bits : ∀ k : Mask, ∀ t ∈ (bits k).zipIdx,
    (erase k t.1).val &&& k.val = (erase k t.1).val := by
  decide +kernel

theorem lower_mask {q : Int} {k h : Mask} (w : incidence q k h ≠ 0) :
    h.val &&& k.val = h.val := by
  apply Classical.byContradiction
  intro ne
  apply w
  apply sum_zero
  intro t ht
  apply ite_eq_right
  intro f
  subst h
  exact ne (lower_bits k t ht)

def Fits (s : St) (U i : Nat) (a : Addr) :=
  Active s i a ∧ label a &&& U = label a

theorem shrink {s : St} {U i : Nat} {a : Addr} (ha : Fits s U i a) {h : Mask}
    (e : h.val &&& a.h.val = h.val) : Fits s U i {a with h := h} := by
  obtain ⟨⟨live,free,dis⟩,ins⟩ := ha
  rw [label,ConeCodes.mask_union] at ins
  refine ⟨⟨live,?_,?_⟩,?_⟩
  · dsimp only
    rw [← e,Nat.and_comm h.val,← Nat.and_assoc,free,Nat.zero_and]
  · dsimp only
    rw [← e,Nat.and_assoc,dis,Nat.and_zero]
  · rw [label,ConeCodes.mask_union]
    refine ⟨ins.1,?_⟩
    dsimp only
    exact (congrArg (· &&& U) e.symm).trans (by rw [Nat.and_assoc,ins.2,e])

theorem drop_vertical {s : St} {U i : Nat} {a : Addr} (ha : Fits s U i a) :
    Fits s U i {a with v := .base} := by
  obtain ⟨⟨live,free,_⟩,ins⟩ := ha
  rw [label,ConeCodes.mask_union] at ins
  exact ⟨⟨live,free,Nat.and_zero _⟩,by simp [label,mask,ins.2]⟩

private theorem complement : ∀ c h : Mask,
    c.val &&& h.val = 0 ↔ c.val &&& (7-h.val) = c.val := by
  decide +kernel

theorem old_fit (ev : Evidence) {s : St} {U i : Nat} {z : Column}
    (hz : On s U z) {a : Addr}
    (ne : (A s .X (part (z a.h) a.v)).val i a.old ≠ 0) : Fits s U i a := by
  have lv : Level s 0 (7-a.h.val) (part (z a.h) a.v) := by
    intro j c hj
    obtain ⟨⟨live,free,_⟩,_⟩ := on_iff.mp hz j ⟨c,a.h,a.v⟩ hj
    exact ⟨live,(complement ⟨_,ColumnTransport.live_mask ev live⟩ a.h).mp free⟩
  obtain ⟨live,free⟩ := ColumnActions.maps_level ev (x:=.X) lv i a.old ne
  have e : ∃ j c, (part (z a.h) a.v).val j c ≠ 0 := by
    apply Classical.byContradiction
    intro h
    have zero : part (z a.h) a.v = 0 := ColumnActions.ext fun j c =>
      Classical.byContradiction fun n => h ⟨j,c,n⟩
    simp [zero,ColumnActions.preserve_zero] at ne
  obtain ⟨j,c,n⟩ := e
  obtain ⟨⟨_,_,dis⟩,ins⟩ := on_iff.mp hz j ⟨c,a.h,a.v⟩ n
  exact ⟨⟨live,(complement ⟨_,ColumnTransport.live_mask ev live⟩ a.h).mpr free,dis⟩,ins⟩

theorem d_level (ev : Evidence) {s : St} {U : Nat} {z : Column}
    (h : On s U z) : On s U (differential s 0 z) := by
  apply on_iff.mpr
  intro i a ne
  apply Classical.byContradiction
  intro no
  have b : (A s .X (part (z a.h) a.v)).val i a.old = 0 :=
    Classical.byContradiction fun n => no (old_fit ev h n)
  have del (k : Mask) : incidence (degree a.old) k a.h * old z i {a with h := k} = 0 := by
    by_cases nk : incidence (degree a.old) k a.h = 0
    · simp [nk]
    have zk : old z i {a with h := k} = 0 :=
      Classical.byContradiction fun e =>
        no (shrink (a:={a with h := k}) (on_iff.mp h i _ e) (lower_mask nk))
    rw [zk,Int.mul_zero]
  apply ne
  rw [d_row,b,sum_zero _ _ (fun k _ => del k),Int.zero_add,Int.mul_zero,Int.add_zero]
  split
  · next v =>
    have van (w : Lane) : old z i {a with v := w} = 0 := by
      apply Classical.byContradiction
      intro n
      have full := drop_vertical (a:={a with v := w}) (on_iff.mp h i _ n)
      rw [← v] at full
      exact no full
    rw [van,van,Int.zero_add]
  · rfl

#print axioms d_level
end ColumnEncoding
