// C++17. Close the ten-vertex layer P2 x C5 with any subset of
// the ten straight closing edges. This program reads no data files.
// The decisions in the strip recurrence are evaluated by a search
// on attainable budgets, with an equality-checked transposition table.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Word = uint64_t;
const int bad = 100;
void test(bool ok) {
  if (!ok)
    throw runtime_error("failed condition");
}

struct Verify {
  int m, pow3[13];
  vector<int> wt;
  vector<int8_t> local;
  vector<uint64_t> cache;

  vector<pair<int, int>> edges;
  vector<int> star;
  vector<int> incident;
  vector<int> bare;
  void graph() {
    m = 10;
    for (int i = 0; i < 10; ++i) {
      edges.emplace_back(i, (i + 2) % 10);
      if ((i & 1) == 0)
        edges.emplace_back(i, i + 1);
    }
    test(edges.size() == 15);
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
        if (!(w & (1u << (2 * k))))
          h &= ~star[k];
      return bare[h];
    }
    int i = (31 - __builtin_clz(leaves)) / 2;
    uint32_t z = w & ~(3u << (2 * i));
    int low = bad;
    if (w & (1u << (2 * i)))
      low = min(low, 1 + local[z]);
    for (int x = incident[i]; x; x &= x - 1) {
      int h = 2 * __builtin_ctz(x);
      if (z & (3u << h))
        low = min(low, 1 + local[z & ~(3u << h)]);
    }
    return low;
  }
  // 0=DR, 1=DD, 2=DP, 3=RR, 4=PR, 5=two leaves with R,
  // 6,7 are the undecided forms of RR,PR.
  bool prove(Word w, uint32_t open, int bound) {

    if (!open) {
      uint64_t pack = score_half[0][w & 32767] + score_half[1][w >> 15];
      return wt[pack & 65535] - 3 * local[pack >> 16] <= bound;
    }
    test(-95 < bound && bound < 95);
    auto &line = cache[((w ^ (w >> 23)) * 0x2545f4914f6cdd1dULL) >> 42];
    auto record = [&](bool result) {
      if ((line >> 16) != w)
        line = (w << 16) | 0xff00;
      if (result)
        line = (line & ~Word(0xff00)) | (Word(bound + 100) << 8);
      else
        line = (line & ~Word(255)) | Word(bound + 100);
      return result;
    };
    if ((line >> 16) == w) {
      if (bound + 100 <= int(line & 255))
        return false;
      if (bound + 100 >= int((line >> 8) & 255))
        return true;
    }
    for (uint32_t todo = open; todo;) {
      int i = 31 - __builtin_clz(todo);
      todo ^= 1u << i;
      Word base = 1ull << (3 * i), a = (w >> (3 * i)) & 7;
      Word z = w - a * base;
      uint32_t active = open ^ (1u << i);
      // Test the omitted-edge case before placing any new leaves.
      bool ok = prove(z + (a - 3) * base, active, bound) &&
                prove(z + base, active, bound + 3);
      if (!ok)
        ok = prove(z + (a - 2) * base, active, bound) &&
             prove(z + 2 * base, active, bound);
      if (ok)
        return record(true);
    }
    return record(false);
  }

  uint64_t score_half[2][32768] = {};
  vector<uint32_t> raw;
  vector<int> one;
  int R;
  void setup() {
    graph();
    pow3[0] = 1;
    for (int i = 0; i < m; i++)
      pow3[i + 1] = 3 * pow3[i];
    wt.resize(pow3[m]);
    R = (int(wt.size()) - 1) / 2;
    int size = 1 << (2 * m);
    local.resize(size);
    one.resize(size);
    for (int i = 0; i < size; i++) {
      local[i] = lower(i);
      one[i] = local[i];
      for (int p = 0; p < m; p++) {
        int a = (i >> (2 * p)) & 3;
        if (a >= 2)
          one[i] = min(one[i], 1 + one[i & ~(3 << (2 * p))]);
      }
      for (auto [p, q] : edges)
        if ((i & (3 << (2 * p))) && (i & (3 << (2 * q))))
          one[i] = min(one[i], 1 + one[i & ~(3 << (2 * p)) & ~(3 << (2 * q))]);
    }
    raw.resize(wt.size());
    for (int v = 0; v < (int)wt.size(); v++)
      for (int i = 0; i < m; i++)
        raw[v] |= ((v / pow3[i]) % 3) << (2 * i);
    for (int part = 0; part < 2; part++)
      for (int w = 0; w < 32768; w++) {
        int suf = 0, col = 0;
        for (int j = 0; j < 5 && 5 * part + j < m; j++) {
          int i = j + 5 * part, a = (w >> (3 * j)) & 7;
          if (a >= 3 && a <= 5)
            col |= (a - 2) << (2 * i);
          suf += (a == 1 ? 0 : a == 2 ? 2 : 1) * pow3[i];
        }
        score_half[part][w] = suf + (uint64_t(col) << 16);
      }
    cache.resize(1u << 22);
  }
  vector<int> step(int residue) {
    vector<int> next(wt.size(), -2 * m);
    for (int &y : next)
      y -= (y - residue + 12 * m) % 3;
    fill(cache.begin(), cache.end(), 0);
    for (int i = 0; i < int(wt.size()); i++) {
      int &cost = next[i];
      uint32_t active = 0;
      Word initial = 0;
      for (int j = 0; j < m; j++) {
        int a = (raw[i] >> (2 * j)) & 3;
        if (!a)
          continue;
        active |= 1u << j;
        initial |= Word(5 + a) << (3 * j);
        if (a == 2)
          cost = max(cost, next[i - 2 * pow3[j]] - 3);
      }
      for (auto [j, k] : edges) {
        int a = (raw[i] >> (2 * j)) & 3, b = (raw[i] >> (2 * k)) & 3;
        if (a && b)
          cost = max(cost, next[i - a * pow3[j] - b * pow3[k]] - 3);
      }
      for (uint32_t s = active;; s = (s - 1) & active) {
        Word x = initial;
        for (uint32_t y = s; y; y &= y - 1) {
          int j = __builtin_ctz(y);
          x = (x & ~(7ull << (3 * j))) | (1ull << (3 * j));
        }
        int shift = 3 * __builtin_popcount(s) - m;
        while (!prove(x, active ^ s, cost + shift)) {
          cost += 3;
          test(cost < 6 * m);
        }
        if (!s)
          break;
      }
    }
    return next;
  }

  int state(int mask) {
    int z = R;
    for (int i = 0; i < m; i++)
      if ((mask >> i) & 1)
        z -= pow3[i];
    return z;
  }

  // Simultaneous automorphisms of the two ends.
  bool representative(int mask) {
    for (int flip = 0; flip < 2; flip++)
      for (int reflect = 0; reflect < 2; reflect++)
        for (int shift = 0; shift < 5; shift++) {
          int x = 0;
          for (int j = 0; j < 10; j++)
            if ((mask >> j) & 1) {
              int r = (j & 1) ^ flip, c = reflect ? 4 - j / 2 : j / 2;
              x |= 1 << (2 * ((c + shift) % 5) + r);
            }
          if (x < mask)
            return false;
        }
    return true;
  }

  void check(int marks) {
    vector<int> batch;
    for (int u = 0; u < 1024; u++)
      if (__builtin_popcount(u) == marks && representative(u))
        batch.push_back(state(u));
    test(!batch.empty());
    // The mask erases the corresponding letters on a one-layer strip.
    for (int w = 0; w < int(wt.size()); w++) {
      int cost = -2 * m;
      for (int z : batch) {
        uint32_t keep = raw[z] | (raw[z] << 1);
        cost = max(cost, m - 3 * one[raw[w] & keep]);
      }
      wt[w] = cost;
    }
    vector<int> history[3];
    for (int n = 1; n <= 30; n++) {
      if (n >= 3)
        for (int w : batch)
          test(wt[w] <= 1 + 3 * marks);
      if (n >= 6 && history[n % 3] == wt) {
        cout << "marks " << marks << " reps " << batch.size() << " repeats "
             << n - 3 << " " << n << endl;
        return;
      }
      history[n % 3] = wt;
      wt = step((n + 1) * m % 3);
    }
    throw runtime_error("no certified repeat");
  }
};

int main() {
  Verify t;
  t.setup();
  for (int q = 0; q <= 10; q++)
    t.check(q);
}
