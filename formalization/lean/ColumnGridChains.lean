import ColumnFaces

/-!
The ambient word set is finite. Sum over precisely the nonzero
coordinates of an arbitrary homogeneous integer chain and obtain the
usual augmented simplicial boundary, with the same formula at each
sublevel. This rules out any need for a finite-support hypothesis.
-/
namespace ColumnSpace.Grid
open ConeCodes (Lane)
open ColumnMaps (Additive)
open Raw (scal sumV)
variable {A B : Type}

def product (l : List A) (t : List B) := l.flatMap fun a => t.map (fun b => (a,b))

theorem mem_product (l : List A) (t : List B) (a : A) (b : B) :
    (a,b) ∈ product l t ↔ a ∈ l ∧ b ∈ t := by
  simp [product]

theorem nodup_product {l : List A} {t : List B} (hl : l.Nodup) (ht : t.Nodup) :
    (product l t).Nodup := by
  induction l with
  | nil => simp [product]
  | cons a l ih =>
    obtain ⟨ha,h⟩ := List.nodup_cons.mp hl
    rw [product,List.flatMap_cons,List.nodup_append]
    refine ⟨?_,ih h,?_⟩
    · rw [List.Nodup,List.pairwise_map]
      exact ht.imp (fun ne e => ne (congrArg Prod.snd e))
    · rintro x hx y hy rfl
      obtain ⟨b,_,rfl⟩ := List.mem_map.mp hx
      exact ha ((mem_product l t a b).mp hy).1

theorem product_len (l : List A) (t : List B) :
    (product l t).length = l.length*t.length := by
  induction l with
  | nil => simp [product]
  | cons a l ih =>
    change ((t.map fun b => (a,b)) ++ product l t).length = _
    rw [List.length_append,List.length_map,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]

def lanes : List Lane := [.base,.left,.right]

def words : (n : Nat) → List (Words n)
  | 0 => [()]
  | n+1 => product (List.finRange 8) (product lanes (words n))

theorem all_words (n : Nat) (w : Words n) : w ∈ words n := by
  induction n with
  | zero =>
    change (w : Unit) ∈ [()]
    exact List.mem_singleton.mpr (@Subsingleton.elim Unit _ w ())
  | succ n ih =>
    obtain ⟨h,v,w⟩ := w
    exact (mem_product _ _ h (v,w)).mpr
      ⟨List.mem_finRange _,(mem_product _ _ v w).mpr ⟨by cases v <;> simp [lanes],ih w⟩⟩

theorem words_once (n : Nat) : (words n).Nodup := by
  induction n with
  | zero => exact List.pairwise_singleton _ _
  | succ n ih => exact nodup_product (List.nodup_finRange _) (nodup_product (by decide) ih)

theorem words_count (n : Nat) : (words n).length = 24^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (product (List.finRange 8) (product lanes (words n))).length = _
    rw [product_len,product_len,ih,Nat.pow_succ,List.length_finRange,
      show lanes.length = 3 by decide,← Nat.mul_assoc,Nat.mul_comm]

def support (n : Nat) (z : V (Words n)) := (words n).filter fun w => z w != 0

theorem supported (n : Nat) (z : V (Words n)) (w : Words n) :
    w ∈ support n z ↔ z w ≠ 0 := by simp [support,all_words]

theorem support_once (n : Nat) (z : V (Words n)) : (support n z).Nodup :=
  List.Pairwise.filter _ (words_once n)

theorem expand (n : Nat) (z : V (Words n)) :
    z = sumV (support n z) (fun w => scal (z w) (atom w)) := by
  funext y
  unfold sumV
  by_cases e : z y = 0
  · rw [e]
    symm
    apply sum_zero
    intro w hw
    have ne : w ≠ y := by rintro rfl; exact (supported n z w).mp hw e
    simp [scal,atom,ne]
  · rw [select (support_once n z) ((supported n z y).mpr e) _
      (by intro w _ ne; simp [scal,atom,ne])]
    simp [scal,atom]

theorem integer_linear {f : V A → V B} (hf : Additive f) (c : Int) (v : V A) :
    f (scal c v) = scal c (f v) := by
  have step {I : Type} (m : Int) (w : V I) : scal (m+1) w = scal m w + w := by
    funext i
    simp [scal,Int.add_mul]
  have neg {I : Type} (m : Int) (w : V I) : scal (-m) w = -scal m w := by
    funext i
    exact Int.neg_mul ..
  have a : ∀ d : Nat, f (scal d v) = scal d (f v) := by
    intro d
    induction d with
    | zero => simp [add_zero hf]
    | succ d ih => rw [Int.natCast_succ,step,step,hf,ih]
  cases c with
  | ofNat d => exact a d
  | negSucc d =>
    rw [Int.negSucc_eq,←Int.natCast_succ,neg,neg,add_neg hf,a]

theorem summed {f : V A → V B} (hf : Additive f) (l : List A) (z : V A) :
    f (sumV l (fun w => scal (z w) (atom w))) =
    sumV l (fun w => scal (z w) (f (atom w))) := by
  rw [Raw.sumV_map hf]
  exact Raw.sumV_congr _ (fun _ => integer_linear hf _ _)

theorem basis_expansion (n : Nat) (q : Int) (z : V (Words n)) :
    (grid n).d q z =
      sumV (support n z) (fun w => scal (z w) ((grid n).d q (atom w))) :=
  (congrArg ((grid n).d q) (expand n z)).trans
    (summed ((grid_good n).d_add q) (support n z) z)

/-- Every input and output is an actual matching in the indicated
sublevel. The inner sum uses the prescribed ordering of edges. -/
theorem integral_boundary (n : Nat) {U : Nat} (hU : U < 8) {q : Int} {z : V (Words n)}
    (hz : (grid n).ok U q z) (y : Words n) :
    (grid n).d q z y =
      ((support n z).map fun w => z w *
        ((List.range (edges n w).length).map fun i =>
          if (edges n w).eraseIdx i = edges n y then (-1:Int)^i else 0).sum).sum := by
  rw [basis_expansion]
  unfold sumV
  apply congrArg List.sum
  apply List.map_congr_left
  intro w hw
  have t := (grid_ok n hU q z).mp hz w ((supported n z w).mp hw)
  simp only [scal,t.2.2,matrix,boundary]

/-- The sum can use the same fixed finite universe for every chain. -/
theorem entire_boundary (n : Nat) {U : Nat} (hU : U < 8) {q : Int} {z : V (Words n)}
    (hz : (grid n).ok U q z) (y : Words n) :
    (grid n).d q z y = ((words n).map fun w => z w * boundary (edges n w) (edges n y)).sum := by
  rw [integral_boundary n hU hz y]
  unfold support
  generalize words n = l
  induction l with
  | nil => rfl
  | cons a l ih =>
    by_cases h : z a = 0
    · simp only [List.filter_cons,h,bne_self_eq_false,Bool.false_eq_true,↓reduceIte,
        List.map_cons,List.sum_cons,Int.zero_mul,Int.zero_add,ih]
    · simp only [List.filter_cons,bne_iff_ne,h,ne_eq,not_false_eq_true,↓reduceIte,
        List.map_cons,List.sum_cons,ih]
      rfl

#print axioms all_words
#print axioms words_count
#print axioms support_once
#print axioms integral_boundary
#print axioms entire_boundary
end ColumnSpace.Grid
