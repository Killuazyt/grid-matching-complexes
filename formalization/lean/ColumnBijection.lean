import ColumnModels

/-! Cell names specify unambiguous coordinates within a site and
object, including on the exceptional inputs. A differential wire
can thus omit source and target degrees and masks without ambiguity. -/

namespace ColumnModels
open ColumnTables ThreeColumnData ThreeRanks

def codeName (f : Family) (q : Nat) := (q/10000, symbol f q)

def namesValid (f : Family) (l : Layer) :=
  l.cells.all (fun q => symbol f q != 0) &&
    decide ((l.cells.map (codeName f)).Nodup)

def ValidNames (f : Family) (t : Book) :=
  Through 375 (fun i => namesValid f (t i) = true)

theorem rangeProof (f : Family) (t : Book)
    (h : (List.range 375).all (fun i => namesValid f (t i)) = true) : ValidNames f t := by
  intro i hi
  exact List.all_eq_true.mp h i (List.mem_range.mpr hi)

theorem choice {f : Family} {x y z : Book} (a : ValidNames f x) (b : ValidNames f y)
    (c : ValidNames f z) (k : Nat) : ValidNames f (choose k x y z) := by
  unfold choose
  split
  · exact a
  split
  · exact b
  · exact c

set_option maxHeartbeats 5000000 in
theorem unique_names (s : St) : ValidNames (family s) (tables s) := by
  cases s with
  | A k | B k => simp only [family]; apply choice <;> apply rangeProof <;> decide +kernel
  | C k =>
    cases k with
    | zero => apply rangeProof; decide +kernel
    | succ k => simp only [family]; apply choice <;> apply rangeProof <;> decide +kernel
  | _ => apply rangeProof; decide +kernel

theorem disambiguate {f : Family} {l : List Nat} (h : (l.map (codeName f)).Nodup)
    {r c : Nat} (hr : r ∈ l) (hc : c ∈ l) (eq : codeName f r = codeName f c) : r = c := by
  induction l with
  | nil => simp at hr
  | cons a l ih =>
    simp only [List.map_cons, List.nodup_cons] at h
    rcases List.mem_cons.mp hr with hr|hr
    · subst r
      rcases List.mem_cons.mp hc with hc|hc
      · exact hc.symm
      · exact (h.1 (List.mem_map.mpr ⟨c,hc,eq.symm⟩)).elim
    · rcases List.mem_cons.mp hc with hc|hc
      · subst c
        exact (h.1 (List.mem_map.mpr ⟨r,hr,eq⟩)).elim
      · exact ih h.2 hr hc

theorem distinct (s : St) (i : Nat) :
    let cells := (readLayer (tables s) (period s) (positions s) i i).cells
    (∀ q ∈ cells, symbol (family s) q ≠ 0) ∧
    ∀ r ∈ cells, ∀ c ∈ cells, r/10000 = c/10000 →
      symbol (family s) r = symbol (family s) c → r = c := by
  have hd : period s = 1 ∨ period s = 3 := by
    rw [← stride_at]; exact stride_ok _
  have e := unique_names s _ (code_bound hd (positions s) i i)
  simp only [namesValid, Bool.and_eq_true, decide_eq_true_eq,
    List.all_eq_true, bne_iff_ne] at e
  refine ⟨e.1, ?_⟩
  intro r hr c hc a b
  exact disambiguate e.2 hr hc (Prod.ext a b)

#print axioms distinct
end ColumnModels
