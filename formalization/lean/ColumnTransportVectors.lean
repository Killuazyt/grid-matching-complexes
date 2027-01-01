import ColumnTransport

/-!
One ColumnActions.Cone of old vectors for each horizontal mask.
Transport commutes with the full differential on these arrays, even
before restriction to the live addresses and to any particular degree.
-/

namespace ColumnTransport.Vectors
open ColumnActions (Vec Cone A Live)
open ColumnMaps (degree)
open ConeCodes (part Lane)
open ThreeRanks (St)

private theorem sum_perm {α : Type} {u v : List α} (p : u.Perm v) (f : α → Int) :
    (u.map f).sum = (v.map f).sum := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp only [List.map_cons,List.sum_cons,ih]
  | swap => simp only [List.map_cons,List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

private theorem times {α : Type} (a : Int) (u : List α) (f : α → Int) :
    a * (u.map f).sum = (u.map (fun x => a * f x)).sum := by
  induction u with
  | nil => simp
  | cons _ _ ih => simp only [List.map_cons,List.sum_cons,Int.mul_add,ih]

theorem reflect_twice (b : Bool) (h : Mask) : reflect b (reflect b h) = h := by
  rw [reflect_comp]
  cases b <;> rfl

theorem side_twice (b : Bool) (v : Lane) : side b (side b v) = v := by
  cases b <;> cases v <;> rfl

def incidence (q : Int) (k h : Mask) : Int :=
  ((bits k).zipIdx.map fun t =>
    if erase k t.1 = h then sign (q+t.2) else 0).sum

/-- The coefficient from k to h, including zero entries. -/
theorem incidence_move (q r : Int) (b : Bool) (k h : Mask) :
    multiplier r b h * incidence q k h =
      multiplier r b k * incidence (q+r) (reflect b k) (reflect b h) := by
  have p := List.isPerm_iff.mp (bit_order b k).1
  unfold incidence
  rw [← sum_perm p, times, times, List.map_map]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  obtain ⟨e,_,w⟩ := deletion q r b k (l:=t.1) (j:=t.2) ht
  simp only [Function.comp_apply,reindex,← e]
  by_cases a : erase k t.1 = h
  · subst h; simpa only [↓reduceIte] using w
  · have n : reflect b (erase k t.1) ≠ reflect b h := by
      intro f
      exact a (by simpa only [reflect_twice] using congrArg (reflect b) f)
    simp [a,n]

abbrev Column := Mask → Cone

instance : Add Column := ⟨fun z w h => z h + w h⟩
instance : Zero Column := ⟨fun _ => 0⟩

def scaleV (m : Int) (x : Vec) : Vec := ⟨fun i c => m * x.val i c⟩

def twist (m : Int) (b : Bool) (u : Cone) : Cone :=
  ⟨scaleV m u.base, scaleV m (part u (side b .left)), scaleV m (part u (side b .right))⟩

def transport (r : Int) (b : Bool) (z : Column) : Column :=
  fun h => twist (multiplier r b h) b (z (reflect b h))

theorem twist_part (m : Int) (b : Bool) (u : Cone) (v : Lane) :
    part (twist m b u) (side b v) = scaleV m (part u v) := by
  cases b <;> cases v <;> rfl

theorem moved (r : Int) (b : Bool) (z : Column) (h : Mask) (v : Lane) :
    part (transport r b z (reflect b h)) (side b v) =
      scaleV (multiplier r b h) (part (z h) v) := by
  rw [transport,twist_part,reflect_twice]
  simp only [multiplier,rows_size]

theorem inverse (r : Int) (b : Bool) (z : Column) :
    transport (-r) b (transport r b z) = z := by
  funext h
  apply ConeCodes.parts
  intro v
  apply ColumnActions.ext
  intro i c
  have h1 := moved (-r) b (transport r b z) (reflect b h) (side b v)
  rw [reflect_twice,side_twice,moved] at h1
  rw [h1]
  simp only [scaleV,← Int.mul_assoc,multiplier_comp,show -r+r = 0 by omega,
    Bool.xor_self]
  simp only [multiplier,Int.zero_mul,Int.add_zero,Bool.false_eq_true,
    ↓reduceIte,show sign 0 = 1 from rfl,Int.one_mul]

theorem additive (r : Int) (b : Bool) (z w : Column) :
    transport r b (fun h => z h + w h) = fun h => transport r b z h + transport r b w h := by
  funext h
  apply ConeCodes.parts
  intro v
  apply ColumnActions.ext
  intro i c
  cases b <;> cases v <;>
    simp only [transport,twist,side,part,scaleV,ColumnActions.plus_base,
      ColumnActions.plus_left,ColumnActions.plus_right,ColumnActions.val_add,
      Int.mul_add,Bool.false_eq_true,↓reduceIte]

theorem old_scale (s : St) (m : Int) (v : Vec) :
    A s .X (scaleV m v) = scaleV m (A s .X v) := by
  apply ColumnActions.ext
  intro i c
  simp only [ColumnActions.A,ColumnActions.maps,ColumnActions.act,scaleV]
  split
  · simp only [ColumnActions.sum,ColumnActions.times_sum,Int.mul_left_comm m]
  · simp

theorem cone_move (s : St) (m : Int) (b : Bool) (u : Cone) :
    ColumnActions.boundary s .X (twist m b u) = twist m b (ColumnActions.boundary s .X u) := by
  apply ColumnActions.cone_ext <;> apply ColumnActions.ext <;> intro i c <;> cases b <;>
    simp only [ColumnActions.boundary,twist,side,part,old_scale,Bool.false_eq_true,
      ↓reduceIte,ColumnActions.val_add,ColumnActions.val_neg] <;>
    simp only [scaleV,ColumnActions.val_add,ColumnActions.val_neg,Int.mul_add,Int.mul_neg] <;> omega

/-- In a row of code c the old degree is degree c, increased by q.
All incoming bit deletions retain the old address (i,c). -/
def incoming (q : Int) (z : Column) (h : Mask) (v : Lane) : Vec :=
  ⟨fun i c => coneSign v * ((List.finRange 8).map fun k =>
    incidence (degree c + q) k h * (part (z k) v).val i c).sum⟩

theorem incoming_move (q r : Int) (b : Bool) (z : Column) (h : Mask) (v : Lane) :
    incoming (q+r) (transport r b z) (reflect b h) (side b v) =
      scaleV (multiplier r b h) (incoming q z h v) := by
  apply ColumnActions.ext
  intro i c
  have p : ((List.finRange 8).map (reflect b)).Perm (List.finRange 8) := by
    apply List.isPerm_iff.mp; cases b <;> decide +kernel
  dsimp only [incoming,scaleV]
  rw [cone_sign, ← sum_perm p, List.map_map, Int.mul_left_comm (multiplier _ _ _),
    times (multiplier r b h)]
  apply congrArg
  apply congrArg List.sum
  apply List.map_congr_left
  intro k _
  simp only [Function.comp_apply,moved,scaleV]
  rw [← Int.add_assoc,← Int.mul_assoc,← Int.mul_assoc,
    incidence_move,Int.mul_comm (incidence _ _ _)]

/-- The old part and the base-face terms are exactly the existing
cone differential over X. Add the deletion part in each lane. -/
def differential (s : St) (q : Int) (z : Column) : Column := fun h =>
  ColumnActions.boundary s .X (z h) +
    ⟨incoming q z h .base,incoming q z h .left,incoming q z h .right⟩

theorem differential_part (s : St) (q : Int) (z : Column) (h : Mask) (v : Lane) :
    part (differential s q z h) v =
    part (ColumnActions.boundary s .X (z h)) v + incoming q z h v := by
  cases v <;> rfl

theorem commuting (s : St) (q r : Int) (b : Bool) (z : Column) :
    differential s (q+r) (transport r b z) = transport r b (differential s q z) := by
  funext h
  apply ConeCodes.parts
  intro v
  obtain ⟨h,rfl⟩ : ∃ k, h = reflect b k := ⟨_,(reflect_twice b h).symm⟩
  obtain ⟨v,rfl⟩ : ∃ k, v = side b k := ⟨_,(side_twice b v).symm⟩
  rw [differential_part,moved,differential_part,incoming_move,
    transport,reflect_twice,cone_move,twist_part]
  have m : multiplier r b (reflect b h) = multiplier r b h := by simp only [multiplier,rows_size]
  rw [m]
  apply ColumnActions.ext
  intro i c
  simp only [scaleV,ColumnActions.val_add,Int.mul_add]

def Every (z : Column) (P : Mask → Lane → Nat → Nat → Prop) :=
  ∀ h v i c, (part (z h) v).val i c ≠ 0 → P h v i c

theorem every_move (r : Int) (b : Bool) (z : Column) (P : Mask → Lane → Nat → Nat → Prop) :
    Every (transport r b z) P ↔ Every z (fun h v => P (reflect b h) (side b v)) := by
  have iff (h v i c) :
      (part (transport r b z (reflect b h)) (side b v)).val i c ≠ 0 ↔
      (part (z h) v).val i c ≠ 0 := by
    rw [moved]
    dsimp only [scaleV,multiplier,sign]
    split <;> split <;> simp
  constructor
  · intro a h v i c ne
    exact a _ _ _ _ ((iff h v i c).mpr ne)
  · intro a h v i c ne
    obtain ⟨h,rfl⟩ : ∃ k, h = reflect b k := ⟨_,(reflect_twice b h).symm⟩
    obtain ⟨v,rfl⟩ : ∃ k, v = side b k := ⟨_,(side_twice b v).symm⟩
    exact a h v i c ((iff h v i c).mp ne)

def Supported (s : St) (S : Nat → Nat) (U : Nat) (z : Column) :=
  Every z fun h v i c => Live s 0 i c ∧ Legal S U ⟨c,h,v⟩

def Pure (r k : Int) (z : Column) :=
  Every z fun h v _ c => grade (fun c => degree c + r) ⟨c,h,v⟩ = k

theorem supported (ev : ThreeColumnData.Evidence) (a : ColumnBranches.Block)
    {U : Nat} (hU : U < 8) (r : Int) (z : Column) :
    Supported a.st (ColumnStart.mask a) (rows a.flip U) (transport r a.flip z) ↔
      Supported a.st (fun c => c%10) U z := by
  unfold Supported
  rw [every_move]
  unfold Every
  refine forall_congr' fun h => forall_congr' fun v => forall_congr' fun i =>
    forall_congr' fun c => forall_congr' fun _ => and_congr_right fun live => ?_
  exact sublevel a.flip (S:=fun c => c%10) (x:=⟨c,h,v⟩) (live_mask ev live) hU

theorem pure (q k r : Int) (b : Bool) (z : Column) :
    Pure (q+r) (k+r) (transport r b z) ↔ Pure q k z := by
  unfold Pure
  rw [every_move]
  unfold Every
  refine forall_congr' fun h => forall_congr' fun v => forall_congr' fun i =>
    forall_congr' fun c => forall_congr' fun _ => ?_
  dsimp only [grade]
  rw [rows_size,(side_rule b v).2.1]
  omega

/-- The same signed permutation works in matching sizes and in the
cellular degrees used after the fourth column. -/
def Compatible (a : ColumnBranches.Block) (r : Int) : Prop :=
  ∀ z : Column,
    transport (-r) a.flip (transport r a.flip z) = z ∧
    transport r a.flip (transport (-r) a.flip z) = z ∧
    differential a.st r (transport r a.flip z) = transport r a.flip (differential a.st 0 z) ∧
    (∀ U, U < 8 → (Supported a.st (ColumnStart.mask a) (rows a.flip U)
      (transport r a.flip z) ↔ Supported a.st (fun c => c%10) U z)) ∧
    ∀ k, Pure r (k+r) (transport r a.flip z) ↔ Pure 0 k z

theorem compatible (ev : ThreeColumnData.Evidence) (a : ColumnBranches.Block) (r : Int) :
    Compatible a r := by
  intro z
  refine ⟨inverse ..,?_,?_,fun _ h => supported ev a h r z,?_⟩
  · simpa only [Int.neg_neg] using inverse (-r) a.flip z
  · simpa only [Int.zero_add] using commuting a.st 0 r a.flip z
  · intro k
    simpa only [Int.zero_add] using pure 0 k r a.flip z

theorem block (ev : ThreeColumnData.Evidence) (a : ColumnBranches.Block) :
    Compatible a a.shift ∧ Compatible a ((a.shift : Int)-1) :=
  ⟨compatible ev a _,compatible ev a _⟩

#print axioms incidence_move
#print axioms additive
#print axioms commuting
#print axioms compatible
#print axioms block

end ColumnTransport.Vectors
