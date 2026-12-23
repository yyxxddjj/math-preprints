import TriangleExact
/-!
# 三角网格等号判据

给定 j≥2，n≥1，equalityCriterion 证明重数 3j+1 时，最优条数为 (2j+1)n
当且仅当存在正整数 t 使 3jt≤n≤3(j+1)t。window 即此区间条件。
权重刚性用前缀和的严格余量证明；等差形状通过清分母后的最大值估计证明。
-/

open Finset
set_option autoImplicit false
set_option maxHeartbeats 1500000

namespace TriangleGrid

/- 严格前缀余量足以把任一个下标的整数权重增减一。 -/
lemma gapZero {j t : ℕ} (hj : 3≤j) (ht : 0<t) (hl : t≤j/2) :
    ∑ i ∈ range t, (2*wt j 0 i - wt j 0 (j-1-i)) ≤ -3 := by
  have q := highSum (wt j 0) (show t≤j by omega)
  have h := sumWt (j:=j) (c:=0) (by decide) (by omega)
  have h1 := prefixWt (j:=j) (c:=0) (t:=j-t) (by omega)
  have h2 := prefixWt (j:=j) (c:=0) (t:=t) (by omega)
  rw [Nat.add_zero] at h
  rw [h,h1] at q
  rw [sum_sub_distrib,←mul_sum,h2]
  have hh : 2*pm 0 t + pm 0 (j-t) + 3 ≤ den j 0 := by
    have hc : 1≤(t:ℤ) := by omega
    have hr : 1≤2*(j:ℤ)-3*t-1 := by omega
    have zz := mul_le_mul_of_nonneg_left hr (show 0≤(t:ℤ) by omega)
    unfold pm den
    rw [Int.ofNat_sub (by omega : t≤j)]
    push_cast
    linarith only [hc,zz]
  omega

def spike (b i : ℕ) : ℤ := if i=b then 1 else 0
def pert (j b : ℕ) (z : ℤ) (i : ℕ) := wt j 0 i+z*spike b i

lemma tweak {j : ℕ} (hj : 3≤j) (b : ℕ) (z : ℤ) (hz : -1≤z ∧ z≤1)
    (f : ℕ → ℤ)
    (pair : ∀ a b, a<j → b<j → j≤a+b+1 → j≤2*b+1 → f a+2*f b≤0) :
    ∑ i ∈ range j, pert j b z i*f i ≤ 0 := by
  apply avgLe _ _ _ _ pair
  · intro i
    unfold pert wt spike
    push_cast; split_ifs <;> omega
  intro t ht
  by_cases h : t=0
  · simp [h]
  have g := gapZero hj (show 0<t by omega) ht
  have eq : (∑ i ∈ range t, (2*pert j b z i-pert j b z (j-1-i))) =
      (∑ i ∈ range t, (2*wt j 0 i-wt j 0 (j-1-i)))+
      2*z*(∑ i ∈ range t, spike b i)-z*(∑ i ∈ range t, spike b (j-1-i)) := by
    simp only [mul_sum,← sum_add_distrib,←sum_sub_distrib]
    apply sum_congr rfl; intro i _
    unfold pert; ring
  have h1 : 0≤∑ i ∈ range t, spike b i := by
    apply sum_nonneg; intros; unfold spike; split <;> decide
  have h2 : 0≤∑ i ∈ range t, spike b (j-1-i) := by
    apply sum_nonneg; intros; unfold spike; split <;> decide
  have h3 : ∑ i ∈ range t, spike b i ≤ 1 := by
    unfold spike; rw [sum_boole]
    have hh : ((range t).filter fun i => i=b).card ≤ 1 := by
      apply card_le_one.mpr
      intro a ha b hb
      exact (mem_filter.mp ha).2.trans (mem_filter.mp hb).2.symm
    omega
  have h4 : ∑ i ∈ range t, spike b (j-1-i) ≤ 1 := by
    unfold spike; rw [sum_boole]
    have hh : ((range t).filter fun i => j-1-i=b).card ≤ 1 := by
      apply card_le_one.mpr
      intro a ha b hb
      simp only [mem_filter,mem_range] at ha hb
      omega
    omega
  rw [eq]
  rcases (show z=1 ∨ z=0 ∨ z= -1 by omega) with h|h|h <;> rw [h] <;> omega

lemma zeroWeighted {j : ℕ} (hj : 3≤j) (f : ℕ → ℤ)
    (pf : ∀ a b, a<j → b<j → j≤a+b+1 → j≤2*b+1 → f a+2*f b≤0)
    (he : 0 ≤ ∑ i ∈ range j, wt j 0 i*f i) {b : ℕ} (hb : b<j) : f b=0 := by
  have tb (z : ℤ) (hz : -1≤z ∧ z≤1) : z*f b ≤ 0 := by
    have q := tweak hj b z hz f pf
    have eq : (∑ i ∈ range j, pert j b z i*f i) =
       (∑ i ∈ range j, wt j 0 i*f i) + z*f b := by
      unfold pert spike
      simp only [add_mul,sum_add_distrib,mul_ite,mul_one,mul_zero,ite_mul,zero_mul]
      rw [sum_ite_eq',ite_eq_left (mem_range.mpr hb)]
    omega
  have u := tb 1 (by decide)
  have v := tb (-1) (by decide)
  omega

def clipH (l : ℕ) (X : Ht) : Ht := fun i => min l (X i)

lemma capClip (n l t : ℕ) (X : Ht) (ht : t≤l) :
    cap n (clipH l X) t=cap n X t := by
  rw [cap_eq,cap_eq]
  apply sum_congr rfl; intro i _
  unfold clipH; omega

lemma levelClip (n l r : ℕ) (X : Ht) (hr : r<l) :
    level n (clipH l X) r=level n X r := by
  apply sum_congr rfl
  intro i _
  unfold clipH
  split_ifs <;> omega

lemma capCost (n l : ℕ) (X : Ht) : cap n X l=cost n (clipH l X) := by
  rw [cap_eq]; unfold cost clipH
  apply sum_congr rfl; intro i _; omega

lemma rawClip {j r : ℕ} (hr : j+1 ≤ r) (hu : r ≤ 2*j)
    (n : ℕ) (X Y Z : Ht) :
    raw n (3*j+1) (clipH (2*j+1) X) (clipH (2*j+1) Y) (clipH (2*j+1) Z) r =
      raw n (3*j+1) X Y Z r := by
  unfold raw
  rw [levelClip n _ _ _ (by omega),capClip n _ _ _ (by omega),capClip n _ _ _ (by omega)]

def pointEx (n B j : ℕ) (X Y Z : Ht) (i : ℕ) : ℤ :=
  excess n (3*j+1) B X Y Z (j+i+1)
def exSum (n B j : ℕ) (X Y Z : Ht) :=
  ∑ i ∈ range j, wt j 0 i*pointEx n B j X Y Z i

lemma lowEx {j : ℕ} (hj : 3≤j) (n B : ℕ) (X Y Z : Ht) :
    2*den j 0 * ((2*(j:ℤ)+1)*n - total n B (clipH (2*j+1) X)
      (clipH (2*j+1) Y) (clipH (2*j+1) Z)) ≤ exSum n B j X Y Z := by
  have em := evalMom (j:=j) (c:=0) (by decide) (by omega)
  push_cast at em
  have hm : 3*fstMom j 0=2*den j 0*(2*(j:ℤ)+1) := by
    apply mul_left_cancel₀ (show (j:ℤ)≠0 by omega)
    linarith only [em]
  calc
    _ = 3*(n:ℤ)*fstMom j 0-2*den j 0*total n B (clipH (2*j+1) X)
      (clipH (2*j+1) Y) (clipH (2*j+1) Z) := by
      linarith only [congrArg ((n:ℤ)*·) hm]
    _ ≤ _ := by
      have h := tally (j:=j) (c:=0) (by decide) (by omega) n B
        (clipH (2*j+1) X) (clipH (2*j+1) Y) (clipH (2*j+1) Z)
      refine h.trans_eq ?_
      simp only [Nat.add_zero,exSum,pointEx,excess]
      apply sum_congr rfl
      intro i hi
      rw [mem_range] at hi
      rw [rawClip (by omega) (by omega),rawClip (by omega) (by omega),rawClip (by omega) (by omega)]

lemma fixedRaw {j n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew} (hj : 3≤j)
    (cov : Covers n (3*j+1) B X Y Z ls)
    (eq : total n B X Y Z ≤ (2*(j:ℤ)+1)*n) :
    level n X (2*j+1)=0 ∧
    excess n (3*j+1) B X Y Z (2*j)=0 ∧
    ∀ r : ℕ, j+1≤r → r≤2*j →
      raw n (3*j+1) X Y Z r=raw n (3*j+1) X Y Z (2*j) := by
  have pf : ∀ a b, a<j → b<j → j≤a+b+1 → j≤2*b+1 →
      pointEx n B j X Y Z a+2*pointEx n B j X Y Z b≤0 := by
    intro a b ha hb hp hs
    exact pairCost cov (a:=j+a+1) (b:=j+b+1) (by omega) (by omega) (by omega) (by omega)
  have hi : exSum n B j X Y Z ≤ 0 := by
    apply avgLe _ _ (posWt (by decide)) _ pf
    intro t ht
    by_cases hz : t=0
    · simp [hz]
    exact le_trans (gapZero hj (by omega) ht) (by decide)
  have lo := lowEx hj n B X Y Z
  have hcost (H : Ht) := cap_le n H (2*j+1)
  have le : 0≤(2*(j:ℤ)+1)*n - total n B (clipH (2*j+1) X)
      (clipH (2*j+1) Y) (clipH (2*j+1) Z) := by
    unfold total at *
    rw [←capCost,←capCost,←capCost]
    linarith only [eq,hcost X,hcost Y,hcost Z]
  have pos : 0<2*den j 0 := by
    have : 0<(j:ℤ) := by omega
    unfold den; positivity
  have low := (mul_nonneg pos.le le).trans lo
  have tight (r : ℕ) (r0 : j+1≤r) (r1 : r≤2*j) :
      excess n (3*j+1) B X Y Z r=0 := by
    have h := zeroWeighted hj _ pf low (b:=r-j-1) (by omega)
    unfold pointEx at h
    rw [show j+(r-j-1)+1=r by omega] at h
    exact h
  have h2 := tight (2*j) (by omega) le_rfl
  refine ⟨?_,h2,?_⟩
  · have paid := nonpos_of_mul_nonpos_right (lo.trans hi) pos
    have sub := cap_le n X (2*j+1+1)
    rw [show cap n X (2*j+1+1)=cap n X (2*j+1)+level n X (2*j+1) from sum_range_succ _ _] at sub
    unfold total at eq paid
    rw [←capCost,←capCost,←capCost] at paid
    linarith only [level_nn n X (2*j+1),sub,hcost Y,hcost Z,eq,paid]
  · intro r hr sh
    have h := tight r hr sh
    have h1 := boundary cov (show r<3*j+1 by omega) (show 2*j<3*j+1 by omega)
      (show 2*j<3*j+1 by omega) (show 0≤1 by decide) (by omega) (by omega) (by omega)
    have h3 := boundary cov (show 2*j<3*j+1 by omega) (show r<3*j+1 by omega)
      (show 2*j<3*j+1 by omega) (show 0≤1 by decide) (by omega) (by omega) (by omega)
    have h4 := boundary cov (show 2*j<3*j+1 by omega) (show 2*j<3*j+1 by omega)
      (show r<3*j+1 by omega) (show 0≤1 by decide) (by omega) (by omega) (by omega)
    unfold excess at h h2
    norm_num at h1 h3 h4
    linarith only [h,h2,h1,h3,h4]

def eps (j n : ℕ) (q : ℤ) (X : Ht) (r : ℕ) : ℤ :=
  3*(j:ℤ)*(level n X r-level n X (2*j))-(2*(j:ℤ)-r)*q

lemma tailEval (n j v : ℕ) (q : ℤ) (Y Z : Ht) :
    ∑ a ∈ range v, (eps j n q Y (j+1+a)+eps j n q Z (j+1+a)) =
      3*(j:ℤ)*((cap n Y (j+1+v)-cap n Y (j+1))+(cap n Z (j+1+v)-cap n Z (j+1))-
        v*(level n Y (2*j)+level n Z (2*j))) - v*(2*(j:ℤ)-v-1)*q := by
  have e1 (A : Ht) : cap n A (j+1+v)-cap n A (j+1)=∑ a ∈ range v, level n A (j+1+a) := by
    unfold cap; rw [sum_range_add]; ring
  rw [e1 Y,e1 Z]
  have h := ramp v
  unfold eps
  simp only [Int.natCast_add,Int.natCast_one,sum_add_distrib,sum_sub_distrib,←mul_sum,←sum_mul,
    sum_const,card_range,nsmul_eq_mul] at h ⊢
  linarith only [congrArg (· * q) h]

lemma rigEq {n j r : ℕ} {q : ℤ} {X Y Z : Ht}
    (hq : q = (n:ℤ) - (level n X (2*j)+level n Y (2*j)+level n Z (2*j)))
    (hr : j+1≤r) (hu : r≤2*j)
    (h : raw n (3*j+1) X Y Z r = raw n (3*j+1) X Y Z (2*j)) :
    ((j:ℤ)+1+(2*j-r:ℕ))*eps j n q X r +
      ∑ a ∈ range (2*j-r), (eps j n q Y (j+1+a)+eps j n q Z (j+1+a)) = 0 := by
  unfold raw at h
  rw [show 3*j+1-2*j=j+1 by omega,show 3*j+1-r=j+1+(2*j-r) by omega] at h
  rw [tailEval]
  unfold eps
  rw [Int.ofNat_sub hu,hq]
  push_cast at h ⊢
  linarith only [congrArg ((3*(j:ℤ))*·) h]

def recurrence (j : ℕ) (x y z : ℕ → ℤ) : Prop :=
  ∀ r : ℕ, j+1≤r → r≤2*j →
    ((j:ℤ)+1+(2*j-r:ℕ))*x r +
      ∑ a ∈ range (2*j-r), (y (j+1+a)+z (j+1+a)) = 0

lemma shrink {j r : ℕ} {x y z : ℕ → ℤ} {M : ℤ} (he : recurrence j x y z)
    (hr : j+1≤r) (hu : r≤2*j) (hp : 0<M)
    (hy : ∀ i, j+1≤ i → i≤2*j → |y i|≤M)
    (hz : ∀ i, j+1≤ i → i≤2*j → |z i|≤M) : |x r|<M := by
  let v := 2*j-r
  have b : |∑ a ∈ range v, (y (j+1+a)+z (j+1+a))| ≤ (v:ℤ)*(2*M) := by
    apply abs_le.mpr
    have s (i : ℕ) (hi : i ∈ range v) :
        -(2*M) ≤ y (j+1+i)+z (j+1+i) ∧ y (j+1+i)+z (j+1+i) ≤ 2*M := by
      rw [mem_range] at hi
      have t := abs_le.mp (hy (j+1+i) (by omega) (by omega))
      have u := abs_le.mp (hz (j+1+i) (by omega) (by omega))
      omega
    have t := sum_le_sum (s:=range v) fun i h => (s i h).1
    have u := sum_le_sum (s:=range v) fun i h => (s i h).2
    rw [sum_const,card_range,nsmul_eq_mul] at t u
    exact ⟨by linarith only [t],u⟩
  have h0 := he r hr hu
  have h1 : (j:ℤ)+1+v>0 := by omega
  have h2 : |((j:ℤ)+1+v)*x r| ≤ (v:ℤ)*(2*M) := by
    rw [eq_neg_of_add_eq_zero_left h0,abs_neg]; exact b
  rw [abs_mul,abs_of_pos h1] at h2
  apply lt_of_mul_lt_mul_left _ h1.le
  have eq : (2:ℤ)*v < (j:ℤ)+1+v := by omega
  linarith only [h2, mul_lt_mul_of_pos_right eq hp]

lemma recUnique {j : ℕ} {x y z : ℕ → ℤ} (hj : 0<j)
    (hx : recurrence j x y z) (hy : recurrence j y z x) (hz : recurrence j z x y) :
    ∀ i, j+1≤ i → i≤2*j → x i=0 ∧ y i=0 ∧ z i=0 := by
  let S := Icc (j+1) (2*j)
  let m (i : ℕ) := max |x i| (max |y i| |z i|)
  obtain ⟨r,rS,b⟩ := exists_max_image S m
    (show S.Nonempty from ⟨2*j,mem_Icc.mpr ⟨by omega,le_rfl⟩⟩)
  rw [mem_Icc] at rS
  have h (i : ℕ) (hl : j+1≤ i) (hu : i≤2*j) : |x i|≤m r ∧ |y i|≤m r ∧ |z i|≤m r := by
    have u := b i (mem_Icc.mpr ⟨hl,hu⟩)
    exact ⟨(le_max_left ..).trans u,(le_max_left ..).trans ((le_max_right ..).trans u),
      (le_max_right ..).trans ((le_max_right ..).trans u)⟩
  have mp : m r ≤ 0 := by
    by_contra! hh
    have a := shrink hx rS.1 rS.2 hh (fun i l u => (h i l u).2.1) (fun i l u => (h i l u).2.2)
    have c := shrink hy rS.1 rS.2 hh (fun i l u => (h i l u).2.2) (fun i l u => (h i l u).1)
    have d := shrink hz rS.1 rS.2 hh (fun i l u => (h i l u).1) (fun i l u => (h i l u).2.1)
    exact (lt_irrefl (m r)) (max_lt a (max_lt c d))
  intro i hi hl
  obtain ⟨a,c,d⟩ := h i hi hl
  exact ⟨abs_nonpos_iff.mp (a.trans mp),abs_nonpos_iff.mp (c.trans mp),abs_nonpos_iff.mp (d.trans mp)⟩

def sumLevel (n : ℕ) (X Y Z : Ht) (r : ℕ) :=
  level n X r + level n Y r + level n Z r

lemma exDiff (n k B : ℕ) (X Y Z : Ht) {r : ℕ} (hr : r<k) :
    excess n k B X Y Z r - excess n k B X Y Z (r+1) =
    ((k:ℤ)-r)*(3*n-sumLevel n X Y Z r) -
    ((k:ℤ)-r-1)*(3*n-sumLevel n X Y Z (r+1)) -
    2*sumLevel n X Y Z (k-(r+1)) := by
  have s (A : Ht) : cap n A (k-r)=cap n A (k-(r+1))+level n A (k-(r+1)) := by
    rw [show k-r=k-(r+1)+1 by omega]
    exact sum_range_succ _ _
  unfold excess raw sumLevel
  rw [s X,s Y,s Z]
  push_cast
  ring

lemma arithmeticEnd (j E t b : ℤ) (hj : 3≤j)
    (h1 : j*(E-3*t) ≤ 2*b) (h2 : (2*j-3)*b+2*j*(E-3*t) ≤ 0) :
    E ≤ 3*t := by
  by_contra! h
  have p : 0<j*(E-3*t) := mul_pos (by omega) (by omega)
  have bp : 0<b := by linarith only [p,h1]
  have pp := mul_pos (show 0<2*j-3 by omega) bp
  linarith only [p,pp,h2]

lemma upperE {n j B : ℕ} {t : ℤ} {X Y Z : Ht} {ls : Fin B → Skew}
    (hj : 3≤j)
    (cov : Covers n (3*j+1) B X Y Z ls)
    (eh : excess n (3*j+1) B X Y Z (2*j)=0)
    (el : excess n (3*j+1) B X Y Z (j+1)=0)
    (hzero : sumLevel n X Y Z (2*j+1)=0)
    (he : (n:ℤ)=3*j*t+sumLevel n X Y Z (2*j))
    (hlev : sumLevel n X Y Z (j+1) =
      sumLevel n X Y Z (2*j)+3*((j:ℤ)-1)*t) :
    sumLevel n X Y Z (2*j) ≤ 3*t := by
  let k:=3*j+1
  let E:=sumLevel n X Y Z (2*j)
  let b:=3*(j:ℤ)*t+E-sumLevel n X Y Z j
  have a := exDiff n k B X Y Z (r:=2*j) (by omega)
  have d := exDiff n k B X Y Z (r:=j) (by omega)
  unfold k at a d
  rw [eh,hzero,show 3*j+1-(2*j+1)=j by omega] at a
  rw [el,hlev,show 3*j+1-(j+1)=2*j by omega] at d
  push_cast at a d
  have eU : excess n (3*j+1) B X Y Z (2*j+1) = (j:ℤ)*(E-3*t)-2*b := by
    unfold b E
    rw [he] at a
    linarith only [a]
  have eV : excess n (3*j+1) B X Y Z j = (2*(j:ℤ)+1)*b := by
    unfold b E
    rw [he] at d
    linarith only [d]
  have x := pairCost (a:=2*j+1) (b:=2*j) cov (by omega) (by omega) (by omega) (by omega)
  have y := pairCost (a:=j) (b:=2*j+1) cov (by omega) (by omega) (by omega) (by omega)
  rw [eU,eh] at x
  rw [eU,eV] at y
  exact arithmeticEnd j E t b (by omega) (by linarith only [x]) (by linarith only [y])

def window (n j : ℕ) : Prop :=
  ∃ t : ℕ, 0<t ∧ 3*j*t≤n ∧ n≤3*(j+1)*t

theorem necessary {n j B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (hj : 3≤j) (hn : 0<n)
    (cov : Covers n (3*j+1) B X Y Z ls)
    (eq : total n B X Y Z ≤ (2*(j:ℤ)+1)*n) : window n j := by
  obtain ⟨hx,eh,hx'⟩ := fixedRaw hj cov eq
  obtain ⟨hy,_,hy'⟩ := fixedRaw hj (rotate cov) (by unfold total at *;linarith only [eq])
  obtain ⟨hz,_,hz'⟩ := fixedRaw hj (rotate (rotate cov)) (by unfold total at *;linarith only [eq])
  let E:=sumLevel n X Y Z (2*j)
  let q:ℤ:=(n:ℤ)-E
  have e0 : sumLevel n X Y Z (2*j+1)=0 := by unfold sumLevel; rw [hx,hy,hz];ring
  have el : excess n (3*j+1) B X Y Z (j+1)=0 := by
    unfold excess at eh ⊢
    rw [hx' _ le_rfl (by omega),hy' _ le_rfl (by omega),hz' _ le_rfl (by omega)]
    exact eh
  have xx : recurrence j (eps j n q X) (eps j n q Y) (eps j n q Z) :=
    fun r l u => rigEq rfl l u (hx' r l u)
  have yy : recurrence j (eps j n q Y) (eps j n q Z) (eps j n q X) :=
    fun r l u => rigEq (by unfold q E sumLevel; ring) l u (hy' r l u)
  have zz : recurrence j (eps j n q Z) (eps j n q X) (eps j n q Y) :=
    fun r l u => rigEq (by unfold q E sumLevel; ring) l u (hz' r l u)
  have all := recUnique (by omega : 0<j) xx yy zz
  let t := level n X (2*j-1)-level n X (2*j)
  have he : (n:ℤ)=3*j*t+E := by
    have h := (all (2*j-1) (by omega) (by omega)).1
    unfold eps q at h
    rw [show 2*(j:ℤ)-((2*j-1:ℕ):ℤ)=1 by omega] at h
    unfold t
    linarith only [h]
  have hlev : sumLevel n X Y Z (j+1) = E+3*((j:ℤ)-1)*t := by
    obtain ⟨a,b,c⟩ := all (j+1) le_rfl (by omega)
    have et : q=3*j*t := by unfold q; linarith only [he]
    rw [et] at a b c
    unfold eps at a b c
    push_cast at a b c
    unfold E sumLevel
    apply mul_left_cancel₀ (show 3*(j:ℤ)≠0 by omega)
    linarith only [a,b,c]
  have small : E≤3*t := upperE hj cov eh el e0 he hlev
  have pos : 0≤E := add_nonneg (add_nonneg (level_nn ..) (level_nn ..)) (level_nn ..)
  have tp : 0<t := by
    by_contra! h
    have z : t=0 := by omega
    rw [z,mul_zero] at he
    omega
  refine ⟨t.toNat,by omega,?_,?_⟩
  · have a : 3*(j:ℤ)*t.toNat≤n := by
      rw [Int.toNat_of_nonneg tp.le]
      linarith only [he,pos]
    exact_mod_cast a
  · have a : (n:ℤ)≤3*((j:ℤ)+1)*t.toNat := by
      rw [Int.toNat_of_nonneg tp.le]
      linarith only [he,small]
    exact_mod_cast a

def ladder (j t e r : ℕ) : ℕ := if r≤2*j then (2*j-r)*t+e else 0

lemma ladderCost {j t e : ℕ} :
    cost (3*j+1) (ladder j t e)=(2*(j:ℤ)+1)*(j*t+e) := by
  unfold cost
  rw [←sum_range_add_sum_Ico _ (show 2*j+1≤3*j+1 by omega)]
  have f : ∑ i ∈ Ico (2*j+1) (3*j+1), (ladder j t e i:ℤ)=0 := by
    apply sum_eq_zero
    intro i hi
    rw [mem_Ico] at hi
    rw [ladder,ite_eq_right (by omega),Int.natCast_zero]
  rw [f,add_zero]
  have h : (∑ i ∈ range (2*j+1), (ladder j t e i:ℤ)) =
      ∑ i ∈ range (2*j+1), ((2*(j:ℤ)-i)*t+e) := by
    apply sum_congr rfl
    intro i hi
    rw [mem_range] at hi
    rw [ladder,ite_eq_left (by omega),Int.natCast_add,Int.natCast_mul,Int.ofNat_sub (by omega)]
    push_cast; rfl
  rw [h,sum_add_distrib,←sum_mul,sum_const,card_range,nsmul_eq_mul,sum_range_succ]
  have r := ramp (2*j)
  push_cast at r ⊢
  linarith only [congrArg (· * (t:ℤ)) r]

lemma ladderLower {e t : ℕ} (h : e≤t) (j r : ℕ) :
    (2*(j:ℤ)-r)*t+e ≤ (ladder j t e r:ℤ) := by
  unfold ladder
  split
  · rename_i hl
    rw [Int.natCast_add,Int.natCast_mul,Int.ofNat_sub hl]
    push_cast; exact le_rfl
  · have hp : (2*(j:ℤ)-r) ≤ -1 := by omega
    have hm := mul_le_mul_of_nonneg_right hp (Int.natCast_nonneg t)
    omega

lemma ladderWorks {j n : ℕ} (w : window n j) :
    supports n (3*j+1) ((2*(j:ℤ)+1)*n) := by
  obtain ⟨t,_,hl,hu⟩ := w
  let a := min (n-3*j*t) t
  let b := min (n-3*j*t-a) t
  let c := n-3*j*t-a-b
  rw [show 3*(j+1)*t=3*j*t+3*t by ring] at hu
  have ha : a≤t := by omega
  have hb : b≤t := by omega
  have hc : c≤t := by omega
  have he : (n:ℤ)=3*(j:ℤ)*t+a+b+c := by
    exact_mod_cast (show n=3*j*t+a+b+c by omega)
  refine ⟨ladder j t a,ladder j t b,ladder j t c,?_,?_⟩
  · intro r s u h
    have hs : (r.val:ℤ)+s.val+u.val ≤ 3*(j:ℤ) := by omega
    have hh := mul_le_mul_of_nonneg_right hs (Int.natCast_nonneg t)
    have e : (n:ℤ) ≤ ladder j t a r + (ladder j t b s:ℤ) + ladder j t c u := by
      linarith only [he,hh,ladderLower ha j r,ladderLower hb j s,ladderLower hc j u]
    exact_mod_cast e
  · rw [ladderCost,ladderCost,ladderCost,he]; ring

lemma singlePt {n k : ℕ} {l : List AffLine} (_hn : 0<n) (cov : lineCover n k l) :
    k≤l.length := by
  have h : covered l 0 0 ≤ (l.length:ℤ) := by
    clear cov
    induction l with
    | nil => simp [covered]
    | cons a b ih =>
      have p : bit (through a 0 0) ≤ 1 := by unfold bit; split <;> decide
      unfold covered at *
      rw [List.map_cons,List.sum_cons,List.length_cons,Int.natCast_add,Int.natCast_one]
      omega
  have := cov 0 0 _hn
  omega

lemma windowTwo {n : ℕ} (_hn : 2≤n) (hp : price7 n ≤ 5*n) : window n 2 := by
  unfold price7 at hp
  split at hp
  · omega
  · refine ⟨n/6,by omega,by omega,?_⟩
    change n≤9*(n/6)
    by_cases h : 12≤n
    · omega
    · omega

/-- 等号的充要条件。n 为正整数，j 至少为二。 -/
theorem equalityCriterion {n j : ℕ} (hn : 0<n) (hj : 2≤j) :
    exactNumber n (3*j+1) ((2*j+1)*n) ↔ window n j := by
  constructor
  · rintro ⟨_,l,h,e⟩
    by_cases h2 : j=2
    · subst j
      have b := singlePt hn h
      norm_num at h b e
      have h' : 2≤n := by omega
      exact windowTwo h' (by have := (exactSeven h').1 l h; omega)
    obtain ⟨B,X,Y,Z,sk,c,p⟩ := parse l n
    apply necessary (by omega) hn (B:=B) (X:=X) (Y:=Y) (Z:=Z) (ls:=sk)
    · intro q hq; rw [← p q hq]; apply h; rw [inGrid] at hq; omega
    · rw [e] at c; push_cast at c; exact c
  · intro w
    have good : supports n (3*j+1) (((2*j+1)*n:ℕ):ℤ) := by
      push_cast
      exact ladderWorks w
    apply matchingBounds good
    intro B X Y Z sk cov
    have hh := triangleLower (c:=0) (j:=j) (by decide) (by omega) cov
    norm_num at hh
    push_cast
    apply le_of_mul_le_mul_left _ (show 0<6*(j:ℤ) by omega)
    linarith only [hh]

end TriangleGrid

#print axioms TriangleGrid.equalityCriterion
