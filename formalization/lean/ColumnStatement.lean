import ThreeColumnData
import ColumnEquations
import ThreeRanks

/-!
Apply the fifteen universal table checks at the precise indices of
the manuscript. The names of the input states are those of ThreeRanks.
The closed proof of Evidence is built by the optional kernel replay.
-/

namespace ThreeColumnData
open ThreeRanks (St)
open ColumnTables

def choose (k : Nat) (x y z : Book) : Book :=
  if k%3 = 0 then x else if k%3 = 1 then y else z

def tables : St → Book
  | .J => SingleJ7.book
  | .U => SingleJ3.book
  | .D => SingleD.book
  | .E => SingleE.book
  | .G => SingleG.book
  | .A k => choose k A0.book A1.book A2.book
  | .B k => choose k B0.book B1.book B2.book
  | .C 0 => SingleC0.book
  | .C (k+1) => choose (k+1) C0.book C1.book C2.book

def period : St → Nat
  | .C (_+1) => 3
  | _ => 1

def positions : St → Nat
  | .A k | .B k => (2*k+1)/3 + 2
  | .C k => k+1
  | _ => 1

abbrev Once (b : Book) := Verified b 1 (fun n => n = 1)
abbrev From (b : Book) (m : Nat) := Verified b 1 (fun n => m ≤ n)
abbrev Path (b : Book) (r : Nat) := Verified b 3 (fun n => 2 ≤ n ∧ n%3 = (r+1)%3)

structure Evidence : Prop where
  singleJ7 : Once SingleJ7.book
  singleJ3 : Once SingleJ3.book
  singleD : Once SingleD.book
  singleE : Once SingleE.book
  singleG : Once SingleG.book
  singleC : Once SingleC0.book
  a0 : From A0.book 2
  a1 : From A1.book 3
  a2 : From A2.book 3
  b0 : From B0.book 2
  b1 : From B1.book 3
  b2 : From B2.book 3
  c0 : Path C0.book 0
  c1 : Path C1.book 1
  c2 : Path C2.book 2

/-- Restrict a universal statement to the one size required by a state. -/
theorem here {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n : Nat} (h : ok n) : Verified b d (fun m => m = n) := by
  intro m e
  subst m
  exact v n h

theorem regular {x y z : Book} (a : From x 2) (b : From y 3) (c : From z 3) (k : Nat) :
    Verified (choose k x y z) 1 (fun n => n = (2*k+1)/3 + 2) := by
  unfold choose
  split
  · exact here a (by omega)
  split
  · exact here b (by omega)
  · exact here c (by omega)

theorem paths {x y z : Book} (a : Path x 0) (b : Path y 1) (c : Path z 2)
    (k : Nat) (hk : 0 < k) :
    Verified (choose k x y z) 3 (fun n => n = k+1) := by
  unfold choose
  split
  · exact here a (by constructor <;> omega)
  split
  · exact here b (by constructor <;> omega)
  · exact here c (by constructor <;> omega)

theorem specialize (h : Evidence) (s : St) :
    Verified (tables s) (period s) (fun n => n = positions s) := by
  cases s with
  | J => exact h.singleJ7
  | U => exact h.singleJ3
  | A k => exact regular h.a0 h.a1 h.a2 k
  | B k => exact regular h.b0 h.b1 h.b2 k
  | D => exact h.singleD
  | E => exact h.singleE
  | G => exact h.singleG
  | C k =>
    cases k with
    | zero => exact h.singleC
    | succ k => exact paths h.c0 h.c1 h.c2 _ (by omega)

def AllEquations : Prop :=
  ∀ (s : St) (i j : Nat), i < positions s → j < positions s →
    typed (tables s) (period s) (positions s) i j = true ∧
    ∀ r c t, form t (product (tables s) (period s) (positions s) i j r c) =
      target (tables s) (period s) (positions s) i j r c t

theorem at_states (h : Evidence) : AllEquations := by
  intro s i j hi hj
  have v := specialize h s
  exact ⟨(v _ rfl i j hi hj).1, equations v rfl hi hj⟩

#print axioms at_states

end ThreeColumnData
