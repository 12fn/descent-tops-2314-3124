"""Checks of the examples, tables and small counterexamples printed in the paper."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict

def rank(t):
    s = sorted(t)
    return tuple(s.index(x) + 1 for x in t)
def avoids(p, q):
    return all(rank(t) != q for t in combinations(p, len(q)))
def tops(p): return tuple(sorted(a for a, b in zip(p, p[1:]) if a > b))
def maxima(p): return tuple(sorted(a for i, a in enumerate(p) if a == max(p[i:])))
def places(p): return tuple(i + 1 for i, a in enumerate(p) if a == max(p[i:]))
def show(ps): return ' '.join(''.join(map(str, p)) for p in ps)
P, Q = (2, 3, 1, 4), (3, 1, 2, 4)

# The worked example: length 4, descent tops {3}, right-to-left maxima {4}.
sel = [p for p in permutations(range(1, 5)) if tops(p) == (3,) and maxima(p) == (4,)]
print('example:', show(sel), '| avoid 2314:', show(p for p in sel if avoids(p, P)),
      '| avoid 3124:', show(p for p in sel if avoids(p, Q)))

# Permutations whose code is a given A/B word, B meaning a record after a nonempty block.
def count(word, pat):
    n, total = len(word), 0
    for p in permutations(range(1, n + 1)):
        rec, top = maxima(p), tops(p)
        code = ''.join('B' if v in rec else 'D' if v in top else 'A' for v in range(n, 0, -1))
        at = [0] + list(places(p))
        total += code == word and all(b - a > 1 for a, b in zip(at, at[1:])) and avoids(p, pat)
    return total
terms = [(1, 'BAAA'), (-1, 'AA'), (-2, 'BAA'), (1, 'BBAAA'), (-1, 'BBAA')]
for pat in (P, Q):
    vals = [count(w, pat) for _, w in terms]
    print('expansion', pat, [(c, w, v) for (c, w), v in zip(terms, vals)],
          'sum', sum(c * v for (c, _), v in zip(terms, vals)))

# The six fillings for BBAAA.
def word_has(f, q):
    return any(all((t[i] < t[j]) == (q[i] < q[j]) for i in range(3) for j in range(3) if i != j)
               for t in combinations(f, 3))
for f in product((1, 2), repeat=3):
    if len(set(f)) < 2: continue
    b1 = [v for v in (1, 2, 3) if f[v - 1] == 1]; b2 = [v for v in (1, 2, 3) if f[v - 1] == 2]
    p = tuple(b1 + [5] + b2 + [4])
    print('filling', *f, show([p]), 'avoids 2314', avoids(p, P), 'avoids 3124', avoids(p, Q),
          '| fillings:', *(not any(word_has(f, q) for q in s) for s in
          (((3, 1, 2), (2, 1, 1)), ((2, 3, 1), (2, 2, 1)), ((3, 1, 2), (2, 1, 2)))))

# Positions of the right-to-left maxima, and the board with column heights 5,5,4,4,4.
for n in range(1, 6):
    av = [[p for p in permutations(range(1, n + 1)) if avoids(p, q)] for q in (P, Q)]
    for name, key in (('tops, values, positions', lambda p: (tops(p), maxima(p), places(p))),
                      ('tops, positions', lambda p: (tops(p), places(p))),
                      ('positions', places)):
        a, b = (Counter(map(key, x)) for x in av)
        print('n', n, name, 'equal' if a == b else 'DIFFERENT at %s' %
              [(k, a[k], b[k]) for k in sorted(set(a) | set(b)) if a[k] != b[k]])
for q, x in zip((P, Q), av):
    print(q, 'tops {3,5}, maxima 5,4 at positions 2,5:',
          show(p for p in x if tops(p) == (3, 5) and maxima(p) == (4, 5) and places(p) == (2, 5)))
    y = [p for p in x if tops(p) == (3, 5) and p.index(5) < 2]
    print(q, 'board 5,5,4,4,4, tops {3,5}:', len(y), show(y))

# Burstein's Conjecture 11: the partition of the 24 patterns by descent-top sets through length n.
S4 = list(permutations(range(1, 5)))
dist = {q: [] for q in S4}
for n in range(1, 9):
    c = defaultdict(Counter)
    for p in permutations(range(1, n + 1)):
        t = tops(p)
        for q in set(map(rank, combinations(p, 4))): c[q][t] += 1   # containing permutations
    g = defaultdict(list)
    for q in S4:
        dist[q].append(tuple(sorted(c[q].items()))); g[tuple(dist[q])].append(''.join(map(str, q)))
    print('descent-top sets through length', n, 'classes', len(g))
print('nonsingleton:', *sorted(x for x in g.values() if len(x) > 1))
