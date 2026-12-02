import sys

pre = sys.argv[1] if len(sys.argv) > 1 else ""
out = sys.argv[2] if len(sys.argv) > 2 else "ulam_cf61h.txt"
q = '"' + (pre + " " if pre else "")
H = "$pow2(a) & a>=2 & "

B = [
    "d=0 & c>=a & c+1<=3*a & b>=1 & $disj(c-a,b-1)",
    "d=0 & c>=3*a & c+1<=3*a+b & $disj(c-3*a,b)",
    "d=1 & c+1<=2*a & b>=1 & $disj(c,b-1)",
    "d=2 & c>=3*a & c+1<=3*a+b & $disj(c-3*a,b)",
    "d=3 & c+1>=b & c+2<=2*a & b>=1 & $disj(c+1,b-1)",
    "d=3 & c+1>=2*a+b & c+2<=4*a & b>=1 & $disj(c+1-2*a,b-1)",
    "d=3 & c+1=4*a & b=0",
]
lines = []
if pre == "?lsd_2":
    lines.append('reg pow2 lsd_2 "0*10*";')
    lines.append('reg disj lsd_2 lsd_2 "([0,0]|[0,1]|[1,0])*";')
else:
    lines.append('reg pow2 msd_2 "0*10*";')
    lines.append('reg disj msd_2 msd_2 "([0,0]|[0,1]|[1,0])*";')
lines.append('def W ' + q + H + 'b>=0 & c>=0 & d<=3 & (' + " | ".join("(" + x + ")" for x in B) + ')";')
for i, x in enumerate(B):
    lines.append(f'def B{i} ' + q + H + 'b>=0 & c>=0 & d<=3 & ' + x + '";')
    lines.append(f'def Wn{i} ' + q + H + f'b>=0 & c<16*a & Ed,e (e<=3 & c=4*d+e & $B{i}(a,b,d,e))";')
lines.append('def Wn ' + q + H + 'b>=0 & c<16*a & Ed,e (e<=3 & c=4*d+e & $W(a,b,d,e))";')
lines.append('eval split ' + q + 'Aa,b,c (' + H + 'c<16*a) => ($Wn(a,b,c) <=> (' + " | ".join(f"$Wn{i}(a,b,c)" for i in range(7)) + '))";')
lines.append('eval disjoint ' + q + 'Aa,b,c (' + H + 'c<16*a) => ~(' + " | ".join(f"($Wn{i}(a,b,c) & $Wn{j}(a,b,c))" for i in range(7) for j in range(i+1, 7)) + ')";')
sums = ["(d+f=b & e+g=c)", "(d+f+1=b & e+g=c+16*a)"]
ks = []
for i in range(7):
    for j in range(7):
        for t in range(2):
            k = f"{i}{j}{t}"
            ks.append(k)
            lines.append(f'def P{k} ' + q + H + f'b>=0 & c<16*a & d>=0 & e<16*a & $Wn{i}(a,d,e) & Ef,g (g<16*a & $Wn{j}(a,f,g) & (d<f | (d=f & e<g)) & {sums[t]})";')
            lines.append(f'def X{k} ' + q + H + f'b>=0 & c<16*a & Ed,e $P{k}(a,b,c,d,e)";')
            lines.append(f'def G{k} ' + q + H + f'b>=0 & c<16*a & d>=0 & e<16*a & Ef,g ($P{k}(a,b,c,f,g) & (d<f | (d=f & e<g)))";')
            lines.append(f'def T{k} ' + q + H + f'b>=0 & c<16*a & Ed,e ($P{k}(a,b,c,d,e) & $G{k}(a,b,c,d,e))";')
n = len(ks)
lines.append(f'def S{n} ' + q + H + 'b>=0 & c<16*a & b<0";')
for idx in range(n - 1, -1, -1):
    lines.append(f'def S{idx} ' + q + H + f'b>=0 & c<16*a & ($X{ks[idx]}(a,b,c) | $S{idx+1}(a,b,c))";')
lines.append('def Multi ' + q + H + 'b>=0 & c<16*a & (' + " | ".join(f"($X{ks[idx]}(a,b,c) & $S{idx+1}(a,b,c))" for idx in range(n)) + ')";')
lines.append('def TwoC ' + q + H + 'b>=0 & c<16*a & (' + " | ".join(f"$T{k}(a,b,c)" for k in ks) + ')";')
lines.append('def Two ' + q + H + 'b>=0 & c<16*a & ($Multi(a,b,c) | $TwoC(a,b,c))";')
lines.append('def Hay ' + q + H + 'b>=0 & c<16*a & $S0(a,b,c)";')
lines.append('def Rv ' + q + 'a>=1 & b=2 & (c=2 | c=4*a+1 | c=8*a)";')
lines.append('def Uniq ' + q + H + 'b>=0 & c<16*a & (($Rv(a,b,c) & ~$Hay(a,b,c)) | (~$Rv(a,b,c) & $Hay(a,b,c) & ~$Two(a,b,c)))";')
lines.append('eval main ' + q + 'Aa,b,c ($pow2(a) & a>=2 & c<16*a & b>=2 & (b<2*a | (b=2*a & c+2<=16*a))) => ($Uniq(a,b,c) <=> ((b=2 & (c=0 | c+1=4*a)) | (b=2*a & c+2=16*a)))";')
open(out, "w").write("\n".join(lines) + "\n")
print(len(lines), "lines")
