// Matching number five on exactly ten vertices.
// Relative chains modulo the five base-edge stars. See second-ten.md.
// Input is the complete stream of seven-vertex orbit representatives.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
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
// A relative triple meets every one of the five base edges, without
// using any of those edges itself. Each relation below is recorded at
// its largest indexed triple. Only one further edge then needs testing.
struct Generator {
    Mask mask = 0;
    Mask extra[6]{};
    int target[6]{}, length = 0;
    Mask third = 0;
    int a = 0, b = 0;
};
vector<Generator> generators;

// Work on the complete ten-vertex graph once. The ordinary simplicial
// boundary gives the signs. A spanning set of two-term equations will
// determine a consistent reorientation on all 960 triples.
struct Templates {
    struct Edge {
        int vertices, blocks;
        Mask flag;
    };
    vector<Edge> edges;
    map<Mask, int> ids;
    vector<vector<pair<int, int>>> signed_graph;
    vector<array<int, 3>> rows;
    int orientation[960]{};
    void triple(Mask m) {
        ids[m] = generators.size();
        Generator a;
        a.mask = m;
        generators.push_back(a);
    }
    void quadruple(Mask m) {
        vector<int> row;
        int sign = 1;
        for (Mask a = m; a; a &= a - 1) {
            auto it = ids.find(m ^ (a & -a));
            if (it != ids.end()) row.push_back(sign * (it->second + 1));
            sign = -sign;
        }
        if (row.empty()) return;
        if (row.size() != 2 && row.size() != 3) throw logic_error("boundary length");
        sort(row.begin(), row.end(), [](int x, int y) { return abs(x) > abs(y); });
        int i = abs(row[0]) - 1, j = abs(row[1]) - 1;
        auto &g = generators.at(i);
        if (row.size() == 2) {
            int mul = (row[0] > 0) == (row[1] > 0) ? -1 : 1;
            signed_graph.at(i).emplace_back(j, mul);
            signed_graph.at(j).emplace_back(i, mul);
            if (g.length >= 6) throw logic_error("too many pairs");
            g.extra[g.length] = m ^ g.mask;
            g.target[g.length++] = j;
        } else {
            if (g.third) throw logic_error("two ternaries");
            g.third = m ^ g.mask;
            g.a = j;
            g.b = abs(row[2]) - 1;
            rows.push_back({row[0], row[1], row[2]});
        }
    }
    void enumerate(int goal, int start = 0, int used = 0, int blocks = 0, Mask mask = 0) {
        if (!goal) {
            if (blocks != 31) return;
            if (__builtin_popcountll(mask) == 3)
                triple(mask);
            else
                quadruple(mask);
            return;
        }
        for (int j = start; j < int(edges.size()); j++) {
            const auto &e = edges[j];
            if (!(e.vertices & used))
                enumerate(goal - 1, j + 1, used | e.vertices, blocks | e.blocks, mask | e.flag);
        }
    }
    void colour(int i, int sign) {
        if (orientation[i]) {
            if (orientation[i] != sign) throw logic_error("inconsistent pair");
            return;
        }
        orientation[i] = sign;
        for (auto [j, a] : signed_graph[i])
            colour(j, sign * a);
    }
    void build() {
        for (int v = 1; v < 10; v++)
            for (int u = 0; u < v; u++)
                if (u / 2 != v / 2) {
                    edges.push_back(
                        {(1 << u) | (1 << v), (1 << (u / 2)) | (1 << (v / 2)), edge(u, v)});
                }
        enumerate(3);
        if (generators.size() != 960) throw logic_error("triple count");
        signed_graph.resize(960);
        enumerate(4);
        int pairs = 0;
        for (int i = 0; i < 960; i++) {
            if (!orientation[i]) colour(i, 1);
            pairs += generators[i].length;
        }
        for (const auto &r : rows) {
            auto normalize = [&](int x) { return (x < 0 ? -1 : 1) * orientation[abs(x) - 1]; };
            if (normalize(r[0]) != normalize(r[1]) || normalize(r[1]) != normalize(r[2]))
                throw logic_error("ternary signs");
        }
        if (rows.size() != 320 || pairs != 2400) throw logic_error("relation count");
        cout << "templates " << generators.size() << " " << pairs << " " << rows.size() << endl;
    }
};

// Only unit pivots, or a separated diagonal entry of magnitude three,
// are accepted. Euclidean reduction is restarted on a smaller remainder.
// It is unnecessary to sort the resulting diagonal by divisibility.
struct Matrix {
    int a[320][960]{};
    bool check(int m, int n, int &threes) {
        int k = 0;
        while (k < m && k < n) {
            int best = 0, r = -1, c = -1;
            for (int i = k; i < m && best != 1; i++)
                for (int j = k; j < n; j++) {
                    int x = abs(a[i][j]);
                    if (!x) continue;
                    if (!best || x < best) {
                        best = x;
                        r = i;
                        c = j;
                    }
                    if (x == 1) break;
                }
            if (!best) return true;
            if (r != k)
                for (int j = k; j < n; j++)
                    swap(a[r][j], a[k][j]);
            if (c != k)
                for (int i = k; i < m; i++)
                    swap(a[i][c], a[i][k]);
            bool restart = false;
            for (int i = k + 1; i < m; i++)
                if (a[i][k]) {
                    int q = a[i][k] / a[k][k];
                    for (int j = k; j < n; j++) {
                        int64_t value = a[i][j] - int64_t(q) * a[k][j];
                        if (value > 1000000 || value < -1000000)
                            throw overflow_error("coefficient");
                        a[i][j] = int(value);
                    }
                    if (a[i][k]) restart = true;
                }
            if (restart) continue;
            if (best > 1) {
                for (int j = k + 1; j < n; j++) {
                    a[k][j] %= a[k][k];
                    if (a[k][j]) restart = true;
                }
                if (restart) continue;
                if (best != 3) return false;
                threes++;
            }
            ++k;
        }
        return true;
    }
};

struct Verifier {
    int parent[960], id[960], present[960], ternary[320];
    bool print_cores = false;
    int count = 0, eligible = 0;
    int distrib[321]{};
    Matrix matrix;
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
    // A negative answer to query means there is no perfect matching.
    // Otherwise the integer returned is the multiplicity of the factor 3.
    int query(const Graph &g) {
        int p[10];
        if (!perfect(g, 1023, p)) return -1;
        Mask mask = 0;
        for (int j = 1; j < 10; j++)
            for (int i = 0; i < j; i++)
                if (g.adj[p[i]] >> p[j] & 1) mask |= edge(i, j);
        int n = 0, m = 0;
        for (int i = 0; i < 960; i++) {
            const auto &x = generators[i];
            if ((x.mask & mask) != x.mask) continue;
            parent[i] = i;
            present[n++] = i;
            // Every target index is smaller than i and was already
            // initialized, since the fourth edge is present.
            for (int j = 0; j < x.length; j++)
                if (x.extra[j] & mask) merge(i, x.target[j]);
            if (x.third & mask) {
                if (m >= 320) throw logic_error("ternary count");
                ternary[m++] = i;
            }
        }
        int cols = 0;
        for (int i = 0; i < n; i++) {
            int u = present[i], v = find(u);
            id[u] = u == v ? cols++ : id[v];
        }
        for (int j = 0; j < m; j++) {
            int i = ternary[j];
            const auto &x = generators[i];
            fill(matrix.a[j], matrix.a[j] + cols, 0);
            matrix.a[j][id[i]]++;
            matrix.a[j][id[x.a]]++;
            matrix.a[j][id[x.b]]++;
        }
        int threes = 0;
        if (!matrix.check(m, cols, threes)) {
            cerr << "bad graph " << g.mask << endl;
            throw logic_error("unexpected diagonal factor");
        }
        return threes;
    }
    void check(const Graph &g) {
        ++count;
        int threes = query(g);
        if (threes < 0) return;
        ++eligible;
        ++distrib[threes];
        if (!print_cores || !threes) return;
        // Every positive graph either admits a one-edge deletion
        // retaining both properties or appears in the output.
        for (Mask m = g.mask; m; m &= m - 1) {
            Mask bit = m & -m;
            if (query(decode(10, g.mask ^ bit)) > 0) return;
        }
        cout << "core " << g.mask << ' ' << threes << '\n';
    }
} verifier;

int main(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "--cores")
        verifier.print_cores = true;
    else if (argc != 1)
        throw std::invalid_argument("only --cores is supported");
    Templates().build();
    auto nine = bases9();
    for (auto m : nine)
        decode(9, m).extend(1, [](const Graph &g) { verifier.check(g); });
    cout << "graphs " << verifier.count << " cores " << verifier.eligible << endl;
    if (verifier.count != 15345026 || verifier.eligible != 15135731)
        throw logic_error("graph count");
    for (int j = 0; j <= 320; j++)
        if (verifier.distrib[j]) cout << j << " " << verifier.distrib[j] << endl;
}
