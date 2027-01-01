import ColumnT

/-!
The horizontal part of the generic column. The sign is evaluated at
the old degree of the *source*. The only finite check is on the eight
three-bit masks and two parities. The address type and degree are free.
-/
namespace ColumnSpace.Raw
open ColumnTransport (Mask size sign)
open ColumnTransport.Vectors (incidence)
open ColumnMaps (Additive)
open ConeCodes (Lane mask raiseBy)

variable {I L A : Type}

def scal (m : Int) (u : V I) : V I := fun i => m * u i

@[simp] theorem scal_zero (u : V I) : scal 0 u = 0 := by funext i; simp [scal]
@[simp] theorem scal_one (u : V I) : scal 1 u = u := by funext i; simp [scal]
@[simp] theorem scal_neg_one (u : V I) : scal (-1) u = -u := by funext i; simp [scal]
@[simp] theorem scal_nil (m : Int) : scal m (0 : V I) = 0 := by funext i; simp [scal]

def sumV (l : List A) (f : A → V I) : V I := fun i => (l.map fun a => f a i).sum

@[simp] theorem sumV_nil (f : A → V I) : sumV [] f = 0 := rfl
theorem sumV_cons (a : A) (l : List A) (f : A → V I) :
    sumV (a::l) f = f a + sumV l f := rfl

theorem sumV_congr (l : List A) {f g : A → V I} (e : ∀ a, f a = g a) :
    sumV l f = sumV l g := congrArg (sumV l) (funext e)

theorem sumV_zero (l : List A) {f : A → V I} (e : ∀ a, f a = 0) :
    sumV l f = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [sumV_cons,ih,e]; rfl

theorem sumV_add (l : List A) (f g : A → V I) :
    sumV l (fun a => f a + g a) = sumV l f + sumV l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [sumV_cons,sumV_cons,sumV_cons,ih]
    funext i
    simp only [at_add]
    omega

theorem sumV_neg (l : List A) (f : A → V I) :
    sumV l (fun a => -f a) = -sumV l f := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [sumV_cons,sumV_cons,ih]
    funext i
    simp only [at_add,at_neg]
    omega

theorem sumV_map {f : V I → V L} (hf : Additive f) (l : List A) (g : A → V I) :
    f (sumV l g) = sumV l (fun a => f (g a)) := by
  induction l with
  | nil => exact add_zero hf
  | cons a l ih => rw [sumV_cons,hf,ih,sumV_cons]

theorem sumV_ok {X : Space I} (hx : Good X) {U : Nat} {q : Int}
    (l : List A) {g : A → V I} (h : ∀ a, X.ok U q (g a)) : X.ok U q (sumV l g) := by
  induction l with
  | nil => exact hx.ok_zero ..
  | cons a l ih => exact hx.ok_add (h a) ih

theorem sumV_swap {B : Type} (l : List A) (m : List B) (g : A → B → V I) :
    sumV l (fun a => sumV m (g a)) = sumV m (fun b => sumV l (fun a => g a b)) := by
  induction l with
  | nil => exact (sumV_zero m (fun _ => rfl)).symm
  | cons a l ih =>
    rw [sumV_cons,ih,← sumV_add]
    rfl

theorem scal_add (m : Int) : Additive (scal (I:=I) m) := by
  intro u v
  funext i
  exact Int.mul_add m _ _

theorem scal_sumV (l : List A) (g : A → Int) (u : V I) :
    sumV l (fun a => scal (g a) u) = scal (l.map g).sum u := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [sumV_cons, ih, List.map_cons, List.sum_cons]
    funext i
    exact (Int.add_mul ..).symm

/-- Incidence with the total horizontal degree as parameter. -/
def coeff (q : Int) (k h : Mask) := incidence (q - size k) k h

theorem coeff_parity {q r : Int} (e : q%2 = r%2) (k h : Mask) :
    coeff q k h = coeff r k h := by
  unfold coeff incidence
  apply congrArg List.sum
  apply List.map_congr_left
  intro a _
  split
  · unfold sign
    split <;> split <;> omega
  · rfl

def parity (q : Int) : Fin 2 := ⟨(q%2).toNat,by omega⟩

theorem parity_eq (q : Int) : ((parity q).val : Int) = q%2 := by
  simp only [parity]
  omega

def FiniteData : Prop :=
  ∀ t : Fin 2, ∀ k h : Mask,
    let a := coeff t.val k h
    (a = 0 ∨ a = 1 ∨ a = -1) ∧
    (a ≠ 0 → size k = size h+1 ∧ (7-k.val) &&& (7-h.val) = 7-k.val ∧
      h.val &&& k.val = h.val) ∧
    coeff (t.val-1 : Int) k h = -a ∧
    ((List.finRange 8).map (fun l => coeff (t.val-1 : Int) l h * coeff t.val k l)).sum = 0

set_option maxHeartbeats 5000000 in
theorem finite_data : FiniteData := by
  unfold FiniteData
  decide +kernel

theorem data (q : Int) (k h : Mask) :
    (coeff q k h = 0 ∨ coeff q k h = 1 ∨ coeff q k h = -1) ∧
    (coeff q k h ≠ 0 → size k = size h+1 ∧ (7-k.val) &&& (7-h.val) = 7-k.val ∧
      h.val &&& k.val = h.val) ∧
    coeff (q-1) k h = -coeff q k h ∧
    ((List.finRange 8).map (fun l => coeff (q-1) l h * coeff q k l)).sum = 0 := by
  have a : q%2 = ((parity q).val : Int)%2 := by rw [parity_eq]; omega
  have b : (q-1)%2 = ((parity q).val-1 : Int)%2 := by rw [parity_eq]; omega
  simp only [coeff_parity a,coeff_parity b]
  exact finite_data (parity q) k h

abbrev Band (I : Type) := Mask → V I
def mix (q : Int) (u : Band I) (h : Mask) : V I :=
  sumV (List.finRange 8) fun k => scal (coeff q k h) (u k)

theorem mix_add (q : Int) (u w : Band I) (h : Mask) :
    mix q (fun k => u k + w k) h = mix q u h + mix q w h := by
  simp only [mix,scal_add _ _ _,sumV_add]

theorem mix_neg (q : Int) (u : Band I) (h : Mask) :
    mix q (fun k => -u k) h = -mix q u h := by
  simp only [mix,add_neg (scal_add _),sumV_neg]

theorem mix_map {f : V I → V L} (hf : Additive f)
    (q : Int) (u : Band I) (h : Mask) :
    f (mix q u h) = mix q (fun k => f (u k)) h := by
  rw [mix,sumV_map hf]
  apply sumV_congr
  intro k
  rcases (data q k h).1 with e|e|e <;> simp [e,add_zero hf,add_neg hf]

theorem mix_prev (q : Int) (u : Band I) (h : Mask) :
    mix (q-1) u h = -mix q u h := by
  unfold mix
  rw [← sumV_neg]
  apply sumV_congr
  intro k
  rw [(data q k h).2.2.1]
  funext i
  exact Int.neg_mul ..

theorem mix_succ (q : Int) (u : Band I) (h : Mask) :
    mix (q+1) u h = -mix q u h := by
  have e := mix_prev (q+1) u h
  rw [Int.add_sub_cancel] at e
  funext i
  have a := congrFun e i
  simp only [at_neg] at a ⊢
  omega

theorem mix_sq (q : Int) (u : Band I) (h : Mask) : mix (q-1) (mix q u) h = 0 := by
  simp only [mix,sumV_map (scal_add _)]
  rw [sumV_swap]
  apply sumV_zero
  intro k
  have e : ∀ a b : Int, ∀ v : V I, scal a (scal b v) = scal (a*b) v :=
    fun a b v => funext (fun _ => (Int.mul_assoc ..).symm)
  simp only [e]
  rw [scal_sumV _ (fun l => coeff (q-1) l h * coeff q k l), (data q k h).2.2.2,scal_zero]

end ColumnSpace.Raw

namespace ColumnSpace.Raw
open ColumnTransport (Mask size)
open ColumnMaps (Additive)
open ConeCodes (Lane mask raiseBy)
variable {I L : Type}

theorem trans_bit {a b c : Nat} (h : a &&& b = a) (g : b &&& c = b) :
    a &&& c = a := by
  calc
    a &&& c = (a &&& b) &&& c := by rw [h]
    _ = a := by rw [Nat.and_assoc,g,h]

theorem legal_mono {h : Mask} {v : Lane} {U W : Nat}
    (e : U &&& W = U) (t : legal U h v) : legal W h v := ⟨t.1,trans_bit t.2 e⟩

theorem legal_sub {h k : Mask} {v : Lane} {U : Nat}
    (e : h.val &&& k.val = h.val) (t : legal U k v) : legal U h v := by
  have small : ∀ a b : Mask, a.val &&& b.val = a.val →
      (mask v ||| a.val) &&& (mask v ||| b.val) = (mask v ||| a.val) := by
    cases v <;> decide +kernel
  refine ⟨?_,trans_bit (small h k e) t.2⟩
  calc
    h.val &&& mask v = (h.val &&& k.val) &&& mask v := by rw [e]
    _ = 0 := by rw [Nat.and_assoc,t.1]; simp

theorem legal_base {h : Mask} {v : Lane} {U : Nat}
    (t : legal U h v) : legal U h .base := by
  have small : ∀ k : Mask, k.val &&& (mask v ||| k.val) = k.val := by
    cases v <;> decide +kernel
  simpa [legal,mask] using trans_bit (small h) t.2

def permitted (X : Space I) (U : Nat) (v : Lane) (q : Int) (u : Band I) :=
  ∀ h, X.ok (7-h.val) (q-size h) (u h) ∧ (¬legal U h v → u h = 0)

def band (z : V (J I)) (v : Lane) : Band I := fun h => slice z h v

theorem old_degree (q : Int) (h : Mask) (v : Lane) :
    oldDegree q h v = q - raiseBy v - size h := by unfold oldDegree; omega

theorem permit {X : Space I} {U : Nat} {q : Int} {z : V (J I)}
    (hz : valid X U q z) (v : Lane) : permitted X U v (q-raiseBy v) (band z v) := by
  intro h
  rw [←old_degree]
  exact hz h v

theorem mix_ok {X : Space I} (hx : Good X) {U : Nat} {v : Lane} {q : Int} {u : Band I}
    (hu : permitted X U v q u) : permitted X U v (q-1) (mix q u) := by
  intro h
  constructor
  · apply sumV_ok hx
    intro k
    by_cases a : coeff q k h = 0
    · rw [a,scal_zero]
      exact hx.ok_zero ..
    obtain ⟨hs,comp,_⟩ := (data q k h).2.1 a
    have t := hx.mono comp (by omega) (hu k).1
    rw [show q-1-size h = q-size k by omega]
    rcases (data q k h).1 with z|z|z
    · contradiction
    · rwa [z,scal_one]
    · rw [z,scal_neg_one]; exact hx.ok_neg t
  · intro bad
    apply sumV_zero
    intro k
    by_cases a : coeff q k h = 0
    · rw [a,scal_zero]
    have sub := ((data q k h).2.1 a).2.2
    rw [(hu k).2 (fun e => bad (legal_sub sub e)),scal_nil]

def horizontal (X : Space I) (q : Int) (u : Band I) : Band I :=
  fun h => X.d (q-size h) (u h) + mix q u h

theorem horizontal_ok {X : Space I} (hx : Good X) {U : Nat} {v : Lane} {q : Int} {u : Band I}
    (hu : permitted X U v q u) : permitted X U v (q-1) (horizontal X q u) := by
  intro h
  have p := mix_ok hx hu h
  constructor
  · apply hx.ok_add _ p.1
    rw [show q-1-size h = q-size h-1 by omega]
    exact hx.d_ok (by omega) (hu h).1
  · intro bad
    rw [horizontal,p.2 bad,(hu h).2 bad,add_zero (hx.d_add _)]
    rfl

theorem horizontal_add {X : Space I} (hx : Good X) (q : Int) (u w : Band I) (h : Mask) :
    horizontal X q (fun k => u k + w k) h = horizontal X q u h + horizontal X q w h := by
  rw [horizontal,hx.d_add,mix_add,horizontal,horizontal]
  funext i
  simp only [at_add]
  omega

theorem horizontal_neg {X : Space I} (hx : Good X) (q : Int) (u : Band I) (h : Mask) :
    horizontal X q (fun k => -u k) h = -horizontal X q u h := by
  rw [horizontal,add_neg (hx.d_add _),mix_neg,horizontal]
  funext i
  simp only [at_add,at_neg]
  omega

theorem mix_d {X : Space I} (hx : Good X) (q : Int) (u : Band I) (h : Mask) :
    X.d (q-1-size h) (mix q u h) = mix q (fun k => X.d (q-size k) (u k)) h := by
  rw [mix_map (hx.d_add _)]
  apply sumV_congr
  intro k
  by_cases a : coeff q k h = 0
  · rw [a,scal_zero,scal_zero]
  have p := ((data q k h).2.1 a).1
  rw [show q-1-size h = q-size k by omega]

theorem horizontal_sq {X : Space I} (hx : Good X) {U : Nat} {v : Lane} {q : Int} {u : Band I}
    (hu : permitted X U v q u) (h : Mask) :
    horizontal X (q-1) (horizontal X q u) h = 0 := by
  change X.d (q-1-size h) (X.d (q-size h) (u h) + mix q u h) +
    mix (q-1) (fun k => X.d (q-size k) (u k) + mix q u k) h = 0
  rw [hx.d_add,mix_add,mix_sq,mix_d hx,mix_prev]
  have z := hx.d_sq (by omega : 7-h.val < 8) (hu h).1
  rw [show q-size h-1 = q-1-size h by omega] at z
  rw [z]
  funext i
  simp only [at_add,at_neg,at_zero]
  omega

#print axioms horizontal_sq
#print axioms horizontal_ok
end ColumnSpace.Raw
