import Init

/-! Local algebra for the two squares. Positions start at zero.
    det4 is the cofactor expansion after the bipartite change of phase.
    See the paper for the graph interpretation and the insertion bijection. -/
open Lean.Grind Std
namespace TwoSquares
set_option maxHeartbeats 4000000
set_option maxRecDepth 100000

def shift (p i : Nat) := if i < p then i else i+1

theorem shift_order (p i j : Nat) : shift p i < shift p j ↔ i < j := by
  unfold shift
  split <;> split <;> omega

theorem shift_skips (p i : Nat) : shift p i ≠ p := by
  unfold shift
  split <;> omega

theorem shift_inverse (p k : Nat) (h : k ≠ p) :
    ∃ i, shift p i = k ∧ ∀ j, shift p j = k → j = i := by
  refine ⟨if k < p then k else k-1, ?_, ?_⟩
  · unfold shift
    split <;> first | omega | (split <;> omega)
  · intro j hj
    unfold shift at hj
    split <;> split at hj <;> omega

def inside (a c u : Nat) := decide (a < u ∧ u < c)

def cut (a c i j : Nat) :=
  xor (inside (shift i a) (shift i c) i)
    (inside (shift j (shift i a)) (shift j (shift i c)) j)

def first (i j : Nat) := cut 0 2 i j
def second (i j k l : Nat) :=
  cut (shift j (shift i 1)) (shift j (shift i 3)) k l

variable {R : Type} [CommRing R]

def det3 (a b c d e f g h i : R) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def det4 (x p q r s : R) :=
  x * det3 x (-q) 0 (-q) x r 0 r x -
  p * det3 p (-q) 0 0 x r (-s) r x +
  s * det3 p x (-q) 0 (-q) x (-s) 0 r

theorem detIdentity (x p q r s : R) :
    det4 x p q r s = x^4-x^2*(p^2+q^2+r^2+s^2)+(p*r-q*s)^2 := by
  unfold det4 det3
  grind

def sign (x y : Nat) (R : Type) [CommRing R] : R :=
  if x < y then 1 else -1

theorem sign_cycle (a c i : Nat) (ha : a < c) (_hi : a ≠ i) (_hc : c ≠ i) :
    sign a i R * sign i c R = if inside a c i then (1:R) else -1 := by
  unfold sign inside
  simp
  split <;> split <;> split <;> first | omega | grind

theorem sign_sq (a b : Nat) : (sign a b R)^2 = 1 := by
  unfold sign
  split <;> grind

theorem constant (p q r s : R) (h₁ : p^2=1) (h₂ : q^2=1) (h₃ : r^2=1) (h₄ : s^2=1) :
    (p*r-q*s)^2=2-2*(p*q)*(r*s) := by
  have hp : (p*r-q*s)^2=p^2*r^2+q^2*s^2-2*(p*q)*(r*s) := by grind
  rw [hp,h₁,h₂,h₃,h₄]
  grind


theorem shift_inside (p a c i : Nat) :
    inside (shift p a) (shift p c) (shift p i) = inside a c i := by
  simp [inside,shift_order]

theorem sign_rev (a b : Nat) (h : a ≠ b) : sign b a R = -sign a b R := by
  unfold sign
  split <;> split <;> first | omega | grind

theorem oneCycle (a c i j : Nat) (ha : a < c)
    (hu : a ≠ i) (hv : c ≠ i) (hs : a ≠ j) (ht : c ≠ j) (x : R) :
    det4 x (sign a i R) (sign i c R) (sign c j R) (sign j a R) =
    (x^4-4*x^2) + (if xor (inside a c i) (inside a c j) then 4 else 0) := by
  rw [detIdentity, constant _ _ _ _ (sign_sq a i) (sign_sq i c) (sign_sq c j) (sign_sq j a)]
  simp only [sign_sq]
  have e := sign_cycle (R:=R) a c i ha hu hv
  have m := sign_cycle (R:=R) a c j ha hs ht
  have f := sign_rev (R:=R) j c (Ne.symm ht)
  have g := sign_rev (R:=R) a j hs
  cases i₁ : inside a c i <;> cases i₂ : inside a c j <;>
    simp [i₁,i₂] at e m ⊢ <;> grind


/-- Insert u, v, s and t in this order into a < b < c < d. -/
def casesList : List (Bool × Bool) :=
  (List.range 5).flatMap fun i =>
  (List.range 6).flatMap fun j =>
  (List.range 7).flatMap fun k =>
  (List.range 8).map fun l => (first i j, second i j k l)

theorem cardAll : casesList.length = 1680 := by decide +kernel
theorem cnt00 : casesList.count (false,false) = 608 := by decide +kernel
theorem cnt01 : casesList.count (false,true) = 400 := by decide +kernel
theorem cnt10 : casesList.count (true,false) = 400 := by decide +kernel
theorem cnt11 : casesList.count (true,true) = 272 := by decide +kernel

def term (w : R) (p : Bool × Bool) :=
  (w + if p.1 then 4 else 0)*(w + if p.2 then 4 else 0)


def atInsertion (x : R) (a c i j : Nat) :=
  let aa := shift j (shift i a)
  let cc := shift j (shift i c)
  let uu := shift j i
  det4 x (sign aa uu R) (sign uu cc R) (sign cc j R) (sign j aa R)

theorem insert_eval (x : R) (a c i j : Nat) (h : a<c) :
    atInsertion x a c i j =
      x^4-4*x^2 + (if cut a c i j then 4 else 0) := by
  have inj (p w y : Nat) (hh : w ≠ y) : shift p w ≠ shift p y := by
    unfold shift
    split <;> split <;> omega
  have step := oneCycle (shift j (shift i a)) (shift j (shift i c)) (shift j i) j
    ((shift_order _ _ _).mpr ((shift_order _ _ _).mpr h))
    (inj _ _ _ (shift_skips _ _)) (inj _ _ _ (shift_skips _ _))
    (shift_skips _ _) (shift_skips _ _) x
  rw [shift_inside] at step
  exact step

theorem two_cycles (x : R) (i j k l : Nat) :
    atInsertion x 0 2 i j *
      atInsertion x (shift j (shift i 1)) (shift j (shift i 3)) k l =
      term (x^4-4*x^2) (first i j, second i j k l) := by
  rw [insert_eval _ _ _ _ _ (by decide),
    insert_eval _ _ _ _ _ ((shift_order _ _ _).mpr ((shift_order _ _ _).mpr (by decide)))]
  rfl

def addAll (w : R) : List (Bool × Bool) → R
 | [] => 0
 | p::L => term w p + addAll w L

attribute [local instance] Lean.Grind.Semiring.natCast
theorem collected (w : R) (L : List (Bool × Bool)) :
    addAll w L =
      (L.count (false,false):R)*w*w + (L.count (false,true):R)*w*(w+4) +
      (L.count (true,false):R)*(w+4)*w + (L.count (true,true):R)*(w+4)*(w+4) := by
  induction L with
  | nil => simp [addAll] <;> grind
  | cons p L ih =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;>
      simp [addAll,term,ih,Semiring.natCast_add] <;> grind

def total (w : R) :=
  608*w*w + 400*w*(w+4) + 400*(w+4)*w + 272*(w+4)*(w+4)

theorem squareIdentity (w : R) : 5*total w = 336*(5*w+8)^2 + 256 := by
  unfold total
  grind

variable [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]
theorem noRoot (w : R) : 0 < total w := by
  have e := squareIdentity w
  have t : 0 ≤ (5*w+8)^2 := OrderedRing.sq_nonneg
  grind


theorem strictCounterexample (x : R) :
    0 < addAll (x^4-4*x^2) casesList := by
  rw [collected, cnt00,cnt01,cnt10,cnt11]
  have t := noRoot (x^4-4*x^2)
  unfold total at t
  grind

end TwoSquares
#print axioms TwoSquares.shift_inverse
#print axioms TwoSquares.oneCycle
#print axioms TwoSquares.cardAll
#print axioms TwoSquares.strictCounterexample
#print axioms TwoSquares.two_cycles
#print axioms TwoSquares.cnt00
#print axioms TwoSquares.cnt01
#print axioms TwoSquares.cnt10
#print axioms TwoSquares.cnt11
