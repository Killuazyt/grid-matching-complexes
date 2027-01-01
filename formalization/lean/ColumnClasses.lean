import ColumnIteration

/-!
Homology in the size grading. A cycle is an integral vector
at full level with vanishing boundary. Quotient by homogeneous
boundaries, not by a count of formal terminal symbols.
-/
namespace ColumnSpace
open ColumnSum (Diagram Basis FreeOn)
open ColumnBlank (Free)
open ThreeColumnData (Evidence)
variable {I L M : Type} {X : Space I} {Y : Space L} {Z : Space M}
variable {q : Int} {n : Nat}

theorem transport_basis {P Q : Diagram} (b : Basis Q n) (u : P.V → Q.V)
    (onto : Function.Surjective u)
    (iff' : ∀ x y, P.rel x y ↔ Q.rel (u x) (u y))
    (add : ∀ x y, u (P.add x y) = Q.add (u x) (u y)) : Basis P n := by
  obtain ⟨f,h,e,w⟩ := b
  refine ⟨fun x => f (u x),?_,fun x y => (e _ _).trans (iff' x y).symm,?_⟩
  · intro z
    obtain ⟨v,r⟩ := h z
    obtain ⟨x,rfl⟩ := onto v
    exact ⟨x,r⟩
  · intro x y
    exact (congrArg f (add x y)).trans (w _ _)

def Cycles (X : Space I) (q : Int) :=
  {v : V I // X.ok 7 q v ∧ X.d q v = 0}

def Differs (x y : Cycles X q) :=
  ∃ w : V I, X.ok 7 (q+1) w ∧ X.d (q+1) w + y.val = x.val

def addCycle (hx : Good X) (x y : Cycles X q) : Cycles X q :=
  ⟨x.val+y.val,hx.ok_add x.property.1 y.property.1,by
    rw [hx.d_add q _ _,x.property.2,y.property.2]; rfl⟩

def diagram (X : Space I) (hx : Good X) (q : Int) : Diagram :=
  ⟨Cycles X q,addCycle hx,Differs⟩

def zeroCycle (X : Space I) (hx : Good X) (q : Int) : Cycles X q :=
  ⟨0,hx.ok_zero 7 q,add_zero (hx.d_add q)⟩

theorem full : 7 < 8 := by decide

namespace Laws
variable {F : V I → V L} {G : V L → V I} {K : V L → V L}

def reduce (l : Laws X Y F G K) (z : Cycles Y q) : Cycles X q :=
  ⟨G z.val,l.map_G full z.property.1,by
    rw [l.chain_G full z.property.1,z.property.2,add_zero l.add_G]⟩

theorem onto (l : Laws X Y F G K) : Function.Surjective (l.reduce (q:=q)) := by
  intro z
  refine ⟨⟨F z.val,l.map_F full z.property.1,?_⟩,?_⟩
  · rw [l.chain_F full z.property.1,z.property.2,add_zero l.add_F]
  · exact Subtype.ext (l.inv full z.property.1)

theorem fill (l : Laws X Y F G K) (z : Cycles Y q) :
    F (G z.val) + Y.d (q+1) (K z.val) = z.val := by
  have e := l.deform full z.property.1
  rw [z.property.2,add_zero l.add_K] at e
  funext i
  simpa only [at_add,at_zero,Int.add_zero] using congrFun e i

theorem modulus (l : Laws X Y F G K) (hy : Good Y) (v w : Cycles Y q) :
    Differs v w ↔ Differs (l.reduce v) (l.reduce w) := by
  constructor
  · rintro ⟨z,h,e⟩
    refine ⟨G z,l.map_G full h,?_⟩
    change X.d _ _ + G w.val = G v.val
    rw [l.chain_G full h,← l.add_G _ _,e]
  · rintro ⟨z,h,e⟩
    have a := l.map_K full v.property.1
    have b := l.map_K full w.property.1
    change X.d (q+1) z + G w.val = G v.val at e
    have p := congrArg F e
    rw [l.add_F _ _] at p
    refine ⟨F z + K v.val + -K w.val,
      hy.ok_add (hy.ok_add (l.map_F full h) a) (hy.ok_neg b),?_⟩
    rw [hy.d_add _ _ _,hy.d_add _ _ _,add_neg (hy.d_add _) _,l.chain_F full h]
    funext i
    have a' := congrFun (l.fill v) i
    have b' := congrFun (l.fill w) i
    have c' := congrFun p i
    simp only [at_add,at_neg] at a' b' c' ⊢
    omega

end Laws

theorem Retr.basis (r : Retr X Y) {hx : Good X} (hy : Good Y)
    (b : Basis (diagram X hx q) n) : Basis (diagram Y hy q) n := by
  obtain ⟨f,g,k,l⟩ := r
  exact transport_basis b l.reduce l.onto (l.modulus hy)
    (fun x y => Subtype.ext (l.add_G _ _))

namespace Parts

def cut (p : Parts X Y Z) (v : Cycles X q) : Cycles Y q × Cycles Z q :=
  (⟨p.fst v.val,(p.get v.property.1).1,by rw [← p.df,v.property.2,add_zero p.add_fst]⟩,
   ⟨p.snd v.val,(p.get v.property.1).2,by rw [← p.ds,v.property.2,add_zero p.add_snd]⟩)

theorem cut_onto (p : Parts X Y Z) : Function.Surjective (p.cut (q:=q)) := by
  rintro ⟨v,w⟩
  obtain ⟨t,f,g⟩ := p.make v.property.1 w.property.1
  refine ⟨⟨_,t,?_⟩,Prod.ext (Subtype.ext f) (Subtype.ext g)⟩
  apply p.same
  · rw [p.df,f,v.property.2,add_zero p.add_fst]
  · rw [p.ds,g,w.property.2,add_zero p.add_snd]

theorem cut_rel (p : Parts X Y Z) (x y : Cycles X q) :
    Differs x y ↔ Differs (p.cut x).1 (p.cut y).1 ∧ Differs (p.cut x).2 (p.cut y).2 := by
  constructor
  · rintro ⟨w,h,e⟩
    have a := congrArg p.fst e
    have b := congrArg p.snd e
    rw [p.add_fst _ _,p.df] at a
    rw [p.add_snd _ _,p.ds] at b
    exact ⟨⟨p.fst w,(p.get h).1,a⟩,⟨p.snd w,(p.get h).2,b⟩⟩
  · rintro ⟨⟨u,hu,e⟩,⟨v,hv,r⟩⟩
    obtain ⟨t,f,g⟩ := p.make hu hv
    refine ⟨_,t,p.same ?_ ?_⟩
    · rw [p.add_fst _ _,p.df,f]
      exact e
    · rw [p.add_snd _ _,p.ds,g]
      exact r

theorem pair_basis (p : Parts X Y Z) {hy : Good Y} {hz : Good Z} (hx : Good X)
    {m : Nat} (l : Basis (diagram Y hy q) n) (r : Basis (diagram Z hz q) m) :
    Basis (diagram X hx q) (n+m) :=
  transport_basis (ColumnSum.direct_basis l r) p.cut p.cut_onto p.cut_rel
    (fun _ _ => Prod.ext (Subtype.ext (p.add_fst _ _)) (Subtype.ext (p.add_snd _ _)))

end Parts

end ColumnSpace
