"""五线性双覆盖两条消失周期的整数区间计算。端点共同除以 SCALE。"""
from fractions import Fraction as F
from math import isqrt, comb, factorial
from itertools import permutations
from functools import lru_cache
from operator import mul
from functools import reduce

SCALE = 10**152


class I:
    def __init__(self, lo, hi):
        if not isinstance(lo, int) or not isinstance(hi, int) or hi < lo:
            raise ArithmeticError("区间端点异常")
        self.lo, self.hi = lo, hi

    def __add__(self, y):
        y = iv(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-iv(y))

    def __rsub__(self, y):
        return iv(y) + (-self)

    def __mul__(self, y):
        y = iv(y)
        ends = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(ends)//SCALE, -((-max(ends))//SCALE))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = iv(y)
        if y.hi < 0:
            return (-self)/(-y)
        if y.lo <= 0:
            raise ArithmeticError("除数可能为零")
        return self * I(SCALE**2//y.hi, -((-SCALE**2)//y.lo))

    def sqrt(self):
        if self.lo <= 0:
            raise ArithmeticError("根号内未严格正")
        return I(isqrt(self.lo*SCALE), isqrt(self.hi*SCALE)+1)

    def __repr__(self):
        return f'[{self.lo}, {self.hi}]'


def iv(x):
    if isinstance(x, I):
        return x
    y = F(x)*SCALE
    return I(y.numerator//y.denominator, -((-y.numerator)//y.denominator))


def err(r):
    return I(-iv(r).hi, iv(r).hi)


def det(M):
    n = len(M)
    ans = 0
    for p in permutations(range(n)):
        parity = sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        ans += (-1)**parity * reduce(mul,(M[i][p[i]] for i in range(n)))
    return ans


def series(a,s):
    return sum(F(s**j,(2*j+1)*a**(2*j+1)) for j in range(230))
pi=iv(16*series(5,-1)-4*series(239,-1))+err(F(1,10**158))
log2=iv(2*series(3,1))+err(F(1,10**158))

def zetas():
    A=[iv(1),iv(0),iv(0),iv(0)]
    E=[iv(0) for i in range(4)]
    for d in range(1,512):
        for k in range(1,4):
            A[k]=A[k]+A[k-1]/d
        for k in range(1,4):
            E[k]+=A[k]/(d*2**d)
    return [None,None]+[E[k-1]/(1-F(1,2**(k-1)))+err(F(1,10**150)) for k in (2,3,4)]
zeta=zetas()

@lru_cache(None)
def H(n,k):
    return iv(0) if n==0 else H(n-1,k)+F(1,n**k)

def periods(j,d):
    out=[iv(0) for i in range(7)]
    for n in range(260 if d==2 else 56):
        factor=F(32*(-1)**n*comb(2*n,n)**5,2**((10+d)*n))
        def cor(k):
            return 10*H(n,k)-5*2**k*H(2*n,k)
        x=(10+d)*log2+cor(1)
        y=-(2*j+1)*pi
        a,b,c=[(zeta[k]*((-1)**k*(10-5*2**k))+cor(k))/k for k in (2,3,4)]
        r2=x*x-y*y
        i2=2*x*y
        r3=x*r2-y*i2
        i3=x*i2+y*r2
        r4=r2*r2-i2*i2
        i4=2*r2*i2
        A2=a+r2/2
        A3=b+x*a+r3/6
        B3=y*a+i3/6
        A4=c+x*b+a*a/2+r2*a/2+r4/24
        B4=y*b+i2*a/2+i4/24
        terms=(A4, B4, n*A4-A3,n*B4-B3,
               n*n*A4-2*n*A3+A2,
               n**3*A4-3*n*n*A3+3*n*A2-x,
               n**4*A4-4*n**3*A3+6*n*n*A2-4*n*x+1)
        for i in range(7):out[i]+=terms[i]*factor
    return [t+err(F(1,10**118)) for t in out]

def calc(d):
    rows=list(zip(*(periods(j,d) for j in range(5))))
    cof=[(-1)**j*det([r[:j]+r[j+1:] for r in rows[:4]]) for j in range(5)]
    v=[2*x/sum(cof) for x in cof]
    target={2:(F(-32),F(16),F(0)),10:(F(-512,5),F(2816,125),F(-4864,3125))}
    print("参数指数",d,"余子式之和",sum(cof))
    for j,r in enumerate(rows[4:]):
        y=sum(x*z for x,z in zip(v,r))/(-4*pi*pi)
        diff=y-target[d][j]
        print("阶数",j+2,"误差",diff)
        if max(abs(diff.lo),abs(diff.hi))*10**100>=SCALE:
            raise ArithmeticError("误差界不够")

if __name__=='__main__':
    for d in (2,10):calc(d)

