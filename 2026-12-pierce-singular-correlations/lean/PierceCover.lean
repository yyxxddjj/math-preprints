import Init
/-! Closed rational comparisons for the rectangle cover. The analytic justification is in the paper. -/
namespace PierceCover
set_option maxRecDepth 25000
set_option maxHeartbeats 6000000

def h (y M : Rat) : Rat :=
  let l := M-1
  (740-75*l+205*l*l-y*(180+20*l+1460*l*l))/1000

def limit (a b z : Rat) : Rat :=
  let B := 1/2 + 41*b/100
  let lo := 1+z-2*z*b-(1-a)*B
  (B-(1-z)*lo/((1-2*a)*(1-z*a))-
    47*(1-z)^2/(100*(1-a)^2*(1-z*a)^2))/z

/-- Sign checks for X > sqrt(Y) + sqrt(Z * (u + sqrt(V))). -/
def separate (X Y Z u V : Rat) : Bool :=
  let D := X^2 + Y - Z*u
  let G := D^2 - 4*X^2*Y - Z^2*V
  decide (0<X ∧ 0≤Y ∧ 0≤Z ∧ 0<u ∧ 0≤V ∧ Y<X^2 ∧ 0<D ∧ 0<G ∧ 16*X^2*Y*Z^2*V<G^2)

def pass (a b L R : Rat) : Bool :=
  let z := max (h a L) (h a R)
  let v := limit a b z
  let A := min v (1/2+41*b/100)
  let w := (1+A*b)*b*R
  let X := 1-A/((1+A*a)*L)-w/(1-w)
  let Y := (1+A*b)*(1-a*L)*w/(2*(1-w)^2)
  let Z := (1-3*a)*A*2/((1+A*a)*(1-b*R))
  let V := b*(A+R-1+A*b*(R-1))/((1-b)*(1-w))
  decide (0<z ∧ z<1 ∧ 0<1+z-2*z*b-(1-a)*(1/2+41*b/100)) &&
    (decide (2*v<z*(L-1)) ||
     (decide (0≤A ∧ w<1) && separate X Y Z (1/(1-b)) V))

def cover : Nat → Bool → Rat → Rat → Rat → Rat → Bool
 | 0,_,a,b,L,R => pass a b L R
 | k+1,o,a,b,L,R =>
   pass a b L R ||
   if o then
     (cover k false a b L ((L+R)/2) && cover k false a b ((L+R)/2) R)
   else
     (cover k true a ((a+b)/2) L R && cover k true ((a+b)/2) b L R)

theorem checked : cover 16 true 0 (1/9) 1 2 = true := by decide +kernel

def curve (k : Nat) (t : Rat) : Nat → Rat
| 0 => 1
| j+1 => (1+t/((k:Rat)-1))^(j+1) -
    ((j:Rat)+1)*t/((k:Rat)-1)*curve k t j

def smallPrice (n : Nat) (m : Rat) : Rat :=
  let y : Rat := 1/n
  let z := 1-m*y/(1-m*y)
  (2*(1-curve (n-1) z (n-1)/curve n 1 n)/(m*y)-1)/y

def testSmall (n : Nat) : Bool :=
  let y : Rat := 1/n
  let h : Rat := 18/25
  let K : Rat := if n==5 then 3/2 else 7/4
  let z := 1-(K-1)/((n:Rat)-1)
  let a := smallPrice n h
  let R := (2*a+h)/(h+a*y)
  let b := (1+a*y)/2
  let w := 2*b*y*R
  let X := 1-a/(2*b)-w/(1-w)
  let Y := b*(1-y)*w/(1-w)^2
  let Z := (1-3*y)*a/(b*(1-y*R))
  let V := 2*b/(1-w)-1/(1-y)
  decide (0<z ∧ z<1 ∧ smallPrice n z/z*(2-y*(K+h))<K-1 ∧
    1-4*y*K+2*y^2*K^2/(1-y)>0) &&
    (decide (a<0) || (decide (0≤a ∧ a<84/1000 ∧ 1≤R ∧ 4*y*R<1 ∧ w<1) &&
    separate X Y Z (1/(1-y)) V))

theorem smallGate : ([5,6,7,8].all testSmall) = true := by decide +kernel

end PierceCover
#print axioms PierceCover.checked
#print axioms PierceCover.smallGate
