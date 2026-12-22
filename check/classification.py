"""Exact small witnesses for separation, and local tests of Hroskopf's rule."""
from itertools import permutations, combinations
from collections import Counter, defaultdict

def extrema(p):
    lo,hi=None,None
    for i,j,k,l in combinations(range(len(p)),4):
        a,b,c,d=p[i],p[j],p[k],p[l]
        if b<a<d<c:
            e=((b,a,d,c),(i,j,k,l))
            lo=min(lo,e) if lo else e
        if a<d<c<b:
            e=((a,d,c,b),(i,j,k,l))
            hi=max(hi,e) if hi else e
    return lo,hi

for n in range(4,8):
    totals=[0,0]
    for p in permutations(range(n)):
        lo,hi=extrema(p)
        if lo and hi and lo<hi: continue
        for direction,mark in enumerate((lo,hi)):
            if not mark: continue
            totals[direction]+=1
            (a,b,c,d),(i,j,k,l)=mark
            q=list(p)
            q[i],q[j],q[k],q[l]=(b,a,d,c) if direction else (a,d,c,b)
            u,v=extrema(q)
            assert not (u and v and u<v)
            assert (u if direction else v)==mark
            assert [t for t in range(n-1) if (p[t]>p[t+1])!=(q[t]>q[t+1])]==[j-1,j]
            assert (p[j-1]>p[j]) != (p[j]>p[j+1])
    print("local",n,totals)

def rank(q):
    s=sorted(q)
    return ''.join(str(s.index(x)+1) for x in q)
stats=defaultdict(Counter)
for n in range(4,10):
    types={w:rank(w) for w in permutations(range(n),4)}
    for p in permutations(range(n)):
        d=sum(a>b for a,b in zip(p,p[1:]))
        for w in {types[c] for c in combinations(p,4)}:
            stats[w][n,d]+=1
    groups=defaultdict(list)
    for w in sorted(stats):
        groups[tuple(sorted(stats[w].items()))].append(w)
    print("through",n,len(groups))
    if len(groups)==8: break
assert len(groups)==8
for g in groups.values():print(*g)
