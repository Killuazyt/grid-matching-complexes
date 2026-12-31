// Optional search for strip-depth certificates. The separate verification
// build never includes this file. Redirect stdout to a new text file.
#include <cstdio>
#define GRID_DEPTH_SEARCH
#include "../verification/check_depth.cpp"

namespace {

// Relax all inequalities. Use the old suffix weights and the new weights
// for strictly smaller words in the same column. The first sweep uses
// only internal edges and one-layer bounds.
bool sweep(Test& t, bool first) {
    std::vector<int> next = t.v;
    std::fill(t.cache.begin(), t.cache.end(), Entry{});
    for (int w = 0; w < t.power[t.m]; ++w) {
        Mask col = 0, present = 0;
        int& cost = next[w];
        for (int i = 0; i < t.m; ++i) {
            int a = w / t.power[i] % 3;
            if (!a) continue;
            col |= Mask(a) << (2*i);
            present |= Mask(1) << i;
            int d = w - a*t.power[i];
            if (a == 2) cost = std::max(cost, next[d] - 3);
            for (int j : t.layer.neighbours[i]) {
                if (j >= i) continue;
                int b = w / t.power[j] % 3;
                if (b) cost = std::max(cost, next[d - b*t.power[j]] - 3);
            }
        }
        cost = std::max(cost, t.m - 3*t.eta[col]);
        if (first) continue;
        for (Mask fixed = present;; fixed = (fixed - 1) & present) {
            int z = t.ordinary, shift = -t.m;
            Mask left = col;
            for (int i = 0; i < t.m; ++i) {
                if (!(fixed & (Mask(1) << i))) continue;
                left &= ~(Mask(3) << (2*i));
                z -= t.power[i];
                shift += 3;
            }
            while (!t.cut(left, z, present ^ fixed, cost + shift)) {
                ++cost;
                require(cost <= 2*t.m, "stopped outside the search interval");
            }
            if (!fixed) break;
        }
    }
    bool changed = next != t.v;
    t.v.swap(next);
    return changed;
}

void print(const Test& t, std::ostream& out) {
    out << t.layer.name << '\n';
    for (int i = 0; i < t.power[t.m]; ++i) {
        if (i % 27) out << ' ';
        out << t.v[i];
        if (i % 27 == 26 || i + 1 == t.power[t.m]) out << '\n';
    }
}

} // namespace

int main(int argc, char** argv) {
    try {
        require(argc == 2 || argc == 3, "usage: find_depth LAYER [checkpoint]");
        Test test(argv[1]);
        std::string path = argc == 3 ? argv[2] : "";
        std::ifstream file;
        if (!path.empty()) file.open(path);
        if (file.is_open()) {
            std::string width;
            require(bool(file >> width) && width == test.layer.name, "checkpoint width");
            test.read(file);
            file.close();
        } else {
            std::fill(test.v.begin(), test.v.end(), -2*test.m);
            sweep(test, true);
        }
        for (int j = 1;; ++j) {
            bool changed = sweep(test, false);
            std::cerr << "sweep " << j << ", ordinary weight "
                      << test.v[test.ordinary] << (changed ? "\n" : ", stable\n");
            require(test.v[test.ordinary] <= 1, "ordinary weight too large");
            if (!path.empty()) {
                std::string temporary = path + ".tmp";
                std::ofstream checkpoint(temporary);
                print(test, checkpoint);
                checkpoint.close();
                require(bool(checkpoint), "cannot write checkpoint");
                require(!std::rename(temporary.c_str(), path.c_str()), "cannot rename checkpoint");
            }
            if (!changed) break;
        }
        print(test, std::cout);
    } catch (const std::exception& error) {
        std::cerr << "search failed: " << error.what() << '\n';
        return 1;
    }
}
