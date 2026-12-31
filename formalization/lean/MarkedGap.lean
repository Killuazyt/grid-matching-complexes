import Std

/-!
Checking matrix identities of unbounded size by cutting gaps.
Positions are numbered from zero. A long interval avoiding the two
marked positions can be stretched by a fixed period d. Individual
entries are unchanged on stretching a gap of length at least two.
For a product, the first difference is unchanged from gap length four.
All entries and all sums below are integral.
-/

namespace MarkedGap

abbrev Mat := Nat → Nat → Nat → Int

def shift (a d x : Nat) : Nat := if x < a then x else x + d

def outside (a k x : Nat) : Prop := x < a ∨ a + k ≤ x

def gap (n i j a k : Nat) : Prop :=
  i < n ∧ j < n ∧ a + k ≤ n ∧ outside a k i ∧ outside a k j

def LocalEntry (d : Nat) (X : Mat) : Prop :=
  ∀ n i j a, gap n i j a 2 →
    X (n+d) (shift a d i) (shift a d j) = X n i j

def jump (d a : Nat) (X : Mat) (n i j : Nat) : Int :=
  X (n+d) (shift a d i) (shift a d j) - X n i j

def LinearGap (d : Nat) (X : Mat) : Prop :=
  ∀ n i j a, gap n i j a 4 →
    jump d a X (n+d) (shift a d i) (shift a d j) = jump d a X n i j

theorem stretch {n i j a k : Nat} (d : Nat) (h : gap n i j a k) :
    gap (n+d) (shift a d i) (shift a d j) a (k+d) := by
  unfold gap outside at *
  unfold shift
  split <;> split <;> omega

theorem shrink {n i j a k m : Nat} (h : gap n i j a k) (hm : m ≤ k) :
    gap n i j a m := by
  unfold gap outside at *
  omega

theorem local_linear {d : Nat} {X : Mat} (h : LocalEntry d X) : LinearGap d X := by
  intro n i j a hg
  unfold jump
  rw [h _ _ _ _ (shrink (stretch d hg) (by omega)),
      h _ _ _ _ (shrink hg (by omega))]

def isum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n+1, f => isum n f + f n

theorem isum_congr {n : Nat} {f g : Nat → Int} (h : ∀ j, j < n → f j = g j) :
    isum n f = isum n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    rw [isum, isum, h m (by omega), ih (by intro j hj; apply h; omega)]

theorem isum_split (n m : Nat) (f : Nat → Int) :
    isum (n+m) f = isum n f + isum m (fun j => f (n+j)) := by
  induction m with
  | zero => simp [isum]
  | succ m ih =>
    rw [Nat.add_succ, isum, ih, isum, Int.add_assoc]

theorem isum_insert {n a : Nat} (d : Nat) (ha : a ≤ n) (f : Nat → Int) :
    isum (n+d) f =
      isum n (fun j => f (shift a d j)) + isum d (fun j => f (a+j)) := by
  have hleft : isum a (fun j => f (shift a d j)) = isum a f :=
    isum_congr (by intro j hj; simp [shift, hj])
  have hright : isum (n-a) (fun j => f (shift a d (a+j))) =
                isum (n-a) (fun j => f (a+d+j)) := by
    apply isum_congr
    intro j _
    congr 1
    unfold shift
    split <;> omega
  have h : ∀ g, isum n g = isum a g + isum (n-a) (fun j => g (a+j)) := by
    intro g
    simpa only [show a + (n-a) = n by omega] using isum_split a (n-a) g
  have h' : isum (n+d) f =
      isum (a+d) f + isum (n-a) (fun j => f (a+d+j)) := by
    simpa only [show a + d + (n-a) = n+d by omega] using isum_split (a+d) (n-a) f
  rw [h', isum_split, h, hleft, hright]
  omega

def mul (X Y : Mat) : Mat := fun n i j => isum n fun k => X n i k * Y n k j
/-- The products already indexed by an old position survive insertion.
Use the two free positions to the right of the cut if k is before it,
or those to the left if k is after it. -/
theorem old_product {d n i j a k : Nat} {X Y : Mat}
    (hx : LocalEntry d X) (hy : LocalEntry d Y)
    (h : gap n i j a 4) (hk : k < n) :
    X (n+d) (shift a d i) (shift (a+2) d k) *
    Y (n+d) (shift (a+2) d k) (shift a d j) = X n i k * Y n k j := by
  unfold gap outside at h
  by_cases hb : k < a+2
  · have hi : shift a d i = shift (a+2) d i := by unfold shift; split <;> split <;> omega
    have hj : shift a d j = shift (a+2) d j := by unfold shift; split <;> split <;> omega
    rw [hi, hj,
        hx n i k (a+2) (by unfold gap outside; omega),
        hy n k j (a+2) (by unfold gap outside; omega)]
  · have ht : shift (a+2) d k = shift a d k := by unfold shift; split <;> split <;> omega
    rw [ht, hx n i k a (by unfold gap outside; omega),
        hy n k j a (by unfold gap outside; omega)]

theorem jump_product {d : Nat} {X Y : Mat} (hx : LocalEntry d X)
    (hy : LocalEntry d Y) (n i j a : Nat) (h : gap n i j a 4) :
    jump d a (mul X Y) n i j =
      isum d (fun t => X (n+d) (shift a d i) (a+2+t) *
                       Y (n+d) (a+2+t) (shift a d j)) := by
  have ha : a+2 ≤ n := by unfold gap at h; omega
  unfold jump mul
  rw [isum_insert d ha]
  have hold := isum_congr (n:=n) (fun k hk => old_product hx hy h (k:=k) hk)
  rw [hold]
  omega

theorem product_linear {d : Nat} {X Y : Mat}
    (hx : LocalEntry d X) (hy : LocalEntry d Y) : LinearGap d (mul X Y) := by
  intro n i j a h
  have he := stretch d h
  rw [jump_product hx hy _ _ _ _ (shrink he (by omega)), jump_product hx hy _ _ _ _ h]
  apply isum_congr
  intro t ht
  unfold gap outside at h he
  let b := a+2+d
  have eqx : ∀ x, outside a 4 x →
        shift a d (shift a d x) = shift b d (shift a d x) := by
    intro x hg
    unfold outside at hg
    unfold b shift
    repeat' split
    all_goals omega
  have eqt : shift b d (a+2+t) = a+2+t := by unfold b shift; split <;> omega
  have hxg : gap (n+d) (shift a d i) (a+2+t) b 2 := by
    unfold gap outside b
    omega
  have hyg : gap (n+d) (a+2+t) (shift a d j) b 2 := by
    unfold gap outside b
    omega
  have sx := hx _ _ _ _ hxg
  have sy := hy _ _ _ _ hyg
  rw [eqt] at sx sy
  rw [eqx i h.2.2.2.1, eqx j h.2.2.2.2, sx, sy]
theorem plus_linear {d : Nat} {X Y : Mat} (hx : LinearGap d X) (hy : LinearGap d Y) :
    LinearGap d (fun n i j => X n i j + Y n i j) := by
  intro n i j a h
  have hx' := hx _ _ _ _ h
  have hy' := hy _ _ _ _ h
  simp only [jump] at hx' hy' ⊢
  omega

theorem minus_linear {d : Nat} {X Y : Mat} (hx : LinearGap d X) (hy : LinearGap d Y) :
    LinearGap d (fun n i j => X n i j - Y n i j) := by
  intro n i j a h
  have hx' := hx _ _ _ _ h
  have hy' := hy _ _ _ _ h
  simp only [jump] at hx' hy' ⊢
  omega

theorem sum_linear {d : Nat} {X : Nat → Mat} (b : Nat)
    (h : ∀ k, k < b → LinearGap d (X k)) :
    LinearGap d (fun n i j => isum b (fun k => X k n i j)) := by
  induction b with
  | zero =>
    intro n i j a _
    simp [jump, isum]
  | succ m ih =>
    exact plus_linear (ih (by intro k hk; exact h k (by omega))) (h m (by omega))

theorem big_gap {n i j d : Nat} (hi : i < n) (hj : j < n)
    (hn : 11+6*d < n) : ∃ a, gap n i j a (4+d+d) := by
  by_cases h : 4+d+d ≤ i ∧ 4+d+d ≤ j
  · exact ⟨0, by unfold gap outside; omega⟩
  by_cases l : i+1+(4+d+d) ≤ j
  · exact ⟨i+1, by unfold gap outside; omega⟩
  by_cases r : j+1+(4+d+d) ≤ i
  · exact ⟨j+1, by unfold gap outside; omega⟩
  exact ⟨max i j + 1, by unfold gap outside; omega⟩

theorem unshift {n i j a d : Nat} (hg : gap n i j a (4+d+d)) :
    ∃ m p q, n = m+d+d ∧ gap m p q a 4 ∧
      i = shift a d (shift a d p) ∧ j = shift a d (shift a d q) := by
  let f := fun x => if x < a then x else x - (d+d)
  have point : ∀ x, x < n → outside a (4+d+d) x →
        f x < n-(d+d) ∧ outside a 4 (f x) ∧ x = shift a d (shift a d (f x)) := by
    intro x hx ho
    unfold gap outside at hg
    unfold outside at ho
    unfold outside shift f
    repeat' split
    all_goals omega
  obtain ⟨hi, hj, hb, pi, pj⟩ := hg
  obtain ⟨l, r, v⟩ := point i hi pi
  obtain ⟨s, t, w⟩ := point j hj pj
  exact ⟨n-(d+d), f i, f j, by omega, ⟨l,s,by omega,r,t⟩,v,w⟩

/-- An arbitrary length restriction is allowed if subtracting one period
preserves it whenever the smaller size is at least four. -/
theorem cutoff {d : Nat} (hd : 0 < d) {X : Mat} (hx : LinearGap d X)
    (ok : Nat → Prop) (down : ∀ m, 4 ≤ m → ok (m+d) → ok m)
    (checked : ∀ n, ok n → n ≤ 11+6*d → ∀ i j, i < n → j < n → X n i j = 0) :
    ∀ n, ok n → ∀ i j, i < n → j < n → X n i j = 0 := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn i j hi hj
    by_cases small : n ≤ 11+6*d
    · exact checked n hn small i j hi hj
    obtain ⟨a, hg⟩ := big_gap (d:=d) hi hj (by omega)
    obtain ⟨m, p, q, rfl, g, rfl, rfl⟩ := unshift hg
    have h4 : 4 ≤ m := by unfold gap at g; omega
    have hmd := down (m+d) (by omega) hn
    have hm := down m h4 hmd
    have ge := stretch d g
    have z1 := ih m (by omega) hm p q g.1 g.2.1
    have z2 := ih (m+d) (by omega) hmd _ _ ge.1 ge.2.1
    have eq := hx m p q a g
    unfold jump at eq
    omega
/-- A gap shorter than two is kept. Longer gaps keep their residue. -/
def cap (d g : Nat) : Nat := if g < 2 then g else 2 + (g - 2) % d

theorem cap_plus {x d : Nat} (hx : 2 ≤ x) : cap d (x+d) = cap d x := by
  have h : x+d-2 = (x-2)+d := by omega
  simp [cap, show ¬ x < 2 by omega, show ¬ x+d < 2 by omega, h, Nat.add_mod_right]

structure Pattern where
  order : Ordering
  left : Nat
  middle : Nat
  right : Nat
  deriving Repr, DecidableEq

def pattern (d n i j : Nat) : Pattern :=
  if i < j then ⟨.lt, cap d i, cap d (j-i-1), cap d (n-j-1)⟩
  else if i = j then ⟨.eq, cap d i, 0, cap d (n-i-1)⟩
  else ⟨.gt, cap d j, cap d (i-j-1), cap d (n-i-1)⟩

theorem stretch_one {n x a : Nat} (d : Nat) (h : outside a 2 x) (ha : a+2 ≤ n) :
    cap d (shift a d x) = cap d x ∧
    cap d (n+d-shift a d x-1) = cap d (n-x-1) := by
  unfold outside at h
  unfold shift
  split
  · rename_i hl
    exact ⟨rfl, by rw [show n+d-x-1 = n-x-1+d by omega, cap_plus (by omega)]⟩
  · exact ⟨cap_plus (by omega), by rw [show n+d-(x+d)-1 = n-x-1 by omega]⟩

theorem stretch_two {i j a : Nat} (d : Nat) (_hi : outside a 2 i) (hj : outside a 2 j) :
    cap d (shift a d j-shift a d i-1) = cap d (j-i-1) := by
  unfold outside at *
  unfold shift
  split <;> split
  · rfl
  · rw [show j-(i+d)-1 = 0 by omega, show j-i-1=0 by omega]
  · rw [show j+d-i-1 = j-i-1+d by omega, cap_plus (by omega)]
  · rw [show j+d-(i+d)-1 = j-i-1 by omega]

theorem shift_order (a d i j : Nat) : shift a d i < shift a d j ↔ i < j := by
  unfold shift
  split <;> split <;> omega

theorem same_pattern {n i j a : Nat} (d : Nat) (h : gap n i j a 2) :
    pattern d (n+d) (shift a d i) (shift a d j) = pattern d n i j := by
  obtain ⟨_,_,ha,hi,hj⟩ := h
  have eq : shift a d i = shift a d j ↔ i = j := by
    have := shift_order a d i j
    have := shift_order a d j i
    omega
  have fi := stretch_one d hi ha
  have fj := stretch_one d hj ha
  simp only [pattern, shift_order, eq, fi.1, fi.2, fj.1, fj.2,
             stretch_two d hi hj, stretch_two d hj hi]

def table (d : Nat) (f : Pattern → Int) : Mat := fun n i j => f (pattern d n i j)

theorem table_local (d : Nat) (f : Pattern → Int) : LocalEntry d (table d f) := by
  intro n i j a h
  unfold table
  rw [same_pattern d h]
/-- Extend from single matrix entries to fixed-width block identities. -/
theorem block_product {d : Nat} (b : Nat) (X Y : Nat → Mat)
    (hx : ∀ k, k < b → LocalEntry d (X k)) (hy : ∀ k, k < b → LocalEntry d (Y k)) :
    LinearGap d (fun n i j => isum b (fun k => mul (X k) (Y k) n i j)) :=
  sum_linear (X:=fun k => mul (X k) (Y k)) b
    (by intro k hk; exact product_linear (hx k hk) (hy k hk))

theorem cutoffAB {X : Mat} (hx : LinearGap 1 X) (p : Nat) (hp : p ≤ 4)
    (checked : ∀ n, p ≤ n → n ≤ 17 → ∀ i j, i < n → j < n → X n i j = 0) :
    ∀ n, p ≤ n → ∀ i j, i < n → j < n → X n i j = 0 :=
  cutoff (d:=1) (by decide) hx (fun n => p ≤ n) (by intro m hm _; omega) checked

theorem cutoffC {X : Mat} (hx : LinearGap 3 X) (r : Nat)
    (checked : ∀ n, (2 ≤ n ∧ n % 3 = r) → n ≤ 29 →
      ∀ i j, i < n → j < n → X n i j = 0) :
    ∀ n, (2 ≤ n ∧ n % 3 = r) → ∀ i j, i < n → j < n → X n i j = 0 :=
  cutoff (d:=3) (by decide) hx (fun n => 2 ≤ n ∧ n % 3 = r)
    (by intro m hm he; omega) checked

#print axioms table_local
#print axioms block_product
#print axioms cutoffAB
#print axioms cutoffC

end MarkedGap
