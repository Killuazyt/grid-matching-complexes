// Ordinary matching number five, including arbitrarily many outside vertices.
// Input from check_second_five.py. All graph and relation data are regenerated.
// The elementary argument and the independent coverage checks are in second-five.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <tuple>
#include <unordered_set>
#include <vector>
using namespace std;
using Mask = uint64_t;
inline constexpr int idx(int i, int j) {
    return i < j ? j * (j - 1) / 2 + i : i * (i - 1) / 2 + j;
}
inline constexpr Mask edge(int i, int j) { return 1ull << idx(i, j); }
struct Graph {
    int n = 0;
    Mask mask = 0;
    int adj[10]{};
    int deg[10]{};
    void add(int i, int j) {
        mask |= edge(i, j);
        adj[i] |= 1 << j;
        adj[j] |= 1 << i;
        deg[i]++;
        deg[j]++;
    }
    unsigned long long colour(int i, const int *c) const {
        unsigned long long col = (unsigned long long)c[i] << 44;
        for (int L = adj[i]; L; L &= L - 1)
            col += 1ull << (4 * c[__builtin_ctz(L)]);
        return col;
    }
    // Only a relabelling is needed. Ties can remain, since merging
    // is done by equality of complete adjacency masks.
    Mask canonical() const {
        int perm[10]{}, col[10]{};
        for (int i = 0; i < n; i++) {
            perm[i] = i;
            col[i] = deg[i];
        }
        for (int r = 0; r < n; r++) {
            unsigned long long sig[10];
            for (int i = 0; i < n; i++)
                sig[i] = colour(i, col);
            sort(perm, perm + n,
                 [&](int i, int j) { return sig[i] < sig[j] || (sig[i] == sig[j] && i < j); });
            int q = 0;
            bool stable = true;
            for (int i = 0; i < n; i++) {
                if (i && sig[perm[i]] != sig[perm[i - 1]]) q++;
                if (col[perm[i]] != q) stable = false;
                col[perm[i]] = q;
            }
            if (q == n - 1 || stable) break;
        }
        Mask out = 0;
        for (int j = 1; j < n; j++)
            for (int i = 0; i < j; i++)
                if (adj[perm[i]] >> perm[j] & 1) out |= edge(i, j);
        return out;
    }
    // Add one vertex which minimizes degree and then the packed
    // multiplicities of neighbour degrees in the resulting graph.
    template <class F> void extend(int least, F output) const {
        int md = *min_element(deg, deg + n);
        int atMin = 0;
        for (int i = 0; i < n; i++)
            if (deg[i] == md) atMin |= 1 << i;
        for (int z = 0; z < (1 << n); z++) {
            int k = __builtin_popcount(z);
            if (k < least || k > md + 1 || (k > md && (z & atMin) != atMin)) continue;
            Graph g = *this;
            g.n++;
            for (int t = z; t; t &= t - 1)
                g.add(__builtin_ctz(t), n);
            uint64_t code = g.colour(n, g.deg);
            bool ok = true;
            for (int i = 0; i < n; i++)
                if (g.deg[i] == k && g.colour(i, g.deg) < code) {
                    ok = false;
                    break;
                }
            if (ok) output(g);
        }
    }
};
Graph decode(int n, Mask m) {
    Graph g;
    g.n = n;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++)
            if (m & edge(i, j)) g.add(i, j);
    return g;
}
vector<Mask> bases9() {
    unordered_set<Mask> eight, nine;
    int m;
    int h = 0;
    while (cin >> m) {
        if (m < 0 || m >= (1 << 21)) throw logic_error("input mask");
        int r = 0;
        Graph g;
        g.n = 7;
        for (int i = 0; i < 7; i++)
            for (int j = i + 1; j < 7; j++)
                if ((m >> r++) & 1) g.add(i, j);
        g.extend(0, [&](const Graph &g) { eight.insert(g.canonical()); });
        h++;
    }
    for (Mask m : eight)
        decode(8, m).extend(0, [&](const Graph &g) { nine.insert(g.canonical()); });
    if (h != 1044 || eight.size() != 12478 || nine.size() != 278059)
        throw logic_error("intermediate graph counts");
    cout << "counts " << h << " " << eight.size() << " " << nine.size() << endl;
    vector<Mask> out(nine.begin(), nine.end());
    sort(out.begin(), out.end());
    return out;
}
bool perfect(const Graph &g, int S, int *pairs, int k = 0) {
    if (!S) return true;
    int i = __builtin_ctz(S);
    for (int U = S & g.adj[i]; U; U &= U - 1) {
        int j = __builtin_ctz(U);
        pairs[2 * k] = i;
        pairs[2 * k + 1] = j;
        if (perfect(g, S ^ (1 << i) ^ (1 << j), pairs, k + 1)) return true;
    }
    return false;
}
// Internal triples B are stored by their three internal edges.
// tee[i] is the extra edge needed to identify this triple with
// target[i]. Each relation is anchored at just one of its terms.
// trio adds a three-term relation with trio1 and trio2. kill is
// the mask of exterior attachment points imposing a unary equation.
// alter lists the two signed, one-based A neighbours.
struct BTriple {
    Mask mask = 0;
    Mask tee[5]{};
    int target[5]{}, num = 0;
    Mask trio = 0;
    int trio1 = 0, trio2 = 0;
    int kill = 0;
    int alter[2]{}, degree = 0;
};
// An A triple has two internal edges plus one exterior edge at v.
// The two alternatives generate equalities. An internal edge of
// the mask kill sets this triple to zero. loose lists the core
// endpoints at which a disjoint second exterior edge does the same.
struct ATriple {
    Mask mask = 0;
    int v = 0, loose = 0;
    int alt[2]{}, degree = 0;
    Mask kill = 0;
};
vector<BTriple> B;
vector<ATriple> A;
inline int bit(int x) { return __builtin_ctz(x); }
inline int bc(int x) { return __builtin_popcount(x); }
inline int block(int x) { return 1 << (x >> 1); }
int ep(int x) { return x % 2 ? -1 : 1; }
struct Cell {
    int kind, index, sign; // kind 0 is internal B, kind 1 is external A.
};
struct TemplateBuilder {
    struct Edge {
        int ends, blocks, external, p;
        Mask mask;
    };
    vector<Edge> edges;
    map<pair<Mask, int>, Cell> cells;
    array<int, 4> chosen{};
    long long counts[3][4]{};

    // Record each relative triple once. Its external endpoint, if present,
    // is only a placeholder. The sign specifies the orientation change.
    void triple() {
        auto x = edges[chosen[0]], y = edges[chosen[1]], z = edges[chosen[2]];
        int s = 1;
        for (int m = (x.ends | y.ends | z.ends) & 1023; m; m &= m - 1)
            s *= ep(bit(m));
        Mask mask = x.mask | y.mask | z.mask;
        if (z.external) {
            if (z.external == 2) return;
            if (bit(x.blocks) > bit(y.blocks)) s = -s;
            Cell c{1, int(A.size()), s};
            if (!cells.emplace(make_pair(mask, z.p), c).second) throw logic_error("repeated A");
            ATriple a;
            a.mask = mask;
            a.v = z.p;
            A.push_back(a);
        } else {
            // Cyclically order the three edges so the first two meet
            // one common block. Omit the factor of the second edge there.
            Edge e[3] = {x, y, z};
            int paths = 0;
            for (int k = 0; k < 3; k++) {
                auto u = e[k], v = e[(k + 1) % 3];
                int common = u.blocks & v.blocks;
                if (!common) continue;
                int j = 2 * bit(common);
                int shared = v.ends & (3 << j);
                if (bc(shared) != 1) throw logic_error("centre");
                s *= ep(bit(shared));
                paths++;
            }
            if (paths != 1) throw logic_error("path");
            Cell c{0, int(B.size()), s};
            if (!cells.emplace(make_pair(mask, -1), c).second) throw logic_error("repeated B");
            BTriple b;
            b.mask = mask;
            B.push_back(b);
        }
    }

    // Boundary of an actual four-edge matching on the universal
    // ten-vertex core and at most two independent outside vertices.
    // The exterior placeholders 10 and 11 are interchangeable.
    void quadruple() {
        Mask mask = 0;
        int ext = 0, p = -1, r = -1;
        for (int i : chosen) {
            auto e = edges[i];
            mask |= e.mask;
            if (e.external == 1) p = e.p;
            if (e.external == 2) r = e.p;
            if (e.external) ext++;
        }
        if (p < 0 && r >= 0) return; // the single attachment is already named by vertex 10
        if (ext == 2 && (p ^ 1) == r) return; // would give six disjoint edges
        vector<Cell> terms;
        for (int j = 0; j < 4; j++) {
            Mask sub = 0;
            int at = -1, blocks = 0, num = 0;
            for (int k = 0; k < 4; k++)
                if (k != j) {
                    auto e = edges[chosen[k]];
                    blocks |= e.blocks;
                    sub |= e.mask;
                    if (e.external) {
                        at = e.p;
                        num++;
                    }
                }
            if (blocks != 31) continue;
            if (num > 1) throw logic_error("relative face with two attachments");
            Cell c = cells.at({sub, at});
            if (j % 2) c.sign = -c.sign;
            terms.push_back(c);
        }
        if (terms.empty()) return;
        if (terms.size() > 3) throw logic_error("four survivors");
        counts[ext][terms.size()]++;
        sort(terms.begin(), terms.end(),
             [](auto x, auto y) { return tie(x.kind, x.index) < tie(y.kind, y.index); });
        auto x = terms[0];
        if (ext == 2) {
            if (terms.size() != 1 || x.kind != 1) throw logic_error("outside pair");
            auto &a = A.at(x.index);
            if (a.v != p && a.v != r) throw logic_error("outside pair endpoint");
            a.loose |= 1 << (a.v == p ? r : p);
            return;
        }
        if (terms.size() == 1) {
            if (ext != 1) throw logic_error("unary");
            if (x.kind == 0)
                B.at(x.index).kill |= 1 << p;
            else
                A.at(x.index).kill |= mask ^ A.at(x.index).mask;
            return;
        }
        auto y = terms[1];
        if (terms.size() == 3) {
            auto z = terms[2];
            if (ext || x.sign != y.sign || x.sign != z.sign) throw logic_error("ternary");
            auto &b = B.at(x.index);
            if (b.trio) throw logic_error("second ternary");
            b.trio = mask ^ b.mask;
            b.trio1 = y.index;
            b.trio2 = z.index;
            return;
        }
        if (x.kind == 0 && y.kind == 1) {
            auto &b = B.at(x.index);
            if (ext != 1 || b.degree >= 2 || A.at(y.index).v != p) throw logic_error("A-B");
            b.alter[b.degree++] = -x.sign * y.sign * (y.index + 1);
            return;
        }
        if (x.sign == y.sign) throw logic_error("opposite signs required");
        if (x.kind == 1) {
            auto &a = A.at(x.index);
            auto &b = A.at(y.index);
            if (ext != 1 || a.v != p || b.v != p || a.degree >= 2 || b.degree >= 2)
                throw logic_error("A-A");
            a.alt[a.degree++] = y.index;
            b.alt[b.degree++] = x.index;
        } else {
            auto &b = B.at(y.index);
            if (ext || b.num >= 5) throw logic_error("B-B");
            b.tee[b.num] = mask ^ b.mask;
            b.target[b.num++] = x.index;
        }
    }

    void visit(int goal, int size = 0, int start = 0, int used = 0, int blocks = 0) {
        if (size == goal) {
            if (blocks == 31) {
                if (goal == 3)
                    triple();
                else
                    quadruple();
            }
            return;
        }
        for (int i = start; i < int(edges.size()); i++) {
            auto e = edges[i];
            if (used & e.ends) continue;
            chosen[size] = i;
            visit(goal, size + 1, i + 1, used | e.ends, blocks | e.blocks);
        }
    }
    void build() {
        for (int j = 1; j < 10; j++)
            for (int i = 0; i < j; i++)
                if (block(i) != block(j)) {
                    edges.push_back(
                        {(1 << i) | (1 << j), block(i) | block(j), 0, -1, edge(i, j)});
                }
        for (int j = 10; j <= 11; j++)
            for (int i = 0; i < 10; i++) {
                edges.push_back({(1 << i) | (1 << j), block(i), j - 9, i, 0});
            }
        visit(3);
        visit(4);
        if (B.size() != 960 || A.size() != 480) throw logic_error("templates");
        for (auto &b : B)
            if (b.degree != 2 || bc(b.kill) != 2) throw logic_error("B counts");
        for (auto &a : A)
            if (a.degree != 2 || bc(a.loose) != 4 || __builtin_popcountll(a.kill) != 4)
                throw logic_error("A counts");
        if (counts[0][1] != 0 || counts[0][2] != 2400 || counts[0][3] != 320 ||
            counts[1][1] != 3840 || counts[1][2] != 2400 || counts[1][3] != 0 ||
            counts[2][1] != 3840 || counts[2][2] != 0 || counts[2][3] != 0)
            throw logic_error("boundary counts");
        for (int i = 0; i < 3; i++) {
            cout << "external " << i << " unary " << counts[i][1] << " binary " << counts[i][2]
                 << " ternary " << counts[i][3] << endl;
        }
    }
};
void init10() { TemplateBuilder().build(); }
// First collapse ordinary equalities among B variables. A relation
// is present if its anchoring triple and its one extra edge are.
struct InternalReduction {
    int parent[960];
    int head[960], rels[320], surv[960], n, nrels, ng;
    int zero[960];
    int find(int j) {
        while (j != parent[j]) {
            parent[j] = parent[parent[j]];
            j = parent[j];
        }
        return j;
    }
    void merge(int a, int b) {
        a = find(a);
        b = find(b);
        if (a != b) parent[max(a, b)] = min(a, b);
    }
    void prepare(Mask graph) {
        n = nrels = ng = 0;
        for (int i = 0; i < 960; i++)
            if ((B[i].mask & graph) == B[i].mask) {
                parent[i] = i;
                surv[n++] = i;
            }
        for (int k = 0; k < n; k++) {
            int i = surv[k];
            auto &x = B[i];
            for (int j = 0; j < x.num; j++)
                if (x.tee[j] & graph) merge(i, x.target[j]);
            if (x.trio & graph) {
                if (nrels >= 320) throw logic_error("ternary overflow");
                rels[nrels++] = i;
            }
        }
        for (int k = 0; k < n; k++) {
            int i = surv[k], j = find(i);
            if (j == i) {
                head[i] = ng++;
                zero[head[i]] = 0;
            } else
                head[i] = head[j];
            zero[head[i]] |= B[i].kill;
        }
    }
};
Mask based(const Graph &g, const int *p) {
    Mask x = 0;
    for (int j = 1; j < 10; j++)
        for (int i = 0; i < j; i++)
            if (g.adj[p[i]] >> p[j] & 1) x |= edge(i, j);
    return x;
}
struct Ternary {
    int i, j, k;
    bool operator<(const Ternary &t) const { return tie(i, j, k) < tie(t.i, t.j, t.k); }
    bool operator==(const Ternary &t) const { return tie(i, j, k) == tie(t.i, t.j, t.k); }
};
struct Eq {
    int x, y, mask;
};
// Eliminate A components simultaneously for every possible set of
// active attachment points N. eqs stores signed equalities triggered
// by one point. Each ext entry (x,y,mask) says that x is set to zero
// if y names an active point with a neighbour outside different from
// an outside neighbour of some active point in mask.
struct Transfer {
    InternalReduction q;
    int n = 0;
    unsigned dead[961]; // mask of root labels killing an index
    int ap[480], zero[480], unmatched[480], link[480];
    vector<Ternary> tris;
    vector<Eq> eqs;
    vector<Eq> ext;
    int finda(int i) {
        while (ap[i] != i) {
            ap[i] = ap[ap[i]];
            i = ap[i];
        }
        return i;
    }
    void init(Mask mask) {
        q.prepare(mask);
        n = q.ng;
        eqs.clear();
        ext.clear();
        tris.clear();
        for (int i = 1; i <= n; i++)
            dead[i] = q.zero[i - 1];
        for (int j = 0; j < q.nrels; j++) {
            int i = q.rels[j];
            auto &b = B[i];
            int a = q.head[i] + 1, c = q.head[b.trio1] + 1, d = q.head[b.trio2] + 1;
            if (a > c) swap(a, c);
            if (c > d) swap(c, d);
            if (a > c) swap(a, c);
            tris.push_back({a, c, d});
        }
        sort(tris.begin(), tris.end());
        tris.erase(unique(tris.begin(), tris.end()), tris.end());
        // Only components with some attachment to a B-generator matter.

        for (int i = 0; i < 480; i++)
            if ((A[i].mask & mask) == A[i].mask) {
                ap[i] = i;
                zero[i] = !!(A[i].kill & mask);
                unmatched[i] = A[i].loose;
                link[i] = 0;
                for (int j : A[i].alt)
                    if (j < i && ((A[j].mask & mask) == A[j].mask)) {
                        int a = finda(j), b = finda(i);
                        if (a == b) continue;
                        if (a > b) swap(a, b);
                        ap[b] = a;
                        zero[a] |= zero[b];
                        unmatched[a] |= unmatched[b];
                    }
            }
        for (int k = 0; k < q.n; k++) {
            int i = q.surv[k], h = q.head[i] + 1;
            for (int opt : B[i].alter) {
                int a = finda(abs(opt) - 1), x = opt < 0 ? -h : h;
                int m = 1 << A[a].v;
                if (zero[a]) {
                    dead[h] |= m;
                    continue;
                }
                if (!link[a]) {
                    link[a] = x;
                    ext.push_back({h, m, unmatched[a]});
                } else if (link[a] != x) {
                    int u = link[a], v = x;
                    if (dead[h] & m) dead[abs(u)] |= m;
                    if (dead[abs(u)] & m) dead[h] |= m;
                    if (abs(u) > abs(v)) swap(u, v);
                    if (u < 0) {
                        u = -u;
                        v = -v;
                    }
                    eqs.push_back({u, v, m});
                }
            }
        }
    }
};
// Signed identifications at a fixed N. Zero is represented by index 0.
// Opposite identifications give 2x = 0. A constant ternary gives 3x = 0.
// Both conditions together give x = 0.
struct SignedQuotient {
    int parent[961];
    bool dbl[961], cub[961];
    int active[961], cnt;
    int find(int x) {
        if (abs(x) == parent[abs(x)]) return x;
        int u = abs(x), r = find(parent[u]);
        parent[u] = r;
        return x < 0 ? -r : r;
    }
    bool merge(int x, int y) {
        x = find(x);
        y = find(y);
        if (x == y) return false;
        if (x == -y) {
            int k = abs(x);
            if (dbl[k]) return false;
            dbl[k] = true;
            return true;
        }
        if (abs(x) < abs(y)) swap(x, y);
        int h = abs(x), k = abs(y);
        parent[h] = x < 0 ? -y : y;
        if (k) {
            dbl[k] |= dbl[h];
            cub[k] |= cub[h];
        }
        return true;
    }
    int init(const Transfer &t, int mask) {
        int n = t.n;
        cnt = 0;
        parent[0] = 0;
        for (int i = 1; i <= n; i++) {
            if (t.dead[i] & mask)
                parent[i] = 0;
            else {
                parent[i] = i;
                dbl[i] = cub[i] = false;
                active[cnt++] = i;
            }
        }
        for (auto e : t.eqs)
            if (e.mask & mask) merge(e.x, e.y);
        return cnt;
    }
    // Keep the original ternaries. After closure we only need to
    // rewrite the ones whose support has at least two nonzero terms
    // and which have not become ordinary identifications.
    int simple(const Transfer &t) {
        bool changed;
        do {
            changed = false;
            for (auto [i, j, k] : t.tris) {
                int a = find(i), b = find(j), c = find(k);
                if (!a) {
                    changed |= merge(b, -c);
                    continue;
                }
                if (!b) {
                    changed |= merge(a, -c);
                    continue;
                }
                if (!c) {
                    changed |= merge(a, -b);
                    continue;
                }
                if (a == -b) {
                    changed |= merge(c, 0);
                    continue;
                }
                if (b == -c) {
                    changed |= merge(a, 0);
                    continue;
                }
                if (a == -c) {
                    changed |= merge(b, 0);
                    continue;
                }
                if (a == b && b == c) cub[abs(a)] = true;
                if (a == b && dbl[abs(a)]) changed |= merge(c, 0);
                if (b == c && dbl[abs(b)]) changed |= merge(a, 0);
                if (a == c && dbl[abs(a)]) changed |= merge(b, 0);
            }
            for (int r = 0; r < cnt; r++) {
                int i = active[r];
                if (parent[i] == i && dbl[i] && cub[i]) changed |= merge(i, 0);
            }
        } while (changed);
        int variables = 0;
        for (int r = 0; r < cnt; r++) {
            int i = active[r];
            if (parent[i] == i && !cub[i]) variables++;
        }
        return variables;
    }
};
// Construct the remaining integer equations and collect the coordinates
// on which a second exterior edge may impose an additional zero. Free
// variables absent from every equation never affect torsion.
struct DiagonalCheck {
    static constexpr int MaxR = 400, MaxC = 400;
    int val[MaxR][MaxC];
    int ids[961];
    int height = 0, width = 0;
    int col(int i) {
        if (ids[i] < 0) {
            ids[i] = width++;
        }
        return ids[i];
    }
    void build(const Transfer &t, SignedQuotient &q, int mask, vector<int> &choices) {
        if (t.n > MaxC || int(t.tris.size()) + t.n > MaxR) throw logic_error("matrix capacity");
        fill(ids, ids + t.n + 1, -1);
        width = height = 0;
        for (int j = 0; j < q.cnt; j++) {
            int i = q.active[j];
            if (q.parent[i] != i) continue;
            if (q.cub[i] || q.dbl[i]) {
                fill(val[height], val[height] + t.n, 0);
                val[height++][col(i)] = q.cub[i] ? 3 : 2;
            }
        }
        for (auto [i, j, k] : t.tris) {
            int a = q.find(i), b = q.find(j), c = q.find(k);
            if (!a || !b || !c || (a == b && b == c)) continue;
            fill(val[height], val[height] + t.n, 0);
            for (int x : {a, b, c})
                val[height][col(abs(x))] += x < 0 ? -1 : 1;
            height++;
        }
        choices.clear();
        for (auto e : t.ext)
            if ((e.y & mask) && (e.mask & mask)) {
                int z = abs(q.find(e.x));
                if (z && ids[z] >= 0) choices.push_back(ids[z]);
            }
        sort(choices.begin(), choices.end());
        choices.erase(unique(choices.begin(), choices.end()), choices.end());
    }
    int a[MaxR][MaxC];
    // Setting generators to zero means deleting their columns from
    // these equations. Leaving zero columns gives the same torsion.
    // Euclidean steps isolate one diagonal entry at a time. Return its
    // negative upon finding an order other than 1 or 3. Otherwise the
    // return value is the rank, used below only for the unmodified case.
    int diagonal(int removed, const vector<int> &optional) {
        int m = height, n = width;
        for (int i = 0; i < m; i++) {
            std::copy(val[i], val[i] + width, a[i]);
            for (int z = removed; z; z &= z - 1)
                a[i][optional[bit(z)]] = 0;
        }
        int k = 0;
        while (k < m && k < n) {
            int absmin = 0, r = -1, c = -1;
            for (int i = k; i < m && absmin != 1; i++)
                for (int j = k; j < n; j++) {
                    int d = abs(a[i][j]);
                    if (!d) continue;
                    if (!absmin || d < absmin) {
                        r = i;
                        c = j;
                        absmin = d;
                    }
                    if (absmin == 1) break;
                }
            if (!absmin) break;
            if (r != k)
                for (int j = k; j < n; j++)
                    swap(a[k][j], a[r][j]);
            if (c != k)
                for (int i = k; i < m; i++)
                    swap(a[i][k], a[i][c]);
            bool redo = false;
            for (int i = k + 1; i < m; i++)
                if (a[i][k]) {
                    int d = a[i][k] / a[k][k];
                    for (int j = k; j < n; j++) {
                        long long x = a[i][j] - (long long)d * a[k][j];
                        if (x > 1000000 || x < -1000000) throw overflow_error("integer limit");
                        a[i][j] = int(x);
                    }
                    if (a[i][k]) redo = true;
                }
            if (redo) continue;
            if (absmin > 1) {
                for (int j = k + 1; j < n; j++) {
                    a[k][j] %= a[k][k];
                    if (a[k][j]) redo = true;
                }
                if (redo) continue;
                if (absmin != 3) return -absmin;
            }
            k++;
        }
        return k;
    }
};
struct AllCheck {
    Transfer t;
    SignedQuotient q;
    DiagonalCheck cert;
    vector<int> choices;
    long long cores = 0, cases = 0, nontriv = 0, matrices = 0, variants = 0, excluded = 0;
    long long hist[33]{};
    Mask current = 0;
    int must[10]{};
    bool ready = false;
    // If deleting p,r leaves a perfect matching, outside edges at
    // p and r must have the very same outside end, or the matching
    // could have size six. Only compute the test if it is needed.
    void prepare() {
        auto g = decode(10, current);
        int tmp[10];
        fill(must, must + 10, 0);
        for (int p = 0; p < 10; p++)
            for (int r = p + 1; r < 10; r++) {
                if (perfect(g, 1023 ^ (1 << p) ^ (1 << r), tmp)) {
                    must[p] |= 1 << r;
                    must[r] |= 1 << p;
                }
            }
        ready = true;
    }
    // Necessary condition for the indicated set of additional zeros.
    // A coordinate kept imposes equality of the outside ends for
    // every activating pair. Close those equalities transitively.
    // A coordinate deleted needs at least one remaining distinct pair.
    bool feasible(int mask, int choice) {
        if (!ready) prepare();
        int opt[15]{}, kept[10];
        for (int i = 0; i < 10; i++)
            kept[i] = ((1 << i) | must[i]) & mask;
        for (auto e : t.ext)
            if ((e.y & mask) && (e.mask & mask)) {
                int j = abs(q.find(e.x));
                if (!j || cert.ids[j] < 0) continue;
                int col = cert.ids[j];
                int k = find(choices.begin(), choices.end(), col) - choices.begin();
                if (k >= int(choices.size())) throw logic_error("choice");
                if (choice >> k & 1) continue;
                int v = bit(e.y);
                kept[v] |= e.mask & mask;
                for (int x = e.mask & mask; x; x &= x - 1)
                    kept[bit(x)] |= e.y;
            }
        for (int k = 0; k < 10; k++)
            for (int i = 0; i < 10; i++)
                if (kept[i] >> k & 1) kept[i] |= kept[k];
        for (auto e : t.ext)
            if ((e.y & mask) && (e.mask & mask)) {
                int j = abs(q.find(e.x));
                if (!j || cert.ids[j] < 0) continue;
                int col = cert.ids[j];
                int k = find(choices.begin(), choices.end(), col) - choices.begin();
                if ((e.mask & mask) & ~kept[bit(e.y)]) opt[k] = 1;
            }
        for (int i = 0; i < int(choices.size()); i++)
            if ((choice >> i & 1) && !opt[i]) return false;
        return true;
    }
    // Return true only when the entire B quotient is killed by three.
    // All supersets then add only relations, apart from free A classes.
    bool test(int mask) {
        cases++;
        if (!q.init(t, mask)) return true;
        int n = q.simple(t);
        if (!n) return true;
        nontriv++;
        bool use = false;
        int total = 0;
        for (int r = 0; r < q.cnt; r++) {
            int i = q.active[r];
            if (q.parent[i] != i) continue;
            total++;
            if (q.dbl[i]) use = true;
        }
        if (!use)
            for (auto [i, j, k] : t.tris) {
                int a = q.find(i), b = q.find(j), c = q.find(k);
                if (a && b && c && !(a == b && b == c)) {
                    use = true;
                    break;
                }
            }
        if (!use) return false;
        matrices++;
        cert.build(t, q, mask, choices);
        hist[min(32, int(choices.size()))]++;
        int rank = cert.diagonal(0, choices);
        if (rank < 0) throw logic_error("unconditional diagonal");
        if (rank == total) return true;
        if (choices.size() > 14) throw logic_error("too many optional columns");
        for (int z = 1; z < 1 << int(choices.size()); z++) {
            variants++;
            rank = cert.diagonal(z, choices);
            if (rank < 0) {
                if (feasible(mask, z)) {
                    cerr << "core " << current << " active " << mask << " optional " << z
                         << " factor " << -rank << endl;
                    throw logic_error("feasible unexpected torsion");
                }
                excluded++;
            }
        }
        return false;
    }
    void rec(int mask, int start) {
        if (test(mask)) return;
        for (int i = start; i < 10; i++)
            if (!(mask >> i & 1)) rec(mask | (1 << i), i + 1);
    }
    void visit(const Graph &g) {
        int p[10];
        if (!perfect(g, 1023, p)) return;
        cores++;
        current = based(g, p);
        ready = false;
        t.init(current);
        // With graph leaves treated separately, each degree-one
        // vertex of the core must have at least one outside neighbour.
        int req = 0;
        for (int j = 0; j < 10; j++)
            if (g.deg[p[j]] == 1) req |= 1 << j;
        rec(req, 0);
    }
    void print() {
        cout << "cores " << cores << " cases " << cases << " nontrivial " << nontriv
             << " matrices " << matrices << " variants " << variants << " excluded " << excluded
             << endl;
    }
};

AllCheck check;
int main() {
    init10();
    auto nine = bases9();
    int count = 0;
    for (auto m : nine) {
        decode(9, m).extend(1, [&](const Graph &g) {
            count++;
            check.visit(g);
        });
    }
    cout << "ten-vertex graphs " << count << endl;
    check.print();
    if (count != 15345026 || check.cores != 15135731 || check.cases != 1840565839LL ||
        check.nontriv != 1055267588LL || check.matrices != 37313763 ||
        check.variants != 31451737)
        throw logic_error("coverage count");
    for (int i = 0; i < 33; i++)
        if (check.hist[i])
            cout << "optional columns " << i << " cases " << check.hist[i] << endl;
}
