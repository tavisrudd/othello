// Exact hereditary defect-deletion search on the order-five position in PG(2,31).
#include <algorithm>
#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

namespace {
// The 28 secants of an eight-arc leave at most 355 free points. Their
// incidences overcount the eight selected points by 48, and disjoint pairs
// of chords account for at most 3 * binomial(8, 4) further duplicates.
constexpr int q = 31, n = 384;
using Mask = std::bitset<n>;
struct Point {
    int x, y;
};
enum class Rule { deletion, game };

// The replay uses GNU libstdc++ for set-bit iteration.
struct Members {
    const Mask &m;
    struct Iter {
        const Mask &m;
        size_t i;
        int operator*() const { return static_cast<int>(i); }
        void operator++() { i = m._Find_next(i); }
        bool operator!=(const Iter &r) const { return i != r.i; }
    };
    Iter begin() const { return {m, m._Find_first()}; }
    Iter end() const { return {m, n}; }
};

struct Position {
    Mask live;
    std::array<Mask, n> compatible; // legal moves after one more selected point
};

int mod(int x) { return (x % q + q) % q; }

struct Plane {
    std::vector<Point> points;
    std::array<int, q> inverse{};
    std::array<Mask, q *(q + 1)> lines;
    std::array<std::array<int, n>, n> joins{};
    Position root;

    int line(Point p, Point r) const {
        if (p.x == r.x)
            return q * q + p.x;
        int a = mod((p.y - r.y) * inverse[mod(p.x - r.x)]);
        return a * q + mod(p.y - a * p.x);
    }
    bool on(int l, Point p) const {
        return l / q == q ? p.x == l % q : mod(p.y - (l / q) * p.x) == l % q;
    }
    Plane(bool swapped = false, Point extra = {0, 0},
          std::array<int, 5> parameters = {1, 2, 4, 8, 16}, bool affine_cells = false) {
        for (int i = 1; i < q; ++i)
            for (int j = 1; j < q; ++j)
                if (i * j % q == 1)
                    inverse[i] = j;
        std::vector<Point> selected{extra};
        for (int t : parameters) {
            if (affine_cells) {
                if (t < 0 || t >= q * q)
                    throw std::invalid_argument("cell outside the affine grid");
                selected.push_back({t / q, t % q});
                continue;
            }
            if (t <= 0 || t >= q)
                throw std::invalid_argument("conic parameter outside the multiplicative group");
            selected.push_back(swapped ? Point{mod(t * t), t} : Point{t, inverse[t]});
        }
        for (int x = 0; x < q; ++x)
            for (int y = 0; y < q; ++y) {
                Point p{x, y};
                bool legal = true;
                for (size_t i = 0; i < selected.size(); ++i) {
                    auto a = selected[i];
                    if (p.x == a.x || p.y == a.y)
                        legal = false;
                    for (size_t j = 0; j < i; ++j)
                        if (on(line(a, selected[j]), p))
                            legal = false;
                }
                if (legal)
                    points.push_back(p);
            }
        if (points.size() > n)
            throw std::logic_error("legal locus exceeds mask capacity");
        for (size_t i = 0; i < selected.size(); ++i) {
            for (size_t j = 0; j < i; ++j) {
                if (selected[i].x == selected[j].x || selected[i].y == selected[j].y)
                    throw std::invalid_argument("repeated row or column");
                for (size_t k = 0; k < j; ++k)
                    if (on(line(selected[j], selected[k]), selected[i]))
                        throw std::invalid_argument("collinear seed");
            }
        }
        int count = static_cast<int>(points.size());
        for (int i = 0; i < count; ++i)
            root.live.set(i);
        for (int l = 0; l < q * (q + 1); ++l)
            for (int i = 0; i < count; ++i)
                if (on(l, points[i]))
                    lines[l].set(i);
        for (int i = 0; i < count; ++i)
            for (int j = 0; j < i; ++j) {
                int l = line(points[i], points[j]);
                joins[i][j] = joins[j][i] = l;
                bool ok = l / q != 0 && l / q != q;
                for (Point a : selected)
                    if (on(l, a))
                        ok = false;
                if (ok) {
                    root.compatible[i].set(j);
                    root.compatible[j].set(i);
                }
            }
    }
    const Mask &chord(int x, int y) const { return lines[joins[x][y]]; }
    Mask after(const Position &s, int x, int y) const {
        return s.compatible[x] & s.compatible[y] & ~chord(x, y);
    }
    bool small(const Position &s, int x, int y) const {
        Mask live = after(s, x, y);
        if (live.none())
            return true;
        if (live.count() != 2)
            return false;
        int p = live._Find_first(), r = live._Find_next(p);
        return s.compatible[p][r] && !chord(p, r)[x] && !chord(p, r)[y];
    }
    Mask defects(const Position &s) const {
        Mask result = s.live;
        for (int x : Members{s.live}) {
            if (!result[x])
                continue;
            for (int y : Members{s.compatible[x]}) {
                if (small(s, x, y)) {
                    result.reset(x);
                    result.reset(y);
                    break;
                }
            }
        }
        return result;
    }
    void advance(const Position &s, int x, int y, Position &target) const {
        target.live = after(s, x, y);
        for (int p : Members{target.live})
            target.compatible[p] = s.compatible[p] & target.live & ~chord(p, x) & ~chord(p, y);
    }
    void advance_one(const Position &s, int x, Position &target) const {
        target.live = s.compatible[x];
        for (int p : Members{target.live})
            target.compatible[p] = s.compatible[p] & target.live & ~chord(p, x);
    }
};

struct Search {
    const Plane &plane;
    Rule rule;
    std::vector<Position> levels = std::vector<Position>(q);
    std::unordered_map<Mask, bool> memo;
    std::unordered_set<Mask> written;
    Search(const Plane &p, Rule r) : plane(p), rule(r) {}

    bool lower(const Mask &old, const Mask &next) const {
        if (rule == Rule::deletion)
            return next != old && (next & ~old).none();
        return true;
    }

    std::vector<std::pair<size_t, int>> replies(const Position &s, int x) const {
        std::vector<std::pair<size_t, int>> order;
        for (int r : Members{s.compatible[x]})
            order.emplace_back(plane.after(s, x, r).count(), r);
        std::sort(order.begin(), order.end());
        return order;
    }
    int witness(const Position &s, const Mask &old, int x, Mask selected, int depth) {
        selected.set(x);
        for (auto [size, r] : replies(s, x)) {
            Position &target = levels.at(depth);
            plane.advance(s, x, r, target);
            Mask next = plane.defects(target);
            if (!lower(old, next))
                continue;
            Mask key = selected;
            key.set(r);
            if (survives(target, next, key, depth + 1))
                return r;
        }
        return -1;
    }
    int unanswered(const Position &s, const Mask &old, Mask selected, int depth) {
        std::vector<std::pair<size_t, int>> order;
        for (int x : Members{old})
            order.emplace_back(s.compatible[x].count(), x);
        std::sort(order.begin(), order.end());
        for (auto [size, x] : order)
            if (witness(s, old, x, selected, depth) < 0)
                return x;
        return -1;
    }
    bool survives(const Position &s, const Mask &old, Mask selected, int depth) {
        if (old.none())
            return true;
        if (auto it = memo.find(selected); it != memo.end())
            return it->second;
        bool ok = unanswered(s, old, selected, depth) < 0;
        if (memo.size() >= 150000)
            memo.clear();
        memo.emplace(selected, ok);
        return ok;
    }

    // The checker reconstructs direct endgame replies. In increasing order
    // of the remaining opponents, write a reply and its continuation tree.
    size_t emit(const Position &s, const Mask &old, Mask selected, int depth,
                std::ostream &out) {
        if (!written.insert(selected).second)
            return 0;
        size_t nodes = 1;
        for (int x : Members{old}) {
            int r = witness(s, old, x, selected, depth);
            if (r < 0)
                throw std::runtime_error("no continuation for certificate");
            auto order = replies(s, x);
            auto entry =
                std::find_if(order.begin(), order.end(), [r](auto p) { return p.second == r; });
            unsigned index = static_cast<unsigned>(entry - order.begin());
            // There are at most 384 labels, so at most two base-128 digits.
            if (index >= 128) {
                out.put(static_cast<char>(128 + (index % 128)));
                index /= 128;
            }
            out.put(static_cast<char>(index));
            Position &target = levels.at(depth);
            plane.advance(s, x, r, target);
            Mask key = selected;
            key.set(x).set(r);
            nodes += emit(target, plane.defects(target), key, depth + 1, out);
        }
        return nodes;
    }
};
#include "mixed_strategy.hpp"
} // namespace

int main(int argc, char **argv) {
    const std::string mode = argc > 1 ? argv[1] : "";
    const bool affine_cells = mode == "--mixed-counter" || mode == "--mixed-strategy";
    const bool specified_seed = argc == 10 && (mode == "--conic-counter" || affine_cells);
    if (specified_seed || (argc == 6 && (mode == "--asymmetric" || mode == "--counter-proof"))) {
        std::string chart = specified_seed ? "P0" : argv[2];
        if (chart != "P0" && chart != "E")
            throw std::invalid_argument("expected P0 or E");
        const int start = specified_seed ? 2 : 3;
        Point extra{std::stoi(argv[start]), std::stoi(argv[start + 1])};
        if (extra.x < 0 || extra.x >= q || extra.y < 0 || extra.y >= q)
            throw std::invalid_argument("reply outside the affine chart");
        std::array<int, 5> parameters{1, 2, 4, 8, 16};
        if (specified_seed)
            for (int i = 0; i < 5; ++i)
                parameters[i] = std::stoi(argv[5 + i]);
        Plane plane(chart == "E", extra, parameters, affine_cells);
        if (mode == "--mixed-strategy") {
            std::ofstream out(argv[start + 2], std::ios::binary);
            out.exceptions(std::ios::badbit | std::ios::failbit);
            NormalPlay search{plane};
            int r = search.strategy(out);
            out.close();
            int cell = r < 0 ? -1 : q * plane.points[r].x + plane.points[r].y;
            std::cout << cell << ' ' << plane.points.size() << '\n';
            return 0;
        }
        Search search(plane, Rule::game);
        Mask defects = plane.defects(plane.root);
        int counter = search.unanswered(plane.root, defects, {}, 0);
        size_t nodes = 0;
        if (counter < 0 || mode != "--asymmetric") {
            std::ofstream out(argv[start + 2], std::ios::binary);
            out.exceptions(std::ios::badbit | std::ios::failbit);
            if (counter < 0) {
                nodes = search.emit(plane.root, defects, {}, 0, out);
            } else {
                Mask key;
                key.set(counter);
                Position half;
                plane.advance_one(plane.root, counter, half);
                nodes = search.emit(half, plane.defects(half), key, 0, out);
            }
            out.close();
        }
        Point next = counter < 0 ? Point{-1, -1} : plane.points[counter];
        std::cout << (counter < 0 ? "P" : "N") << ' ' << plane.points.size() << ' ' << nodes
                  << ' ' << next.x << ' ' << next.y << '\n';
        return 0;
    }
    if (argc != 4)
        throw std::invalid_argument("expected opponent x y and proof path");
    Plane plane;
    int x = std::stoi(argv[1]), y = std::stoi(argv[2]);
    int i = 0;
    while (i < static_cast<int>(plane.points.size()) &&
           (plane.points[i].x != x || plane.points[i].y != y))
        ++i;
    if (i == static_cast<int>(plane.points.size()))
        throw std::invalid_argument("illegal opponent");
    Search search(plane, Rule::deletion);
    Mask old = plane.defects(plane.root);
    int reply = -1;
    if (old[i])
        reply = search.witness(plane.root, old, i, {}, 0);
    else
        for (int r : Members{plane.root.compatible[i]})
            if (plane.small(plane.root, i, r)) {
                reply = r;
                break;
            }
    Point move = reply < 0 ? Point{-1, -1} : plane.points[reply];
    std::cout << x << ' ' << y << ' ' << plane.root.compatible[i].count() << ' ' << old.count()
              << ' ' << move.x << ' ' << move.y;
    {
        std::ofstream proof(argv[3], std::ios::binary);
        proof.exceptions(std::ios::badbit | std::ios::failbit);
        Mask selected;
        selected.set(i);
        Position target;
        if (reply >= 0) {
            selected.set(reply);
            plane.advance(plane.root, i, reply, target);
        } else {
            // A losing position immediately after the opponent's move
            // excludes every possible winning reply, including replacements.
            search.rule = Rule::game;
            search.memo.clear();
            plane.advance_one(plane.root, i, target);
        }
        auto nodes = search.emit(target, plane.defects(target), selected, 0, proof);
        proof.close();
        std::cout << ' ' << nodes;
    }
    std::cout << '\n';
}
