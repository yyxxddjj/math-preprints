import TriangleGrid
import Mathlib.Data.Finset.Sort
/-!
# 任意间距半网格上的分数覆盖下界
给两个严格递增实数序列，取前 n 个坐标中下标和小于 n 的点。
halfGridLower 适用于任意有限非负实权重直线族。halfGridTight 给出等距时取等的构造。
n=3j+c+1，c≤2，j+c>0。mass 是权重的整数倍，附加修正记录在 disc 中。
这里只用斜线在两个下标上的同向或反向单调性。
-/

open Finset
set_option autoImplicit false
set_option maxHeartbeats 1500000

namespace TriangleGrid

/- 用二倍整数权重，省去分母。 -/
def ray (j c a : ℕ) : ℤ :=
  ∑ i ∈ range (j+c), if a=j+i+1 then wt j c i else 0
def mass (j c : ℕ) (p : Pt) : ℤ := ray j c p.1+ray j c p.2.1+ray j c p.2.2
def loRad (j c : ℕ) : ℤ := 3*(j:ℤ)+c
def topRad (j c : ℕ) : ℤ := 3*(j:ℤ)+2*c
def cutEnd (j c : ℕ) : ℤ := c*(2*(j:ℤ)+c+1)

lemma rayPos {j c : ℕ} (hc : c≤2) (x : ℕ) : 0 ≤ ray j c x := by
  unfold ray; apply sum_nonneg; intro i _
  split
  · exact posWt hc i
  · exact le_rfl

lemma massPos {j c : ℕ} (hc : c≤2) (p : Pt) : 0 ≤ mass j c p :=
  add_nonneg (add_nonneg (rayPos hc _) (rayPos hc _)) (rayPos hc _)

lemma rayVanish {j c a : ℕ} (h : a≤j ∨ 2*j+c<a) : ray j c a=0 := by
  apply sum_eq_zero
  intro i hi; rw [mem_range] at hi
  rw [ite_eq_right (by omega)]

lemma rayShape {j c a : ℕ} (hc : c≤2) (hh : 0<j+c) (ha : a≤2*j+c) :
    ray j c a = 2*max 0 (3*(a:ℤ)-loRad j c) -
      if a=2*j+c then cutEnd j c else 0 := by
  unfold loRad
  by_cases h : a≤j
  · rw [rayVanish (Or.inl h),ite_eq_right (by omega)]; omega
  have hv : ray j c a = wt j c (a-j-1) := by
    unfold ray
    rw [sum_eq_single_of_mem (a-j-1) (mem_range.mpr (by omega))]
    · rw [ite_eq_left (by omega)]
    · intro i hi he; rw [ite_eq_right (by omega)]
  rw [hv]
  unfold wt cutEnd
  rw [max_eq_right (by omega)]
  have e : ((a-j-1:ℕ):ℤ)=(a:ℤ)-j-1 := by omega
  rw [e]
  split_ifs with h1 h2
  · rw [h2]; push_cast; ring
  · omega
  · omega
  · ring

lemma redMass {j c : ℕ} (p : Pt) (hp : p ∈ grid (3*j+c+1))
    (h : ¬(p.1≤2*j+c ∧ p.2.1≤2*j+c ∧ p.2.2≤2*j+c)) :
    mass j c p=0 := by
  rw [inGrid] at hp
  unfold mass
  by_cases a : 2*j+c<p.1
  · rw [rayVanish (Or.inr a), rayVanish (j:=j) (a:=p.2.1) (Or.inl (by omega)),
        rayVanish (j:=j) (a:=p.2.2) (Or.inl (by omega))]; rfl
  by_cases b : 2*j+c<p.2.1
  · rw [rayVanish (Or.inr b), rayVanish (j:=j) (a:=p.1) (Or.inl (by omega)),
        rayVanish (j:=j) (a:=p.2.2) (Or.inl (by omega))]; rfl
  have d : 2*j+c<p.2.2 := by omega
  rw [rayVanish (Or.inr d),rayVanish (j:=j) (a:=p.1) (Or.inl (by omega)),
    rayVanish (j:=j) (a:=p.2.1) (Or.inl (by omega))]; rfl

lemma posPartThree {x y z m : ℤ} (h : x+y+z=0)
    (hx : -m≤x ∧ x≤m) (hy : -m≤y ∧ y≤m) (hz : -m≤z ∧ z≤m) :
    max 0 x+max 0 y+max 0 z≤m := by omega

def inner (j c : ℕ) (p : Pt) : Prop :=
  p ∈ grid (3*j+c+1) ∧ p.1≤2*j+c ∧ p.2.1≤2*j+c ∧ p.2.2≤2*j+c
def disc (j c a : ℕ) : ℤ := if a=2*j+c then cutEnd j c else 0

lemma massLe {j c : ℕ} (hc : c≤2) (hh : 0<j+c) (p : Pt)
    (hp : inner j c p) (m : ℤ)
    (hx : -m≤3*(p.1:ℤ)-loRad j c ∧ 3*(p.1:ℤ)-loRad j c≤m)
    (hy : -m≤3*(p.2.1:ℤ)-loRad j c ∧ 3*(p.2.1:ℤ)-loRad j c≤m)
    (hz : -m≤3*(p.2.2:ℤ)-loRad j c ∧ 3*(p.2.2:ℤ)-loRad j c≤m) :
    mass j c p+disc j c p.1+disc j c p.2.1+disc j c p.2.2≤2*m := by
  obtain ⟨hg,a,b,d⟩ := hp
  rw [inGrid] at hg
  unfold mass disc
  rw [rayShape hc hh a,rayShape hc hh b,rayShape hc hh d]
  have h := posPartThree (by unfold loRad;omega) hx hy hz
  omega

lemma basicMass {j c : ℕ} (hc : c≤2) (hh : 0<j+c) {p : Pt} (hp : inner j c p) :
    mass j c p≤2*topRad j c := by
  have h := massLe hc hh p hp (topRad j c)
    (by unfold inner at hp; unfold topRad loRad;omega)
    (by unfold inner at hp; unfold topRad loRad;omega)
    (by unfold inner at hp; unfold topRad loRad;omega)
  have t : ∀ a,0≤disc j c a := by intro i;unfold disc cutEnd; split <;> positivity
  linarith only [h,t p.1,t p.2.1,t p.2.2]

lemma oneRow (n x : ℕ) (f : Pt → ℤ) :
    (∑ p ∈ grid n, if p.1=x then f p else 0) =
      ∑ i ∈ range (n-x), f (x,i,n-x-1-i) := by
  rw [← sum_filter]
  apply sum_bij' (fun p _ => p.2.1) (fun i _ => (x,i,n-x-1-i))
  · intro p hp; rw [mem_filter,inGrid] at hp; rw [mem_range]; omega
  · intro i hi; rw [mem_range] at hi
    exact mem_filter.mpr ⟨inGrid.mpr (show x+i+(n-x-1-i)+1=n by omega),rfl⟩
  · intro p hp; rw [mem_filter,inGrid] at hp
    exact Prod.ext (by omega) (Prod.ext rfl (by dsimp;omega))
  · intros; rfl
  · intro p hp; rw [mem_filter,inGrid] at hp
    congr 1
    exact Prod.ext (by omega) (Prod.ext rfl (by dsimp;omega))

lemma sumRayX (j c : ℕ) :
    ∑ p ∈ grid (3*j+c+1), ray j c p.1 = fstMom j c := by
  unfold ray fstMom
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [mem_range] at hi
  rw [oneRow (3*j+c+1) (j+i+1) (fun _ => wt j c i),sum_const,card_range,nsmul_eq_mul]
  have h : ((3*j+c+1-(j+i+1):ℕ):ℤ)=2*(j:ℤ)+c-i := by omega
  rw [h,mul_comm]

lemma sumMass (j c : ℕ) :
    ∑ p ∈ grid (3*j+c+1), mass j c p = 3*fstMom j c := by
  have ey := turn (n:=3*j+c+1) (fun p => ray j c p.1)
  have ez := turn (n:=3*j+c+1) (fun p => ray j c p.2.1)
  simp only [rot] at ey ez
  simp only [mass,sum_add_distrib,ez,ey,sumRayX]
  ring

lemma twoRays (j c x : ℕ) :
    (∑ i ∈ range (3*j+c+1-x), ray j c i) =
      ∑ a ∈ range (j+c), if a<2*j+c-x then wt j c a else 0 := by
  unfold ray
  rw [sum_comm]
  apply sum_congr rfl
  intro a _
  rw [sum_ite_eq' _ _ (fun _ => wt j c a)]
  simp only [mem_range]
  split_ifs <;> first | rfl | omega

lemma rowMass {j c : ℕ} (hc : c≤2) (hh : 0<j+c) (x : ℕ) :
    ∑ p ∈ grid (3*j+c+1), (if p.1=x then mass j c p else 0) ≤ 2*den j c := by
  rw [oneRow]
  simp only [mass,sum_add_distrib, sum_const, card_range,nsmul_eq_mul]
  rw [sum_range_reflect (fun i => ray j c i),twoRays]
  apply le_trans _ (sumCoin hc hh x)
  unfold ray
  rw [mul_sum,←sum_add_distrib,←sum_add_distrib]
  apply sum_le_sum
  intro i hi
  rw [mem_range] at hi
  unfold coin
  by_cases e : x=j+i+1
  · have h : ((3*j+c+1-x:ℕ):ℤ)=2*(j:ℤ)+c-i := by omega
    rw [h,ite_eq_left e,ite_eq_left e]
    split <;> linarith only
  · rw [ite_eq_right e,ite_eq_right e]
    split <;> linarith only

lemma massTurn (j c : ℕ) (p : Pt) : mass j c (rot p)=mass j c p := by
  simp only [mass,rot]; ring

lemma colMass {j c : ℕ} (hc : c≤2) (hh : 0<j+c) (y : ℕ) :
    ∑ p ∈ grid (3*j+c+1), (if p.2.1=y then mass j c p else 0) ≤ 2*den j c := by
  have e := turn (n:=3*j+c+1) (fun p => if p.1=y then mass j c p else 0)
  simp only [massTurn] at e
  exact e.le.trans (rowMass hc hh y)

lemma listPts {S : Finset Pt} (hi : Set.InjOn (fun p : Pt => p.1) ↑S)
    (G : Pt → ℤ) :
    ∃ f : ℕ → Pt, (∀ i<S.card, f i ∈ S) ∧
      (∀ i l, i<l → l<S.card → (f i).1<(f l).1) ∧
      (∑ p ∈ S, G p) = ∑ i ∈ range S.card, G (f i) := by
  classical
  let T := S.image (fun p : Pt => p.1)
  have card : T.card=S.card := card_image_of_injOn hi
  let a := T.orderEmbOfFin card
  have hx (i : Fin S.card) : ∃ p ∈ S, p.1=a i := by
    exact mem_image.mp (T.orderEmbOfFin_mem card i)
  choose b hb he using hx
  let f (i : ℕ) := if u : i<S.card then b ⟨i,u⟩ else ((0,0,0):Pt)
  have h (i : ℕ) (u : i<S.card) : f i ∈ S := by
    unfold f; rw [dite_eq_left u]; exact hb _
  have o (i l : ℕ) (il : i<l) (lu : l<S.card) : (f i).1<(f l).1 := by
    have iu := il.trans lu
    unfold f; rw [dite_eq_left iu,dite_eq_left lu,he,he]
    exact a.strictMono il
  refine ⟨f,h,o,?_⟩
  have hf : Set.InjOn f ↑(range S.card) := by
    intro i hv l hw e
    have iv := mem_range.mp hv
    have lw := mem_range.mp hw
    rcases lt_trichotomy i l with u|u|u
    · have z := o i l u lw; rw [e] at z; exact absurd z (lt_irrefl _)
    · exact u
    · have z := o l i u iv; rw [e] at z; exact absurd z (lt_irrefl _)
  have eq : (range S.card).image f = S := by
    apply eq_of_subset_of_card_le
    · exact image_subset_iff.mpr (fun i hv => h i (mem_range.mp hv))
    · rw [card_image_of_injOn hf,card_range]
  exact (congrArg (fun s => ∑ p ∈ s, G p) eq.symm).trans (sum_image hf)

lemma steps {x : ℕ → ℕ} {h : ℕ}
    (inc : ∀ i l, i<l → l<h+1 → x i<x l) {i u : ℕ} (hu : i+u≤h) :
    x i+u ≤ x (i+u) := by
  induction u with
  | zero => simp
  | succ u ih =>
    have h0 := ih (by omega)
    have h1 := inc (i+u) (i+(u+1)) (by omega) (by omega)
    omega

lemma spanOrd {x : ℕ → ℕ} {h i : ℕ}
    (inc : ∀ i l, i<l → l<h+1 → x i<x l) (hi : i≤h) :
    i≤x i ∧ x i+(h-i)≤x h := by
  have a := steps inc (i:=0) (u:=i) (by omega)
  have b := steps inc (i:=i) (u:=h-i) (by omega)
  rw [Nat.zero_add] at a
  rw [Nat.add_sub_of_le hi] at b
  omega

lemma spanRev {x : ℕ → ℕ} {h i : ℕ}
    (dec : ∀ i l, i<l → l<h+1 → x l<x i) (hi : i≤h) :
    h-i≤x i ∧ x i+i≤x 0 := by
  have inc : ∀ a b, a<b → b<h+1 → x (h-a)<x (h-b) :=
    fun a b h1 h2 => dec (h-b) (h-a) (by omega) (by omega)
  have hv := spanOrd (x:=fun i => x (h-i)) inc (i:=h-i) (by omega)
  change h-i ≤ x (h-(h-i)) ∧ x (h-(h-i))+(h-(h-i))≤x (h-h) at hv
  rw [Nat.sub_sub_self hi,Nat.sub_self] at hv
  omega

lemma smallCount {j c : ℕ} (hc : c≤2) (hh : 0<j+c) {S : Finset Pt}
    (good : ∀ p ∈ S, inner j c p) (hs : S.card≤j+1) :
    ∑ p ∈ S, mass j c p ≤ 2*den j c := by
  have h := sum_le_card_nsmul S (mass j c) (2*topRad j c)
    (fun p hp => basicMass hc hh (good p hp))
  rw [nsmul_eq_mul] at h
  have u := mul_le_mul_of_nonneg_right (show (S.card:ℤ)≤(j:ℤ)+1 by omega)
    (show 0≤2*topRad j c by unfold topRad; positivity)
  unfold den topRad at *
  linarith only [h,u]

lemma discNonneg (j c a : ℕ) : 0 ≤ disc j c a := by
  unfold disc cutEnd; split <;> positivity

/- 同向情形只需单独处理 c=2 的最长序列。 -/
lemma upPoints {j c H : ℕ} (hc : c≤2) (hh : 0<j+c)
    (f : ℕ → Pt) (hH : j<H) (good : ∀ i<H+1, inner j c (f i))
    (x : ∀ i l, i<l → l<H+1 → (f i).1<(f l).1)
    (y : ∀ i l, i<l → l<H+1 → (f i).2.1<(f l).2.1) :
    ∑ i ∈ range (H+1), mass j c (f i) ≤ 2*den j c := by
  have bounds (i : ℕ) (hi : i≤H) :
      i≤(f i).1 ∧ (f i).1+(H-i)≤(f H).1 ∧
      i≤(f i).2.1 ∧ (f i).2.1+(H-i)≤(f H).2.1 := by
    have a := spanOrd (x:=fun i => (f i).1) x hi
    have b := spanOrd (x:=fun i => (f i).2.1) y hi
    exact ⟨a.1,a.2,b⟩
  have a := bounds 0 (by omega)
  have e := bounds H le_rfl
  have g0 := good 0 (by omega)
  have gH := good H (by omega)
  have u0 := g0; have uH := gH
  simp only [inner,inGrid] at u0 uH
  have h2 : c=2 := by omega
  have h0 : H=j+1 := by omega
  have ze : (f 0).2.2=2*j+c := by omega
  have init : mass j c (f 0) ≤ 2*((j:ℤ)+1) := by
    have u := massLe hc hh (f 0) g0 (topRad j c)
      (by unfold topRad loRad;omega)
      (by unfold topRad loRad;omega)
      (by unfold topRad loRad;omega)
    have v := discNonneg j c (f 0).1
    have w := discNonneg j c (f 0).2.1
    have dx : disc j c (f 0).2.2 = 2*(2*(j:ℤ)+3) := by
      unfold disc cutEnd
      rw [ite_eq_left ze,h2]; push_cast;ring
    rw [dx] at u
    unfold topRad at u; omega
  have rest (i : ℕ) (hi : i ∈ range H) :
      mass j c (f (i+1))≤2*loRad j c := by
    rw [mem_range] at hi
    have h := good (i+1) (by omega)
    have g := h; simp only [inner,inGrid] at g
    have b := bounds (i+1) (by omega)
    have u0x := x 0 (i+1) (by omega) (by omega)
    have u0y := y 0 (i+1) (by omega) (by omega)
    have u := massLe hc hh (f (i+1)) h (loRad j c)
      (by unfold loRad;omega) (by unfold loRad;omega) (by unfold loRad;omega)
    linarith only [u,discNonneg j c (f (i+1)).1,discNonneg j c (f (i+1)).2.1,
      discNonneg j c (f (i+1)).2.2]
  have t := sum_le_card_nsmul (range H) _ _ rest
  rw [card_range,nsmul_eq_mul,h0,Int.natCast_add,Int.natCast_one] at t
  rw [sum_range_succ']
  rw [h0]
  unfold den loRad at *
  subst c
  norm_num at t ⊢
  linarith only [t,init]

def psi (H : ℕ) (T : ℤ) : ℤ := ∑ i ∈ range (H+1), 2*max 0 (T-3*(i:ℤ))

lemma psiEval {H r : ℕ} {T : ℤ} (hu : r≤H+1)
    (hl : 3*(r:ℤ)-3≤T) (ht : T≤3*(r:ℤ)) :
    psi H T=2*(r:ℤ)*T-3*r*(r-1:ℤ) := by
  unfold psi
  rw [←sum_range_add_sum_Ico _ hu]
  have z : ∑ i ∈ Ico r (H+1), 2*max 0 (T-3*(i:ℤ))=0 := by
    apply sum_eq_zero; intro i hi; rw [mem_Ico] at hi; omega
  have t : (∑ i ∈ range r,2*max 0 (T-3*(i:ℤ))) =
      ∑ i ∈ range r, 2*(T-3*(i:ℤ)) := by
    apply sum_congr rfl; intro i hi;rw [mem_range] at hi;omega
  rw [z,add_zero,t]
  have m := ramp r
  simp only [sum_sub_distrib,←mul_sum,sum_const,card_range,nsmul_eq_mul] at m ⊢
  linarith only [m]

def baseRad (j c H a b : ℕ) : ℤ :=
  2*loRad j c -3*(H:ℤ)+max 0 (2*(c:ℤ)-3*(2-(a:ℤ)-b))

def pointRad (H i : ℕ) (A B P : ℤ) : ℤ :=
  P + max 0 (A-P-3*(i:ℤ)) + max 0 (B-P-3*((H-i:ℕ):ℤ))

lemma sumBound (H : ℕ) (A B P : ℤ) :
    ∑ i ∈ range (H+1), 2*pointRad H i A B P =
      2*((H:ℤ)+1)*P + psi H (A-P)+psi H (B-P) := by
  unfold pointRad psi
  simp only [mul_add,sum_add_distrib,sum_const,card_range,nsmul_eq_mul,Int.natCast_add,Int.natCast_one]
  have h := sum_range_reflect (fun i => 2*max 0 (B-P-3*(i:ℤ))) (H+1)
  rw [show H+1-1=H by omega] at h
  rw [h];ring

/- 逐项核对端点修正的十二种参数组合。 -/
lemma endpointTable {j H a b c : ℕ} (hc : c≤2) (ha : a≤1) (hb : b≤1)
    (h : j<H) (u : H≤2*j+c) :
    let P := baseRad j c H a b
    let A := loRad j c + c*(b:ℤ)
    let B := loRad j c + c*(a:ℤ)
    2*((H:ℤ)+1)*P+psi H (A-P)+psi H (B-P) ≤
      2*den j c + ((a:ℤ)+b)*cutEnd j c := by
  dsimp only
  unfold baseRad loRad den cutEnd
  interval_cases c <;> interval_cases a <;> interval_cases b
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    rw [psiEval (r:=H-j-1) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j-1) (by omega) (by omega) (by omega)]
    rw [psiEval (r:=H-j) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega
  · norm_num [max_def]
    rw [psiEval (r:=H-j-1) (by omega) (by omega) (by omega)]
    push_cast [Nat.cast_sub (show j≤H by omega),Nat.cast_sub (show 1≤H-j by omega)]
    ring_nf; omega

lemma diagForm {j c H i a b : ℕ} (hc : c≤2) (ha : a≤1) (hb : b≤1)
    (hi : i≤H) (p : Pt) (s : p.1+p.2.1+p.2.2=3*j+c)
    (hx : i≤p.1 ∧ p.1+(H-i)+1≤2*j+c+a)
    (hy : H-i≤p.2.1 ∧ p.2.1+i+1≤2*j+c+b) :
    let A := loRad j c+c*(b:ℤ)
    let B := loRad j c+c*(a:ℤ)
    let t := pointRad H i A B (baseRad j c H a b)
    (-t≤3*(p.1:ℤ)-loRad j c ∧ 3*(p.1:ℤ)-loRad j c≤t) ∧
    (-t≤3*(p.2.1:ℤ)-loRad j c ∧ 3*(p.2.1:ℤ)-loRad j c≤t) ∧
    (-t≤3*(p.2.2:ℤ)-loRad j c ∧ 3*(p.2.2:ℤ)-loRad j c≤t) := by
  let A := loRad j c+c*(b:ℤ)
  let B := loRad j c+c*(a:ℤ)
  let P := baseRad j c H a b
  let t := pointRad H i A B P
  have ht1 : A-3*i≤t := by unfold t pointRad; omega
  have ht2 : B-3*((H-i:ℕ):ℤ)≤t := by unfold t pointRad; omega
  have ht3 : P≤t := by unfold t pointRad; omega
  have hx' : -t≤3*(p.1:ℤ)-loRad j c ∧ 3*(p.1:ℤ)-loRad j c≤t := by
    unfold A at ht1; unfold B at ht2
    unfold loRad at ht1 ht2 ⊢
    have e : 0≤(c:ℤ)*b := by positivity
    constructor
    · omega
    · rcases (show a=0 ∨ a=1 by omega) with aa|aa <;> rw [aa] at hx ht2 <;>
        norm_num at ht2 <;> omega
  have hy' : -t≤3*(p.2.1:ℤ)-loRad j c ∧ 3*(p.2.1:ℤ)-loRad j c≤t := by
    unfold A at ht1; unfold B at ht2
    unfold loRad at ht1 ht2 ⊢
    have e : 0≤(c:ℤ)*a := by positivity
    constructor
    · omega
    · rcases (show b=0 ∨ b=1 by omega) with bb|bb <;> rw [bb] at hy ht1 <;>
        norm_num at ht1 <;> omega
  refine ⟨hx',hy',?_⟩
  unfold P baseRad loRad at ht3
  change -t≤3*(p.2.2:ℤ)-loRad j c ∧ 3*(p.2.2:ℤ)-loRad j c≤t
  unfold loRad
  omega

/- 反向情形按点在序列中的位置控制坐标范围。 -/
lemma downPoints {j c H : ℕ} (hc : c≤2) (hh : 0<j+c)
    (f : ℕ → Pt) (hH : j<H) (good : ∀ i<H+1, inner j c (f i))
    (x : ∀ i l, i<l → l<H+1 → (f i).1<(f l).1)
    (y : ∀ i l, i<l → l<H+1 → (f l).2.1<(f i).2.1) :
    ∑ i ∈ range (H+1), mass j c (f i) ≤ 2*den j c := by
  let a : ℕ := if (f H).1=2*j+c then 1 else 0
  let b : ℕ := if (f 0).2.1=2*j+c then 1 else 0
  have ha : a≤1 := by unfold a;split <;> decide
  have hb : b≤1 := by unfold b;split <;> decide
  have h0 := (good 0 (by omega)).2.2.1
  have h1 := (good H (by omega)).2.1
  have aa : (f H).1+1≤2*j+c+a := by unfold a; split <;> omega
  have bb : (f 0).2.1+1≤2*j+c+b := by unfold b; split <;> omega
  have he : H≤2*j+c := le_trans (spanOrd (x:=fun i => (f i).1) x le_rfl).1 h1
  let A := loRad j c + c*(b:ℤ)
  let B := loRad j c + c*(a:ℤ)
  let P := baseRad j c H a b
  have each (i : ℕ) (hi : i ∈ range (H+1)) :
      mass j c (f i)+(if i=H then (a:ℤ)*cutEnd j c else 0)+
        (if i=0 then (b:ℤ)*cutEnd j c else 0) ≤ 2*pointRad H i A B P := by
    rw [mem_range] at hi
    have x' := spanOrd (x:=fun u => (f u).1) x (i:=i) (h:=H) (by omega)
    have y' := spanRev (x:=fun u => (f u).2.1) y (i:=i) (h:=H) (by omega)
    have gi := good i hi
    have hg := gi.1
    rw [inGrid] at hg
    have u := diagForm (j:=j) (H:=H) (i:=i) hc ha hb (show i≤H by omega) (f i) (by omega)
      ⟨x'.1,by have := x'.2; omega⟩ ⟨y'.1,by have := y'.2; omega⟩
    have m := massLe hc hh (f i) gi (pointRad H i A B P) u.1 u.2.1 u.2.2
    have nu := discNonneg j c (f i).2.2
    have m1 : (if i=H then (a:ℤ)*cutEnd j c else 0) ≤ disc j c (f i).1 := by
      by_cases eq : i=H
      · subst i; by_cases e : (f H).1=2*j+c <;> simp [a,disc,e]
      · rw [ite_eq_right eq]; exact discNonneg .. 
    have m2 : (if i=0 then (b:ℤ)*cutEnd j c else 0) ≤ disc j c (f i).2.1 := by
      by_cases eq : i=0
      · subst i; by_cases e : (f 0).2.1=2*j+c <;> simp [b,disc,e]
      · rw [ite_eq_right eq]; exact discNonneg ..
    linarith only [m,m1,m2,nu]
  have sum := sum_le_sum each
  rw [sum_add_distrib,sum_add_distrib,sum_ite_eq',sum_ite_eq',
      ite_eq_left (mem_range.mpr (show H<H+1 by omega)),ite_eq_left (mem_range.mpr (show 0<H+1 by omega)),
      sumBound] at sum
  have pr : 2*((H:ℤ)+1)*P+psi H (A-P)+psi H (B-P) ≤
      2*den j c+((a:ℤ)+b)*cutEnd j c := endpointTable hc ha hb hH he
  linarith only [pr,sum]

def hitGrid (L : AffLine) (X Y : ℕ → ℝ) (p : Pt) : Prop :=
  L.a * X p.1 + L.b * Y p.2.1 = L.c

lemma orderHit {L : AffLine} {X Y : ℕ → ℝ} (hx : StrictMono X) (hy : StrictMono Y)
    {S : Finset Pt} (onS : ∀ p ∈ S, hitGrid L X Y p) (ha : L.a≠0) (hb : L.b≠0) :
    (∀ p ∈ S, ∀ q ∈ S, p.1<q.1 → p.2.1<q.2.1) ∨
    (∀ p ∈ S, ∀ q ∈ S, p.1<q.1 → q.2.1<p.2.1) := by
  have axis (p q : Pt) (u : p ∈ S) (v : q ∈ S) :
      L.a*(X q.1-X p.1)=L.b*(Y p.2.1-Y q.2.1) := by
    have a := onS p u; have b := onS q v
    unfold hitGrid at a b
    linarith only [a,b]
  rcases lt_or_gt_of_ne ha with a|a <;> rcases lt_or_gt_of_ne hb with b|b
  · right
    intro p u q v h
    apply hy.lt_iff_lt.mp
    by_contra! bad
    have g := mul_nonneg_of_nonpos_of_nonpos b.le (sub_nonpos.mpr bad)
    have neg := mul_neg_of_neg_of_pos a (sub_pos.mpr (hx h))
    linarith only [neg,g,axis p q u v]
  · left
    intro p u q v h
    apply hy.lt_iff_lt.mp
    by_contra! bad
    have g := mul_nonneg b.le (sub_nonneg.mpr bad)
    have neg := mul_neg_of_neg_of_pos a (sub_pos.mpr (hx h))
    linarith only [neg,g,axis p q u v]
  · left
    intro p u q v h
    apply hy.lt_iff_lt.mp
    by_contra! bad
    have g := mul_nonpos_of_nonpos_of_nonneg b.le (sub_nonneg.mpr bad)
    have pos := mul_pos a (sub_pos.mpr (hx h))
    linarith only [pos,g,axis p q u v]
  · right
    intro p u q v h
    apply hy.lt_iff_lt.mp
    by_contra! bad
    have g := mul_nonpos_of_nonneg_of_nonpos b.le (sub_nonpos.mpr bad)
    have pos := mul_pos a (sub_pos.mpr (hx h))
    linarith only [pos,g,axis p q u v]

/- 任意实直线上的整数质量上界。 -/
lemma lineMass {j c : ℕ} (hc : c≤2) (hh : 0<j+c)
    {X Y : ℕ → ℝ} (hx : StrictMono X) (hy : StrictMono Y) (L : AffLine) :
    ∑ p ∈ grid (3*j+c+1), mass j c p * bit (hitGrid L X Y p) ≤ 2*den j c := by
  classical
  let S := (grid (3*j+c+1)).filter fun p => hitGrid L X Y p ∧
      p.1≤2*j+c ∧ p.2.1≤2*j+c ∧ p.2.2≤2*j+c
  have eq : (∑ p ∈ grid (3*j+c+1), mass j c p * bit (hitGrid L X Y p)) =
       ∑ p ∈ S, mass j c p := by
    unfold S
    rw [sum_filter]
    apply sum_congr rfl
    intro p hp
    by_cases e : hitGrid L X Y p
    · rw [bit_t e,mul_one]
      split
      · rfl
      · rename_i h; exact redMass p hp (fun v => h ⟨e,v⟩)
    · rw [bit_f e,mul_zero,ite_eq_right (fun t => e t.1)]
  rw [eq]
  have g : ∀ p ∈ S, inner j c p := by
    intro p hp
    obtain ⟨u,_,v⟩ := mem_filter.mp hp
    exact ⟨u,v⟩
  have lines : ∀ p ∈ S, hitGrid L X Y p := fun _ h => (mem_filter.mp h).2.1
  by_cases sm : S.card≤j+1
  · exact smallCount hc hh g sm
  obtain ⟨p,hp⟩ := card_pos.mp (show 0<S.card by omega)
  have ax := lines p hp; unfold hitGrid at ax
  by_cases ha : L.a=0
  · have hb := L.valid.resolve_left (not_not.mpr ha)
    have sub : S ⊆ (grid (3*j+c+1)).filter (fun q => q.2.1=p.2.1) := by
      intro q hq
      have e := lines q hq; unfold hitGrid at e
      rw [ha,zero_mul,zero_add] at e ax
      exact mem_filter.mpr ⟨(g q hq).1,hy.injective (mul_left_cancel₀ hb (e.trans ax.symm))⟩
    apply (sum_le_sum_of_subset_of_nonneg sub (fun i _ _ => massPos hc i)).trans
    rw [sum_filter]; exact colMass hc hh _
  by_cases hb : L.b=0
  · have sub : S ⊆ (grid (3*j+c+1)).filter (fun q => q.1=p.1) := by
      intro q hq
      have e := lines q hq; unfold hitGrid at e
      rw [hb,zero_mul,add_zero] at e ax
      exact mem_filter.mpr ⟨(g q hq).1,hx.injective (mul_left_cancel₀ ha (e.trans ax.symm))⟩
    apply (sum_le_sum_of_subset_of_nonneg sub (fun i _ _ => massPos hc i)).trans
    rw [sum_filter]; exact rowMass hc hh _
  have inj : Set.InjOn (fun p : Pt => p.1) ↑S := by
    intro q hq r hr e
    change q.1=r.1 at e
    have b := lines q hq; have b' := lines r hr
    unfold hitGrid at b b'
    rw [e] at b
    have ey := hy.injective (mul_left_cancel₀ hb (add_left_cancel (b.trans b'.symm)))
    have gs := inGrid.mp (g q hq).1
    have gt := inGrid.mp (g r hr).1
    exact Prod.ext e (Prod.ext ey (by omega))
  obtain ⟨f,hf,o,es⟩ := listPts inj (mass j c)
  obtain ⟨H,hH⟩ := Nat.exists_eq_succ_of_ne_zero (show S.card≠0 by omega)
  rw [hH] at hf o es
  rw [es]
  have good : ∀ i<H+1, inner j c (f i) := fun i hi => g (f i) (hf i hi)
  rcases orderHit hx hy lines ha hb with a|a
  · exact upPoints hc hh f (by omega) good o
      (fun i l il le => a _ (hf i (by omega)) _ (hf l le) (o i l il le))
  · exact downPoints hc hh f (by omega) good o
      (fun i l il le => a _ (hf i (by omega)) _ (hf l le) (o i l il le))

/-- 点坐标由两个严格递增实数列给出。直线可以重复，权重可以是任意非负实数。 -/
def weighted {ι : Type} (n : ℕ) (X Y : ℕ → ℝ) (S : Finset ι)
    (ls : ι → AffLine) (u : ι → ℝ) (k : ℝ) : Prop :=
  (∀ i ∈ S, 0≤u i) ∧ ∀ p ∈ grid n,
    k ≤ ∑ i ∈ S, u i * (bit (hitGrid (ls i) X Y p) : ℝ)

theorem halfGridLower {j c : ℕ} (hc : c≤2) (hh : 0<j+c)
    {X Y : ℕ → ℝ} (hx : StrictMono X) (hy : StrictMono Y)
    {ι : Type} {S : Finset ι} {ls : ι → AffLine} {u : ι → ℝ} {k : ℝ}
    (h : weighted (3*j+c+1) X Y S ls u k) :
    3*(2*(j:ℝ)+c)*(2*(j:ℝ)+c+1)*k ≤ 2*(3*(j:ℝ)+2*c)*∑ i ∈ S, u i := by
  let G:=grid (3*j+c+1)
  have total : (∑ p ∈ G, (mass j c p:ℝ))=3*(fstMom j c:ℝ) := by
    exact_mod_cast sumMass j c
  have one (i : ι) :
      (∑ p ∈ G, (mass j c p:ℝ)*(bit (hitGrid (ls i) X Y p):ℝ)) ≤ 2*(den j c:ℝ) := by
    exact_mod_cast lineMass hc hh hx hy (ls i)
  have A : 3*(fstMom j c:ℝ)*k ≤ 2*(den j c:ℝ)*∑ i ∈ S,u i := by
    rw [←total, sum_mul]
    calc
      _ ≤ ∑ p ∈ G, (mass j c p:ℝ)*∑ i ∈ S, u i*(bit (hitGrid (ls i) X Y p):ℝ) := by
        apply sum_le_sum
        intro p hp
        exact mul_le_mul_of_nonneg_left (h.2 p hp) (by exact_mod_cast massPos hc p)
      _ = ∑ i ∈ S, u i*∑ p ∈ G,(mass j c p:ℝ)*(bit (hitGrid (ls i) X Y p):ℝ) := by
        simp only [mul_sum]; rw [sum_comm]; apply sum_congr rfl
        intro i hi; apply sum_congr rfl; intros; ring
      _ ≤ _ := by
        rw [mul_sum]
        apply sum_le_sum
        intro i hi
        rw [mul_comm (2*(den j c:ℝ))]
        exact mul_le_mul_of_nonneg_left (one i) (h.1 i hi)
  have hm : 0 < 3*(j:ℝ)+2*c := by
    exact_mod_cast (show 0<3*j+2*c by omega)
  have hd : 0 < (den j c:ℝ) := by
    unfold den;push_cast
    exact mul_pos (by positivity) hm
  have e : (3*(j:ℝ)+2*c)*fstMom j c=(den j c:ℝ)*(2*(j:ℝ)+c)*(2*(j:ℝ)+c+1) := by
    exact_mod_cast evalMom hc hh
  have bh := mul_le_mul_of_nonneg_left A hm.le
  apply le_of_mul_le_mul_left _ hd
  linarith only [bh,congrArg (fun t : ℝ => 3*k*t) e]

noncomputable def axes (m : ℕ) (e : ℕ × ℕ) : AffLine :=
  if e.1=0 then ⟨1,0,e.2,.inl one_ne_zero⟩ else
  if e.1=1 then ⟨0,1,e.2,.inr one_ne_zero⟩ else ⟨1,1,(m:ℝ)-e.2,.inr one_ne_zero⟩

def coord (i : ℕ) (p : Pt) := if i=0 then p.1 else if i=1 then p.2.1 else p.2.2

lemma axesBit (m i a : ℕ) {p : Pt} (hp : p ∈ grid (m+1)) :
    hitGrid (axes m (i,a)) (fun n => n) (fun n => n) p ↔ coord i p=a := by
  rw [inGrid] at hp
  unfold axes coord hitGrid
  dsimp
  split_ifs
  · simp
  · simp
  · simp only [one_mul]
    have h : (p.1:ℝ)+p.2.1+p.2.2=(m:ℝ) := by exact_mod_cast
      (show p.1+p.2.1+p.2.2=m by omega)
    constructor
    · intro e
      exact_mod_cast (show (p.2.2:ℝ)=a by linarith)
    · intro e; rw [←e]; linarith

lemma subAxis {p : Pt} {m l : ℕ} (hp : p ∈ grid (m+1)) (i : ℕ) :
    (l:ℝ)-coord i p ≤ ∑ a ∈ range l, ((l:ℝ)-a)*
        (bit (hitGrid (axes m (i,a)) (fun n => n) (fun n => n) p):ℝ) := by
  have h (a : ℕ) : ((l:ℝ)-a)*(bit (hitGrid (axes m (i,a)) (fun n => n)
      (fun n => n) p):ℝ)= if coord i p=a then ((l:ℝ)-a) else 0 := by
    rw [axesBit m i a hp]
    split
    · rename_i he;rw [bit_t he];simp
    · rename_i he;rw [bit_f he];simp
  simp only [h]
  rw [sum_ite_eq]
  split
  · exact le_rfl
  · rename_i he;rw [mem_range] at he; exact sub_nonpos.mpr (by exact_mod_cast (le_of_not_gt he))

/-- 等距时显式分数覆盖达到下界。 -/
theorem halfGridTight {j c : ℕ} (hh : 0<j+c) :
    ∃ (S : Finset (ℕ × ℕ)) (ls : ℕ × ℕ → AffLine) (u : ℕ × ℕ → ℝ),
      weighted (3*j+c+1) (fun n => n) (fun n => n) S ls u 1 ∧
      2*(3*(j:ℝ)+2*c)*(∑ i ∈ S,u i)=3*(2*(j:ℝ)+c)*(2*(j:ℝ)+c+1) := by
  let l:=2*j+c
  let m:=3*j+c
  let D:ℝ:=3*(j:ℝ)+2*c
  have hd : 0<D := by unfold D; exact_mod_cast (show 0<3*j+2*c by omega)
  let u (e : ℕ × ℕ) : ℝ := ((l:ℝ)-e.2)/D
  refine ⟨range 3 ×ˢ range l,axes m,u,⟨?_,?_⟩,?_⟩
  · intro i hi
    rw [mem_product,mem_range,mem_range] at hi
    exact div_nonneg (sub_nonneg.mpr (by exact_mod_cast hi.2.le)) hd.le
  · intro p hp
    rw [sum_product]
    apply le_of_mul_le_mul_left _ hd
    rw [mul_one,mul_sum]
    have bound (i : ℕ) : (l:ℝ)-coord i p≤ D*∑ a ∈ range l,
      u (i,a)*(bit (hitGrid (axes m (i,a)) (fun n => n) (fun n => n) p):ℝ) := by
      rw [mul_sum]
      apply (subAxis (l:=l) hp i).trans_eq
      apply sum_congr rfl; intro a _
      rw [←mul_assoc,show D*u (i,a)=(l:ℝ)-a from mul_div_cancel₀ _ hd.ne']
    have b0 := bound 0;have b1 := bound 1;have b2 := bound 2
    norm_num [sum_range_succ,coord] at b0 b1 b2 ⊢
    have he : (p.1:ℝ)+p.2.1+p.2.2=3*(j:ℝ)+c := by
      rw [inGrid] at hp; exact_mod_cast (show p.1+p.2.1+p.2.2=3*j+c by omega)
    unfold D l at b0 b1 b2 ⊢
    push_cast at b0 b1 b2 ⊢
    linarith only [he,b0,b1,b2]
  · have h : 2*(∑ a ∈ range l, ((l:ℝ)-a))=(l:ℝ)*(l+1) := by exact_mod_cast ramp l
    have hx : D*(∑ i ∈ range 3 ×ˢ range l, u i) = 3*∑ a ∈ range l, ((l:ℝ)-a) := by
      rw [sum_product,mul_sum]
      calc
        _ = ∑ _i ∈ range 3, ∑ a ∈ range l, ((l:ℝ)-a) := by
          apply sum_congr rfl
          intro i _; rw [mul_sum]; apply sum_congr rfl; intro a _
          exact mul_div_cancel₀ _ hd.ne'
        _ = _ := by simp; ring
    have hl : (l:ℝ)=2*(j:ℝ)+c := by unfold l;push_cast;rfl
    rw [←hl]
    unfold D at hx
    linarith only [h,hx]

end TriangleGrid

#print axioms TriangleGrid.halfGridLower
#print axioms TriangleGrid.halfGridTight
