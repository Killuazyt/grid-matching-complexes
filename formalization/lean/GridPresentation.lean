import ColumnGridChains
import ColumnSum

/-!
A presentation that refers only to oriented edges, finite sums
of matchings and ordinary simplicial deletion. No column operation
or recurrence is used to define the group.
-/
namespace GridPresentation
open ColumnSpace.Grid (Edge edge matching boundary)

abbrev Face := List Edge
abbrev Chain := List (Int × Face)

/-- Vertical edges first, right to left, then horizontal edges left to
right. Use the upper endpoint row to break ties. -/
def key (e : Edge) : Int :=
  (if e.1.2 = e.2.2 then -3 * (e.2.2 : Int) else 3 * (e.2.2 : Int)) + e.1.1.val

def before (e f : Edge) := key e < key f

def Legal (n : Nat) (q : Int) (l : Face) :=
  matching n l ∧ l.Pairwise before ∧ q = l.length

def Valid (n : Nat) (q : Int) (c : Chain) :=
  ∀ a ∈ c, Legal n q a.2

def coeff (c : Chain) (t : Face) : Int :=
  (c.map fun a => if a.2 = t then a.1 else 0).sum

def del (c : Chain) (t : Face) : Int :=
  (c.map fun a => a.1 * boundary a.2 t).sum

/-- In particular a term consisting of a single edge has coefficient
one on the empty face under deletion. -/
theorem augmented (e : Edge) (r : Int) : del [(r,[e])] [] = r := by
  change r*1+0 = r
  simp

def Cycle (n : Nat) (q : Int) := {c : Chain // Valid n q c ∧ ∀ t, del c t = 0}

variable {n : Nat} {q : Int}

def plus (x y : Cycle n q) : Cycle n q :=
  ⟨x.val ++ y.val, fun a h => (List.mem_append.mp h).elim
    (x.property.1 a) (y.property.1 a), by
      intro t
      change del (x.val++y.val) t = 0
      unfold del
      rw [List.map_append,List.sum_append]
      change del x.val t + del y.val t = 0
      rw [x.property.2,y.property.2]
      rfl⟩

def Equivalent (x y : Cycle n q) :=
  ∃ z : Chain, Valid n (q+1) z ∧ ∀ t, del z t + coeff y.val t = coeff x.val t

def H (n : Nat) (q : Int) := Quot (@Equivalent n q)
def cls (x : Cycle n q) : H n q := Quot.mk Equivalent x

def object (n : Nat) (q : Int) : ColumnSum.Diagram :=
  ⟨Cycle n q, plus, Equivalent⟩

def FreeOfRank (n : Nat) (q : Int) (r : Nat) :=
  ∃ (add : H n q → H n q → H n q) (f : H n q → (Fin r → Int)),
    (∀ x y, add (cls x) (cls y) = cls (plus x y)) ∧
    Function.Injective f ∧ Function.Surjective f ∧
    ∀ x y i, f (add x y) i = f x i + f y i

def Nonzero (n : Nat) (q : Int) := ∃ x y : H n q, x ≠ y

end GridPresentation
