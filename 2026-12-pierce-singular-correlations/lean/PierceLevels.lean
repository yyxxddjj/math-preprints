import Init
/-! Finite reference-curve comparisons, orders 5 through 100, using integer moments. -/
namespace PierceLevels
set_option maxRecDepth 30000
set_option maxHeartbeats 6000000

def moments (n : Nat) : Nat → Int
| 0 => 1
| k+1 => (n:Int)^(k+1) - ((k:Int)+1)*moments n k

def R (n j : Nat) : Rat :=
  (((n:Int)-1)^j * moments n (n-j) : Int) / (moments n n : Rat)

def test (n : Nat) : Bool :=
  let k : Rat := n
  let y : Rat := 1/k
  let b := k*(1-R n 1)
  let a := (k-1)/(k-2)
  let e := (k-1)/(k-3)
  let D₁ := (k-1)*a*(R n 1-R n 2)
  let D₂ := (k-2)*e*(R n 2-R n 3)
  let base := decide (0<moments n n ∧
    0<k*(2*b-1) ∧ k*(2*b-1)<1 ∧ b<3/5 ∧
    R n 2=1-y ∧ D₁=(1-y)^2*(1-b)/(1-2*y) ∧ D₂=(1-y)^2*(b-(1+b)*y)/(1-3*y))
  if n<9 then base else
    let S₁ := (k-1)*(k-2)*a^2*(R n 1 - 2*R n 2 + R n 3)
    let T₁ := (k-1)*(k-2)*(k-3)*a^3*(R n 1 - 3*R n 2 + 3*R n 3 - R n 4)
    let S₂ := (k-2)*(k-3)*e^2*(R n 2 - 2*R n 3 + R n 4)
    let T₂ := (k-2)*(k-3)*(k-4)*e^3*(R n 2 - 3*R n 3 + 3*R n 4 - R n 5)
    let c := k*(k*(2*b-1)-1/2)
    let h := max (229/1000) (1/4-42*y/100)
    base && decide (35/100<c ∧ c<41/100 ∧ S₁/2>235/1000 ∧ T₁>0 ∧
      S₂/2+T₂*(2/(k-1)-4/(k-4))/6>h ∧ S₂/2+T₂*(2/(k-1))/6>h)

theorem reference : ((List.range 96).all fun j => test (j+5)) = true := by decide +kernel
end PierceLevels
#print axioms PierceLevels.reference
