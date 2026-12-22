# Smallest A/B word for which {312,211} and {312,212} differ for fixed row sums.
import sys; sys.argv=['x','0','0']
from fillings import fill,pos
import itertools
for n in range(1,9):
    for w in itertools.product('AB',repeat=n):
        r,_=fill(''.join(w)); a,b=({k:v for k,v in r[t].items() if all(k)} for t in('inc312','dec312'))
        if a!=b: print(''.join(w),'by row sums: inc',a,'dec',b,'totals',sum(a.values()),sum(b.values())); raise SystemExit
