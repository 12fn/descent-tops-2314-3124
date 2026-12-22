"""Small independent checks, outside the proof of the pair."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache

def raw(n):
    tables=Counter(),Counter()
    for p in permutations(range(1,n+1)):
        bad=[False,False]
        for a,b,c,d in combinations(p,4):
            if c<a<b<d: bad[0]=True
            if b<c<a<d: bad[1]=True
        r={a for i,a in enumerate(p) if a==max(p[i:])}
        tops={a for a,b in zip(p,p[1:]) if a>b}
        code=''.join('R' if a in r else 'D' if a in tops else 'A'
                     for a in reversed(range(1,n+1)))
        assert not p or (r & tops)==(r-{p[-1]})
        for i in range(2):
            if not bad[i]: tables[i][code]+=1
    assert tables[0]==tables[1]
    return tables[0]

def split(t,k):
    if k==0:
        if t==0:yield ''
    elif k<=t:
        for a in range(1,t-k+2):
            for rest in split(t-a,k-1):
                yield 'x'*(a-1)+'y'+rest

@lru_cache(None)
def count(code,inc,w=''):
    if not code:return int(w=='')
    if len(w)>code.count('A')+code.count('D'):return 0
    head,tail=code[0],code[1:]
    if head=='A':return count(tail,inc,w[1:]) if w else 0
    if head=='D':
        return count('BA'+tail,inc,w)-count('B'+tail,inc,w)-count(tail,inc,w)
    total=count(tail,inc,w) if head=='R' else 0
    h=w.find('y')+1
    for k in range(1,tail.count('A')+tail.count('D')-len(w)+1):
        for i in range(h+1):
            for first in split(i+k,k if inc else 1):
                total+=count(tail,inc,first+w[i:])
    return total

for n in range(9):
    data=raw(n)
    for c in product('RAD',repeat=n):
        t=''.join(c)
        assert count(t,True)==count(t,False)==data[t],(t,data[t])
    print(n,'total',sum(data.values()),'nonempty fibers',len(data))
