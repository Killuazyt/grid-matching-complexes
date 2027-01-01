import GridChains
import ColumnRanks

/-! Equality in the quotient is exactly the existence of a bounding chain. -/
namespace GridPresentation
open ColumnSpace (grid Cycles Differs GridBasis representatives)
open ColumnSum (Basis)
variable {n : Nat} {q : Int}

def send (x : Cycle n q) : Cycles (grid n) q :=
  ⟨read n x.val,read_ok x.property.1,(read_cycle_iff x.property.1).mpr x.property.2⟩

theorem onto (n : Nat) (q : Int) : Function.Surjective (@send n q) := by
  intro z
  refine ⟨⟨write n z.val,write_ok z.property.1,?_⟩,Subtype.ext (read_write _ _)⟩
  apply (read_cycle_iff (write_ok z.property.1)).mp
  rw [read_write,z.property.2]

theorem same (x y : Cycle n q) : Equivalent x y ↔ Differs (send x) (send y) := by
  constructor
  · rintro ⟨z,h,e⟩
    exact ⟨read n z,read_ok h,(read_boundary x.property.1 y.property.1 h).mpr e⟩
  · rintro ⟨w,h,e⟩
    refine ⟨write n w,write_ok h,?_⟩
    apply (read_boundary x.property.1 y.property.1 (write_ok h)).mp
    rw [read_write]
    exact e

theorem bases (g : GridBasis) (n : Nat) (q : Int) :
    Basis (object n q) (ThreeRanks.raw .ranks n q .J) :=
  ColumnSpace.transport_basis (g n q) send (onto n q) same
    (fun x y => Subtype.ext (read_add n x.val y.val))

theorem exact_relation {r : Nat} (b : Basis (object n q) r) (x y : Cycle n q) :
    cls x = cls y ↔ Equivalent x y := by
  obtain ⟨f,_,k,_⟩ := b
  let u : H n q → ColumnBlank.Free r := Quot.lift f (fun v w => (k v w).mpr)
  exact ⟨fun h => (k _ _).mp (congrArg u h),Quot.sound⟩

theorem iso {r : Nat} (b : Basis (object n q) r) : FreeOfRank n q r := by
  obtain ⟨add,f,plus,inj,onto,a⟩ := ColumnSum.quotient b
  exact ⟨add,f,plus,inj,onto,fun v w => congrFun (a v w)⟩

theorem positive {r : Nat} (h : FreeOfRank n q r) : Nonzero n q ↔ 0 < r := by
  obtain ⟨_,f,_,inj,onto,_⟩ := h
  constructor
  · rintro ⟨x,y,z⟩
    apply Classical.byContradiction
    intro e
    apply z
    apply inj
    funext i
    have := i.isLt
    omega
  · intro p
    obtain ⟨x,a⟩ := onto (fun _ => 0)
    obtain ⟨y,b⟩ := onto (fun _ => 1)
    refine ⟨x,y,?_⟩
    intro e
    have w := congrArg f e
    rw [a,b] at w
    have : (0 : Int) = 1 := congrFun w ⟨0,p⟩
    omega

theorem is_cycle_boundary {c : Chain} (h : Valid n q c) :
    ∃ b : Cycle n (q-1), ∀ t, coeff b.val t = del c t := by
  have hu := read_ok h
  let z := (grid n).d q (read n c)
  have a := write_ok ((ColumnSpace.grid_good n).d_ok ColumnSpace.full hu)
  refine ⟨⟨write n z,a,?_⟩,?_⟩
  · apply (read_cycle_iff a).mp
    rw [read_write]
    exact (ColumnSpace.grid_good n).d_sq ColumnSpace.full hu
  · intro t
    by_cases e : Legal n (q-1) t
    · obtain ⟨w,rfl⟩ := represents e
      exact (congrFun (read_write n z) w).trans (read_d h w)
    · exact (coeff_out a e).trans (del_out h e).symm

#print axioms bases
#print axioms is_cycle_boundary
#print axioms exact_relation
end GridPresentation
