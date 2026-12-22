# Exact identities on every basis word, all outputs up to degree D: the operator lemmas for Phi (Section 6) and Psi (Section 7).
# Usage: algebra.py D LW LS. Here S,E are the paper's G,E, and Mp, Mm, MP are the band operators for (+), (-), (*).
import itertools, sys
from collections import Counter
from functools import lru_cache
D=int(sys.argv[1]); LW=int(sys.argv[2]); LS=int(sys.argv[3])
def cl(d): return {k:v for k,v in d.items() if v and len(k)<=D}
def add(*ts):
    o=Counter()
    for c,d in ts:
        for k,v in d.items(): o[k]+=c*v
    return cl(o)
def mul(a,b):
    o=Counter()
    for u,p in a.items():
        for v,q in b.items():
            if len(u)+len(v)<=D: o[u+v]+=p*q
    return cl(o)
one={'':1}; X={'x':1}; Y={'y':1}
def geo(a):  # (1-a)^{-1}
    s=dict(one); t=dict(one)
    for _ in range(D):
        t=mul(t,a); s=add((1,s),(1,t))
    return s
def lin(f): 
    def g(d):
        o=Counter()
        for k,v in d.items():
            for kk,vv in f(k).items(): o[kk]+=v*vv
        return cl(o)
    return g
U=lin(lambda w:{w[1:]:1} if w else {}); Ux=lin(lambda w:{w[1:]:1} if w[:1]=='x' else {}); Uy=lin(lambda w:{w[1:]:1} if w[:1]=='y' else {})
eps=lambda d:{'':d['']} if d.get('') else {}
C=geo({'y':1,'x':-1}); P=mul(C,Y); Q=mul(C,X)
@lru_cache(None)
def phiw(w):
    return {'':1} if not w else mul(Q if w[0]=='x' else P,phiw(w[1:]))
Phi=lin(phiw)
Sm=mul(geo(X),Y); Em=X; Sp=mul(geo(Y),Y); Ep=mul(geo(Y),X)
def mkK(S,E):
    @lru_cache(None)
    def Kw(w):
        if not w: return {}
        a=mul(S,{w[1:]:1})
        if w[0]=='x': a=add((1,a),(1,mul(E,Kw(w[1:]))))
        return a
    return lin(Kw)
Km,Kp=mkK(Sm,Em),mkK(Sp,Ep)
Mm=lambda f:add((1,mul(Sm,f)),(1,mul(Em,Km(f)))); Mp=lambda f:add((1,mul(Sp,f)),(1,mul(Ep,Kp(f))))
# explicit replacement rules (degree <=D)
def comps(n,k):
    if k==0:
        if n==0: yield ()
        return
    for a in range(1,n+1):
        for r in comps(n-a,k-1): yield (a,)+r
def exM(w,inc,only=None):
    h=w.index('y')+1 if w else 0; o=Counter()
    for k in ([only] if only else range(1,D-len(w)+1)):
        for i in range(h+1):
            if inc:
                for co in comps(i+k,k): o[''.join('x'*(a-1)+'y' for a in co)+w[i:]]+=1
            else: o['x'*(i+k-1)+'y'+w[i:]]+=1
    return cl(o)
def exMp(w,only=None):
    o=Counter()
    for k in ([only] if only else range(1,D-len(w)+1)):
        for i in range(len(w)+1):
            if i==0 or w[i-1]=='y': o['y'*(k-1)+'x'*i+'y'+w[i:]]+=1
    return cl(o)
# Psi(x f)=y Psi(f); Psi(y f)= y Psi f + K* Psi f - y Psi J f
Kpr=lin(lambda w:{'x'*(i+1)+'y'+w[i+1:]:1 for i in range(len(w)) if w[i]=='y'})
@lru_cache(None)
def Jw(w):
    if not w: return {}
    a={'y'+w[1:]:1}
    if w[0]=='x': a=add((1,a),(1,mul(X,Jw(w[1:]))))
    return a
J=lin(Jw)
@lru_cache(None)
def psiw(w):
    if not w: return {'':1}
    g=w[1:]
    if w[0]=='x': return mul(Y,psiw(g))
    return add((1,mul(Y,psiw(g))),(1,Kpr(psiw(g))),(-1,mul(Y,Psi(Jw(g)))))
Psi=lin(psiw)
words=['']+[''.join(t)+'y' for n in range(LW) for t in itertools.product('xy',repeat=n)]
oneQ=add((1,one),(-1,Q))
assert mul(oneQ,add((1,one),(1,Ep)))==one and mul(oneQ,Sp)==P and mul(oneQ,Ep)==Q and mul(Ep,oneQ)==Q and Phi(Sm)==Sp
trunc=lambda d,m:{k:v for k,v in d.items() if len(k)<=m}
for w in words:
    f={w:1}
    assert Mm(f)==exM(w,0) and Mp(f)==exM(w,1),w
    assert trunc(U(Phi(f)),D-1)==trunc(Phi(U(f)),D-1)
    assert trunc(Ux(Phi(f)),D-1)==trunc(add((1,Phi(Ux(f))),(-1,Phi(f)),(1,eps(f))),D-1)
    assert Kp(Phi(f))==mul(oneQ,Phi(Km(f)))
    assert Mp(Phi(f))==Phi(Mm(f)),w
    assert U(Psi(f))==Psi(U(f)),w
    assert Uy(Psi(f))==add((1,Psi(U(f))),(-1,Psi(J(Uy(f)))))
    for k in range(1,D-len(w)+1):
        assert lin(lambda u:exMp(u,k))(Psi(f))==Psi(exM(w,0,k)),(w,k)
print('all identities ok on',len(words),'words, output degree',D,flush=True)
# every U/M sequence of length<=LS : return counts; graded by band sizes for M-,M'
def run(seq,M):
    v={'':1}
    nU=seq.count('A')
    for e in seq:
        if e=='A': nU-=1; v=U(v)
        else: v={k:c for k,c in M(v).items() if len(k)<=nU}
        if not v: return 0
    return v.get('',0)
cnt=0
MP=lin(lambda w:exMp(w))
for n in range(LS+1):
    if n>D: break
    for s in itertools.product('AB',repeat=n):
        if n and (s[0]!='B' or s[-1]!='A'): continue
        s=''.join(s)
        if s.count('A')>D: continue
        a,b,c=run(s,Mp),run(s,Mm),run(s,MP); assert a==b==c,(s,a,b,c); cnt+=1
print('return counts equal on',cnt,'sequences up to length',min(LS,D))
