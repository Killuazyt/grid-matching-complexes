import ColumnRawLink

/-! Support, grading and the two inverses. The support predicates on the
two sides use the actual labels, including either of the external cones. -/
namespace ColumnEncoding
open ColumnActions (Vec Cone Live Level Allowed)
open ColumnMaps (degree ConePure)
open ColumnModels (family splitFamily AllModels)
open ColumnTransport (Mask label grade)
open ColumnTransport.Vectors (Column Pure)
open ConeCodes (Lane mask raiseBy part)
open ThreeColumnData (Evidence)
open ThreeRanks (St)

theorem on_iff {s : St} {U : Nat} {z : Column} :
    On s U z ↔ ∀ i a, old z i a ≠ 0 →
      Active s i a ∧ label a &&& U = label a := by
  constructor
  · intro h i a ne
    obtain ⟨l,o,m,g⟩ := h a.h a.v i a.old ne
    exact ⟨⟨l,o,m⟩,g⟩
  · intro h k v i c ne
    obtain ⟨⟨l,o,m⟩,g⟩ := h i ⟨c,k,v⟩ ne
    exact ⟨l,o,m,g⟩

theorem pure_iff {q : Int} {z : Column} :
    Pure 0 q z ↔ ∀ i a, old z i a ≠ 0 → grade degree a = q := by
  have f : (fun c => degree c + 0) = degree := by funext; simp
  unfold ColumnTransport.Vectors.Pure
  rw [f]
  exact ⟨fun h i a => h a.h a.v i a.old,fun h k v i c => h i ⟨c,k,v⟩⟩

theorem cone_pure {q : Int} {u : Cone} :
    ConePure q u ↔ ∀ i p, packed u i p ≠ 0 → degree p.2 + raiseBy p.1 = q := by
  rw [ColumnMaps.pure_part]
  constructor
  · intro h i p ne
    rw [h p.1 i p.2 ne,Int.sub_add_cancel]
  · intro h v i c ne
    have a : degree c + raiseBy v = q := h i (v,c) ne
    omega

private theorem bits_fit : ∀ h : Mask,
    (h.val &&& 3 = 0 ↔ h.val &&& 4 = h.val) ∧
    (h.val &&& 6 = 0 ↔ h.val &&& 1 = h.val) := by
  decide +kernel

theorem raw_iff (ev : Evidence) {s : St} {U : Nat} {u : Cone} :
    Raw s U u ↔ ∀ i p, packed u i p ≠ 0 →
      Present s i p ∧ packedMask p &&& U = packedMask p := by
  simp only [packedMask,ConeCodes.mask_union]
  constructor
  · intro h i p ne
    rcases p with ⟨v,c⟩
    unfold Raw at h
    split at h
    · next split =>
      obtain ⟨b,l,r,h4,h1,e3,e6⟩ := h
      cases v
      · exact ⟨⟨(b _ _ ne).1,Nat.and_zero _,fun _ => rfl⟩,(b _ _ ne).2,Nat.zero_and _⟩
      · obtain ⟨lt,inside⟩ := l i c ne
        have g := bits_fit ⟨c%10,ColumnTransport.live_mask ev lt⟩
        refine ⟨⟨lt,g.1.mpr (h4 _ _ ne).2,by simp [split]⟩,inside,?_⟩
        exact Classical.byContradiction fun h => ne (by simp [packed,part,e3 h])
      · obtain ⟨lt,inside⟩ := r i c ne
        have g := bits_fit ⟨c%10,ColumnTransport.live_mask ev lt⟩
        refine ⟨⟨lt,g.2.mpr (h1 _ _ ne).2,by simp [split]⟩,inside,?_⟩
        exact Classical.byContradiction fun h => ne (by simp [packed,part,e6 h])
    · cases v
      · exact ⟨⟨(h.1 _ _ ne).1,Nat.and_zero _,fun _ => rfl⟩,(h.1 _ _ ne).2,Nat.zero_and _⟩
      · simp [packed,part,h.2.1] at ne
      · simp [packed,part,h.2.2] at ne
  · intro h
    have lev (a : Lane) : Level s 1 U (part u a) := by
      intro i c ne
      obtain ⟨p,ins,_⟩ := h i (a,c) ne
      exact ⟨p.1,ins⟩
    unfold Raw
    split
    · refine ⟨lev .base,lev .left,lev .right,?_,?_,?_,?_⟩
      · intro i c ne
        have a := (h i (.left,c) ne).1
        exact ⟨a.1,(bits_fit ⟨_,ColumnTransport.live_mask ev a.1⟩).1.mp a.2.1⟩
      · intro i c ne
        have a := (h i (.right,c) ne).1
        exact ⟨a.1,(bits_fit ⟨_,ColumnTransport.live_mask ev a.1⟩).2.mp a.2.1⟩
      · intro e
        apply ColumnActions.ext
        intro i c
        exact Classical.byContradiction fun ne => e (h i (.left,c) ne).2.2
      · intro e
        apply ColumnActions.ext
        intro i c
        exact Classical.byContradiction fun ne => e (h i (.right,c) ne).2.2
    · next e =>
      have f := Bool.eq_false_iff.mpr e
      refine ⟨lev .base,?_,?_⟩
      · apply ColumnActions.ext
        intro i c
        exact Classical.byContradiction fun ne =>
          (show Lane.left ≠ Lane.base by decide) ((h i (.left,c) ne).1.2.2 f)
      · apply ColumnActions.ext
        intro i c
        exact Classical.byContradiction fun ne =>
          (show Lane.right ≠ Lane.base by decide) ((h i (.right,c) ne).1.2.2 f)

variable {s : St} {U : Nat} {z : Column} {u : Cone} {q : Int}

theorem enc_level (ev : Evidence) (am : AllModels) (h : On s U z) :
    Raw s U (enc s z) := by
  apply (raw_iff ev).mpr
  intro i p ne
  obtain ⟨a,r,n⟩ := enc_nonzero ne
  refine ⟨r.2.1,?_⟩
  rw [(metadata am r).1]
  exact (on_iff.mp h i a n).2

theorem dec_level (ev : Evidence) (am : AllModels) (h : Raw s U u) :
    On s U (dec s u) := by
  apply on_iff.mpr
  intro i a ne
  obtain ⟨p,r,n⟩ := dec_nonzero ne
  refine ⟨r.1,?_⟩
  rw [← (metadata am r).1]
  exact ((raw_iff ev).mp h i p n).2

theorem enc_degree (ev : Evidence) (am : AllModels) (h : On s U z) (p : Pure 0 q z) :
    ConePure q (enc s z) := by
  apply cone_pure.mpr
  intro i w ne
  have hw := ((raw_iff ev).mp (enc_level ev am h) i w ne).1
  obtain ⟨a,r⟩ := lift_port am hw
  rw [at_enc am r] at ne
  rw [(metadata am r).2]
  exact pure_iff.mp p i a ne

theorem dec_degree (ev : Evidence) (am : AllModels) (h : Raw s U u) (p : ConePure q u) :
    Pure 0 q (dec s u) := by
  apply pure_iff.mpr
  intro i a ne
  have ha := (on_iff.mp (dec_level ev am h) i a ne).1
  obtain ⟨w,r,m⟩ := connect am ha
  rw [at_dec r] at ne
  rw [← m.2]
  exact cone_pure.mp p i w ne

theorem enc_dec (ev : Evidence) (am : AllModels) (h : Raw s U u) :
    enc s (dec s u) = u := by
  apply raw_ext
  intro i p
  by_cases hp : Present s i p
  · obtain ⟨a,r⟩ := lift_port am hp
    rw [at_enc am r,at_dec r]
  · have van {v : Cone} (hv : Raw s U v) : packed v i p = 0 :=
      Classical.byContradiction fun ne => hp (((raw_iff ev).mp hv i p ne).1)
    rw [van (enc_level ev am (dec_level ev am h)),van h]

theorem dec_enc (ev : Evidence) (am : AllModels) (h : On s U z) :
    dec s (enc s z) = z := by
  apply column_ext
  intro i a
  by_cases ha : Active s i a
  · obtain ⟨p,r,_⟩ := connect am ha
    rw [at_dec r,at_enc am r]
  · have van {w : Column} (hw : On s U w) : old w i a = 0 :=
      Classical.byContradiction fun ne => ha (on_iff.mp hw i a ne).1
    rw [van (dec_level ev am (enc_level ev am h)),van h]

#print axioms enc_dec
#print axioms dec_enc
#print axioms enc_degree
#print axioms dec_degree
end ColumnEncoding
