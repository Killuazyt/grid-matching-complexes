import ColumnTRetr

/-!
Addresses of matchings are column words. They contain a horizontal
mask and a vertical lane at every step, newest column first. At the
empty strip the single old label 7 forbids an initial horizontal.
-/
namespace ColumnSpace

def Words : Nat → Type
  | 0 => Unit
  | n+1 => J (Words n)

def blank : Space Unit where
  ok U q v := ∀ i, v i ≠ 0 → 7 &&& U = 7 ∧ q = 0
  d _ _ := 0

def grid : (n : Nat) → Space (Words n)
  | 0 => blank
  | n+1 => T (grid n)

theorem blank_good : Good blank := by
  constructor
  · intro U q i e
    exact (e rfl).elim
  · intro U q u v hu hv i e
    by_cases p : u i = 0
    · exact hv i (by simpa [p] using e)
    · exact hu i p
  · intro U q u hu i e
    exact hu i (by intro z; simp [z] at e)
  · intro U W q u h _ hu i e
    have a := hu i e
    exact ⟨Raw.trans_bit a.1 h,a.2⟩
  · intro q u v
    rfl
  · intro U q u _ _ i e
    exact (e rfl).elim
  · intro U q u _ _
    rfl

theorem grid_good (n : Nat) : Good (grid n) := by
  induction n with
  | zero => exact blank_good
  | succ n ih => exact T_good ih

#print axioms blank_good
#print axioms grid_good
end ColumnSpace
