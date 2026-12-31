// Integer certificate for the small planar census and other graph6 inputs.
// Compile with a C++17 GCC or Clang compiler. See the planar proof.
#include <algorithm>
#include <climits>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using I = int64_t;
int size(U x) { return __builtin_popcountll(x); }
int other(U x) { return __builtin_ctzll(x); }
U bit(int i) { return 1ULL << i; }
struct Item {
  int i;
  I a;
};
using Col = vector<Item>;
struct Cell {
  int k;
  U m;
  Col d;
};
using Chain = vector<Cell>;
void test(bool c) {
  if (!c)
    throw logic_error("invalid input or inconsistent chain reduction");
}

I sub(I a, I b, I c) {
  I t, r;
  if (__builtin_mul_overflow(b, c, &t) || __builtin_sub_overflow(a, t, &r) ||
      r == INT64_MIN)
    throw runtime_error("integer overflow");
  return r;
}
// A round selects a diagonal unimodular submatrix in each degree.
// p[i] is the pivot column with pivot in row i, s is the inverse.
// ct counts row frequencies, then stores each pivot sign.
// The row and column generators are all distinct across sizes.
void reduce(Chain &x) {
  int N = x.size();
  if (N > 300000)
    throw runtime_error("size");

  vector<int> ord(N), p(N), s(N), u(N), ct(N), mark(N, -1), t;
  vector<I> dense(N);
  for (;;) {
    int n = x.size();
    if (!n)
      return;
    fill_n(p.begin(), n, -1);
    fill_n(s.begin(), n, -1);
    fill_n(u.begin(), n, 0);
    fill_n(ct.begin(), n, 0);
    ord.clear();
    for (int j = 0; j < n; j++) {
      bool useful = false;
      for (auto [i, a] : x[j].d) {
        ++ct[i];
        if (abs(a) == 1 && x[j].m == x[i].m)
          useful = true;
      }
      if (useful)
        ord.push_back(j);
    }
    if (ord.empty())
      return;
    sort(ord.begin(), ord.end(), [&](int i, int j) {
      auto a = x[i].d.size(), b = x[j].d.size();
      return a < b || (a == b && i < j);
    });
    for (int j : ord) {
      if (p[j] >= 0)
        continue;
      int r = -1, sign = 0;
      for (auto [i, a] : x[j].d) {
        if (p[i] >= 0) {
          r = -1;
          break;
        }
        if (!u[i] && s[i] < 0 && abs(a) == 1 && x[j].m == x[i].m &&
            (r < 0 || ct[i] < ct[r])) {
          r = i;
          sign = a;
        }
      }
      if (r >= 0) {
        p[r] = j;
        s[j] = r;
        ct[r] = sign;
        for (auto e : x[j].d)
          u[e.i] = 1;
      }
    }
    // Reindex survivors. On a surviving column subtract the pivotal
    // entries times the normalized pivot columns, retaining survivor
    // coordinates only. All affected pivot columns are still intact.
    int r = 0;
    for (int j = 0; j < n; j++)
      if (p[j] < 0 && s[j] < 0)
        u[j] = r++;
    test(r < n);
    for (int j = 0; j < n; j++)
      if (p[j] < 0 && s[j] < 0) {
        auto &col = x[j].d;
        t.clear();
        for (auto [i, a] : col)
          if (s[i] < 0 && p[i] < 0) {
            mark[i] = j;
            dense[i] = a;
            t.push_back(i);
          }
        for (auto [i, a] : col)
          if (p[i] >= 0) {
            for (auto [r, c] : x[p[i]].d)
              if (s[r] < 0 && p[r] < 0) {
                if (mark[r] != j) {
                  mark[r] = j;
                  t.push_back(r);
                  dense[r] = 0;
                }
                dense[r] = sub(dense[r], ct[i] * a, c);
              }
          }
        col.clear();
        for (int i : t) {
          mark[i] = -1;
          if (dense[i])
            col.push_back({u[i], dense[i]});
        }
      }
    r = 0;
    for (int j = 0; j < n; j++)
      if (p[j] < 0 && s[j] < 0) {
        if (r < j)
          x[r] = std::move(x[j]);
        r++;
      }
    x.resize(r);
  }
}
using Graph = vector<U>;
// Choose an order by growing a frontier and then reversing.
// The heuristic only affects the number of intermediate generators.
vector<int> order(const Graph &a, int first) {
  int n = a.size();
  U all = bit(n) - 1, seen = 0, fr = 0;
  vector<int> p;
  p.reserve(n);
  int v = first;
  while (true) {
    p.push_back(v);
    seen |= bit(v);
    if (seen == all)
      break;
    U rest = all ^ seen;
    fr = (fr | a[v]) & rest;
    U op = fr ? fr : rest;
    int best = INT_MAX;
    for (; op; op &= op - 1) {
      int j = other(op);
      int cost = size((fr | a[j]) & rest) * 1000 + size(a[j] & rest) * 10 -
                 size(a[j] & seen);
      if (cost < best) {
        v = j;
        best = cost;
      }
    }
  }
  reverse(p.begin(), p.end());
  return p;
}
// Insert a vertex together with all its edges to earlier vertices.
// The new edges share this vertex, so a matching uses at most one.
Chain graph(const Graph &a, const vector<int> &p) {
  int n = a.size();
  Chain x{{0, 0, {}}};
  U seen = 0;
  for (int j : p) {
    U keep = 0;
    for (U rem = bit(n) - 1 - (seen | bit(j)); rem; rem &= rem - 1)
      keep |= a[other(rem)];
    int m = x.size();
    vector<int> id(m);
    for (U z = a[j] & seen; z; z &= z - 1) {
      U b = z & -z;
      int base = x.size();
      for (int k = 0; k < m; k++)
        if (!(x[k].m & b)) {
          id[k] = x.size();
          x.push_back(Cell{x[k].k + 1, (b | bit(j) | x[k].m) & keep, {{k, 1}}});
        }
      for (int k = 0; k < m; k++)
        if (!(x[k].m & b)) {
          auto &d = x[id[k]].d;
          d.reserve(x[k].d.size() + 1);
          test(id[k] >= base);
          for (auto [i, c] : x[k].d) {
            test(!(x[i].m & b));
            d.push_back({id[i], -c});
          }
        }
    }
    for (int k = 0; k < m; k++)
      x[k].m &= keep;
    seen |= bit(j);
    reduce(x);
  }
  return x;
}
Graph read6(string g) {
  int n = g[0] - 63;
  test(n > 0 && n <= 62);
  test(int(g.size()) == 1 + (n * (n - 1) / 2 + 5) / 6);
  for (unsigned char b : g)
    test(b >= 63 && b <= 126);
  Graph a(n);
  for (int j = 1, z = 0; j < n; j++)
    for (int i = 0; i < j; i++, z++) {
      if ((g.at(1 + z / 6) - 63) & (32 >> (z % 6))) {
        a[i] |= bit(j);
        a[j] |= bit(i);
      }
    }
  return a;
}

// census SIZE requires connected graph6 inputs with minimum degree two.
// Other modes print the whole reduced complex for a supplied graph.
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  if (argc < 2)
    throw runtime_error("choose census SIZE, greedy, forward or backward");
  string g, mode(argv[1]);
  long long total = 0, unresolved = 0;
  bool census = mode == "census";
  test((census && argc == 3) ||
       (!census && argc == 2 &&
        (mode == "greedy" || mode == "forward" || mode == "backward")));
  int expected = census ? stoi(argv[2]) : -1;
  while (cin >> g) {
    auto a = read6(g);
    int n = a.size();
    if (census) {
      test(n == expected);
      for (U v : a)
        test(size(v) >= 2);
      U q = 1, seen = 0;
      while (q) {
        int v = other(q);
        seen |= bit(v);
        q = (q | a[v]) & ~seen;
      }
      test(size(seen) == n);
    }
    vector<int> p;
    if (census || mode == "greedy")
      p = order(a, 0);
    else {
      p.resize(n);
      iota(p.begin(), p.end(), 0);
      if (mode == "backward")
        reverse(p.begin(), p.end());
    }
    auto x = graph(a, p);
    bool residual = false;
    for (auto &c : x) {
      test(!c.m);
      if (!c.d.empty())
        residual = true;
    }
    if (residual)
      unresolved++;
    if (residual || !census) {
      cout << g;
      for (auto &c : x) {
        cout << " " << c.k;
        for (auto [i, a] : c.d)
          cout << "," << i << ":" << a;
      }
      cout << endl;
    }
    total++;
  }
  test(cin.eof() && total > 0);
  cerr << total << " graphs, " << unresolved << " residual differentials"
       << endl;
  return (census && unresolved) ? 1 : 0;
}
