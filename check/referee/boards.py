# Full rook placements of 2314 / 3124 on every Ferrers board inside n x n (heights h[c], col c uses rows 1..h[c], h weakly decreasing:
# the convention of Section 8 of the paper; pattern counts only if its bounding rectangle lies in the board).
# Also the three other corner orientations. Descent tops: 'plain' p_i>p_{i+1} (the paper) and 'fit' (the 2x2 rectangle must lie in the board).
import itertools, sys
from collections import Counter
N=int(sys.argv[1])
def pat(v): s=sorted(v); return tuple(s.index(x)+1 for x in v)
def shapes(n):
    for h in itertools.product(range(1,n+1),repeat=n):
        if all(h[i]>=h[i+1] for i in range(n-1)) and all(h[i]>=n-i for i in range(n)) and h[0]==n: yield h
def cell(o,h,n,c,r):    # c 0-based, r 1-based; missing corner o
    if o in('NW','SW'): c=n-1-c
    if o in('SE','SW'): r=n+1-r
    return r<=h[c]
Q=((2,3,1,4),(3,1,2,4))
def rect(o,h,n,cs,rs): return all(cell(o,h,n,c,r) for c in (min(cs),max(cs)) for r in (min(rs),max(rs)))
for o in ('NE','NW','SE','SW'):
  first={}; tot=Counter()
  for n in range(1,N+1):
    occs={}
    for p in itertools.permutations(range(1,n+1)):
        occs[p]=[[c for c in itertools.combinations(range(n),4) if pat([p[i] for i in c])==q] for q in Q]
    auto=True
    for h in shapes(n):
        sq=all(x==n for x in h)
        D={}
        for p,oc in occs.items():
            if not all(cell(o,h,n,c,p[c]) for c in range(n)): continue
            plain=tuple(sorted(p[i] for i in range(n-1) if p[i]>p[i+1]))
            fit=tuple(sorted(p[i] for i in range(n-1) if p[i]>p[i+1] and rect(o,h,n,(i,i+1),(p[i],p[i+1]))))
            R=tuple(p[i] for i in range(n) if p[i]==max(p[i:])); Rpos=tuple(i for i in range(n) if p[i]==max(p[i:]))
            for t in (0,1):
                bad=[c for c in oc[t] if rect(o,h,n,c,[p[i] for i in c])]
                if bool(bad)!=bool(oc[t]): auto=False
                if bad: continue
                for nm,k in (('count',0),('plain des',len(plain)),('plain tops',plain),('plain tops+R',(plain,R)),('fit des',len(fit)),('fit tops',fit),('fit tops+R',(fit,R)),('plain tops+R+positions of R',(plain,R,Rpos))):
                    D.setdefault(nm,(Counter(),Counter()))[t][k]+=1
        for nm,(a,b) in D.items():
            tot[nm,'boards']+=1
            if a!=b:
                tot[nm,'square' if sq else 'nonsquare']+=1
                k=min((a-b)|(b-a)); 
                if (nm,sq) not in first: first[nm,sq]=(n,h,'at',k,a[k],b[k])
    print(o,'n',n,'containment on board = containment of the permutation:',auto,flush=True)
  for nm in ('count','plain des','plain tops','plain tops+R','fit des','fit tops','fit tops+R','plain tops+R+positions of R'):
    print('  ',o,nm,'| boards',tot[nm,'boards'],'differ: square',tot[nm,'square'],'nonsquare',tot[nm,'nonsquare'],'| first nonsquare',first.get((nm,False)),'| first square',first.get((nm,True)))
