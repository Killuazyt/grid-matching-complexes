import ColumnFill

/-! Occurrences in a direct sum. We keep a row-reflection bit and
the total translation in matching-size degrees on every occurrence.
The operators on the reflected coordinates are interpreted in the
reflected row convention of the manuscript. -/
namespace ColumnBranches
open ThreeRanks (St Goal raw terminal deg endRank)
open ThreeRanks.St

structure Block where
  st : St
  shift : Nat
  flip : Bool

def pair (s : St) (d : Nat) := [Block.mk s d false, Block.mk s d true]

def replicate (n : Nat) (l : List Block) := (List.replicate n l).flatten

def ends : St → List Block
  | J => [⟨A 0,0,false⟩]
  | A k => ⟨A (k+1),1,false⟩ :: replicate (ThreeRanks.s k) (pair U 2)
  | U => [⟨D,0,false⟩,⟨U,1,true⟩]
  | D => [⟨E,2,false⟩]
  | E => [⟨G,0,false⟩,⟨U,1,false⟩]
  | G => [⟨B 0,1,false⟩,⟨C 0,2,false⟩]
  | B k => ⟨B (k+1),1,false⟩ :: replicate (ThreeRanks.s k) (pair (C 0) 2)
  | C k => ⟨C (k+1),1,false⟩ :: List.replicate (ThreeRanks.c k) ⟨J,2,false⟩

def extend (a b : Block) : Block := ⟨b.st,a.shift+b.shift,xor a.flip b.flip⟩
def advance (a : Block) := (ends a.st).map (extend a)
def more (w : List Block) := w.flatMap advance
def after (n : Nat) (w : List Block) : List Block := Nat.rec (motive := fun _ => List Block) w (fun _ xs => more xs) n
def grid (n : Nat) := after n [⟨J,0,false⟩]

theorem after_more (n : Nat) (w : List Block) : after (n+1) w = more (after n w) := rfl

theorem after_first (n : Nat) (w : List Block) : after (n+1) w = after n (more w) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [after_more,ih,after_more]

def weight (f : Block → Nat) (w : List Block) := (w.map f).sum

@[simp] theorem cons (f : Block → Nat) (a : Block) (l : List Block) :
    weight f (a::l) = f a + weight f l := rfl

@[simp] theorem nil (f : Block → Nat) : weight f [] = 0 := rfl

theorem multi (f : Block → Nat) (n : Nat) (a : Block) :
    weight f (List.replicate n a) = n*f a := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.replicate_succ,cons,ih,Nat.succ_mul,Nat.add_comm]

theorem copies (f : Block → Nat) (n : Nat) (s : St) (d : Nat)
    (same : f ⟨s,d,true⟩ = f ⟨s,d,false⟩) :
    weight f (replicate n (pair s d)) = 2*n * f ⟨s,d,false⟩ := by
  induction n with
  | zero => simp [replicate]
  | succ n ih =>
    have h : replicate (n+1) (pair s d) =
        ⟨s,d,false⟩ :: ⟨s,d,true⟩ :: replicate n (pair s d) := by
      simp [replicate, List.replicate_succ,pair]
    rw [h,cons,cons,same,ih,Nat.mul_succ,Nat.add_mul]
    omega

theorem over (f : Block → Nat) (w : List Block) :
    weight f (more w) = weight (fun a => weight f (advance a)) w := by
  induction w with
  | nil => rfl
  | cons a l ih =>
    rw [cons, ← ih]
    simp [more,weight,List.sum_append]

def value (goal : Goal) (n : Nat) (q : Int) (a : Block) := raw goal n (q-a.shift) a.st

theorem local_eq (g : Goal) (n : Nat) (q : Int) (a : Block) :
    weight (value g n q) (advance a) = value g (n+1) q a := by
  unfold advance
  rw [show ∀ w : List Block, weight (value g n q) (w.map (extend a)) =
      weight (value g n q ∘ extend a) w from by intro w; simp [weight]]
  have both : ∀ s d,
      weight (value g n q ∘ extend a) (replicate (ThreeRanks.s d) (pair s 2)) =
      2*ThreeRanks.s d * value g n q (extend a ⟨s,2,false⟩) :=
    fun s d => copies _ _ _ _ rfl
  rcases a with ⟨s,d,b⟩
  have dist : ∀ a b c : Int, a - (b+c) = a - b - c := by intros; omega
  cases s <;> simp only [ends,cons,nil,both,multi,Function.comp_apply,value,extend,raw,
    Int.natCast_add,dist,
    show ((1:Nat):Int) = 1 from rfl,show ((2:Nat):Int) = 2 from rfl,Nat.add_zero] <;> try omega

theorem all_steps (g : Goal) (n m : Nat) (q : Int) (w : List Block) :
    weight (value g m q) (after n w) = weight (value g (m+n) q) w := by
  induction n generalizing m with
  | zero => rfl
  | succ n ih =>
    rw [after_more, over, show (fun a => weight (value g m q) (advance a)) =
      value g (m+1) q by funext a; exact local_eq g m q a, ih,
      show m+1+n = m+n.succ by omega]

theorem tally (g : Goal) (n : Nat) (q : Int) :
    weight (value g 0 q) (grid n) = raw g n q J := by
  rw [grid,all_steps,Nat.zero_add,cons,nil,Nat.add_zero]
  simp [value]

def Ready (w : List Block) := ∀ a ∈ w, 3 ≤ a.shift

theorem at_four : grid 4 =
   [⟨A 3,3,false⟩,⟨U,4,false⟩,⟨U,4,true⟩,
    ⟨U,4,false⟩,⟨U,4,true⟩,⟨D,3,false⟩,⟨U,4,true⟩,⟨D,3,true⟩,⟨U,4,false⟩] := rfl

theorem stable {w : List Block} (h : Ready w) : Ready (more w) := by
  intro a ha
  obtain ⟨b,hb,h'⟩ := List.mem_flatMap.mp ha
  obtain ⟨c,_,e⟩ := List.mem_map.mp h'
  subst a
  exact Nat.le_trans (h b hb) (Nat.le_add_right _ _)

theorem ready (n : Nat) (h : 4 ≤ n) : Ready (grid n) := by
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le h
  clear h
  induction i with
  | zero => rw [Nat.add_zero,at_four]; simp [Ready]
  | succ n ih => exact stable ih

#print axioms ready
#print axioms tally
end ColumnBranches
