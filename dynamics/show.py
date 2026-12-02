import sys
b, p = int(sys.argv[1]), int(sys.argv[2])
s = open(f'cyc_{b}.txt').read()
k = (b - 3) // 4; x = k + 1; R = 16 * x; lam = len(s); rows = lam // R
g = [['?'] * R for _ in range(rows)]
j0 = (p - 1) // 2
for i, ch in enumerate(s):
    u = 2 * (j0 + i) + 1
    n = (u + 12 * k + 13) // 2
    t = n - 8 * x - 1
    g[(t // R) % rows][t % R] = '#' if ch == '1' else '.'
for r in g: print(''.join(r))
