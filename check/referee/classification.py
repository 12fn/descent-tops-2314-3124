# Classification: partition of the 24 patterns, replacement rule of Hroskopf's Theorem 10, descent sets.
import itertools
from collections import Counter,defaultdict
S4=list(itertools.permutations((1,2,3,4)))
def occ(p):
    d=defaultdict(list)
    for c in itertools.combinations(range(len(p)),4):
        v=[p[i] for i in c]; s=sorted(v); d[tuple(s.index(x)+1 for x in v)].append((tuple(s),c))
    return d
des=lambda p:sum(a>b for a,b in zip(p,p[1:]))
cls=[l.split() for l in ('3421 4312 1432 2143 3214','1243 2134 2341 3412 4123','1342 1423 2314 2413 3124','2431 3241 4132 3142 4213','1234','1324','4231','4321')]
T=lambda s:tuple(map(int,s))
a,b=T('2143'),T('1432')
prof=defaultdict(list); ds=defaultdict(Counter)
desset={k:Counter() for k in ('1243','2341','1423','2413','2314')}
def inC(d): return not d[a] or not d[b] or min(d[a])[0]>max(d[b])[0]
def repl(p,o,q):
    s,c=o; r=list(p)
    for i,x in zip(c,q): r[i]=s[x-1]
    return tuple(r)
for n in range(1,9):
    N=0
    for p in itertools.permutations(range(1,n+1)):
        d=occ(p); k=des(p); D=tuple(i for i in range(n-1) if p[i]>p[i+1])
        for q in S4:
            if not d.get(q): ds[q][(n,k)]+=1
        for q in desset:
            if not d.get(T(q)): desset[q][(n,D)]+=1
        if inC(d):
            for src,dst,pick,opp in ((a,b,min,max),(b,a,max,min)):
                if d[src]:
                    o=pick(d[src]); r=repl(p,o,dst); e=occ(r); N+=1
                    assert inC(e) and opp(e[dst])==(o[0],o[1]),(p,r)
                    j=o[1][1]
                    for i in range(n-1):
                        assert ((p[i]>p[i+1])!=(r[i]>r[i+1]))==(i in (j-1,j)),(p,r,i)
                    assert (p[j-1]>p[j])!=(p[j]>p[j+1])
    g=defaultdict(list)
    for q in S4: g[tuple(sorted((k,v) for k,v in ds[q].items()))].append(''.join(map(str,q)))
    got=sorted(sorted(x) for x in g.values()); ok=got==sorted(sorted(x) for x in cls)
    print('n<=',n,'partition classes',len(got),'equals Conj 29:',ok,'| replacement checks',N,
      '| des-set 1243=2341',desset['1243']==desset['2341'],'1423=2413=2314',desset['1423']==desset['2413']==desset['2314'],flush=True)
