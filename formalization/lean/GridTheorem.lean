import GridQuotient
import GridIntegral

/-!
Ordinary reduced integral homology of the three-row grid.
The statement uses finite integer sums of graph matchings with
the augmented signed deletion boundary in GridPresentation.
The matching size q is the simplicial degree plus one.
-/
namespace GridPresentation
open ThreeColumnData (actual_grid_basis)
open ThreeRanks (raw Q R P unitSeries StreamZ)

theorem quotient_exact {n : Nat} {q : Int} (x y : Cycle n q) :
    cls x = cls y ↔ Equivalent x y :=
  exact_relation (bases actual_grid_basis n q) x y

theorem integral (n : Nat) (q : Int) :
    FreeOfRank n q (raw .ranks n q .J) :=
  iso (bases actual_grid_basis n q)

theorem support (n : Nat) (q : Int) :
    Nonzero n q ↔ n ≤ q ∧ q ≤ n + (n : Int)/10 :=
  (positive (integral n q)).trans (ThreeRanks.raw_support n q)

theorem at_ten :
    FreeOfRank 10 10 273 ∧ FreeOfRank 10 11 2 ∧
    ∀ q, Nonzero 10 q ↔ q = 10 ∨ q = 11 := by
  refine ⟨?_,?_,fun q => by rw [support]; omega⟩
  · simpa only [ThreeRanks.at_ten.1] using integral 10 10
  · simpa only [ThreeRanks.at_ten.2.1] using integral 10 11

theorem single (n : Nat) :
    (∀ q, Nonzero n q ↔ q = n) ↔ n < 10 := by
  constructor
  · intro h
    have p := h (n+1)
    rw [support] at p
    omega
  · intro h q
    rw [support]
    omega

theorem top (k : Nat) : FreeOfRank (10*k) (11*(k : Int)) (2^k) := by
  rw [←ThreeRanks.raw_diagonal .ranks k]
  exact integral _ _

/-- Coefficient equation of (Q-tR)F=P and the zero condition below length zero. -/
def Series (f : Int → StreamZ) :=
  (∀ j n, n < 0 → f j n = 0) ∧
  ∀ j n, Q (f j) n = P (unitSeries j) n + R (f (j-1)) n

/-- The unique coefficient function, with positivity and the
actual free group in simplicial degree n+j-1, at every length. -/
theorem classification :
    ∃ f : Int → StreamZ, Series f ∧ (∀ g, Series g → g = f) ∧
      ∀ (n : Nat) (j : Int), 0 ≤ f j n ∧
        FreeOfRank n (n+j) (f j n).toNat ∧
        (Nonzero n (n+j) ↔ 0 ≤ j ∧ 10*j ≤ n) := by
  let f := ThreeRanks.z .ranks .J
  have h : Series f :=
    ⟨fun j n e => by simp [f,ThreeRanks.z,e],ThreeRanks.rational .ranks⟩
  refine ⟨f,h,?_,?_⟩
  · intro g a
    funext j n
    exact ThreeRanks.unique .ranks g a.1 a.2 j n
  · intro n j
    rw [ThreeRanks.coefficient .ranks f h.1 h.2,Int.toNat_natCast,support]
    exact ⟨by omega,integral _ _,by omega⟩

#print axioms quotient_exact
#print axioms integral
#print axioms classification
#print axioms at_ten
#print axioms support
#print axioms single
#print axioms top
end GridPresentation
