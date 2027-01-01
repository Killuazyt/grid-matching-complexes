import ColumnTuple

/-!
The two directions of the change of coordinates commute with
the integral differentials. The tuple has the ordinary X action in
each indicated copy. All absent copies are extended by zero.
-/
namespace ColumnHandoff
open ColumnTables ColumnActions
open ColumnModels (Family family residue atPos)
open ColumnMaps (degree Pure Additive)
open ColumnBranches (Block ends)
open ColumnStart (mask)
open ConeCodes (row Signal layer total by_rows)
open ThreeColumnData (positions tables period Evidence)
open ThreeRanks (St)
open Part
open MarkedGap (isum isum_congr)
open ConeCodes (reorder)

def diff (s : St) (v : Tuple) : Tuple := ⟨fun a p =>
  A (Target s a) .X (v.atPart a p)⟩

theorem op_cod (f : Family) : codomain (op f) = domain (op f) := by
  cases f <;> rfl

theorem output_d (ev : Evidence) {s : St} {U : Nat} {v : Vec}
    (h : Level s (Index s) U v) :
    Level s (Index s) U (A s (op (family s)) v) := by
  have e := maps_level ev (x:=op (family s)) h
  rw [op_cod] at e
  exact e

theorem next_live (ev : Evidence) {s : St} {U : Nat} {w : Tuple}
    (h : AtLevel s U w) {a : Part} {p j x : Nat}
    (e : ((diff s w).atPart a p).val j x ≠ 0) : Active s a p j x := by
  have cp : Copy s a p := by
    apply Classical.byContradiction
    intro hn
    simp [diff,only_active h hn,preserve_zero] at e
  exact ⟨cp,(maps_level ev (x:=.X) (whole_part h ev a p) j x e).1⟩

theorem untangle (l : List Signal) (f : Family) (a : Part) (v : Vec) (j : Nat) :
    total (l.filterMap (passed f a)) v j = total l (extract f a v) j := by
  induction l with
  | nil => rfl
  | cons t l ih =>
    cases hp : encode f a t.1 <;>
      simp [total, passed, extract, hp] at ih ⊢ <;> omega

theorem new_row {s : St} {k : Key} (hk : k ∈ keys (family s))
    {i j : Nat} (hi : i < positions s) (hj : j < positions s) (v : Vec) :
    total (row (layer s i j) (op (family s)) k.out) v j =
    total (row (inputOn (family s) (residue s) (atPos s j) (decide (i=j))
      (layer (nextState s) i j) k.side) .X k.x) (extract (family s) k.side v) j := by
  rw [reorder ((bridge s hi hj).2.2 k hk).2,untangle]

theorem pad_zero {s : St} {v : Vec} (hv : Level (nextState s) 0 7 v)
    (l : List Signal) : total l v (positions s) = 0 := by
  have e : ∀ x, v.val (positions s) x = 0 := by
    intro x
    exact Classical.byContradiction fun h =>
      Nat.lt_irrefl _ (no_pad (s:=s) (hv _ _ h).1)
  induction l with
  | nil => rfl
  | cons t l ih => simp [total,e] at ih ⊢; exact ih

theorem principal_row (ev : Evidence) {s : St} {k : Key} (hk : k ∈ keys (family s))
    (a : k.side = spine) {i U : Nat} {v : Vec} (hv : Level s (Index s) U v)
    (hi : i < positions s) :
    (A s (op (family s)) v).val i k.out =
    (A (nextState s) .X (extract (family s) spine v)).val i k.x := by
  obtain ⟨n,m⟩ := sizes s
  rw [by_rows ev _ _ _ hi,by_rows ev _ _ _ (Nat.lt_of_lt_of_le hi n)]
  let b := fun j => total (row (layer (nextState s) i j) .X k.x) (extract (family s) spine v) j
  have p : Level (nextState s) 0 7 (extract (family s) spine v) :=
    whole_part (split_level hv) ev spine 0
  refine Eq.trans (b:=isum (positions s) b) ?_ ?_
  · apply isum_congr
    intro j hj
    rw [new_row hk hi hj,a]
    rfl
  · change _ = isum (positions (nextState s)) b
    rcases (show positions (nextState s) = positions s ∨
      positions (nextState s) = positions s + 1 by omega) with e|e
    · rw [e]
    · rw [e,isum]
      exact (congrArg (isum (positions s) b + ·) (pad_zero p _)).trans
        (Int.add_zero _) |>.symm

theorem side_row (ev : Evidence) {s : St} {k : Key} (hk : k ∈ keys (family s))
    (a : k.side ≠ spine) {p : Nat} (cp : Copy s k.side p) (v : Vec) :
    (A s (op (family s)) v).val p k.out =
    (A (Target s k.side) .X ((splitVec s v).atPart k.side p)).val 0 k.x := by
  have ct := cp
  rw [Copy,ite_eq_right a] at ct
  obtain ⟨hp,he⟩ := ct
  have n := tiny s a
  rw [by_rows ev _ _ _ hp,by_rows ev _ _ _ (show 0 < positions (Target s k.side) by omega),n]
  simp only [isum, Int.zero_add]
  let t := total (row (external (family s) k.side) .X k.x) (extract (family s) k.side v)
  have b : t p = total (row (layer (Target s k.side) 0 0) .X k.x)
      ((splitVec s v).atPart k.side p) 0 := by
    simp only [t,external,Target,dest,ite_eq_right a,splitVec,cp,ite_true,total]
  rw [← b,← select _ _ hp t]
  apply isum_congr
  intro j hj
  rw [new_row hk hp hj]
  by_cases w : p = j
  · subst j
    unfold emitted at he
    simp [inputOn, firing, he, a, t]
  · simp [inputOn,firing,a,w,row,total]

theorem split_chain (ev : Evidence) {s : St} {U : Nat} {v : Vec}
    (hv : Level s (Index s) U v) :
    splitVec s (A s (op (family s)) v) = diff s (splitVec s v) := by
  apply tup
  intro a p
  apply ext
  intro j x
  by_cases h : Active s a p j x
  · obtain ⟨k,hk,rfl,rfl⟩ := encode_live h
    rw [split_at hk _ h]
    by_cases b : k.side = spine
    · have e : p = 0 := by simpa [Copy,b] using h.1
      have l := (coords h).1
      rw [address,ite_eq_left b] at l ⊢
      rw [principal_row ev hk b hv l,e,b]
      rfl
    · have z := h.2.1
      rw [tiny s b] at z
      rw [address,ite_eq_right b,show j = 0 by omega]
      exact side_row ev hk b h.1 v
  · exact Eq.trans (Classical.byContradiction (fun e =>
        h (split_nonzero (output_d ev hv) e)))
      (Classical.byContradiction (fun e => h (next_live ev (split_level hv) e))).symm

theorem diff_level (ev : Evidence) {s : St} {w : Tuple} {U : Nat}
    (h : AtLevel s U w) : AtLevel s U (diff s w) := by
  rw [← split_fuse h,← split_chain ev (fuse_level h)]
  exact split_level (output_d ev (fuse_level h))

theorem fuse_chain (ev : Evidence) {s : St} {w : Tuple} {U : Nat}
    (hw : AtLevel s U w) :
    fuse s (diff s w) = A s (op (family s)) (fuse s w) := by
  have h := split_chain ev (fuse_level hw)
  rw [split_fuse hw] at h
  exact (congrArg (fuse s) h.symm).trans (fuse_split (output_d ev (fuse_level hw)))

def Isomorphism : Prop := ∀ s : St,
  Additive (fuse s) ∧ Additive (splitVec s) ∧
  ∀ U : Nat,
  (∀ v : Vec, Level s (Index s) U v →
    AtLevel s U (splitVec s v) ∧
    (∀ q, Pure q v → AtDegree s q (splitVec s v)) ∧
    fuse s (splitVec s v) = v ∧
    splitVec s (A s (op (family s)) v) = diff s (splitVec s v)) ∧
  (∀ w : Tuple, AtLevel s U w →
    Level s (Index s) U (fuse s w) ∧
    (∀ q, AtDegree s q w → Pure q (fuse s w)) ∧
    splitVec s (fuse s w) = w ∧
    fuse s (diff s w) = A s (op (family s)) (fuse s w))

theorem isomorphism (ev : Evidence) : Isomorphism :=
  fun s => ⟨fuse_add s,split_add s,fun _ =>
    ⟨fun _ h => ⟨split_level h,fun _ => split_degree h,fuse_split h,split_chain ev h⟩,
     fun _ h => ⟨fuse_level h,fun _ => fuse_degree h,split_fuse h,fuse_chain ev h⟩⟩⟩

#print axioms isomorphism
end ColumnHandoff
