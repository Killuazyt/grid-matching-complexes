// Signed audit of the two edge orders in SCOPE-20261018-c4be8d96c6fd.
// Regenerate both Morse matrices independently from the grid.
// No downloaded files, third-party headers or expected ranks in the reduction.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstddef>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
using Coeff = std::int64_t;
using Vector = std::map<int, Coeff>;
using Id = int;

static void check(bool ok, const char *reason) {
    if (!ok) throw std::runtime_error(reason);
}
static Mask bit(int i) { return Mask(1) << i; }
static int cardinality(Mask f) {
    int n = 0;
    for (; f; f &= f - 1) ++n;
    return n;
}

// A decision diagram for a family of subsets of the remaining edges.
// 0 is the empty family. Initially leaf 1 denotes the empty suffix.
// In the final diagram leaf 1 means critical, and 2+i means matched at i.
// Nonempty nodes have two branches even if these have identical suffixes.
struct Node {
    Id no, yes;
    Mask count;
    bool critical;
};
struct Sweep {
    static constexpr int N = 47;
    std::array<Mask, N> endpoint{};
    std::array<int, N> variable{};
    std::array<Mask, N + 1> live{};
    std::map<Mask, Id> generation[N];
    std::vector<Node> pool;
    std::map<std::pair<Id,Id>, Id> intern;
    std::map<std::pair<Id,Id>, Id> cache[3];
    std::map<std::pair<Id,int>, Id> tags;
    std::map<Id, Id> answers;
    std::vector<Mask> rows, columns;
    Id root;

    explicit Sweep(bool reverse) {
        int k = 0;
        for (int i = 0; i < 30; ++i) {
            if (i < 20) endpoint[k++] = bit(i) | bit(i + 10);
            if (i % 10 < 9) endpoint[k++] = bit(i) | bit(i + 1);
        }
        check(k == N, "wrong graph");
        for (int d = N - 1; d >= 0; --d) {
            variable[d] = reverse ? N - 1 - d : d;
            live[d] = live[d + 1] | endpoint[variable[d]];
        }
        for (int j = 0; j < N+2; ++j)
            pool.push_back({0, 0, j == 0 ? Mask(0) : Mask(1), j == 1});
        Id all = family(0, 0);
        root = colour(all, 0);
        check(pool[root].count == pool[all].count, "face count changed");
        enumerate(root, 0, 0);
        std::sort(rows.begin(), rows.end());
        std::sort(columns.begin(), columns.end());
    }

    Id node(Id a, Id b) {
        if (!a && !b) return 0;
        check(pool.size() < std::size_t(std::numeric_limits<Id>::max()), "node index overflow");
        auto it = intern.emplace(std::make_pair(a,b), int(pool.size()));
        if (it.second) pool.push_back({a, b, pool[a].count + pool[b].count,
                                     pool[a].critical || pool[b].critical});
        return it.first->second;
    }

    Id family(int d, Mask busy) {
        if (d == N) return 1;
        busy &= live[d];
        auto &entry = generation[d][busy];
        if (entry) return entry;
        Mask ends = endpoint[variable[d]];
        Id a = family(d + 1, busy);
        Id b = (busy & ends) ? 0 : family(d + 1, busy | ends);
        return entry = node(a,b);
    }

    enum Op { Minus, Intersect, DisjointUnion };
    Id apply(Id a, Id b, Op op) {
        if (op == Minus && a == b) return 0;
        if (op == Intersect && a == b) return a;
        if (!a) return op == DisjointUnion ? b : 0;
        if (!b) return op == Intersect ? 0 : a;
        check(a >= N+2 && b >= N+2, "bad leaf or overlapping families");
        auto &entry = cache[op];
        auto key = std::make_pair(a,b);
        auto it = entry.find(key);
        if (it != entry.end()) return it->second;
        Node x = pool[a], y = pool[b];
        Id l = apply(x.no, y.no, op);
        Id r = apply(x.yes, y.yes, op);
        return entry[key] = node(l,r);
    }

    Id tag(Id u, int i) {
        if (!u) return 0;
        if (u == 1) return 2+i;
        auto &memo = tags[{u,i}];
        if (memo) return memo;
        Node x = pool[u];
        return memo = node(tag(x.no,i), tag(x.yes,i));
    }

    // Both copies of the intersection are paired now. All later
    // comparisons preserve the current bit, so the two differences
    // may be processed independently. Each node has a fixed depth.
    Id colour(Id u, int d) {
        if (!u || d == N) return u;
        auto &memo = answers[u];
        if (memo) return memo;
        Node x = pool[u];
        Id fixed = tag(apply(x.no, x.yes, Intersect), variable[d]);
        Id l = colour(apply(x.no, x.yes, Minus), d+1);
        Id r = colour(apply(x.yes, x.no, Minus), d+1);
        return memo = node(apply(fixed, l, DisjointUnion),
                           apply(fixed, r, DisjointUnion));
    }

    void enumerate(Id u, int d, Mask f) {
        if (!pool[u].critical) return;
        if (d == N) {
            int k = cardinality(f);
            check(u == 1 && (k == 10 || k == 11), "unexpected critical dimension");
            (k == 10 ? rows : columns).push_back(f);
        } else {
            enumerate(pool[u].no, d+1, f);
            enumerate(pool[u].yes, d+1, f | bit(variable[d]));
        }
    }

    int label(Mask f) const {
        Id u = root;
        for (int i : variable) u = (f & bit(i)) ? pool[u].yes : pool[u].no;
        check(0 < u && u < N+2, "nonmatching or missing terminal");
        return u-2;
    }
};

struct Signed {
    const Sweep &tree;
    std::unordered_map<Mask,Id> memo;
    std::map<Vector,Id> vectors;
    std::vector<Vector> lookup;

    explicit Signed(const Sweep &t) : tree(t) {
        store({});
        for (int j=0; j<int(t.rows.size()); ++j)
            memo.emplace(t.rows[j],store({{j,1}}));
    }
    Id store(const Vector &v) {
        check(lookup.size() < std::size_t(std::numeric_limits<Id>::max()), "vector index overflow");
        auto it = vectors.emplace(v, int(lookup.size()));
        if (it.second) lookup.push_back(v);
        return it.first->second;
    }

    static void add(Vector &v, int i, Coeff x, int sign) {
        constexpr Coeff limit = std::numeric_limits<Coeff>::max();
        check(x >= -limit, "input out of signed range");
        Coeff b = sign == 1 ? x : -x;
        Coeff &a = v[i];
        check(b >= 0 ? a <= limit-b : a >= -limit-b, "integer overflow");
        a += b;
        if (!a) v.erase(i);
    }

    // Increasing original edge numbers orient every face in both runs.
    // For a lower partner F of U, solve the unit relation dU for F.
    // The factor is minus the sign of F in dU. For a critical U, just
    // take its entire boundary.
    Vector drop(Mask top, Mask omit, int factor) {
        Vector result;
        int sign = factor;
        for (Mask t=top; t; t &= t-1) {
            Mask e = t & -t;
            if (e != omit) {
                Id key = projection(top ^ e);
                for (auto [i,z] : lookup[key]) add(result,i,z,sign);
            }
            sign = -sign;
        }
        return result;
    }

    Id projection(Mask f) {
        auto ins = memo.emplace(f, -1);
        if (!ins.second) {
            check(ins.first->second >= 0, "gradient cycle");
            return ins.first->second;
        }
        int i = tree.label(f);
        check(i >= 0, "missing critical generator");
        Mask e = bit(i);
        Id id = 0; // an upper partner projects to zero
        if (!(e & f)) {
            int factor = cardinality(f & (e-1)) % 2 ? 1 : -1;
            id = store(drop(f|e,e,factor));
        }
        return memo.at(f) = id;
    }

    void write() {
        std::cout << "faces " << tree.pool[tree.root].count << '\n';
        std::cout << "targets";
        for (Mask v : tree.rows) std::cout << ' ' << v;
        std::cout << '\n';
        for (Mask top : tree.columns) {
            Vector v = drop(top,0,1);
            std::cout << top;
            for (auto [i,z] : v) std::cout << ' ' << i << ':' << z;
            std::cout << '\n';
        }
    }
};
int main(int argc, char **argv) {
    check(argc == 2, "expected ascending or descending");
    std::string order = argv[1];
    check(order == "ascending" || order == "descending", "invalid edge order");
    Sweep s(order == "descending");
    Signed(s).write();
}
