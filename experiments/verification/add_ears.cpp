// Generate every selected-edge decoration of a simple graph on 4..11
// vertices. Each new vertex sees exactly the endpoints of its edge.
// The input core has minimum degree at least three.
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
struct Graph {
  int n, final_size;
  bool a[12][12]{};
  int deg[12]{};
  vector<pair<int, int>> edges;
  long long total = 0;

  Graph(const string &s, int target) : n(s.at(0) - 63), final_size(target) {
    if (n < 4 || target > 12 || n >= target ||
        int(s.size()) != 1 + (n * (n - 1) / 2 + 5) / 6)
      throw invalid_argument("order");
    for (unsigned char c : s)
      if (c < 63 || c > 126)
        throw invalid_argument("character");
    for (int j = 1, k = 0; j < n; j++)
      for (int i = 0; i < j; i++, k++)
        if ((s.at(1 + k / 6) - 63) & (32 >> (k % 6))) {
          a[j][i] = true;
          edges.emplace_back(i, j);
          deg[i]++;
          deg[j]++;
        }
    if (*min_element(deg, deg + n) < 3)
      throw invalid_argument("degree");
  }
  void output() {
    char s[14]{};
    s[0] = char(63 + final_size);
    int bits = final_size * (final_size - 1) / 2;
    int len = 1 + (bits + 5) / 6;
    fill(s + 1, s + len, char(63));
    for (int j = 1, k = 0; j < final_size; ++j)
      for (int i = 0; i < j; i++, k++)
        if (a[j][i])
          s[1 + k / 6] += char(32 >> (k % 6));
    s[len] = '\n';
    cout.write(s, len + 1);
    total++;
  }
  void visit(int start, int next) {
    if (next == final_size) {
      output();
      return;
    }
    for (int h = start; h <= int(edges.size()) - (final_size - next); ++h) {
      auto [i, j] = edges[h];
      a[next][i] = a[next][j] = true;
      visit(h + 1, next + 1);
      a[next][i] = a[next][j] = false;
    }
  }
};
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  if (argc != 2)
    throw invalid_argument("supply desired final order");
  int target = stoi(argv[1]);
  string s;
  long long input = 0, generated = 0;
  while (cin >> s) {
    Graph g(s, target);
    g.visit(0, g.n);
    ++input;
    generated += g.total;
  }
  cout.flush();
  if (!cin.eof() || !cout || !input)
    throw runtime_error("bad stream");
  cerr << input << " cores, " << generated << " decorations\n";
}
