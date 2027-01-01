import ColumnCopies

/-!
Every term of every next X row selected by the handoff has an encoding.
In particular `filterMap` drops no term, even if coefficients were to
cancel. The comparison can be stated with an ordinary signed map.
-/
namespace ColumnHandoff
open ColumnTables ColumnActions
open ColumnModels (family residue atPos)
open ConeCodes (row Signal layer)
open ThreeColumnData (positions Evidence specialize)
open ThreeRanks (St)
open Part

theorem row_input_live (ev : Evidence) {s : St} {i j x : Nat}
    (hi : i < positions s) (hj : j < positions s)
    {t : Signal} (ht : t ∈ row (layer s i j) .X x) : Live s 0 j t.1 := by
  obtain ⟨u,hu,he⟩ := List.mem_filterMap.mp ht
  split at he
  · next h =>
    have typ := (allowed (specialize ev s) rfl hi hj).2.2.2 u hu
    have eq := Option.some.inj he
    subst t
    exact ⟨hj,typ.2.2.2.1,by simpa only [h.1,domain] using typ.2.1⟩
  · contradiction

abbrev handLayer (s : St) (i j : Nat) (a : Part) :=
  inputOn (family s) (residue s) (atPos s j) (decide (i=j)) (layer (nextState s) i j) a

theorem signal_active (ev : Evidence) {s : St} {i j x : Nat}
    (hi : i < positions s) (hj : j < positions s) {a : Part}
    {t : Signal} (ht : t ∈ row (handLayer s i j a) .X x) :
    Active s a (copyAt a j) (localAt a j) t.1 := by
  by_cases ha : a = spine
  · subst a
    have n := (sizes s).1
    exact ⟨rfl,row_input_live (s:=nextState s) ev (Nat.lt_of_lt_of_le hi n)
      (Nat.lt_of_lt_of_le hj n) ht⟩
  · rw [handLayer, inputOn, ite_eq_right ha] at ht
    split at ht
    · next h =>
      have he := (Bool.and_eq_true _ _).mp h
      have h0 : 0 < positions (Target s a) := by rw [tiny s ha]; decide
      rw [Target,dest,ite_eq_right ha] at h0
      simp only [Active,copyAt,localAt,Copy,Target,dest,ite_eq_right ha]
      exact ⟨⟨hj,he.2⟩,row_input_live ev h0 h0 ht⟩
    · simp [row] at ht

theorem no_drop (ev : Evidence) {s : St} {i j x : Nat}
    (hi : i < positions s) (hj : j < positions s) {a : Part}
    {t : Signal} (ht : t ∈ row (handLayer s i j a) .X x) :
    ∃ k ∈ keys (family s), k.side = a ∧ k.x = t.1 ∧
      passed (family s) a t = some (k.out,t.2) := by
  obtain ⟨k,hk,ha,hx⟩ := encode_live (signal_active ev hi hj ht)
  exact ⟨k,hk,ha,hx,by simp only [passed, ←ha, ←hx, (key_rule _ _ hk).1, Option.map_some]⟩

def mapSignal (s : St) (a : Part) (t : Signal) :=
  ((passed (family s) a t).getD t).1

theorem signed_rows (ev : Evidence) {s : St} {i j : Nat}
    (hi : i < positions s) (hj : j < positions s)
    {k : Key} (hk : k ∈ keys (family s)) :
    (row (layer s i j) (op (family s)) k.out).Perm
      ((row (handLayer s i j k.side) .X k.x).map fun t => (mapSignal s k.side t,t.2)) := by
  apply List.Perm.trans ((bridge s hi hj).2.2 k hk).2
  suffices aux : ∀ l : List Signal, (∀ t ∈ l, t ∈ row (handLayer s i j k.side) .X k.x) →
      l.filterMap (passed (family s) k.side) = l.map fun t => (mapSignal s k.side t,t.2) by
    exact List.Perm.of_eq (aux _ (fun _ h => h))
  intro l
  induction l with
  | nil => intro _; rfl
  | cons t l ih =>
    intro h
    obtain ⟨y,_,_,_,e⟩ := no_drop ev hi hj (h t (by simp))
    rw [List.filterMap_cons, e, List.map_cons, ih (by intro u hu; exact h u (by simp [hu]))]
    simp [mapSignal,e]

#print axioms no_drop
#print axioms signed_rows
end ColumnHandoff
