import GridOrder
import ColumnClasses

/-!
Read a list of integer multiples of oriented matchings in word
coordinates. Different presentations of the same chain are allowed.
-/
namespace GridPresentation
open ColumnSpace (Words V grid grid_good full)
open ColumnSpace.Grid
open ColumnSpace.Raw (scal)
variable {n : Nat} {q : Int} {c : Chain} {t : Face}

theorem coeff_out (h : Valid n q c) (a : ¬Legal n q t) : coeff c t = 0 := by
  apply sum_zero
  intro x hx
  have b : x.2 ≠ t := fun e => a (e ▸ h x hx)
  simp [b]

theorem del_out (h : Valid n q c) (a : ¬Legal n (q-1) t) : del c t = 0 := by
  apply sum_zero
  intro x hx
  rw [boundary_off ?_,Int.mul_zero]
  intro i hi eq
  exact a (eq ▸ remains (h x hx) hi)

theorem coeff_append (c d : Chain) (t : Face) :
    coeff (c++d) t = coeff c t + coeff d t := by
  simp only [coeff,List.map_append,List.sum_append]

def read (n : Nat) (c : Chain) : V (Words n) := fun w => coeff c (edges n w)

theorem read_add (n : Nat) (c d : Chain) : read n (c++d) = read n c + read n d := by
  funext w
  exact coeff_append c d _

theorem read_ok (h : Valid n q c) : (grid n).ok 7 q (read n c) := by
  apply (grid_ok n full _ _).mpr
  intro w hw
  have e : Legal n q (edges n w) := Classical.byContradiction fun a => hw (coeff_out h a)
  exact (face_full _ _ _).mpr ⟨e.1,e.2.2⟩

theorem read_cons (n : Nat) (r : Int) (w : Words n) (c : Chain) :
    read n ((r,edges n w)::c) = scal r (atom w) + read n c := by
  funext y
  have e : edges n w = edges n y ↔ w = y :=
    ⟨fun a => unique_word n w y (List.Perm.of_eq a), congrArg _⟩
  by_cases a : w = y <;> simp [read,coeff,scal,atom,e,a]

theorem read_d (h : Valid n q c) (y : Words n) :
    (grid n).d q (read n c) y = del c (edges n y) := by
  induction c with
  | nil =>
    have e : read n [] = 0 := by funext i; rfl
    rw [e,ColumnSpace.add_zero ((grid_good n).d_add _)]
    rfl
  | cons a c ih =>
    obtain ⟨r,l⟩ := a
    have m := h _ (List.mem_cons_self ..)
    obtain ⟨w,rfl⟩ := represents (l:=l) m
    have g : Valid n q c := fun a e => h a (.tail _ e)
    have b : (grid n).d q (atom w) y = boundary (edges n w) (edges n y) := by
      rw [m.2.2]
      exact matrix _ _ _
    rw [read_cons,(grid_good n).d_add _ _ _,integer_linear ((grid_good n).d_add q)]
    change r*((grid n).d q (atom w)) y + (grid n).d q (read n c) y = _
    rw [b,ih g]
    rfl

def write (n : Nat) (z : V (Words n)) : Chain :=
  (support n z).map fun w => (z w, edges n w)

theorem write_ok {z : V (Words n)} (h : (grid n).ok 7 q z) : Valid n q (write n z) := by
  intro a ha
  obtain ⟨w,g,rfl⟩ := List.mem_map.mp ha
  have l := (grid_ok n full q z).mp h w ((supported n z w).mp g)
  exact ⟨l.1,sorted _ _,l.2.2⟩

theorem read_write (n : Nat) (z : V (Words n)) : read n (write n z) = z := by
  funext y
  simp only [read,coeff,write,List.map_map,Function.comp_def]
  have t (w : Words n) (_ : w ∈ support n z) (e : w ≠ y) :
      (if edges n w = edges n y then z w else 0) = 0 := by
    exact ite_eq_right (fun a => e (unique_word n w y (List.Perm.of_eq a)))
  by_cases h : z y = 0
  · rw [h]
    exact sum_zero fun w a => t w a (fun b => (supported n z w).mp a (b ▸ h))
  · rw [select (support_once n z) ((supported n z y).mpr h) _ t,ite_eq_left rfl]

theorem read_cycle_iff (h : Valid n q c) :
    (grid n).d q (read n c) = 0 ↔ ∀ t, del c t = 0 := by
  constructor
  · intro e t
    by_cases a : Legal n (q-1) t
    · obtain ⟨w,rfl⟩ := represents a
      rw [← read_d h,e]
      rfl
    · exact del_out h a
  · intro a
    funext w
    exact (read_d h w).trans (a _)

theorem read_boundary {x y z : Chain} (hx : Valid n q x) (hy : Valid n q y)
    (hz : Valid n (q+1) z) :
    (grid n).d (q+1) (read n z) + read n y = read n x ↔
      ∀ t, del z t + coeff y t = coeff x t := by
  constructor
  · intro e t
    by_cases a : Legal n q t
    · obtain ⟨w,rfl⟩ := represents a
      rw [← read_d hz]
      exact congrFun e w
    · rw [coeff_out hx a,coeff_out hy a,del_out hz (by simpa only [Int.add_sub_cancel] using a)]
      rfl
  · intro e
    funext w
    rw [ColumnSpace.at_add,read_d hz]
    exact e _

#print axioms read_d
#print axioms read_write
#print axioms read_boundary
end GridPresentation
