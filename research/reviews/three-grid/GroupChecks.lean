import GridTheorem

namespace Referee
open GridPresentation
variable {n : Nat} {q : Int}

def zeroRep (n : Nat) (q : Int) : Cycle n q :=
  ⟨[], by simp [Valid], fun _ => rfl⟩

def Induced (op : H n q → H n q → H n q) : Prop :=
  ∀ x y, op (cls x) (cls y) = cls (plus x y)

theorem unique_op (op op' : H n q → H n q → H n q)
    (a : Induced op) (b : Induced op') : op = op' := by
  funext x y
  refine Quot.inductionOn x ?_
  intro u
  refine Quot.inductionOn y ?_
  intro v
  exact (a u v).trans (b u v).symm

theorem zero_left (op : H n q → H n q → H n q) (a : Induced op) (x : H n q) :
    op (cls (zeroRep n q)) x = x := by
  refine Quot.inductionOn x ?_
  intro u
  exact a _ u

theorem abelian (n : Nat) (q : Int) :
    ∃ op : H n q → H n q → H n q, Induced op ∧ (∀ op', Induced op' → op' = op) ∧
      (∀ x y z, op (op x y) z = op x (op y z)) ∧ (∀ x y, op x y = op y x) ∧
      (∀ x, op (cls (zeroRep n q)) x = x) ∧
      ∀ x, ∃ y, op x y = cls (zeroRep n q) := by
  obtain ⟨op,f,h,inj,sur,lin⟩ := integral n q
  refine ⟨op,h,fun op' h' => unique_op op' op h' h,?_,?_,zero_left op h,?_⟩
  · intro x y z
    apply inj
    funext i
    rw [lin,lin,lin,lin,Int.add_assoc]
  · intro x y
    apply inj
    funext i
    rw [lin,lin,Int.add_comm]
  · intro x
    obtain ⟨y,e⟩ := sur (fun i => f (cls (zeroRep n q)) i - f x i)
    refine ⟨y,inj ?_⟩
    funext i
    simp only [lin,e]
    omega

theorem equivalence (n : Nat) (q : Int) : Equivalence (@Equivalent n q) := by
  constructor
  · exact fun x => (quotient_exact x x).mp rfl
  · intro x y h
    exact (quotient_exact y x).mp ((quotient_exact x y).mpr h).symm
  · intro x y z h h'
    exact (quotient_exact x z).mp (((quotient_exact x y).mpr h).trans ((quotient_exact y z).mpr h'))

theorem first_cases : FreeOfRank 0 0 1 ∧ FreeOfRank 1 1 1 ∧ FreeOfRank 2 2 2 ∧
    FreeOfRank 3 3 5 ∧ FreeOfRank 4 4 9 ∧ FreeOfRank 5 5 16 := by
  refine ⟨integral 0 0, integral 1 1,integral 2 2,integral 3 3,integral 4 4,integral 5 5⟩

#print axioms abelian
#print axioms equivalence
#print axioms first_cases
end Referee
