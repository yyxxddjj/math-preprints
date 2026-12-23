import TriangleGrid
/-!
# 五、六、七重的精确最优条数

与 TriangleGrid.lean 一起使用。结论以允许重复的任意实系数直线列表为对象。

* exactFive、exactSix、exactSeven 同时证明任何可行列表的长度下界及等长列表的存在。
* 对 n ≥ 2，条数分别由 price5、price6、price7 给出。
* 算术排除使用原始缺口 raw 及 boundary 的严格和单个例外版本。
* 上界由 validProfile 的有限表、joinProfile 和强归纳得到，有限表用 decide 核对。
* 本文件只验证这三个重数，不包含中文笔记中的一般等号判据。
-/

open Finset
set_option autoImplicit false
set_option maxHeartbeats 1500000

namespace TriangleGrid

/- 五重余数。把三组边界约束化成奇偶限制。 -/
lemma k5arith (p t0 t1 t2 d z a b : ℤ)
    (dn : 0≤d) (zn : 0≤z) (p0 : 0≤p)
    (heq : 2=5*p-2*(t0+t1+t2)+4*d+10*z)
    (s0 : t0≤p) (s1 : t1≤p) (s2 : t2≤p)
    (w0 : t0+t1≤p+1) (w1 : t1+t2≤p+1) (w2 : t2+t0≤p+1)
    (e1 : t0-t1=2*a) (e2 : t0-t2=2*b) : False := by
  have hu : d=0 ∧ z=0 ∧ (p=0 ∨ p=2) := by omega
  rcases hu.2.2 with h | h <;> omega

lemma deficitFive {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 5 B X Y Z ls) :
    5*total n B X Y Z ≠ 18*(n:ℤ)+1 := by
  intro bad
  let p := 2*(B:ℤ) - (raw n 5 X Y Z 3 + raw n 5 Y Z X 3 + raw n 5 Z X Y 3)
  let t0 := raw n 5 X Y Z 2 - raw n 5 X Y Z 3
  let t1 := raw n 5 Y Z X 2 - raw n 5 Y Z X 3
  let t2 := raw n 5 Z X Y 2 - raw n 5 Z X Y 3
  let d := level n X 3 + level n Y 3 + level n Z 3
  let z := cost n X + cost n Y + cost n Z - (cap n X 4 + cap n Y 4 + cap n Z 4)
  have dn : 0≤d := add_nonneg (add_nonneg (level_nn ..) (level_nn ..)) (level_nn ..)
  have zn : 0≤z := by unfold z; linarith only [cap_le n X 4,cap_le n Y 4,cap_le n Z 4]
  have heq : 2=5*p-2*(t0+t1+t2)+4*d+10*z := by
    unfold p t0 t1 t2 d z
    unfold total at bad
    norm_num [raw,cap,sum_range_succ]
    linarith only [bad]
  have p0 : 0≤p := by
    have h := boundary cov (show 3<5 by decide) (show 3<5 by decide) (show 3<5 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold p; norm_num at h; linarith only [h]
  have s0 : t0 ≤ p := by
    have h := boundary cov (show 2<5 by decide) (show 3<5 by decide) (show 3<5 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t0 p; norm_num at h; linarith only [h]
  have w0 : t0+t1≤p+1 := by
    have h := boundary cov (show 2<5 by decide) (show 2<5 by decide) (show 3<5 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t0 t1 p; norm_num at h; linarith only [h]
  have s1 : t1 ≤ p := by
    have h := boundary (rotate cov) (show 2<5 by decide) (show 3<5 by decide) (show 3<5 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t1 p; norm_num at h; linarith only [h]
  have w1 : t1+t2≤p+1 := by
    have h := boundary (rotate cov) (show 2<5 by decide) (show 2<5 by decide) (show 3<5 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t1 t2 p; norm_num at h; linarith only [h]
  have even1 : t0-t1=2*(level n X 3 - level n X 2 - level n Y 3 + level n Y 2) := by
    unfold t0 t1
    norm_num [raw,cap,sum_range_succ]; ring
  have s2 : t2 ≤ p := by
    have h := boundary (rotate (rotate cov)) (show 2<5 by decide) (show 3<5 by decide) (show 3<5 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t2 p; norm_num at h; linarith only [h]
  have w2 : t2+t0≤p+1 := by
    have h := boundary (rotate (rotate cov)) (show 2<5 by decide) (show 2<5 by decide) (show 3<5 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t2 t0 p; norm_num at h; linarith only [h]
  have even2 : t0-t2=2*(level n X 3 - level n X 2 - level n Z 3 + level n Z 2) := by
    unfold t0 t2
    norm_num [raw,cap,sum_range_succ]; ring
  exact k5arith p t0 t1 t2 d z _ _ dn zn p0 heq s0 s1 s2 w0 w1 w2 even1 even2

/- 六重余数。先排除两种不相容的模八余数对。 -/
lemma k6pair (x y v i j : ℤ)
    (hx : 0≤x) (hy : 0≤y) (ux : x≤1) (uy : y≤2)
    (py : 0-3*y= -2*v+8*j)
    (px : 1-3*x= -2*v+8*i ∨ (2-3*x= -2*v+8*i ∧ y≤1)) : False := by
  have e : y=0 ∨ y=2 := by
    clear px
    omega
  rcases e with h|h <;> rcases px with h0|h0 <;> interval_cases x <;> omega

lemma k6arith (t0 t1 t2 g0 g1 g2 v d0 d1 d2 : ℤ)
    (s0 : 0≤g0) (s1 : 0≤g1) (s2 : 0≤g2) (gg : g0+g1+g2=2)
    (l0 : 0≤t0) (l1 : 0≤t1) (l2 : 0≤t2)
    (w01 : t1≤g0+1) (w02 : t2≤g0+1)
    (w12 : t2≤g1+1) (w10 : t0≤g1+1)
    (w20 : t0≤g2+1) (w21 : t1≤g2+1)
    (par0 : g0-3*t0= -2*v+8*d0)
    (par1 : g1-3*t1= -2*v+8*d1)
    (par2 : g2-3*t2= -2*v+8*d2) : False := by
  revert par0 par1 par2
  have cs : (g0=2 ∧ g1=0 ∧ g2=0) ∨ (g1=2 ∧ g0=0 ∧ g2=0) ∨ (g2=2 ∧ g0=0 ∧ g1=0) ∨
      (g0=0 ∧ g1=1 ∧ g2=1) ∨ (g1=0 ∧ g0=1 ∧ g2=1) ∨ (g2=0 ∧ g0=1 ∧ g1=1) := by omega
  rcases cs with h|h|h|h|h|h
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t0≤1 := by omega
    have uy : t1≤2 := by omega
    have uy1 : t1≤1 := by omega
    intro par0 par1 par2
    exact k6pair t0 t1 v d0 d1 l0 l1 ux uy par1 (.inr ⟨par0,uy1⟩)
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t1≤1 := by omega
    have uy : t0≤2 := by omega
    have uy1 : t0≤1 := by omega
    intro par0 par1 par2
    exact k6pair t1 t0 v d1 d0 l1 l0 ux uy par0 (.inr ⟨par1,uy1⟩)
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t2≤1 := by omega
    have uy : t0≤2 := by omega
    have uy1 : t0≤1 := by omega
    intro par0 par1 par2
    exact k6pair t2 t0 v d2 d0 l2 l0 ux uy par0 (.inr ⟨par2,uy1⟩)
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t1≤1 := by omega
    have uy : t0≤2 := by omega
    intro par0 par1 par2
    exact k6pair t1 t0 v d1 d0 l1 l0 ux uy par0 (.inl par1)
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t0≤1 := by omega
    have uy : t1≤2 := by omega
    intro par0 par1 par2
    exact k6pair t0 t1 v d0 d1 l0 l1 ux uy par1 (.inl par0)
  · obtain ⟨rfl,rfl,rfl⟩ := h
    have ux : t0≤1 := by omega
    have uy : t2≤2 := by omega
    intro par0 par1 par2
    exact k6pair t0 t2 v d0 d2 l0 l2 ux uy par2 (.inl par0)

lemma deficitSix {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 6 B X Y Z ls) :
    7*total n B X Y Z ≠ 30*(n:ℤ)+1 := by
  intro bad
  let q := 2*(B:ℤ) - (raw n 6 X Y Z 3 + raw n 6 Y Z X 3 + raw n 6 Z X Y 3)
  let p := 2*(B:ℤ) - (raw n 6 X Y Z 4 + raw n 6 Y Z X 4 + raw n 6 Z X Y 4)
  let t0 := raw n 6 X Y Z 3 - raw n 6 X Y Z 4
  let g0 := p - (raw n 6 X Y Z 2) + (raw n 6 X Y Z 4)
  let t1 := raw n 6 Y Z X 3 - raw n 6 Y Z X 4
  let g1 := p - (raw n 6 Y Z X 2) + (raw n 6 Y Z X 4)
  let t2 := raw n 6 Z X Y 3 - raw n 6 Z X Y 4
  let g2 := p - (raw n 6 Z X Y 2) + (raw n 6 Z X Y 4)
  let e := level n X 4 + level n Y 4 + level n Z 4
  let f := cost n X + cost n Y + cost n Z - (cap n X 5 + cap n Y 5 + cap n Z 5)
  have en : 0≤e := add_nonneg (add_nonneg (level_nn ..) (level_nn ..)) (level_nn ..)
  have fn : 0≤f := by unfold f; linarith only [cap_le n X 5,cap_le n Y 5,cap_le n Z 5]
  have q0 : 0≤q := by
    have h := boundary cov (show 3<6 by decide) (show 3<6 by decide) (show 3<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold q; norm_num at h; linarith only [h]
  have heq : 2=4*q+(g0+g1+g2)+10*e+14*f := by
    unfold q g0 g1 g2 p e f
    unfold total at bad
    norm_num [raw,cap,sum_range_succ]
    linarith only [bad]
  have s0 : 0 ≤ g0 := by
    have h := boundary cov (show 2<6 by decide) (show 4<6 by decide) (show 4<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold g0 p; norm_num at h; linarith only [h]
  have s1 : 0 ≤ g1 := by
    have h := boundary (rotate cov) (show 2<6 by decide) (show 4<6 by decide) (show 4<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold g1 p; norm_num at h; linarith only [h]
  have s2 : 0 ≤ g2 := by
    have h := boundary (rotate (rotate cov)) (show 2<6 by decide) (show 4<6 by decide) (show 4<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold g2 p; norm_num at h; linarith only [h]
  have u : q=0 ∧ e=0 ∧ g0+g1+g2=2 := by
    have qn : q=0 := by
      by_contra! h
      have h' : 1≤q := by omega
      linarith only [heq,en,fn,s0,s1,s2,h']
    have ez : e=0 := by
      by_contra! h
      have h' : 1≤e := by omega
      linarith only [heq,q0,fn,s0,s1,s2,h']
    have fz : f=0 := by
      by_contra! h
      have h' : 1≤f := by omega
      linarith only [heq,q0,en,s0,s1,s2,h']
    exact ⟨qn,ez,by linarith only [heq,qn,ez,fz]⟩
  obtain ⟨qq,ee,gg⟩ := u
  
  let v := (n:ℤ) - (level n X 2 + level n Y 2 + level n Z 2) +
    (level n X 3 + level n Y 3 + level n Z 3)
  have ee' : level n X 4=0 ∧ level n Y 4=0 ∧ level n Z 4=0 := by
    have a := level_nn n X 4; have b := level_nn n Y 4; have c := level_nn n Z 4
    unfold e at ee; omega
  have l0 : 0≤t0 := by
    have h := boundary cov (show 4<6 by decide) (show 3<6 by decide) (show 3<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t0; unfold q at qq; norm_num at h; linarith only [qq,h]
  have w01 : t1≤g0+1 := by
    have h := boundary cov (show 2<6 by decide) (show 3<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t1 g0 p; norm_num at h; linarith only [h]
  have w02 : t2≤g0+1 := by
    have h := boundary (rotate (rotate cov)) (show 3<6 by decide) (show 2<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t2 g0 p; norm_num at h; linarith only [h]
  have par0 : g0-3*t0= -2*v+8*level n X 3 := by
    unfold g0 p t0 v
    unfold q at qq
    norm_num [raw,cap,sum_range_succ] at qq ⊢
    linarith only [qq,ee'.1,ee'.2.1,ee'.2.2]
  have l1 : 0≤t1 := by
    have h := boundary (rotate cov) (show 4<6 by decide) (show 3<6 by decide) (show 3<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t1; unfold q at qq; norm_num at h; linarith only [qq,h]
  have w12 : t2≤g1+1 := by
    have h := boundary (rotate cov) (show 2<6 by decide) (show 3<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t2 g1 p; norm_num at h; linarith only [h]
  have w10 : t0≤g1+1 := by
    have h := boundary cov (show 3<6 by decide) (show 2<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t0 g1 p; norm_num at h; linarith only [h]
  have par1 : g1-3*t1= -2*v+8*level n Y 3 := by
    unfold g1 p t1 v
    unfold q at qq
    norm_num [raw,cap,sum_range_succ] at qq ⊢
    linarith only [qq,ee'.1,ee'.2.1,ee'.2.2]
  have l2 : 0≤t2 := by
    have h := boundary (rotate (rotate cov)) (show 4<6 by decide) (show 3<6 by decide) (show 3<6 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold t2; unfold q at qq; norm_num at h; linarith only [qq,h]
  have w20 : t0≤g2+1 := by
    have h := boundary (rotate (rotate cov)) (show 2<6 by decide) (show 3<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t0 g2 p; norm_num at h; linarith only [h]
  have w21 : t1≤g2+1 := by
    have h := boundary (rotate cov) (show 3<6 by decide) (show 2<6 by decide) (show 4<6 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    unfold t1 g2 p; norm_num at h; linarith only [h]
  have par2 : g2-3*t2= -2*v+8*level n Z 3 := by
    unfold g2 p t2 v
    unfold q at qq
    norm_num [raw,cap,sum_range_succ] at qq ⊢
    linarith only [qq,ee'.1,ee'.2.1,ee'.2.2]
  exact k6arith t0 t1 t2 g0 g1 g2 v _ _ _ s0 s1 s2 gg l0 l1 l2 w01 w02 w12 w10 w20 w21 par0 par1 par2

/- 七重余数。先用全局条数排除除十阶外的候选例外。 -/
lemma k7tot (n p t E B A V C : ℤ)
    (hn : (2≤n ∧ n≤5) ∨ n=10 ∨ n=11)
    (hp : 0≤p) (hp' : p≤1) (ht : 0≤t) (hE : 0≤E)
    (hnm : n=E+6*t+p) (hb : 2*p≤B)
    (hs : A+V+C = 3*n-B+9*t+2*p)
    (ha : 11*n-B≤7*A) (hv : 8*n-B≤6*V) (hc : 5*n-B≤5*C) :
    n=10 ∧ p=1 ∧ t=1 ∧ B=2 ∧ A=16 ∧ V=13 ∧ C=10 ∧ E=3 := by
  have h1 : 190*n+103*B≤1890*t+420*p := by linarith
  have h2 : t≤1 := by omega
  have h3 : n=10 ∨ n=11 := by
    rcases hn with h|h
    · have : t=0 := by omega
      exfalso; linarith only [this,h.1,h1,hb,hp']
    · exact h
  have h4 : t=1 ∧ p=1 ∧ 2≤B ∧ B≤3 := by omega
  rcases h3 with h|h <;> omega

lemma k7par (e0 e1 e2 b0 b1 b2 : ℤ) (hE : e0+e1+e2=3)
    (n0 : 0≤e0) (n1 : 0≤e1) (n2 : 0≤e2)
    (v : b0+b1+b2=13)
    (h0 : 21+5*e0≤6*b0) (h1 : 21+5*e1≤6*b1) (h2 : 21+5*e2≤6*b2) :
    False := by
  have E : 21+5*e0=6*b0 := by omega
  have F : 21+5*e1=6*b1 := by omega
  omega

lemma noTail (n : ℕ) (X : Ht) (h : cap n X 5 = cost n X) :
    cap n X 6 = cost n X ∧ cap n X 7 = cost n X := by
  have h6 := cap_le n X 6
  have h7 := cap_le n X 7
  have a := level_nn n X 5; have b := level_nn n X 6
  have e : cap n X 6 = cap n X 5 + level n X 5 := by exact sum_range_succ _ 5
  have f : cap n X 7 = cap n X 6 + level n X 6 := by exact sum_range_succ _ 6
  omega

lemma sevenCoordinates {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 7 B X Y Z ls)
    (bad : total n B X Y Z = 5*(n:ℤ))
    (hy : cap n Y 5=cost n Y) (hz : cap n Z 5=cost n Z) :
    2*(n:ℤ)+cost n X≤7*level n X 0 ∧
    (n:ℤ)+cost n X≤6*level n X 1 ∧
    cost n X≤5*level n X 2 := by
  have a := oneSide cov (show 0<7 by decide)
  have b := oneSide cov (show 1<7 by decide)
  have c := oneSide cov (show 2<7 by decide)
  obtain ⟨hy6,hy7⟩ := noTail n Y hy
  obtain ⟨hz6,hz7⟩ := noTail n Z hz
  norm_num [raw,hy,hz,hy6,hz6,hy7,hz7] at a b c
  unfold total at bad
  exact ⟨by linarith only [a,bad],by linarith only [b,bad],by linarith only [c,bad]⟩

lemma nnLayer (n : ℕ) (X : Ht) : 0 ≤ level n X 3 - level n X 4 := by
  apply sub_nonneg.mpr
  apply sum_le_sum
  intro i _
  split_ifs <;> omega

lemma deficitSeven {n B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew}
    (cov : Covers n 7 B X Y Z ls) (hn : (2≤n ∧ n≤5) ∨ n=10 ∨ n=11) :
    total n B X Y Z ≠ 5*(n:ℤ) := by
  intro bad
  have hsmall : (2≤(n:ℤ) ∧ (n:ℤ)≤5) ∨ (n:ℤ)=10 ∨ (n:ℤ)=11 := by omega
  have hsum : cost n X + cost n Y + cost n Z + B = 5*(n:ℤ) := bad
  let x0 := raw n 7 X Y Z 3
  let y0 := raw n 7 X Y Z 4
  let x1 := raw n 7 Y Z X 3
  let y1 := raw n 7 Y Z X 4
  let x2 := raw n 7 Z X Y 3
  let y2 := raw n 7 Z X Y 4
  let p := 2*(B:ℤ)-(y0+y1+y2)
  have p0 : 0≤p := by
    have h := boundary cov (show 4<7 by decide) (show 4<7 by decide) (show 4<7 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold p y0 y1 y2; norm_num at h; linarith only [h]
  have s0 : x0-y0≤p := by
    have h := boundary cov (show 3<7 by decide) (show 4<7 by decide) (show 4<7 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold x0 p y0 y1 y2; norm_num at h; linarith only [h]
  have s1 : x1-y1≤p := by
    have h := boundary (rotate cov) (show 3<7 by decide) (show 4<7 by decide) (show 4<7 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold x1 p y0 y1 y2; norm_num at h; linarith only [h]
  have s2 : x2-y2≤p := by
    have h := boundary (rotate (rotate cov)) (show 3<7 by decide) (show 4<7 by decide) (show 4<7 by decide) (show 0≤1 by decide) (by decide) (by decide) (by decide)
    unfold x2 p y0 y1 y2; norm_num at h; linarith only [h]
  let loss := (cost n X-cap n X 5)+(cost n Y-cap n Y 5)+(cost n Z-cap n Z 5)
  have eq : (x0-y0)+(x1-y1)+(x2-y2) = 3*p+6*loss := by
    unfold loss p x0 x1 x2 y0 y1 y2
    norm_num [raw,cap,sum_range_succ]
    linarith only [hsum]
  have hc0 := cap_le n X 5
  have hc1 := cap_le n Y 5
  have hc2 := cap_le n Z 5
  have zero : loss=0 := by
    have nn : 0≤loss := by unfold loss; linarith only [hc0,hc1,hc2]
    linarith only [nn,s0,s1,s2,eq]
  rw [zero] at eq
  unfold loss at zero
  have h0 : cap n X 5=cost n X := by linarith only [zero,hc0,hc1,hc2]
  have h1 : cap n Y 5=cost n Y := by linarith only [zero,hc0,hc1,hc2]
  have h2 : cap n Z 5=cost n Z := by linarith only [zero,hc0,hc1,hc2]
  have p1 : p≤1 := by
    have h := boundary cov (show 3<7 by decide) (show 3<7 by decide) (show 4<7 by decide) (show 1≤1 by decide) (by decide) (by decide) (by decide)
    norm_num at h
    have z : x0+x1+y2≤2*(B:ℤ)+1 := h
    have pdef : p=2*(B:ℤ)-(y0+y1+y2) := rfl
    linarith only [z,eq,s2,pdef]
  have pdef : p=2*(B:ℤ)-(y0+y1+y2) := rfl
  have eq0 : x0-y0=p := by linarith only [s0,s1,s2,eq]
  have xn0 : x0≤(B:ℤ) := oneSide cov (show 3<7 by decide)
  have a0 := level_nn n X 4
  have low0 := sevenCoordinates cov bad h1 h2
  have eq1 : x1-y1=p := by linarith only [s0,s1,s2,eq]
  have xn1 : x1≤(B:ℤ) := oneSide (rotate cov) (show 3<7 by decide)
  have a1 := level_nn n Y 4
  have low1 := sevenCoordinates (rotate cov) (by unfold total;linarith only [hsum]) h2 h0
  have eq2 : x2-y2=p := by linarith only [s0,s1,s2,eq]
  have xn2 : x2≤(B:ℤ) := oneSide (rotate (rotate cov)) (show 3<7 by decide)
  have a2 := level_nn n Z 4
  have low2 := sevenCoordinates (rotate (rotate cov)) (by unfold total;linarith only [hsum]) h0 h1
  have bb : 2*p≤(B:ℤ) := by linarith only [eq0,eq1,eq2,xn0,xn1,xn2,pdef]
  let A := level n X 0 + level n Y 0 + level n Z 0
  let V := level n X 1 + level n Y 1 + level n Z 1
  let C := level n X 2 + level n Y 2 + level n Z 2
  let D := level n X 3 + level n Y 3 + level n Z 3
  let E := level n X 4 + level n Y 4 + level n Z 4
  have v0 : p=(n:ℤ)-D-3*(level n X 3-level n X 4) := by
    unfold D
    unfold x0 y0 at eq0
    norm_num [raw,cap,sum_range_succ] at eq0
    linarith only [eq0]
  have v1 : p=(n:ℤ)-D-3*(level n Y 3-level n Y 4) := by
    unfold D
    unfold x1 y1 at eq1
    norm_num [raw,cap,sum_range_succ] at eq1
    linarith only [eq1]
  have v2 : p=(n:ℤ)-D-3*(level n Z 3-level n Z 4) := by
    unfold D
    unfold x2 y2 at eq2
    norm_num [raw,cap,sum_range_succ] at eq2
    linarith only [eq2]
  let t := level n X 3-level n X 4
  have tnn : 0≤t := by
    exact nnLayer n X
  have enn : 0≤E := add_nonneg (add_nonneg a0 a1) a2
  have nt : (n:ℤ)=E+6*t+p := by
    unfold D at v0 v1 v2
    unfold t E
    linarith only [v0,v1,v2]
  have ha : 11*(n:ℤ)-B≤7*A := by
    unfold A; linarith only [low0.1,low1.1,low2.1,hsum]
  have hv : 8*(n:ℤ)-B≤6*V := by
    unfold V; linarith only [low0.2.1,low1.2.1,low2.2.1,hsum]
  have hc : 5*(n:ℤ)-B≤5*C := by
    unfold C; linarith only [low0.2.2,low1.2.2,low2.2.2,hsum]
  norm_num [cap,sum_range_succ] at h0 h1 h2
  have hs : A+V+C=3*(n:ℤ)-B+9*t+2*p := by
    unfold t E at nt
    unfold A V C t
    unfold D at v0
    linarith only [nt,v0,hsum,h0,h1,h2]
  obtain ⟨N,P,T,bb',a',b',c',e'⟩ := k7tot n p t E B A V C hsmall p0 p1 tnn enn nt bb hs ha hv hc
  unfold A at a'; unfold V at b'; unfold C at c'; unfold t at T
  have lb0 : 21+5*level n X 4 ≤ 6*level n X 1 := by
    have y : y0=1 := by linarith only [P,bb',xn0,xn1,xn2,pdef,eq0,eq1,eq2]
    unfold y0 at y
    norm_num [raw,cap,sum_range_succ] at y
    have hv0 : level n X 3 - level n X 4=1 := by linarith only [T,v0,v0]
    linarith only [hv0,low0.2.1,N,y,a',b',c',h0]
  have lb1 : 21+5*level n Y 4 ≤ 6*level n Y 1 := by
    have y : y1=1 := by linarith only [P,bb',xn0,xn1,xn2,pdef,eq0,eq1,eq2]
    unfold y1 at y
    norm_num [raw,cap,sum_range_succ] at y
    have hv1 : level n Y 3 - level n Y 4=1 := by linarith only [T,v0,v1]
    linarith only [hv1,low1.2.1,N,y,a',b',c',h1]
  have lb2 : 21+5*level n Z 4 ≤ 6*level n Z 1 := by
    have y : y2=1 := by linarith only [P,bb',xn0,xn1,xn2,pdef,eq0,eq1,eq2]
    unfold y2 at y
    norm_num [raw,cap,sum_range_succ] at y
    have hv2 : level n Z 3 - level n Z 4=1 := by linarith only [T,v0,v2]
    linarith only [hv2,low2.2.1,N,y,a',b',c',h2]
  exact k7par _ _ _ _ _ _ e' a0 a1 a2 b' lb0 lb1 lb2

/- 非负整数轮廓给出三族标准直线的显式构造。 -/
def validProfile (n k : ℕ) (X Y Z : Ht) : Prop :=
  ∀ a b c : Fin k, a.val+b.val+c.val<k → n≤X a.val+Y b.val+Z c.val

def supports (n k : ℕ) (N : ℤ) : Prop :=
  ∃ X Y Z : Ht, validProfile n k X Y Z ∧ cost k X+cost k Y+cost k Z=N

def pack (k : ℕ) (X : Ht) (i : ℕ) : ℕ :=
  ((range k).filter (fun a => i<X a)).card

lemma packBound (n k : ℕ) (X : Ht) : cost n (pack k X) ≤ cost k X := by
  have eq : ∀ i : ℕ, (pack k X i:ℤ)= ∑ a ∈ range k, if i<X a then (1:ℤ) else 0 := by
    intro i; rw [sum_boole]; rfl
  unfold cost
  simp only [eq]
  rw [sum_comm]
  apply sum_le_sum
  intro a ha
  rw [sum_boole]
  have incl : ((range n).filter (fun i => i<X a)) ⊆ range (X a) := by
    intro i hi; rw [mem_filter] at hi; exact mem_range.mpr hi.2
  have h := card_le_card incl
  rw [card_range] at h; omega

lemma missingIndex (k : ℕ) (X : Ht) (i : ℕ) (h : pack k X i<k) :
    ∃ a : Fin k, a.val≤pack k X i ∧ X a.val ≤ i := by
  by_contra! bad
  have sub : range (pack k X i+1) ⊆ ((range k).filter (fun a => i<X a)) := by
    intro a ha
    rw [mem_range] at ha
    have h0 : a<k := by omega
    exact mem_filter.mpr ⟨mem_range.mpr h0,bad ⟨a,h0⟩ (by simp;omega)⟩
  have w := card_le_card sub
  rw [card_range] at w
  change pack k X i + 1 ≤ pack k X i at w
  omega

lemma profileToList {n k : ℕ} {N : ℤ} (p : supports n k N) :
    ∃ l : List AffLine, lineCover n k l ∧ (l.length:ℤ)≤N := by
  obtain ⟨X,Y,Z,h,e⟩ := p
  have c : Covers n k 0 (pack k X) (pack k Y) (pack k Z) vacant := by
    intro q hq
    have pos := hits_nonneg vacant q
    by_contra! bad
    obtain ⟨a,ha,a'⟩ := missingIndex k X q.1 (by omega)
    obtain ⟨b,hb,b'⟩ := missingIndex k Y q.2.1 (by omega)
    obtain ⟨c',hc,c''⟩ := missingIndex k Z q.2.2 (by omega)
    have l := h a b c' (by omega)
    rw [inGrid] at hq; omega
  obtain ⟨l,hl,hc⟩ := realize c
  refine ⟨l,hl,?_⟩
  rw [hc]
  unfold total
  rw [Int.natCast_zero,add_zero]
  linarith only [e,packBound n k X,packBound n k Y,packBound n k Z]

lemma joinProfile {n m k : ℕ} {N M : ℤ} (a : supports n k N) (b : supports m k M) :
    supports (n+m) k (N+M) := by
  obtain ⟨X,Y,Z,h,e⟩ := a
  obtain ⟨U,V,W,h',e'⟩ := b
  refine ⟨fun i => X i+U i, fun i => Y i+V i, fun i => Z i+W i, ?_,?_⟩
  · intro i j l d
    have ha := h i j l d
    have hb := h' i j l d
    dsimp only
    omega
  · simp only [cost,Int.natCast_add,sum_add_distrib] at e e' ⊢
    linarith only [e,e']

def row (A : List ℕ) : Ht := fun i => (A[i]?).getD 0

/- 有限构造表。每串整数给出一个方向从第一层起的长度。 -/
lemma pp5_2 : supports 2 5 8 := by
  refine ⟨row [1,1,1],row [1,1],row [1,1,1],?_,?_⟩
  · unfold validProfile; decide
  · decide

/- 以下分别为五重、六重、七重的精确值。 -/
def price5 (n : ℕ) : ℕ := (18*n+4)/5 + if n%5=3 then 1 else 0
def price6 (n : ℕ) : ℕ := (30*n+6)/7 + if n%7=3 then 1 else 0
def price7 (n : ℕ) : ℕ := 5*n + if n≤5 ∨ n=10 ∨ n=11 then 1 else 0

lemma pp5_3 : supports 3 5 12 := by
  refine ⟨row [2, 1, 1],row [2, 1, 1],row [2, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp5_4 : supports 4 5 15 := by
  refine ⟨row [2, 2, 1],row [2, 2, 1],row [2, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp5_5 : supports 5 5 18 := by
  refine ⟨row [3, 2, 1],row [3, 2, 1],row [3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp5_6 : supports 6 5 22 := by
  refine ⟨row [4, 3, 2, 1],row [3, 2, 1],row [3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_2 : supports 2 6 9 := by
  refine ⟨row [1, 1, 1],row [1, 1, 1],row [1, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_3 : supports 3 6 14 := by
  refine ⟨row [2, 1, 1],row [2, 1, 1],row [2, 2, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_4 : supports 4 6 18 := by
  refine ⟨row [2, 2, 1, 1],row [2, 2, 1, 1],row [2, 2, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_5 : supports 5 6 22 := by
  refine ⟨row [4, 3, 2, 1],row [3, 2, 1],row [3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_6 : supports 6 6 26 := by
  refine ⟨row [4, 3, 2, 1],row [4, 3, 2, 1],row [3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_7 : supports 7 6 30 := by
  refine ⟨row [4, 3, 2, 1],row [4, 3, 2, 1],row [4, 3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp6_8 : supports 8 6 35 := by
  refine ⟨row [5, 4, 3, 2, 1],row [4, 3, 2, 1],row [4, 3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_2 : supports 2 7 11 := by
  refine ⟨row [1, 1, 1],row [1, 1, 1, 1],row [1, 1, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_3 : supports 3 7 16 := by
  refine ⟨row [2, 2, 1, 1],row [2, 1, 1],row [2, 2, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_4 : supports 4 7 21 := by
  refine ⟨row [3, 2, 2, 1, 1],row [2, 2, 1, 1],row [2, 2, 1, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_5 : supports 5 7 26 := by
  refine ⟨row [3, 3, 2, 1, 1],row [3, 2, 2, 1],row [3, 2, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_6 : supports 6 7 30 := by
  refine ⟨row [4, 3, 2, 1, 0],row [4, 3, 2, 1, 0],row [4, 3, 2, 1, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_7 : supports 7 7 35 := by
  refine ⟨row [5, 4, 3, 2, 1],row [4, 3, 2, 1, 0],row [4, 3, 2, 1, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_8 : supports 8 7 40 := by
  refine ⟨row [5, 4, 3, 2, 1],row [5, 4, 3, 2, 1],row [4, 3, 2, 1, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_9 : supports 9 7 45 := by
  refine ⟨row [5, 4, 3, 2, 1],row [5, 4, 3, 2, 1],row [5, 4, 3, 2, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_12 : supports 12 7 60 := by
  refine ⟨row [8, 6, 4, 2, 0],row [8, 6, 4, 2, 0],row [8, 6, 4, 2, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_13 : supports 13 7 65 := by
  refine ⟨row [9, 7, 5, 3, 1],row [8, 6, 4, 2, 0],row [8, 6, 4, 2, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_14 : supports 14 7 70 := by
  refine ⟨row [10, 8, 6, 4, 2],row [8, 6, 4, 2, 0],row [8, 6, 4, 2, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_15 : supports 15 7 75 := by
  refine ⟨row [10, 8, 6, 4, 2],row [9, 7, 5, 3, 1],row [8, 6, 4, 2, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_16 : supports 16 7 80 := by
  refine ⟨row [10, 8, 6, 4, 2],row [10, 8, 6, 4, 2],row [8, 6, 4, 2, 0],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_17 : supports 17 7 85 := by
  refine ⟨row [10, 8, 6, 4, 2],row [10, 8, 6, 4, 2],row [9, 7, 5, 3, 1],?_,?_⟩
  · unfold validProfile; decide
  · decide

lemma pp7_10 : supports 10 7 51 := joinProfile pp7_4 pp7_6
lemma pp7_11 : supports 11 7 56 := joinProfile pp7_5 pp7_6

theorem profile5 {n : ℕ} (hn : 2≤n) : supports n 5 (price5 n) := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases z : n≤6
    · interval_cases n
      · exact pp5_2
      · exact pp5_3
      · exact pp5_4
      · exact pp5_5
      · exact pp5_6
    · have h := joinProfile (ih (n-5) (by omega) (by omega)) pp5_5
      have e : (price5 (n-5):ℤ) + 18=(price5 n:ℤ) := by
        unfold price5
        split_ifs <;> omega
      rw [e,show n-5+5=n by omega] at h
      exact h

theorem profile6 {n : ℕ} (hn : 2≤n) : supports n 6 (price6 n) := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases z : n≤8
    · interval_cases n
      · exact pp6_2
      · exact pp6_3
      · exact pp6_4
      · exact pp6_5
      · exact pp6_6
      · exact pp6_7
      · exact pp6_8
    · have h := joinProfile (ih (n-7) (by omega) (by omega)) pp6_7
      have e : (price6 (n-7):ℤ) + 30=(price6 n:ℤ) := by
        unfold price6
        split_ifs <;> omega
      rw [e,show n-7+7=n by omega] at h
      exact h

theorem profile7 {n : ℕ} (hn : 2≤n) : supports n 7 (price7 n) := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases z : n≤17
    · interval_cases n
      · exact pp7_2
      · exact pp7_3
      · exact pp7_4
      · exact pp7_5
      · exact pp7_6
      · exact pp7_7
      · exact pp7_8
      · exact pp7_9
      · exact pp7_10
      · exact pp7_11
      · exact pp7_12
      · exact pp7_13
      · exact pp7_14
      · exact pp7_15
      · exact pp7_16
      · exact pp7_17
    · have h := joinProfile (ih (n-6) (by omega) (by omega)) pp7_6
      have e : (price7 (n-6):ℤ) + 30=(price7 n:ℤ) := by
        unfold price7
        split_ifs <;> omega
      rw [e,show n-6+6=n by omega] at h
      exact h

/- 同一命题包含下界与达到该下界的实直线族。 -/
def exactNumber (n k N : ℕ) : Prop :=
  (∀ l : List AffLine, lineCover n k l → N ≤ l.length) ∧
    ∃ l : List AffLine, lineCover n k l ∧ l.length=N

lemma matchingBounds {n k N : ℕ}
    (hp : supports n k N)
    (lo : ∀ {B : ℕ} {X Y Z : Ht} {ls : Fin B → Skew},
      Covers n k B X Y Z ls → (N:ℤ)≤total n B X Y Z) :
    exactNumber n k N := by
  have h : ∀ l : List AffLine, lineCover n k l → N ≤ l.length := by
    intro l hl
    obtain ⟨B,X,Y,Z,sk,c,e⟩ := parse l n
    have cov : Covers n k B X Y Z sk := by
      intro p hp
      rw [← e p hp]
      apply hl
      rw [inGrid] at hp; omega
    exact_mod_cast (lo cov).trans c
  obtain ⟨l,hl,e⟩ := profileToList hp
  exact ⟨h,l,hl,by have := h l hl; omega⟩

theorem exactFive {n : ℕ} (hn : 2≤n) : exactNumber n 5 (price5 n) := by
  apply matchingBounds (profile5 hn)
  intro B X Y Z l cov
  have a := directFive cov
  have b := deficitFive cov
  unfold price5; split <;> omega

theorem exactSix {n : ℕ} (hn : 2≤n) : exactNumber n 6 (price6 n) := by
  apply matchingBounds (profile6 hn)
  intro B X Y Z l cov
  have a := triangleLower (j:=1) (c:=2) (by decide) (by decide) cov
  norm_num at a
  have b := deficitSix cov
  unfold price6; split <;> omega

theorem exactSeven {n : ℕ} (hn : 2≤n) : exactNumber n 7 (price7 n) := by
  apply matchingBounds (profile7 hn)
  intro B X Y Z l cov
  have a := triangleLower (j:=2) (c:=0) (by decide) (by decide) cov
  norm_num at a
  unfold price7
  split
  · have b := deficitSeven cov (by omega); omega
  · omega

end TriangleGrid

#print axioms TriangleGrid.exactFive
#print axioms TriangleGrid.exactSix
#print axioms TriangleGrid.exactSeven
