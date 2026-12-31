// Sparse integral elimination for the four-row pairs through length 25.
// The Python driver generates every input from the checked half-strip bases.
// Use only unimodular operations. Any overflow or unresolved pivot is a
// failure of this ordering. The reverse seam order is then tried from scratch.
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
using I = int64_t;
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
    ensure(0 <= g.size && g.size < 400 && 0 <= g.mask && g.mask < 16 &&
               0 <= m && m <= n,
           "invalid cell");
    g.col.resize(m);
    for (auto &v : g.col) {
      cin >> v.i >> v.a;
      ensure(bool(cin), "entry input");
      ensure(v.i >= 0 && v.i < n && v.a != 0 && v.a != INT64_MIN, "entry");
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
// pos[r] stores the chosen pivot column with row r, idx[r] its sign.
// The selected minor is diagonal. Eliminate it simultaneously by the
// Schur complement and iterate until no nonzero column is left.
int rank_matrix(int n, vector<Column> columns) {
  int answer = 0;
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
        if (!used[i] && (a == 1 || a == -1) && (r < 0 || freq[i] < freq[r]))
          r = i;
      }
      if (r < 0) {
        other.push_back(j);
        continue;
      }
      pos[r] = j;
      for (auto e : v) {
        used[e.i] = 1;
        if (e.i == r)
          idx[r] = e.a;
      }
      picked++;
    }
    ensure(picked > 0, "nonunit residual");
    answer += picked;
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
          I t;
          ensure(!__builtin_mul_overflow(a, b, &t), "pivot multiplication");
          ensure(idx[i] == 1 ? !__builtin_sub_overflow(dense[r], t, &dense[r])
                             : !__builtin_add_overflow(dense[r], t, &dense[r]),
                 "pivot addition");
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
  return answer;
}
map<int, int> calculate(const Block &x, const Block &y, bool use_union) {
  int m = x.size(), n = y.size();
  ensure((long long)m * n < 100000000, "pair too large");
  vector<int> ids(m * n, -1);
  map<int, vector<pair<int, int>>> groups;
  for (int i = 0; i < m; i++)
    for (int j = 0; j < n; j++) {
      if (use_union ? (x[i].mask | y[j].mask) != 15
                    : (x[i].mask & y[j].mask) != 0)
        continue;
      auto &g = groups[x[i].size + y[j].size];
      ids[i * n + j] = g.size();
      g.emplace_back(i, j);
    }
  map<int, int> h;
  for (auto &[k, g] : groups)
    h[k] = g.size();
  for (auto &[k, g] : groups) {
    vector<Column> cols;
    for (auto [i, j] : g) {
      Column w;
      w.reserve(x[i].col.size() + y[j].col.size());
      for (auto [r, c] : x[i].col)
        if (!use_union || ids[r * n + j] >= 0)
          w.push_back({ids[r * n + j], c});
      for (auto [r, c] : y[j].col)
        if (!use_union || ids[i * n + r] >= 0)
          w.push_back({ids[i * n + r], x[i].size % 2 ? -c : c});
      if (!w.empty())
        cols.push_back(std::move(w));
    }
    if (cols.empty())
      continue;
    int rows = groups.at(k - 1).size();
    for (auto &v : cols)
      for (auto e : v)
        ensure(e.i >= 0 && e.i < rows, "index");
    int r = rank_matrix(rows, std::move(cols));
    h[k] -= r;
    h[k - 1] -= r;
  }
  return h;
}

int main() try {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int n = 0, prefer_union = 0;
  cin >> n >> prefer_union;
  ensure(bool(cin) && 0 < n && n < 2000 &&
             (prefer_union == 0 || prefer_union == 1),
         "header");
  vector<Block> a(n), b(n);
  for (int i = 0; i < n; i++) {
    a[i] = read_block();
    b[i] = read_block();
  }
  int length = 0;
  cin >> length;
  ensure(bool(cin) && length > 0 && length < 100000, "count");
  int retried = 0;
  for (int l = 0; l < length; l++) {
    int i = 0, j = 0;
    cin >> i >> j;
    ensure(bool(cin) && i >= 0 && j >= 0 && i < n && j < n, "state index");
    if (l % 5000 == 0)
      cerr << "Pair " << l + 1 << " of " << length << "\n";
    // The full-union presentation collapses all contributions missing a row.
    // In the disjoint presentation b includes the crossing edges on one end.
    auto trial = [&](int u, int v) {
      return calculate(prefer_union ? a[u] : b[u], a[v], prefer_union);
    };
    map<int, int> h;
    try {
      h = trial(i, j);
    } catch (const runtime_error &error) {
      ++retried;
      cerr << "Switching ends for " << i << "," << j << " (" << error.what()
           << ")\n";
      h = trial(j, i);
    }
    cout << i << " " << j;
    for (auto [k, c] : h) {
      ensure(c >= 0, "negative rank");
      if (c)
        cout << " " << k << " " << c;
    }
    cout << "\n";
  }
  ensure(bool(cout), "output failure");
  cerr << "All matrices reduced. Switched end orders " << retried << "\n";
  return 0;
} catch (const exception &error) {
  cerr << "Unverified pair: " << error.what() << "\n";
  return 1;
}
