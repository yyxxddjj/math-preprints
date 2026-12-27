"""五线性二次参数的整系数检验。Python 3.9+。大整数优先用本机的 GMP。"""
from ctypes.util import find_library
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


def options(p,d,table,n):
    out = set()
    for (a,b),cl in table.items():
        r = (n*pow((a*a-d*b*b) % p,-1,p)) % p
        if b*(1-r) % p:
            continue
        c = (a*r % p,-b*r % p)
        other = table[c]
        if same(cl,other):
            out.add(((a+c[0]) % p,cl or other))
    return out


def intersect(A,B):
    if 0 in B:
        return A
    if 0 in A:
        return B
    return {x for x in A if any(same(x,y) for y in B)}


def screen():
    live = {s*2**k:{0} for k in range(21) for s in [1,-1]}
    for p in [3,5,7,11,13,19,23,37,43]:
        if p != 5:
            central(p)
        d,t = lookup(p)
        for n in list(live):
            rows = options(p,d,t,n)
            live[n] = intersect(live[n],{c for _,c in rows})
            if not live[n]:
                del live[n]
        print("范数计数",p,len(live))
        for n,C,P,J in [(16,5,11,4),(2**20,41,37,1024)]:
            if p == P:
                tr = {a for a,c in options(p,d,t,n) if same(c,C)}
                require(tr == {(-2*J) % p} and t[-J % p,0] != 0)
                print("固定迹",p,n,tr)
    require(set(live) == {1,16,2**20})
    for n,D in [(16,5),(2**20,41)]:
        require(all(x and same(x,D) for x in live[n]))


def circle(p):
    """用 C2503 算范数为一的根。"""
    _,cyc,logs,sums2 = field(p)
    F1 = base(p)
    m = p+1
    signs = [0]
    for j in range(1,m):
        a,b = cyc[j*(p-1)]
        phase = logs[(1-a) % p, -b % p]+j-m//2
        require(phase % m == 0)
        signs.append(1 if phase % (2*m) == 0 else -1)
    coeff = [1]+[0]*(m-1)
    for _ in range(5):
        new = [0]*m
        for i,A in enumerate(coeff):
            for j,B in enumerate(signs):
                new[(i+j) % m] += A*B*(1 if i+j<m else -1)
        coeff = new
    T = {}
    for j,(a,b) in enumerate(cyc):
        if not j:
            continue
        if b == 0:
            B = F1[a]
            kap = 1
        elif j % (p-1) == 0:
            k = j//(p-1)
            B = coeff[k]
            kap = 1 if (m//2-k) % 2 == 0 else -1
        else:
            continue
        A = sums2[a,b]
        allowed = set()
        for e in (1,-1):
            x = B-e*p*p
            require((B*B-kap*A) % 2 == 0)
            y = (B*B-kap*A)//2-e*p*p*x-2*p**4
            if x*x < 4*y or abs(x)>4*p*p or 4*p**4+y<2*abs(x)*p*p:
                continue
            allowed.add(((4*p**4+y)**2-4*p**4*x*x)*y*y)
        require(allowed and 0 not in allowed)
        T[a,b] = allowed
    return T


def norm_one():
    live = {0}
    for p in [61,269,389]:
        central(p)
        table = circle(p)
        new = set().union(*table.values())
        live = intersect(live,new)
        print("单位范数",p,len(new),len(live))
        if p == 269:
            for D,u in [(5,4),(41,1024)]:
                candidates = {r for r,values in table.items() if any(same(x,D) for x in values)}
                require(candidates == {(-u % p,0),(-pow(u,-1,p) % p,0)})
                print("二六九余根",D,sorted(candidates))
    require(all(same(x,5) or same(x,41) for x in live))
    require(all(any(same(x,y) for y in live) for x in (5,41)))


if __name__ == '__main__':
    screen()
    norm_one()

