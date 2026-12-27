"""五线性三次参数的整系数检验。Python 3.9+、NumPy 与本机 GMP。"""
from ctypes.util import find_library
from itertools import product
from math import isqrt
from functools import lru_cache


def require(c):
    if not c:
        raise ArithmeticError("有一处校验未通过")


def same(a, b):
    return a*b >= 0 and isqrt(a*b)**2 == a*b


def convolution(signs):
    """返回五次循环卷积的按位读取函数。输入为 -1,0,1，各项和为 -1。"""
    m = len(signs)
    require(sum(signs) == -1)
    width = ((m-1)**5).bit_length()//8+1
    packed = bytearray(width*m)
    packed[::width] = bytes(i+1 for i in signs)
    if m > 10000 and find_library("gmp"):
        five = gmp(packed)
    else:
        bits = len(packed)*8
        mask = (1 << bits)-1
        def fold(a):
            return (a & mask)+(a >> bits)
        x = int.from_bytes(packed, 'little')
        y = fold(x*x)
        five = fold(fold(y*y)*x).to_bytes(m*width, 'little')
    adj = ((m-1)**5+1)//m
    return lambda j: int.from_bytes(five[j*width:(j+1)*width], 'little')-adj


def gmp(packed):
    """与上面相同的三次乘法和三次折叠，只用 GMP 的无符号整数导入与导出。"""
    import ctypes as c
    lib = c.CDLL(find_library('gmp'))
    def call(name, *args):
        f = getattr(lib,'__gmpz_'+name)
        f.restype = None
        f(*args)
    n = len(packed)
    x, y, z = ((c.c_uint64*8)() for _ in range(3))
    for a in (x, y, z):
        call('init', a)
    buf = (c.c_ubyte*n).from_buffer(packed)
    call('import', x, c.c_size_t(n), -1, c.c_size_t(1), 0, c.c_size_t(0), buf)
    def fold():
        call('fdiv_q_2exp', z, y, c.c_ulong(8*n))
        call('fdiv_r_2exp', y, y, c.c_ulong(8*n))
        call('add', y, y, z)
    for a, b in ((x, x), (y, y), (y, x)):
        call('mul', y, a, b)
        fold()
    count = c.c_size_t(0)
    five = c.create_string_buffer(n+8)
    call('export', five, c.byref(count), -1, c.c_size_t(1), 0, c.c_size_t(0), y)
    require(count.value <= n)
    for a in (x, y, z):
        call('clear', a)
    return five


@lru_cache(None)
def field(p):
    """列出二次域乘法群中一生成元的幂与五次特征和。"""
    n = p*p-1
    sq = {i*i % p for i in range(1, p)}
    d = next(i for i in range(2, p) if i not in sq)
    for x in range(1, p):
        a, b = 1, 0
        cyc = []
        for _ in range(n):
            cyc.append((a, b))
            a, b = (a*x+d*b) % p, (a+b*x) % p
            if (a, b) == (1, 0):
                break
        if len(cyc) == n:
            break
    logs = {r:j for j, r in enumerate(cyc)}
    require(len(logs) == n and (a,b) == (1,0))
    signs = [0 if not j else (-1 if logs[(1-a) % p, -b % p] % 2 else 1)
             for j, (a,b) in enumerate(cyc)]
    get = convolution(signs)
    return d, cyc, logs, {r:get(j) for j,r in enumerate(cyc)}


def base(p):
    """素域上使用二次域生成元的 (p+1) 次幂。"""
    _, cyc, _, _ = field(p)
    ind = [a for a, b in cyc if not b]
    sq = {x*x % p for x in range(1,p)}
    get = convolution([0 if a == 1 else (1 if (1-a) % p in sq else -1) for a in ind])
    return {a:get(j) for j,a in enumerate(ind)}


def central(p):
    """返回所需的中央迹。顺便核验 c 非零、无单位根条件及平方类。"""
    A, B = base(p)[1], field(p)[3][1,0]
    require(A*A != B)
    require(A % p**2 or (A*A-B) % (2*p**4))
    R = [2*p**4*(x*x-2)-2*x*A*p*p+A*A-B for x in range(-2,3)]
    require(0 not in R and same(R[0]*R[-1],1))
    print("中央",p,A,B)


def lookup(p):
    """对二次域中每个非零元素，计算 C2486 的两幂迹给出的整数判别式。"""
    d, _, _, sums2 = field(p)
    h, i = next(r for r in sums2 if r[1] == 1 and
                pow((r[0]*r[0]-d) % p, (p-1)//2, p) == p-1)
    sq = {x*x % p for x in range(1,p)}
    def chi(a,b):
        n = (a*a-d*b*b) % p
        return 0 if not n else (1 if n in sq else -1)
    def mul(r,s):
        a,b,c,e = r
        x,y,z,t = s
        A, B = c*z+d*e*t, c*t+e*z
        return ((a*x+d*b*y+h*A+d*i*B) % p, (a*y+b*x+h*B+i*A) % p,
                (a*z+d*b*t+c*x+d*e*y) % p, (a*t+b*z+c*y+e*x) % p)
    def power(g,n):
        u = (1,0,0,0)
        while n:
            if n % 2:
                u = mul(u,g)
            g = mul(g,g)
            n //= 2
        return u
    q = p*p
    m = q*q-1
    one = (1,0,0,0)
    div = [x for x in range(2,q+2) if m % x == 0 and
           all(x % j for j in range(2,isqrt(x)+1))]
    gen = next((x,y,1,0) for y in range(p) for x in range(p)
               if all(power((x,y,1,0),m//l) != one for l in div))
    digits = []
    sub = []
    r = one
    for j in range(m):
        a,b,c,f = r
        u = (1-a)**2+d*b*b
        v = -2*(1-a)*b
        s = c*c+d*f*f
        t = 2*c*f
        digits.append(chi(u-h*s-d*i*t,v-h*t-i*s))
        if j % (q+1) == 0:
            require(c == f == 0)
            sub.append((a,b))
        r = mul(r,gen)
    require(r == one and len(set(sub)) == q-1)
    four = convolution(digits)
    table = {}
    for j,(a,b) in enumerate(sub):
        if (a,b) == (1,0):
            table[a,b] = 1 if p != 5 else 0
            continue
        A, B = sums2[a,b], four(j*(q+1))
        e = chi(1-a,b)
        def value(t):
            return 2*q**4*(t*t+e*t-1)-2*q*q*A*(t+e)+A*A-B
        table[a,b] = value(2)*value(-2)
    return d,table


def intersect(A,B):
    if 0 in B:
        return A
    if 0 in A:
        return B
    return {x for x in A if any(same(x,y) for y in B)}


def cubic(p):
    q=p**3
    lst=list(product(range(p),repeat=3))
    zero,one=(0,0,0),(1,0,0)
    df,ef=next((i,j) for i in range(p) for j in range(1,p)
               if all((x**3-i*x-j)%p for x in range(p)))
    def mul(a,b):
        A,B,C=a
        D,E,F=b
        l=C*E+B*F
        m=C*F
        return ((A*D+ef*l)%p,(A*E+B*D+df*l+ef*m)%p,(A*F+B*E+C*D+df*m)%p)
    def sub(a,b):
        return ((a[0]-b[0])%p,(a[1]-b[1])%p,(a[2]-b[2])%p)
    for g in lst[1:]:
        cyc=[]
        b=one
        for j in range(q-1):
            cyc.append(b)
            b=mul(b,g)
            if b==one:break
        if len(cyc)==q-1:break
    logs={a:j for j,a in enumerate(cyc)}
    require(len(logs)==q-1 and b==one)
    chi={a:(-1 if j%2 else 1) for a,j in logs.items()}
    chi[zero]=0
    signs=[chi[sub(one,a)] for a in cyc]
    three=convolution(signs)
    for t in lst[1:]:
        rec=[(2,0,0),t]
        for _ in range(q):
            rec.append(sub(mul(t,rec[-1]),mul(g,rec[-2])))
        if rec[-1]!=mul((2,0,0),g):continue
        c=zero
        for i in range(1,q+1):
            # 检验两根的幂在 q+1 次前均互异
            if mul(rec[i],rec[i])==mul((4%p,0,0),cyc[i%(q-1)]):
                c=one
                break
        if c==zero:break
    require(c==zero and rec[-1] == mul((2,0,0),g))
    # 按指数模 q+1 分组，用范数和迹求特征列
    import numpy as np
    digits=np.empty((q-1,q+1),dtype=np.int8)
    plusone=[((a+1)%p,b,c) for a,b,c in cyc]
    plusone=np.array(plusone,dtype=np.int16)
    cyc_np=np.array(cyc+[zero],dtype=np.int16)
    powers=np.arange(q-1,dtype=np.int32).reshape(-1,1)
    logs_np=np.array([logs.get(x,-1) for x in rec[:-1]],dtype=np.int32)
    chi_np=np.array([chi[x] for x in lst],dtype=np.int8).reshape(p,p,p)
    for i in range(0,q+1,64):
        r=logs_np[i:i+64][None,:]
        j=np.arange(i,i+r.shape[1])[None,:]
        xyz=plusone[(j+2*powers)%(q-1)]-cyc_np[np.where(r<0,q-1,(r+powers)%(q-1))]
        digits[:,i:i+64]=chi_np[xyz[:,:,0],xyz[:,:,1],xyz[:,:,2]]
    digits=digits.ravel()
    require(digits[0]==0 and (digits[q+1::q+1]==1).all())

    m=len(digits)
    require(int(digits.sum())==-1)
    width=((m-1)**5).bit_length()//8+1
    packed=bytearray(width*m)
    packed[::width]=(digits+1).tobytes()
    del digits
    arr=gmp(packed)
    del packed
    adj=((m-1)**5+1)//m
    six=lambda k:int.from_bytes(arr[width*k:width*(k+1)],'little')-adj
    # 用素域处 Frobenius 三次幂迹交叉核对
    A1=base(p)
    A2=field(p)[3]
    for r in range(2,p):
        e=1 if pow(1-r,(p-1)//2,p)==1 else -1
        A,B=A1[r],A2[r,0]
        b=(A*A-B)//2-e*p*p*(A-e*p*p)
        C=A**3-3*A*((A*A-B)//2)+3*e*p*p*((A*A-B)//2)
        require(C==three(logs[r,0,0]))
    out={}
    for j in range(q-1):
        if cyc[j][1:]==(0,0) or min(j*p%(q-1),j*p*p%(q-1))<j:continue
        A,B=three(j),six(j*(q+1))
        h=signs[j]
        b=(A*A-B)//2-h*q*q*(A-h*q*q)
        val=(2*q**4+b)**2-4*(q*q*A-h*q**4)**2
        ig=cyc[(j*((q-1)//(p-1)))%(q-1)][0]
        out.setdefault(ig,set()).add(val)
    return out

def calc(p):
    A1=base(p)
    A2=field(p)[3]
    d,tp=lookup(p)
    C=cubic(p)
    result={x:[] for x in range(1,p)}
    def put(n,L,D):
        if all(same(c1,c2) for c1 in D for c2 in D):
            U=next((x for x in D if x),0)
            result[n].append((L,U))
    for a in range(1,p):
        for b in range(a,p):
            for c in range(b,p):
                values=[tp[r,0] for r in (a,b,c)]
                if a==c and a!=1:
                    e=1 if pow(1-a,(p-1)//2,p)==1 else -1
                    A=A1[a];B=A2[a,0]
                    x=A-e*p*p
                    y=(A*A-B)//2-e*p*p*x-2*p**4
                    for i in (-1,1):
                        if p**4-i*x*p*p+y==0:values=[0]
                    if x==0 and y==-3*p**4:values=[0]
                put(a*b*c%p,(a,b,c),values)
        for (x,y),u in tp.items():
            if y==0 or y>p//2:continue
            n=(x*x-d*y*y)%p
            put(n*a%p,(a,(x,y)),[u,tp[a,0]])
        for u in C.get(a,[]):put(a,('inert',),[u])
    return result


def keep(p, row, n):
    if row[0] == 'inert':
        return True
    if p == 17:
        if 1 in row or any(row.count(x) % 2 for x in (4,13)):
            return False
    if p == 11 and any(x in row for x in (7,8)):
        return False
    if p == 13 and any(row.count(x)==1 or
                       (row.count(x)==3 and n==-2**30) for x in (3,9)):
        return False
    return True


def run():
    norms = {s*2**k for k in range(31) for s in (-1,1)}
    live = {n:{0} for n in norms}
    for p in (11,13,17):
        central(p)
        data = calc(p)
        for n in list(live):
            options = {v for row,v in data[n % p] if keep(p,row,n)}
            live[n] = intersect(live[n],options)
            if not live[n]:
                del live[n]
        print("素数",p,"范数候选数",len(live))
        if len(live)<20:
            print("范数",sorted(live))
    require(not live)


if __name__ == '__main__':
    run()
