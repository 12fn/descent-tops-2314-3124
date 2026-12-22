# Thesis p.23 subcase, whole pi: top-most 1432 at (i,j,k,p); search every pi in C, n<=8, for a point a' in block (2,3), b' in block (2,5), a'<b'.
import itertools, contextlib, io
def pat(v): s=sorted(v); return tuple(s.index(x)+1 for x in v)
hit=0; four=0; asked=0
for n in (6,7,8):
    for p in itertools.permutations(range(1,n+1)):
        best=None
        for c in itertools.combinations(range(n),4):
            v=[p[t] for t in c]
            if v[0]<v[3]<v[2]<v[1]:
                s=(sorted(v),c)
                if best is None or s>best: best=s
        if not best: continue
        (a,b,c,d),(i,j,k,q)=best
        for x in range(j+1,k):
            for y in range(q+1,n):
                if a<p[x]<p[y]<b: hit+=1
# same configuration for ANY (not top-most) 1432: check the two tuples' patterns
n=6
for p in itertools.permutations(range(1,n+1)):
    for (i,j,x,k,q,y) in [tuple(range(6))]:
        a,d,a1,c,b,b1=p
        if a<a1<b1<b<c<d:
            asked+=1; assert pat((d,c,b,b1))==(4,3,2,1) and pat((a1,c,b,b1))==(1,4,3,2); four+=1
print('configuration with top-most 1432 (must be 0):',hit,'| tuple patterns verified on',four)
