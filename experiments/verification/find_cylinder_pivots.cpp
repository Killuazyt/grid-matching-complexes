// Search for a certificate of unit pivots in cylinder_low_matrix.py output.
// Only the row and column sequence is retained. check_cylinder_pivots.cpp
// verifies it independently against the original matrix.
// Usage: finder n matrix.bin pivots.bin
// Build with Clang or GCC in C++17 mode on a little-endian machine.

#include <algorithm>
#include <climits>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

namespace {
using Integer = std::int64_t;
using Column = std::vector<std::pair<int, Integer>>;
using Indices = std::vector<int>;
using Score = std::tuple<double, int, int, int>;

void require(bool ok, const char *message) {
    if (!ok) throw std::runtime_error(message);
}

Integer combine(Integer a, Integer b, Integer c) {
    const __int128 x = __int128(a) + __int128(b) * c;
    constexpr auto limit = std::numeric_limits<Integer>::max();
    require(-limit <= x && x <= limit, "integer overflow");
    return Integer(x);
}

// A priority set for the indices 0,...,64^3-1. The nested bit sets allow
// us to project new columns through earlier pivots in increasing order.
struct PrioritySet {
    std::uint64_t top = 0, middle[64] = {}, low[4096] = {};
    void insert(int i) {
        low[i >> 6] |= 1ull << (i & 63);
        middle[i >> 12] |= 1ull << ((i >> 6) & 63);
        top |= 1ull << (i >> 12);
    }
    int pop() {
        const int i = __builtin_ctzll(top);
        const int j = (i << 6) + __builtin_ctzll(middle[i]);
        const int k = __builtin_ctzll(low[j]);
        low[j] &= low[j] - 1;
        if (!low[j]) {
            middle[i] &= middle[i] - 1;
            if (!middle[i]) top &= top - 1;
        }
        return (j << 6) + k;
    }
};

struct Options {
    double weight, initial, batch;
};

Options options(int n) {
    // The choices affect search time and fill-in only. Floating point
    // is used for choosing candidate pivots, never for checking a relation.
    switch (n) {
        case 13: return {3, .65, .08};
        case 14: return {4, 1, 1};
        case 15: return {3, .65, .08};
        case 16: return {4, .56, .04};
        case 17: return {3, .46, .045};
        case 18: return {5, .47, .04};
        case 19: return {3, .39, .045};
        case 20: return {5, .36, .04};
        default: throw std::runtime_error("length outside 13 through 20");
    }
}

void search(int n, const char *input, const char *certificate) {
    const Options opt = options(n);
    const std::uint32_t one = 1;
    require(*reinterpret_cast<const unsigned char *>(&one) == 1,
            "the search expects little-endian input and host");
    std::ifstream in(input, std::ios::binary);
    std::ofstream file(certificate, std::ios::binary);
    require(bool(in) && bool(file), "cannot open files");
    auto read = [&]() {
        int x;
        in.read(reinterpret_cast<char *>(&x), 4);
        require(bool(in), "truncated matrix");
        return x;
    };
    const int h = read(), w = read();
    require(0 < h && h <= 262144 && 0 < w && w <= 1000000,
            "invalid matrix dimensions");
    std::vector<std::streamoff> offset(w);
    Indices length(w), order(w);
    for (int j = 0; j < w; ++j) {
        length[j] = read();
        require(0 <= length[j] && length[j] <= h, "bad column length");
        offset[j] = in.tellg();
        in.seekg(8 * length[j], std::ios::cur);
    }
    std::iota(order.begin(), order.end(), 0);
    if (opt.initial < 1) {
        std::stable_sort(order.begin(), order.end(), [&](int i, int j) {
            return length[i] < length[j];
        });
    }

    std::vector<Column> col(w), solved;
    std::vector<Indices> incidence(h);
    Indices freq(h), rank(h, -1), rows, visited(w, -1), active;
    Indices keys, dirty(h, -1), todo;
    std::vector<Integer> magnitude(w), value(h);
    Integer nz = 0, stored = 0;
    int step = 0, loaded = 0;
    PrioritySet queued;

    // Add an original matrix column after reducing it modulo all prior
    // pivot expressions. dirty records whether a row has been enqueued.
    auto reconstruct = [&](int j) {
        keys.clear();
        auto apply = [&](int r, Integer b, Integer c) {
            if (dirty[r] != j) {
                dirty[r] = j;
                keys.push_back(r);
                if (rank[r] >= 0) queued.insert(rank[r]);
            }
            value[r] = combine(value[r], b, c);
        };
        in.seekg(offset[j]);
        for (int k = 0; k < length[j]; ++k) {
            const int r = read(), x = read();
            require(0 <= r && r < h && dirty[r] != j && x != 0,
                    "invalid sparse entry");
            apply(r, 1, x);
        }
        while (queued.top) {
            const int p = queued.pop(), r = rows[p];
            const Integer x = value[r];
            value[r] = 0;
            if (!x) continue;
            for (auto [s, y] : solved[p]) apply(s, x, y);
        }
        for (int r : keys) if (value[r]) {
            require(rank[r] < 0, "stale pivot row");
            col[j].emplace_back(r, value[r]);
            magnitude[j] = std::max(magnitude[j], std::abs(value[r]));
            value[r] = 0;
            ++freq[r];
            ++nz;
        }
    };

    // Each incidence list is allowed to contain stale entries. Rebuild
    // periodically to keep memory usage comparable to current support.
    auto rebuild = [&]() {
        stored = 0;
        for (auto &v : incidence) Indices().swap(v);
        for (int j : active) {
            auto &d = col[j];
            if (d.size()*2+100 < d.capacity()) d.shrink_to_fit();
            for (auto [r, x] : d) {
                incidence[r].push_back(j);
                ++stored;
            }
        }
        for (int i = 0; i < h; ++i) {
            require(int(incidence[i].size()) == freq[i], "row count mismatch");
        }
    };

    // Sparse Markowitz cost with a penalty for the largest coefficient.
    std::priority_queue<Score, std::vector<Score>, std::greater<Score>> heap;
    auto cost = [&](int i, int j) {
        const int f = freq[i], s = int(col[j].size());
        const double g = double(magnitude[j]);
        return (double(f-1)*(s-1)+.05*(f+s)) * std::pow(g, opt.weight);
    };
    auto offer = [&](int j) {
        int i = -1, best = std::numeric_limits<int>::max();
        for (auto [k, x] : col[j]) {
            if (std::abs(x) == 1 && freq[k] < best) {
                i = k;
                best = freq[k];
            }
        }
        if (i >= 0) heap.emplace(cost(i, j), best+int(col[j].size()), i, j);
    };
    auto refill = [&]() {
        while (!heap.empty()) heap.pop();
        for (int j : active) offer(j);
    };
    auto activate = [&]() {
        const double fraction = loaded ? opt.batch : opt.initial;
        const int to = std::min(w, loaded + std::max(1, int(w*fraction)));
        while (loaded < to) {
            const int j = order[loaded++];
            reconstruct(j);
            if (!col[j].empty()) active.push_back(j);
        }
        rebuild();
        refill();
        std::cout << "Loaded " << loaded << " of " << w << " columns, "
                  << step << " pivots." << std::endl;
    };

    activate();
    while (true) {
        if (heap.empty() || int(heap.size()) > 5*w ||
            (step > 0 && step % 128 == 0)) refill();
        if (stored > (n == 14 ? 4*nz+10000 : 3*nz+100000)) rebuild();
        if (heap.empty()) {
            if (loaded == w) break;
            activate();
            continue;
        }
        auto [score, size, i, j] = heap.top();
        heap.pop();
        if (!freq[i] || col[j].empty()) continue;
        if (cost(i, j) > score*1.1) {
            offer(j);
            continue;
        }
        Integer sign = 0;
        for (auto [r, x] : col[j]) {
            if (r == i) {
                sign = x;
                break;
            }
        }
        if (std::abs(sign) != 1) continue;
        file.write(reinterpret_cast<const char *>(&i), 4);
        file.write(reinterpret_cast<const char *>(&j), 4);
        rank[i] = step;
        rows.push_back(i);
        ++step;

        todo.clear();
        for (int t : incidence[i]) if (visited[t] != step) {
            visited[t] = step;
            if (t != j && !col[t].empty()) todo.push_back(t);
        }
        for (int t : todo) {
            Integer factor = 0;
            for (auto [r, x] : col[t]) {
                if (r == i) {
                    factor = -x*sign;
                    break;
                }
            }
            if (!factor) continue;
            keys.clear();
            for (auto [r, x] : col[t]) {
                keys.push_back(r);
                value[r] = x;
            }
            for (auto [r, y] : col[j]) {
                if (!value[r]) {
                    keys.push_back(r);
                    incidence[r].push_back(t);
                    ++stored;
                    ++freq[r];
                }
                value[r] = combine(value[r], factor, y);
                if (!value[r]) --freq[r];
            }
            nz -= int(col[t].size());
            col[t].clear();
            magnitude[t] = 0;
            for (int r : keys) if (value[r]) {
                magnitude[t] = std::max(magnitude[t], std::abs(value[r]));
                col[t].emplace_back(r, value[r]);
                value[r] = 0;
            }
            nz += int(col[t].size());
            if (col[t].size() < 75) offer(t);
        }

        Column replacement;
        replacement.reserve(col[j].size()-1);
        for (auto [r, x] : col[j]) {
            --freq[r];
            if (r != i) replacement.emplace_back(r, -sign*x);
        }
        solved.push_back(std::move(replacement));
        nz -= int(col[j].size());
        Column().swap(col[j]);
        Indices().swap(incidence[i]);
        require(freq[i] == 0, "pivot did not clear its row");
    }
    file.close();
    require(bool(file), "error writing pivots");
    if (n != 20) require(!nz, "the search left nonzero entries");
    std::cout << "Found " << step << " pivots in length " << n << ".\n";
}
} // namespace

int main(int argc, char **argv) {
    static_assert(CHAR_BIT == 8 && sizeof(int) == 4);
    try {
        require(argc == 4, "usage: finder n matrix.bin pivots.bin");
        search(std::stoi(argv[1]), argv[2], argv[3]);
    } catch (const std::exception &error) {
        std::cerr << "Search failed: " << error.what() << '\n';
        return 1;
    }
}
