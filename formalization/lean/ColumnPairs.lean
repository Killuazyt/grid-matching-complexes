import ColumnSections
import ColumnTRetr

/-! Binary sums, including the case of a padded first factor. -/
namespace ColumnSpace
open ColumnMaps (Additive)
variable {I L M N P R : Type}
variable {X : Space I} {Y : Space L} {Z : Space M}

theorem compose {f : V I → V L} {g : V L → V M} (a : Additive f) (b : Additive g) :
    Additive (fun v => g (f v)) := by
  intro v w
  dsimp only
  rw [a v w,b _ _]

theorem Retr.thenDo (t : Retr X Y) (u : Retr Y Z) (hz : Good Z) : Retr X Z := by
  obtain ⟨f,g,k,p⟩ := t
  obtain ⟨a,b,h,r⟩ := u
  refine ⟨fun x => a (f x),fun z => g (b z),fun z => h z + a (k (b z)),
    compose p.add_F r.add_F,compose r.add_G p.add_G,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · intro v w
    dsimp only
    rw [r.add_K v w, r.add_G v w,p.add_K _ _,r.add_F _ _]
    funext i; simp only [at_add]; omega
  · intro U q v e hv
    exact r.map_F e (p.map_F e hv)
  · intro U q v e hv
    exact p.map_G e (r.map_G e hv)
  · intro U q v e hv
    exact hz.ok_add (r.map_K e hv) (r.map_F e (p.map_K e (r.map_G e hv)))
  · intro U q v e hv
    rw [r.chain_F e (p.map_F e hv),p.chain_F e hv]
  · intro U q v e hv
    rw [p.chain_G e (r.map_G e hv),r.chain_G e hv]
  · intro U q v e hv
    rw [r.inv e (p.map_F e hv),p.inv e hv]
  · intro U q v e hv
    have sub := r.map_G e hv
    have eq := congrArg a (p.deform e sub)
    rw [r.add_F _ _,r.add_F _ _,r.chain_G e hv] at eq
    rw [hz.d_add _ _ _,r.chain_F e (p.map_K e sub)]
    have ee := r.deform e hv
    funext i
    have s := congrFun eq i
    have t := congrFun ee i
    simp only [at_add] at s t ⊢
    omega

structure Parts (X : Space I) (Y : Space L) (Z : Space M) where
  fst : V I → V L
  snd : V I → V M
  put : V L → V M → V I
  add_fst : Additive fst
  add_snd : Additive snd
  add_put : ∀ u v w t, put (u+v) (w+t) = put u w + put v t
  unique : ∀ v, put (fst v) (snd v) = v
  get : ∀ {U q v}, X.ok U q v → Y.ok U q (fst v) ∧ Z.ok U q (snd v)
  make : ∀ {U q y z}, Y.ok U q y → Z.ok U q z →
    X.ok U q (put y z) ∧ fst (put y z) = y ∧ snd (put y z) = z
  df : ∀ q v, fst (X.d q v) = Y.d q (fst v)
  ds : ∀ q v, snd (X.d q v) = Z.d q (snd v)

theorem Parts.same (p : Parts X Y Z) {v w} (e : p.fst v = p.fst w)
    (f : p.snd v = p.snd w) : v = w :=
  (p.unique v).symm.trans ((congr (congrArg p.put e) f).trans (p.unique w))

variable {X' : Space N} {Y' : Space P} {Z' : Space R}

def Parts.action (p : Parts X Y Z) (r : Parts X' Y' Z')
    (f : V L → V P) (g : V M → V R) (z : V I) := r.put (f (p.fst z)) (g (p.snd z))

theorem Parts.plus (p : Parts X Y Z) (r : Parts X' Y' Z')
    {f : V L → V P} {g : V M → V R} (hf : Additive f) (hg : Additive g) :
    Additive (p.action r f g) := by
  intro u v
  rw [action,p.add_fst _ _,p.add_snd _ _,hf _ _,hg _ _,r.add_put]
  rfl

theorem Parts.apply_ok (p : Parts X Y Z) (r : Parts X' Y' Z')
    {f : V L → V P} {g : V M → V R} {U : Nat} {q d : Int} {v : V I}
    (h : X.ok U q v)
    (a : ∀ {y}, Y.ok U q y → Y'.ok U d (f y))
    (b : ∀ {z}, Z.ok U q z → Z'.ok U d (g z)) :
    X'.ok U d (p.action r f g v) ∧
      r.fst (p.action r f g v) = f (p.fst v) ∧ r.snd (p.action r f g v) = g (p.snd v) :=
  r.make (a (p.get h).1) (b (p.get h).2)

theorem pair_retr (p : Parts X Y Z) (r : Parts X' Y' Z')
    (hx : Good X) (hx' : Good X') (l : Retr Y Y') (m : Retr Z Z') :
    Retr X X' := by
  obtain ⟨a,b,c,lt⟩ := l
  obtain ⟨f,g,k,rt⟩ := m
  let F := p.action r a f
  let G := r.action p b g
  let K := r.action r c k
  have fa {U q v} (u : U < 8) (h : X.ok U q v) :
      X'.ok U q (F v) ∧ r.fst (F v) = a (p.fst v) ∧ r.snd (F v) = f (p.snd v) :=
    p.apply_ok r h (fun t => lt.map_F u t) (fun t => rt.map_F u t)
  have ga {U q v} (u : U < 8) (h : X'.ok U q v) :
      X.ok U q (G v) ∧ p.fst (G v) = b (r.fst v) ∧ p.snd (G v) = g (r.snd v) :=
    r.apply_ok p h (fun t => lt.map_G u t) (fun t => rt.map_G u t)
  have ka {U q v} (u : U < 8) (h : X'.ok U q v) :
      X'.ok U (q+1) (K v) ∧ r.fst (K v) = c (r.fst v) ∧ r.snd (K v) = k (r.snd v) :=
    r.apply_ok r h (fun t => lt.map_K u t) (fun t => rt.map_K u t)
  refine ⟨F,G,K,p.plus r lt.add_F rt.add_F,r.plus p lt.add_G rt.add_G,
    r.plus r lt.add_K rt.add_K,fun u h => (fa u h).1,fun u h => (ga u h).1,
    fun u h => (ka u h).1,?_,?_,?_,?_⟩
  · intro U q v u h
    have e := (fa u (hx.d_ok u h)).2
    apply r.same
    · rw [r.df,(fa u h).2.1,e.1,p.df,lt.chain_F u (p.get h).1]
    · rw [r.ds,(fa u h).2.2,e.2,p.ds,rt.chain_F u (p.get h).2]
  · intro U q v u h
    have e := (ga u (hx'.d_ok u h)).2
    apply p.same
    · rw [p.df,(ga u h).2.1,e.1,r.df,lt.chain_G u (r.get h).1]
    · rw [p.ds,(ga u h).2.2,e.2,r.ds,rt.chain_G u (r.get h).2]
  · intro U q v u h
    have e := (ga u (fa u h).1).2
    apply p.same
    · rw [e.1,(fa u h).2.1,lt.inv u (p.get h).1]
    · rw [e.2,(fa u h).2.2,rt.inv u (p.get h).2]
  · intro U q v u h
    have e := (fa u (ga u h).1).2
    have d := (ka u (hx'.d_ok u h)).2
    apply r.same
    · rw [r.add_fst _ _,r.add_fst _ _,e.1,(ga u h).2.1,r.df,(ka u h).2.1,d.1,r.df,
        lt.deform u (r.get h).1]
    · rw [r.add_snd _ _,r.add_snd _ _,e.2,(ga u h).2.2,r.ds,(ka u h).2.2,d.2,r.ds,
        rt.deform u (r.get h).2]

end ColumnSpace
