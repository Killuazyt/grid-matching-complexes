// Verify the inductive inequalities in research/proofs/strip-depth.md.
// C++17. The values in the input are untrusted. No proof depends on
// finding minimal weights, or on the search that produced the files.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <unordered_map>
#include <utility>

namespace {

using Key = std::uint64_t;
using Mask = std::uint32_t;
constexpr int infinity = 1000;
constexpr int max_width = 12;

void require(bool ok, const std::string& reason) {
    if (!ok) throw std::runtime_error(reason);
}

#include "depth_layers.hpp"

// For each exact key, all budgets <= fail are impossible and all
// budgets >= pass are sufficient. A collision just forgets a result.
struct Entry {
    Key key = 0;
    int fail = -infinity;
    int pass = infinity;
};

struct Test {
    Layer layer;
    int m, ordinary;
    int power[max_width + 1];
    std::vector<int> v;
    std::vector<std::uint16_t> eta;
    std::vector<Entry> cache;
    Key cases = 0;

    explicit Test(const std::string& label) : layer(label), m(layer.width) {
        require(1 <= m && m <= max_width, "width outside the checked range");
        power[0] = 1;
        for (int i = 0; i < m; ++i) power[i + 1] = 3 * power[i];
        ordinary = (power[m] - 1) / 2;
        v.resize(power[m]);
        eta.resize(Mask(1) << (2*m));
        layer.build(eta);
        cache.resize(Mask(1) << std::min(3*m, 22));
    }

    void read(std::istream& input) {
        for (int& weight : v) {
            require(bool(input >> weight), "missing weight");
            require(-2*m <= weight && weight <= 2*m, "weight out of range");
        }
        std::string extra;
        require(!(input >> extra), "extra input");
        require(v[ordinary] <= 1, "ordinary weight exceeds one");
    }

    // Can we reach v[right] - 3*eta[left] <= budget, crediting
    // three units for each future Rule 0 second branch?
    bool cut(Mask left, int right, Mask pending, int budget) {
        if (!pending)
            return eta[left] == infinity || v[right] - 3*eta[left] <= budget;
        Key key = ((Key(left)*power[m] + right) << m) + pending;
        // Multiplicative indexing with intentional unsigned wraparound.
        Key index = (key * 11400714819323198485ULL) >> (64 - 22);
        Entry& e = cache[index & (cache.size() - 1)];
        if (e.key == key) {
            if (budget >= e.pass) return true;
            if (budget <= e.fail) return false;
        }
        bool good = false;
        for (int i = 0; i < m; ++i) {
            Mask bit = Mask(1) << i;
            if (!(pending & bit)) continue;
            Mask next = pending ^ bit;
            Mask deleted = left & ~(Mask(3) << (2*i));
            Mask pendant = left + (Mask(1) << (2*i));
            // Right letter i is R until this cut. On the left the
            // pendant instruction can turn an existing P into two leaves.
            bool zero = cut(left, right, next, budget) &&
                        cut(deleted, right - power[i], next, budget + 3);
            if (zero || (cut(deleted, right + power[i], next, budget) &&
                         cut(pendant, right, next, budget))) {
                good = true;
                break;
            }
        }
        // Descendants may have overwritten this entry.
        if (key != e.key) e = Entry{key};
        if (good) e.pass = budget;
        else e.fail = budget;
        return good;
    }

    void verify(int w) {
        Mask column = 0, present = 0;
        for (int i = 0; i < m; ++i) {
            int a = w / power[i] % 3;
            if (!a) continue;
            column |= Mask(a) << (2*i);
            present |= Mask(1) << i;
            int gone = w - a * power[i];
            if (a == 2) require(v[gone] - 3 <= v[w], "fixed pendant");
            for (int j : layer.neighbours[i]) {
                if (j >= i) continue;
                int b = w / power[j] % 3;
                if (b) require(v[gone - b * power[j]] - 3 <= v[w],
                               "fixed layer edge");
            }
        }
        require(eta[column] == infinity || m - 3*eta[column] <= v[w],
                "single column");
        // The decreasing submask loop includes both present and zero.
        for (Mask fixed = present;; fixed = (fixed - 1) & present) {
            int suffix = ordinary, budget = v[w] - m;
            Mask left = column;
            for (int i = 0; i < m; ++i) {
                if (!(fixed & (Mask(1) << i))) continue;
                left &= ~(Mask(3) << (2*i));
                suffix -= power[i];
                budget += 3;
            }
            ++cases;
            if (!cut(left, suffix, present ^ fixed, budget))
                throw std::runtime_error("cut at fixed mask " + std::to_string(fixed));
            if (!fixed) break;
        }
    }

    void run() {
        for (int w = 0; w < power[m]; ++w) {
            try {
                verify(w);
            } catch (...) {
                std::cerr << "word number " << w << '\n';
                throw;
            }
        }
        Key total = 1;
        for (int i = 0; i < m; ++i) total *= 5;
        require(cases == total, "wrong number of fixed subsets");
        std::cout << "layer " << layer.name << ", " << power[m] << " words, "
                  << cases << " fixed subsets, ordinary weight " << v[ordinary] << '\n';
    }
};

} // namespace

#ifndef GRID_DEPTH_SEARCH
int main(int argc, char** argv) {
    try {
        require(argc > 1, "give one or more certificate filenames");
        for (int i = 1; i < argc; ++i) {
            std::ifstream file(argv[i]);
            std::string width;
            require(bool(file >> width), "missing width");
            Test test(width);
            test.read(file);
            test.run();
        }
    } catch (const std::exception& error) {
        std::cerr << "verification failed: " << error.what() << '\n';
        return 1;
    }
}

#endif
