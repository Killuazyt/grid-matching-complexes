import ColumnCones
import ColumnModels

/-!
Identify the address of every cell of W with an address in Z
and a summand (the base or one of the two cones). A differential
row of W is read as a signed list of source addresses, so equality
of rows is independent of the coefficients of an input vector.
-/

namespace ConeCodes
open ThreeColumnData (tables positions period)
open ColumnTables
open ColumnModels (Family family splitFamily)
open ColumnActions (Cone Vec)
open ThreeRanks (St)

inductive Lane where | base | left | right
  deriving BEq, DecidableEq, ReflBEq, LawfulBEq

open Lane

structure Key where
  side : Lane
  z : Nat
  w : Nat
  deriving BEq, DecidableEq, ReflBEq, LawfulBEq

def keys : Family → List Key
  | .A =>
    [⟨base,20123,30323⟩, ⟨base,20225,30425⟩, ⟨base,20326,30526⟩,
     ⟨base,20437,30637⟩, ⟨base,20510,30710⟩, ⟨base,20512,30712⟩,
     ⟨left,20510,30123⟩, ⟨right,20510,30226⟩]
  | .B =>
    [⟨base,20121,30521⟩, ⟨base,20222,30622⟩, ⟨base,20324,30724⟩,
     ⟨base,20325,30725⟩, ⟨base,20437,30837⟩, ⟨base,20510,30910⟩,
     ⟨left,20324,30137⟩, ⟨left,20510,30223⟩,
     ⟨right,20121,30337⟩, ⟨right,20510,30426⟩]
  | .C =>
    [⟨base,20123,30323⟩, ⟨base,20125,30325⟩, ⟨base,20126,30326⟩,
     ⟨base,20211,30411⟩, ⟨base,20212,30412⟩, ⟨base,20214,30414⟩,
     ⟨left,20214,30127⟩, ⟨right,20211,30227⟩]
  | _ => []

def encode (f : Family) (a : Lane) (z : Nat) :=
  (keys f).find? fun t => t.side == a && t.z == z

def parse (f : Family) (w : Nat) :=
  (keys f).find? fun t => t.w == w

def fits (a : Lane) (z : Nat) : Bool :=
  match a with
  | base => true
  | left => (z%10 &&& 4) == z%10
  | right => (z%10 &&& 1) == z%10

def mask : Lane → Nat
  | base => 0
  | left => 3
  | right => 6

def raiseBy : Lane → Nat
  | base => 0
  | _ => 1

theorem key_rule (f : Family) :
    ∀ k ∈ keys f,
    encode f k.side k.z = some k ∧ parse f k.w = some k ∧
    k.z / 10000 = 2 ∧ k.w / 10000 = 3 ∧ fits k.side k.z = true ∧
    k.w%10 = (k.z%10 ||| mask k.side) ∧ k.w /10%10 = k.z /10%10 + raiseBy k.side := by
  cases f <;> decide +kernel

abbrev Signal := Nat × Bool

def row (l : Layer) (x : Role) (r : Nat) : List Signal :=
  l.arrows.filterMap fun t =>
    if t.kind = x ∧ t.row = r then some (t.col,t.neg) else none

/-- Discard absent cone copies and use W addresses for the others. -/
def moved (f : Family) (a : Lane) (t : Signal) : Option Signal :=
  (encode f a t.1).map fun k => (k.w,t.2)

def cross (f : Family) (a : Lane) (z : Nat) : List Signal :=
  (moved f a (z,false)).toList

def expected (f : Family) (k : Key) (l : Layer) : List Signal :=
  let sources := (row l .Z k.z).filterMap (moved f k.side)
  match k.side with
  | base =>
    sources ++
      (if l.cells.contains k.z then cross f left k.z ++ cross f right k.z else [])
  | _ => sources.map fun t => (t.1,!t.2)

def codedCell (f : Family) (r : Nat) : Bool :=
  if r/10000 = 2 then
    [base,left,right].all fun a => !fits a r || (encode f a r).isSome
  else if r/10000 = 3 then (parse f r).isSome else true

def coded (f : Family) (l : Layer) : Bool :=
  l.cells.all (codedCell f) &&
    (keys f).all fun k =>
      (l.cells.contains k.z == l.cells.contains k.w) &&
      (row l .W k.w).isPerm (expected f k l)

def Coded (f : Family) (b : Book) :=
  Through 375 (fun c => coded f (b c) = true)

def Compatible (f : Family) (l : Layer) :=
  (∀ r ∈ l.cells, codedCell f r = true) ∧
  ∀ k ∈ keys f, (k.z ∈ l.cells ↔ k.w ∈ l.cells) ∧
    (row l .W k.w).Perm (expected f k l)

theorem read {f : Family} {l : Layer} (h : coded f l = true) : Compatible f l := by
  simp [coded, List.isPerm_iff] at h
  exact h

theorem compact (f : Family) (b : Book)
    (h : (List.range 375).all (fun i => coded f (b i)) = true) : Coded f b := by
  intro i hi
  exact List.all_eq_true.mp h i (List.mem_range.mpr hi)

open ThreeColumnData

set_option maxHeartbeats 5000000 in
theorem codeA0 : Coded .A A0.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeA1 : Coded .A A1.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeA2 : Coded .A A2.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeB0 : Coded .B B0.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeB1 : Coded .B B1.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeB2 : Coded .B B2.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeC0 : Coded .C C0.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeC1 : Coded .C C1.book := compact _ _ (by decide +kernel)

set_option maxHeartbeats 5000000 in
theorem codeC2 : Coded .C C2.book := compact _ _ (by decide +kernel)

theorem either_code {f : Family} {x y z : Book} (a : Coded f x) (b : Coded f y)
    (c : Coded f z) (k : Nat) : Coded f (choose k x y z) := by
  unfold choose
  split
  · exact a
  split
  · exact b
  · exact c

def Split (s : St) := splitFamily (family s) = true

theorem coded_states (s : St) (hs : Split s) : Coded (family s) (tables s) := by
  cases s with
  | A k => exact either_code codeA0 codeA1 codeA2 k
  | B k => exact either_code codeB0 codeB1 codeB2 k
  | C k =>
    cases k with
    | zero => contradiction
    | succ k => exact either_code codeC0 codeC1 codeC2 (k+1)
  | _ => contradiction

abbrev layer (s : St) (i j : Nat) := readLayer (tables s) (period s) (positions s) i j

theorem compatible {s : St} (hs : Split s) (i j : Nat) :
    Compatible (family s) (layer s i j) := by
  have hd : period s = 1 ∨ period s = 3 := by
    rw [← ColumnModels.stride_at]; exact ColumnModels.stride_ok _
  exact read (coded_states s hs _ (code_bound hd _ i j))

#print axioms compatible
end ConeCodes
