// Descent tops and descent bottoms on all 24 pattern classes of length four, by listing all permutations.
//   1. The partition of the 24 patterns by the distribution of the descent-top set (Burstein's Conjecture 11),
//      and by the distribution of the descent-bottom set (the reverse-complement version).
//   2. 3241 against 2431, jointly by descent-top set and right-to-left minimum values (Corollary 3 of the paper).
//   3. 2314 against 3124, jointly by descent-top set and right-to-left maximum values (Theorem 1).
//   4. The ascent-bottom set is [n] minus the descent tops and the last entry (the lemma behind Corollary 3).
// Usage: classes N
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef map<int, long> Dist;
typedef map<string, vector<Dist>> Table;
static void print(const char *name, int n, const Table &t) {
    map<vector<Dist>, vector<string>> groups;
    for (auto &x : t) groups[x.second].push_back(x.first);
    set<vector<string>> big;
    for (auto &g : groups) if (g.second.size() > 1) big.insert(g.second);
    printf("%s, lengths up to %d: %zu classes, %zu singletons", name, n, groups.size(), groups.size() - big.size());
    if (n >= 6) for (auto &g : big) { printf(" {"); for (size_t i = 0; i < g.size(); i++) printf("%s%s", i ? " " : "", g[i].c_str()); printf("}"); }
    puts("");
}
int main(int argc, char **argv) {
    int N = argc > 1 ? atoi(argv[1]) : 8;
    vector<int> pats;
    { int q[4] = {1, 2, 3, 4}; do pats.push_back(1000 * q[0] + 100 * q[1] + 10 * q[2] + q[3]); while (next_permutation(q, q + 4)); }
    Table tops, bottoms;
    for (int n = 1; n <= N; n++) {
        map<int, Dist> T, B;                  // avoiders by descent tops, by descent bottoms
        Dist J[4];                            // 3241, 2431: (tops, minima); 2314, 3124: (tops, maxima)
        vector<int> p(n); iota(p.begin(), p.end(), 1);
        do {
            int t = 0, b = 0, up = 0, hi = 0, lo = 0, mx = 0, mn = n + 1;
            for (int i = 0; i + 1 < n; i++) {
                if (p[i] > p[i + 1]) t |= 1 << p[i], b |= 1 << p[i + 1]; else up |= 1 << p[i];
            }
            for (int i = n - 1; i >= 0; i--) {
                if (p[i] > mx) mx = p[i], hi |= 1 << p[i];
                if (p[i] < mn) mn = p[i], lo |= 1 << p[i];
            }
            if (up != (((2 << n) - 2) & ~t & ~(hi & -hi))) { puts("ASCENT BOTTOMS FAIL"); return 1; }
            vector<char> has(5000, 0);
            for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++) for (int l = k + 1; l < n; l++) {
                int a[4] = {p[i], p[j], p[k], p[l]}, key = 0;
                for (int x : a) { int r = 1; for (int y : a) r += y < x; key = 10 * key + r; }
                has[key] = 1;
            }
            for (int q : pats) if (!has[q]) T[q][t]++, B[q][b]++;
            if (!has[3241]) J[0][t << 12 | lo]++;
            if (!has[2431]) J[1][t << 12 | lo]++;
            if (!has[2314]) J[2][t << 12 | hi]++;
            if (!has[3124]) J[3][t << 12 | hi]++;
        } while (next_permutation(p.begin(), p.end()));
        for (int q : pats) tops[to_string(q)].push_back(T[q]), bottoms[to_string(q)].push_back(B[q]);
        print("descent tops", n, tops);
        print("descent bottoms", n, bottoms);
        printf("n=%d joint: 3241 and 2431 %s, 2314 and 3124 %s\n", n, J[0] == J[1] ? "equal" : "DIFFERENT", J[2] == J[3] ? "equal" : "DIFFERENT");
    }
}
