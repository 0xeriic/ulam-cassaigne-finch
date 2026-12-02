import sys, numpy as np
def ulam(a0, b0, limit):
    cnt = np.zeros(2*limit+2, dtype=np.int8)
    terms = np.zeros(limit+2, dtype=np.int64)
    terms[0] = a0; terms[1] = b0; T = 2
    cnt[a0+b0] = 1
    v = b0 + 1
    while v <= limit:
        if cnt[v] == 1:
            idx = terms[:T] + v
            c = cnt[idx]
            cnt[idx] = np.minimum(c + 1, 2)
            terms[T] = v; T += 1
        v += 1
    return terms[:T], cnt
for m in range(3, int(sys.argv[1]) + 1):
    b = 2**m - 1
    E4 = 4*b*b + 2*b - 4
    terms, cnt = ulam(4, b, E4)
    S = set(terms.tolist())
    evens = [t for t in terms.tolist() if t % 2 == 0]
    ok = evens == [4, 2*b+4, 4*b+4, E4]
    k = (b - 3)//4

    print(m, b, E4, len(terms), evens[:6], "OK" if ok else "FAIL", flush=True)
