import ColumnRestriction

/-!
Act on integer vectors, extended by zero at all padded addresses.
The matrix letters act on the same ambient type. Each has support
in its declared codomain. On the source object for an identity,
the padded projection is the ordinary identity.
-/

namespace ColumnActions
open MarkedGap (isum isum_congr)
open ColumnTables
open ThreeColumnData (tables period positions Evidence specialize)
open ThreeRanks (St)

structure Vec where
  val : Nat → Nat → Int

instance : Zero Vec := ⟨⟨fun _ _ => 0⟩⟩
instance : Add Vec := ⟨fun x y => ⟨fun i r => x.val i r + y.val i r⟩⟩
instance : Neg Vec := ⟨fun x => ⟨fun i r => -x.val i r⟩⟩

theorem ext {x y : Vec} (h : ∀ i r, x.val i r = y.val i r) : x = y := by
  cases x
  cases y
  exact congrArg Vec.mk (funext fun i => funext fun r => h i r)

@[simp] theorem val_zero (i r : Nat) : (0 : Vec).val i r = 0 := rfl
@[simp] theorem val_add (x y : Vec) (i r : Nat) :
    (x + y).val i r = x.val i r + y.val i r := rfl
@[simp] theorem val_neg (x : Vec) (i r : Nat) : (-x).val i r = -x.val i r := rfl

abbrev Arr := Nat → Nat → Nat → Nat → Int

def sum (n : Nat) (f : Nat → Nat → Int) :=
  isum n (fun k => isum 50000 (f k))

theorem sum_ext {n : Nat} {f g : Nat → Nat → Int}
    (h : ∀ i r, i < n → r < 50000 → f i r = g i r) : sum n f = sum n g :=
  isum_congr fun i hi => isum_congr fun r hr => h i r hi hr

theorem times_sum (n : Nat) (x : Int) (f : Nat → Int) :
    x * isum n f = isum n (fun k => x * f k) := by
  induction n with
  | zero => simp [isum]
  | succ n ih => simp [isum, Int.mul_add, ih]

theorem sum_times (n : Nat) (f : Nat → Int) (x : Int) :
    (isum n f) * x = isum n (fun k => f k * x) := by
  induction n with
  | zero => simp [isum]
  | succ n ih => simp [isum, Int.add_mul, ih]

theorem exchange (n : Nat) (f : Nat → Nat → Nat → Nat → Int) :
    sum n (fun k m => sum n (f k m)) =
      sum n (fun j c => sum n (fun k m => f k m j c)) := by
  unfold sum
  simp only [isum_comm 50000 n (fun m j => isum 50000 (fun c => f _ m j c))]
  rw [isum_comm]
  apply isum_congr
  intro j _
  symm
  rw [isum_comm]
  apply isum_congr
  intro k _
  rw [isum_comm]

def act (n : Nat) (P : Arr) (v : Vec) : Vec :=
  ⟨fun i r => if i < n then sum n (fun j c => P i j r c * v.val j c) else 0⟩

def compose (n : Nat) (P Q : Arr) : Arr := fun i j r c =>
  sum n (fun k m => P i k r m * Q k j m c)

theorem action (n : Nat) (P Q : Arr) (v : Vec) :
    act n P (act n Q v) = act n (compose n P Q) v := by
  apply ext
  intro i r
  by_cases hi : i < n
  · simp only [act, hi, ite_true]
    refine Eq.trans (b := sum n (fun k m => sum n (fun j c =>
      P i k r m * Q k j m c * v.val j c))) ?_ ?_
    · apply sum_ext
      intro k m hk _
      simp only [hk, ite_true, sum, times_sum, Int.mul_assoc]
    · rw [exchange]
      simp only [compose, sum, sum_times]
  · simp [act, hi]

theorem act_sum (n : Nat) (P : Arr) (v w : Vec) :
    act n P (v + w) = act n P v + act n P w := by
  apply ext
  intro i r
  simp only [val_add, act, Int.mul_add, sum, isum_plus]
  split <;> simp

theorem act_zero (n : Nat) (P : Arr) : act n P 0 = 0 := by
  apply ext
  intro i r
  simp [act, sum, zeros]

theorem act_neg (n : Nat) (P : Arr) (v : Vec) : act n P (-v) = -act n P v := by
  have e : -v + v = 0 := by apply ext; intros; simp; omega
  have a := act_sum n P (-v) v
  rw [e, act_zero] at a
  apply ext
  intro i r
  have h := congrArg (fun w => w.val i r) a
  simp only [val_zero, val_add] at h
  rw [val_neg]
  omega

abbrev cell (s : St) (i : Nat) := (readLayer (tables s) (period s) (positions s) i i).cells

def Live (s : St) (o i r : Nat) := i < positions s ∧ r ∈ cell s i ∧ r/10000 = o

def Level (s : St) (o U : Nat) (v : Vec) :=
  ∀ i r, v.val i r ≠ 0 → Live s o i r ∧ inside U r

def maps (s : St) (x : Role) (v : Vec) :=
  act (positions s) (matrix (tables s) (period s) (positions s) x) v

theorem apply_maps (s : St) (v : Vec) (x y : Role) (i r : Nat) :
    (maps s x (maps s y v)).val i r =
    if i < positions s then sum (positions s) (fun j c =>
        (product (tables s) (period s) (positions s) i j r c) x y * v.val j c) else 0 := by
  unfold maps
  rw [action]
  rfl

theorem maps_level (h : Evidence) {s : St} {x : Role} {v : Vec} {U : Nat}
    (hv : Level s (domain x) U v) : Level s (codomain x) U (maps s x v) := by
  intro i r hr
  apply Classical.byContradiction
  intro hn
  apply hr
  simp only [maps, act]
  split
  · next hi =>
    rw [← zeros (positions s)]
    apply isum_congr
    intro j hj
    rw [← zeros 50000]
    apply isum_congr
    intro c _
    by_cases ht : v.val j c = 0
    · simp [ht]
    by_cases hz : matrix (tables s) (period s) (positions s) x i j r c = 0
    · simp [hz]
    obtain ⟨out,_,live,_,mask,_⟩ := supported (specialize h s) rfl hi hj hz
    exact (hn ⟨⟨hi,live,out⟩,inside_mask mask (hv j c ht).2⟩).elim
  · rfl

theorem sum_form (t : Test) (n : Nat) (f : Nat → Nat → Forms) (v : Vec) :
    form t (fun x y => sum n (fun j c => f j c x y * v.val j c)) =
      sum n (fun j c => form t (f j c) * v.val j c) := by
  unfold sum
  rw [form_sum t n (fun j x y => isum 50000 (fun c => f j c x y * v.val j c))]
  apply isum_congr
  intro j _
  rw [form_sum t 50000 (fun c x y => f j c x y * v.val j c)]
  apply isum_congr
  intro c _
  simp only [Int.mul_comm _ (v.val j c), form_scale]

def IdOn (t : Test) (o : Nat) : Prop :=
  match t with
  | .idY => o = 1
  | .idZ => o = 2
  | .idW => o = 3
  | .idB => o = 4
  | _ => False

instance (t : Test) (o : Nat) : Decidable (IdOn t o) := by
  unfold IdOn; cases t <;> infer_instance

theorem which_eq (t : Test) (r : Nat) : which r = some t ↔ IdOn t (r/10000) := by
  unfold which
  generalize r/10000 = n
  rcases n with _|_|_|_|_|n <;> cases t <;> simp [IdOn]

theorem result (h : Evidence) (s : St) (v : Vec) (i r : Nat) (t : Test) :
    form t (fun x y => (maps s x (maps s y v)).val i r) =
      if i < positions s ∧ r ∈ cell s i ∧ IdOn t (r/10000) then v.val i r else 0 := by
  by_cases hi : i < positions s
  · simp only [apply_maps, hi, ite_true, true_and]
    let P := fun j c => product (tables s) (period s) (positions s) i j r c
    rw [sum_form t _ P]
    have e : sum (positions s) (fun j c => form t (P j c) * v.val j c) =
        sum (positions s) (fun j c =>
          target (tables s) (period s) (positions s) i j r c t * v.val j c) := by
      apply sum_ext
      intro j c hj _
      rw [show form t (P j c) = _ from equations (specialize h s) rfl hi hj r c t]
    rw [e]
    by_cases ht : r ∈ cell s i ∧ IdOn t (r/10000)
    · rw [ite_eq_left ht]
      have hr := ((allowed (specialize h s) rfl hi hi).2.2.1 r ht.1).1
      have one := select i _ hi (fun j =>
        isum 50000 (fun c => (if r = c then 1 else 0) * v.val j c))
      refine Eq.trans ?_ (one.trans (select r _ hr (v.val i)))
      apply isum_congr
      intro j _
      unfold cell at ht
      by_cases a : i = j
      · subst j; simp [target, which_eq, ht.2, ht.1]
      · simp [target, a, zeros]
    · rw [ite_eq_right ht]
      have nh : ¬ (IdOn t (r/10000) ∧ r ∈ cell s i) := by grind
      unfold cell at nh
      simp [sum, target, which_eq, nh, zeros]
  · simp [hi, apply_maps, form_zero]

theorem result_on (h : Evidence) {s : St} {o U : Nat} {v : Vec} (hv : Level s o U v)
    (i r : Nat) (t : Test) (ht : IdOn t o) :
    form t (fun x y => (maps s x (maps s y v)).val i r) = v.val i r := by
  rw [result h]
  split
  · rfl
  · next hn =>
    by_cases e : v.val i r = 0
    · exact e.symm
    obtain ⟨hi,hr,eq⟩ := (hv i r e).1
    exact (hn ⟨hi,hr,eq.symm ▸ ht⟩).elim

theorem result_zero (h : Evidence) (s : St) (v : Vec) (i r : Nat) (t : Test)
    (ht : ∀ o, ¬IdOn t o) :
    form t (fun x y => (maps s x (maps s y v)).val i r) = 0 := by
  simp [result h, ht]

open Role

abbrev A (s : St) := maps s

theorem preserve_sum (s : St) (x : Role) (u v : Vec) :
    A s x (u + v) = A s x u + A s x v := act_sum ..

theorem preserve_neg (s : St) (x : Role) (u : Vec) :
    A s x (-u) = -A s x u := act_neg ..

theorem preserve_zero (s : St) (x : Role) : A s x 0 = 0 := act_zero ..

structure Identities (s : St) : Prop where
  y2 : ∀ v, A s Y (A s Y v) = 0
  z2 : ∀ v, A s Z (A s Z v) = 0
  w2 : ∀ v, A s W (A s W v) = 0
  b2 : ∀ v, A s B (A s B v) = 0
  dJ : ∀ v, A s Y (A s J v) = A s J (A s Z v)
  dQ : ∀ v, A s Z (A s Q v) = A s Q (A s Y v)
  dM : ∀ v, A s W (A s M v) = A s M (A s B v)
  dI : ∀ v, A s B (A s I v) = A s I (A s W v)
  KJ : ∀ v, A s K (A s J v) = 0
  QK : ∀ v, A s Q (A s K v) = 0
  KK : ∀ v, A s K (A s K v) = 0
  QJ : ∀ {v U}, Level s 2 U v → A s Q (A s J v) = v
  IM : ∀ {v U}, Level s 4 U v → A s I (A s M v) = v
  MI : ∀ {v U}, Level s 3 U v → A s M (A s I v) = v
  deform : ∀ {v U}, Level s 1 U v →
    A s J (A s Q v) + A s Y (A s K v) + A s K (A s Y v) = v

theorem identities (h : Evidence) (s : St) : Identities s := by
  constructor
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .yy (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .zz (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .ww (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .bb (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .dJ (by simp [IdOn])
    simpa only [A, form, Int.sub_eq_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .dQ (by simp [IdOn])
    simpa only [A, form, Int.sub_eq_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .dM (by simp [IdOn])
    simpa only [A, form, Int.sub_eq_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .dI (by simp [IdOn])
    simpa only [A, form, Int.sub_eq_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .kj (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .qk (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v; apply ext; intro i r
    have e := result_zero h s v i r .kk (by simp [IdOn])
    simpa only [A, form, val_zero] using e
  · intro v U hv; apply ext; intro i r
    exact result_on h hv i r .idZ rfl
  · intro v U hv; apply ext; intro i r
    exact result_on h hv i r .idB rfl
  · intro v U hv; apply ext; intro i r
    exact result_on h hv i r .idW rfl
  · intro v U hv; apply ext; intro i r
    exact result_on h hv i r .idY rfl

#print axioms identities

end ColumnActions
