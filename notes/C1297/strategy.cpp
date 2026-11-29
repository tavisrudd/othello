// Normal play on affine points after two occupied points at infinity.
#include <algorithm>
#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int q = 29, n = 384;
using Mask = std::bitset<n>;
struct Point {
  int x, y;
};
struct Members {
  const Mask &mask;
  struct Iterator {
    const Mask &mask;
    size_t i;
    int operator*() const { return static_cast<int>(i); }
    void operator++() { i = mask._Find_next(i); }
    bool operator!=(const Iterator &other) const { return i != other.i; }
  };
  Iterator begin() const { return {mask, mask._Find_first()}; }
  Iterator end() const { return {mask, n}; }
};
struct Position {
  Mask live;
  std::array<Mask, n> compatible;
};
struct Plane {
  std::vector<Point> points;
  std::array<int, q> inverse{};
  std::array<std::array<unsigned short, n>, n> joins{};
  std::array<Mask, q *(q + 1)> lines{};
  Position root;
  int line(Point a, Point b) const {
    if (a.x == b.x)
      return q * q + a.x;
    int slope = (q + a.y - b.y) * inverse[(q + a.x - b.x) % q] % q;
    return slope * q + (a.y + q * q - slope * a.x) % q;
  }
  explicit Plane(const std::vector<Point> &seed) {
    for (int a = 1; a < q; ++a)
      for (int b = 1; b < q; ++b)
        if (a * b % q == 1)
          inverse[a] = b;
    std::array<int, q *(q + 1)> occupied{};
    for (auto p : seed) {
      for (int a = 0; a < q; ++a)
        ++occupied[a * q + (p.y + q * q - a * p.x) % q];
      ++occupied[q * q + p.x];
    }
    for (auto p : seed) {
      if (occupied[p.y] > 1 || occupied[q * q + p.x] > 1)
        throw std::invalid_argument("repeated row or column");
    }
    if (*std::max_element(occupied.begin(), occupied.end()) > 2)
      throw std::invalid_argument("three collinear seed points");
    for (int x = 0; x < q; ++x)
      for (int y = 0; y < q; ++y) {
        if (occupied[y] || occupied[q * q + x])
          continue;
        bool ok = true;
        for (int a = 1; a < q && ok; ++a)
          ok = occupied[a * q + (y + q * q - a * x) % q] < 2;
        if (!ok)
          continue;
        const int i = points.size();
        if (i >= n)
          throw std::out_of_range("legal menu too large");
        points.push_back({x, y});
        root.live.set(i);
        for (int a = 0; a < q; ++a)
          lines[a * q + (y + q * q - a * x) % q].set(i);
        lines[q * q + x].set(i);
      }
    for (int i : Members{root.live})
      for (int j = 0; j < i; ++j) {
        int l = line(points[i], points[j]);
        joins[i][j] = joins[j][i] = l;
        if (l / q != 0 && l / q != q && occupied[l] == 0) {
          root.compatible[i].set(j);
          root.compatible[j].set(i);
        }
      }
  }
  const Mask &chord(int x, int y) const { return lines[joins[x][y]]; }
  void advance_one(const Position &state, int x, Position &child) const {
    child.live = state.compatible[x];
    for (int y : Members{child.live})
      child.compatible[y] = state.compatible[y] & child.live & ~chord(x, y);
  }
};
#include "../C80/mixed_strategy.hpp"
} // namespace

int main(int argc, char **argv) {
  if (argc < 3)
    throw std::invalid_argument("expected proof path and affine seed");
  std::vector<Point> seed;
  for (int i = 2; i < argc; ++i) {
    int id = std::stoi(argv[i]);
    if (id < 0 || id >= q * q)
      throw std::invalid_argument("cell outside grid");
    seed.push_back({id / q, id % q});
  }
  Plane plane(seed);
  NormalPlay search{plane};
  std::ofstream out(argv[1], std::ios::binary);
  out.exceptions(std::ios::badbit | std::ios::failbit);
  int win = search.strategy(out);
  out.close();
  std::cout << (win < 0 ? -1 : q * plane.points[win].x + plane.points[win].y)
            << ' ' << plane.points.size() << '\n';
}
