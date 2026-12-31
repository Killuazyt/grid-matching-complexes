import Std

/-!
Rank arithmetic for the open three-row strip.
Start with the shifts and multiplicities of Proposition 4.1.
Reflections give the same unlabelled counts and have been combined.
All occurrences of degree in this file refer to matching size.
-/

namespace ThreeRanks

inductive St where
  | J | A (k : Nat) | U | D | E | G | B (k : Nat) | C (k : Nat)
open St

def s (k : Nat) : Nat := (2*k+2)/3
def c (k : Nat) : Nat := (2*k)/3

/-- Unlabelled rank of the input state, with J = J7 and U = J3. -/
def endRank : St → Nat
  | A k | B k => s k + 1
  | D | C _ => 0
  | _ => 1

inductive Goal where
  | ranks | returns
open Goal

/-- Count either all terminal ranks or just the copies of J. -/
def terminal : Goal → St → Nat
  | ranks, X => endRank X
  | returns, J => 1
  | returns, _ => 0

variable (mode : Goal)

/-- Degree of the terminal class when present, extended to acyclic states. -/
def deg : St → Int
  | A _ | B _ | D | G => 1
  | _ => 0

/-- Use the original shifts, grading by the absolute size q. -/
def raw : Nat → Int → St → Nat
  | 0, q, X => if q = deg X then terminal mode X else 0
  | n+1, q, J => raw n q (A 0)
  | n+1, q, A k => raw n (q-1) (A (k+1)) + 2*s k * raw n (q-2) U
  | n+1, q, U => raw n (q-1) U + raw n q D
  | n+1, q, D => raw n (q-2) E
  | n+1, q, E => raw n (q-1) U + raw n q G
  | n+1, q, G => raw n (q-1) (B 0) + raw n (q-2) (C 0)
  | n+1, q, B k => raw n (q-1) (B (k+1)) + 2*s k * raw n (q-2) (C 0)
  | n+1, q, C k => raw n (q-1) (C (k+1)) + c k * raw n (q-2) J

/-- Record only the number j of returns to J. -/
def count : Nat → Int → St → Nat
  | 0, j, X => if j = 0 then terminal mode X else 0
  | n+1, j, J => count n j (A 0)
  | n+1, j, A k => count n j (A (k+1)) + 2*s k * count n j U
  | n+1, j, U => count n j U + count n j D
  | n+1, j, D => count n j E
  | n+1, j, E => count n j U + count n j G
  | n+1, j, G => count n j (B 0) + count n j (C 0)
  | n+1, j, B k => count n j (B (k+1)) + 2*s k * count n j (C 0)
  | n+1, j, C k => count n j (C (k+1)) + c k * count n (j-1) J

theorem normalized (n : Nat) (q : Int) (X : St) :
    raw mode n q X = count mode n (q-n-deg X) X := by
  induction n generalizing q X with
  | zero =>
    simp only [raw, count]
    split <;> split <;> first | rfl | omega
  | succ n ih =>
    cases X <;> simp only [raw, ih, count, deg] <;> grind

/-- Least length of the first return from each state. -/
def dist : St → Int
  | J => 10
  | A k => if k = 0 then 9 else 8
  | U => 7
  | D => 6
  | E => 5
  | G => 4
  | B k => if k = 0 then 5 else 4
  | C k => if k = 0 then 3 else if k = 1 then 2 else 1

def endsWithoutReturn (n : Nat) : St → Prop
  | C _ => False
  | D => 0 < n
  | _ => True

def noReturn : Goal → Nat → St → Prop
  | ranks, n, X => endsWithoutReturn n X
  | returns, n, J => n = 0
  | returns, _, _ => False

theorem s_zero (k : Nat) : s k = 0 ↔ k = 0 := by unfold s; omega
theorem c_zero (k : Nat) : c k = 0 ↔ k ≤ 1 := by unfold c; omega

theorem vacancies (n : Nat) (j : Int) (X : St) :
    count mode n j X = 0 ↔
      ¬ ((j = 0 ∧ noReturn mode n X) ∨ (0 < j ∧ 10*(j-1) + dist X ≤ n)) := by
  induction n generalizing j X with
  | zero =>
    cases mode <;> cases X <;> simp [count, terminal, endRank, noReturn, endsWithoutReturn, dist] <;> grind
  | succ n ih =>
    cases mode <;> cases X <;>
      simp only [count, Nat.add_eq_zero_iff, Nat.mul_eq_zero, s_zero, c_zero, ih,
        noReturn, endsWithoutReturn, dist] <;> grind

theorem support (n : Nat) (j : Int) :
    0 < count mode n j J ↔ 0 ≤ j ∧ 10*j ≤ n ∧ (mode = ranks ∨ 0 < j ∨ n = 0) := by
  have h := vacancies mode n j J
  cases mode <;> simp [dist, noReturn, endsWithoutReturn] at h ⊢ <;> grind

theorem raw_support (n : Nat) (q : Int) :
    0 < raw ranks n q J ↔ (n : Int) ≤ q ∧ q ≤ n + (↑n : Int) / 10 := by
  rw [normalized, support]
  simp [deg]
  intro
  constructor <;> intro <;> omega

/-- Extend the coefficient sequences by zero at negative lengths. -/
abbrev StreamZ := Int → Int

def z (X : St) (j n : Int) : Int :=
  if n < 0 then 0 else ↑(count mode n.toNat j X)

def unitSeries (j n : Int) : Int := if n = 0 ∧ j = 0 then 1 else 0

def seed (mode : Goal) (j n : Int) : Int :=
  match mode with
  | ranks => unitSeries j n
  | returns => 0

def step (f : St → Int → Int) (j : Int) : St → Int
  | J => f (A 0) j
  | A k => f (A (k+1)) j + 2 * (s k : Int) * f U j
  | U => f U j + f D j
  | D => f E j
  | E => f U j + f G j
  | G => f (B 0) j + f (C 0) j
  | B k => f (B (k+1)) j + 2 * (s k : Int) * f (C 0) j
  | C k => f (C (k+1)) j + (c k : Int) * f J (j-1)

theorem step_eq (X : St) (j n : Int) :
    z mode X j n = (terminal mode X : Int) * unitSeries j n +
       step (fun Y t => z mode Y t (n-1)) j X := by
  by_cases h : n ≤ 0
  · by_cases hn : n = 0
    · subst n
      cases X <;> by_cases hj : j = 0 <;> simp [hj, z, count, unitSeries, step]
    · have lt : n < 0 := by omega
      have l : n-1 < 0 := by omega
      cases X <;> simp [z, step, unitSeries, hn, lt, l]
  · obtain ⟨k, rfl⟩ : ∃ k : Nat, n = ↑k + 1 := ⟨(n-1).toNat, by omega⟩
    have h1 : ¬ (k : Int) + 1 < 0 := by omega
    have h2 : (k : Int) + 1 ≠ 0 := by omega
    have h3 : ((k : Int) + 1).toNat = k+1 := by omega
    have h4 : ¬ (k : Int) < 0 := by omega
    cases X <;> simp [z, unitSeries, h1, h2, h3, h4, count, step, Int.natCast_mul,
      Int.natCast_add]

/-- Multiplication by (1-x)(1-x³), written on coefficients. -/
def L (f : StreamZ) (n : Int) := f n - f (n-1) - f (n-3) + f (n-4)

/-- Operator (E-1)(E³-1) in the state index, where E is the forward shift.
This fourth-order recurrence passes from the forcing to the solution. -/
def fourth (h : Nat → StreamZ) :=
  ∀ (k : Nat) (n : Int), h (k+4) n + h k n = h (k+3) n + h (k+1) n

theorem propagate {h a : Nat → StreamZ}
    (base : ∀ k n, n < 0 → h k n = 0)
    (rec : ∀ k n, h k n = h (k+1) (n-1) + a k n)
    (ha : fourth a) : fourth h := by
  intro k n
  by_cases hn : n < 0
  · simp [base _ n hn]
  obtain ⟨m, rfl⟩ : ∃ m : Nat, n = ↑m := ⟨n.toNat, by omega⟩
  clear hn
  induction m generalizing k with
  | zero =>
    have hz : ∀ k, h k 0 = a k 0 := by
      intro i
      rw [rec, base _ _ (by decide), Int.zero_add]
    simpa only [Int.natCast_zero, hz] using ha k 0
  | succ m ih =>
    have h' : ∀ k, h k ↑(m+1) = h (k+1) m + a k ↑(m+1) := by
      intro i
      rw [rec, show (↑(m+1) : Int) - 1 = m by omega]
    simp only [h']
    have t := ih (k+1)
    have u := ha k ↑(m+1)
    simp only [Nat.add_assoc, Nat.reduceAdd] at t ⊢
    omega

theorem eliminate {h a : Nat → StreamZ}
    (base : ∀ k n, n < 0 → h k n = 0)
    (rec : ∀ k n, h k n = h (k+1) (n-1) + a k n)
    (ha : fourth a) (n : Int) :
    L (h 0) n = a 0 n + a 1 (n-1) - a 0 (n-1) + a 2 (n-2) - a 1 (n-2) +
      a 3 (n-3) - a 2 (n-3) - a 0 (n-3) := by
  have h4 := propagate base rec ha 0 (n-4)
  have a0 := rec 0 n
  have a1 := rec 1 (n-1)
  have a2 := rec 2 (n-2)
  have a3 := rec 3 (n-3)
  have b0 := rec 0 (n-1)
  have b1 := rec 1 (n-2)
  have b2 := rec 2 (n-3)
  have c0 := rec 0 (n-3)
  simp only [Int.sub_sub, Int.reduceAdd, Nat.reduceAdd] at *
  unfold L
  omega

theorem fourth_linear (r : Nat → Nat) (hr : ∀ k, r (k+3) = r k + 2)
    (f g : StreamZ) : fourth (fun k n => f n + (r k : Int) * g n) := by
  intro k n
  dsimp
  change _ + (r ((k+1)+3) : Int) * _ + _ = _
  rw [hr, hr, Int.natCast_add, Int.natCast_add]
  grind

def numerB (f : StreamZ) (n : Int) := f n + f (n-1) + f (n-2) - f (n-3)
def shiftS (f : StreamZ) (n : Int) := f (n-2) + f (n-3)
def shiftC (f : StreamZ) (n : Int) := f (n-3) + f (n-4)

theorem eliminateAB (X : Nat → St) (Y : St) (j : Int)
    (rec : ∀ k n, z mode (X k) j n = z mode (X (k+1)) j (n-1) +
      (seed mode j n + (s k : Int)*(seed mode j n + 2*z mode Y j (n-1)))) (n : Int) :
    L (z mode (X 0) j) n = numerB (seed mode j) n + 2*shiftS (z mode Y j) n := by
  have f := fourth_linear s (by intro k; unfold s; omega)
    (seed mode j) (fun m => seed mode j m + 2*z mode Y j (m-1))
  have h := eliminate (h:=fun k => z mode (X k) j) (by intro k m hm; simp [z, hm]) rec f n
  simp only [show s 0 = 0 by decide, show s 1 = 1 by decide,
    show s 2 = 2 by decide, show s 3 = 2 by decide, Int.sub_sub, Int.reduceAdd,
    Int.natCast_zero, Int.natCast_one, show (↑(2:Nat) : Int) = 2 by rfl] at h
  unfold numerB shiftS
  omega

theorem clear_A (j n : Int) :
    L (z mode (A 0) j) n = numerB (seed mode j) n + 2*shiftS (z mode U j) n := by
  apply eliminateAB
  intro k m
  rw [step_eq]
  cases mode <;> simp [terminal, endRank, step, seed] <;> grind

theorem clear_B (j n : Int) :
    L (z mode (B 0) j) n = numerB (seed mode j) n + 2*shiftS (z mode (C 0) j) n := by
  apply eliminateAB
  intro k m
  rw [step_eq]
  cases mode <;> simp [terminal, endRank, step, seed] <;> grind

theorem clear_C (j n : Int) :
    L (z mode (C 0) j) n = shiftC (z mode J (j-1)) n := by
  have f := fourth_linear c (by intro k; unfold c; omega)
    (fun _ => 0) (fun m => z mode J (j-1) (m-1))
  have h := eliminate (h:=fun k => z mode (C k) j) (by intro k m hm; simp [z, hm])
    (by intro k m; rw [step_eq]; cases mode <;> simp [step, terminal, endRank]) f n
  simp only [show c 0 = 0 by decide, show c 1 = 0 by decide,
    show c 2 = 1 by decide, show c 3 = 2 by decide, Int.sub_sub, Int.reduceAdd,
    Int.natCast_zero, Int.natCast_one, show (↑(2:Nat) : Int) = 2 by rfl] at h
  unfold shiftC
  omega

/-- Multiplication by 1-x-x³. -/
def den (f : StreamZ) (n : Int) := f n - f (n-1) - f (n-3)

theorem start (j n : Int) :
    z mode J j n = unitSeries j n + z mode (A 0) j (n-1) := by
  rw [step_eq]
  cases mode <;> simp [terminal, endRank, step]

theorem through_U (j n : Int) :
    den (z mode U j) n = seed mode j n + seed mode j (n-2) + seed mode j (n-3) +
      z mode (B 0) j (n-4) + z mode (C 0) j (n-4) := by
  have hu := step_eq mode U j n
  have hd := step_eq mode D j (n-1)
  have he := step_eq mode E j (n-2)
  have hg := step_eq mode G j (n-3)
  unfold den
  cases mode <;> simp [step, terminal, endRank, seed, Int.sub_sub] at hu hd he hg ⊢ <;> omega

/-- The three polynomials as backshift operators. -/
def P (f : StreamZ) : StreamZ :=
  let g := fun n => f n - 2*f (n-1) + f (n-2) + 3*f (n-4) - 3*f (n-5) +
    f (n-6) + f (n-7) + 2*f (n-8)
  L (fun n => g n + g (n-2))

def Q (f : StreamZ) : StreamZ := L (L (L (den f)))

def R (f : StreamZ) (n : Int) := 2 * (f (n-10) + f (n-11) + f (n-12) +
    4*f (n-13) + 5*f (n-14) + 3*f (n-15) + f (n-16))

def zero (f : StreamZ) : Prop := ∀ n, f n = 0

theorem zeroL {f} (h : zero f) : zero (L f) := by
  intro n
  simp [L, h _]

theorem zeroDen {f} (h : zero f) : zero (den f) := by
  intro n
  simp [den, h _]

theorem zeroS {f} (h : zero f) : zero (shiftS f) := by
  intro n
  simp [shiftS, h _]

set_option maxHeartbeats 4000000 in
/-- Linear combination of the five polynomial equations. -/
theorem combine (f a b u v e g l : StreamZ)
    (hf : zero (fun n => f n - l n - a (n-1)))
    (ha : zero (fun n => L a n - numerB e n - 2*shiftS u n))
    (hb : zero (fun n => L b n - numerB e n - 2*shiftS v n))
    (hu : zero (fun n => den u n - e n - e (n-2) - e (n-3) - b (n-4) - v (n-4)))
    (hv : zero (fun n => L v n - shiftC g n)) (n : Int) :
    Q f n = P e n + Q l n - Q e n + R g n := by
  have w0 := zeroL (zeroL (zeroL (zeroDen hf))) n
  have w1 := zeroL (zeroL (zeroDen ha)) (n-1)
  have w2 := zeroS (zeroL (zeroL hu)) (n-1)
  have w3 := zeroS (zeroL hb) (n-5)
  have w4 := zeroS (zeroL hv) (n-5)
  have w5 := zeroS (zeroS hv) (n-5)
  simp only [Q, P, R, L, den, numerB, shiftS, shiftC, Int.sub_sub, Int.reduceAdd] at w0 w1 w2 w3 w4 w5 ⊢
  omega

def num : Goal → StreamZ → StreamZ
  | ranks => P
  | returns => Q

/-- Coefficient forms of (Q-tR)F=P and (Q-tR)D=Q. -/
theorem rational (j n : Int) :
    Q (z mode J j) n = num mode (unitSeries j) n + R (z mode J (j-1)) n := by
  have en : num mode (unitSeries j) n =
      P (seed mode j) n + Q (unitSeries j) n - Q (seed mode j) n := by
    cases mode
    · rw [num, show seed ranks j = unitSeries j by rfl]
      omega
    · have e : seed returns j = fun _ => 0 := rfl
      have a : Q (fun _ => 0) n = 0 := by simp [Q, L, den]
      have b : P (fun _ => 0) n = 0 := by simp [P, L]
      rw [num, e, a, b]
      omega
  rw [en]
  refine combine (z mode J j) (z mode (A 0) j) (z mode (B 0) j) (z mode U j) (z mode (C 0) j)
    (seed mode j) (z mode J (j-1)) (unitSeries j) ?_ ?_ ?_ ?_ ?_ n
  · intro m
    dsimp only
    have := start mode j m
    omega
  · intro m
    dsimp only
    have := clear_A mode j m
    omega
  · intro m
    dsimp only
    have := clear_B mode j m
    omega
  · intro m
    dsimp only
    have := through_U mode j m
    omega
  · intro m
    dsimp only
    have := clear_C mode j m
    omega

theorem z_support (j n : Int) :
    z mode J j n = 0 ↔ j < 0 ∨ n < 10*j ∨ (mode = returns ∧ j = 0 ∧ n ≠ 0) := by
  unfold z
  have := support mode n.toNat j
  cases mode <;> split <;> simp_all <;> omega

/-- Compare outputs at the first possible delay d with coefficient b. -/
def initial (T : StreamZ → StreamZ) (d b : Int) : Prop :=
  ∀ f g n, (∀ m, m < n-d → f m = g m) →
    T f n - T g n = b * (f (n-d) - g (n-d))

theorem compose_initial {T S : StreamZ → StreamZ}
    (ht : initial T 0 1) (hs : initial S 0 1) :
    initial (fun f => T (S f)) 0 1 := by
  intro f g n h
  have e : ∀ m, m < n-0 → S f m = S g m := by
    intro m hm
    have eq := hs f g m (by intro i hi; apply h; omega)
    simp only [Int.sub_zero] at eq
    rw [h m hm] at eq
    omega
  simpa using (ht (S f) (S g) n e).trans (by simp [hs f g n h])

theorem initialQ : initial Q 0 1 := by
  have h : initial L 0 1 := by
    intro f g n hh
    unfold L
    rw [hh (n-1) (by omega), hh (n-3) (by omega), hh (n-4) (by omega)]
    simp
    omega
  have hd : initial den 0 1 := by
    intro f g n hh
    unfold den
    rw [hh (n-1) (by omega), hh (n-3) (by omega)]
    simp
    omega
  have t := compose_initial h (compose_initial h (compose_initial h hd))
  exact t

theorem initialR : initial R 10 2 := by
  intro f g n h
  unfold R
  rw [h (n-11) (by omega), h (n-12) (by omega), h (n-13) (by omega),
    h (n-14) (by omega), h (n-15) (by omega), h (n-16) (by omega)]
  omega

/-- Every sequence with the same lower boundary and equation agrees with z. -/
theorem unique (f : Int → StreamZ) (base : ∀ j n, n < 0 → f j n = 0)
    (eqn : ∀ j n, Q (f j) n = num mode (unitSeries j) n + R (f (j-1)) n)
    (j n : Int) : f j n = z mode J j n := by
  have below : ∀ j n, n < 0 → f j n = z mode J j n := by
    intro t m hm
    rw [base _ _ hm]
    simp [z, hm]
  by_cases hn : n < 0
  · exact below j n hn
  obtain ⟨k, rfl⟩ : ∃ k : Nat, n = ↑k := ⟨n.toNat, by omega⟩
  clear hn
  induction k using Nat.strongRecOn generalizing j with
  | ind k ih =>
    have agree : ∀ t m, m < (k : Int) → f t m = z mode J t m := by
      intro t m hm
      by_cases hx : m < 0
      · exact below t m hx
      obtain ⟨l, rfl⟩ : ∃ l : Nat, m = ↑l := ⟨m.toNat, by omega⟩
      exact ih l (by omega) t
    have wq := initialQ (f j) (z mode J j) k (by intro m hm; apply agree; omega)
    have wr := initialR (f (j-1)) (z mode J (j-1)) k (by intro m hm; apply agree; omega)
    rw [agree (j-1) (k-10) (by omega)] at wr
    rw [eqn, rational, Int.sub_zero] at wq
    omega

theorem diagonal_step (j : Int) (hj : 0 ≤ j) :
    z mode J (j+1) (10*(j+1)) = 2 * z mode J j (10*j) := by
  let n := 10*(j+1)
  have a := initialQ (z mode J (j+1)) (fun _ => 0) n
    (by intro m hm
        apply (z_support _ _ _).2
        unfold n at hm
        exact Or.inr (Or.inl (by omega)))
  have b := initialR (z mode J j) (fun _ => 0) n
    (by intro m hm
        apply (z_support _ _ _).2
        unfold n at hm
        exact Or.inr (Or.inl (by omega)))
  have r := rational mode (j+1) n
  have empty : unitSeries (j+1) = (fun _ => 0) := by
    funext m
    simp [unitSeries, show j+1 ≠ 0 by omega]
  have eQ : Q (fun _ => 0) n = 0 := by simp [Q, L, den]
  have eR : R (fun _ => 0) n = 0 := by simp [R]
  have eP : num mode (unitSeries (j+1)) n = 0 := by
    cases mode <;> simp [num, empty, P, Q, L, den]
  simp only [eQ, Int.sub_zero] at a
  rw [eR, show n-10 = 10*j by unfold n; omega] at b
  rw [eP, Int.add_sub_cancel] at r
  change z mode J (j+1) n = _
  omega

theorem diagonal (k : Nat) : z mode J k (10*(k : Int)) = 2^k := by
  induction k with
  | zero => cases mode <;> decide
  | succ k ih =>
    rw [show ((k+1 : Nat) : Int) = (k : Int)+1 by omega, diagonal_step mode k (by omega), ih]
    rw [Int.pow_succ, Int.mul_comm]

theorem raw_diagonal (k : Nat) : raw mode (10*k) (11*(k : Int)) J = 2^k := by
  have e := diagonal mode k
  have pos : ¬ 10*(k : Int) < 0 := by omega
  rw [z, ite_eq_right pos, show (10*(k : Int)).toNat = 10*k by omega] at e
  rw [normalized, show 11*(k : Int) - ↑(10*k) - deg J = k by simp only [deg]; omega]
  have p : ((2^k : Nat) : Int) = 2^k := by
    clear e pos
    induction k with
    | zero => rfl
    | succ k ih => rw [Nat.pow_succ, Int.natCast_mul, ih, Int.pow_succ]; rfl
  omega

theorem at_ten :
    raw ranks 10 10 J = 273 ∧ raw ranks 10 11 J = 2 ∧ raw returns 10 11 J = 2 := by decide +kernel

/-- For a candidate quotient f, identify its coefficients with the original
shifted ranks or counts without using a formal power series library. -/
theorem coefficient (f : Int → StreamZ) (base : ∀ j n, n < 0 → f j n = 0)
    (eqn : ∀ j n, Q (f j) n = num mode (unitSeries j) n + R (f (j-1)) n)
    (n : Nat) (j : Int) : f j n = ↑(raw mode n (n+j) J) := by
  rw [unique mode f base eqn, normalized]
  simp only [deg, z, show ¬ (n : Int) < 0 by omega, ite_false, Int.toNat_natCast,
    show ((n : Int) + j) - n - 0 = j by omega]

/-- Freudenthal's surjectivity range for the three suspensions in Section 6.
Here q counts matching edges, i.e. the homology dimension is q-1. -/
theorem strip_window (n q : Int) (hn : 3 ≤ n) (hq : q ≤ 3*n/2) :
    ∀ t : Int, 0 ≤ t → q-1+t ≤ 2*(n-2+t)+1 := by
  intro t ht
  omega

/-- Floors are taken in the integers, including (r-1)/2 = -1 for r=0.
The last bound is strict as needed for compression into the wedge. -/
theorem attachment_windows (l r : Int) (hl : 10 ≤ l) (hr : 0 ≤ r) :
    let m := 3*l/2
    let h := (3*l+3)/2
    let connX := (m+r-1)/2-1
    let connA := l+(r-1)/2
    let dimX := h+r-1
    let dimA := l+r+l/10-1
    1 ≤ connX ∧ 1 ≤ connA ∧
    (∀ s : Int, 0 ≤ s → s ≤ 3 → s + (3*l-s)/2 + r ≤ h+r) ∧
    (∀ t : Int, 0 ≤ t → dimA+t ≤ 2*(connX+t)+1 ∧ dimX+t ≤ 2*(connA+t)+1) ∧
    dimX < connA+connX+2 := by
  dsimp
  refine ⟨by omega, by omega, ?_, ?_, by omega⟩
  · intro s hs hu
    omega
  · intro t ht
    constructor <;> omega

#print axioms normalized
#print axioms support
#print axioms raw_support
#print axioms rational
#print axioms unique
#print axioms raw_diagonal
#print axioms at_ten
#print axioms coefficient
#print axioms strip_window
#print axioms attachment_windows

/-- The strict compression inequality can have only one unit of slack. -/
theorem attachment_endpoint (l r : Int) (hl : 10 ≤ l) :
    let m := 3*l/2
    let h := (3*l+3)/2
    let connX := (m+r-1)/2 - 1
    let connA := l + (r-1)/2
    let dimX := h+r-1
    let gap := connA+connX+2 - dimX
    gap = (l+3)/4 - 2 + (if l%2 = 0 then 1 else 0) +
      (if m%2 = 0 ∧ r%2 = 1 then 1 else 0) ∧
    (gap = 1 ↔ l = 11 ∧ r%2 = 0) := by
  dsimp
  constructor
  · repeat' split
    all_goals omega
  · constructor <;> intro <;> omega

theorem eleven :
    raw ranks 11 12 J = 12 ∧ raw returns 11 12 J = 10 := by decide +kernel

#print axioms attachment_endpoint
#print axioms eleven

end ThreeRanks
