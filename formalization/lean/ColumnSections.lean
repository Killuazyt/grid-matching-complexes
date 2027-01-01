import ColumnAtoms
import ColumnTGood

/-!
The block complexes and lists of blocks satisfy the hypotheses
for extending an equivalence over one more column.
-/
namespace ColumnSpace
open ColumnBranches (Block)
open ColumnActions (Live Level Vec A maps_level preserve_sum preserve_zero)
open ColumnMaps (Pure)
open ColumnTransport (Mask rows live_mask block_mask)
open ThreeColumnData (Evidence)

theorem reflect_ok (ev : Evidence) {a : Block} {U : Nat} (h : U < 8)
    {q : Int} {z : V Cell} :
    (block a).ok U q z ↔ Level a.st 0 (rows a.flip U) (vec z) ∧
      Pure (q-a.shift) (vec z) := by
  have hh : ∀ (b : Bool) (m n : Mask),
      (rows b m.val &&& n.val = rows b m.val ↔ m.val &&& rows b n.val = m.val) := by
    decide +kernel
  have eq {i c : Nat} (l : Live a.st 0 i c) :
      ColumnStart.mask a c &&& U = ColumnStart.mask a c ↔
        c%10 &&& rows a.flip U = c%10 :=
    hh a.flip ⟨c%10,live_mask ev l⟩ ⟨U,h⟩
  constructor
  · rintro ⟨t,p⟩
    exact ⟨fun i c hn => ⟨(t i c hn).1,(eq (t i c hn).1).mp (t i c hn).2⟩,p⟩
  · rintro ⟨t,p⟩
    exact ⟨fun i c hn => ⟨(t i c hn).1,(eq (t i c hn).1).mpr (t i c hn).2⟩,p⟩

theorem whole_ok (ev : Evidence) {a : Block} {q : Int} {z : V Cell} :
    (block a).ok 7 q z ↔ ColumnBlank.Whole a.st (vec z) ∧
      Pure (q-a.shift) (vec z) := by
  rw [reflect_ok ev (by decide : 7 < 8),show rows a.flip 7 = 7 by cases a.flip <;> rfl]

theorem block_good (ev : Evidence) (a : Block) : Good (block a) := by
  constructor
  · intro U q
    exact ⟨by intro i c e; exact (e rfl).elim,by intro i c e; exact (e rfl).elim⟩
  · intro U q v w hv hw
    refine ⟨?_,ColumnMaps.pure_add hv.2 hw.2⟩
    intro i c h
    by_cases e : v (i,c) = 0
    · exact hw.1 i c (by simpa [e] using h)
    · exact hv.1 i c e
  · intro U q v hv
    refine ⟨?_,ColumnMaps.pure_neg hv.2⟩
    intro i c h
    exact hv.1 i c (fun e => by simp [e] at h)
  · intro U W q v l _ hv
    exact ⟨fun i c ne => ⟨(hv.1 i c ne).1,Raw.trans_bit (hv.1 i c ne).2 l⟩,hv.2⟩
  · intro q v w
    exact congrArg coords (preserve_sum a.st .X (vec v) (vec w))
  · intro U q v hu hv
    obtain ⟨l,p⟩ := (reflect_ok ev hu).mp hv
    apply (reflect_ok ev hu).mpr
    refine ⟨maps_level ev (x:=.X) l,?_⟩
    rw [show q-1-a.shift = q-a.shift+ColumnTables.delta .X by
      change q-1-a.shift = q-a.shift+(-1); omega]
    exact ColumnMaps.acts ev a.st .X p
  · intro U q v hu hv
    have h : Level a.st 0 7 (vec v) := by
      intro i c ne
      have l := (hv.1 i c ne).1
      have e : ∀ m : Mask, m.val &&& 7 = m.val := by decide +kernel
      exact ⟨l,e ⟨_, live_mask ev l⟩⟩
    exact congrArg coords (ColumnBlank.d_squared ev h)

def entry (l : List Block) (i U : Nat) (q : Int) (v : V Cell) : Prop :=
  match l[i]? with
  | none => v = 0
  | some a => (block a).ok U q v

theorem all_entries {l : List Block} {U : Nat} {q : Int} {v : V Occ} :
    (blocks l).ok U q v ↔ ∀ i, entry l i U q (atOcc v i) := by
  constructor
  · rintro ⟨h,k⟩ i
    unfold entry
    split
    · next e =>
      funext ⟨j,c⟩
      apply Classical.byContradiction
      intro ne
      obtain ⟨a,r,_⟩ := h i j c ne
      simp [e] at r
    · next a e =>
      refine ⟨?_,k i a e⟩
      intro j c hn
      obtain ⟨b,w,z⟩ := h i j c hn
      rw [e] at w
      cases w
      exact z
  · intro h
    constructor
    · intro i j c hn
      specialize h i
      unfold entry at h
      split at h
      · exact (hn (congrFun h (j,c))).elim
      · next a e => exact ⟨a,e,h.1 j c hn⟩
    · intro i a e
      specialize h i
      rw [entry,e] at h
      exact h.2

theorem at_d (l : List Block) (q : Int) (v : V Occ) (i : Nat) :
    atOcc ((blocks l).d q v) i = match l[i]? with
      | none => 0
      | some a => (block a).d q (atOcc v i) := by
  change coords (match l[i]? with
    | none => 0
    | some a => A a.st .X (vec (atOcc v i))) = _
  cases l[i]? <;> rfl

theorem occ_ext {v w : V Occ} (h : ∀ i, atOcc v i = atOcc w i) : v = w := by
  funext ⟨i,x⟩
  exact congrFun (h i) x

theorem blocks_good (ev : Evidence) (l : List Block) : Good (blocks l) := by
  constructor
  · intro U q
    apply all_entries.mpr
    intro i
    unfold entry
    split
    · rfl
    · next a _ => exact (block_good ev a).ok_zero _ _
  · intro U q v w hv hw
    apply all_entries.mpr
    intro i
    have x := all_entries.mp hv i
    have y := all_entries.mp hw i
    change entry l i U q (atOcc v i + atOcc w i)
    unfold entry at *
    cases e : l[i]? <;> rw [e] at x y
    · rw [x,y]; rfl
    · exact (block_good ev _).ok_add x y
  · intro U q v hv
    apply all_entries.mpr
    intro i
    have x := all_entries.mp hv i
    change entry l i U q (-(atOcc v i))
    unfold entry at *
    cases e : l[i]? <;> rw [e] at x
    · rw [x]; rfl
    · exact (block_good ev _).ok_neg x
  · intro U W q v h u hv
    apply all_entries.mpr
    intro i
    have x := all_entries.mp hv i
    unfold entry at *
    cases e : l[i]? <;> rw [e] at x
    · exact x
    · exact (block_good ev _).mono h u x
  · intro q v w
    apply occ_ext
    intro i
    change _ = atOcc ((blocks l).d q v) i + atOcc ((blocks l).d q w) i
    rw [at_d,at_d,at_d]
    cases l[i]? with
    | none => rfl
    | some a => exact (block_good ev a).d_add q _ _
  · intro U q v hu hv
    apply all_entries.mpr
    intro i
    have x := all_entries.mp hv i
    rw [at_d]
    unfold entry at *
    cases e : l[i]? <;> rw [e] at x
    exact (block_good ev _).d_ok hu x
  · intro U q v hu hv
    apply occ_ext
    intro i
    have x := all_entries.mp hv i
    rw [at_d,at_d]
    unfold entry at x
    cases e : l[i]? <;> rw [e] at x
    · rfl
    · exact (block_good ev _).d_sq hu x

end ColumnSpace
