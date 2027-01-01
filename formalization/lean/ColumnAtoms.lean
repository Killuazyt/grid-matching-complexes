import ColumnSpace
import ColumnTransport
import ColumnEnumerate

/-!
A state is an array indexed by a position and a numerical cell code.
For a list of states add an occurrence index in front of this address.
-/
namespace ColumnSpace
open ColumnBranches (Block)
open ColumnActions (Vec A Live)
open ColumnList (Chain)

abbrev Cell := Nat × Nat
abbrev Occ := Nat × Cell

def vec (z : V Cell) : Vec := ⟨fun i c => z (i,c)⟩
def coords (v : Vec) : V Cell := fun x => v.val x.1 x.2
def atOcc (z : V Occ) (i : Nat) : V Cell := fun x => z (i,x)

def chain (z : V Occ) : Chain := ⟨fun i => vec (atOcc z i)⟩
def flatten (v : Chain) : V Occ := fun a => coords (v.val a.1) a.2

@[simp] theorem vec_coords (v : Vec) : vec (coords v) = v := rfl
@[simp] theorem coords_vec (z : V Cell) : coords (vec z) = z := rfl
@[simp] theorem chain_flatten (v : Chain) : chain (flatten v) = v := rfl
@[simp] theorem flatten_chain (z : V Occ) : flatten (chain z) = z := rfl

def block (a : Block) : Space Cell where
  ok U q z :=
    (∀ i c, z (i,c) ≠ 0 → Live a.st 0 i c ∧
       ColumnStart.mask a c &&& U = ColumnStart.mask a c) ∧
    ColumnMaps.Pure (q-a.shift) (vec z)
  d _ z := coords (A a.st .X (vec z))

def blocks (l : List Block) : Space Occ where
  ok U q z := ColumnList.Level l U (chain z) ∧ ColumnList.Pure l q (chain z)
  d _ z := flatten (ColumnList.d l (chain z))

end ColumnSpace
