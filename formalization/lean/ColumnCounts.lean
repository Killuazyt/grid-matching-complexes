import ColumnModels

/-!
The next principal state and the number of surplus summands.
A position is an address. The ordinal of a generator at a given
address has no significance after decoding the name.
-/

namespace ColumnModels
open ThreeColumnData (positions period)
open ThreeRanks (St)

def atPos (s : St) (j : Nat) :=
  place (period s) j (positions s-j-1)

def input (s : St) (j : Nat) := start (family s) (residue s) (atPos s j)
def principal (s : St) (j : Nat) := finish (family s) (residue s) (atPos s j)

def gap (r : Nat) := if r == 1 then 1 else 0

theorem right_move {k j : Nat} (hj : j < (2*k+1)/3 + 2) :
    let r := k%3
    let t := min ((2*k+1)/3+2-j-1) 2
    let w := min ((2*(k+1)+1)/3+2-j-1) 2
    (t < gap r ↔ w < 1) ∧ (t > gap r ↔ w > 1) ∧ (t = gap r ↔ w = 1) := by
  have z : (2*(k+1)+1)/3 = (2*k+1)/3 + (if k%3 = 1 then 0 else 1) := by
    have h : k = 3*(k/3)+k%3 := by omega
    rcases (show k%3 = 0 ∨ k%3 = 1 ∨ k%3 = 2 by omega) with h|h|h <;> simp [h] <;> omega
  simp only [gap, beq_iff_eq, z]
  split <;> omega

theorem A_same {t w : Place} {r g : Nat}
    (l : t.left = w.left) (a : t.right < g ↔ w.right < 1)
    (b : t.right > g ↔ w.right > 1) :
    stateA r g t = stateA r 1 w := by
  simp only [stateA, l, a, b]

theorem B_same {t w : Place} {r g : Nat}
    (l : t.left = w.left) (a : t.right < g ↔ w.right < 1)
    (b : t.right = g ↔ w.right = 1) :
    stateB r g t = stateB r 1 w := by
  simp only [stateB, l, a, b, beq_iff_eq]

theorem next_A {k j : Nat} (hj : j < positions (.A k)) :
    principal (.A k) j = translate 1 (input (.A (k+1)) j) := by
  obtain ⟨a,b,_⟩ := right_move (k:=k) (j:=j) hj
  simp only [principal, finish, input, start, family, residue, Nat.mod_add_mod]
  apply congrArg (translate 1)
  exact A_same rfl a b

theorem next_B {k j : Nat} (hj : j < positions (.B k)) :
    principal (.B k) j = translate 1 (input (.B (k+1)) j) := by
  obtain ⟨a,_,b⟩ := right_move (k:=k) (j:=j) hj
  simp only [principal, finish, input, start, family, residue, Nat.mod_add_mod]
  apply congrArg (translate 1)
  exact B_same rfl a b

theorem next_C {k j : Nat} (hj : j < positions (.C k)) :
    principal (.C k) j = translate 1 (input (.C (k+1)) j) := by
  cases k with
  | zero =>
    have : j = 0 := by simp [positions] at hj; omega
    subst j
    rfl
  | succ k =>
    simp only [principal, finish, input, start, family, residue, atPos, period, positions,
      place, stateC, Nat.mod_add_mod]
    simp only [positions] at hj
    rw [ite_eq_right (by omega : ¬min (k+1+1-j-1) 2 < 0)]
    rw [ite_eq_right (by omega : ¬min (k+1+1+1-j-1) 2 < 1)]
    rfl

/-- The final padded position in the next array never contains a cell. -/
theorem padding (k : Nat) :
    input (.A k) (positions (.A k)-1) = [] ∧
    input (.B k) (positions (.B k)-1) = [] ∧
    input (.C (k+1)) (positions (.C (k+1))-1) = [] := by
  simp [input, family, start, stateA, stateB, stateC, atPos, place, positions]

theorem sizes (k : Nat) :
    let p := positions (.A k)
    let q := positions (.A (k+1))
    p = positions (.B k) ∧ q = positions (.B (k+1)) ∧ p ≤ q ∧ q ≤ p+1 ∧
      positions (.C (k+1)) = positions (.C k) + 1 := by
  simp [positions]
  omega

deriving instance DecidableEq for Face
deriving instance DecidableEq for Cell

def lo (r : Nat) := if r = 0 then 1 else 0

def extraAt (f : Family) (r : Nat) (t : Place) :=
  surplus f r t (finish f r t)

def front (r : Nat) (t : Place) :=
  decide (lo r ≤ t.left ∧ gap r < t.right)

def back (r : Nat) (t : Place) :=
  decide (lo r < t.left ∧ gap r ≤ t.right)

def shortA : Site := [⟨y3,2,3,[]⟩, ⟨y6,2,6,[]⟩]
def pair3 : Site := [⟨y3,2,3,[]⟩, ⟨u3,3,7,[pos y3]⟩]
def pair6 : Site := [⟨y6,2,6,[]⟩, ⟨u6,3,7,[pos y6]⟩]

def shortB (on3 on6 : Bool) : Site :=
  (if on3 then pair3 else []) ++ (if on6 then pair6 else [])

def anchor (r : Nat) := if (r+1)%3 = 0 then 1 else 0

def colorSite (r : Nat) (t : Place) :=
  decide ((r+1+t.residue)%3 ≠ 0 ∧ t.left ≠ anchor r)

def shortC : Site := [⟨extra,2,7,[]⟩]

set_option maxHeartbeats 1000000 in
theorem extraAB : ∀ r l u : Fin 3,
    let t : Place := ⟨l,u,0⟩
    extraAt .A r t = (if front r t then shortA else []) ∧
    extraAt .B r t = shortB (front r t) (back r t) := by
  decide +kernel

set_option maxHeartbeats 1000000 in
theorem extraC : ∀ r l u a : Fin 3,
    let t : Place := ⟨l,u,a⟩
    extraAt .C r t = if colorSite r t then shortC else [] := by
  decide +kernel

def tally (f : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n+1 => tally f n + (if f n then 1 else 0)

theorem tally_congr {n : Nat} {f g : Nat → Bool} (h : ∀ j, j < n → f j = g j) :
    tally f n = tally g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [tally, h n (by omega), ih (by intro j hj; exact h j (by omega))]

def interval (a b j : Nat) := decide (a ≤ j ∧ j < b)

theorem tally_interval (a b n : Nat) :
    tally (interval a b) n = min b n - a := by
  induction n with
  | zero => simp [tally]
  | succ n ih =>
    rw [tally, ih]
    simp only [interval, decide_eq_true_eq]
    split <;> omega

def abPos (k j : Nat) := atPos (.A k) j

theorem atAB (k j : Nat) :
    let r := k%3
    let t := abPos k j
    extraAt .A r t = (if front r t then shortA else []) ∧
    extraAt .B r t = shortB (front r t) (back r t) := by
  let n := positions (.A k)
  simpa only [abPos, atPos, place, period, Nat.mod_one] using
    extraAB ⟨k%3,by omega⟩ ⟨min j 2, by omega⟩ ⟨min (n-j-1) 2,by omega⟩

theorem ab_end (k : Nat) :
    let n := positions (.A k)
    let r := k%3
    1 + gap r ≤ n ∧ n-1-gap r-lo r = ThreeRanks.s k := by
  simp only [gap, lo, positions, ThreeRanks.s, beq_iff_eq]
  have : k = 3*(k/3)+k%3 := by omega
  rcases (show k%3 = 0 ∨ k%3 = 1 ∨ k%3 = 2 by omega) with h|h|h <;> simp [h] <;> omega

theorem counted_AB (k : Nat) :
    let n := positions (.A k)
    let r := k%3
    tally (fun j => front r (abPos k j)) n = ThreeRanks.s k ∧
    tally (fun j => back r (abPos k j)) n = ThreeRanks.s k := by
  let n := positions (.A k)
  let r := k%3
  have f : (fun j => front r (abPos k j)) = interval (lo r) (n-1-gap r) := by
    funext j
    simp only [front, abPos, atPos, place, interval, gap, lo, n, beq_iff_eq]
    congr 1
    apply propext
    (repeat' split) <;> omega
  have b : ∀ j, j < n → back r (abPos k j) = interval (lo r+1) (n-gap r) j := by
    intro j hj
    unfold n at hj
    simp only [back, abPos, atPos, place, interval, gap, lo, n, beq_iff_eq]
    congr 1
    apply propext
    (repeat' split) <;> omega
  have e := (ab_end k).2
  change n-1-gap r-lo r = _ at e
  dsimp only
  rw [f, tally_congr b, tally_interval, tally_interval]
  omega

theorem atC (k j : Nat) :
    let r := (k+1)%3
    let t := atPos (.C (k+1)) j
    extraAt .C r t = if colorSite r t then shortC else [] := by
  let n := positions (.C (k+1))
  exact extraC ⟨(k+1)%3,by omega⟩ ⟨min j 2,by omega⟩
    ⟨min (n-j-1) 2,by omega⟩ ⟨j%3,by omega⟩

def nonMiddle (k j : Nat) := decide ((k%3+1+j%3)%3 ≠ 0)

theorem three (k j : Nat) :
    tally (nonMiddle k) (j+3) = tally (nonMiddle k) j + 2 := by
  have a : ((k%3 + 1 + (j+1)%3)%3) = (((k%3 + 1 + j%3)%3+1)%3) := by omega
  have b : ((k%3 + 1 + (j+2)%3)%3) = (((k%3 + 1 + j%3)%3+2)%3) := by omega
  rw [tally, tally, tally]
  simp only [nonMiddle, decide_eq_true_eq, a, b]
  have lim : (k%3+1+j%3)%3 < 3 := by omega
  generalize (k%3+1+j%3)%3 = u at lim ⊢
  rcases (show u = 0 ∨ u = 1 ∨ u = 2 by omega) with h|h|h <;> subst u <;> simp <;> omega

theorem color_count (k : Nat) :
    tally (nonMiddle k) (k+1) = ThreeRanks.c k + 1 := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    match k with
    | 0 | 1 | 2 => decide
    | m+3 =>
      have e : nonMiddle (m+3) = nonMiddle m := by funext j; simp [nonMiddle]
      rw [e, three m (m+1), ih m (by omega)]
      unfold ThreeRanks.c
      omega

def omitSite (f : Nat → Bool) (a j : Nat) := f j && decide (j ≠ a)

theorem removed (f : Nat → Bool) (a : Nat) (ha : f a = true) (n : Nat) :
    tally (omitSite f a) n + (if a < n then 1 else 0) = tally f n := by
  induction n with
  | zero => simp [tally]
  | succ n ih =>
    rw [tally, tally]
    simp only [omitSite, Bool.and_eq_true, decide_eq_true_eq] at *
    by_cases h : n = a
    · subst n; simp [ha] at *; omega
    · simp only [h, ne_eq, not_false_eq_true, and_true]
      split at ih <;> (repeat' split) <;> omega

theorem counted_C (k : Nat) :
    let s := St.C (k+1)
    tally (fun j => colorSite ((k+1)%3) (atPos s j)) (positions s) =
      ThreeRanks.c (k+1) := by
  let a := anchor ((k+1)%3)
  have ha : a < k+1+1 ∧ nonMiddle (k+1) a = true := by
    simp only [nonMiddle, a, anchor, decide_eq_true_eq]
    rcases (show (k+1)%3 = 0 ∨ (k+1)%3 = 1 ∨ (k+1)%3 = 2 by omega)
      with h|h|h <;> simp [h]
  have same : (fun j => colorSite ((k+1)%3) (atPos (.C (k+1)) j)) =
      omitSite (nonMiddle (k+1)) a := by
    funext j
    apply Bool.eq_iff_iff.mpr
    simp only [colorSite, atPos, period, place, omitSite, nonMiddle, Bool.and_eq_true,
      decide_eq_true_eq]
    apply Iff.trans decide_eq_true_iff
    unfold a anchor
    split <;> omega
  have e := removed (nonMiddle (k+1)) a ha.2 (k+1+1)
  rw [ite_eq_left ha.1, color_count] at e
  dsimp only
  rw [same]
  exact Nat.add_right_cancel e

/-- Read the output object. The six single cases use Z, and the others B. -/
def output (s : St) (j : Nat) : Site :=
  let f := family s
  model f (residue s) (atPos s j) (if splitFamily f then .result else .reduced)

theorem outputA {k j : Nat} (hj : j < positions (.A k)) :
    output (.A k) j = translate 1 (input (.A (k+1)) j) ++
      if front (k%3) (abPos k j) then shortA else [] := by
  rw [← next_A hj, ← (atAB k j).1]
  rfl

theorem outputB {k j : Nat} (hj : j < positions (.B k)) :
    output (.B k) j = translate 1 (input (.B (k+1)) j) ++
      shortB (front (k%3) (abPos k j)) (back (k%3) (abPos k j)) := by
  rw [← next_B hj, ← (atAB k j).2]
  rfl

theorem outputC {k j : Nat} (hj : j < positions (.C (k+1))) :
    output (.C (k+1)) j = translate 1 (input (.C (k+2)) j) ++
      if colorSite ((k+1)%3) (atPos (.C (k+1)) j) then shortC else [] := by
  rw [← next_C hj, ← atC k j]
  rfl

theorem special_outputs :
    output .J 0 = input (.A 0) 0 ∧
    output .U 0 = input .D 0 ++ [⟨extra,1,6,[]⟩] ∧
    output .D 0 = translate 2 (input .E 0) ∧
    output .E 0 = input .G 0 ++ [⟨extra,1,3,[]⟩] ∧
    output .G 0 = translate 1 (input (.B 0) 0) ++ [⟨y,2,3,[]⟩, ⟨u,3,7,[pos y]⟩] ∧
    output (.C 0) 0 = translate 1 (input (.C 1) 0) := by
  exact ⟨rfl,rfl,rfl,rfl,rfl,rfl⟩

#print axioms outputA
#print axioms outputB
#print axioms outputC
#print axioms counted_AB
#print axioms counted_C
#print axioms special_outputs

end ColumnModels
