import ColumnHomology

/-!
The algebraic hypotheses for the relative Hurewicz step. They concern
the entire reduced output for one input, including every extra copy.
In each window of width two we give an integral lift of an arbitrary
chain in the lowest degree at full mask. For this lift we use a local
filling in each position and test its signed incidence rows.
-/

namespace ColumnWindow
open ColumnTables ColumnActions
open ColumnModels (Family family stride stride_ok splitFamily)
open ColumnMaps (Pure degree)
open ConeCodes (Signal row layer total)
open ThreeColumnData (positions period tables Evidence choose)
open ThreeRanks (St)
open MarkedGap (isum isum_congr)

structure Window where
  op : Role
  lo : Nat
  wide : Bool

def input : Family → Window
  | .A | .B | .G | .D => ⟨.X,0,true⟩
  | _ => ⟨.X,0,false⟩

def output : Family → Window
  | .J7 => ⟨.Z,0,false⟩
  | .A | .B => ⟨.B,1,true⟩
  | .J3 | .E => ⟨.Z,0,true⟩
  | .D => ⟨.Z,2,false⟩
  | .G => ⟨.Z,1,true⟩
  | .Czero => ⟨.Z,1,false⟩
  | .C => ⟨.B,1,false⟩

/-- Prefer g (except the mask-5 zero boundary), nu, or an
individual edge in D and G. Membership in an actual matrix row and
all signs are checked separately. -/
def use (f : Family) (c : Nat) : Bool :=
  let t := ColumnModels.symbol f c
  ((t == ColumnModels.g && c%10 != 5) || t == ColumnModels.nu ||
    t == 1 || t == 3)

def bottom (w : Window) (l : Layer) : Nat :=
  (l.cells.find? (fun c => c/10000 == domain w.op && c/10%10 == w.lo)).getD 0

def selected (f : Family) (w : Window) (l : Layer) (r : Nat) :=
  (row l w.op r).filter fun t => use f t.1

def valid (w : Window) (d : Layer) (c : Nat) :=
  c ∈ d.cells ∧ c/10000 = domain w.op ∧ inside 7 c ∧ degree c = (w.lo : Int)+1

instance (w : Window) (d : Layer) (c : Nat) : Decidable (valid w d c) := by
  unfold valid; infer_instance

def basis (w : Window) (r : Nat) :=
  (w.lo : Int) ≤ degree r ∧ degree r ≤ (w.lo : Int) + (if w.wide then 2 else 1) ∧
  (degree r = (w.lo : Int)+2 → r%10 = 7)

instance (w : Window) (r : Nat) : Decidable (basis w r) := by
  unfold basis; infer_instance

def good (f : Family) (w : Window) (d l : Layer) (r : Nat) :=
  if degree r = (w.lo : Int) ∧ r ∈ l.cells then
    bottom w d = r ∧ ∃ c ∈ d.cells, valid w d c ∧ selected f w l r = [(c,false)]
  else selected f w l r = []

instance (f : Family) (w : Window) (d l : Layer) (r : Nat) : Decidable (good f w d l r) := by
  unfold good; split <;> infer_instance

def FitsWindow (f : Family) (w : Window) (d l : Layer) :=
  ∀ r ∈ d.cells, r/10000 = domain w.op → basis w r ∧ (w.wide = true → good f w d l r)

instance (f : Family) (w : Window) (d l : Layer) : Decidable (FitsWindow f w d l) := by
  unfold FitsWindow; infer_instance

def Check (f : Family) (b : Book) (i : Nat) : Prop :=
  let d := b (code (ColumnBlank.diag (stride f) (ColumnModels.decode i)))
  FitsWindow f (input f) d (b i) ∧ FitsWindow f (output f) d (b i)

instance (f : Family) (b : Book) (i : Nat) : Decidable (Check f b i) := by
  unfold Check; dsimp only; infer_instance

def Checked (f : Family) (b : Book) := ∀ i ∈ List.range 375, Check f b i

set_option maxHeartbeats 4000000 in
theorem doneSingleJ7 : Checked .J7 ThreeColumnData.SingleJ7.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneSingleJ3 : Checked .J3 ThreeColumnData.SingleJ3.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneSingleD : Checked .D ThreeColumnData.SingleD.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneSingleE : Checked .E ThreeColumnData.SingleE.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneSingleG : Checked .G ThreeColumnData.SingleG.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneSingleC0 : Checked .Czero ThreeColumnData.SingleC0.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneA0 : Checked .A ThreeColumnData.A0.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneA1 : Checked .A ThreeColumnData.A1.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneA2 : Checked .A ThreeColumnData.A2.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneB0 : Checked .B ThreeColumnData.B0.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneB1 : Checked .B ThreeColumnData.B1.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneB2 : Checked .B ThreeColumnData.B2.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneC0 : Checked .C ThreeColumnData.C0.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneC1 : Checked .C ThreeColumnData.C1.book := by
  unfold Checked
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem doneC2 : Checked .C ThreeColumnData.C2.book := by
  unfold Checked
  decide +kernel

theorem pick {f : Family} {x y z : Book}
    (a : Checked f x) (b : Checked f y) (c : Checked f z) (k : Nat) :
    Checked f (choose k x y z) := by
  unfold choose
  split
  · exact a
  split
  · exact b
  · exact c

theorem tested (s : St) : Checked (family s) (tables s) := by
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
    | succ k => exact pick doneC0 doneC1 doneC2 _

theorem covered {s : St} {i j : Nat} (hi : i < positions s) (hj : j < positions s) :
    FitsWindow (family s) (input (family s)) (layer s i i) (layer s i j) ∧
    FitsWindow (family s) (output (family s)) (layer s i i) (layer s i j) := by
  have hd : period s = 1 ∨ period s = 3 := by
    rw [← ColumnModels.stride_at]; exact stride_ok _
  have h := tested s _ (List.mem_range.mpr (code_bound hd (positions s) i j))
  simp only [Check, ColumnModels.stride_at, ColumnModels.inverse hd _
    (ColumnModels.fits hd (positions s) i j), ColumnBlank.at_diag hd hi hj] at h
  exact h

#print axioms covered
end ColumnWindow
