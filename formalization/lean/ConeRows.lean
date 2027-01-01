import ConeReindex

/-! Calculating the two differential actions on the same coordinates. -/

namespace ConeCodes
open ColumnTables ColumnActions
open MarkedGap (isum isum_congr)
open ThreeColumnData (Evidence specialize positions)
open ColumnModels (family Family)
open ThreeRanks (St)
open Lane

def total (terms : List Signal) (v : Vec) (j : Nat) :=
  (terms.map (fun t => sign t.2 * v.val j t.1)).sum

theorem read_row (l : Layer) (x : Role) (r : Nat) (v : Vec) (j : Nat)
    (h : ∀ t ∈ l.arrows, t.col < 50000) :
    isum 50000 (fun c => entry l.arrows x r c * v.val j c) =
      total (row l x r) v j := by
  unfold row
  generalize l.arrows = a at *
  induction a with
  | nil => simp [entry, total, zeros]
  | cons t a ih =>
    have hi := ih (by intro u hu; exact h u (by simp [hu]))
    simp only [entry, List.map_cons, List.sum_cons, Int.add_mul, isum_plus] at hi ⊢
    rw [hi]
    by_cases e : t.kind = x ∧ t.row = r
    · have g : isum 50000 (fun c => scalar t x r c * v.val j c) =
          sign t.neg * v.val j t.col := by
        rw [← select t.col 50000 (h t (by simp)) (fun c => sign t.neg * v.val j c)]
        apply isum_congr
        intro c _
        by_cases w : t.col = c <;> simp [scalar, e.1, e.2, w]
      rw [g]
      simp [total, e]
    · have g : isum 50000 (fun c => scalar t x r c * v.val j c) = 0 := by
        rw [← zeros 50000]
        apply isum_congr
        intro c _
        unfold scalar
        split <;> grind
      rw [g]
      simp [e]

theorem by_rows (h : Evidence) (s : St) (x : Role) (v : Vec)
    {i : Nat} (hi : i < positions s) (r : Nat) :
    (A s x v).val i r =
      isum (positions s) (fun j => total (row (layer s i j) x r) v j) := by
  simp only [A, maps, act, hi, ite_true]
  apply isum_congr
  intro j hj
  apply read_row
  intro t ht
  have e := ((allowed (specialize h s) rfl hi hj).2.2.2 t ht).2.2.2.1
  exact ((allowed (specialize h s) rfl hj hj).2.2.1 t.col e).1

theorem adding (a b : List Signal) (v : Vec) (j : Nat) :
    total (a++b) v j = total a v j + total b v j := by
  simp [total, List.sum_append]

theorem transport (a : List Signal) (f : Family) (b : Lane) (v : Vec) (j : Nat) :
    total (a.filterMap (moved f b)) v j = total a (extract f b v) j := by
  induction a with
  | nil => rfl
  | cons t a ih =>
    cases hp : encode f b t.1 <;>
      simp [total, moved, extract, hp] at ih ⊢ <;> omega

theorem invert (a : List Signal) (v : Vec) (j : Nat) :
    total (a.map (fun t => (t.1,!t.2))) v j = -total a v j := by
  induction a with
  | nil => rfl
  | cons t a ih =>
    cases hp : t.2 <;> simp [total, sign, hp] at ih ⊢ <;> omega

theorem one_cross (f : Family) (a : Lane) (z : Nat) (v : Vec) (j : Nat) :
    total (cross f a z) v j = (extract f a v).val j z := by
  cases hp : encode f a z <;> simp [total, cross, moved, sign, extract, hp]

theorem reorder {l r : List Signal} (h : List.Perm l r) (v : Vec) (j : Nat) :
    total l v j = total r v j := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [total] at ih ⊢; exact ih
  | swap => simp only [total, List.map_cons, List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

theorem matched {s : St} (hs : Split s) (i j : Nat) {k : Key}
    (hk : k ∈ keys (family s)) (v : Vec) :
    total (row (layer s i j) .W k.w) v j =
    total (expected (family s) k (layer s i j)) v j :=
  reorder ((compatible hs i j).2 k hk).2 v j

theorem on_base (h : Evidence) {s : St} (hs : Split s) {i z w : Nat}
    (hz : Live s 2 i z) (hk : (⟨base,z,w⟩ : Key) ∈ keys (family s)) (v : Vec) :
    (A s .W v).val i w =
      (A s .Z (unpack s v).base).val i z + (unpack s v).left.val i z +
        (unpack s v).right.val i z := by
  rw [by_rows h _ _ _ hz.1, by_rows h _ _ _ hz.1, Int.add_assoc]
  let extra := fun j => (unpack s v).left.val j z + (unpack s v).right.val j z
  refine Eq.trans ?_ (congrArg (· + extra i) rfl)
  rw [← select _ _ hz.1 extra, ← isum_plus]
  apply isum_congr
  intro j hj
  rw [matched hs i j hk]
  have b : (layer s i j).cells.contains z = true ↔ i = j := by
    rw [List.contains_iff_mem]
    by_cases e : i = j
    · subst j; exact iff_of_true hz.2.1 rfl
    · simp [layer, e, (allowed (specialize h s) rfl hz.1 hj).1 e]
  simp only [expected, adding, b, transport]
  split
  · simp only [adding, one_cross, Int.one_mul, extra]; rfl
  · simp [total, unpack]

theorem neg_isum (n : Nat) (f : Nat → Int) :
    isum n (fun i => -f i) = -isum n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [isum, isum, ih]
    omega

theorem on_side (h : Evidence) {s : St} (hs : Split s) {i : Nat} {k : Key}
    (hz : Live s 2 i k.z) (hk : k ∈ keys (family s)) (ha : k.side ≠ base) (v : Vec) :
    (A s .W v).val i k.w = -(A s .Z (part (unpack s v) k.side)).val i k.z := by
  rw [by_rows h _ _ _ hz.1, by_rows h _ _ _ hz.1, ← neg_isum]
  apply isum_congr
  intro j _
  rw [matched hs i j hk, piece]
  cases hb : k.side with
  | base => contradiction
  | left | right => simp only [expected, hb, invert, transport]

/-- W acts by exactly the differential on the two cones over Z. -/
theorem chain_pack_law (h : Evidence) {s : St} (hs : Split s) {v : Vec} {U : Nat}
    (hv : Level s 3 U v) :
    A s .W v = pack s (boundary s .Z (unpack s v)) := by
  have h1 : Level s 3 U (A s .W v) := maps_level h (x:=.W) hv
  have h2 := packed hs (boundary_level h .Z rfl (unpacked hs hv))
  apply ext
  intro i w
  by_cases hw : Live s 3 i w
  · obtain ⟨k,e⟩ := w_present hs hw
    obtain ⟨hk,ke⟩ := parsing e
    subst w
    have live := (key_live hs hk i).mpr hw
    rw [pack_at hk]
    cases k with
    | mk a z w =>
      cases a with
      | base => exact on_base h hs live hk v
      | left | right => exact on_side h hs live hk (by simp) v
  · have off (u : Vec) (hu : Level s 3 U u) : u.val i w = 0 :=
      Classical.byContradiction fun hm => hw (hu i w hm).1
    rw [off _ h1, off _ h2]

theorem pack_chain (h : Evidence) {s : St} (hs : Split s) {u : Cone} {U : Nat}
    (hu : Allowed s 2 U u) :
    A s .W (pack s u) = pack s (boundary s .Z u) := by
  rw [chain_pack_law h hs (packed hs hu), recover hs hu]

theorem unpack_chain (h : Evidence) {s : St} (hs : Split s) {v : Vec} {U : Nat}
    (hv : Level s 3 U v) :
    boundary s .Z (unpack s v) = unpack s (A s .W v) := by
  rw [chain_pack_law h hs hv, recover hs (boundary_level h .Z rfl (unpacked hs hv))]

#print axioms pack_chain
#print axioms unpack_chain
end ConeCodes
