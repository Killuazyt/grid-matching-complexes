// Check a sequence of integral unit eliminations by triangular substitution.
// Build with a C++17 compiler supporting signed __int128, e.g. Clang or GCC.
// Usage: checker matrix.bin pivots.bin unpivoted_rows [residual.txt]
//
// The matrix file begins with (height, width), then one sparse column
// per relation. Each column contains its size followed by (row, value)
// pairs. The pivot file consists of (row, column) pairs in pivot order.
// Both files use signed little-endian 32-bit words and zero-based indexing.

#include <algorithm>
#include <climits>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <limits>
#include <queue>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using Integer = std::int64_t;
using Column = std::vector<std::pair<int, Integer>>;

void check(bool ok, const char *message) {
    if (!ok) throw std::runtime_error(message);
}

int read_int(std::ifstream &file) {
    unsigned char bytes[4];
    file.read(reinterpret_cast<char *>(bytes), 4);
    check(bool(file), "truncated input");
    Integer u = bytes[3];
    for (int i = 2; i >= 0; --i) u = u * 256 + bytes[i];
    if (u >= Integer(1) << 31) u -= Integer(1) << 32;
    return int(u);
}

Integer add_product(Integer a, Integer b, Integer c) {
    // The excluded minimum ensures that negation is always defined.
    const __int128 x = __int128(a) + __int128(b) * c;
    constexpr auto limit = std::numeric_limits<Integer>::max();
    check(-limit <= x && x <= limit, "integer overflow");
    return Integer(x);
}

void verify(const char *matrix_path, const char *pivot_path, int expected, const char *output) {
    std::ifstream matrix(matrix_path, std::ios::binary);
    std::ifstream pivots(pivot_path, std::ios::binary);
    check(bool(matrix) && bool(pivots), "missing input");
    const int height = read_int(matrix), width = read_int(matrix);
    check(0 < height && height <= 1000000 &&
          0 < width && width <= 10000000, "matrix dimensions");
    check(0 <= expected && expected <= height, "expected corank");

    std::vector<int> pivot_row, order, stage(height, -1);
    std::vector<bool> used(width, false);
    while (pivots.peek() != EOF) {
        const int i = read_int(pivots), j = read_int(pivots);
        check(0 <= i && i < height && stage[i] < 0, "bad pivot row");
        check(0 <= j && j < width && !used[j], "bad pivot column");
        stage[i] = int(pivot_row.size());
        pivot_row.push_back(i);
        order.push_back(j);
        used[j] = true;
    }
    check(pivots.eof() && !pivots.bad(), "pivot file read error");
    const int count = int(order.size());
    check(count == height - expected, "unexpected number of pivots");
    for (int j = 0; j < width; ++j) {
        if (!used[j]) order.push_back(j);
    }

    // An optional residual file is used in length twenty. Process its
    // columns in descending input order. The Python verifier checks
    // the complete output, including the sparsity and shape.
    std::ofstream residual;
    int remaining = 0;
    if (output) {
        residual.open(output);
        check(bool(residual), "cannot open residual file");
        std::reverse(order.begin()+count, order.end());
    }

    // Index the input without retaining all columns in memory.
    std::vector<std::streampos> start(width);
    std::vector<int> length(width);
    for (int j = 0; j < width; ++j) {
        length[j] = read_int(matrix);
        check(0 <= length[j] && length[j] <= height, "bad column length");
        start[j] = matrix.tellg();
        matrix.seekg(8 * length[j], std::ios::cur);
        check(bool(matrix), "missing column");
    }
    check(matrix.peek() == EOF && matrix.eof() && !matrix.bad(),
          "matrix file read error or trailing bytes");
    matrix.clear();

    // At stage p a stored expression solves the p-th pivot row as an
    // integral linear combination of rows with strictly later pivots
    // or no pivot at all. Process each input column independently.
    std::vector<Column> replacement(count);
    std::vector<Integer> value(height);
    std::vector<int> touched(height, -1), entries;
    std::priority_queue<int, std::vector<int>, std::greater<int>> todo;
    for (int k = 0; k < width; ++k) {
        const int j = order[k];
        entries.clear();
        auto mark = [&](int r) {
            if (touched[r] == k) return;
            touched[r] = k;
            entries.push_back(r);
            if (0 <= stage[r] && stage[r] < k) todo.push(stage[r]);
        };

        matrix.seekg(start[j]);
        for (int i = 0; i < length[j]; ++i) {
            const int r = read_int(matrix), x = read_int(matrix);
            check(0 <= r && r < height && touched[r] != k && x != 0,
                  "invalid sparse entry");
            mark(r);
            value[r] = x;
        }
        while (!todo.empty()) {
            const int p = todo.top();
            todo.pop();
            const int row = pivot_row[p];
            const Integer c = value[row];
            value[row] = 0;
            if (!c) continue;
            for (const auto &[r, x] : replacement[p]) {
                mark(r);
                value[r] = add_product(value[r], c, x);
            }
        }

        if (k < count) {
            const int row = pivot_row[k];
            const Integer c = value[row];
            check(c == 1 || c == -1, "pivot is not a unit");
            for (int r : entries) {
                if (r == row || !value[r]) continue;
                check(stage[r] < 0 || stage[r] > k, "nontriangular pivot");
                replacement[k].emplace_back(r, -c * value[r]);
            }
        } else {
            bool emitted = false;
            for (int r : entries) if (value[r]) {
                check(output != nullptr, "a residual relation survived");
                if (!emitted) {
                    residual << j;
                    emitted = true;
                }
                residual << ' ' << r << ' ' << value[r];
            }
            if (emitted) {
                residual << '\n';
                ++remaining;
            }
        }
        for (int r : entries) value[r] = 0;
    }
    if (output) {
        residual.close();
        check(bool(residual), "residual file error");
        check(remaining == 39664, "unexpected residual column count");
        std::cout << "Verified " << height << " x " << width << ", "
                  << count << " unit pivots, " << remaining
                  << " residual columns for a separate rank check.\n";
        return;
    }
    std::cout << "Verified " << height << " x " << width << ", "
              << count << " unit pivots, free cokernel of rank "
              << expected << ".\n";
}
} // namespace

int main(int argc, char **argv) {
    static_assert(CHAR_BIT == 8 && sizeof(int) >= 4);
    try {
        check(argc == 4 || argc == 5, "usage: checker matrix.bin pivots.bin unpivoted_rows [residual.txt]");
        verify(argv[1], argv[2], std::stoi(argv[3]), argc == 5 ? argv[4] : nullptr);
    } catch (const std::exception &error) {
        std::cerr << "Verification failed: " << error.what() << '\n';
        return 1;
    }
}
