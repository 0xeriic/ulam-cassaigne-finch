import subprocess, sys
gen = subprocess.run([sys.executable, 'gen_classes.py', '', '_classes.txt'], capture_output=True, text=True)
C = open('_classes.txt').read().splitlines()
Y = 'def Y "a>=1 & b>=0 & c>=0 & d>=1 & d<=4 & ((d=1 & ((c>=3*a & c+1<=5*a & b>=1 & $disj(c-3*a,b-1)) | (c>=5*a & c+1<=5*a+b & $disj(c-5*a,b)))) | (d=2 & c>=2*a & c+1<=4*a & b>=1 & $disj(c-2*a,b-1)) | (d=3 & c>=5*a & c+1<=5*a+b & $disj(c-5*a,b)) | (d=4 & ((c+1>=2*a+b & c+2<=4*a & b>=1 & $disj(c+1-2*a,b-1)) | (c+1>=4*a+b & c+2<=6*a & b>=1 & $disj(c+1-4*a,b-1)) | (c+1=6*a & b=0))))";'
Yn = 'def Yn "a>=1 & b>=0 & c>=8*a+1 & c<=24*a & Ed,e (e>=1 & e<=4 & c=4*d+e & $Y(a,b,d,e))";'
equiv = 'eval equiv "Aa,b,c ($pow2(a) & a>=2 & c<16*a) => ($Wn(a,b,c) <=> $Yn(a,b,c+8*a+1))";'
Ym = 'def Ym "a>=1 & b>=0 & c>=8*a+1 & c<=24*a & d>=1 & d<=8*a & ((c>=8*a+1+d & $Yn(a,b,c-d)) | (c<8*a+1+d & b>=1 & $Yn(a,b-1,c+16*a-d)))";'
init = 'eval init "Aa,c ($pow2(a) & a>=2 & c>=8*a+1 & c<=24*a) => ($Yn(a,0,c) <=> c=24*a)";'
rec = 'eval rec "Aa,b,c ($pow2(a) & a>=2 & b>=1 & c>=8*a+1 & c<=24*a & (b<2*a | (b=2*a & c<=16*a))) => ($Yn(a,b,c) <=> (($Ym(a,b,c,2) & ~$Ym(a,b,c,4*a+1) & ~$Ym(a,b,c,8*a)) | (~$Ym(a,b,c,2) & $Ym(a,b,c,4*a+1) & ~$Ym(a,b,c,8*a)) | (~$Ym(a,b,c,2) & ~$Ym(a,b,c,4*a+1) & $Ym(a,b,c,8*a))))";'
i = next(k for k, l in enumerate(C) if l.startswith('def Wn '))
out = C[:2] + [Y, Yn] + C[2:i + 1] + [equiv] + C[i + 1:] + [Ym, init, rec]
open('ulam_cf61_final_rebuilt.txt', 'w').write('\n'.join(out) + '\n')
print('identical' if open('ulam_cf61_final_rebuilt.txt').read() == open('ulam_cf61_final.txt').read() else 'DIFFERENT')
