import sys, numpy as np
from brute_lib import ulam
def disj(x, y): return x >= 0 and y >= 0 and (x & y) == 0
def Y(a, L, d, e):
    if e == 1:
        return (d >= 3*a and d+1 <= 5*a and L >= 1 and disj(d-3*a, L-1)) or (d >= 5*a and d+1 <= 5*a+L and disj(d-5*a, L))
    if e == 2:
        return d >= 2*a and d+1 <= 4*a and L >= 1 and disj(d-2*a, L-1)
    if e == 3:
        return d >= 5*a and d+1 <= 5*a+L and disj(d-5*a, L)
    if e == 4:
        return (d+1 >= 2*a+L and d+2 <= 4*a and L >= 1 and disj(d+1-2*a, L-1)) or (d+1 >= 4*a+L and d+2 <= 6*a and L >= 1 and disj(d+1-4*a, L-1)) or (d+1 == 6*a and L == 0)
def Yn(a, L, s):
    assert 8*a+1 <= s <= 24*a
    d, e = (s-1)//4, (s-1) % 4 + 1
    return Y(a, L, d, e)
def W(a, L, d, r):
    if d == 0 and a <= c_(0) : pass
def Wf(a, L, c, d):
    return ((d == 0 and c >= a and c+1 <= 3*a and L >= 1 and disj(c-a, L-1)) or
            (d == 0 and c >= 3*a and c+1 <= 3*a+L and disj(c-3*a, L)) or
            (d == 1 and c+1 <= 2*a and L >= 1 and disj(c, L-1)) or
            (d == 2 and c >= 3*a and c+1 <= 3*a+L and disj(c-3*a, L)) or
            (d == 3 and c+1 >= L and c+2 <= 2*a and L >= 1 and disj(c+1, L-1)) or
            (d == 3 and c+1 >= 2*a+L and c+2 <= 4*a and L >= 1 and disj(c+1-2*a, L-1)) or
            (d == 3 and c+1 == 4*a and L == 0))
for m in range(1, int(sys.argv[1]) + 1):
    a = 2**m; k = a-1; b = 4*k+3
    n0 = 32*a*a
    E4 = 4*b*b + 2*b - 4
    terms, _ = ulam(4, b, E4 + 2)
    S = np.zeros(E4 + 3, dtype=bool); S[terms] = True
    y = [0]*(n0+1)
    for n in range(1, 8*k+9): y[n] = 1 if n == 8*k+8 else 0
    for n in range(8*k+9, n0+1):
        y[n] = 1 if (y[n-2] + y[n-4*k-5] + y[n-8*k-8]) == 1 else 0
    Yv = [0]*(n0+1)
    for n in range(1, n0+1):
        L = (n - 8*a - 1)//(16*a) + 1
        s = n - 16*a*(L-1)
        Yv[n] = 1 if Yn(a, L, s) else 0
        u = n - 8*a - 1 - 16*a*(L-1)
        assert (1 if Wf(a, L, u >> 2, u & 3) else 0) == Yv[n]
    for n in range(-8*a+1, 1):
        assert not Yn(a, 0, n + 16*a)
    rec_ok = Yv == y
    uy = [0]*(n0+1)
    lim_n = 0
    for n in range(1, n0+1):
        uu = 2*n - 12*k - 13
        if uu > E4 + 1: break
        lim_n = n
        uy[n] = 1 if (uu > 0 and S[uu]) else 0
    u_ok = uy[1:lim_n+1] == y[1:lim_n+1]
    odd_count_ok = sum(1 for t in terms.tolist() if t % 2 and t <= E4) == sum(y[1:lim_n+1])
    yarr = np.array(y, dtype=np.int64)
    ones = np.nonzero(yarr)[0]
    reps = np.zeros(2*n0+2, dtype=np.int64)
    for i, p in enumerate(ones):
        reps[p + ones[i+1:]] += 1
    rv = {16*a+4, 20*a+3, 24*a+2}
    uniq = [N for N in range(16*a+2, n0+1) if reps[N] + (1 if N in rv else 0) == 1]
    print(m, "a=%d b=%d" % (a, b), "Y==rec:", rec_ok, "rec==U:", u_ok, odd_count_ok, "uniqN:", uniq[:5], "expected", [16*a+2, 20*a+1, n0], flush=True)
