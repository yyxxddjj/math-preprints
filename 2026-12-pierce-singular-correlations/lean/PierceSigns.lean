import Init
/-! Packed integer checks. Each variable is (a+b*t)/(c*(1+t)). The numerator, a coefficient norm bound, the denominator and four degree bounds are propagated together. See the accompanying notes for the interpretation of these finite tests. -/
namespace PierceSigns
set_option maxHeartbeats 10000000
set_option maxRecDepth 30000

structure Box where
  bits : Nat
  ny : Nat
  nm : Nat
  nq : Nat
  nv : Nat

def Box.stride (b : Box) (i : Nat) : Nat :=
  match i with
  | 0 => b.bits
  | 1 => b.bits*b.ny
  | 2 => b.bits*b.ny*b.nm
  | _ => b.bits*b.ny*b.nm*b.nq
structure Num where
  x : Int
  norm : Nat
  den : Nat
  y : Nat
  m : Nat
  q : Nat
  v : Nat

def e (b : Box) (i : Nat) : Nat := 1 <<< (b.stride i)
def one (b : Box) (i k : Nat) : Nat := if k==0 then 1 else (1+e b i)^k

def Num.lift (p : Num) (b : Box) (d y m q v : Nat) : Int × Nat :=
  let i := y-p.y
  let j := m-p.m
  let k := q-p.q
  let l := v-p.v
  let f := one b 0 i * one b 1 j * one b 2 k * one b 3 l
  (p.x * (d : Int) * (f : Int), p.norm*d*(1 <<< (i+j+k+l)))

def plus (b : Box) (p r : Num) : Num :=
  if p.norm == 0 then r else if r.norm == 0 then p else
  let y := max p.y r.y
  let m := max p.m r.m
  let q := max p.q r.q
  let v := max p.v r.v
  let g := Nat.gcd p.den r.den
  let (x,h) := p.lift b (r.den/g) y m q v
  let (z,k) := r.lift b (p.den/g) y m q v
  ⟨x+z,h+k,p.den*(r.den/g),y,m,q,v⟩

def times (p q : Num) : Num :=
  ⟨p.x*q.x,p.norm*q.norm,p.den*q.den,p.y+q.y,p.m+q.m,p.q+q.q,p.v+q.v⟩

structure P where
  get : Box → Num

def rat (a c : Nat) : P := ⟨fun _ => ⟨a,a,c,0,0,0,0⟩⟩
def variableAt (i a b c : Nat) : P := ⟨fun t =>
  ⟨Int.ofNat (a+b*e t i), a+b,c,
    if i==0 then 1 else 0,if i==1 then 1 else 0,if i==2 then 1 else 0,if i==3 then 1 else 0⟩⟩

instance (n : Nat) : OfNat P n := ⟨rat n 1⟩
instance : Add P := ⟨fun p q => ⟨fun b => plus b (p.get b) (q.get b)⟩⟩
instance : Neg P := ⟨fun p => ⟨fun b => let k := p.get b; {k with x := -k.x}⟩⟩
instance : Sub P := ⟨fun p q => p + (-q)⟩
instance : Mul P := ⟨fun p q => ⟨fun b => times (p.get b) (q.get b)⟩⟩
instance : Pow P Nat := ⟨fun p n => Nat.rec (motive:=fun _ => P) 1 (fun _ a => a*p) n⟩

def test (b : Box) (p : P) : Bool :=
  let a := p.get b
  let len := b.ny*b.nm*b.nq*b.nv
  let base := 1 <<< b.bits
  let mask := (((1 <<< (len*b.bits))-1)/(base-1)) <<< (b.bits-1)
  decide (0<a.den ∧ a.y<b.ny ∧ a.m<b.nm ∧ a.q<b.nq ∧ a.v<b.nv ∧
          2*a.norm<base ∧ 0<a.x ∧ (a.x.toNat &&& mask)=0)
def diag (key : Box) (p : P) :=
  let a := p.get key
  (a.y,a.m,a.q,a.v,a.norm.log2,a.den.log2,test key p)

def tOnly (y M Q v τ : P) : P × P :=
  let L := 1-y
  let B := rat 1 2+v*y
  let b := 2*(1-3*y)
  let a := L^2*(1-3*y+y*L*B)
  let J := M+Q
  let G := 1-y*J
  let W := J*L+2*y*M*Q
  let D := 2*G-J*L+2*y*M*Q
  let U := rat 1 2*J*(2-J)*b*L^3*G^2-W*a*D*L*G-W*τ*y*D^2*b
  let V := b*L^4*G^2+a*y*(D+W)*L^2*G+τ*y^2*D*(D+2*W)*b*L
  (U,V)

def ys (k : Bool) : P × P :=
  if k then
    let y := variableAt 0 0 51 1000
    (y,rat 1 4-rat 42 100*y)
  else (variableAt 0 49 112 1000,rat 229 1000)
def maxP := variableAt 1 1 2 1
def nu := variableAt 3 35 41 100
def minP (y M : P) :=
  let l := M-1
  rat 1 1000*(740-75*l+205*l*l-y*(180+20*l+1460*l*l))

def upperCurve (k : Bool) : P :=
  let (y,τ) := ys k
  let M := maxP
  let m := minP y M
  let (N,B) := tOnly y M M nu τ
  let (C,D) := tOnly y M m nu τ
  -- Retain the positive factor y*(M-1) on the open box.
  2*y*M*(M-1)*(M-m)*B*D-(1-y)*((1-m-y*(M-m))*N*D+(M-1)*C*B)

def cb : Box := ⟨384,25,15,1,3⟩


/-- Coefficients through degree two in the perturbation of Q. -/
structure Jet where
  a : P
  b : P
  c : P

def fixed (x : P) : Jet := ⟨x,0,0⟩
instance (n : Nat) : OfNat Jet n := ⟨fixed (rat n 1)⟩
instance : Add Jet := ⟨fun x y => ⟨x.a+y.a,x.b+y.b,x.c+y.c⟩⟩
instance : Neg Jet := ⟨fun x => ⟨-x.a,-x.b,-x.c⟩⟩
instance : Sub Jet := ⟨fun x y => x + (-y)⟩
instance : Mul Jet := ⟨fun x y =>
  ⟨x.a*y.a,x.b*y.a+x.a*y.b,x.c*y.a+x.b*y.b+x.a*y.c⟩⟩
instance : Pow Jet Nat := ⟨fun p n => Nat.rec (motive:=fun _ => Jet) 1 (fun _ a => a*p) n⟩

def convexCurve (k : Bool) : P :=
  let (s,scale) := ys k
  let y := fixed s
  let M := fixed maxP
  let τ := fixed scale
  let v := fixed nu
  let Q : Jet := ⟨variableAt 2 67 200 100,1,0⟩
  let L := 1-y
  let B := fixed (rat 1 2)+v*y
  let b := 2*(1-3*y)
  let a := L^2*(1-3*y+y*L*B)
  let J := M+Q
  let G := 1-y*J
  let W := J*L+2*y*M*Q
  let D := 2*G-J*L+2*y*M*Q
  let U := fixed (rat 1 2)*J*(2-J)*b*L^3*G^2-W*a*D*L*G-W*τ*y*D^2*b
  let V := b*L^4*G^2+a*y*(D+W)*L^2*G+τ*y^2*D*(D+2*W)*b*L
  (U.c*V.a-U.a*V.c)*V.a-(U.b*V.a-U.a*V.b)*V.b

def monotoneU : P :=
  let y := fixed (variableAt 0 0 1 9)
  let z : Jet := ⟨variableAt 1 0 1 1,1,0⟩
  let B := fixed (rat 1 2)+fixed (rat 41 100)*y
  let d := (1-2*y)*(1-z*y)^2*(1-y)^2
  let N := B*d-(1-z)*(1+z-2*z*y-(1-y)*B)*(1-z*y)*(1-y)^2-
    fixed (rat 47 100)*(1-z)^2*(1-2*y)
  let E := d*z^2
  N.b*E.a-N.a*E.b

def bottom (k : Bool) : P :=
  let y := variableAt 0 0 1 9
  if k then minP y maxP - rat 67 100 else rat 88 100-minP y maxP


/-- The terminal value of rho represents ((k-1)b)^k P_k(a/b). -/
def rho (k : Nat) (a b : Jet) : Nat → Jet
 | 0 => 1
 | j+1 => (fixed (rat (k-1) 1)*b+a)^(j+1) -
            fixed (rat (j+1) 1)*a * rho k a b j

def refSmall (n : Nat) : P :=
  (rho n 1 1 n).a * rat 1 ((n-1)^n)

def monotoneLow (n : Nat) : P :=
  let y := fixed (rat 1 n)
  let m : Jet := ⟨variableAt 0 0 1 1,1,0⟩
  let p := fixed (refSmall n)
  let k := n-1
  let b := 1-m*y
  let F := rho k (1-2*m*y) b k * fixed (rat 1 ((k-1)^k))
  let N := (2-y*m)*p*b^k-2*F
  let E := y^2*m^2*p*b^k
  N.b*E.a-N.a*E.b

def maxSmall (n : Nat) := if n==5 then variableAt 0 2 3 2 else variableAt 0 4 7 4
def smallH (n : Nat) (M Q : P) : P × P :=
  let k := n-2
  let y := rat 1 n
  let S := y*(M+Q)
  let c := rat 2 (n*(n-1))*M*Q
  let w := 1-S
  let r := 1-2*S+c
  let E := rho k ⟨r,1,0⟩ (fixed w) k
  let N := (S-rat 1 2*y^2*(M-Q)^2)*refSmall n*(rat (k-1) 1*w)^k-(S+c)*E.a
  let D := y^3*(E.a+(S+c)*E.b)
  (N,D)

def smallTest (n : Nat) (chord : Bool) : P :=
  let M := maxSmall n
  let h := rat 18 25
  let (A,B) := smallH n M M
  let (C,D) := smallH n M h
  if chord then
    let t := variableAt 1 0 1 1
    let (X,Y) := smallH n M (h+t*(M-h))
    ((1-t)*B*C+t*A*D)*Y-X*D*B
  else
    let y := rat 1 n
    2*M*(M-h)*(M-1)*B*D-(1-y)*((1-h-y*(M-h))*A*D+(M-1)*C*B)


/-- Recover the affine coefficients of W_j = y^(j-1) T_j by subtraction. -/
def W (y x : P) : Nat → P
 | 0 => 1
 | 1 => x
 | 2 => (2+2*y)*x-1
 | k+3 => (2+rat (k+3) 1*y)*W y x (k+2)-rat (k+2) 1*y*W y x (k+1)

def derivativeTests (upper : Bool) : List P :=
  let y := variableAt 0 0 1 100
  let l := 1-y
  let g := 1-2*y
  let k := 1-3*y
  let j := 1-4*y
  let f := W y 0 7
  let d := W y 1 7-f
  let s := if upper then (80640:P) else -80640
  let b := y*d+l*(s*y^6-f)
  let r1 := d-y*b
  let r2 := l^2*d
  let r3 := l^2*r1*l-y*l*r2
  let r4 := l^2*r2*g-2*y*l*r3
  let r5 := l^2*r3*k-3*y*l*r4
  let r1 := r1*l*g*k*j
  let r2 := r2*g*k*j
  let r3 := r3*k*j
  let r4 := r4*j
  let den := d*l*g*k*j
  let s1 := l*g*l^2*(r1-2*r2+r3)
  let t1 := r1-3*r2+3*r3-r4
  let s2 := g*k*l^2*(r2-2*r3+r4)
  let t2 := g*k*j*l^3*(r2-3*r3+3*r4-r5)
  [d,
   2*b-(1+rat 1 2*y+rat 35 100*y^2)*d,
   (1+rat 1 2*y+rat 41 100*y^2)*d-2*b,
   s1-rat 47 100*den*y^2*g^2,t1,
   s2-(rat 1 2-rat 64 100*y)*den*y^2*k^2,t2,
   den*y^3*k^3-4*t2,11*l*j+10*j-20*l]


def jbox : Box := ⟨432,30,9,7,4⟩
def smallCh (n : Nat) : Bool :=
  test ⟨384,33,9,1,1⟩ (smallTest n true) &&
  test ⟨256,22,1,1,1⟩ (smallTest n false) &&
  test ⟨160,17,1,1,1⟩ (monotoneLow n)

theorem h_bounds :
  test ⟨96,2,3,1,1⟩ (bottom true) = true ∧
  test ⟨96,2,3,1,1⟩ (bottom false) = true ∧
  test ⟨128,12,7,1,1⟩ monotoneU = true := by decide +kernel

theorem infiniteMoments :
  ((derivativeTests true ++ derivativeTests false).all (test ⟨192,22,1,1,1⟩)) = true := by
  decide +kernel
theorem smallSigns : ([5,6,7,8].all smallCh) = true := by decide +kernel
theorem chordLeft : test cb (upperCurve true) = true := by decide +kernel
theorem chordRight : test cb (upperCurve false) = true := by decide +kernel
theorem convexLeft : test jbox (convexCurve true) = true := by decide +kernel
theorem convexRight : test jbox (convexCurve false) = true := by decide +kernel

end PierceSigns
#print axioms PierceSigns.h_bounds
#print axioms PierceSigns.infiniteMoments
#print axioms PierceSigns.smallSigns
#print axioms PierceSigns.chordLeft
#print axioms PierceSigns.chordRight
#print axioms PierceSigns.convexLeft
#print axioms PierceSigns.convexRight
