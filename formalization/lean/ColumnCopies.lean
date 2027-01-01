import ColumnBlocks

/-!
Turn the position indices into the occurrence list of ColumnBranches.
The permutation concerns labelled blocks, including translations and
reflection bits. The indices themselves remain distinct.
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
open ColumnModels (tally counted_AB counted_C)

def listSide (s : St) (a : Part) :=
  ((List.range (positions s)).filter (emitted s a)).map fun p => (a,p)

def copies (s : St) :=
  (spine,0) :: (listSide s first ++ listSide s second)

theorem lists (s : St) (a b : Part) (p : Nat) :
    (a,p) ∈ listSide s b ↔
    a = b ∧ p < positions s ∧ emitted s b p = true := by
  simp [listSide]
  grind

theorem contains (s : St) (a : Part) (p : Nat) :
    (a,p) ∈ copies s ↔ Copy s a p := by
  cases a <;> simp [copies,lists,Copy]

theorem distinctSide (s : St) (a : Part) : (listSide s a).Nodup := by
  unfold listSide List.Nodup
  rw [List.pairwise_map]
  exact List.Pairwise.imp (fun e eq => e (congrArg Prod.snd eq))
    (List.Pairwise.filter (emitted s a) List.nodup_range)

theorem distinct (s : St) : (copies s).Nodup := by
  rw [copies,List.nodup_cons,List.nodup_append]
  refine ⟨by simp [lists],distinctSide s _,distinctSide s _,?_⟩
  rintro ⟨a,p⟩ h ⟨b,q⟩ e
  rw [lists] at h e
  simp [h.1,e.1]

theorem amount (n : Nat) (f : Nat → Bool) :
    ((List.range n).filter f).length = tally f n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ,List.filter_append, List.length_append,ih,tally]
    cases e : f n <;> simp [e]

theorem blocks (s : St) (a : Part) :
    (listSide s a).map (fun p => dest s p.1) =
    List.replicate (tally (emitted s a) (positions s)) (dest s a) := by
  rw [listSide,List.map_map]
  simp only [Function.comp_def,List.map_const',amount]

theorem interleave (n : Nat) (s : St) (d : Nat) :
    (List.replicate n (Block.mk s d false) ++ List.replicate n (Block.mk s d true)).Perm
      (ColumnBranches.replicate n (ColumnBranches.pair s d)) := by
  induction n with
  | zero => exact List.Perm.refl []
  | succ n ih =>
    rw [List.replicate_succ,List.replicate_succ,List.cons_append,
      ColumnBranches.replicate,List.replicate_succ,List.flatten_cons]
    exact List.Perm.cons _ (List.perm_middle.trans (List.Perm.cons _ ih))

def listing (s : St) := (copies s).map (fun p => dest s p.1)

theorem complete (s : St) : (listing s).Perm (ends s) := by
  cases s with
  | J | D | E | U | G => exact List.Perm.refl _
  | A k =>
    rw [listing,copies,List.map_cons,List.map_append,blocks,blocks]
    have a : tally (emitted (.A k) first) (positions (.A k)) = ThreeRanks.s k :=
      (counted_AB k).1
    have b : tally (emitted (.A k) second) (positions (.A k)) = ThreeRanks.s k :=
      (counted_AB k).1
    rw [a,b]
    exact List.Perm.cons _ (interleave _ _ _)
  | B k =>
    rw [listing,copies,List.map_cons,List.map_append,blocks,blocks]
    have a : tally (emitted (.B k) first) (positions (.B k)) = ThreeRanks.s k :=
      (counted_AB k).1
    have b : tally (emitted (.B k) second) (positions (.B k)) = ThreeRanks.s k :=
      (counted_AB k).2
    rw [a,b]
    exact List.Perm.cons _ (interleave _ _ _)
  | C k =>
    cases k with
    | zero => exact List.Perm.refl _
    | succ k =>
      rw [listing,copies,List.map_cons,List.map_append,blocks,blocks]
      have a : tally (emitted (.C (k+1)) first) (positions (.C (k+1))) =
          ThreeRanks.c (k+1) := counted_C k
      have b : tally (emitted (.C (k+1)) second) (positions (.C (k+1))) = 0 := by
        rw [← amount]
        simp [emitted, family, active]
      rw [a,b,List.replicate_zero,List.append_nil]
      exact List.Perm.refl _

open ColumnBranches (extend more grid weight value)

def step (a : Block) := (listing a.st).map (extend a)

def iter : Nat → List Block
  | 0 => [⟨.J,0,false⟩]
  | n+1 => (iter n).flatMap step

theorem perm_steps {l r : List Block} (p : List.Perm l r) :
    (l.flatMap step).Perm (r.flatMap step) := by
  induction p with
  | nil => exact .nil
  | cons _ _ ih => exact (List.Perm.refl _).append ih
  | swap a b l =>
    simp only [List.flatMap_cons,← List.append_assoc]
    exact List.perm_append_comm.append (List.Perm.refl _)
  | trans _ _ p q => exact p.trans q

theorem step_correct (l : List Block) : (l.flatMap step).Perm (more l) := by
  induction l with
  | nil => exact .nil
  | cons a t ih =>
    exact ((complete a.st).map (extend a)).append ih

theorem iterate (n : Nat) : (iter n).Perm (grid n) := by
  induction n with
  | zero => exact List.Perm.refl _
  | succ n ih => exact (perm_steps ih).trans (step_correct _)

theorem sum_eq {l r : List Block} (f : Block → Nat) (p : List.Perm l r) :
    weight f l = weight f r := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap a b l => simp only [ColumnBranches.cons]; omega
  | trans _ _ p q => exact p.trans q

theorem coefficient (g : ThreeRanks.Goal) (n : Nat) (q : Int) :
    weight (value g 0 q) (iter n) = ThreeRanks.raw g n q .J := by
  rw [sum_eq _ (iterate n),ColumnBranches.tally]

theorem ready (n : Nat) (h : 4 ≤ n) : ColumnBranches.Ready (iter n) := by
  intro a ha
  exact ColumnBranches.ready n h a ((iterate n).mem_iff.mp ha)

#print axioms complete
#print axioms distinct
#print axioms coefficient
#print axioms iterate
end ColumnHandoff
