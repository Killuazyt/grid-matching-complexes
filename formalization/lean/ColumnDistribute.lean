import ColumnPairs

/-!
Distribute a column over any binary decomposition, without
switching orientations or changing the order of the two factors.
-/
namespace ColumnSpace
open ColumnMaps (Additive)
open ColumnTransport (Mask)
open Raw (along along_at band band_ext horizontal Band)
variable {I L M : Type}
variable {X : Space I} {Y : Space L} {Z : Space M}

theorem along_d {f : V I → V L} (hf : Additive f)
    (cf : ∀ q v, f (X.d q v) = Y.d q (f v)) (q : Int) (z : V (J I)) :
    along f ((T X).d q z) = (T Y).d q (along f z) := by
  have e (r : Int) (u : Band I) (h : Mask) :
      f (horizontal X r u h) = horizontal Y r (fun k => f (u k)) h := by
    rw [horizontal,horizontal,hf,Raw.mix_map hf,cf]
  apply band_ext
  intro v
  by_cases t : v = .base
  · subst v
    simp only [Raw.band_base,along_at,hf _ _,e]
  · simp only [Raw.band_side _ _ _ t,along_at,add_neg hf,e]

def Parts.across (p : Parts X Y Z) : Parts (T X) (T Y) (T Z) where
  fst := along p.fst
  snd := along p.snd
  put y z := fun (h,v,i) => p.put (slice y h v) (slice z h v) i
  add_fst := Raw.along_add p.add_fst
  add_snd := Raw.along_add p.add_snd
  add_put := by
    intro u w v t
    funext ⟨h,b,i⟩
    exact congrFun (p.add_put (slice u h b) (slice w h b) (slice v h b) (slice t h b)) i
  unique := by
    intro z
    funext ⟨h,v,i⟩
    exact congrFun (p.unique (slice z h v)) i
  get := by
    intro U q v h
    exact ⟨Raw.along_ok p.add_fst (fun _ e => (p.get e).1) h,
      Raw.along_ok p.add_snd (fun _ e => (p.get e).2) h⟩
  make := by
    intro U q y z a b
    have e (h : Mask) (v : ConeCodes.Lane) := p.make (a h v).1 (b h v).1
    refine ⟨?_,?_,?_⟩
    · intro h v
      refine ⟨(e h v).1,?_⟩
      intro bad
      change p.put (slice y h v) (slice z h v) = 0
      rw [(a h v).2 bad,(b h v).2 bad]
      simpa only [add_zero p.add_fst,add_zero p.add_snd] using p.unique 0
    · funext ⟨h,v,i⟩
      exact congrFun (e h v).2.1 i
    · funext ⟨h,v,i⟩
      exact congrFun (e h v).2.2 i
  df := along_d p.add_fst p.df
  ds := along_d p.add_snd p.ds

end ColumnSpace
