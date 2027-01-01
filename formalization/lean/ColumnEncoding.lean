import ColumnRawSpike

/-!
An additive, label-preserving, graded isomorphism between a column
of old X vectors and the raw table arrays at every state. A finite
sum of single-address inputs proves commutation on integer arrays.
-/
namespace ColumnEncoding
open ColumnActions (Cone)
open ColumnMaps (ConePure)
open ColumnModels (AllModels)
open ColumnTransport.Vectors (Column Pure differential)
open ThreeColumnData (Evidence positions)
open ThreeRanks (St)
open MarkedGap (isum isum_congr)

def sum (n : Nat) (f : Nat → Cone) : Cone :=
  coneOf fun i p => isum n fun j => packed (f j) i p

theorem packed_sum (n : Nat) (f : Nat → Cone) (i : Nat) (p : Port) :
    packed (sum n f) i p = isum n (fun j => packed (f j) i p) := packed_of ..

theorem sum_closed {P : Cone → Prop} (z : P 0)
    (add : ∀ a b, P a → P b → P (a+b)) {n : Nat} {f : Nat → Cone}
    (h : ∀ j, j < n → P (f j)) : P (sum n f) := by
  induction n with
  | zero =>
    rw [show sum 0 f = 0 by
      apply raw_ext; intro i p; rw [packed_sum,packed_zero,isum]]
    exact z
  | succ n ih =>
    rw [show sum (n+1) f = sum n f + f n by
      apply raw_ext; intro i p; rw [packed_sum,packed_add,packed_sum,isum]]
    exact add _ _ (ih (fun j hj => h j (by omega))) (h n (by omega))

def units (u : Cone) (j c : Nat) : Cone :=
  rawSpike j (.base,c) (u.base.val j c) + rawSpike j (.left,c) (u.left.val j c) +
    rawSpike j (.right,c) (u.right.val j c)

theorem pieces (u : Cone) (j c i : Nat) (p : Port) :
    packed (units u j c) i p =
      (if i = j then 1 else 0) * ((if p.2 = c then 1 else 0) * packed u j (p.1,c)) := by
  rcases p with ⟨v,x⟩
  cases v <;> by_cases h : i = j <;> by_cases t : x = c <;>
    simp only [units,packed_add,rawSpike,packed_of,spike,h,t,↓reduceIte,
      reduceCtorEq,and_true,and_false,and_self,Int.zero_add,
      Int.add_zero,Int.zero_mul,Int.one_mul] <;> rfl

theorem expansion (ev : Evidence) {s : St} {U : Nat} {u : Cone} (h : Raw s U u) :
    sum (positions s) (fun j => sum 50000 (units u j)) = u := by
  apply raw_ext
  intro i p
  rw [packed_sum]
  simp only [packed_sum,pieces]
  have bound (ne : packed u i p ≠ 0) : i < positions s ∧ p.2 < 50000 := by
    have live := ((raw_iff ev).mp h i p ne).1.1
    exact ⟨live.1,((ColumnTables.allowed (ThreeColumnData.specialize ev s) rfl
      live.1 live.1).2.2.1 p.2 live.2.1).1⟩
  by_cases hi : i < positions s
  · refine Eq.trans (b:=isum 50000 fun c =>
      (if p.2 = c then 1 else 0) * packed u i (p.1,c)) ?_ ?_
    · refine Eq.trans ?_ (ColumnTables.select i _ hi (fun j => isum 50000 fun c =>
        (if p.2 = c then 1 else 0) * packed u j (p.1,c)))
      apply isum_congr
      intro j _
      rw [ColumnActions.times_sum]
    · by_cases hp : p.2 < 50000
      · exact ColumnTables.select p.2 _ hp (fun c => packed u i (p.1,c))
      · rw [show packed u i p = 0 from Classical.byContradiction fun n => hp (bound n).2,
          ← ColumnTables.zeros 50000]
        apply isum_congr
        intro c hc
        simp [show p.2 ≠ c by omega,ColumnTables.zeros]
  · rw [show packed u i p = 0 from Classical.byContradiction fun n => hi (bound n).1,
      ← ColumnTables.zeros (positions s)]
    apply isum_congr
    intro j hj
    simp [show i ≠ j by omega,ColumnTables.zeros]

theorem by_units (ev : Evidence) {s : St} {U : Nat} {u : Cone} (h : Raw s U u)
    (P : Cone → Prop) (z : P 0) (add : ∀ a b, P a → P b → P (a+b))
    (one : ∀ j w, Present s j w → ∀ t, P (rawSpike j w t)) : P u := by
  have f (j w) : P (rawSpike j w (packed u j w)) := by
    by_cases e : packed u j w = 0
    · rw [e,show rawSpike j w 0 = 0 by
        apply raw_ext; intro i p; rw [rawSpike,packed_of,packed_zero]; simp [spike]]
      exact z
    · exact one j w (((raw_iff ev).mp h j w e).1) _
  rw [← expansion ev h]
  apply sum_closed z add
  intro j _
  apply sum_closed z add
  intro c _
  exact add _ _ (add _ _ (f j (.base,c)) (f j (.left,c))) (f j (.right,c))

variable {s : St} {U : Nat} {u : Cone} {z : Column} {q : Int}

theorem dec_chain (ev : Evidence) (am : AllModels) (h : Raw s U u) :
    dec s (rawD s u) = differential s 0 (dec s u) := by
  refine by_units ev h (fun w => dec s (rawD s w) = differential s 0 (dec s w))
    ?_ ?_ (fun _ _ hw t => spike_chain ev am hw t)
  · rw [rawD_zero,dec_zero,d_zero]
  · intro x y hx hy
    rw [rawD_add s x y,dec_add s _ _,dec_add s _ _,d_add s _ _,hx,hy]

theorem enc_chain (ev : Evidence) (am : AllModels) (h : On s U z) :
    enc s (differential s 0 z) = rawD s (enc s z) := by
  have p := dec_chain ev am (enc_level ev am h)
  rw [dec_enc ev am h] at p
  rw [← p,enc_dec ev am (rawD_level ev (enc_level ev am h))]

theorem d_degree (ev : Evidence) (am : AllModels) (h : On s U z) (p : Pure 0 q z) :
    Pure 0 (q-1) (differential s 0 z) := by
  have a := dec_degree ev am (rawD_level ev (enc_level ev am h))
    (rawD_degree ev (enc_degree ev am h p))
  rwa [dec_chain ev am (enc_level ev am h),dec_enc ev am h] at a

#print axioms dec_chain
#print axioms enc_chain
#print axioms d_degree
end ColumnEncoding
