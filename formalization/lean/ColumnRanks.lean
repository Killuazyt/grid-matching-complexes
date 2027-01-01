import ColumnLengths

/-!
The homological conclusion in simplicial dimensions. For a grid
of length n, size n+j corresponds to dimension n+j-1.
-/
namespace ColumnSpace
open ColumnSum (Basis FreeOn quotient)
open ThreeRanks (StreamZ unitSeries Q R P z raw)
open ThreeColumnData (Evidence)

def representatives (n : Nat) (q : Int) := diagram (grid n) (grid_good n) q
def Homology (n : Nat) (q : Int) := Quot (@Differs _ (grid n) q)
def cls {n : Nat} {q : Int} (v : Cycles (grid n) q) : Homology n q := Quot.mk Differs v

def GridBasis :=
  ∀ (n : Nat) (q : Int), Basis (representatives n q) (raw .ranks n q .J)

theorem all_bases (ev : Evidence) (hs : Steps) : GridBasis := by
  intro n q
  have h := (iteration ev hs n).basis (grid_good n)
    (list_basis ev (ColumnHandoff.iter n) q)
  rw [ColumnHandoff.coefficient] at h
  exact h

theorem cls_iff (g : GridBasis) {n : Nat} {q : Int} (v w : Cycles (grid n) q) :
    cls v = cls w ↔ Differs v w := by
  obtain ⟨f,_,ker,_⟩ := g n q
  let d : Homology n q → ColumnBlank.Free (raw .ranks n q .J) :=
    Quot.lift f (fun a b => (ker a b).mpr)
  exact ⟨fun e => (ker v w).mp (congrArg d e),Quot.sound⟩

def NontrivialAt (n : Nat) (q : Int) := ∃ x y : Homology n q, x ≠ y

theorem nontrivial_iff (g : GridBasis) (n : Nat) (q : Int) :
    NontrivialAt n q ↔ n ≤ q ∧ q ≤ n + (n : Int)/10 := by
  rw [← ThreeRanks.raw_support]
  obtain ⟨_,f,_,inj,onto,_⟩ := quotient (g n q)
  constructor
  · rintro ⟨x,y,e⟩
    apply Classical.byContradiction
    intro h
    apply e
    apply inj
    funext i
    have := i.isLt
    omega
  · intro h
    obtain ⟨x,e⟩ := onto (fun _ => 0)
    obtain ⟨y,w⟩ := onto (fun _ => 1)
    refine ⟨x,y,?_⟩
    intro a
    have v := congrArg f a
    rw [e,w] at v
    have t : (0 : Int) = 1 := congrFun v ⟨0,h⟩
    omega

def Recurrence (f : Int → StreamZ) :=
  (∀ j n, n < 0 → f j n = 0) ∧
  ∀ j n, Q (f j) n = P (unitSeries j) n + R (f (j-1)) n

def IntegralFormula :=
  ∃ f : Int → StreamZ, Recurrence f ∧ (∀ g, Recurrence g → g = f) ∧
    ∀ (n : Nat) (j : Int),
      FreeOn (representatives n (n+j)) (f j n).toNat ∧
      (NontrivialAt n (n+j) ↔ 0 ≤ j ∧ 10*j ≤ n)

theorem formula (g : GridBasis) : IntegralFormula := by
  let f := z .ranks .J
  have r : Recurrence f :=
    ⟨fun j n e => by simp [f,z,e],ThreeRanks.rational .ranks⟩
  refine ⟨f,r,?_,?_⟩
  · intro u a
    funext j n
    exact ThreeRanks.unique .ranks u a.1 a.2 j n
  · intro n j
    rw [ThreeRanks.coefficient .ranks f r.1 r.2,Int.toNat_natCast,nontrivial_iff g]
    exact ⟨quotient (g _ _),by omega⟩

def Ten :=
  FreeOn (representatives 10 10) 273 ∧ FreeOn (representatives 10 11) 2 ∧
  ∀ q, NontrivialAt 10 q ↔ q = 10 ∨ q = 11

theorem exact_ten (g : GridBasis) : Ten := by
  have a := quotient (g 10 10)
  have b := quotient (g 10 11)
  rw [ThreeRanks.at_ten.1] at a
  rw [ThreeRanks.at_ten.2.1] at b
  exact ⟨a,b,fun q => by rw [nontrivial_iff g]; omega⟩

theorem highest (g : GridBasis) (k : Nat) :
    FreeOn (representatives (10*k) (11*(k : Int))) (2^k) := by
  rw [← ThreeRanks.raw_diagonal .ranks k]
  exact quotient (g _ _)

theorem single_range (g : GridBasis) (n : Nat) :
    (∀ q, NontrivialAt n q ↔ q = n) ↔ n < 10 := by
  simp only [nontrivial_iff g]
  constructor
  · intro h
    have := h (n+1)
    omega
  · intro h q
    omega

#print axioms all_bases
#print axioms formula
#print axioms exact_ten
#print axioms single_range

end ColumnSpace
