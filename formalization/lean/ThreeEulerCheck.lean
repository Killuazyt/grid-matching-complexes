import ThreeRanks
import GridEuler

/-!
Compare two independent recurrences for every strip length.
On one side are the multiplicities predicted by the state transitions.
On the other is a signed count from the endpoint rules of the grid itself.
No topological identification is assumed in this check.
-/

namespace ThreeSigns
open ThreeRanks

abbrev v (j : Int) := z Goal.ranks St.J j

/-- m terms starting at j=0. -/
def alt : Nat → (Int → StreamZ) → StreamZ
  | 0, _ => fun _ => 0
  | m+1, f => fun n => alt m f n + (-1 : Int)^m * f m n

def impulse (n : Int) := if n = 0 then (1 : Int) else 0

def signed (n : Int) := alt (n.toNat/10+1) v n

theorem front (m : Nat) (f : Int → StreamZ) :
    alt (m+1) f = fun n => f 0 n - alt m (fun j => f (j+1)) n := by
  induction m with
  | zero => funext n; simp [alt]
  | succ m ih =>
    funext n
    rw [alt, ih]
    simp only [alt, Int.pow_succ, Int.natCast_add, Int.natCast_one]
    grind

theorem linearQ (f g : StreamZ) (n : Int) :
    Q (fun t => f t - g t) n = Q f n - Q g n := by
  simp only [Q, L, den]
  omega

theorem linearP (f g : StreamZ) (n : Int) :
    P (fun t => f t - g t) n = P f n - P g n := by
  simp only [P, L]
  omega

theorem linearR (f g : StreamZ) (n : Int) :
    R (fun t => f t - g t) n = R f n - R g n := by
  simp only [R]
  omega

theorem aggregate (m : Nat) (f g h : Int → StreamZ)
    (eq : ∀ j n, Q (f j) n = P (g j) n + R (h j) n) (n : Int) :
    Q (alt m f) n = P (alt m g) n + R (alt m h) n := by
  induction m generalizing f g h with
  | zero => simp [alt, Q, P, R, L, den]
  | succ m ih =>
    have e := ih (fun j => f (j+1)) (fun j => g (j+1)) (fun j => h (j+1))
      (fun j => eq (j+1))
    rw [front m f, front m g, front m h, linearQ, linearP, linearR, eq, e]
    omega

theorem only_first (m : Nat) : alt (m+1) unitSeries = impulse := by
  induction m with
  | zero =>
    funext n
    simp [alt, unitSeries, impulse]
  | succ m ih =>
    funext n
    rw [alt, ih]
    simp [unitSeries, show (m : Int)+1 ≠ 0 by omega]

theorem shifted (m : Nat) :
    alt (m+1) (fun j => v (j-1)) = fun n => 0 - alt m v n := by
  rw [front]
  funext n
  have h : v (0-1) n = 0 := (z_support ..).2 (Or.inl (by decide))
  simp only [h, Int.add_sub_cancel]

theorem truncated (m : Nat) (n : Int) :
    Q (alt (m+1) v) n + R (alt m v) n = P impulse n := by
  have a := aggregate (m+1) v unitSeries (fun j => v (j-1))
    (rational Goal.ranks) n
  have b := linearR (fun _ => 0) (alt m v) n
  have t : R (fun _ => 0) n = 0 := by simp [R]
  rw [t] at b
  rw [only_first, shifted, b] at a
  omega

theorem stable (m : Nat) (n : Int) (h : n.toNat/10 < m) :
    alt m v n = signed n := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases eq : n.toNat/10 = m
    · simp [signed, eq]
    have high : v m n = 0 := (z_support ..).2 (Or.inr (Or.inl (by omega)))
    simp [alt, high, ih (by omega)]

theorem signed_eq (n : Int) : Q signed n + R signed n = P impulse n := by
  let m := n.toNat + 1
  have h : ∀ i, i ≤ n → alt (m+1) v i = signed i ∧ alt m v i = signed i := by
    intro i hi
    constructor <;> apply stable <;> unfold m <;> omega
  have q := initialQ (alt (m+1) v) signed n (by intro i hi; exact (h i (by omega)).1)
  have r := initialR (alt m v) signed n (by intro i hi; exact (h i (by omega)).2)
  rw [(h _ (by omega : n-0 ≤ n)).1] at q
  rw [(h _ (by omega : n-10 ≤ n)).2] at r
  have e := truncated m n
  omega

theorem signed_base (n : Int) (hn : n < 0) : signed n = 0 := by
  have h : n.toNat = 0 := by omega
  simp [signed, h, alt, v, z, hn]

def face (n : Int) : Int :=
  if n < 0 then 0 else (GridEuler.states n.toNat).a

def denominator (f : StreamZ) (n : Int) :=
  f n - 2*f (n-1) - 2*f (n-3) + 4*f (n-4) + 2*f (n-5) + f (n-6)

/-- Six applications of the mask transfer give its homogeneous recurrence. -/
theorem identity6 (v : GridEuler.Six) :
    let a := GridEuler.step v
    let b := GridEuler.step a
    let c := GridEuler.step b
    let d := GridEuler.step c
    let e := GridEuler.step d
    let f := GridEuler.step e
    f.a - 2*e.a - 2*c.a + 4*b.a + 2*a.a + v.a = 0 := by
  simp only [GridEuler.step]
  omega

theorem face_eq (n : Int) : denominator face n = L impulse n := by
  by_cases h : n < 0
  · have neg : ∀ i, i ≤ n → face i = 0 ∧ impulse i = 0 := by
      intro i hi
      simp [face, impulse, show i < 0 by omega, show i ≠ 0 by omega]
    unfold denominator L
    repeat' first | rw [(neg _ (by omega)).1] | rw [(neg _ (by omega)).2]
    decide
  by_cases small : n < 6
  · have cases : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 := by omega
    rcases cases with rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel
  obtain ⟨k, rfl⟩ : ∃ k : Nat, n = k+6 := ⟨(n-6).toNat, by omega⟩
  have s : ∀ j : Nat, face (k+j) = (GridEuler.states (k+j)).a := by
    intro j
    simp [face, show ¬(k : Int)+j < 0 by omega,
      show ((k : Int)+j).toNat = k+j by omega]
  have t : L impulse (k+6) = 0 := by
    unfold L impulse
    repeat' split
    all_goals omega
  rw [t]
  unfold denominator
  rw [show (k : Int)+6-1 = k+↑(5:Nat) by omega, show (k : Int)+6-3 = k+↑(3:Nat) by omega,
    show (k : Int)+6-4 = k+↑(2:Nat) by omega, show (k : Int)+6-5 = k+↑(1:Nat) by omega,
    show (k : Int)+6-6 = k+↑(0:Nat) by omega]
  have ss : face (k+6) = (GridEuler.states (k+6)).a := s 6
  rw [ss, s, s, s, s, s]
  exact identity6 (GridEuler.states k)

/-- The common factor in Q+R and P, without any division. -/
def H (f : StreamZ) (n : Int) :=
  let g := fun i => f i - 2*f (i-1) + f (i-2) + 3*f (i-4) - 3*f (i-5) +
    f (i-6) + f (i-7) + 2*f (i-8)
  g n + g (n-2)

theorem multiply (f : StreamZ) (n : Int) :
    H (denominator f) n = Q f n + R f n := by
  simp only [H, denominator, Q, R, L, den, Int.sub_sub, Int.reduceAdd]
  omega

theorem numerator (n : Int) : H (L impulse) n = P impulse n := by
  simp only [H, L, P, Int.sub_sub, Int.reduceAdd]
  omega

theorem face_signed (n : Int) : Q face n + R face n = P impulse n := by
  rw [← multiply, funext face_eq, numerator]

theorem all_lengths (n : Nat) : signed n = face n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    have agree : ∀ m : Int, m < n → signed m = face m := by
      intro m hm
      by_cases u : m < 0
      · simp [signed_base m u, face, u]
      obtain ⟨k, rfl⟩ : ∃ k : Nat, m = ↑k := ⟨m.toNat, by omega⟩
      exact ih k (by omega)
    have q := initialQ signed face n (by intro m hm; exact agree m (by omega))
    have r := initialR signed face n (by intro m hm; exact agree m (by omega))
    rw [Int.sub_zero] at q
    rw [agree _ (by omega : (n : Int) - 10 < n)] at r
    have f := face_signed n
    have g := signed_eq n
    omega

/-- The alternating sum of the proposed multiplicities agrees with the
signed sum over actual matchings for every length, including length zero. -/
theorem euler_check (n : Nat) :
    alt (n/10+1) (fun j _ => ↑(raw Goal.ranks n (n+j) St.J)) n =
      -((-1 : Int)^n) * GridEuler.reducedEuler n := by
  rw [GridEuler.signed_euler]
  have h := all_lengths n
  simp [signed, face, show ¬ (n : Int) < 0 by omega] at h
  rw [← h]
  generalize n / 10 + 1 = k
  induction k with
  | zero => rfl
  | succ k ih =>
    have same : v k n = ↑(raw Goal.ranks n (n+(k : Int)) St.J) :=
      coefficient Goal.ranks v (by intro j m hm; simp [v, z, hm]) (rational Goal.ranks) n k
    simp only [alt, same, ih]

#print axioms face_eq
#print axioms signed_eq
#print axioms all_lengths
#print axioms euler_check

end ThreeSigns
