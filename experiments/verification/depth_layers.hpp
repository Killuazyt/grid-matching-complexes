// Included by check_depth.cpp in its private namespace.
// A layer vertex i occupies bits 2i and 2i+1. A zero means deleted.
// A letter 1, 2 or 3 means retained with 0, 1 or 2 new leaves.
struct Layer {
    int width = 0;
    std::string name;
    std::vector<std::pair<int, int>> edges;
    std::vector<std::vector<int>> neighbours;
    std::unordered_map<Mask, int> memo;

    explicit Layer(const std::string& label) : name(label) {
        bool prism = label == "2xC5";
        bool ladder = (label == "2x2" || label == "2x4" || label == "2x5" || prism);
        bool cube = label == "2x2x2";
        if (ladder) width = 2 * (label.back() - '0');
        else if (cube) width = 8;
        else {
            for (int i = 1; i <= max_width; ++i)
                if (label == std::to_string(i)) width = i;
        }
        require(1 <= width && width <= max_width, "unrecognized layer");
        neighbours.resize(width);
        for (int i = 0; i < width; ++i) {
            for (int j = 0; j < i; ++j) {
                bool adjacent = (i == j+1);
                if (ladder) adjacent = (i == j+2 || (i == j+1 && i%2));
                if (prism && i == j+8) adjacent = true;
                if (cube) {
                    int diff = i ^ j;
                    adjacent = (diff == 1 || diff == 2 || diff == 4);
                }
                if (!adjacent) continue;
                edges.emplace_back(j, i);
                neighbours[j].push_back(i);
                neighbours[i].push_back(j);
            }
        }
        require(edges.size() < 32, "too many edges");
        memo[0] = 0;
    }

    // The argument now indexes edges, not vertices. Use Rule 0 at each
    // candidate edge of a graph with no added leaves. An isolated edge
    // makes the whole matching complex a cone.
    int bare(Mask active) {
        auto p = memo.find(active);
        if (p != memo.end()) return p->second;
        int best = 0;
        for (unsigned i = 0; i < edges.size(); ++i) {
            Mask bit = Mask(1) << i;
            if (!(active & bit)) continue;
            auto [a, b] = edges[i];
            Mask disjoint = active;
            for (unsigned j = 0; j < edges.size(); ++j) {
                auto [x, y] = edges[j];
                if (a == x || a == y || b == x || b == y) disjoint &= ~(Mask(1) << j);
            }
            if (disjoint == (active ^ bit)) return memo[active] = infinity;
            int omit = bare(active ^ bit);
            int take = 1 + bare(disjoint);
            best = std::max(best, std::min(omit, take));
        }
        return memo[active] = best;
    }

    void build(std::vector<std::uint16_t>& eta) {
        for (Mask col = 0; col < eta.size(); ++col) {
            auto letter = [&](int i) { return (col >> (2*i)) & 3; };
            int p = 0;
            while (p < width && letter(p) < 2) ++p;
            if (p == width) {
                Mask active = 0;
                for (unsigned j = 0; j < edges.size(); ++j) {
                    auto [a, b] = edges[j];
                    if (letter(a) && letter(b)) active |= Mask(1) << j;
                }
                eta[col] = bare(active);
            } else {
                // Pivot on one leaf edge at p. Every competitor deletes
                // p and its other endpoint. Every residual word is smaller.
                int ans = infinity;
                Mask rest = col & ~(Mask(3) << (2*p));
                if (letter(p) == 3) ans = std::min(ans, 1 + eta[rest]);
                for (int b : neighbours[p]) {
                    if (letter(b))
                        ans = std::min(ans, 1 + eta[rest & ~(Mask(3) << (2*b))]);
                }
                eta[col] = ans;
            }
        }
    }
};
