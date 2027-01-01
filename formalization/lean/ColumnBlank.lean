import ColumnCounts
import ColumnGrading

/-!
A blank new column has no horizontal or vertical edges. Thus the
full input with labels forgotten is isomorphic to level zero of Y.
The direct retraction sends the latter to level zero of Z, where
there is at most one generator per position, all in one degree.
This module checks the addresses and signed rows used for the two
identifications, uniformly at every input parameter.
-/

namespace ColumnBlank
open ThreeColumnData (positions tables period choose)
open ColumnTables ColumnActions
open ThreeRanks (St endRank deg)
open ColumnModels (Family family residue stride stride_ok atPos gap lo Place)
open ConeCodes (row Signal layer)
open MarkedGap (Pattern pattern cap)

/-- Record the diagonal pattern at the row position. -/
def diag (d : Nat) (w : Pattern) : Pattern :=
  match w.order with
  | .eq => w
  | .lt => ⟨.eq,w.left,0,cap d (w.middle+1+w.right)⟩
  | .gt => ⟨.eq,cap d (w.left+1+w.middle),0,w.right⟩

theorem join_cap {d : Nat} (hd : d = 1 ∨ d = 3) (x y : Nat) :
    cap d (cap d x + 1 + cap d y) = cap d (x+1+y) := by
  rcases hd with rfl|rfl <;> simp only [cap] <;> (repeat' split) <;> omega

theorem at_diag {d n i j : Nat} (hd : d = 1 ∨ d = 3) (hi : i < n) (hj : j < n) :
    diag d (pattern d n i j) = pattern d n i i := by
  simp only [pattern, Nat.lt_irrefl, ↓reduceIte]
  split
  · simp only [diag, join_cap hd, show j-i-1+1+(n-j-1) = n-i-1 by omega]
  split
  · rfl
  · simp only [diag, join_cap hd, show j+1+(i-j-1) = i by omega]

/-- Type and degree of an X code survive the move to Y at mask 0. -/
def blank (x : Nat) := 10000 + 10*(x/10)

def original (d : Layer) (y : Nat) :=
  d.cells.find? (fun x => x/10000 == 0 && blank x == y)

def singles : Family → Option Nat
  | .J7 => some 20300
  | .J3 => some 20400
  | .E => some 20500
  | .G => some 20810
  | _ => none

def wanted (f : Family) (r : Nat) (t : Place) : List Nat :=
  match f with
  | .A | .B => if lo r ≤ t.left ∧ gap r ≤ t.right then [20510] else []
  | _ => (singles f).toList

def fromX (l : Layer) := l.cells.filter fun x => x/10000 == 0
def atZero (l : Layer) (o : Nat) :=
  l.cells.filter fun x => x/10000 == o && x%10 == 0

def push (t : Signal) : Signal := (blank t.1,t.2)
def clear (t : Signal) := t.1 % 10 == 0

def check (f : Family) (r : Nat) (t : Place) (d l : Layer) :=
  ((fromX d).map blank == atZero d 1) &&
  (fromX d).all (fun x => original d (blank x) == some x) &&
  (atZero d 2 == wanted f r t) &&
  (fromX d).all (fun x => ((row l .X x).map push).isPerm
    ((row l .Y (blank x)).filter clear))

structure Match (f : Family) (r : Nat) (t : Place) (d l : Layer) : Prop where
  one : (fromX d).map blank = atZero d 1
  unique : ∀ x ∈ fromX d, original d (blank x) = some x
  two : atZero d 2 = wanted f r t
  wires : ∀ x ∈ fromX d, ((row l .X x).map push).Perm ((row l .Y (blank x)).filter clear)

theorem read_check {f r t d l} (h : check f r t d l = true) : Match f r t d l := by
  simp [check, List.isPerm_iff, and_assoc] at h
  exact ⟨h.1,h.2.1,h.2.2.1,h.2.2.2⟩

open ColumnModels (decode Fits admitted shortest whereCol fits inverse pass col_correct)

def test (f : Family) (r : Nat) (tab : Book) (k : Nat) : Bool :=
  let d := stride f
  let w := decode k
  if Fits d w ∧ admitted f r (shortest w) then
    check f r (whereCol d (diag d w)) (tab (code (diag d w))) (tab k)
  else true

def Checked (f : Family) (r : Nat) (tab : Book) :=
  (List.range 375).all (test f r tab) = true

theorem checked {f : Family} {r : Nat} {tab : Book} (h : Checked f r tab)
    {n i j : Nat} (hn : admitted f r n = true) (hi : i < n) (hj : j < n) :
    Match f r (ColumnModels.place (stride f) i (n-i-1))
      (readLayer tab (stride f) n i i) (readLayer tab (stride f) n i j) := by
  have hd := stride_ok f
  have ff := fits hd n i j
  have e := List.all_eq_true.mp h _ (List.mem_range.mpr (code_bound hd n i j))
  simp only [test, inverse hd _ ff, ff, pass f r hi hj, hn, and_self,
    ite_true, at_diag hd hi hj, col_correct hd hi hi] at e
  exact read_check e

open ThreeColumnData

set_option maxHeartbeats 3000000 in
theorem doneA0 : Checked .A 0 A0.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneA1 : Checked .A 1 A1.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneA2 : Checked .A 2 A2.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneB0 : Checked .B 0 B0.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneB1 : Checked .B 1 B1.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneB2 : Checked .B 2 B2.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneC0 : Checked .C 0 C0.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneC1 : Checked .C 1 C1.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneC2 : Checked .C 2 C2.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleJ7 : Checked .J7 0 SingleJ7.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleJ3 : Checked .J3 0 SingleJ3.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleD : Checked .D 0 SingleD.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleE : Checked .E 0 SingleE.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleG : Checked .G 0 SingleG.book := by unfold Checked; decide +kernel

set_option maxHeartbeats 3500000 in
theorem doneSingleC0 : Checked .Czero 0 SingleC0.book := by unfold Checked; decide +kernel

theorem pick {f : Family} {x y z : Book}
    (a : Checked f 0 x) (b : Checked f 1 y) (c : Checked f 2 z)
    (k : Nat) : Checked f (k%3) (choose k x y z) := by
  unfold choose
  split
  · next h => rw [h]; exact a
  split
  · next h => rw [h]; exact b
  · rw [show k%3 = 2 by omega]
    exact c

theorem states (s : St) : Checked (family s) (residue s) (tables s) := by
  cases s with
  | J => exact doneSingleJ7
  | U => exact doneSingleJ3
  | D => exact doneSingleD
  | E => exact doneSingleE
  | G => exact doneSingleG
  | A k => exact pick doneA0 doneA1 doneA2 k
  | B k => exact pick doneB0 doneB1 doneB2 k
  | C k =>
    cases k with
    | zero => exact doneSingleC0
    | succ k => exact pick doneC0 doneC1 doneC2 (k+1)

theorem blank_matches {s : St} {i j : Nat} (hi : i < positions s) (hj : j < positions s) :
    Match (family s) (residue s) (atPos s i) (layer s i i) (layer s i j) := by
  have v := checked (states s) (ColumnModels.admitted_at s) hi hj
  rwa [ColumnModels.stride_at] at v

#print axioms blank_matches

end ColumnBlank
