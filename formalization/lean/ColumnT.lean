import ColumnSpace
import ColumnTransportVectors

/-!
The three-row column operator on homogeneous integer chains.
The old chain can have an arbitrary address type. A horizontal mask
and a vertical lane identify a copy, with vertical coordinates first
in the sign convention and the old coordinate before the horizontals.
-/
namespace ColumnSpace
open ColumnTransport (Mask size coneSign)
open ColumnTransport.Vectors (incidence)
open ConeCodes (Lane mask raiseBy)

abbrev J (I : Type) := Mask × Lane × I
variable {I : Type}

def slice (z : V (J I)) (h : Mask) (v : Lane) : V I := fun i => z (h,v,i)

def oldDegree (q : Int) (h : Mask) (v : Lane) : Int := q - size h - raiseBy v

def legal (U : Nat) (h : Mask) (v : Lane) : Prop :=
  h.val &&& mask v = 0 ∧ (mask v ||| h.val) &&& U = (mask v ||| h.val)

def valid (X : Space I) (U : Nat) (q : Int) (z : V (J I)) : Prop :=
  ∀ h v, X.ok (7-h.val) (oldDegree q h v) (slice z h v) ∧
    (¬legal U h v → slice z h v = 0)

def deletion (q : Int) (z : V (J I)) (h : Mask) (v : Lane) : V I :=
  fun i => coneSign v * ((List.finRange 8).map fun k =>
    incidence (oldDegree q k v) k h * slice z k v i).sum

def coneAt (X : Space I) (q : Int) (z : V (J I)) (h : Mask) (v : Lane) : V I :=
  let a := X.d (oldDegree q h v) (slice z h v)
  if v = .base then a + slice z h .left + slice z h .right else -a

def columnD (X : Space I) (q : Int) (z : V (J I)) : V (J I) :=
  fun (h,v,i) => (coneAt X q z h v + deletion q z h v) i

def T (X : Space I) : Space (J I) := ⟨valid X,columnD X⟩

theorem slice_d (X : Space I) (q : Int) (z : V (J I)) (h : Mask) (v : Lane) :
    slice ((T X).d q z) h v = coneAt X q z h v + deletion q z h v := rfl

end ColumnSpace
