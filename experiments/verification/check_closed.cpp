// C++17. Compile in the verification directory, or update the include below.
// This is a self-contained finite proof by iteration. No data files are used.
#define GRID_DEPTH_SEARCH
#include "check_depth.cpp"

namespace {

using Table = std::vector<int>;

// Upper bounds for 8n - 3(|F| + eta(link F)). The first layer is a word.
// The last layer loses a fixed subset of vertices. Only the first end
// may carry a pendant. All vertices are indexed as in depth_layers.hpp.
struct Closed : Test {
  Mask black;
  int spare;
  Table one;
  std::vector<Mask> letters, live;

  explicit Closed(bool cube)
      : Test(cube ? "2x2x2" : "2x4"), black(cube ? 105 : 153),
        spare(cube ? 1 : 2) {
    require(m == 8 && !(black & (1u << spare)), "checkerboard");
    one.resize(v.size());
    letters.resize(v.size());
    live.resize(v.size());
    for (int w = 0; w < power[m]; ++w) {
      for (int i = 0; i < m; ++i) {
        int a = w / power[i] % 3;
        letters[w] |= Mask(a) << (2 * i);
        if (a)
          live[w] |= Mask(1) << i;
      }
      one[w] = std::max(-2 * m, m - 3 * eta[letters[w]]);
      fixed(w, one);
    }
  }

  // Deleting the endpoints of a fixed internal edge gives a smaller word.
  void fixed(int w, Table &next) const {
    for (int i = 0; i < m; ++i) {
      int a = w / power[i] % 3;
      if (!a)
        continue;
      int d = w - a * power[i];
      if (a == 2)
        next[w] = std::max(next[w], next[d] - 3);
      for (int j : layer.neighbours[i]) {
        if (j >= i)
          continue;
        int b = w / power[j] % 3;
        if (b)
          next[w] = std::max(next[w], next[d - b * power[j]] - 3);
      }
    }
  }

  int remove(int w, Mask deleted) const {
    for (int i = 0; i < m; ++i)
      if (deleted & (Mask(1) << i))
        w -= (w / power[i] % 3) * power[i];
    return w;
  }

  // v is a valid table at length n-1. The new table is valid at n.
  Table extend(int n) {
    std::fill(cache.begin(), cache.end(), Entry{});
    Table next(v.size(), -2 * m - ((3 - (n + 2) * m % 3) % 3));
    for (int w = 0; w < power[m]; ++w) {
      fixed(w, next);
      for (Mask s = live[w];; s = (s - 1) & live[w]) {
        int right = ordinary, shift = -m;
        Mask left = letters[w];
        for (int j = 0; j < m; ++j) {
          if (!(s & (Mask(1) << j)))
            continue;
          left &= ~(Mask(3) << (2 * j));
          right -= power[j];
          shift += 3;
        }
        while (!cut(left, right, live[w] ^ s, next[w] + shift)) {
          next[w] += 3;
          require(next[w] <= 5 * m, "search bound");
        }
        if (!s)
          break;
      }
    }
    return next;
  }

  // Batch all listed last-layer masks using the pointwise maximum of
  // their length-one tables. The tests therefore cover every combination
  // of a first-layer word and a last-layer mask in their two lists.
  void check(const std::vector<Mask> &ends, const std::vector<int> &starts,
             int budget) {
    require(!ends.empty() && !starts.empty(), "empty batch");
    for (int w = 0; w < power[m]; ++w) {
      int a = -2 * m;
      for (Mask s : ends)
        a = std::max(a, one[remove(w, s)]);
      v[w] = a;
    }
    Table history[3];
    for (int n = 1; n <= 30; ++n) {
      for (int w : starts)
        require(v[w] <= budget, "endpoint estimate");
      if (history[n % 3] == v) {
        std::cout << layer.name << " batch " << ends.size() << " budget "
                  << budget << " repeats at " << n - 3 << " and " << n << '\n';
        return;
      }
      history[n % 3] = v;
      v = extend(n + 1);
    }
    throw std::runtime_error("no certified repeat");
  }

  // The only permutations used are translations of a binary cube
  // or independent reversals of the two ladder coordinates.
  bool representative(Mask s) const {
    for (int t = 0; t < 8; ++t) {
      if (layer.name == "2x4" && t != 0 && t != 1 && t != 6 && t != 7)
        continue;
      Mask q = 0;
      for (int i = 0; i < 8; ++i)
        if (s & (Mask(1) << i))
          q |= Mask(1) << (i ^ t);
      if (q < s)
        return false;
    }
    return true;
  }

  void run() {
    for (int size = 0; size <= 8; ++size) {
      std::vector<Mask> ends;
      std::vector<int> starts;
      for (Mask s = 0; s < 256; ++s) {
        if (__builtin_popcount(s) != size || s == black || s == (255 ^ black))
          continue;
        if (representative(s)) {
          ends.push_back(s);
          starts.push_back(remove(ordinary, s));
        }
      }
      check(ends, starts, 1 + 3 * size);
    }
    // Reflect the open path if needed to put the new pendant first.
    int w = remove(ordinary, black) + power[spare];
    check({black}, {w}, 13);
    check({black | (Mask(1) << spare)}, {w}, 13);
  }
};
} // namespace

int main() {
  try {
    Closed(true).run();
    Closed(false).run();
  } catch (const std::exception &error) {
    std::cerr << "failed: " << error.what() << '\n';
    return 1;
  }
}
