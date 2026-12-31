// Two disjoint cuts, with independent diagonalization over Z/27.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using I = int;
struct Entry {
  int i;
  I a;
};
using Column = vector<Entry>;
struct Cell {
  int size, mask;
  Column col;
};
using Block = vector<Cell>;
void ensure(bool ok, const char *error) {
  if (!ok)
    throw runtime_error(error);
}
Block read_block() {
  int n = 0;
  cin >> n;
  ensure(n > 0 && n <= 60000, "invalid block");
  Block x(n);
  for (auto &g : x) {
    int m = 0;
    cin >> g.size >> g.mask >> m;
    ensure(bool(cin), "cell input");
    ensure(0 <= g.size && g.size < 400 && 0 <= g.mask && g.mask < 256 &&
               0 <= m && m <= n,
           "invalid cell");
    g.col.resize(m);
    for (auto &v : g.col) {
      cin >> v.i >> v.a;
      ensure(bool(cin), "entry input");
      ensure(v.i >= 0 && v.i < n && v.a != 0 && v.a > -2000000 && v.a < 2000000,
             "entry");
    }
  }
  // Check the format conditions used by the tensor product and
  // the sparse matrix algorithm. Python also verifies d squared.
  vector<int> mark(n, -1);
  for (int j = 0; j < n; j++)
    for (auto [i, c] : x[j].col) {
      ensure(mark[i] != j && x[i].size + 1 == x[j].size &&
                 !(x[i].mask & ~x[j].mask),
             "invalid incidence");
      mark[i] = j;
    }
  return x;
}
// pos[r] stores the chosen pivot column on row r, idx[r] its inverse modulo m.
// The selected minor is diagonal. Eliminate it simultaneously by the
// Schur complement and iterate until no nonzero column is left.
void rank_matrix(int n, vector<Column> columns) {
  int m = 27;
  int out[3] = {};
  int v = 0;

  vector<int> freq(n), pos(n), used(n), idx(n);
  vector<I> dense(n);
  vector<int> touched;
  while (!columns.empty()) {
    long long nnz = 0;
    fill(freq.begin(), freq.end(), 0);
    fill(pos.begin(), pos.end(), -1);
    fill(used.begin(), used.end(), 0);
    vector<int> ord(columns.size());
    iota(ord.begin(), ord.end(), 0);
    for (auto &v : columns) {
      nnz += v.size();
      for (auto e : v)
        freq[e.i]++;
    }

    ensure(nnz < 50000000LL, "matrix too dense");
    stable_sort(ord.begin(), ord.end(), [&](int i, int j) {
      return columns[i].size() < columns[j].size();
    });
    // A pivot row may not have occurred in any previously selected
    // column. A pivot column may not meet any previous pivot row.
    int picked = 0;
    vector<int> other;
    for (int j : ord) {
      auto &v = columns[j];
      int r = -1;
      for (auto [i, a] : v) {
        if (pos[i] >= 0) {
          r = -1;
          break;
        }
        if (!used[i] && a % 3 != 0 && (r < 0 || freq[i] < freq[r]))
          r = i;
      }
      if (r < 0) {
        other.push_back(j);
        continue;
      }
      pos[r] = j;
      for (auto e : v) {
        used[e.i] = 1;
        if (e.i == r) {
          int z = 0;
          while ((z * e.a) % m != 1)
            ++z;
          idx[r] = z;
        }
      }
      picked++;
    }
    if (picked == 0) {
      ensure(m > 3, "impossible valuation");
      for (auto &col : columns)
        for (auto &e : col) {
          ensure(e.a % 3 == 0, "nondivisible");
          e.a /= 3;
        }
      m /= 3;
      ++v;
      continue;
    }
    out[v] += picked;

    vector<Column> keep;
    keep.reserve(other.size());
    // Row counts are no longer needed. Use -1 as a marker for entries
    // present in this work vector. Each input column has distinct rows.
    for (int j : other) {
      Column &v = columns[j];
      touched.clear();
      for (auto [i, a] : v) {
        touched.push_back(i);
        dense[i] = a;
        freq[i] = -1;
      }
      for (auto [i, a] : v) {
        if (pos[i] < 0)
          continue;
        for (auto [r, b] : columns[pos[i]]) {
          if (freq[r] != -1) {
            touched.push_back(r);
            freq[r] = -1;
          }
          dense[r] = (dense[r] + m - (a * b * idx[i]) % m) % m;
        }
      }
      v.clear();
      for (int i : touched) {
        if (dense[i])
          v.push_back({i, dense[i]});
        dense[i] = 0;
        freq[i] = 0;
      }
      if (!v.empty())
        keep.push_back(std::move(v));
    }
    columns.swap(keep);
  }
  cout << " " << out[0] << " " << out[1] << " " << out[2] << "\n";
}
void calculate(const Block &x, const Block &y) {
  int m = x.size(), n = y.size();
  ensure((long long)m * n < 100000000, "pair too large");
  vector<int> ids(m * n, -1);
  map<int, vector<pair<int, int>>> groups;
  for (int i = 0; i < m; i++)
    for (int j = 0; j < n; j++) {
      if ((x[i].mask | y[j].mask) != 255)
        continue;
      auto &g = groups[x[i].size + y[j].size];
      ids[i * n + j] = g.size();
      g.emplace_back(i, j);
    }

  for (auto &[k, g] : groups) {
    vector<Column> cols;
    for (auto [i, j] : g) {
      Column w;
      w.reserve(x[i].col.size() + y[j].col.size());
      for (auto [r, c] : x[i].col)
        if (ids[r * n + j] >= 0)
          w.push_back({ids[r * n + j], c});
      for (auto [r, c] : y[j].col)
        if (ids[i * n + r] >= 0)
          w.push_back({ids[i * n + r], x[i].size % 2 ? -c : c});
      for (auto &t : w)
        t.a = (t.a % 27 + 27) % 27;
      w.erase(remove_if(w.begin(), w.end(), [](auto t) { return t.a == 0; }),
              w.end());
      if (!w.empty())
        cols.push_back(std::move(w));
    }
    cout << k << " " << g.size();
    if (cols.empty()) {
      cout << " 0 0 0\n";
      continue;
    }
    int rows = groups.at(k - 1).size();
    for (auto &v : cols)
      for (auto e : v)
        ensure(e.i >= 0 && e.i < rows, "index");
    rank_matrix(rows, std::move(cols));
  }
}
int main() {
  std::ios::sync_with_stdio(false);
  std::cin.tie(nullptr);
  auto a = read_block(), b = read_block();
  calculate(a, b);
}
