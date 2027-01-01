import ColumnBranches

/-!
The start of the unsuspended argument. A terminal occurrence of
translation d uses cellular dimension d-1 + local degree. The
reflection on the rows is applied only to the labels. The vector
coordinates in the copy still use the basis transported with it.
-/
namespace ColumnStart
open ColumnTables ColumnActions ColumnBranches ColumnWindow
open ColumnModels (family)
open ColumnMaps (degree Pure)
open ThreeColumnData (positions Evidence)
open ThreeRanks (St)

def mask (a : Block) (r : Nat) : Nat :=
  let m := r%10
  if a.flip then 4*(m%2) + 2*(m/2%2) + m/4%2 else m

theorem full {a : Block} {r : Nat} (h : r%10 = 7) : mask a r = 7 := by
  simp [mask,h]

def labels (a : Block) : List (Int × Nat) :=
  (List.range (positions a.st)).flatMap fun i =>
    ((cell a.st i).filter (fun r => r/10000 == 0)).map fun r =>
      (degree r + a.shift - 1, mask a r)

def cells := (grid 4).flatMap labels

set_option maxHeartbeats 4000000 in
theorem initial :
    cells.length = 27 ∧
    (cells.filter (fun t => t.1 == 2)).length = 5 ∧
    (cells.filter (fun t => t.1 == 3)).length = 18 ∧
    (cells.filter (fun t => t.1 == 4)).length = 4 ∧
    (∀ t ∈ cells, 2 ≤ t.1 ∧ t.1 ≤ 4 ∧ (t.1 = 4 → t.2 = 7)) := by
  decide +kernel

theorem four_cases (a : Block) (ha : a ∈ grid 4) :
    4 ≤ a.shift ∨ (a.shift = 3 ∧ input (family a.st) = ⟨.X,0,true⟩) := by
  rw [at_four] at ha
  simp only [List.mem_cons,List.not_mem_nil,or_false] at ha
  rcases ha with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    first | exact Or.inl (by decide) | exact Or.inr ⟨rfl,rfl⟩

def Cellular (a : Block) (q : Int) (v : Vec) :=
  Level a.st 0 7 v ∧ Pure (q+1-a.shift) v

/-- Every full two-chain in the translated fourth output has an
integral preimage in dimension three, occurrence by occurrence. -/
def Start := ∀ a ∈ grid 4, ∀ v, Cellular a 2 v →
    ∃ y, Cellular a 3 y ∧ A a.st .X y = v

theorem start (ev : Evidence) : Start := by
  intro a ha v hv
  obtain ⟨lv,q⟩ := hv
  rcases four_cases a ha with big | ⟨sh,wd⟩
  · have zv : v = 0 := by
      apply ColumnActions.ext
      intro i r
      rw [val_zero]
      apply Classical.byContradiction
      intro ne
      have eq := q i r ne
      unfold degree at eq
      omega
    subst v
    refine ⟨0, ⟨?_,?_⟩,preserve_zero ..⟩
    · simp [Level]
    · simp [ColumnMaps.Pure]
  · let w : Window := ⟨.X,0,true⟩
    have fit : Uniform a.st w := by
      intro i j hi hj
      have h := (covered (s:=a.st) hi hj).1
      rw [wd] at h
      exact h
    rw [sh, show (2:Int)+1-↑(3:Nat) = 0 by decide] at q
    refine ⟨fill a.st w v,⟨(fill_type a.st w v).1,?_⟩,
      onto ev fit rfl rfl rfl lv q⟩
    rw [sh]
    exact (fill_type a.st w v).2

theorem degree_three :
    weight (value .ranks 0 4) (grid 4) = 9 := by
  rw [tally]
  decide +kernel

#print axioms initial
#print axioms start
#print axioms degree_three
end ColumnStart
