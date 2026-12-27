"""三四混合族的低权剥离与好素数平方类相交。"""
from math import gcd, isqrt
from functools import lru_cache
from fractions import Fraction as F
from itertools import product


def field(p, degree):
    # 元素表示为三元组 z0+z1*w+z2*w*w，选次数不超过三的不可约式。
    if degree == 3:
        # w^3 = c + b w
        b,c = next((b,c) for b in range(p) for c in range(1,p)
                   if all((x**3-b*x-c)%p for x in range(p)))
        def mul(x,y):
            a,d,e=x
            f,g,h=y
            j=d*h+e*g
            k=e*h
            return ((a*f+c*j)%p, (a*g+d*f+b*j+c*k)%p, (a*h+d*g+e*f+b*k)%p)
    else:
        # w^2 = c
        c = next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
        def mul(x,y):
            a,d,_=x
            f,g,_=y
            return ((a*f+c*d*g)%p,(a*g+d*f)%p,0)
    one=(1,0,0)
    m=p**degree-1
    for v in product(range(p),repeat=degree):
        g=v+(0,)*(3-degree)
        if g==(0,0,0):
            continue
        x=one
        seq=[]
        for _ in range(m):
            seq.append(x)
            x=mul(x,g)
            if x==one:
                break
        if len(seq)==m and x==one:
            return seq,mul
    raise ValueError('幂表不完整')


def sums(p, degree):
    keys, mul = field(p, degree)
    m = len(keys)
    logs = {x:i for i,x in enumerate(keys)}
    if len(logs)!=m:
        raise ValueError('幂表重复')
    first = [1]*m
    second = [2]*m
    cubic = [0]*m
    for j,(x,y,z) in enumerate(keys):
        if j==0:
            continue
        f=((1-x)%p,-y%p,-z%p)
        sign = (-1)**logs[f]
        first[j] += sign
        second[(2*j)%m] += sign
        v=mul((x,y,z),mul(f,f))
        cubic[logs[v]] += 1
    # 全部移到非负，各列总和不超过 2m。
    width=((2*m)**5).bit_length()//8+1
    bits=8*m*width
    mask=(1<<bits)-1
    def pack(a):
        return int.from_bytes(b''.join(i.to_bytes(width,'little') for i in a),'little')
    def fold(n):
        return (n&mask)+(n>>bits)
    u=pack(first)
    v=pack(second)
    w=pack(cubic)
    three=fold(fold(u*u)*u)
    out=fold(three*fold(v*w)).to_bytes(width*m,'little')
    offset=((m-1)**4*(2*m-1)-(m-1))//m
    table={}
    for r in range(2,p):
        j=logs[(r*4*pow(27,-1,p)%p,0,0)]
        table[r]=int.from_bytes(out[j*width:(j+1)*width],'little') -offset-1
    return table


def lower(p):
    # 低权的二次因子，列点迹及行列式。
    for j in range(4):
        y=p**j
        for x in range(-isqrt(4*y),isqrt(4*y)+1):
            yield x,y
        yield 0,-y
    for x,y in product([1,-1,p,-p],repeat=2):
        yield x+y,x*y


def candidates(p,B1,B2,B3):
    choices=[]
    for e,d in lower(p):
        t1=B1-e
        t2=B2-(e*e-2*d)
        t3=B3-(e**3-3*e*d)
        E2=t1*t1-t2
        E3=t1**3-3*t1*t2+2*t3
        for s in [-1,1]:
            if E3!=3*s*p*p*E2:
                continue
            a=F(t1,p*p)-s
            b=F(E2,2*p**4)-s*a
            if abs(a)>4 or b<2*abs(a)-2 or b>2+a*a/4:
                continue
            disc=(2+b)**2-4*a*a
            if not disc:
                return None
            choices.append(disc.numerator*disc.denominator)
    if not choices:
        raise ValueError((p,B1,B2,B3))
    return tuple(set(choices))


def joint(a,b):
    if a is None:
        return b
    if b is None:
        return a
    return tuple(x for x in a if any(isqrt(x*y)**2==x*y for y in b))


@lru_cache(None)
def table(p):
    B=[sums(p,j) for j in (1,2,3)]
    return {0:None, 1:None, **{r:candidates(p,*(a[r] for a in B)) for r in range(2,p)}}


def numtest(U,primes):
    live={u:None for u in U}
    for p in primes:
        P=table(p)
        still={}
        for u,d in live.items():
            r=0 if u.denominator%p==0 else u.numerator*pow(u.denominator,-1,p)%p
            q=joint(d,P[r])
            if q is None or q:
                still[u]=q
        live=still
        print(p,len(live),flush=True)
    return live



def parameter_sets():
    triples = set()
    for i in range(11):
        for j in range(6):
            if i+2*j>10 or min(i,j)!=0:
                continue
            for sign in (-1,1):
                A,B=sign*2**i,2**j
                if A+B!=0:
                    u=F(27*A*B**2,4*(A+B)**3)
                    if u!=1:
                        triples.add(u)
    octets = {F(27*(a*a+6*a+1)**4,2**14*a*a) for a in
              (F(1),F(-1),F(-3),F(-1,3),F(-6),F(-1,6))}
    final = {F(-27,16),F(-1,48)}
    return triples,octets,final


if __name__ == '__main__':
    X,Y,Z=parameter_sets()
    print("初始候选",len(X),len(Y),len(Z))
    ans=numtest(X|Y|Z,[5,7,11,13,17,19])
    for u,delta in ans.items():
        print("余项与整数代表",u,delta)

