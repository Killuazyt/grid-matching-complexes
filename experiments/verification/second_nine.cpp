// Nine-vertex ordinary graphs. Input from check_second_small.py.
// Use 4-matchings as generators and 3-matchings as relations, i.e.
// transpose the top boundary. Only verified integral unit pivots are used.
// Cases requiring any other operation return to the Python Smith check.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
using Row = std::vector<std::pair<int, int>>;
constexpr int n_edges = 36;
constexpr int n_triples = 1260;
constexpr int n_quads = 945;

struct Triple {
    Mask edges;
    std::array<Mask, 3> extension;
    std::array<std::pair<int, int>, 3> term;
};

int edge_number[9][9];
std::vector<std::pair<int, int>> edges;
std::map<Mask, int> quads;
std::vector<Triple> triples;

// Generate matchings of K_9. A triple has three possible extensions,
// one for each pair of the three uncovered vertices.
void generate(int left, int first, int used, Mask mask) {
    if (left == 0) {
        if (__builtin_popcountll(mask) == 4) {
            int index = static_cast<int>(quads.size());
            quads.emplace(mask, index);
        } else {
            Triple t{};
            t.edges = mask;
            int k = 0;
            for (int j = 0; j < n_edges; ++j) {
                auto [u, v] = edges[j];
                if (((1 << u) | (1 << v)) & used) continue;
                Mask bit = Mask(1) << j;
                int sign = __builtin_popcountll(mask & (bit - 1)) % 2 ? -1 : 1;
                t.extension.at(k) = bit;
                t.term.at(k) = {quads.at(mask | bit), sign};
                ++k;
            }
            if (k != 3) throw std::logic_error("wrong extension count");
            triples.push_back(t);
        }
        return;
    }
    for (int j = first; j < n_edges; ++j) {
        auto [u, v] = edges[j];
        int ends = (1 << u) | (1 << v);
        if (!(ends & used)) {
            generate(left - 1, j + 1, used | ends, mask | (Mask(1) << j));
        }
    }
}

struct Reduction {
    // A row stored at generator j gives j as a linear combination of
    // generators solved strictly later, or still unsolved. Stamps permit
    // resetting this table without clearing a thousand rows per graph.
    std::uint64_t graph = 0, solved[n_quads]{};
    Row rule[n_quads];
    int value[n_quads]{}, touched[n_quads]{};
    std::uint64_t stamp = 0, flag[n_quads]{};

    void normalize(Row &r) {
        auto ready = [this](auto x) { return solved[x.first] == graph; };
        if (std::none_of(r.begin(), r.end(), ready)) return;
        for (auto [j, a] : r) {
            if (solved[j] == graph) normalize(rule[j]);
        }
        ++stamp;
        int n = 0;
        auto add = [&](int j, std::int64_t a) {
            if (flag[j] != stamp) {
                flag[j] = stamp;
                value[j] = 0;
                touched[n++] = j;
            }
            std::int64_t sum = value[j] + a;
            if (sum > 1000000 || sum < -1000000) {
                throw std::overflow_error("retry with a different order");
            }
            value[j] = static_cast<int>(sum);
        };
        for (auto [j, a] : r) {
            if (solved[j] == graph) {
                for (auto [k, b] : rule[j]) add(k, std::int64_t(a) * b);
            } else {
                add(j, a);
            }
        }
        r.clear();
        for (int i = 0; i < n; ++i) {
            int j = touched[i];
            if (value[j]) r.emplace_back(j, value[j]);
        }
    }

    bool solve(Row &r) {
        normalize(r);
        if (r.empty()) return true;
        auto p = std::find_if(r.begin(), r.end(),
                              [](auto x) { return std::abs(x.second) == 1; });
        if (p == r.end()) return false;
        auto [j, a] = *p;
        r.erase(p);
        if (solved[j] == graph) throw std::logic_error("duplicate pivot");
        solved[j] = graph;
        rule[j].clear();
        for (auto [k, b] : r) rule[j].emplace_back(k, -a * b);
        return true;
    }

    void reduce(std::vector<Row> &relations) {
        while (!relations.empty()) {
            std::size_t kept = 0;
            for (std::size_t i = 0; i < relations.size(); ++i) {
                if (solve(relations[i])) continue;
                if (kept != i) std::swap(relations[kept], relations[i]);
                ++kept;
            }
            if (kept == relations.size()) break;
            relations.resize(kept);
        }
    }

    // Return 0 for a free cokernel, 1 for nonzero elementary 3-torsion,
    // and -1 if no certificate was obtained in this vertex order.
    int check(Mask mask) {
        ++graph;
        std::array<std::array<std::uint16_t, n_triples>, 4> order;
        int counts[4]{};
        for (int i = 0; i < n_triples; ++i) {
            const auto &t = triples[i];
            if ((mask & t.edges) != t.edges) continue;
            int n = static_cast<int>(bool(t.extension[0] & mask))
                  + static_cast<int>(bool(t.extension[1] & mask))
                  + static_cast<int>(bool(t.extension[2] & mask));
            if (n) order[n][counts[n]++] = i;
        }
        Row work;
        work.reserve(8);
        std::vector<Row> pending;
        for (int n = 1; n <= 3; ++n) {
            for (int j = 0; j < counts[n]; ++j) {
                const auto &t = triples[order[n][j]];
                work.clear();
                for (int i = 0; i < 3; ++i) {
                    if (t.extension[i] & mask) work.push_back(t.term[i]);
                }
                if (!solve(work)) pending.push_back(work);
            }
        }
        reduce(pending);
        if (pending.empty()) return 0;
        for (auto &row : pending) {
            for (auto &x : row) {
                if (x.second % 3) return -1;
                x.second /= 3;
            }
        }
        // A unit reduction of the divided matrix certifies that all
        // nonzero Smith entries before division were exactly three.
        reduce(pending);
        return pending.empty() ? 1 : -1;
    }
} reduction;

Mask permute(Mask mask) {
    constexpr int permutation[9] = {8, 3, 0, 6, 7, 1, 4, 5, 2};
    Mask out = 0;
    for (int j = 0; j < n_edges; ++j) {
        if (!((mask >> j) & 1)) continue;
        auto [a, b] = edges[j];
        int x = permutation[a], y = permutation[b];
        if (x > y) std::swap(x, y);
        out |= Mask(1) << edge_number[x][y];
    }
    return out;
}

// The optional second_cores check requires all positive or undecided masks.
bool print_cores = false;
int count8 = 0, count9 = 0, three = 0, pending = 0;

void check_graph(Mask mask) {
    ++count9;
    Mask current = mask;
    for (int retry = 0; retry < 6; ++retry) {
        int result = -1;
        try {
            result = reduction.check(current);
        } catch (const std::overflow_error &) {
            // The next check starts a fresh table, using another order.
        }
        if (result >= 0) {
            if (print_cores && result) std::cout << "torsion " << mask << '\n';
            three += result;
            return;
        }
        current = permute(current);
    }
    ++pending;
    std::cout << "pending " << mask << '\n';
}

// Every target graph has a minimum-degree vertex whose removal drops
// the other degrees by at most one. Retaining duplicates is harmless.
void extend(int n, Mask mask) {
    int degree[9]{};
    for (int j = 0; j < n_edges; ++j) {
        if (!((mask >> j) & 1)) continue;
        auto [a, b] = edges[j];
        ++degree[a];
        ++degree[b];
    }
    int minimum = *std::min_element(degree, degree + n);
    for (int s = 0; s < (1 << n); ++s) {
        int k = __builtin_popcount(s);
        if (k < n - 6 || k > minimum + 1) continue;
        Mask next = mask;
        bool valid = true;
        for (int v = 0; v < n; ++v) {
            if (degree[v] + ((s >> v) & 1) < k) {
                valid = false;
                break;
            }
            if ((s >> v) & 1) next |= Mask(1) << edge_number[v][n];
        }
        if (!valid) continue;
        if (n == 7) {
            ++count8;
            extend(8, next);
        } else {
            check_graph(next);
        }
    }
}

int main(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "--cores")
        print_cores = true;
    else if (argc != 1)
        throw std::invalid_argument("only --cores is supported");
    for (int v = 1; v < 9; ++v) {
        for (int u = 0; u < v; ++u) {
            edge_number[u][v] = static_cast<int>(edges.size());
            edges.emplace_back(u, v);
        }
    }
    generate(4, 0, 0, 0);
    generate(3, 0, 0, 0);
    if (quads.size() != n_quads || triples.size() != n_triples) {
        throw std::logic_error("matching counts");
    }
    int input, count = 0;
    while (std::cin >> input) {
        if (input < 0 || input >= (1 << 21)) throw std::logic_error("seven-mask");
        Mask mask = 0;
        int r = 0;
        for (int u = 0; u < 7; ++u) {
            for (int v = u + 1; v < 7; ++v) {
                if ((input >> r++) & 1) mask |= Mask(1) << edge_number[u][v];
            }
        }
        extend(7, mask);
        ++count;
    }
    std::cout << "totals " << count << ' ' << count8 << ' ' << count9 << ' '
              << three << ' ' << pending << '\n';
}
