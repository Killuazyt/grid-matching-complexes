import ColumnRawMatrix

/-!
Lift a matrix entry to an input supported at a single address with an
arbitrary integer coefficient. No divisibility or field hypothesis enters.
-/
namespace ColumnEncoding
open ColumnActions (Vec Cone A Live)
open ColumnTransport (Mask coneSign)
open ColumnTransport.Vectors (Column differential incidence)
open ColumnMaps (degree)
open ColumnModels (index family splitFamily AllModels Object)
open ColumnTransport.Rows (op)
open ThreeColumnData (Evidence positions)
open ThreeRanks (St)
open ConeCodes (part Lane)
open MarkedGap (isum isum_congr)

def spike (j c : Nat) (t : Int) : Vec :=
  ⟨fun i x => if i = j ∧ x = c then t else 0⟩

def rawSpike (j : Nat) (p : Port) (t : Int) : Cone := coneOf fun i w =>
  if w.1 = p.1 then (spike j p.2 t).val i w.2 else 0

def columnSpike (j : Nat) (u : Addr) (t : Int) : Column := columnOf fun i a =>
  if a.v = u.v ∧ a.h = u.h then (spike j u.old t).val i a.old else 0

theorem on_spike (ev : Evidence) {s : St} (o : Object) {i j c : Nat}
    (hi : i < positions s) (hc : Live s (index o) j c) (r : Nat) (t : Int) :
    (A s (op o) (spike j c t)).val i r = mat s o i j r c * t := by
  have bound := ((ColumnTables.allowed (ThreeColumnData.specialize ev s)
    rfl hc.1 hc.1).2.2.1 c hc.2.1).1
  simp only [ColumnActions.A,ColumnActions.maps,ColumnActions.act,hi,ite_true,
    ColumnActions.sum,spike]
  refine Eq.trans ?_ (ColumnTables.select j _ hc.1 (fun k => mat s o i k r c * t))
  apply isum_congr
  intro k _
  by_cases h : j = k
  · subst k
    rw [ite_eq_left rfl,Int.one_mul]
    refine Eq.trans ?_ (ColumnTables.select c _ bound (fun x => mat s o i j r x * t))
    apply isum_congr
    intro x _
    by_cases e : x = c <;> simp [e,Ne.symm,mat]
  · simp [h,Ne.symm h,ColumnTables.zeros]

theorem slice_column (j : Nat) (u : Addr) (t : Int) (h : Mask) (v : Lane) :
    part (columnSpike j u t h) v =
      if v = u.v ∧ h = u.h then spike j u.old t else 0 := by
  apply ColumnActions.ext
  intro i c
  change old (columnSpike j u t) i ⟨c,h,v⟩ = _
  rw [columnSpike,old_of]
  split <;> rfl

theorem slice_raw (j : Nat) (w : Port) (t : Int) (v : Lane) :
    part (rawSpike j w t) v = if v = w.1 then spike j w.2 t else 0 := by
  apply ColumnActions.ext
  intro i c
  change packed (rawSpike j w t) i (v,c) = _
  rw [rawSpike,packed_of]
  split <;> rfl

private theorem select_mask (a : Mask) (f : Mask → Int) :
    ((List.finRange 8).map fun h => if h = a then f h else 0).sum = f a := by
  have nd := List.nodup_finRange 8
  have mem := List.mem_finRange a
  generalize List.finRange 8 = l at nd mem ⊢
  induction l with
  | nil => contradiction
  | cons h l ih =>
    rw [List.nodup_cons] at nd
    rw [List.map_cons,List.sum_cons]
    rcases List.mem_cons.mp mem with rfl|ha
    · rw [ite_eq_left rfl,sum_zero,Int.add_zero]
      intro k hk
      apply ite_eq_right
      intro e
      exact nd.1 (e ▸ hk)
    · have e : h ≠ a := fun e => nd.1 (e ▸ ha)
      rw [ite_eq_right e,Int.zero_add,ih nd.2 ha]

theorem spike_bits (i j : Nat) (a u : Addr) (t : Int) :
    ((List.finRange 8).map fun k =>
      incidence (degree a.old) k a.h * old (columnSpike j u t) i {a with h := k}).sum =
      if a.v = u.v then diagonal i j a u * incidence (degree u.old) u.h a.h * t else 0 := by
  by_cases h : a.v = u.v
  · rw [ite_eq_left h]
    by_cases c : i = j ∧ a.old = u.old
    · rw [diagonal,ite_eq_left c,Int.one_mul]
      refine Eq.trans ?_ (select_mask u.h (fun k => incidence (degree u.old) k a.h * t))
      apply congrArg List.sum
      apply List.map_congr_left
      intro k _
      by_cases e : k = u.h <;> simp [columnSpike,old_of,spike,c.1,c.2,h,e]
    · rw [diagonal,ite_eq_right c,Int.zero_mul,Int.zero_mul]
      apply sum_zero
      intro k _
      simp [columnSpike,old_of,spike,c]
  · rw [ite_eq_right h]
    apply sum_zero
    intro k _
    simp [columnSpike,old_of,h]

theorem spike_base (i j : Nat) (a u : Addr) (t : Int) :
    (if a.v = .base then old (columnSpike j u t) i {a with v := .left} +
          old (columnSpike j u t) i {a with v := .right} else 0) =
      (if a.v = .base ∧ u.v ≠ .base then sameEntry i j a u else 0) * t := by
  by_cases e : a.h = u.h <;> by_cases g : i = j ∧ a.old = u.old <;> cases w : u.v <;>
    simp [columnSpike,old_of,spike,w,e,g,sameEntry,diagonal] <;> split <;> simp

theorem column_action (ev : Evidence) {s : St} {i j : Nat} {a u : Addr}
    (ha : Active s i a) (hu : Active s j u) (t : Int) :
    old (differential s 0 (columnSpike j u t)) i a = columnEntry s i j a u * t := by
  rw [d_row,spike_base,spike_bits,slice_column,columnEntry,coneEntry,Int.add_mul]
  have action := on_spike ev .source ha.1.1 hu.1 a.old t
  change (A s .X (spike j u.old t)).val i a.old = _ at action
  by_cases v : a.v = u.v <;> by_cases h : a.h = u.h <;>
    simp [v,h,horizontalEntry,ColumnActions.preserve_zero,action,Int.add_mul,Int.mul_assoc]

theorem raw_spike_ne {i j : Nat} {p w : Port} {t : Int}
    (h : packed (rawSpike j w t) i p ≠ 0) : i = j ∧ p = w := by
  simp only [rawSpike,packed_of,spike] at h
  split at h
  · next hp =>
    split at h
    · next e => exact ⟨e.1,Prod.ext hp e.2⟩
    · contradiction
  · contradiction

theorem raw_spike_full (ev : Evidence) {s : St} {j : Nat} {w : Port}
    (hw : Present s j w) (t : Int) : Raw s 7 (rawSpike j w t) := by
  apply (raw_iff ev).mpr
  intro i p ne
  obtain ⟨rfl,rfl⟩ := raw_spike_ne ne
  have full : ∀ k : Mask, k.val &&& 7 = k.val := by decide +kernel
  exact ⟨hw,(ConeCodes.mask_union ..).mpr
    ⟨full ⟨_,ColumnTransport.live_mask ev hw.1⟩,full ⟨_,ColumnTransport.lane_bound _⟩⟩⟩

theorem actual_cone {s : St} {U : Nat} {u : Cone} (h : Raw s U u) :
    rawD s u = ColumnActions.boundary s .Y u := by
  unfold Raw rawD at *
  split at h
  · next e => rw [ite_eq_left e]
  · next e =>
    rw [ite_eq_right e,ColumnActions.boundary,h.2.1,h.2.2,ColumnActions.preserve_zero]
    apply ColumnActions.cone_ext <;> apply ColumnActions.ext <;> intro i r <;>
      simp

theorem raw_row (s : St) (u : Cone) (i : Nat) (p : Port) :
    packed (ColumnActions.boundary s .Y u) i p =
      (if p.1 = .base then packed u i (.left,p.2) + packed u i (.right,p.2) else 0) +
        coneSign p.1 * (A s .Y (part u p.1)).val i p.2 := by
  rcases p with ⟨v,x⟩
  cases v <;> simp [packed,part,ColumnActions.boundary,coneSign] <;> omega

theorem raw_base (i j : Nat) (p w : Port) (t : Int) :
    (if p.1 = .base then packed (rawSpike j w t) i (.left,p.2) +
          packed (rawSpike j w t) i (.right,p.2) else 0) =
      (if p.1 = .base ∧ w.1 ≠ .base then (if i = j ∧ p.2 = w.2 then (1:Int) else 0)
        else 0) * t := by
  by_cases g : i = j ∧ p.2 = w.2 <;> cases v : w.1 <;>
    simp [rawSpike,packed_of,spike,v,g] <;> split <;> simp

theorem raw_action (ev : Evidence) {s : St} {i j : Nat} {p w : Port}
    (hp : Present s i p) (hw : Present s j w) (t : Int) :
    packed (rawD s (rawSpike j w t)) i p = rawEntry s i j p w * t := by
  rw [actual_cone (raw_spike_full ev hw t),raw_row,raw_base,slice_raw,rawEntry,
    coneEntry,Int.add_mul]
  have action := on_spike ev .raw hp.1.1 hw.1 p.2 t
  change (A s .Y (spike j w.2 t)).val i p.2 = _ at action
  by_cases e : p.1 = w.1 <;> simp [e,ColumnActions.preserve_zero,action,Int.mul_assoc]

theorem dec_spike (am : AllModels) {s : St} {j : Nat} {u : Addr} {w : Port}
    (h : Rel s j u w) (t : Int) :
    dec s (rawSpike j w t) = columnSpike j u t := by
  apply column_ext
  intro i a
  by_cases e : i = j ∧ a = u
  · rcases e with ⟨rfl,rfl⟩
    rw [at_dec h]
    simp [rawSpike,packed_of,columnSpike,old_of,spike]
  · have zero : old (dec s (rawSpike j w t)) i a = 0 := by
      apply Classical.byContradiction
      intro ne
      obtain ⟨p,hp,hn⟩ := dec_nonzero ne
      obtain ⟨rfl,rfl⟩ := raw_spike_ne hn
      exact e ⟨rfl,same_addr am hp h⟩
    rw [zero,columnSpike,old_of]
    dsimp only [spike]
    split
    · next v =>
      apply Eq.symm
      apply ite_eq_right
      intro q
      exact e ⟨q.1,ColumnTransport.Address.mk.injEq .. |>.mpr ⟨q.2,v.2,v.1⟩⟩
    · rfl

theorem spike_chain (ev : Evidence) (am : AllModels) {s : St} {j : Nat} {w : Port}
    (hw : Present s j w) (t : Int) :
    dec s (rawD s (rawSpike j w t)) = differential s 0 (dec s (rawSpike j w t)) := by
  apply column_ext
  intro i a
  by_cases ha : Active s i a
  · obtain ⟨p,r,_⟩ := connect am ha
    obtain ⟨u,c⟩ := lift_port am hw
    rw [at_dec r,raw_action ev r.2.1 hw,dec_spike am c,column_action ev ha c.1,
      matching ev am r c]
  · have van {z : Column} (hz : On s 7 z) : old z i a = 0 :=
      Classical.byContradiction fun ne => ha (on_iff.mp hz i a ne).1
    have h := raw_spike_full ev hw t
    rw [van (dec_level ev am (rawD_level ev h)),van (d_level ev (dec_level ev am h))]

#print axioms spike_chain
end ColumnEncoding
