// Direct checks on the augmented matching complexes of K12, K13, K14.
// No group action, character, or previously computed matrix is used.
//
// c++ -std=c++17 -O3 check_complete_direct.cpp -o direct
// ./direct 14            # F3 rank and reduced homology
// ./direct 14 --mod2     # F2 rank and reduced homology
// ./direct 14 --write X  # integral sparse columns, X-K14-d6.bin
//
// A matching of size k has simplicial degree k-1. Dk deletes one edge.
// A file contains little-endian signed 32-bit integers: rows, columns,
// then for each column its length and that many (zero-based row, value)
// pairs in increasing row order.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using namespace std;
using Face = array<unsigned char, 14>;  // vertex -> mate, or itself if free
using Counts = array<int, 15>;
using Column = vector<pair<int, int64_t>>;

void check(bool valid, const char* reason) {
    if (!valid) throw runtime_error(reason);
}

// Rank matchings by inspecting the smallest remaining vertex. On m vertices
// it is unmatched in the first T(m-1) cases. Each of the m-1 possible mates
// then contributes T(m-2) further cases, in increasing mate order.
int n;
Counts T{1, 1};
int pop_first(int& mask) {
    int i = __builtin_ctz(mask);
    mask ^= 1 << i;
    return i;
}

Face decode(int label) {
    Face f{};
    int mask = (1 << n) - 1;
    while (mask) {
        int i = pop_first(mask), t = __builtin_popcount(mask);
        if (label < T[t]) {
            f[i] = i;
            continue;
        }
        label -= T[t];
        int offset = label / T[t - 1], options = mask;
        label %= T[t - 1];
        while (offset-- > 0) pop_first(options);
        int j = pop_first(options);
        mask ^= 1 << j;
        f[i] = j;
        f[j] = i;
    }
    return f;
}

// If omit is specified, mark both endpoints of its edge as free.
int encode(const Face& f, int omit = -1) {
    int mask = (1 << n) - 1, label = 0;
    while (mask) {
        int i = pop_first(mask), j = f[i];
        if (i == j || i == omit || j == omit) continue;
        int t = __builtin_popcount(mask);
        label += T[t] + __builtin_popcount(mask & ((1 << j) - 1)) * T[t - 1];
        mask ^= 1 << j;
    }
    return label;
}

int edge_count(const Face& f) {
    int count = 0;
    for (int i = 0; i < n; ++i) count += f[i] > i;
    return count;
}

vector<Face> faces;
vector<vector<int>> critical;
vector<int> status;  // -1 upper, 1+upper label for lower, -2-row for critical

void pair_faces() {
    for (int m = 2; m <= n; ++m) T[m] = T[m - 1] + (m - 1) * T[m - 2];
    faces.resize(T[n]);
    status.resize(T[n]);
    critical.resize(n / 2 + 1);
    Counts raw{}, paired{};
    for (int id = 0; id < T[n]; ++id) {
        Face f = decode(id);
        for (int i = 0; i < n; ++i) check(f[i] < n && f[f[i]] == i, "bad mate");
        check(encode(f) == id, "bad face label");
        faces[id] = f;
        ++raw[edge_count(f)];
    }
    // Toggle in order of larger endpoint, then smaller endpoint.
    for (int j = 1; j < n; ++j) for (int i = 0; i < j; ++i) {
        for (int u = 0; u < T[n]; ++u) {
            if (status[u] || faces[u][i] != j) continue;
            int l = encode(faces[u], i);
            if (status[l]) continue;
            status[u] = -1;
            status[l] = u + 1;
            ++paired[edge_count(faces[u])];
        }
    }
    for (int id = 0; id < T[n]; ++id) if (!status[id]) {
        auto& list = critical[edge_count(faces[id])];
        status[id] = -2 - int(list.size());
        list.push_back(id);
    }
    cout << "K" << n << " faces " << T[n] << '\n';
    for (int k = 0; k <= n / 2; ++k) {
        int count = int(critical[k].size());
        check(raw[k] == count + paired[k] + paired[k + 1], "bad partition");
        cout << "size " << k << " raw " << raw[k] << " upper " << paired[k]
             << " critical " << count << '\n';
    }
}

// Orient each matching by increasing smaller endpoint.
template<class Visit>
void boundary(int id, Visit visit) {
    const Face& f = faces[id];
    int sign = 1;
    for (int i = 0; i < n; ++i) if (f[i] > i) {
        visit(encode(f, i), sign);
        sign = -sign;
    }
}

// Kill every upper partner u and its boundary. The lower partner l becomes
// the sum of the other facets t with coefficients -[du:l][du:t]. A
// dependency cycle would invalidate this triangular basis change.
vector<int> height;
vector<array<int, 7>> replacement;  // signed (1+label), zeros terminate

int visit_lower(int id) {
    if (status[id] < 0) return 0;
    if (height[id] > 0) return height[id];
    check(height[id] == 0, "cyclic dependency");
    height[id] = -1;
    int depth = 1, pivot = 0, used = 0;
    boundary(status[id] - 1, [&](int t, int sign) {
        if (t == id) pivot = sign;
        else if (status[t] != -1) {
            replacement[id][used++] = sign * (1 + t);
            depth = max(depth, 1 + visit_lower(t));
        }
    });
    check(abs(pivot) == 1, "bad pivot");
    for (int j = 0; j < used; ++j) replacement[id][j] *= -pivot;
    return height[id] = depth;
}

void check_dependencies() {
    height.resize(T[n]);
    replacement.resize(T[n]);
    int depth = 0, pairs = 0;
    for (int id = 0; id < T[n]; ++id) {
        pairs += status[id] > 0;
        depth = max(depth, visit_lower(id));
    }
    cout << "pairs " << pairs << " longest dependency path " << depth << endl;
}

// Project each boundary to the critical basis over Z, then pass the full
// column to a consumer. Bucket zero holds just the surviving critical faces.
template<class Consume>
void columns(int k, Consume consume) {
    int top = *max_element(height.begin(), height.end());
    vector<vector<int>> bucket(top + 1);
    vector<int64_t> coeff(T[n]);
    vector<unsigned char> queued(T[n]);
    Column column;
    auto push = [&](int id, int64_t c) {
        if (status[id] == -1) return;
        if (!queued[id]) {
            bucket[height[id]].push_back(id);
            queued[id] = 1;
        }
        coeff[id] += c;  // both operands were bounded by 2^48
        check(abs(coeff[id]) <= (int64_t{1} << 48), "large intermediate");
    };
    for (int u : critical[k]) {
        column.clear();
        boundary(u, push);
        for (int h = top; h >= 0; --h) {
            for (int id : bucket[h]) {
                int64_t c = coeff[id];
                coeff[id] = queued[id] = 0;
                if (!c) continue;
                if (h == 0) {
                    int row = -status[id] - 2;
                    check(row >= 0 && critical[k - 1].at(row) == id, "bad row");
                    column.emplace_back(row, c);
                } else {
                    for (int code : replacement[id]) {
                        if (!code) break;
                        push(abs(code) - 1, code < 0 ? -c : c);
                    }
                }
            }
            bucket[h].clear();
        }
        consume(column);
    }
}

void write_matrix(int k, const string& prefix) {
    string path = prefix + "-K" + to_string(n) + "-d" + to_string(k) + ".bin";
    ofstream out(path, ios::binary);
    check(bool(out), "cannot open output file");
    auto write = [&](int64_t x) {
        check(x >= numeric_limits<int32_t>::min() &&
              x <= numeric_limits<int32_t>::max(), "entry too large");
        uint32_t value = uint32_t(x);
        unsigned char bytes[4];
        for (int j = 0; j < 4; ++j) bytes[j] = value >> (8 * j);
        out.write(reinterpret_cast<const char*>(bytes), 4);
    };
    write(critical[k - 1].size());
    write(critical[k].size());
    int64_t nnz = 0, largest = 0;
    columns(k, [&](Column& column) {
        sort(column.begin(), column.end());
        write(column.size());
        nnz += column.size();
        for (const auto& [i, c] : column) {
            write(i);
            write(c);
            largest = max(largest, abs(c));
        }
    });
    out.close();
    check(bool(out), "matrix write failed");
    cout << path << " nnz " << nnz << " max abs " << largest << endl;
}

// Each 64-row block uses disjoint bit sets for +1 and -1. In F2 only
// the first set is used. Eliminate the largest nonzero row at each step.
struct Block {
    uint64_t plus = 0, minus = 0;
};
using Packed = vector<Block>;

template<int prime>
int rank_mod(int k) {
    int rows = int(critical[k - 1].size()), rank = 0;
    vector<Packed> pivots(rows);
    Packed v;
    columns(k, [&](const Column& column) {
        if (rank == rows) return;
        v.assign((rows + 63) / 64, {});
        for (const auto& [i, c] : column) {
            int residue = int((c % prime + prime) % prime);
            if (!residue) continue;
            Block& block = v[i / 64];
            (residue == 1 ? block.plus : block.minus) |= uint64_t{1} << (i % 64);
        }
        while (!v.empty()) {
            uint64_t present = v.back().plus | v.back().minus;
            if (!present) {
                v.pop_back();
                continue;
            }
            int bit = 63 - __builtin_clzll(present);
            bool negative = (v.back().minus >> bit) & 1;
            auto& q = pivots[64 * (v.size() - 1) + bit];
            if (q.empty()) {
                if (negative) for (auto& a : v) swap(a.plus, a.minus);
                q.assign(v.begin(), v.end());
                ++rank;
                break;
            }
            for (size_t j = 0; j < v.size(); ++j) {
                if constexpr (prime == 2) {
                    v[j].plus ^= q[j].plus;
                } else {
                    // Add q if the leading coefficient is -1, else add -q.
                    // A sum is +1 precisely for (0,+1),(+1,0),(-1,-1).
                    const auto [p, m] = v[j];
                    uint64_t x = negative ? q[j].plus  : q[j].minus;
                    uint64_t y = negative ? q[j].minus : q[j].plus;
                    uint64_t z = ~(p | m), w = ~(x | y);
                    v[j].plus  = (z & x) | (p & w) | (m & y);
                    v[j].minus = (z & y) | (m & w) | (p & x);
                }
            }
        }
    });
    return rank;
}

int main(int argc, char** argv) try {
    const char* usage = "expected 12, 13 or 14 and optionally --mod2, --mod3 or --write PREFIX";
    check(argc >= 2 && argc <= 4, usage);
    n = stoi(argv[1]);
    check(n >= 12 && n <= 14, usage);
    string mode = argc > 2 ? argv[2] : "--mod3";
    bool save = mode == "--write";
    check((save && argc == 4) || (!save && argc <= 3 &&
          (mode == "--mod2" || mode == "--mod3")), usage);
    pair_faces();
    check_dependencies();
    Counts ranks{};
    int p = mode == "--mod2" ? 2 : 3;
    for (int k = 1; k <= n / 2; ++k) {
        if (critical[k].empty() || critical[k - 1].empty()) continue;
        if (save) write_matrix(k, argv[3]);
        else {
            ranks[k] = p == 2 ? rank_mod<2>(k) : rank_mod<3>(k);
            cout << "F" << p << " D" << k << " rank " << ranks[k] << endl;
        }
    }
    if (!save) for (int k = 0; k <= n / 2; ++k) if (!critical[k].empty()) {
        int dim = int(critical[k].size()) - ranks[k] - ranks[k + 1];
        cout << "reduced H_" << k - 1 << " dimension " << dim << '\n';
    }
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 1;
}
