import ColumnSum

/-!
Direct sums of arbitrary lists of translated and reflected X blocks.
The entries outside the list are required to be zero at every level.
-/
namespace ColumnList

open ColumnActions (Vec Live A)
open ColumnBranches (Block)
open ColumnStart (mask)
open ColumnMaps (degree)

structure Chain where
  val : Nat → Vec

instance : Zero Chain := ⟨⟨fun _ => 0⟩⟩
instance : Add Chain := ⟨fun u v => ⟨fun i => u.val i + v.val i⟩⟩
instance : Neg Chain := ⟨fun u => ⟨fun i => -u.val i⟩⟩

theorem ext {v w : Chain} (h : ∀ i, v.val i = w.val i) : v = w := by
  cases v; cases w
  exact congrArg Chain.mk (funext h)

@[simp] theorem val_zero (i : Nat) : (0:Chain).val i = 0 := rfl
@[simp] theorem val_add (v w : Chain) (i : Nat) :
    (v+w).val i = v.val i + w.val i := rfl
@[simp] theorem val_neg (v : Chain) (i : Nat) :
    (-v).val i = -v.val i := rfl

def Level (l : List Block) (U : Nat) (v : Chain) :=
  ∀ i j x, (v.val i).val j x ≠ 0 →
    ∃ a, l[i]? = some a ∧ Live a.st 0 j x ∧ mask a x &&& U = mask a x

def Pure (l : List Block) (q : Int) (v : Chain) :=
  ∀ i a, l[i]? = some a → ColumnMaps.Pure (q-a.shift) (v.val i)

def d (l : List Block) (v : Chain) : Chain := ⟨fun i =>
  match l[i]? with
  | none => 0
  | some a => A a.st .X (v.val i)⟩

end ColumnList
