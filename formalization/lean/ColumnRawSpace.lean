import ColumnOutput

/-!
Compare homogeneous arrays in T(block a) with the column built from
the actual table X. In the first description the old degree is recovered
from the total degree, in the second from the code and common shift.
-/

namespace ColumnSpace.Step
open ColumnActions (Cone)
open ColumnMaps (Additive)
open ColumnBranches (Block)
open ColumnModels (AllModels)
open ColumnTransport (Mask rows live_mask size coneSign)
open ColumnTransport.Vectors (Column Supported Pure differential transport incidence)
open ColumnEncoding (On dec enc rawD)
open ConeCodes (part Lane mask raiseBy)
open ThreeColumnData (Evidence)

abbrev Appended := V (J Cell)

def asVector (z : Column) : Appended := fun p =>
  (part (z p.1) p.2.1).val p.2.2.1 p.2.2.2

def asColumn (v : Appended) : Column := fun h =>
  ⟨vec (slice v h .base),vec (slice v h .left),vec (slice v h .right)⟩

theorem array_vector (z : Column) : asColumn (asVector z) = z := rfl

theorem vector_array (v : Appended) : asVector (asColumn v) = v := by
  funext ⟨h,w,i,c⟩
  cases w <;> rfl

theorem vector_add : Additive asVector := by
  intro z w
  funext ⟨h,v,i,c⟩
  cases v <;> rfl

theorem array_add : Additive asColumn := by
  intro v w
  rfl

private theorem complement : ∀ c h : Mask,
    c.val &&& (7-h.val) = c.val ↔ c.val &&& h.val = 0 := by
  decide +kernel

theorem array_ok (ev : Evidence) (a : Block) (U : Nat) (q : Int) (z : Column) :
    (T (block a)).ok U q (asVector z) ↔
      Supported a.st (ColumnStart.mask a) U z ∧ Pure a.shift q z := by
  have m {i c : Nat} (h : ColumnActions.Live a.st 0 i c) :
      ColumnStart.mask a c < 8 := rows_bound a.flip (live_mask ev h)
  constructor
  · intro h
    constructor
    · intro k v i c ne
      obtain ⟨l,e⟩ := (h k v).1.1 i c ne
      have legal : legal U k v :=
        Classical.byContradiction fun n => ne (congrFun ((h k v).2 n) (i,c))
      exact ⟨l,(complement ⟨_,m l⟩ k).mp e,legal⟩
    · intro k v i c ne
      have deg := (h k v).1.2 i c ne
      unfold oldDegree at deg
      dsimp only [ColumnTransport.grade]
      omega
  · rintro ⟨l,p⟩ k v
    refine ⟨⟨?_,?_⟩,?_⟩
    · intro i c ne
      obtain ⟨live,free,_⟩ := l k v i c ne
      exact ⟨live,(complement ⟨_,m live⟩ k).mpr free⟩
    · intro i c ne
      have deg := p k v i c ne
      dsimp only [ColumnTransport.grade] at deg
      unfold oldDegree
      omega
    · intro bad
      funext ⟨i,c⟩
      exact Classical.byContradiction fun ne => bad (l k v i c ne).2.2

theorem array_d (a : Block) {q : Int} {z : Column} (h : Pure a.shift q z) :
    (T (block a)).d q (asVector z) = asVector (differential a.st a.shift z) := by
  funext ⟨k,v,i,c⟩
  change (slice ((T (block a)).d q (asVector z)) k v) (i,c) =
    (part (differential a.st a.shift z k) v).val i c
  rw [slice_d,at_add,ColumnTransport.Vectors.differential_part,ColumnActions.val_add]
  congr 1
  · cases v <;> rfl
  · change coneSign v * ((List.finRange 8).map (fun w =>
      incidence (oldDegree q w v) w k * (part (z w) v).val i c)).sum =
      coneSign v * ((List.finRange 8).map (fun w =>
      incidence (ColumnMaps.degree c + a.shift) w k * (part (z w) v).val i c)).sum
    apply congrArg
    apply congrArg List.sum
    apply List.map_congr_left
    intro w _
    by_cases n : (part (z w) v).val i c = 0
    · simp [n]
    · have e := h w v i c n
      dsimp only [ColumnTransport.grade] at e
      rw [show oldDegree q w v = ColumnMaps.degree c + a.shift by unfold oldDegree; omega]

def place (a : Block) (z : Column) : Appended :=
  asVector (transport a.shift a.flip z)

def remove (a : Block) (v : Appended) : Column :=
  transport (-(a.shift : Int)) a.flip (asColumn v)

theorem remove_place (a : Block) (z : Column) : remove a (place a z) = z := by
  rw [remove,place,array_vector,ColumnTransport.Vectors.inverse]

theorem place_remove (a : Block) (v : Appended) : place a (remove a v) = v := by
  have t := ColumnTransport.Vectors.inverse (-(a.shift : Int)) a.flip (asColumn v)
  rw [Int.neg_neg] at t
  rw [place,remove,t,vector_array]

theorem place_add (a : Block) : Additive (place a) := by
  intro z w
  exact (congrArg asVector (ColumnTransport.Vectors.additive _ _ z w)).trans (vector_add _ _)

theorem remove_add (a : Block) : Additive (remove a) := by
  intro v w
  rw [remove,array_add _ _]
  exact ColumnTransport.Vectors.additive _ _ _ _

theorem place_ok (ev : Evidence) (a : Block) {U : Nat} (hu : U < 8) (q : Int) (z : Column) :
    (T (block a)).ok U q (place a z) ↔
      On a.st (rows a.flip U) z ∧ Pure 0 (q-a.shift) z := by
  have t := ColumnTransport.Vectors.compatible ev a a.shift z
  have l := t.2.2.2.1 (rows a.flip U) (rows_bound a.flip hu)
  have eq : rows a.flip (rows a.flip U) = U := by
    have c := ColumnTransport.rows_comp a.flip a.flip ⟨U,hu⟩
    rw [Bool.xor_self] at c
    exact c
  rw [eq] at l
  have p := t.2.2.2.2 (q-a.shift)
  rw [Int.sub_add_cancel] at p
  rw [place,array_ok ev]
  exact and_congr l p

theorem place_chain (ev : Evidence) (a : Block) {q : Int} {z : Column}
    (p : Pure 0 (q-a.shift) z) :
    (T (block a)).d q (place a z) = place a (differential a.st 0 z) := by
  have t := ColumnTransport.Vectors.compatible ev a a.shift z
  have g := (t.2.2.2.2 _).mpr p
  rw [Int.sub_add_cancel] at g
  rw [place,array_d a g,t.2.2.1]
  rfl

def FullAt (a : Block) (U : Nat) (q : Int) := Full a.st (rows a.flip U) (q-a.shift)

def outward (a : Block) (u : Cone) := place a (dec a.st u)

def inward (a : Block) (v : Appended) := enc a.st (remove a v)

theorem outward_add (a : Block) : Additive (outward a) := by
  intro u w
  rw [outward,ColumnEncoding.dec_add _ _ _,place_add a _ _]
  rfl

theorem inward_add (a : Block) : Additive (inward a) := by
  intro v w
  rw [inward,remove_add a _ _,ColumnEncoding.enc_add _ _ _]
  rfl

variable {a : Block} {U : Nat} {q : Int} {u : Cone} {v : Appended}

theorem full_d (ev : Evidence) (h : FullAt a U q u) :
    FullAt a U (q-1) (rawD a.st u) := by
  refine ⟨ColumnEncoding.rawD_level ev h.1,?_⟩
  rw [show q-1-a.shift = q-a.shift-1 by omega]
  exact ColumnEncoding.rawD_degree ev h.2

theorem outward_ok (ev : Evidence) (am : AllModels) (hu : U < 8) (h : FullAt a U q u) :
    (T (block a)).ok U q (outward a u) :=
  (place_ok ev a hu q _).mpr
    ⟨ColumnEncoding.dec_level ev am h.1,ColumnEncoding.dec_degree ev am h.1 h.2⟩

theorem remove_ok (ev : Evidence) (hu : U < 8) (h : (T (block a)).ok U q v) :
    On a.st (rows a.flip U) (remove a v) ∧ Pure 0 (q-a.shift) (remove a v) :=
  (place_ok ev a hu q _).mp (by rw [place_remove]; exact h)

theorem inward_ok (ev : Evidence) (am : AllModels) (hu : U < 8)
    (h : (T (block a)).ok U q v) : FullAt a U q (inward a v) := by
  have t := remove_ok ev hu h
  exact ⟨ColumnEncoding.enc_level ev am t.1,ColumnEncoding.enc_degree ev am t.1 t.2⟩

theorem inward_outward (ev : Evidence) (am : AllModels) (h : FullAt a U q u) :
    inward a (outward a u) = u := by
  rw [inward,outward,remove_place,ColumnEncoding.enc_dec ev am h.1]

theorem outward_inward (ev : Evidence) (am : AllModels) (hu : U < 8)
    (h : (T (block a)).ok U q v) : outward a (inward a v) = v := by
  rw [outward,inward,ColumnEncoding.dec_enc ev am (remove_ok ev hu h).1,place_remove]

theorem outward_chain (ev : Evidence) (am : AllModels) (h : FullAt a U q u) :
    (T (block a)).d q (outward a u) = outward a (rawD a.st u) := by
  rw [outward,outward,place_chain ev a (ColumnEncoding.dec_degree ev am h.1 h.2),
    ColumnEncoding.dec_chain ev am h.1]

theorem inward_chain (ev : Evidence) (am : AllModels) (hu : U < 8)
    (h : (T (block a)).ok U q v) : inward a ((T (block a)).d q v) = rawD a.st (inward a v) := by
  have t := inward_ok ev am hu h
  have f := outward_chain ev am t
  rw [outward_inward ev am hu h] at f
  rw [f,inward_outward ev am (full_d ev t)]

#print axioms array_ok
#print axioms array_d
#print axioms outward_chain
#print axioms inward_chain
end ColumnSpace.Step
