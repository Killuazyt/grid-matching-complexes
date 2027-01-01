import ColumnTables

/-!
From sparse signed path identities to ordinary matrix multiplication
on all padded cell coordinates. Each sum over codes below is over
0,...,49999, and every intermediate position is included.
-/

namespace ColumnTables
open MarkedGap
open Role

deriving instance DecidableEq for Role

def sign (neg : Bool) : Int := if neg then -1 else 1

def scalar (u : Arrow) (x : Role) (r c : Nat) : Int :=
  if u.kind = x ∧ u.row = r ∧ u.col = c then sign u.neg else 0

def entry (arrows : List Arrow) (x : Role) (r c : Nat) :=
  (arrows.map (fun u => scalar u x r c)).sum

abbrev Forms := Role → Role → Int

/-- Left sides of all relations, with the identity on the right. -/
def form (t : Test) (P : Forms) : Int :=
  match t with
  | .xx => P X X
  | .yy => P Y Y
  | .zz => P Z Z
  | .ww => P W W
  | .bb => P B B
  | .dJ => P Y J - P J Z
  | .dQ => P Z Q - P Q Y
  | .idZ => P Q J
  | .kj => P K J
  | .idY => P J Q + P Y K + P K Y
  | .qk => P Q K
  | .kk => P K K
  | .dM => P W M - P M B
  | .idB => P I M
  | .dI => P B I - P I W
  | .idW => P M I

theorem form_zero (t : Test) : form t (fun _ _ => 0) = 0 := by
  cases t <;> rfl

theorem form_scale (t : Test) (z : Int) (u : Forms) :
    form t (fun x y => z * u x y) = z * form t u := by
  cases t <;> simp [form, Int.mul_sub, Int.mul_add]

theorem form_add (t : Test) (u v : Forms) :
    form t (fun x y => u x y + v x y) = form t u + form t v := by
  cases t <;> simp only [form] <;> omega

theorem form_sum (t : Test) (n : Nat) (u : Nat → Forms) :
    form t (fun x y => isum n (fun k => u k x y)) =
      isum n (fun k => form t (u k)) := by
  induction n with
  | zero => exact form_zero t
  | succ n ih =>
    simp only [isum]
    rw [form_add, ih]

def unitRole (a b : Role) : Forms :=
  fun x y => if a = x ∧ b = y then 1 else 0

def unitPair (a b : Role) := compose ⟨a,0,0,false⟩ ⟨b,0,0,false⟩

set_option maxHeartbeats 3000000 in
theorem signs_agree (t : Test) (a b : Role) :
    value t 0 0 (unitPair a b).toList = form t (unitRole a b) := by
  cases a <;> cases b <;> cases t <;> rfl

def change (u v : Arrow) (w : Term) : Term :=
  ⟨w.test, u.row, v.col, xor w.neg (xor u.neg v.neg)⟩

theorem specialize_pair (u v : Arrow) :
    compose u v =
      if u.col = v.row then (unitPair u.kind v.kind).map (change u v) else none := by
  by_cases h : u.col = v.row
  · rw [ite_eq_left h]
    cases u with
    | mk a i j p =>
      cases v with
      | mk b k l q =>
        change j = k at h
        subst k
        cases a <;> cases b <;> simp [compose, unitPair, change]
  · simp [compose, h]

theorem specializes (t : Test) (r c : Nat) (u v : Arrow) :
    value t r c (compose u v).toList =
      (if u.row = r ∧ v.col = c ∧ u.col = v.row then sign u.neg * sign v.neg else 0) *
        form t (unitRole u.kind v.kind) := by
  rw [specialize_pair, ← signs_agree]
  by_cases h : u.col = v.row
  · rw [ite_eq_left h]
    unfold unitPair
    -- The model term has canonical row and column zero.
    generalize he : compose ⟨u.kind,0,0,false⟩ ⟨v.kind,0,0,false⟩ = z
    cases z with
    | none => simp [value]
    | some w =>
      have hw : w.row = 0 ∧ w.col = 0 := by
        generalize u.kind = a at he
        generalize v.kind = b at he
        cases a <;> cases b <;> simp [compose] at he
        all_goals subst w; exact ⟨rfl, rfl⟩
      simp only [value, List.map, Option.map, Option.toList, List.sum_cons,
        List.sum_nil, Int.add_zero, weight, change, hw.1, hw.2, h]
      cases u.neg <;> cases v.neg <;> cases w.neg <;> simp [sign] <;> grind
  · simp [h, value]

theorem single_product (x y : Role) (r c : Nat) (u v : Arrow) (hu : u.col < 50000) :
    isum 50000 (fun m => scalar u x r m * scalar v y m c) =
      (if u.row = r ∧ v.col = c ∧ u.col = v.row then sign u.neg * sign v.neg else 0) *
        unitRole u.kind v.kind x y := by
  let f := fun m => scalar u x r m * scalar v y m c
  have e : isum 50000 f = f u.col := by
    rw [← select _ _ hu f]
    apply isum_congr
    intro m _
    by_cases h : u.col = m
    · simp [h]
    · simp [scalar, f, h]
  rw [e]
  simp only [f, scalar, unitRole]
  grind

def layerProduct (a b : List Arrow) (r c : Nat) : Forms :=
  fun x y => isum 50000 (fun m => entry a x r m * entry b y m c)

theorem singleton (t : Test) (r c : Nat) (u v : Arrow) (h : u.col < 50000) :
    value t r c (compose u v).toList = form t (layerProduct [u] [v] r c) := by
  have e : layerProduct [u] [v] r c =
      (fun x y => (if u.row = r ∧ v.col = c ∧ u.col = v.row then
          sign u.neg * sign v.neg else 0) * unitRole u.kind v.kind x y) := by
    funext x y
    simpa [layerProduct, entry] using single_product x y r c u v h
  rw [e, form_scale, specializes]

theorem split_row (u : Arrow) (a b : List Arrow) (r c : Nat) :
    layerProduct (u::a) b r c = (fun x y =>
      layerProduct [u] b r c x y + layerProduct a b r c x y) := by
  funext x y
  simp only [layerProduct, entry, List.map_cons, List.map_nil, List.sum_cons,
    List.sum_nil, Int.add_zero, Int.add_mul, isum_plus]

theorem split_col (a : List Arrow) (v : Arrow) (b : List Arrow) (r c : Nat) :
    layerProduct a (v::b) r c = (fun x y =>
      layerProduct a [v] r c x y + layerProduct a b r c x y) := by
  funext x y
  simp only [layerProduct, entry, List.map_cons, List.map_nil, List.sum_cons,
    List.sum_nil, Int.add_zero, Int.mul_add, isum_plus]

theorem zeros (m : Nat) : isum m (fun _ => 0) = 0 := by
  induction m with
  | zero => rfl
  | succ n ih => simp [isum, ih]

theorem one_row (t : Test) (r c : Nat) (u : Arrow) (b : List Arrow)
    (hu : u.col < 50000) :
    value t r c (b.filterMap (compose u)) = form t (layerProduct [u] b r c) := by
  induction b with
  | nil =>
    have e : layerProduct [u] [] r c = fun _ _ => 0 := by
      funext x y
      simp [layerProduct, entry, zeros]
    rw [e, form_zero]; rfl
  | cons v b ih =>
    have e : (v::b).filterMap (compose u) =
        (compose u v).toList ++ b.filterMap (compose u) := by
      cases h : compose u v <;> simp [h]
    rw [e, append_value, ih, singleton t r c u v hu, split_col [u] v b, form_add]

theorem multiply (t : Test) (r c : Nat) (a b : Layer)
    (hu : ∀ u ∈ a.arrows, u.col < 50000) :
    value t r c (pairs a b) = form t (layerProduct a.arrows b.arrows r c) := by
  unfold pairs
  generalize a.arrows = s at *
  induction s with
  | nil =>
    have e : layerProduct [] b.arrows r c = fun _ _ => 0 := by
      funext x y
      simp [layerProduct, entry, zeros]
    rw [e, form_zero]; rfl
  | cons u s ih =>
    rw [List.flatMap_cons, append_value, ih (by intro w hw; exact hu _ (by simp [hw])),
        one_row t r c u _ (hu u (by simp)), split_row u s _, form_add]

def which (a : Nat) : Option Test :=
  match a/10000 with
  | 1 => some .idY
  | 2 => some .idZ
  | 3 => some .idW
  | 4 => some .idB
  | _ => none

theorem one_id (t : Test) (r c a : Nat) :
    value t r c (identities a).toList =
      if a = r ∧ a = c ∧ which a = some t then -1 else 0 := by
  have e : identities a = (which a).map (fun l => Term.mk l a a true) := by
    unfold which identities
    generalize a/10000 = k
    rcases k with _|_|_|_|_|k <;> rfl
  rw [e]
  cases which a <;> simp [value, weight] <;> grind

theorem identity_sum (t : Test) (r c : Nat) (s : List Nat)
    (hs : s.Pairwise (fun x y => x/100 < y/100)) :
    value t r c (s.filterMap identities) =
      if r = c ∧ which r = some t ∧ r ∈ s then -1 else 0 := by
  induction s with
  | nil => simp [value]
  | cons a s ih =>
    obtain ⟨lt,rest⟩ := List.pairwise_cons.mp hs
    have absent : a ∉ s := by intro h; have := lt a h; omega
    have e : (a::s).filterMap identities =
        (identities a).toList ++ s.filterMap identities := by
      cases h : identities a <;> simp [h]
    rw [e, append_value, one_id, ih rest]
    simp only [List.mem_cons]
    by_cases h : a = r
    · subst a; simp [absent]
    · simp [h, Ne.symm h]

def matrix (b : Book) (d n : Nat) (x : Role) (i j r c : Nat) : Int :=
  entry (readLayer b d n i j).arrows x r c

/-- Ordinary product of the matrices on padded positions and cell codes. -/
def product (b : Book) (d n i j r c : Nat) : Forms := fun x y =>
  isum n (fun k => isum 50000 (fun m =>
    matrix b d n x i k r m * matrix b d n y k j m c))

def target (b : Book) (d n i j r c : Nat) (t : Test) : Int :=
  if i = j ∧ r = c ∧ which r = some t ∧ r ∈ (readLayer b d n i i).cells then 1 else 0

/-- Every verified table satisfies the ordinary matrix equations,
including entries at unused coordinates. -/
theorem equations {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n i j : Nat} (hn : ok n) (hi : i < n) (hj : j < n) (r c : Nat) (t : Test) :
    form t (product b d n i j r c) = target b d n i j r c t := by
  let l := readLayer b d n
  have sa : ∀ k, k < n → ∀ u ∈ (l i k).arrows, u.col < 50000 := by
    intro k hk u hu
    have col := ((allowed v hn hi hk).2.2.2 u hu).2.2.2.1
    exact ((allowed v hn hk hk).2.2.1 _ col).1
  have h := (v n hn i j hi hj).2 t r c
  have pr : product b d n i j r c = (fun x y => isum n (fun k =>
      layerProduct (l i k).arrows (l k j).arrows r c x y)) := rfl
  rw [pr, form_sum t n (fun k => layerProduct (l i k).arrows (l k j).arrows r c)]
  have e := isum_congr (n:=n) (fun k hk => multiply t r c (l i k) (l k j) (sa k hk))
  rw [← e]
  have hh : value t r c ((l i j).cells.filterMap identities) =
      -target b d n i j r c t := by
    rw [identity_sum _ _ _ _ (allowed v hn hi hj).2.1]
    unfold target
    by_cases hij : i = j
    · subst j
      simp only [true_and]
      split <;> rfl
    · simp [hij, (allowed v hn hi hj).1 hij]
  change isum n (fun k => value t r c (pairs (l i k) (l k j))) +
    value t r c ((l i j).cells.filterMap identities) = 0 at h
  omega

#print axioms equations

end ColumnTables
