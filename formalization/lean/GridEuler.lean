import Std

/-!
A direct signed enumeration of matchings of the open 3 × n grid.
Each column records all five potential edges owned by that column.
The boundary condition excludes the three right edges of the last column.
Only Lean's standard library is used.
-/

namespace GridEuler

structure Mask where
  top : Bool
  middle : Bool
  bottom : Bool
  deriving DecidableEq, Repr

structure Column where
  right : Mask
  upper : Bool
  lower : Bool
  deriving DecidableEq, Repr

abbrev Word := List Column

def empty : Mask := ⟨false, false, false⟩

def masks : List Mask :=
  [empty, ⟨true,false,false⟩, ⟨false,true,false⟩, ⟨false,false,true⟩,
   ⟨true,true,false⟩, ⟨true,false,true⟩, ⟨false,true,true⟩, ⟨true,true,true⟩]

def choices (t : Mask) : List Column :=
  [⟨t,false,false⟩, ⟨t,true,false⟩, ⟨t,false,true⟩, ⟨t,true,true⟩]

def alphabet := masks.flatMap choices

/-- All subsets of the potential edges, including illegal ones. -/
def words : Nat → List Word
  | 0 => [[]]
  | n+1 => alphabet.flatMap fun c => (words n).map (List.cons c)

theorem allColumns (c : Column) : c ∈ alphabet := by
  rcases c with ⟨⟨a,b,c⟩,d,e⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

theorem alphabet_nodup : alphabet.Nodup := by decide

theorem words_spec (w : Word) (n : Nat) : w ∈ words n ↔ w.length = n := by
  induction n generalizing w with
  | zero => simp [words]
  | succ n ih =>
    cases w with
    | nil => simp [words]
    | cons c cs => simp [words, List.mem_flatMap, List.mem_map, ih, allColumns]

private theorem extend_nodup (cs : List Column) (tail : List Word)
    (ha : cs.Nodup) (ht : tail.Nodup) :
    (cs.flatMap fun c => tail.map (List.cons c)).Nodup := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    obtain ⟨h,hn⟩ := List.nodup_cons.mp ha
    rw [List.flatMap_cons, List.nodup_append]
    refine ⟨List.Pairwise.map (List.cons c) ?_ ht, ih hn, ?_⟩
    · intro a b hab hab'
      exact hab (List.cons.inj hab').2
    · intro a ha b hb he
      obtain ⟨u,_,rfl⟩ := List.mem_map.mp ha
      obtain ⟨d,hd,hb'⟩ := List.mem_flatMap.mp hb
      obtain ⟨v,_,rfl⟩ := List.mem_map.mp hb'
      exact h ((List.cons.inj he).1.symm ▸ hd)

theorem words_nodup (n : Nat) : (words n).Nodup := by
  induction n with
  | zero => simp [words]
  | succ n ih => exact extend_nodup alphabet _ alphabet_nodup ih

/-- Incoming horizontals, outgoing horizontals, and the two verticals
give the three vertex degrees. The middle row meets both verticals. -/
def fits (left : Mask) (c : Column) : Bool :=
  decide (left.top.toNat + c.right.top.toNat + c.upper.toNat ≤ 1 ∧
    left.middle.toNat + c.right.middle.toNat + c.upper.toNat + c.lower.toNat ≤ 1 ∧
    left.bottom.toNat + c.right.bottom.toNat + c.lower.toNat ≤ 1)

def allowed : Mask → Word → Bool
  | s, [] => decide (s = empty)
  | s, c :: w => fits s c && allowed c.right w

def matchings (n : Nat) : List Word := (words n).filter (allowed empty)

theorem matchings_spec (w : Word) (n : Nat) :
    w ∈ matchings n ↔ w.length = n ∧ allowed empty w = true := by
  simp [matchings, words_spec]

theorem matchings_nodup (n : Nat) : (matchings n).Nodup :=
  List.Pairwise.filter _ (words_nodup n)

def owned (c : Column) : Nat :=
  c.right.top.toNat + c.right.middle.toNat + c.right.bottom.toNat +
  c.upper.toNat + c.lower.toNat

def size : Word → Nat
  | [] => 0
  | c :: w => owned c + size w

/-- A k-edge face has dimension k-1, including the empty face. -/
def reducedEuler (n : Nat) : Int :=
  ((matchings n).map fun w => -((-1 : Int) ^ size w)).sum

def term (s : Mask) (w : Word) : Int :=
  if allowed s w then (-1 : Int) ^ (w.length + size w) else 0

def total (n : Nat) (s : Mask) : Int := ((words n).map (term s)).sum

private theorem mul_sum {α : Type} (x : Int) (l : List α) (f : α → Int) :
    (l.map fun a => x * f a).sum = x * (l.map f).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons, List.sum_cons, ih, Int.mul_add]

private theorem sum_blocks {α β : Type} (l : List α) (g : α → List β) (f : β → Int) :
    ((l.flatMap g).map f).sum = (l.map fun a => ((g a).map f).sum).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.flatMap_cons, List.map_append, List.sum_append, ih,
      List.map_cons, List.sum_cons]

private theorem sum_filtered (l : List Word) :
    (l.map (term empty)).sum = ((l.filter (allowed empty)).map (term empty)).sum := by
  induction l with
  | nil => simp
  | cons w l ih =>
    cases h : allowed empty w with
    | false => simpa [term, h] using ih
    | true => simp only [List.filter_cons, h, ite_true, List.map_cons, List.sum_cons, ih]

theorem normalized (n : Nat) :
    total n empty = -((-1 : Int) ^ n) * reducedEuler n := by
  unfold total
  rw [sum_filtered]
  change ((matchings n).map _).sum = _
  unfold reducedEuler
  rw [← mul_sum]
  apply congrArg List.sum
  apply List.map_congr_left
  intro w hw
  obtain ⟨hl,ha⟩ := (matchings_spec w n).mp hw
  simp [term, ha, hl, Int.pow_add, Int.neg_mul_neg]

def weight (s : Mask) (c : Column) : Int :=
  if fits s c then (-1 : Int) ^ (1 + owned c) else 0

theorem term_cons (s : Mask) (c : Column) (w : Word) :
    term s (c :: w) = weight s c * term c.right w := by
  have h : (c :: w).length + size (c :: w) =
      (1 + owned c) + (w.length + size w) := by
    rw [List.length_cons, size]
    omega
  unfold term weight
  rw [h, Int.pow_add]
  cases hf : fits s c <;> cases ha : allowed c.right w <;> simp [allowed, hf, ha]

def transfer (s t : Mask) : Int := ((choices t).map (weight s)).sum

private theorem step_block (n : Nat) (s : Mask) (c : Column) :
    (((words n).map (List.cons c)).map (term s)).sum =
    weight s c * total n c.right := by
  simp only [List.map_map, Function.comp_def, term_cons, mul_sum, total]

private theorem column_group (s t : Mask) (v : Mask → Int) :
    ((choices t).map fun c => weight s c * v c.right).sum =
    transfer s t * v t := by
  simp only [transfer, choices, List.map_cons, List.map_nil, List.sum_cons,
    List.sum_nil, Int.add_mul, Int.zero_mul]

theorem recurrence (n : Nat) (s : Mask) :
    total (n+1) s = (masks.map fun t => transfer s t * total n t).sum := by
  unfold total
  rw [words, sum_blocks]
  simp only [step_block]
  rw [alphabet, sum_blocks]
  exact congrArg List.sum (List.map_congr_left fun t _ => column_group s t (total n))

/-- Coordinates are per mask. Reflection identifies top with bottom.
Reversal introduces a sign for each bit of the exposed mask. -/
structure Six where
  a : Int
  b : Int
  c : Int
  d : Int
  e : Int
  f : Int
  deriving DecidableEq, Repr

def readBack (v : Six) : Mask → Int
  | ⟨false,false,false⟩ => v.a
  | ⟨true,false,false⟩ | ⟨false,false,true⟩ => -v.b
  | ⟨false,true,false⟩ => -v.c
  | ⟨true,true,false⟩ | ⟨false,true,true⟩ => v.d
  | ⟨true,false,true⟩ => v.e
  | ⟨true,true,true⟩ => -v.f

def step (v : Six) : Six :=
  ⟨v.a - v.c - 2*v.d - v.e - v.f,
   v.b + v.c + v.d,
   v.a + 2*v.b + v.e,
   -v.a - v.b,
   -v.a - v.c,
   v.a⟩

def states : Nat → Six
  | 0 => ⟨1, 0, 0, 0, 0, 0⟩
  | n+1 => step (states n)

set_option maxHeartbeats 2000000 in
theorem compress (v : Six) (s : Mask) :
    (masks.map fun t => transfer s t * readBack v t).sum = readBack (step v) s := by
  rcases s with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;>
    simp [masks, empty, transfer, choices, weight, fits, owned, readBack, step, Int.pow_succ] <;>
    omega

theorem six_state (n : Nat) (s : Mask) :
    total n s = readBack (states n) s := by
  induction n generalizing s with
  | zero =>
    rcases s with ⟨a,b,c⟩
    cases a <;> cases b <;> cases c <;> decide
  | succ n ih =>
    rw [recurrence, states, ← compress]
    simp only [ih]

theorem signed_euler (n : Nat) :
    -((-1 : Int) ^ n) * reducedEuler n = (states n).a := by
  rw [← normalized, six_state]
  rfl

theorem length_seventeen : reducedEuler 17 = -320 := by
  have h := signed_euler 17
  have u : -((-1 : Int) ^ 17) = 1 := by decide
  have v : (states 17).a = -320 := by decide +kernel
  rw [u, Int.one_mul, v] at h
  exact h

theorem sign_contradiction (multiplicity : Nat) :
    reducedEuler 17 ≠ (multiplicity : Int) := by
  rw [length_seventeen]
  omega

theorem first_sign_obstruction (n : Nat) (h : n < 17) :
    0 < -((-1 : Int) ^ n) * reducedEuler n := by
  rw [signed_euler]
  have hn : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 ∨ n = 7 ∨ n = 8 ∨
      n = 9 ∨ n = 10 ∨ n = 11 ∨ n = 12 ∨ n = 13 ∨ n = 14 ∨ n = 15 ∨ n = 16 := by omega
  rcases hn with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl |
    rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel

#print axioms matchings_spec
#print axioms matchings_nodup
#print axioms signed_euler
#print axioms length_seventeen
#print axioms sign_contradiction
#print axioms first_sign_obstruction

end GridEuler
