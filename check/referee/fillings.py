# Fillings (Section 4), scan and forest codes (Section 5), coded without the paper's scripts. Usage: fillings.py L T.
import itertools, sys
from collections import Counter
sys.argv=['x','0','0']+sys.argv[1:]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from slots import *
# ---------- fillings
def contains(f,h,pat):          # f[c]=row (1-based), h[c]=height; pat a word (with ties)
    n=len(f);k=len(pat)
    for cs in itertools.combinations(range(n),k):
        v=[f[c] for c in cs]
        if max(v)>h[cs[-1]]: continue
        if all((v[i]<v[j])==(pat[i]<pat[j]) and (v[i]==v[j])==(pat[i]==pat[j]) for i in range(k) for j in range(i)): return True
    return False
SETS={'inc312':((3,1,2),(2,1,1)),'231/221':((2,3,1),(2,2,1)),'dec312':((3,1,2),(2,1,2))}
def fill(word):   # chronological A/B word, first letter first
    r=word.count('B'); hs=[]; b=0
    for e in word:
        if e=='B': b+=1
        else: hs.append(b)
    h=hs[::-1]    # increasing value = reverse chronological
    res={k:Counter() for k in SETS}
    if 0 in h: return res,r
    for f in itertools.product(*[range(1,x+1) for x in h]):
        rs=tuple(f.count(i) for i in range(1,r+1))
        for k,ps in SETS.items():
            if not any(contains(f,h,p) for p in ps): res[k][rs]+=1
    return res,r
def pos(c): return sum(v for k,v in c.items() if all(k))
# ---------- 312/231-avoiding active words, direct (no forests)
def av3(w,q):
    for t in itertools.combinations(w,3):
        s=sorted(t)
        if tuple(s.index(x)+1 for x in t)==q: return False
    return True
@lru_cache(None)
def bands(w,q,inc,k):      # all ways of adding k new largest ranks in monotone positional order
    m=len(w); new=list(range(m+1,m+k+1)) if inc else list(range(m+k,m,-1))
    out=[]
    for ps in itertools.combinations(range(m+k),k):
        a=[0]*(m+k)
        for p,x in zip(ps,new): a[p]=x
        it=iter(w); a=tuple(x or next(it) for x in a)
        if av3(a,q): out.append(a)
    return tuple(out)
def strip(w):
    if not w: return None
    l=w[-1]; return tuple(x-(x>l) for x in w[:-1])
# ---------- codes
def codeof(w,q):
    s=''
    while w:
        if q==(3,1,2): single=(w[-1]==len(w))       # last tree singleton: last postorder vertex is the last preorder one
        else:          single=(w[-1]==len(w))       # 231 model: last preorder vertex is last in postorder
        s+='y' if single else 'x'; w=strip(w)
    return s
def comps(n,k):
    if k==0: 
        if n==0: yield ()
        return
    for a in range(1,n+1):
        for r in comps(n-a,k-1): yield (a,)+r
def Mminus(c,k):
    h=c.index('y')+1 if c else 0
    return Counter('x'*(i+k-1)+'y'+c[i:] for i in range(h+1))
def Mplus(c,k):
    h=c.index('y')+1 if c else 0
    return Counter(''.join('x'*(a-1)+'y' for a in co)+c[i:] for i in range(h+1) for co in comps(i+k,k))
def Mprime(c,k):            # 231 model: replace first i letters by y^{k-1} x^i y, i=0 or position of a y
    return Counter('y'*(k-1)+'x'*i+'y'+c[i:] for i in range(len(c)+1) if i==0 or c[i-1]=='y')
def go(L,T):
    # fillings on all A/B words of length<=L
    nw=0; differ=0
    for n in range(0,L+1):
        for w in itertools.product('AB',repeat=n):
            w=''.join(w)
            v=[Counter({E0:1}),Counter({E0:1})]
            for e in w: v=[app(step1,v[0],e),app(step2,v[1],e)]
            res,r=fill(w); nw+=1
            if n==0: res={k:Counter({():1}) for k in SETS}
            assert v[0][E0]==pos(res['inc312']),(w,v[0][E0],res)
            assert v[1][E0]==pos(res['231/221'])
            assert res['231/221']==res['dec312'],w          # Lemma for {231,221} and {312,212}, every row sum vector incl. zeros
            assert pos(res['inc312'])==pos(res['dec312']),w
            differ+= {k:v for k,v in res['inc312'].items() if all(k)}!={k:v for k,v in res['dec312'].items() if all(k)}
    print('fillings: slot counts and the three equalities on',nw,'words up to length',L,'ok; words where fixed-row-sum inc/dec differ:',differ,flush=True)
    # words -> codes, multiplicities
    for q,inc,M,name in (((3,1,2),False,Mminus,'M-'),((3,1,2),True,Mplus,'M+'),((2,3,1),True,Mprime,'M*')):
        t=0
        for m in range(0,T):
            for w in itertools.permutations(range(1,m+1)):
                if not av3(w,q): continue
                c=codeof(w,q); assert (c=='' or c[-1]=='y')
                for k in range(1,T+1-m):
                    assert Counter(codeof(a,q) for a in bands(w,q,inc,k))==M(c,k),(name,w,k); t+=1
        print('forest codes',name,'(state,k) pairs',t,'ok',flush=True)
go(int(sys.argv[3]),int(sys.argv[4]))
