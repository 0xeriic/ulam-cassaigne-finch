import math
d = {7:(80188453,11301098,206),11:(107,1318,48),19:(14745,2560,80),23:(99,29858,0),27:(178967,57862,0),35:(1666579,5326,0),39:(383,620796,0),43:(25613219,5632,0),47:(455,41163940,0),51:(38848911,13312,0),55:(123001547,7168,0),59:(720685319,553730584,0),67:(8479417855,17408,0),71:(10985337369,9216,0),75:(24252852191,38912,0),79:(95589497299,2474155734,0),83:(16432798849,10752,0),87:(326306278371,22528,0),91:(924123146633,23552,0)}
pas = {19,43,51,55,67,71,75,83,87,91}
xs, ys = [], []
for b,(p,T,M) in sorted(d.items()):
    W = (M or 4*b+4)//2
    rho = (p - b)/2 + T/2
    kind = 'ordenado' if b in pas else 'caotico'
    print(f'{b:3d} W={W:4d} log2rho={math.log2(rho):6.2f} ratio={math.log2(rho)/W:.3f} {kind}')
    if b >= 23 and M == 0: xs.append(W); ys.append(math.log2(rho))
n=len(xs); print('n =', n); mx=sum(xs)/n; my=sum(ys)/n
s=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); c=my-s*mx
r=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
print(f'ajuste b>=23, 3 pares: log2 rho = {s:.4f} W + {c:.2f}, r={r:.3f}')
for b in (95,99,15,31,63):
    M = {15:926,31:3902,63:15998}.get(b, 4*b+4); W=M//2
    print(b, 'W=', W, 'log2 rho_pred=%.1f' % (s*W+c))
