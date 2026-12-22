# The slot models and the identity AB = I + B + D (Section 3), independently coded. Usage: slots.py N M.
import itertools, sys
from collections import Counter, defaultdict
from functools import lru_cache
def has(p,q):
    for t in itertools.combinations(p,4):
        s=sorted(t)
        if tuple(s.index(x)+1 for x in t)==q: return True
    return False
A2314,B3124=(2,3,1,4),(3,1,2,4)
def code(p):
    n=len(p); L={}
    m=0
    for i in range(n-1,-1,-1):
        if p[i]>m: m=p[i]; L[p[i]]='R'
        elif p[i]>p[i+1]: L[p[i]]='D'
        else: L[p[i]]='A'
    return ''.join(L[v] for v in range(n,0,-1))
# --- states. 2314: (m, frozenset of transitively-needed pairs i<j meaning slot i < slot j), store transitive closure
def clos(m,rel):
    r=[[False]*m for _ in range(m)]
    for i,j in rel:r[i][j]=True
    for k in range(m):
        for i in range(m):
            if r[i][k]:
                for j in range(m):
                    if r[k][j]: r[i][j]=True
    return (m,tuple((i,j) for i in range(m) for j in range(m) if r[i][j]))
def step1(st,e):
    m,rel=st; out=Counter()
    if e=='I': return Counter({st:1})
    if e=='B': return Counter({(m+1,rel):1})
    if e=='R': return step1(st,'I')+step1(st,'B')
    for s in range(m):
        if any(i==s for i,j in rel): continue    # something required bigger, nonempty
        for L in (0,1):
            H=1 if e=='D' else 0
            # new list, built literally: old slots <s, L?, H?, old >s ; raw relations, no shortcut
            names=list(range(s))+(['L'] if L else [])+(['H'] if H else [])+list(range(s+1,m))
            idx={x:i for i,x in enumerate(names)}
            nr=set()
            def images(x):
                if x!=s: return [x]
                return (['L'] if L else [])+(['H'] if H else [])
            for i,j in rel:
                for a in images(i):
                    for b in images(j): nr.add((idx[a],idx[b]))
            cut=s+L
            for a in range(cut):
                for b in range(cut,len(names)): nr.add((a,b))
            out[clos(len(names),nr)]+=1
    return out
# 3124: raw constraints = list of slot subsets (as tuples of indices) required decreasing on concatenation
def norm(m,groups):
    # maximal groups only
    gs=[frozenset(g) for g in groups if g]
    gs=set(g for g in gs if not any(g<h for h in gs))
    return (m,tuple(sorted(tuple(sorted(g)) for g in gs)))
def step2(st,e):
    m,gr=st; out=Counter()
    if e=='I': return Counter({st:1})
    if e=='B': return Counter({(m+1,gr):1})
    if e=='R': return step2(st,'I')+step2(st,'B')
    for s in range(m):
        ing=[g for g in gr if s in g]
        if any(min(g)!=s for g in ing): continue
        for L in ((0,) if ing else (0,1)):
            H=1 if e=='D' else 0
            names=list(range(s))+(['L'] if L else [])+(['H'] if H else [])+list(range(s+1,m))
            idx={x:i for i,x in enumerate(names)}
            ng=[]
            for g in gr:
                t=[]
                for x in g:
                    if x!=s: t.append(idx[x])
                    else: t+= [idx['H']] if H else []
                ng.append(t)
            ng.append(list(range(s+L,len(names))))
            out[norm(len(names),ng)]+=1
    return out
def app(step,vec,e):
    o=Counter()
    for s,c in vec.items():
        for t,d in step(s,e).items(): o[t]+=c*d
    return Counter({k:v for k,v in o.items() if v})
E0=(0,())
def main(N,M):
    # (a) every code word: state model vs brute force
    for n in range(0,N+1):
        cnt=[Counter(),Counter()]
        for p in itertools.permutations(range(1,n+1)):
            c=code(p)
            if not has(p,A2314): cnt[0][c]+=1
            if not has(p,B3124): cnt[1][c]+=1
        for t,step in enumerate((step1,step2)):
            front={'':Counter({E0:1})}
            for _ in range(n):
                front={w+e:app(step,v,e) for w,v in front.items() for e in 'RAD'}
            for w in front:
                assert front[w][E0]==cnt[t][w],(n,t,w,front[w][E0],cnt[t][w])
        print('states vs brute n',n,'codes',3**n,'ok',flush=True)
    # (b) AB=I+B+D as state vectors on every reachable state; group/partial order invariants
    for t,step in enumerate((step1,step2)):
        seen={E0}; layer={E0}
        for d in range(M):
            nl=set()
            for s in layer:
                for e in 'RAD':
                    nl|=set(step(s,e))
            layer=nl-seen; seen|=nl
        for s in seen:
            v=Counter({s:1})
            lhs=app(step,app(step,v,'B'),'A'); rhs=v+app(step,v,'B')+app(step,v,'D')
            assert lhs==rhs,(t,s)
            if t==0:
                m,rel=s; R=set(rel)
                assert all(i<j for i,j in R)
                for pre in range(m+1):
                    for x in range(pre):
                        if any((x,j) in R for j in range(pre)): continue
                        assert not any((i,j) in R for i in range(x+1,pre) for j in range(i+1,pre)),s
            else:
                m,g=s
                assert all(list(x)==list(range(x[0],x[-1]+1)) for x in g)
                fl=[y for x in g for y in x]; assert len(fl)==len(set(fl))
        print('slot identity model',t,'states',len(seen),'depth',M,'ok',flush=True)
main(int(sys.argv[1]),int(sys.argv[2]))
