import Mathlib.Algebra.BigOperators.Group.Finset.Interval
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.Find
import Mathlib.Data.Int.Interval
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.Ring.Nat
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Fin
/-!
# 任意直线的三角网格多重覆盖
Lean 4.37.1，Mathlib v4.37.1。采用整数交叉相乘，避免实数取整误差。

* AffLine 表示实系数直线。lineCover n k ls 是每个自然数点 x+y<n
  至少被 ls 中 k 个带编号的条目命中，同一条直线可以重复。
* lowerForLines 与 upperForLines 直接以直线列表为对象。
  写 k=3j+c+1，其中 c≤2 且 j+c>0，则 L=2j+c，3L−(k−1)=3j+2c。
* exactOne 处理重数等于一。关于分数覆盖的已知公式另见中文笔记。
* 配对权重用前缀和及分部求和核对，与正文构造联合分布的写法等价。
-/

open Finset
set_option autoImplicit false
set_option maxHeartbeats 1500000

namespace TriangleGrid

abbrev Pt := ℕ × ℕ × ℕ
def grid (n : ℕ) : Finset Pt :=
  ((range n) ×ˢ ((range n) ×ˢ (range n))).filter fun p => p.1+p.2.1+p.2.2+1 = n

@[simp] theorem inGrid {n : ℕ} {p : Pt} :
    p ∈ grid n ↔ p.1+p.2.1+p.2.2+1 = n := by
  simp [grid]
  omega

structure Skew where
  a : ℝ
  b : ℝ
  c : ℝ
  ha : a ≠ 0
  hb : b ≠ 0
  hab : a ≠ b

def onLine (L : Skew) (p : Pt) : Prop := L.a*p.1 + L.b*p.2.1 = L.c
noncomputable def bit (P : Prop) : ℤ := by
  classical
  exact if P then 1 else 0
lemma bit_t {P : Prop} (h : P) : bit P = 1 := by simp [bit,h]
lemma bit_f {P : Prop} (h : ¬P) : bit P = 0 := by simp [bit,h]
lemma bit_nonneg (P : Prop) : 0 ≤ bit P := by unfold bit; split <;> decide

lemma oneOf {α : Type} (S : Finset α) (P : α → Prop)
    (hu : ∀ p ∈ S, ∀ q ∈ S, P p → P q → p=q) :
    ∑ p ∈ S, bit (P p) ≤ 1 := by
  classical
  have h : (S.filter P).card ≤ 1 :=
    card_le_one.mpr (by
      intro p hp q hq
      rw [mem_filter] at hp hq
      exact hu p hp.1 q hq.1 hp.2 hq.2)
  unfold bit
  rw [sum_boole]
  exact_mod_cast h

lemma uniquePt {p q : Pt} {n : ℕ} (L : Skew)
    (hp : p ∈ grid n) (hq : q ∈ grid n) (ap : onLine L p) (aq : onLine L q)
    (h : p.1=q.1 ∨ p.2.1=q.2.1 ∨ p.2.2=q.2.2) : p=q := by
  rw [inGrid] at hp hq
  unfold onLine at ap aq
  have hxy : p.1=q.1 ∧ p.2.1=q.2.1 := by
    rcases h with h|h|h
    · refine ⟨h,?_⟩
      rw [h] at ap
      have e := mul_left_cancel₀ L.hb (show L.b*(p.2.1:ℝ)=L.b*(q.2.1:ℝ) by linarith)
      exact_mod_cast e
    · refine ⟨?_,h⟩
      rw [h] at ap
      have e := mul_left_cancel₀ L.ha (show L.a*(p.1:ℝ)=L.a*(q.1:ℝ) by linarith)
      exact_mod_cast e
    · have s : (p.1:ℝ)+p.2.1=(q.1:ℝ)+q.2.1 := by exact_mod_cast (show p.1+p.2.1=q.1+q.2.1 by omega)
      have e := mul_left_cancel₀ (sub_ne_zero.mpr L.hab) (show (L.a-L.b)*(p.1:ℝ)=(L.a-L.b)*(q.1:ℝ) by
        linarith [congrArg (L.b * ·) s])
      have u : p.1 = q.1 := by exact_mod_cast e
      omega
  exact Prod.ext hxy.1 (Prod.ext hxy.2 (by omega))

/-- 开边三处同时相交会使同一截距既大于又小于某个端点值。 -/
lemma noThreeReal {a b u v x y : ℝ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hu : 0<u) (hv : 0<v) (hx : 0<x) (hy : 0<y)
    (su : u<x+y) (sv : v<x+y) (eq : a*u=b*v) (ex : a*x+b*y=a*u) : False := by
  rcases lt_or_gt_of_ne ha with h|h <;> rcases lt_or_gt_of_ne hb with g|g
  · rcases le_total a b with z|z
    · nlinarith [mul_lt_mul_of_neg_left sv g, mul_le_mul_of_nonneg_right z hx.le]
    · nlinarith [mul_lt_mul_of_neg_left su h, mul_le_mul_of_nonneg_right z hy.le]
  · linarith [mul_neg_of_neg_of_pos h hu,mul_pos g hv]
  · linarith [mul_pos h hu,mul_neg_of_neg_of_pos g hv]
  · rcases le_total a b with z|z
    · nlinarith [mul_lt_mul_of_pos_left su h, mul_le_mul_of_nonneg_right z hy.le]
    · nlinarith [mul_lt_mul_of_pos_left sv g, mul_le_mul_of_nonneg_right z hx.le]

lemma noThree {n u v w : ℕ} {p q r : Pt} {L : Skew}
    (hp : p ∈ grid n) (hq : q ∈ grid n) (hr : r ∈ grid n)
    (ap : onLine L p) (aq : onLine L q) (ar : onLine L r)
    (sp : p.1=u ∧ v<p.2.1 ∧ w<p.2.2)
    (sq : q.2.1=v ∧ u<q.1 ∧ w<q.2.2)
    (sr : r.2.2=w ∧ u<r.1 ∧ v<r.2.1) : False := by
  rw [inGrid] at hp hq hr
  unfold onLine at ap aq ar
  rw [sp.1] at ap
  rw [sq.1] at aq
  apply noThreeReal (u := (q.1:ℝ)-u) (v := (p.2.1:ℝ)-v)
    (x := (r.1:ℝ)-u) (y := (r.2.1:ℝ)-v) L.ha L.hb
  · exact sub_pos.mpr (by exact_mod_cast sq.2.1)
  · exact sub_pos.mpr (by exact_mod_cast sp.2.1)
  · exact sub_pos.mpr (by exact_mod_cast sr.2.1)
  · exact sub_pos.mpr (by exact_mod_cast sr.2.2)
  · have hh : (q.1:ℝ)+v < (r.1:ℝ)+r.2.1 := by exact_mod_cast (show q.1+v<r.1+r.2.1 by omega)
    linarith
  · have hh : (u:ℝ)+p.2.1 < (r.1:ℝ)+r.2.1 := by exact_mod_cast (show u+p.2.1<r.1+r.2.1 by omega)
    linarith
  · linarith
  · linarith

def fee (u v w : ℕ) (p : Pt) : ℤ :=
  if u ≤ p.1 ∧ v ≤ p.2.1 ∧ w ≤ p.2.2 then
    if p=(u,v,w) then 2 else
    if p.1=u ∨ p.2.1=v ∨ p.2.2=w then 1 else 0
  else 0

lemma fee_nonneg (u v w : ℕ) (p : Pt) : 0 ≤ fee u v w p := by
  unfold fee; split_ifs <;> decide

lemma budget (n u v w : ℕ) (L : Skew) :
    ∑ p ∈ grid n, fee u v w p * bit (onLine L p) ≤ 2 := by
  let f (p : Pt) := bit (onLine L p ∧ p.1=u)
  let g (p : Pt) := bit (onLine L p ∧ p.2.1=v)
  let h (p : Pt) := bit (onLine L p ∧ p.2.2=w)
  have hf : ∑ p ∈ grid n, f p ≤ 1 :=
    oneOf _ _ (fun p hp q hq a b => uniquePt L hp hq a.1 b.1 (.inl (a.2.trans b.2.symm)))
  have hg : ∑ p ∈ grid n, g p ≤ 1 :=
    oneOf _ _ (fun p hp q hq a b => uniquePt L hp hq a.1 b.1 (.inr (.inl (a.2.trans b.2.symm))))
  have hh : ∑ p ∈ grid n, h p ≤ 1 :=
    oneOf _ _ (fun p hp q hq a b => uniquePt L hp hq a.1 b.1 (.inr (.inr (a.2.trans b.2.symm))))
  have sumPair (a b : Pt → ℤ) (ha : ∑ p ∈ grid n, a p ≤ 1)
      (hb : ∑ p ∈ grid n, b p ≤ 1)
      (pp : ∀ p ∈ grid n, onLine L p → fee u v w p ≤ a p + b p)
      (nn : ∀ p, 0 ≤ a p + b p) :
      ∑ p ∈ grid n, fee u v w p * bit (onLine L p) ≤ 2 := by
    calc
      _ ≤ ∑ p ∈ grid n, (a p+b p) := by
        apply sum_le_sum
        intro p hp
        by_cases hit : onLine L p
        · rw [bit_t hit,mul_one]; exact pp p hp hit
        · rw [bit_f hit,mul_zero]; exact nn p
      _ ≤ 2 := by rw [sum_add_distrib]; omega
  by_cases hp : ∃ p ∈ grid n, onLine L p ∧ (p.1=u ∧ v<p.2.1 ∧ w<p.2.2)
  · obtain ⟨p,hp,ap,sp⟩ := hp
    by_cases hq : ∃ q ∈ grid n, onLine L q ∧ (q.2.1=v ∧ u<q.1 ∧ w<q.2.2)
    · obtain ⟨q,hq,aq,sq⟩ := hq
      apply sumPair f g hf hg _ (fun _ => add_nonneg (bit_nonneg _) (bit_nonneg _))
      intro r hr ar
      have n3 : ¬(r.2.2=w ∧ u<r.1 ∧ v<r.2.1) :=
        fun sr => noThree hp hq hr ap aq ar sp sq sr
      simp only [f,g,bit,ar,true_and,fee,Prod.ext_iff]
      split_ifs <;> omega
    · apply sumPair f h hf hh _ (fun _ => add_nonneg (bit_nonneg _) (bit_nonneg _))
      intro q hq' aq
      have n2 : ¬(q.2.1=v ∧ u<q.1 ∧ w<q.2.2) :=
        fun sq => hq ⟨q,hq',aq,sq⟩
      simp only [f,h,bit,aq,true_and,fee,Prod.ext_iff]
      split_ifs <;> omega
  · apply sumPair g h hg hh _ (fun _ => add_nonneg (bit_nonneg _) (bit_nonneg _))
    intro p hp' ap
    have n1 : ¬(p.1=u ∧ v<p.2.1 ∧ w<p.2.2) :=
      fun sp => hp ⟨p,hp',ap,sp⟩
    simp only [g,h,bit,ap,true_and,fee,Prod.ext_iff]
    split_ifs <;> omega

noncomputable def hits (B : ℕ) (ls : Fin B → Skew) (p : Pt) : ℤ :=
  ∑ i : Fin B, bit (onLine (ls i) p)

lemma hits_nonneg {B : ℕ} (ls : Fin B → Skew) (p : Pt) : 0 ≤ hits B ls p :=
  sum_nonneg fun _ _ => bit_nonneg _

theorem totalBudget (n u v w B : ℕ) (ls : Fin B → Skew) :
    ∑ p ∈ grid n, fee u v w p * hits B ls p ≤ 2*(B:ℤ) := by
  simp only [hits,Finset.mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ _ : Fin B, (2:ℤ) := sum_le_sum fun i _ => budget n u v w (ls i)
    _ = _ := by simp [mul_comm]

abbrev Ht := ℕ → ℕ
def cost (n : ℕ) (h : Ht) : ℤ := ∑ i ∈ range n, (h i : ℤ)
def level (n : ℕ) (h : Ht) (r : ℕ) : ℤ :=
  ∑ i ∈ range n, if r < h i then (1:ℤ) else 0
def cap (n : ℕ) (h : Ht) (t : ℕ) : ℤ := ∑ r ∈ range t, level n h r

lemma level_nn (n : ℕ) (h : Ht) (r : ℕ) : 0 ≤ level n h r := by
  apply sum_nonneg; intro i _; split <;> decide

lemma cap_eq (n : ℕ) (h : Ht) (t : ℕ) :
    cap n h t = ∑ i ∈ range n, (min t (h i) : ℤ) := by
  unfold cap level
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_boole]
  have ee : ((range t).filter fun r => r < h i) = range (min t (h i)) := by
    ext a; simp [lt_min_iff]
  rw [ee,card_range]
  omega

lemma cap_le (n : ℕ) (h : Ht) (t : ℕ) : cap n h t ≤ cost n h := by
  rw [cap_eq]; exact sum_le_sum fun _ _ => min_le_right _ _

structure Anch (n r : ℕ) (h : Ht) (u : ℕ) : Prop where
  le : u ≤ n
  count : (u:ℤ) ≤ level n h r
  small : u<n → h u≤r
  earlier : ∀ x<u, r<h x

lemma firstLight (n r : ℕ) (h : Ht) : ∃ u, Anch n r h u := by
  have ex : ∃ u, u=n ∨ h u ≤ r := ⟨n,Or.inl rfl⟩
  let u := Nat.find ex
  have le : u ≤ n := Nat.find_min' ex (.inl rfl)
  have earlier : ∀ x<u, r<h x := by
    intro x hx
    have hh : ¬ (x=n ∨ h x≤r) := Nat.find_min ex hx
    omega
  refine ⟨u,le,?_,?_,earlier⟩
  · unfold level
    rw [sum_boole]
    have hh : range u ⊆ ((range n).filter fun i => r<h i) := by
      intro i hi
      rw [mem_filter,mem_range]
      rw [mem_range] at hi
      exact ⟨by omega,earlier i hi⟩
    have cc := card_le_card hh
    rw [card_range] at cc
    omega
  · intro hn
    have hh : u=n ∨ h u≤r := Nat.find_spec ex
    omega

def raw (n k : ℕ) (X Y Z : Ht) (r : ℕ) : ℤ :=
  ((k:ℤ)-r)*((n:ℤ)-level n X r)-cap n Y (k-r)-cap n Z (k-r)

def charge (k r u : ℕ) (Y Z : Ht) (p : Pt) : ℤ :=
  if p.1=u then max 0 ((k:ℤ)-r-Y p.2.1-Z p.2.2) else 0

def rot (p : Pt) : Pt := (p.2.1,p.2.2,p.1)
lemma turn {n : ℕ} (f : Pt → ℤ) :
    ∑ p ∈ grid n, f (rot p) = ∑ p ∈ grid n, f p := by
  apply sum_bij' (fun p _ => rot p) (fun p _ => rot (rot p))
  · intro p hp
    simp only [inGrid,rot] at hp ⊢; omega
  · intro p hp
    simp only [inGrid,rot] at hp ⊢; omega
  · intros; rfl
  · intros; rfl
  · intros; rfl

lemma charge_ge {n k r u : ℕ} {X Y Z : Ht} (hr : r < k) (anchor : Anch n r X u) :
    raw n k X Y Z r ≤ ∑ p ∈ grid n, charge k r u Y Z p := by
  let d := n-u
  let t := k-r
  have hd : (d:ℤ)=(n:ℤ)-u := by have := anchor.le; omega
  have ht : (t:ℤ)=(k:ℤ)-r := by omega
  have small (H : Ht) : ∑ i ∈ range d, (min t (H i) : ℤ) ≤ cap n H t := by
    rw [cap_eq]; apply sum_le_sum_of_subset_of_nonneg (range_mono (show d≤n by omega))
    intros; omega
  have small' := small Z
  rw [← sum_range_reflect] at small'
  let U (i : ℕ) : Pt := (u,i,d-1-i)
  have hU : ∀ i ∈ range d, U i ∈ grid n := by
    intro i hi; rw [mem_range] at hi
    simp only [inGrid,U]; omega
  have hiU : Set.InjOn U ↑(range d) := by
    intro a _ b _ h; exact congrArg (fun p : Pt => p.2.1) h
  calc
    _ ≤ (d:ℤ)*t - (∑ i ∈ range d, (min t (Y i) : ℤ)) -
        ∑ i ∈ range d, (min t (Z (d-1-i)) : ℤ) := by
      unfold raw
      have hmul := mul_le_mul_of_nonneg_left anchor.count (show 0 ≤ (k:ℤ)-r by omega)
      rw [hd,← ht]
      rw [← ht] at hmul
      linarith only [hmul,small Y,small']
    _ = ∑ i ∈ range d, ((t:ℤ)-min (t:ℤ) (Y i)-min (t:ℤ) (Z (d-1-i))) := by
      simp [sum_sub_distrib]
    _ ≤ ∑ i ∈ range d, charge k r u Y Z (U i) := by
      apply sum_le_sum; intro i _
      simp only [charge,U,ite_true]
      omega
    _ = ∑ p ∈ (range d).image U, charge k r u Y Z p := (sum_image hiU).symm
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg
      · exact image_subset_iff.mpr hU
      · intros; unfold charge; split <;> omega

/-- 三族坐标线可任意重复，另有 B 条带编号的非标准线。 -/
def Covers (n k B : ℕ) (X Y Z : Ht) (ls : Fin B → Skew) : Prop :=
  ∀ p ∈ grid n, (k:ℤ) ≤ X p.1 + (Y p.2.1:ℤ) + Z p.2.2 + hits B ls p

def total (n B : ℕ) (X Y Z : Ht) : ℤ :=
  cost n X + cost n Y + cost n Z + B

lemma whenInside {n k r s t u v w : ℕ} {X Y Z : Ht} {p : Pt}
    (hs : k ≤ r+s+1) (ht : k ≤ r+t+1) (_a : Anch n r X u)
    (b : Anch n s Y v) (c : Anch n t Z w)
    (hp : 0 < charge k r u Y Z p) :
    u=p.1 ∧ v≤p.2.1 ∧ w≤p.2.2 := by
  unfold charge at hp
  split at hp
  · refine ⟨by omega,?_,?_⟩
    · by_contra! hx; have := b.earlier _ hx; omega
    · by_contra! hx; have := c.earlier _ hx; omega
  · omega

lemma atomSum {k r s t e x y z : ℕ} {m : ℤ}
    (hm : 0 ≤ m) (hc : (k:ℤ) ≤ x + (y:ℤ)+ z + m)
    (he : e≤1) (hrs : k≤r+s+e) (hrt : k≤r+t) (hst : k≤s+t)
    {i j l : Prop} [Decidable i] [Decidable j] [Decidable l]
    (hx : i → x≤r) (hy : j → y≤s) (hz : l → z≤t) :
    (if i then max 0 ((k:ℤ)-r-y-z) else 0) +
    (if j then max 0 ((k:ℤ)-s-z-x) else 0) +
    (if l then max 0 ((k:ℤ)-t-x-y) else 0) ≤
      (if i ∧ j ∧ l then 2 else if i ∨ j ∨ l then 1 else 0) * m +
      if i ∧ j then (e : ℤ) else 0 := by
  by_cases hi : i <;> by_cases hj : j <;> by_cases hl : l <;>
    simp [hi,hj,hl] at hx hy hz ⊢ <;> omega

lemma pointIneq {n k B r s t u v w e : ℕ} {X Y Z : Ht} {ls : Fin B → Skew} {p : Pt}
    (cover : Covers n k B X Y Z ls) (hp : p ∈ grid n)
    (he : e≤1) (hrs : k≤r+s+e) (hrt : k≤r+t) (hst : k≤s+t)
    (a : Anch n r X u) (b : Anch n s Y v) (c : Anch n t Z w) :
    charge k r u Y Z p + charge k s v Z X (rot p) + charge k t w X Y (rot (rot p))
    ≤ fee u v w p * hits B ls p + e * bit (p.1=u ∧ p.2.1=v) := by
  have hn := hits_nonneg ls p
  by_cases interior : u≤p.1 ∧ v≤p.2.1 ∧ w≤p.2.2
  · have hc := cover p hp
    rw [inGrid] at hp
    have H := atomSum (i:=p.1=u) (j:=p.2.1=v) (l:=p.2.2=w)
      hn hc he hrs hrt hst
      (fun h => h.symm ▸ a.small (by omega)) (fun h => h.symm ▸ b.small (by omega))
      (fun h => h.symm ▸ c.small (by omega))
    simp only [charge,rot,fee,Prod.ext_iff]
    rw [ite_eq_left interior]
    by_cases h : p.1=u ∧ p.2.1=v
    · rw [bit_t h,mul_one]
      rw [ite_eq_left h] at H
      exact H
    · rw [bit_f h,mul_zero]
      rw [ite_eq_right h] at H
      exact H
  · have h1 : charge k r u Y Z p ≤ 0 := by
      by_contra! hh
      have h := whenInside (by omega) (by omega) a b c hh
      exact interior ⟨h.1.le,h.2⟩
    have h2 : charge k s v Z X (rot p) ≤ 0 := by
      by_contra! hh
      have h := whenInside (by omega) (by omega) b c a hh
      exact interior ⟨h.2.2,h.1.le,h.2.1⟩
    have h3 : charge k t w X Y (rot (rot p)) ≤ 0 := by
      by_contra! hh
      have h := whenInside (by omega) (by omega) c a b hh
      exact interior ⟨h.2.1,h.2.2,h.1.le⟩
    have h4 := mul_nonneg (fee_nonneg u v w p) hn
    have h5 := mul_nonneg (Int.natCast_nonneg e) (bit_nonneg (p.1=u ∧ p.2.1=v))
    omega

/-- 三条边合并。允许前两个阈值之和少一，此时最多多算一个点一次。 -/
theorem boundary {n k B r s t e : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cover : Covers n k B X Y Z ls)
    (hr : r<k) (hs : s<k) (ht : t<k)
    (he : e≤1) (hrs : k≤r+s+e) (hrt : k≤r+t) (hst : k≤s+t) :
    raw n k X Y Z r + raw n k Y Z X s + raw n k Z X Y t ≤ 2*(B:ℤ)+e := by
  obtain ⟨u,a⟩ := firstLight n r X
  obtain ⟨v,b⟩ := firstLight n s Y
  obtain ⟨w,c⟩ := firstLight n t Z
  have h1 := charge_ge (Y:=Y) (Z:=Z) hr a
  have h2 := charge_ge (Y:=Z) (Z:=X) hs b
  have h3 := charge_ge (Y:=X) (Z:=Y) ht c
  rw [← turn] at h2
  rw [← turn,← turn] at h3
  have h := sum_le_sum (s:=grid n) fun p hp => pointIneq cover hp he hrs hrt hst a b c
  simp only [sum_add_distrib,← mul_sum] at h
  have h4 := totalBudget n u v w B ls
  have hx : ∑ p ∈ grid n, bit (p.1=u ∧ p.2.1=v) ≤ 1 := by
    apply oneOf
    intro p hp q hq g g'
    rw [inGrid] at hp hq
    exact Prod.ext (by omega) (Prod.ext (by omega) (by omega))
  have h5 := mul_le_mul_of_nonneg_left hx (Int.natCast_nonneg e)
  rw [mul_one] at h5
  omega

/- 下标 i 从 0 开始，代表阈值 j+i+1。以下权重是笔记中整数权重的两倍。 -/
def wt (j c i : ℕ) : ℤ :=
  if i+1=j+c then (3-(c:ℤ))*(2*(j:ℤ)+c) else 2*(3*((i:ℤ)+1)-c)
def den (j c : ℕ) : ℤ := ((j:ℤ)+1)*(3*(j:ℤ)+2*c)
def pm (c t : ℕ) : ℤ := (t:ℤ)*(3*(t:ℤ)+3-2*c)
def fstMom (j c : ℕ) : ℤ :=
  ∑ i ∈ range (j+c), wt j c i * (2*(j:ℤ)+c-i)

lemma posWt {j c : ℕ} (hc : c≤2) (i : ℕ) : 0 ≤ wt j c i := by
  unfold wt; split
  · exact mul_nonneg (by omega) (by omega)
  · omega

lemma prefixWt {j c t : ℕ} (ht : t<j+c) :
    ∑ i ∈ range t, wt j c i = pm c t := by
  induction t with
  | zero => simp [pm]
  | succ t ih =>
    rw [sum_range_succ,ih (by omega)]
    unfold pm wt
    rw [ite_eq_right (by omega)]
    push_cast; ring

lemma sumWt {j c : ℕ} (_hc : c≤2) (hh : 0<j+c) :
    ∑ i ∈ range (j+c), wt j c i = den j c := by
  obtain ⟨t,ht⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : j+c ≠ 0)
  rw [ht,sum_range_succ,prefixWt (by omega)]
  unfold pm wt den
  rw [ite_eq_left (by omega)]
  have ht' : (t:ℤ)= (j:ℤ)+c-1 := by omega
  rw [ht']
  ring

lemma prefMom {j c t : ℕ} (ht : t<j+c) :
    ∑ i ∈ range t, wt j c i * (2*(j:ℤ)+c-i) =
      pm c t * (2*(j:ℤ)+c) - (t:ℤ)*(t-1:ℤ)*(2*t+2-c:ℤ) := by
  induction t with
  | zero => simp [pm]
  | succ t ih =>
    rw [sum_range_succ,ih (by omega)]
    unfold pm wt
    rw [ite_eq_right (by omega)]
    push_cast; ring

lemma evalMom {j c : ℕ} (hc : c≤2) (hh : 0<j+c) :
    (3*(j:ℤ)+2*c) * fstMom j c =
      den j c * (2*(j:ℤ)+c) * (2*(j:ℤ)+c+1) := by
  obtain ⟨t,ht⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : j+c ≠ 0)
  unfold fstMom
  rw [ht,sum_range_succ,prefMom (by omega)]
  unfold wt den pm
  rw [ite_eq_left (by omega)]
  have ht' : (t:ℤ)= (j:ℤ)+c-1 := by omega
  rw [ht']
  interval_cases c <;> norm_num <;> ring

lemma highSum (b : ℕ → ℤ) {h t : ℕ} (ht : t≤h) :
    (∑ i ∈ range h, b i) = (∑ i ∈ range (h-t), b i) +
      ∑ i ∈ range t, b (h-1-i) := by
  conv_lhs => rw [show h=h-t+t by omega, sum_range_add]
  congr 1
  rw [← sum_range_reflect (fun i => b (h-t+i)) t]
  apply sum_congr rfl
  intro i hi; rw [mem_range] at hi
  congr 1
  omega

lemma prefixGap {j c t : ℕ} (hc : c≤2) (ht : 0<t) (hh : 2*t≤j+c)
    (h3 : 3*j+c+1 ≠ 3) (h5 : 3*j+c+1 ≠ 5) :
    2*pm c t + pm c (j+c-t) ≤ den j c := by
  unfold pm den
  have heq : ((j+c-t:ℕ):ℤ) = (j:ℤ)+c-t := by omega
  rw [heq]
  have hv : 2*(t:ℤ)≤(j:ℤ)+c := by omega
  have hp : (1:ℤ)≤t := by omega
  have hm := mul_nonneg (show 0≤3*(t:ℤ)-c by omega) (sub_nonneg.mpr hv)
  by_cases h1 : t=1
  · subst t; interval_cases c <;> norm_num <;> ring_nf <;> omega
  have hm2 : (2:ℤ)≤t := by omega
  have hsq := mul_nonneg (sub_nonneg.mpr hm2) (show 0 ≤ (t:ℤ)-2 by omega)
  interval_cases c <;> norm_num at * <;> nlinarith only [hm,hm2,hsq]

lemma pairedPrefix {j c : ℕ} (hc : c≤2) (hh : 0<j+c)
    (h3 : 3*j+c+1 ≠ 3) (h5 : 3*j+c+1 ≠ 5) {t : ℕ} (ht : t≤(j+c)/2) :
    ∑ i ∈ range t, (2 * wt j c i - wt j c (j+c-1-i)) ≤ 0 := by
  by_cases hz : t=0
  · simp [hz]
  have q := highSum (wt j c) (show t≤j+c by omega)
  rw [sumWt hc hh,prefixWt (by omega)] at q
  rw [sum_sub_distrib,← mul_sum,prefixWt (by omega)]
  have z := prefixGap (j:=j) (t:=t) hc (by omega) (by omega) h3 h5
  omega

lemma abelPrefix (f g : ℕ → ℤ) (n : ℕ)
    (pre : ∀ i≤n, ∑ a ∈ range i, f a ≤ 0)
    (mono : ∀ i, g (i+1) ≤ g i) :
    ∑ i ∈ range n, f i*g i ≤ (∑ i ∈ range n, f i)*g n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,sum_range_succ]
    calc
      _ ≤ ((∑ i ∈ range n, f i)+f n)*g n := by
        rw [add_mul]; exact add_le_add_left (ih (fun i hi => pre i (by omega))) _
      _ ≤ _ := by
        have h := pre (n+1) le_rfl
        rw [sum_range_succ] at h
        exact mul_le_mul_of_nonpos_left (mono n) h

def envLo (f : ℕ → ℤ) (d i : ℕ) : ℤ :=
  (((range d).filter fun r => i ≤ r).sup (fun r => (f r).toNat) : ℕ)

lemma envMono (f : ℕ → ℤ) (d i : ℕ) : envLo f d (i+1) ≤ envLo f d i := by
  unfold envLo
  apply Int.ofNat_le.mpr
  apply Finset.sup_mono
  intro a ha
  rw [mem_filter] at *
  exact ⟨ha.1,by omega⟩

lemma envGe (f : ℕ → ℤ) {d i : ℕ} (hi : i<d) : f i ≤ envLo f d i := by
  have b := le_sup (f:=fun r => (f r).toNat)
    (show i ∈ ((range d).filter fun r => i≤r) from mem_filter.mpr ⟨mem_range.mpr hi,le_rfl⟩)
  unfold envLo
  omega

lemma envLe (f : ℕ → ℤ) {d i : ℕ} {u : ℤ} (hu : u≤0)
    (hp : ∀ a, i≤a → a<d → f a+2*u≤0) : envLo f d i + 2*u ≤ 0 := by
  have b : ((range d).filter fun r => i ≤ r).sup (fun r => (f r).toNat) ≤ (-2*u).toNat := by
    apply Finset.sup_le
    intro a ha
    rw [mem_filter,mem_range] at ha
    have := hp a ha.2 ha.1
    omega
  unfold envLo
  omega

/-- 将低端正超额与高端负超额合计。等价于对三个阈值做对称配对。 -/
lemma avgLe {h : ℕ} (w f : ℕ → ℤ)
    (wn : ∀ i, 0≤w i)
    (pre : ∀ t≤h/2, ∑ i ∈ range t, (2*w i-w (h-1-i)) ≤ 0)
    (pair : ∀ a b, a<h → b<h → h≤a+b+1 → h≤2*b+1 → f a+2*f b≤0) :
    ∑ i ∈ range h, w i*f i ≤ 0 := by
  let d := h/2
  let g := envLo f d
  let s (i : ℕ) := w i*f i
  let z (i : ℕ) := 2*w i-w (h-1-i)
  have neg (i : ℕ) (hi : d ≤ i) (iu : i<h) : f i≤0 := by
    have := pair i i iu iu (by omega) (by omega)
    omega
  have one (i : ℕ) (hi : i<d) :
      2*(s i + s (h-1-i)) ≤ z i*g i := by
    have u := envGe f hi
    have v := envLe f (i:=i) (d:=d) (neg (h-1-i) (by omega) (by omega))
      (fun a l r => pair a (h-1-i) (by omega) (by omega) (by omega) (by omega))
    have e1 := mul_le_mul_of_nonneg_left u (wn i)
    have e2 := mul_le_mul_of_nonneg_left v (wn (h-1-i))
    unfold s z g
    linarith only [e1,e2]
  have h1 : ∑ i ∈ range d, z i*g i ≤ 0 := by
    apply (abelPrefix z g d pre (envMono f d)).trans
    exact mul_nonpos_of_nonpos_of_nonneg (pre d le_rfl) (Int.natCast_nonneg _)
  have h2 := (sum_le_sum (s:=range d) fun i hi => one i (mem_range.mp hi)).trans h1
  rw [←mul_sum,sum_add_distrib] at h2
  have mid : ∑ i ∈ range (h-d), s i ≤ ∑ i ∈ range d, s i := by
    rw [← sum_range_add_sum_Ico s (show d≤h-d by omega)]
    have u : ∑ i ∈ Ico d (h-d), s i ≤ 0 := by
      apply sum_nonpos
      intro i hi
      rw [mem_Ico] at hi
      exact mul_nonpos_of_nonneg_of_nonpos (wn i) (neg i hi.1 (by omega))
    omega
  change ∑ i ∈ range h, s i ≤ 0
  rw [highSum s (show d≤h by omega)]
  omega

def coin (j c i a : ℕ) : ℤ :=
   (if a=j+i+1 then (2*(j:ℤ)+c-i) else 0) +
   (if i<2*j+c-a then 2 else 0)

lemma sumCoin {j c : ℕ} (hc : c≤2) (hh : 0<j+c) (a : ℕ) :
    ∑ i ∈ range (j+c), wt j c i * coin j c i a ≤ 2 * den j c := by
  unfold coin
  simp only [mul_add,mul_ite,mul_zero,sum_add_distrib]
  by_cases ha : a≤j
  · have eq1 : (∑ i ∈ range (j+c), if a=j+i+1 then wt j c i*(2*(j:ℤ)+c-i) else 0) = 0 := by
      apply sum_eq_zero; intros; rw [ite_eq_right (by omega)]
    have eq2 : (∑ i ∈ range (j+c), if i<2*j+c-a then wt j c i*2 else 0) =
        ∑ i ∈ range (j+c), wt j c i*2 := by
      apply sum_congr rfl; intro i hi; rw [mem_range] at hi; rw [ite_eq_left (by omega)]
    rw [eq1,eq2,←sum_mul,sumWt hc hh]; omega
  have hfirst : (∑ i ∈ range (j+c), if a=j+i+1 then wt j c i*(2*(j:ℤ)+c-i) else 0) =
      if a-j-1 ∈ range (j+c) then
        wt j c (a-j-1)*(2*(j:ℤ)+c-((a-j-1:ℕ):ℤ)) else 0 := by
    rw [←sum_ite_eq' _ _ (fun i => wt j c i*(2*(j:ℤ)+c-i))]
    apply sum_congr rfl
    intro i _
    split_ifs <;> first | rfl | omega
  have hsecond : (∑ i ∈ range (j+c), if i<2*j+c-a then wt j c i*2 else 0) =
      pm c (2*j+c-a)*2 := by
    rw [←sum_filter]
    have fil : ((range (j+c)).filter fun i => i<2*j+c-a) = range (2*j+c-a) := by
      ext t; rw [mem_filter,mem_range,mem_range]; omega
    rw [fil,← sum_mul,prefixWt (by omega)]
  rw [hfirst,hsecond]
  simp only [mem_range]
  by_cases hbig : 2*j+c<a
  · rw [ite_eq_right (by omega),Nat.sub_eq_zero_of_le hbig.le]
    unfold pm den; simp; positivity
  rw [ite_eq_left (by omega)]
  have hh1 : ((a-j-1:ℕ):ℤ)=(a:ℤ)-j-1 := by omega
  have hh2 : ((2*j+c-a:ℕ):ℤ)=2*(j:ℤ)+c-a := by omega
  unfold pm wt den
  split
  · have heq : (a:ℤ)=2*(j:ℤ)+c := by omega
    rw [hh1,hh2,heq]
    interval_cases c <;> norm_num <;> nlinarith
  · rw [hh1,hh2]
    apply le_of_eq
    ring

lemma axisCost {j c : ℕ} (hc : c≤2) (hh : 0<j+c) (n : ℕ) (X : Ht) :
    ∑ i ∈ range (j+c), wt j c i *
         ((2*(j:ℤ)+c-i)*level n X (j+i+1) + 2*cap n X (2*j+c-i))
      ≤ 2*den j c * cost n X := by
  let k := 3*j+c+1
  have one (i : ℕ) (hi : i ∈ range (j+c)) :
      (2*(j:ℤ)+c-i)*level n X (j+i+1) + 2*cap n X (2*j+c-i) =
      ∑ a ∈ range k, coin j c i a * level n X a := by
    rw [mem_range] at hi
    unfold coin
    simp only [add_mul,ite_mul,zero_mul,sum_add_distrib]
    have e : (∑ a ∈ range k, if a=j+i+1 then (2*(j:ℤ)+c-i)*level n X a else 0)
        = (2*(j:ℤ)+c-i)*level n X (j+i+1) := by
      rw [sum_ite_eq',ite_eq_left (mem_range.mpr (by omega))]
    rw [e,←sum_filter]
    have fil : ((range k).filter fun a => i<2*j+c-a) = range (2*j+c-i) := by
      ext a; rw [mem_filter,mem_range,mem_range]; omega
    rw [fil,← mul_sum]
    rfl
  calc
    _ = ∑ i ∈ range (j+c), ∑ a ∈ range k, wt j c i * coin j c i a * level n X a := by
      apply sum_congr rfl; intro i hi; rw [one i hi, mul_sum]
      apply sum_congr rfl; intro a _; ring
    _ ≤ ∑ a ∈ range k, 2*den j c * level n X a := by
      rw [sum_comm]
      apply sum_le_sum; intro a _
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (sumCoin hc hh a) (level_nn n X a)
    _ ≤ _ := by
      rw [←mul_sum]
      exact mul_le_mul_of_nonneg_left (cap_le n X k) (by unfold den; positivity)

noncomputable def rLine (n : ℕ) (L : Skew) : Skew where
  a := L.b - L.a
  b := -L.a
  c := L.c - L.a*((n:ℝ)-1)
  ha := sub_ne_zero.mpr L.hab.symm
  hb := neg_ne_zero.mpr L.ha
  hab := by intro h; exact L.hb (by linarith)

theorem rotate {n k B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n k B X Y Z ls) :
    Covers n k B Y Z X (fun i => rLine n (ls i)) := by
  intro p hp
  have hr : rot (rot p) ∈ grid n := by
    simp only [inGrid,rot] at hp ⊢; omega
  have eq : hits B (fun i => rLine n (ls i)) p = hits B ls (rot (rot p)) := by
    unfold hits
    apply sum_congr rfl
    intro i _
    congr 1
    apply propext
    have s : (p.1:ℝ) + p.2.1 + p.2.2 + 1 = (n:ℝ) := by exact_mod_cast inGrid.mp hp
    simp only [onLine,rot,rLine]
    constructor <;> intro h <;> linarith only [h,congrArg ((ls i).a * ·) s]
  rw [eq]
  have h := cov _ hr
  simp only [rot] at h ⊢; omega

lemma oneSide {n k B r : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n k B X Y Z ls) (hr : r<k) :
    raw n k X Y Z r ≤ (B:ℤ) := by
  obtain ⟨u,a⟩ := firstLight n r X
  apply (charge_ge hr a).trans
  calc
    _ ≤ ∑ p ∈ grid n, ∑ i : Fin B, bit (onLine (ls i) p ∧ p.1=u) := by
      apply sum_le_sum; intro p hp
      by_cases e : p.1=u
      · have hs : X p.1≤r := by rw [e]; exact a.small (by rw [inGrid] at hp; omega)
        have hh := cov p hp
        have hn := hits_nonneg ls p
        simp only [charge,e,ite_true,and_true]
        unfold hits at hn hh
        omega
      · rw [charge,ite_eq_right e]
        exact sum_nonneg fun _ _ => bit_nonneg _
    _ ≤ _ := by
      rw [sum_comm]
      calc
        _ ≤ ∑ _ : Fin B, (1:ℤ) := by
          apply sum_le_sum; intro i _
          apply oneOf
          intro p hp q hq m l
          exact uniquePt (ls i) hp hq m.1 l.1 (.inl (m.2.trans l.2.symm))
        _ = _ := by simp

lemma directOne {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 1 B X Y Z ls) : (n:ℤ) ≤ total n B X Y Z := by
  have h := oneSide cov (show 0<1 by decide)
  have a := cap_le n X 1
  have b := cap_le n Y 1
  have c := cap_le n Z 1
  norm_num [raw,cap,sum_range_succ,total] at *
  omega

lemma directThree {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 3 B X Y Z ls) :
    9*(n:ℤ)≤4*total n B X Y Z := by
  have aux {A D E : Ht} {ss : Fin B → Skew} (H : Covers n 3 B A D E ss) :
      12*(n:ℤ)≤6*cost n A +5*(cost n D+cost n E+B) := by
    have z := oneSide H (show 0<3 by decide)
    have o := oneSide H (show 1<3 by decide)
    have a := cap_le n A 2
    have b := cap_le n D 3
    have c := cap_le n E 3
    have d := cap_le n D 2
    have e := cap_le n E 2
    norm_num [raw] at z o
    norm_num [cap,sum_range_succ] at a
    omega
  have h1 := aux cov
  have h2 := aux (rotate cov)
  have h3 := aux (rotate (rotate cov))
  unfold total
  omega

def excess (n k B : ℕ) (X Y Z : Ht) (r : ℕ) : ℤ :=
  raw n k X Y Z r + raw n k Y Z X r + raw n k Z X Y r - 2*(B:ℤ)

/-- 按列合计原始缺口，各层的代价都不超过同一个预算。 -/
lemma tally {j c : ℕ} (hc : c≤2) (hh : 0<j+c)
    (n B : ℕ) (X Y Z : Ht) :
    3 * (n:ℤ) * fstMom j c - 2 * den j c * total n B X Y Z ≤
    ∑ i ∈ range (j+c), wt j c i * excess n (3*j+c+1) B X Y Z (j+i+1) := by
  let C (H : Ht) (i : ℕ) :=
    (2*(j:ℤ)+c-i)*level n H (j+i+1) + 2*cap n H (2*j+c-i)
  have iden : (∑ i ∈ range (j+c), wt j c i * excess n (3*j+c+1) B X Y Z (j+i+1)) =
      3*(n:ℤ)*fstMom j c - 2*(B:ℤ)*den j c -
      (∑ i ∈ range (j+c), wt j c i*C X i) -
      (∑ i ∈ range (j+c), wt j c i*C Y i) -
       ∑ i ∈ range (j+c), wt j c i*C Z i := by
    rw [←sumWt hc hh]
    unfold fstMom
    simp only [mul_sum,←sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    unfold C excess raw
    rw [show 3*j+c+1-(j+i+1)=2*j+c-i by omega]
    push_cast
    ring
  rw [iden]
  have c1 : ∀ H : Ht, (∑ i ∈ range (j+c), wt j c i*C H i) ≤
      2*den j c*cost n H := fun h => axisCost hc hh n h
  unfold total
  linarith only [c1 X,c1 Y,c1 Z]

lemma pairCost {n k B a b : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n k B X Y Z ls)
    (ha : a<k) (hb : b<k) (hp : k≤a+b) (hq : k≤b+b) :
    excess n k B X Y Z a + 2*excess n k B X Y Z b ≤ 0 := by
  have h1 := boundary cov ha hb hb (show 0≤1 by decide) (by omega) hp hq
  have h2 := boundary cov hb ha hb (show 0≤1 by decide) (by omega) hq hp
  have h3 := boundary cov hb hb ha (show 0≤1 by decide) (by omega) (by omega) (by omega)
  unfold excess
  omega

lemma directFive {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 5 B X Y Z ls) :
    18*(n:ℤ) ≤ 5*total n B X Y Z := by
  have f {A D E : Ht} {l : Fin B → Skew} (h : Covers n 5 B A D E l) :=
    boundary h (show 2<5 by decide) (show 2<5 by decide) (show 3<5 by decide)
      (show 1≤1 by decide) (by decide) (by decide) (by decide)
  have weak : 2*excess n 5 B X Y Z 2 + excess n 5 B X Y Z 3 ≤ 3 := by
    have h1 := f cov
    have h2 := f (rotate cov)
    have h3 := f (rotate (rotate cov))
    unfold excess; omega
  have strong := pairCost cov (show 2<5 by decide) (show 3<5 by decide) (by decide) (by decide)
  have h := tally (j:=1) (c:=1) (by decide) (by decide) n B X Y Z
  norm_num [sum_range_succ,fstMom,wt,den] at h
  omega

/-- 任意 n 的下界。k=3j+c+1，L=2j+c，分母为 2(3j+2c)。 -/
theorem triangleLower {j c n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (hc : c≤2) (hh : 0<j+c)
    (cov : Covers n (3*j+c+1) B X Y Z ls) :
    3*(2*(j:ℤ)+c)*(2*(j:ℤ)+c+1)*n ≤
      2*(3*(j:ℤ)+2*c)*total n B X Y Z := by
  by_cases h3 : 3*j+c+1=3
  · have j0 : j=0 := by omega
    have c2 : c=2 := by omega
    subst j c
    norm_num at cov ⊢
    linarith only [directThree cov]
  by_cases h5 : 3*j+c+1=5
  · have j0 : j=1 := by omega
    have c2 : c=1 := by omega
    subst j c
    norm_num at cov ⊢
    linarith only [directFive cov]
  let f (i : ℕ) := excess n (3*j+c+1) B X Y Z (j+i+1)
  have hpair : ∀ a b : ℕ, a<j+c → b<j+c → j+c≤a+b+1 → j+c≤2*b+1 →
      f a + 2*f b ≤ 0 := by
    intro a b ha hb hs hu
    exact pairCost cov (a:=j+a+1) (b:=j+b+1) (by omega) (by omega) (by omega) (by omega)
  have h := (tally hc hh n B X Y Z).trans
    (avgLe (wt j c) f (posWt hc) (fun _ ht => pairedPrefix hc hh h3 h5 ht) hpair)
  have hm : 0 < 3*(j:ℤ)+2*c := by omega
  have hd : 0 < den j c := mul_pos (by omega) hm
  have heq := evalMom hc hh
  apply le_of_mul_le_mul_left _ hd
  have H := mul_le_mul_of_nonneg_left (sub_nonpos.mp h) hm.le
  linarith only [H,congrArg (fun v : ℤ => 3*(n:ℤ)*v) heq]

def stair (n l d x : ℕ) : ℕ := l-d*x/n
noncomputable def vacant : Fin 0 → Skew := Fin.elim0

lemma stairCell (n l d x : ℕ) :
    (n:ℤ)*l ≤ d*(x:ℤ) + n*(stair n l d x:ℤ) := by
  have h : l≤d*x/n + stair n l d x := by unfold stair; omega
  have z := Nat.mul_div_le (d*x) n
  have b := Nat.mul_le_mul_left n h
  rw [Nat.mul_add] at b
  have y : n*l ≤ d*x + n*stair n l d x := by omega
  exact_mod_cast y

lemma stairLevel {n l d r : ℕ} (hn : 0<n) (hd : 0<d) (hr : r<l) :
    (d:ℤ)*level n (stair n l d) r < n*((l:ℤ)-r)+d := by
  let C := (n*(l-r)+d-1)/d
  have du : d*C<n*(l-r)+d := by
    have h := Nat.mul_div_le (n*(l-r)+d-1) d
    unfold C; omega
  have p : ((range n).filter fun i => r<stair n l d i) ⊆ range C := by
    intro i hi
    rw [mem_filter] at hi
    have u : d*i/n<l-r := by have := hi.2; unfold stair at this; omega
    have v := (Nat.div_lt_iff_lt_mul hn).mp u
    rw [Nat.mul_comm (l-r)] at v
    rw [mem_range]
    have e : i+1≤C := by
      apply (Nat.le_div_iff_mul_le hd).mpr
      rw [Nat.add_mul,one_mul,Nat.mul_comm i]; omega
    omega
  have z := Nat.mul_le_mul_left d (card_le_card p)
  rw [card_range] at z
  have hh := lt_of_le_of_lt z du
  unfold level
  rw [sum_boole,← Int.ofNat_sub hr.le]
  exact_mod_cast hh

lemma ramp (l : ℕ) :
    2*(∑ r ∈ range l, ((l:ℤ)-r))=(l:ℤ)*(l+1) := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [sum_range_succ]
    push_cast
    rw [show (∑ r ∈ range l, ((l:ℤ)+1-r))=
      (∑ r ∈ range l, ((l:ℤ)-r))+(l:ℤ) by
        simp [sum_sub_distrib]; ring]
    linarith

lemma stairBound {n l d : ℕ} (hn : 0<n) (hd : 0<d) (hl : 0<l) :
    2*(d:ℤ)*cost n (stair n l d)<(n:ℤ)*l*(l+1)+2*d*l := by
  have eq : cap n (stair n l d) l=cost n (stair n l d) := by
    rw [cap_eq]
    apply sum_congr rfl
    intro i _
    apply min_eq_right
    unfold stair; exact_mod_cast Nat.sub_le l (d*i/n)
  have h : (∑ i ∈ range l, (d:ℤ)*level n (stair n l d) i) <
      ∑ i ∈ range l, (n*((l:ℤ)-i)+(d:ℤ)) := by
    apply sum_lt_sum
    · exact fun i hi => (stairLevel hn hd (mem_range.mp hi)).le
    · exact ⟨0,mem_range.mpr hl,stairLevel hn hd hl⟩
  rw [←mul_sum,sum_add_distrib,←mul_sum,sum_const,card_range,nsmul_eq_mul] at h
  rw [←eq]
  unfold cap
  linarith only [h,congrArg (fun z : ℤ => n*z) (ramp l)]

/-- 阶梯构造逐点满足覆盖条件，且比主项多出的条数严格小于 3L。 -/
theorem triangleUpper {j c n : ℕ} (hn : 0<n) (hh : 0<j+c) :
    ∃ X : Ht, Covers n (3*j+c+1) 0 X X X vacant ∧
    2*(3*(j:ℤ)+2*c)*total n 0 X X X <
      3*(2*(j:ℤ)+c)*(2*(j:ℤ)+c+1)*n +
      6*(3*(j:ℤ)+2*c)*(2*(j:ℤ)+c) := by
  let l:=2*j+c
  let d:=3*j+2*c
  have hdl : 0<d := by omega
  refine ⟨stair n l d,?_,?_⟩
  · intro p hp
    rw [inGrid] at hp
    have h := hits_nonneg vacant p
    have xx := stairCell n l d p.1
    have yy := stairCell n l d p.2.1
    have zz := stairCell n l d p.2.2
    have h1 : (p.1:ℤ)+p.2.1+p.2.2+1=(n:ℤ) := by omega
    have h2 : 3*(l:ℤ)-d=3*(j:ℤ)+c := by omega
    have h3 : 0<(d:ℤ) := by omega
    by_contra! bad
    have h4 : (stair n l d p.1:ℤ)+stair n l d p.2.1+stair n l d p.2.2 ≤ 3*(l:ℤ)-d := by omega
    linarith only [xx,yy,zz,h3,congrArg ((d:ℤ)*·) h1,mul_le_mul_of_nonneg_left h4 (Int.natCast_nonneg n)]
  · have h := stairBound hn hdl (show 0<l by omega)
    unfold d l at h ⊢
    unfold total
    push_cast at h ⊢
    linarith only [h]

/-- 平面内的真实直线 ax+by=c，法向量非零。 -/
structure AffLine where
  a : ℝ
  b : ℝ
  c : ℝ
  valid : a≠0 ∨ b≠0

def through (L : AffLine) (x y : ℕ) : Prop := L.a*x + L.b*y = L.c

noncomputable def covered (ls : List AffLine) (x y : ℕ) : ℤ :=
  (ls.map fun L => bit (through L x y)).sum

def lineCover (n k : ℕ) (ls : List AffLine) : Prop :=
  ∀ x y : ℕ, x+y<n → (k:ℤ) ≤ covered ls x y

noncomputable def plusLine (x : Ht) (P : ℕ → Prop) (i : ℕ) := x i + (bit (P i)).toNat

lemma plusHeight (x : Ht) (P : ℕ → Prop) (i : ℕ) :
    (plusLine x P i : ℤ)=x i+bit (P i) := by
  unfold plusLine; rw [Int.natCast_add,Int.toNat_of_nonneg (bit_nonneg _)]

lemma plusCost (x : Ht) (P : ℕ → Prop) (n : ℕ)
    (u : ∀ i j, P i → P j → i=j) : cost n (plusLine x P) ≤ cost n x + 1 := by
  simp only [cost,plusHeight,sum_add_distrib]
  have h := oneOf (range n) P (fun p _ q _ a b => u p q a b)
  omega

theorem parse (ls : List AffLine) (n : ℕ) :
    ∃ (B : ℕ) (X Y Z : Ht) (sk : Fin B → Skew),
    total n B X Y Z ≤ (ls.length:ℤ) ∧
    ∀ p ∈ grid n, covered ls p.1 p.2.1 =
      (X p.1:ℤ) + Y p.2.1 + Z p.2.2 + hits B sk p := by
  induction ls with
  | nil =>
    refine ⟨0,fun _ => 0,fun _ => 0,fun _ => 0,vacant,?_⟩
    simp [total,cost,covered,hits]
  | cons L ls ih =>
    obtain ⟨B,X,Y,Z,sk,hc,he⟩ := ih
    have step (p : Pt) (hp : p ∈ grid n) : covered (L::ls) p.1 p.2.1 =
        bit (through L p.1 p.2.1) + ((X p.1:ℤ)+Y p.2.1+Z p.2.2+hits B sk p) := by
      rw [← he p hp]; simp [covered]
    simp only [List.length_cons,Int.natCast_add,Int.natCast_one]
    by_cases ha : L.a=0
    · have h : L.b ≠ 0 := L.valid.resolve_left (not_not.mpr ha)
      let P (y : ℕ) := L.b*y=L.c
      have hu : ∀ i j, P i → P j → i=j := by
        intro i j a b; exact_mod_cast mul_left_cancel₀ h (a.trans b.symm)
      refine ⟨B,X,plusLine Y P,Z,sk,?_,?_⟩
      · unfold total at *; have := plusCost Y P n hu; omega
      intro p hp
      have hh : through L p.1 p.2.1 ↔ P p.2.1 := by simp [through,P,ha]
      rw [step p hp,plusHeight,hh]; omega
    by_cases hb : L.b=0
    · let P (x : ℕ) := L.a*x=L.c
      have hu : ∀ i j, P i → P j → i=j := by
        intro i j a b; exact_mod_cast mul_left_cancel₀ ha (a.trans b.symm)
      refine ⟨B,plusLine X P,Y,Z,sk,?_,?_⟩
      · unfold total at *; have := plusCost X P n hu; omega
      intro p hp
      have hh : through L p.1 p.2.1 ↔ P p.1 := by simp [through,P,hb]
      rw [step p hp,plusHeight,hh]; omega
    by_cases heq : L.a=L.b
    · let P (z : ℕ) := L.a*((n:ℝ)-1-z)=L.c
      have hu : ∀ i j, P i → P j → i=j := by
        intro i j a b
        have h := mul_left_cancel₀ ha (show L.a*((n:ℝ)-1-i)=L.a*((n:ℝ)-1-j) from a.trans b.symm)
        exact_mod_cast (show (i:ℝ)=j by linarith)
      refine ⟨B,X,Y,plusLine Z P,sk,?_,?_⟩
      · unfold total at *; have := plusCost Z P n hu; omega
      intro p hp
      have s : (p.1:ℝ)+p.2.1+p.2.2+1=(n:ℝ) := by exact_mod_cast inGrid.mp hp
      have hh : through L p.1 p.2.1 ↔ P p.2.2 := by
        unfold through P; rw [←heq,←mul_add,show (p.1:ℝ)+p.2.1=(n:ℝ)-1-p.2.2 by linarith]
      rw [step p hp,plusHeight,hh]; omega
    let l : Skew := ⟨L.a,L.b,L.c,ha,hb,heq⟩
    refine ⟨B+1,X,Y,Z,Fin.cons l sk,?_,?_⟩
    · unfold total at *; omega
    intro p hp
    rw [step p hp]
    have e : hits (B+1) (Fin.cons l sk) p = bit (through L p.1 p.2.1) + hits B sk p := by
      unfold hits
      rw [Fin.sum_univ_succ]
      simp only [Fin.cons_zero,Fin.cons_succ]
      rfl
    rw [e]; omega

/-- 无需由使用者先把标准线从输入中分离。 -/
theorem lowerForLines {j c n : ℕ} {ls : List AffLine}
    (hc : c≤2) (hh : 0<j+c) (cov : lineCover n (3*j+c+1) ls) :
    3*(2*(j:ℤ)+c)*(2*(j:ℤ)+c+1)*n ≤
       2*(3*(j:ℤ)+2*c)*(ls.length:ℤ) := by
  obtain ⟨B,X,Y,Z,sk,hcst,he⟩ := parse ls n
  have h : Covers n (3*j+c+1) B X Y Z sk := by
    intro p hp
    rw [←he p hp]
    apply cov
    rw [inGrid] at hp; omega
  exact (triangleLower hc hh h).trans (mul_le_mul_of_nonneg_left hcst (by omega))

noncomputable def copies (f : ℕ → AffLine) (h : Ht) : ℕ → List AffLine
  | 0 => []
  | n+1 => copies f h n ++ List.replicate (h n) (f n)

lemma countCopies (f : ℕ → AffLine) (h : Ht) (n : ℕ) :
    ((copies f h n).length:ℤ) = cost n h := by
  induction n with
  | zero => simp [copies,cost]
  | succ n ih =>
    simp only [copies,List.length_append,List.length_replicate,Int.natCast_add,ih]
    simp [cost,sum_range_succ]

lemma covAppend (l r : List AffLine) (x y : ℕ) :
    covered (l++r) x y=covered l x y + covered r x y := by
  simp [covered]

lemma covNN (l : List AffLine) (x y : ℕ) : 0 ≤ covered l x y := by
  induction l with
  | nil => simp [covered]
  | cons L t ih =>
    have e : covered (L::t) x y = bit (through L x y)+covered t x y := by simp [covered]
    rw [e]; exact add_nonneg (bit_nonneg _) ih

lemma covRep {L : AffLine} {x y : ℕ} (t : ℕ) (h : through L x y) :
    covered (List.replicate t L) x y = (t:ℤ) := by
  induction t with
  | zero => simp [covered]
  | succ t ih =>
    rw [List.replicate_succ]
    unfold covered at *
    rw [List.map_cons,List.sum_cons,ih,bit_t h]; omega

lemma covCopies (f : ℕ → AffLine) (h : Ht) {x y i n : ℕ}
    (hi : i<n) (e : through (f i) x y) :
    (h i:ℤ) ≤ covered (copies f h n) x y := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [copies,covAppend]
    by_cases ht : i=n
    · subst i; rw [covRep _ e]; have := covNN (copies f h n) x y; omega
    · have := ih (by omega)
      have := covNN (List.replicate (h n) (f n)) x y
      omega

lemma realize {n k : ℕ} {X Y Z : Ht} (cov : Covers n k 0 X Y Z vacant) :
    ∃ ls : List AffLine, lineCover n k ls ∧ (ls.length:ℤ) = total n 0 X Y Z := by
  let a (i : ℕ) : AffLine := ⟨1,0,i,.inl one_ne_zero⟩
  let b (i : ℕ) : AffLine := ⟨0,1,i,.inr one_ne_zero⟩
  let c (i : ℕ) : AffLine := ⟨1,1,(n:ℝ)-1-i,.inr one_ne_zero⟩
  refine ⟨copies a X n ++ copies b Y n ++ copies c Z n,?_,?_⟩
  · intro x y hxy
    let z := n-1-x-y
    have e : x+y+z+1=n := by omega
    have h := cov (x,y,z) (inGrid.mpr e)
    simp only [hits,Finset.univ_eq_empty,Finset.sum_empty,add_zero] at h
    rw [covAppend,covAppend]
    have ha := covCopies a X (x:=x) (y:=y) (i:=x) (n:=n) (by omega) (by simp [a,through])
    have hb := covCopies b Y (x:=x) (y:=y) (i:=y) (n:=n) (by omega) (by simp [b,through])
    have hc := covCopies c Z (x:=x) (y:=y) (i:=z) (n:=n) (by omega) (by
      simp [c,through]
      have h' : (x:ℝ)+y+z+1=(n:ℝ) := by exact_mod_cast e
      linarith)
    omega
  · simp [total,countCopies,add_assoc]

theorem upperForLines {j c n : ℕ} (hn : 0<n) (hh : 0<j+c) :
    ∃ ls : List AffLine, lineCover n (3*j+c+1) ls ∧
      2*(3*(j:ℤ)+2*c)*(ls.length:ℤ) <
        3*(2*(j:ℤ)+c)*(2*(j:ℤ)+c+1)*n +
        6*(3*(j:ℤ)+2*c)*(2*(j:ℤ)+c) := by
  obtain ⟨X,hx,h⟩ := triangleUpper hn hh
  obtain ⟨l,hl,hc⟩ := realize hx
  exact ⟨l,hl,by rw [hc]; exact h⟩

theorem exactOne {n : ℕ} :
    (∀ ls : List AffLine, lineCover n 1 ls → n≤ls.length) ∧
    (∃ ls : List AffLine, lineCover n 1 ls ∧ ls.length=n) := by
  constructor
  · intro ls h
    obtain ⟨B,X,Y,Z,sk,hc,he⟩ := parse ls n
    have hh : Covers n 1 B X Y Z sk := by
      intro p hp; rw [←he p hp]; apply h; rw [inGrid] at hp; omega
    have := directOne hh; omega
  · have c : Covers n 1 0 (fun _ => 1) (fun _ => 0) (fun _ => 0) vacant := by
      intro p _; simp [hits]
    obtain ⟨l,hl,h⟩ := realize c
    refine ⟨l,hl,?_⟩
    simpa [total,cost] using h

end TriangleGrid

#print axioms TriangleGrid.lowerForLines
#print axioms TriangleGrid.upperForLines
#print axioms TriangleGrid.exactOne
