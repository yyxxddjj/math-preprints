"""三四混合族，素数五处中央纤维，前七项精确计数。仅用 Python 标准库。"""


def value(coefficients):
    degree = len(coefficients)
    q = 5**degree
    m = q-1
    # 在商代数中验证 X 的幂给出全部非零元素。因此这是域。
    one = (1,) + (0,)*(degree-1)
    z = one
    powers = []
    for _ in range(m):
        powers.append(z)
        z = tuple((v - d*z[-1]) % 5 for v, d in zip((0,)+z[:-1], coefficients))
    log = {v:j for j,v in enumerate(powers)}
    if z != one or len(log) != m or (0,)*degree in log:
        raise ArithmeticError("乘法表不完备")
    a = [1]*m
    b = [2]*m
    c = [0]*m
    for j in range(1, m):
        z = powers[j]
        k = log[((1-z[0]) % 5,)+tuple(-t % 5 for t in z[1:])]
        a[j] += (-1)**k
        b[2*j % m] += (-1)**k
        c[(j+2*k) % m] += 1
    if (sum(a), sum(b), sum(c)) != (m-1, 2*m-1, m-1):
        raise ArithmeticError("位和不符")

    # 基数 2^128，无进位；高半部加回低半部即循环卷积。
    span = 128*m
    low = (1 << span)-1

    def pack(data):
        return int.from_bytes(b''.join(i.to_bytes(16, 'little') for i in data), 'little')

    def fold(v):
        return (v & low) + (v >> span)

    x = pack(a)
    y = pack(b)
    z = pack(c)
    row = fold(fold(fold(x*x)*x) * fold(y*z))
    index = log[(2,)+(0,)*(degree-1)]
    adjustment, remainder = divmod((m-1)**4*(2*m-1)-(m-1), m)
    if remainder:
        raise ArithmeticError("常数项非整")
    return ((row >> (128*index)) % (1 << 128))-adjustment


def main():
    coeffs = [(2,), (2,1), (2,0,1), (2,0,2,1), (2,0,0,0,3),
              (2,0,0,0,0,1), (2,0,0,0,0,0,1)]
    traces = []
    polynomial = [1]
    for j, co in enumerate(coeffs, 1):
        traces.append(value(co))
        numerator = -sum(x*y for x,y in zip(polynomial, reversed(traces)))
        term, remainder = divmod(numerator, j)
        if remainder:
            raise ArithmeticError("系数非整")
        polynomial.append(term)
    print("特征和", traces)
    print("首一多项式的降幂系数", polynomial)


if __name__ == "__main__":
    main()
