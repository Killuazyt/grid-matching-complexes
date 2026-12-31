// Alternate verifier. Replaces each mark in an initial row by the minimum
// over the original R and P letters, so there are only 4^m initial tests.
// Pending rows and the resolved pair of letters occupy one 3-bit digit.
// A cached upper or lower bound applies only to its exact 3-bit word.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using namespace std;
using Word = uint64_t;
const int bad = 100;
void test(bool ok) {
    if (!ok) throw runtime_error("failed condition");
}

struct Verify {
    int m, pow3[13];
    vector<int> wt;
    vector<int8_t> local, minimum;
    vector<uint64_t> cache;
    uint64_t calls = 0;
    vector<pair<int, int>> edges;
    vector<int> star;
    vector<int> incident;
    vector<int> bare;
    void graph(const string &label) {
        // Coordinates vary from fastest to slowest in the displayed order.
        vector<int> side;
        size_t p = 0;
        while (p < label.size()) {
            size_t q = label.find('x', p);
            auto part = label.substr(p, q - p);
            side.push_back((label == "2xC5" && part == "C5") ? 5 : stoi(part));
            if (q == string::npos) break;
            p = q + 1;
        }
        m = 1;
        for (int d : side) {
            test(1 <= d && d <= 12);
            m *= d;
            test(m <= 12);
        }
        int stride = 1;
        for (int d : side) {
            for (int i = 0; i < m; i++)
                if ((i / stride) % d + 1 < d) edges.emplace_back(i, i + stride);
            stride *= d;
        }
        if (label == "2xC5") {
            for (int i = 0; i < 2; ++i) edges.emplace_back(i + 8, i);
            test(edges.size() == 15);
        }
        test(edges.size() <= 20);
        star.assign(m, 0);
        incident.assign(m, 0);
        for (size_t k = 0; k < edges.size(); k++) {
            auto [a, b] = edges[k];
            star[a] |= 1 << k;
            star[b] |= 1 << k;
            incident[a] |= 1 << b;
            incident[b] |= 1 << a;
        }
        // Bottom-up over edge subsets, with a cone if a line-graph vertex
        // has no neighbour. A lower bound, without any optimality assertion.
        bare.assign(1 << edges.size(), 0);
        for (int g = 1; g < int(bare.size()); g++) {
            for (int x = g; x; x &= x - 1) {
                int i = __builtin_ctz(x);
                auto [a, b] = edges[i];
                int lost = g & (star[a] | star[b]);
                if ((lost & (lost - 1)) == 0) {
                    bare[g] = bad;
                    break;
                }
                bare[g] = max(bare[g], min(bare[g ^ (1 << i)], 1 + bare[g ^ lost]));
            }
        }
    }
    int lower(uint32_t w) {
        // Use the highest numbered occupied leaf instead of the first.
        uint32_t leaves = w & 0xaaaaaaaau;
        if (!leaves) {
            int h = int(bare.size()) - 1;
            for (int k = 0; k < m; k++)
                if (!(w & (1u << (2 * k)))) h &= ~star[k];
            return bare[h];
        }
        int i = (31 - __builtin_clz(leaves)) / 2;
        uint32_t z = w & ~(3u << (2 * i));
        int low = bad;
        if (w & (1u << (2 * i))) low = min(low, 1 + local[z]);
        for (int x = incident[i]; x; x &= x - 1) {
            int h = 2 * __builtin_ctz(x);
            if (z & (3u << h)) low = min(low, 1 + local[z & ~(3u << h)]);
        }
        return low;
    }
    int allowance(uint32_t x) {
        if (minimum[x] != -bad) return minimum[x];
        int a = 0;
        for (int i = 0; i < m; i++) {
            int q = (x >> (2 * i)) & 3;
            if (q == 1) {
                uint32_t b = 1u << (2 * i);
                return minimum[x] = 3 + min(allowance(x + b), allowance(x + 2 * b));
            }
            if (q) a += (q - 1) * pow3[i];
        }
        return minimum[x] = wt[a] - m;
    }
    // 0=DR, 1=DD, 2=DP, 3=RR, 4=PR, 5=two leaves with R,
    // 6,7 are the undecided forms of RR,PR.
    bool prove(Word w, uint32_t open, int bound) {
        ++calls;
        if (!open) {
            int suffix = 0;
            uint32_t col = 0;
            for (int i = 0; i < m; i++) {
                int q = (w >> (3 * i)) & 7;
                if (q >= 3) col |= (q - 2) << (2 * i);
                suffix += (q == 1 ? 0 : q == 2 ? 2 : 1) * pow3[i];
            }
            return wt[suffix] - 3 * local[col] <= bound;
        }
        test(-95 < bound && bound < 95);
        auto &line = cache[((w ^ (w >> 23)) * 0x2545f4914f6cdd1dULL) >> 42];
        auto record = [&](bool result) {
            if ((line >> 16) != w) line = (w << 16) | 0xff00;
            if (result)
                line = (line & ~Word(0xff00)) | (Word(bound + 100) << 8);
            else
                line = (line & ~Word(255)) | Word(bound + 100);
            return result;
        };
        if ((line >> 16) == w) {
            if (bound + 100 <= int(line & 255)) return false;
            if (bound + 100 >= int((line >> 8) & 255)) return true;
        }
        for (uint32_t todo = open; todo;) {
            int i = 31 - __builtin_clz(todo);
            todo ^= 1u << i;
            Word base = 1ull << (3 * i), a = (w >> (3 * i)) & 7;
            Word z = w - a * base;
            uint32_t active = open ^ (1u << i);
            // Test the omitted-edge case before placing any new leaves.
            bool ok =
                prove(z + (a - 3) * base, active, bound) && prove(z + base, active, bound + 3);
            if (!ok)
                ok = prove(z + (a - 2) * base, active, bound) &&
                     prove(z + 2 * base, active, bound);
            if (ok) return record(true);
        }
        return record(false);
    }
    void run(const char *filename) {
        ifstream fin(filename);
        string label;
        test(bool(fin >> label));
        graph(label);
        pow3[0] = 1;
        for (int i = 0; i < m; i++)
            pow3[i + 1] = 3 * pow3[i];
        wt.resize(pow3[m]);
        for (int &x : wt)
            test(bool(fin >> x) && -2 * m <= x && x <= 2 * m);
        string junk;
        test(!(fin >> junk));
        test(wt[(pow3[m] - 1) / 2] <= 1);
        int size = 1 << (2 * m);
        local.resize(size);
        for (int i = 0; i < size; i++)
            local[i] = lower(i);
        // Check each possible internal fixed edge and the empty face directly.
        for (int v = 0; v < pow3[m]; v++) {
            int x = v, col = 0;
            for (int i = 0; i < m; i++, x /= 3) {
                int a = x % 3;
                if (a == 2) test(wt[v - 2 * pow3[i]] <= wt[v] + 3);

                col += a << (2 * i);
            }
            for (auto [a, b] : edges) {
                int x = (col >> (2 * a)) & 3, y = (col >> (2 * b)) & 3;
                if (x && y) test(wt[v - x * pow3[a] - y * pow3[b]] <= wt[v] + 3);
            }
            test(m - 3 * local[col] <= wt[v]);
        }
        cache.resize(1u << 22);
        minimum.assign(size, -bad);
        for (int i = 0; i < size; i++) {
            Word w = 0;
            unsigned open = 0;
            for (int j = 0; j < m; j++) {
                int a = (i >> (2 * j)) & 3;
                if (a > 1) open |= 1u << j;
                w |= Word(a > 1 ? a + 4 : a) << (3 * j);
            }
            if (!prove(w, open, allowance(i))) {
                cerr << "bad width " << m << " configuration " << i << '\n';
                test(false);
            }
        }
        cout << "layer=" << label << "  edges=" << edges.size() << "  words=" << wt.size()
             << "  grouped seam checks=" << size << "  calls=" << calls << endl;
    }
};
int main(int argc, char **argv) {
    test(argc > 1);
    for (int i = 1; i < argc; i++)
        Verify().run(argv[i]);
}
