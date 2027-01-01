import ColumnBlank

/-! Chain isomorphism from the full input to the empty-mask row of Y. -/
namespace ColumnBlank
open ThreeColumnData (positions Evidence specialize)
open ColumnTables ColumnActions
open ThreeRanks (St)
open ConeCodes (row Signal layer total by_rows reorder)
open ColumnMaps (Pure degree Additive)

instance (s : St) (o i r : Nat) : Decidable (Live s o i r) := by
  unfold Live
  infer_instance

theorem live_zero {s : St} {i o r : Nat} :
    Live s o i r ∧ inside 0 r ↔ i < positions s ∧ r ∈ atZero (layer s i i) o := by
  simp only [Live,inside,atZero, List.mem_filter, Bool.and_eq_true, beq_iff_eq, Nat.and_zero]
  change ((_ ∧ _ ∧ _) ∧ _) ↔ (_ ∧ _ ∧ _ ∧ _)
  rw [and_assoc, and_assoc]
  exact and_congr_right fun _ => and_congr_right fun _ => and_congr_right fun _ => eq_comm

theorem live_X {s : St} {i r : Nat} :
    Live s 0 i r ↔ i < positions s ∧ r ∈ fromX (layer s i i) := by
  simp [Live, fromX, cell, layer]

theorem inside_all (h : Evidence) {s : St} {i r : Nat} (hr : Live s 0 i r) :
    inside 7 r := by
  have e := ((allowed (specialize h s) rfl hr.1 hr.1).2.2.1 r hr.2.1).2.2.2
  exact (show ∀ z : Fin 8, (z.val &&& 7) = z.val by decide) ⟨r%10,e⟩

theorem live_blank {s : St} {i r : Nat} (hr : Live s 0 i r) :
    Live s 1 i (blank r) ∧ inside 0 (blank r) := by
  obtain ⟨hi, hx⟩ := live_X.mp hr
  apply live_zero.mpr
  rw [← (blank_matches hi hi).one]
  exact ⟨hi,List.mem_map.mpr ⟨r,hx,rfl⟩⟩

theorem decodeX {s : St} {i r : Nat} (hr : Live s 0 i r) :
    original (layer s i i) (blank r) = some r :=
  (blank_matches hr.1 hr.1).unique r (live_X.mp hr).2

theorem existsX {s : St} {i y : Nat} (hy : Live s 1 i y ∧ inside 0 y) :
    ∃ x, Live s 0 i x ∧ blank x = y := by
  obtain ⟨hi,h⟩ := live_zero.mp hy
  rw [← (blank_matches hi hi).one, List.mem_map] at h
  obtain ⟨x,hx,e⟩ := h
  exact ⟨x,live_X.mpr ⟨hi,hx⟩,e⟩

def insert (s : St) (v : Vec) : Vec := ⟨fun i y =>
  match original (layer s i i) y with
  | some x => v.val i x
  | none => 0⟩

def forget (s : St) (v : Vec) : Vec := ⟨fun i x =>
  if Live s 0 i x then v.val i (blank x) else 0⟩

theorem insert_at {s : St} {i r : Nat} (hr : Live s 0 i r) (v : Vec) :
    (insert s v).val i (blank r) = v.val i r := by simp only [insert, decodeX hr]

theorem forget_at {s : St} {i r : Nat} (hr : Live s 0 i r) (v : Vec) :
    (forget s v).val i r = v.val i (blank r) := by simp only [forget, hr, ite_true]

theorem insert_level {s : St} {v : Vec} (hv : Level s 0 7 v) :
    Level s 1 0 (insert s v) := by
  intro i r h
  cases e : original (layer s i i) r with
  | none => simp [insert,e] at h
  | some x =>
    have eq : blank x = r := (show x/10000 = 0 ∧ blank x = r by
      simpa [original] using List.find?_some e).2
    rw [← eq]
    exact live_blank (hv i x (by simpa [insert,e] using h)).1

theorem forget_level (h : Evidence) (s : St) (v : Vec) : Level s 0 7 (forget s v) := by
  intro i r hr
  have a : Live s 0 i r := by
    apply Classical.byContradiction
    intro w
    simp [forget,w] at hr
  exact ⟨a, inside_all h a⟩

theorem forget_insert {s : St} {v : Vec} (hv : Level s 0 7 v) :
    forget s (insert s v) = v := by
  apply ext
  intro i x
  by_cases hx : Live s 0 i x
  · rw [forget_at hx, insert_at hx]
  · have : v.val i x = 0 := Classical.byContradiction (fun a => hx (hv i x a).1)
    simp [forget,hx,this]

theorem insert_forget (h : Evidence) {s : St} {v : Vec} (hv : Level s 1 0 v) :
    insert s (forget s v) = v := by
  apply ext
  intro i r
  by_cases w : Live s 1 i r ∧ inside 0 r
  · obtain ⟨x,hx,rfl⟩ := existsX w
    rw [insert_at hx, forget_at hx]
  · have a := insert_level (forget_level h s v)
    exact Eq.trans (Classical.byContradiction (fun e => w (a i r e)))
      (Classical.byContradiction (fun e => w (hv i r e))).symm

theorem insert_add (s : St) : Additive (insert s) := by
  intro v w; apply ext; intro i r
  cases e : original (layer s i i) r <;> simp [insert,e]

theorem forget_add (s : St) : Additive (forget s) := by
  intro v w; apply ext; intro i r
  by_cases e : Live s 0 i r <;> simp [forget,e]

@[simp] theorem insert_zero (s : St) : insert s 0 = 0 := by
  apply ext; intro i r
  cases e : original (layer s i i) r <;> simp [insert,e]

@[simp] theorem forget_zero (s : St) : forget s 0 = 0 := by simp [forget]; rfl

theorem blank_degree (r : Nat) : degree (blank r) = degree r := by
  simp only [degree,blank]
  omega

theorem forget_degree (s : St) {q : Int} {v : Vec} (hv : Pure q v) : Pure q (forget s v) := by
  intro i r hr
  by_cases hl : Live s 0 i r
  · rw [← blank_degree]
    exact hv i _ (by simpa [forget,hl] using hr)
  · simp [forget,hl] at hr

theorem insert_degree (s : St) {q : Int} {v : Vec} (hv : Pure q v) : Pure q (insert s v) := by
  intro i r h
  cases e : original (layer s i i) r with
  | none => simp [insert,e] at h
  | some x =>
    have eq : blank x = r := (show x/10000 = 0 ∧ blank x = r by
      simpa [original] using List.find?_some e).2
    rw [← eq, blank_degree]
    exact hv i x (by simpa [insert,e] using h)

theorem drop (terms : List Signal) {s : St} {v : Vec} (hv : Level s 1 0 v) (j : Nat) :
    total (terms.filter clear) v j = total terms v j := by
  induction terms with
  | nil => rfl
  | cons t a ih =>
    by_cases e : clear t = true
    · rw [List.filter_cons_of_pos e]
      simp only [total,List.map_cons,List.sum_cons] at ih ⊢
      rw [ih]
    · have hz : v.val j t.1 = 0 := by
        apply Classical.byContradiction
        intro he
        apply e
        have w := (hv j t.1 he).2
        simpa only [clear, beq_iff_eq] using (show t.1%10 = 0 by
          simpa only [inside, Nat.and_zero] using w.symm)
      rw [List.filter_cons_of_neg e]
      simp [total,hz] at ih ⊢
      exact ih

theorem raise_terms {s : St} {j : Nat} {terms : List Signal}
    (h : ∀ t ∈ terms, Live s 0 j t.1) (v : Vec) :
    total terms (forget s v) j = total (terms.map push) v j := by
  induction terms with
  | nil => rfl
  | cons t a ih =>
    have ht := h t (by simp)
    have ha := ih (by intro u hu; exact h u (by simp [hu]))
    simp only [total, List.map_cons, List.sum_cons, forget_at ht, push] at ha ⊢
    rw [ha]

theorem has_source (h : Evidence) {s : St} {i j : Nat}
    (hi : i < positions s) (hj : j < positions s) {r : Nat}
    {t : Signal} (ht : t ∈ row (layer s i j) .X r) : Live s 0 j t.1 := by
  obtain ⟨a,ha,b⟩ := List.mem_filterMap.mp ht
  have e := ((allowed (specialize h s) rfl hi hj).2.2.2 a ha)
  split at b
  · next hh =>
    have eq := Option.some.inj b
    rw [← eq]
    exact ⟨hj,e.2.2.2.1,by rw [← show domain a.kind = 0 by rw [hh.1]; rfl]; exact e.2.1⟩
  · contradiction

theorem forget_chain (h : Evidence) {s : St} {v : Vec} (hv : Level s 1 0 v) :
    A s .X (forget s v) = forget s (A s .Y v) := by
  apply ext
  intro i r
  by_cases hl : Live s 0 i r
  · rw [forget_at hl, by_rows h s .X _ hl.1, by_rows h s .Y _ hl.1]
    apply MarkedGap.isum_congr
    intro j hj
    have e := (blank_matches hl.1 hj).wires r (live_X.mp hl).2
    rw [raise_terms (s:=s) (fun _ => has_source h hl.1 hj), reorder e, drop _ hv]
  · have g : Level s 0 7 (A s .X (forget s v)) := maps_level h (x:=.X) (forget_level h s v)
    have e : (A s .X (forget s v)).val i r = 0 :=
      Classical.byContradiction (fun e => hl (g i r e).1)
    rw [e]
    simp [forget,hl]

theorem insert_chain (h : Evidence) {s : St} {v : Vec} (hv : Level s 0 7 v) :
    A s .Y (insert s v) = insert s (A s .X v) := by
  have hy := insert_level hv
  have hd : Level s 1 0 (A s .Y (insert s v)) := maps_level h (x:=.Y) hy
  rw [← insert_forget h hd, ← forget_chain h hy, forget_insert hv]

#print axioms insert_chain

end ColumnBlank
