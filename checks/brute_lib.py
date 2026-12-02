import numpy as np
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
