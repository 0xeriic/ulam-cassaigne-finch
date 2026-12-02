import re
L = open('../ulam_cf61_final.txt').read().splitlines()
def get(kind, name):
    for l in L:
        if l.startswith(f'{kind} {name} '): return l
    raise KeyError(name)
def ev(name, line, new, *reps):
    s = line.replace(f' {line.split()[1]} ', f' {new} ', 1)
    for a, b in reps:
        assert a in s, (new, a); s = s.replace(a, b)
    return s
main, init, rec, equiv, split = (get('eval', n) for n in ('main', 'init', 'rec', 'equiv', 'split'))
Y, Yn, Ym, B2, Wn2, Rv, Uniq = (get('def', n) for n in ('Y', 'Yn', 'Ym', 'B2', 'Wn2', 'Rv', 'Uniq'))
out = []
out += [ev('c0main', main, 'c0main'), ev('c0init', init, 'c0init'), ev('c0rec', rec, 'c0rec'), ev('c0equiv', equiv, 'c0equiv'), ev('c0split', split, 'c0split')]
out.append(ev('m1', main, 'm1', ('(c=0 | c+1=4*a)', '(c+1=4*a)')))
out.append(ev('m2', main, 'm2', ('(c=0 | c+1=4*a)', '(c=0)')))
out.append(ev('m3', main, 'm3', ('(b=2*a & c+2=16*a)))', '(b=2*a & c+3=16*a)))')))
out.append(ev('m4', main, 'm4', ('(b=2*a & c+2=16*a)))', '(b=2*a & c+2=16*a) | (b=3 & c=0)))')))
out.append(ev('m5', init, 'm5', ('<=> c=24*a)', '<=> c+1=24*a)')))
out.append(ev('m6', rec, 'm6', ('4*a+1)', '4*a+2)')))
out.append(ev('m7', rec, 'm7', ('8*a)', '8*a-1)')))
out.append(ev('m8', equiv, 'm8', ('c+8*a+1)', 'c+8*a+2)')))
out.append(ev('m9', rec, 'm9', ("(($Ym(a,b,c,2) & ~$Ym(a,b,c,4*a+1) & ~$Ym(a,b,c,8*a)) | (~$Ym(a,b,c,2) & $Ym(a,b,c,4*a+1) & ~$Ym(a,b,c,8*a)) | (~$Ym(a,b,c,2) & ~$Ym(a,b,c,4*a+1) & $Ym(a,b,c,8*a)))", "(($Ym(a,b,c,2) & $Ym(a,b,c,4*a+1)) | ($Ym(a,b,c,2) & $Ym(a,b,c,8*a)) | ($Ym(a,b,c,4*a+1) & $Ym(a,b,c,8*a)))")))
yz = Y.replace('def Y ', 'def Yz ', 1); a_, b_ = '(d=2 & c>=2*a & c+1<=4*a &', '(d=2 & c>=2*a & c<=4*a &'; assert a_ in yz; yz = yz.replace(a_, b_)
ynz = Yn.replace('def Yn ', 'def Ynz ', 1).replace('$Y(', '$Yz(')
ymz = Ym.replace('def Ym ', 'def Ymz ', 1).replace('$Yn(', '$Ynz(')
out += [yz, ynz, ymz]
out.append(ev('m10', rec, 'm10', *[(f'$Y{s}(', f'$Y{s}z(') for s in ('n', 'm')]))
out.append(ev('m10i', init, 'm10i', ('$Yn(', '$Ynz(')))
out.append(Rv.replace('def Rv ', 'def Rvz ', 1).replace(' | c=8*a)', ')'))
out.append(Uniq.replace('def Uniq ', 'def Uniqz ', 1).replace('$Rv(', '$Rvz('))
out.append(ev('m11', main, 'm11', ('$Uniq(', '$Uniqz(')))
out.append(Uniq.replace('def Uniq ', 'def Uniqm ', 1).replace('~$Two(', '~$Multi('))
out.append(ev('m12', main, 'm12', ('$Uniq(', '$Uniqm(')))
bz = B2.replace('def B2 ', 'def Bz2 ', 1).replace('$disj(c,b-1)', '$disj(c+1,b-1)')
out += [bz, Wn2.replace('def Wn2 ', 'def Wnz2 ', 1).replace('$B2(', '$Bz2(')]
out.append(ev('m13', split, 'm13', ('$Wn2(', '$Wnz2(')))
open('mut_cheap.txt', 'w').write('\n'.join(out) + '\n')
print(len(out))
