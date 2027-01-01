import ColumnStatement

/-!
The same integral equations hold at every sublevel, for the submatrices
obtained by discarding all cells whose masks are not contained in it.
-/

namespace ColumnTables
open MarkedGap

theorem supported {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n i j : Nat} (hn : ok n) (hi : i < n) (hj : j < n)
    {x : Role} {r c : Nat} (e : matrix b d n x i j r c ≠ 0) :
    r/10000 = codomain x ∧ c/10000 = domain x ∧
    r ∈ (readLayer b d n i i).cells ∧ c ∈ (readLayer b d n j j).cells ∧
    (r%10 &&& c%10) = r%10 ∧ Int.ofNat (c/10%10) + delta x = Int.ofNat (r/10%10) := by
  have live := (allowed v hn hi hj).2.2.2
  unfold matrix entry at e
  generalize (readLayer b d n i j).arrows = s at e live
  induction s with
  | nil => simp at e
  | cons u s ih =>
    by_cases z : u.kind = x ∧ u.row = r ∧ u.col = c
    · simpa only [z.1, z.2.1, z.2.2] using live u (by simp)
    · simp only [List.map_cons, List.sum_cons, scalar, ite_eq_right z, Int.zero_add] at e
      exact ih e (by intro w h; exact live w (by simp [h]))

def inside (U c : Nat) : Prop := (c%10 &&& U) = c%10

instance (U c : Nat) : Decidable (inside U c) := by unfold inside; infer_instance

theorem inside_mask {r c U : Nat} (sub : (r%10 &&& c%10) = r%10) (h : inside U c) :
    inside U r := by
  unfold inside at *
  calc
    (r%10 &&& U) = ((r%10 &&& c%10) &&& U) := congrArg (· &&& U) sub.symm
    _ = (r%10 &&& (c%10 &&& U)) := Nat.and_assoc ..
    _ = r%10 := by rw [h, sub]

def atLevel (b : Book) (d n U : Nat) (x : Role) (i j r c : Nat) : Int :=
  if inside U r ∧ inside U c then matrix b d n x i j r c else 0

def restrictedProduct (b : Book) (d n U i j r c : Nat) : Forms := fun x y =>
  isum n (fun k => isum 50000 (fun m =>
    atLevel b d n U x i k r m * atLevel b d n U y k j m c))

theorem restricted {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n i j : Nat} (hn : ok n) (hj : j < n) (U r c : Nat) :
    restrictedProduct b d n U i j r c =
      (if inside U r ∧ inside U c then product b d n i j r c else fun _ _ => 0) := by
  funext x y
  by_cases h : inside U r ∧ inside U c
  · rw [ite_eq_left h]
    apply isum_congr
    intro k hk
    apply isum_congr
    intro m _
    by_cases a : matrix b d n y k j m c = 0
    · simp [atLevel, a]
    · have descend := (supported v hn hk hj a).2.2.2.2.1
      simp [atLevel, h.1, h.2, inside_mask descend h.2]
  · rw [ite_eq_right h]
    by_cases t : inside U r
    · have q : ¬inside U c := fun ha => h ⟨t,ha⟩
      simp [restrictedProduct, atLevel, q, zeros]
    · simp [restrictedProduct, atLevel, t, zeros]

/-- The identities include the projections onto the retained coordinates. -/
theorem level_equations {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n i j : Nat} (hn : ok n) (hi : i < n) (hj : j < n) (U r c : Nat) (t : Test) :
    form t (restrictedProduct b d n U i j r c) =
      if inside U r ∧ inside U c then target b d n i j r c t else 0 := by
  rw [restricted v hn hj]
  split
  · exact equations v hn hi hj r c t
  · exact form_zero t

end ColumnTables

namespace ThreeColumnData
open ColumnTables
open ThreeRanks (St)

def AllSublevels : Prop :=
  ∀ (s : St) (i j : Nat), i < positions s → j < positions s →
    ∀ U r c t, form t (restrictedProduct (tables s) (period s) (positions s) U i j r c) =
      if inside U r ∧ inside U c then target (tables s) (period s) (positions s) i j r c t
      else 0

theorem all_levels (h : Evidence) : AllSublevels := by
  intro s i j hi hj U r c t
  exact level_equations (specialize h s) rfl hi hj U r c t

#print axioms all_levels
end ThreeColumnData
