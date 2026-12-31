// C++17. Verify the clipped 2 by 2 by n strip inequality for all n.
// No search output or input files are needed.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

namespace {
using std::array;
using std::vector;
using Table = array<int, 81>;   // D,R,P in radix three
using Family = array<Table, 4>; // index by a two-bit mask
constexpr int p[] = {1, 3, 9, 27};
constexpr int ordinary = 40;
int pop(int s) { return __builtin_popcount(unsigned(s)); }
void require(bool ok) {
  if (!ok)
    throw std::runtime_error("failed condition");
}

// Encode local letters by two bits, using 3 for a second pendant.
int raw(int w) {
  int g = 0;
  for (int i = 0; i < 4; ++i)
    g |= ((w / p[i]) % 3) << (2 * i);
  return g;
}
int letter(int g, int i) { return (g >> (2 * i)) & 3; }
int remove(int g, int i) { return g & ~(3 << (2 * i)); }

// A row of the seam recursion. Each quadruple contains the two
// outcomes of Rule 0 and the two of Rule 1 at one pending position.
struct Row {
  int word, cost;
  vector<array<int, 4>> moves;
};

// A block of b=1 or 2 layers, hence the square or the 3-cube.
// Its front serves as a word. If b=2 the back admits arbitrary deletions.
struct Block {
  int n, offset, count;
  int star[8] = {}, adj[8] = {};
  vector<array<int, 2>> edges;
  vector<int> local;
  vector<vector<int>> fixed;
  vector<vector<array<int, 2>>> starts;
  vector<Row> rows;
  std::map<array<int, 3>, int> memo;

  explicit Block(int b)
      : n(4 * b), offset(n - 4), count(b == 1 ? 81 : 16 * 81) {
    for (int i = 0; i < n; ++i)
      for (int j = 0; j < i; ++j)
        if (pop(i ^ j) == 1) {
          star[i] |= 1 << edges.size();
          star[j] |= 1 << edges.size();
          adj[i] |= 1 << j;
          adj[j] |= 1 << i;
          edges.push_back({i, j});
        }
    make_local();
    fixed.resize(count);
    starts.resize(count);
    for (int a = 0; a < count; ++a)
      prepare(a);
  }

  void make_local() {
    // A truncated lower bound. Replacing infinity by 40 only weakens it.
    int all = (1 << edges.size()) - 1;
    vector<int> bare(all + 1);
    for (int s = 1; s <= all; ++s) {
      for (int i = 0; i < int(edges.size()); ++i)
        if (s >> i & 1) {
          auto [x, y] = edges[i];
          int t = s & ~(star[x] | star[y]);
          if ((s ^ t) == (1 << i)) {
            bare[s] = 40;
            break;
          }
          bare[s] =
              std::max(bare[s], std::min(bare[s ^ (1 << i)], 1 + bare[t]));
        }
    }
    local.resize(1 << (2 * n));
    for (int g = 0; g < int(local.size()); ++g) {
      int leaf = -1, s = all;
      for (int i = 0; i < n; ++i) {
        if (!letter(g, i))
          s &= ~star[i];
        if (letter(g, i) >= 2)
          leaf = i;
      }
      if (leaf < 0) {
        local[g] = bare[s];
        continue;
      }
      int z = remove(g, leaf);
      int low = letter(g, leaf) == 3 ? 1 + local[z] : 40;
      for (int j = 0; j < n; ++j)
        if ((adj[leaf] >> j & 1) && letter(z, j))
          low = std::min(low, 1 + local[remove(z, j)]);
      local[g] = low;
    }
  }

  int seam(int g, int w, int pending) {
    array<int, 3> key{g, w, pending};
    auto old = memo.find(key);
    if (old != memo.end())
      return old->second;
    Row row{w, 6 * local[g], {}};
    for (int i = 0; i < 4; ++i)
      if (pending >> i & 1) {
        int u = offset + i, s = pending ^ (1 << i), d = remove(g, u);
        require(letter(g, u) == 1 || letter(g, u) == 2);
        require(w / p[i] % 3 == 1);
        row.moves.push_back({seam(g, w, s), seam(d, w - p[i], s),
                             seam(d, w + p[i], s),
                             seam(g + (1 << (2 * u)), w, s)});
      }
    int index = int(rows.size());
    rows.push_back(std::move(row));
    return memo[key] = index;
  }

  int graph(int a) const {
    int g = raw(a % 81);
    for (int j = 0; j < 4; ++j)
      if ((a / 81) >> j & 1)
        g |= 1 << (8 + 2 * j);
    return g;
  }

  void prepare(int a) {
    int g = graph(a), live = 0;
    int dif[8] = {};
    for (int i = 0; i < n; ++i)
      if (letter(g, i)) {
        if (i >= offset)
          live |= 1 << (i - offset);
        dif[i] = i < 4 ? letter(g, i) * p[i] : 81 << (i - 4);
        if (letter(g, i) == 2)
          fixed[a].push_back(a - dif[i]);
      }
    for (auto [i, j] : edges)
      if (dif[i] && dif[j])
        fixed[a].push_back(a - dif[i] - dif[j]);
    for (int s = live;; s = (s - 1) & live) {
      int h = g, w = ordinary;
      for (int j = 0; j < 4; ++j)
        if (s >> j & 1) {
          h = remove(h, j + offset);
          w -= p[j];
        }
      starts[a].push_back({seam(h, w, live ^ s), 2 * n - 6 * pop(s)});
      if (!s)
        break;
    }
  }

  // A null pointer gives the seed with no suffix.
  Family transfer(const Table *prev = nullptr, int far = 0) const {
    vector<int> value;
    if (prev) {
      value.reserve(rows.size());
      for (const Row &r : rows) {
        if (r.moves.empty()) {
          value.push_back((*prev)[r.word] - r.cost);
          continue;
        }
        int k = 100000;
        for (auto [a, b, c, d] : r.moves) {
          k = std::min(k, std::max(value[a], value[b] - 6));
          k = std::min(k, std::max(value[c], value[d]));
        }
        require(k < 100000);
        value.push_back(k);
      }
    }
    vector<int> dp(count);
    Family out{};
    for (int a = 0; a < count; ++a) {
      int x = -70;
      if (prev)
        for (auto [j, s] : starts[a])
          x = std::max(x, value[j] + s);
      else
        x = std::max(x, 2 * n - 6 * local[graph(a)]);
      for (int z : fixed[a]) {
        require(0 <= z && z < a);
        x = std::max(x, dp[z] - 6);
      }
      dp[a] = x;
      if (n == 4)
        out[0][a] = x;
    }
    if (n == 8)
      for (int t = 0; t < 4; ++t)
        for (int w = 0; w < 81; ++w)
          out[t][w] = dp[w + 81 * (15 ^ (far | t))] - 3 * pop(t);
    return out;
  }
};

Table crop(const Table &v, int t) {
  Table z;
  for (int w = 0; w < 81; ++w) {
    int y = w;
    for (int i = 0; i < 2; ++i)
      if (t >> i & 1)
        y -= (w / p[i] % 3) * p[i];
    z[w] = v[y] - 3 * pop(t);
  }
  return z;
}
void translate(Table &v, int k) {
  for (int &x : v)
    x = std::max(-24, x - k);
}
using State = std::pair<Table, Family>;
using Frontier = std::map<State, int>;
} // namespace

int erased(int w, int m) {
  for (int j = 0; j < 4; ++j)
    if (m >> j & 1)
      w -= (w / p[j] % 3) * p[j];
  return w;
}

int main() {
  Block one(1), two(2);
  std::map<Table, State> saved;
  auto base = one.transfer()[0];
  std::map<int, Table> peaks;
  for (int mask = 0; mask < 16; ++mask) {
    State seed{base, two.transfer(nullptr, mask)};
    for (int w = 0; w < 81; ++w)
      seed.first[w] = base[erased(w, mask)];
    Frontier active{{seed, 0}}, best;
    peaks[mask].fill(-100000);
    int round = 1;
    for (; round <= 50; ++round) {
      Frontier next;
      for (const auto &[state, h] : active)
        for (int t = 0; t < 4; ++t) {
          Table z = crop(state.first, t);
          int g = z[ordinary];
          // The open inequality is also required at lengths 1 and 2.
          if (mask == 0)
            require(h + g <= 2);
          if (round >= 3)
            for (int i = 0; i < 81; ++i)
              peaks[mask][i] = std::max(peaks[mask][i], h + z[i]);
          translate(z, g);
          auto it = saved.find(z);
          if (it == saved.end())
            it = saved.emplace(z, State{one.transfer(&z)[0], two.transfer(&z)})
                     .first;
          State u = it->second;
          for (int i = 0; i < 81; ++i)
            u.first[i] = std::min(u.first[i], state.second[t][i] - g);
          int r = u.first[ordinary];
          translate(u.first, r);
          for (Table &a : u.second)
            translate(a, r);
          int k = h + g + r;
          auto old = best.find(u);
          if (old == best.end() || old->second < k)
            best[u] = next[u] = k;
        }
      if (next.empty())
        break;
      active.swap(next);
      if (round == 1)
        best.clear(); // retain only states entering round 3 or later
    }
    require(round <= 50);
    std::cout << "mask " << mask << " rounds " << round << " states "
              << best.size() << " raw bound "
              << peaks[mask][erased(ordinary, mask)] - 6 * pop(mask) << '\n';
  }
  for (int a = 0; a < 16; ++a) {
    int i = (a == 4 || a == 6) ? 0 : (a == 8 || a == 9) ? 1 : -1;
    int w = erased(ordinary, a), limit = 2 + 6 * pop(a);
    if (i < 0)
      require(peaks[a][w] <= limit);
    else {
      require(peaks[a][w + p[i]] <= limit);
      require(peaks[a | (1 << i)][w + p[i]] <= limit);
      std::cout << "repair " << a << " at " << i << " gives "
                << peaks[a][w + p[i]] - 6 * pop(a) << " and "
                << peaks[a | (1 << i)][w + p[i]] - 6 * pop(a) << '\n';
    }
  }
  // For a half twist, check each of the two possible orientations.
  for (int a = 0; a < 16; ++a) {
    int b = ((a & 5) << 1) | ((a & 10) >> 1);
    int wa = erased(ordinary, a), wb = erased(ordinary, b),
        limit = 2 + 6 * pop(a);
    int i = (a == 4 || a == 6) ? 0 : (a == 8 || a == 9) ? 1 : -1;
    if (i < 0)
      require(std::min(peaks[b][wa], peaks[a][wb]) <= limit);
    else {
      int j = i ^ 1;
      require(peaks[b][wa + p[i]] <= limit && peaks[a][wb + p[j]] <= limit);
      require(std::min(peaks[b | (1 << j)][wa + p[i]],
                       peaks[a | (1 << i)][wb + p[j]]) <= limit);
    }
  }
  std::cout << "closed " << saved.size() << " normalized inputs, "
            << one.rows.size() << " and " << two.rows.size() << " seam rows\n";
}
