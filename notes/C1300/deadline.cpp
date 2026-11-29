// Bounded normal play on affine cells with both coordinate points at infinity
// selected.
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

template <size_t W> struct Game {
  using Set = std::bitset<W>;
  struct State {
    Set live;
    std::array<Set, W> neighbor;
  };
  int q, size;
  std::vector<int> cells;
  std::vector<int> inverse;
  std::vector<Set> line;
  std::vector<unsigned short> joins;
  std::vector<State> stack;

  int join(int a, int b) const {
    int x = a / q, y = a % q, u = b / q, v = b % q;
    if (x == u)
      return q * q + x;
    int slope = (v - y + q) * inverse[(u - x + q) % q] % q;
    return slope * q + (y + q * q - slope * x) % q;
  }

  Game(int field, const std::vector<int> &seed, int depth)
      : q(field), size(seed.size() + 2), inverse(q), line(q * (q + 1)),
        stack(depth + 2) {
    for (int a = 1; a < q; ++a)
      for (int b = 1; b < q; ++b)
        if (a * b % q == 1)
          inverse[a] = b;
    std::vector<int> occupied(q * (q + 1));
    for (int p : seed) {
      if (p < 0 || p >= q * q)
        throw std::runtime_error("invalid cell");
      int x = p / q, y = p % q;
      if (occupied[y] || occupied[q * q + x])
        throw std::runtime_error("repeated coordinate");
      for (int slope = 0; slope < q; ++slope)
        if (++occupied[slope * q + (y + q * q - slope * x) % q] > 2)
          throw std::runtime_error("three collinear cells");
      ++occupied[q * q + x];
    }
    for (int p = 0; p < q * q; ++p) {
      if (occupied[p % q] || occupied[q * q + p / q])
        continue;
      bool ok = true;
      for (int slope = 1; slope < q && ok; ++slope)
        ok = occupied[slope * q + (p % q + q * q - slope * (p / q)) % q] < 2;
      if (!ok)
        continue;
      const int i = cells.size();
      if (i == W)
        throw std::length_error("insufficient local width");
      cells.push_back(p);
      stack[0].live.set(i);
      for (int slope = 0; slope < q; ++slope)
        line[slope * q + (p % q + q * q - slope * (p / q)) % q].set(i);
      line[q * q + p / q].set(i);
    }
    joins.resize(cells.size() * cells.size());
    for (size_t i = 0; i < cells.size(); ++i)
      for (size_t j = 0; j < i; ++j) {
        int l = join(cells[i], cells[j]);
        joins[i * cells.size() + j] = joins[j * cells.size() + i] = l;
        if (l / q != 0 && l / q != q && !occupied[l]) {
          stack[0].neighbor[i].set(j);
          stack[0].neighbor[j].set(i);
        }
      }
  }

  Set next_pair(const State &s, int x, int y) const {
    return s.neighbor[x] & s.neighbor[y] & ~line[joins[x * cells.size() + y]];
  }

  void advance(int depth, int x) {
    auto &s = stack[depth];
    auto &t = stack[depth + 1];
    t.live = s.neighbor[x];
    for (size_t y = t.live._Find_first(); y < W; y = t.live._Find_next(y))
      t.neighbor[y] = next_pair(s, x, y);
  }

  bool force(int depth, int left, bool winner) {
    const auto &s = stack[depth];
    if (s.live.none())
      return !winner;
    if (left == 0)
      return false;
    // With two plies left the delaying player chooses x. Each such x
    // must admit an immediate winning reply.
    if (left == 2 && !winner) {
      for (size_t x = s.live._Find_first(); x < W; x = s.live._Find_next(x)) {
        const auto &ys = s.neighbor[x];
        size_t y = ys._Find_first();
        while (y < W && next_pair(s, x, y).any())
          y = ys._Find_next(y);
        if (y == W)
          return false;
      }
      return true;
    }
    std::array<int, W> order;
    int count = 0;
    for (size_t x = s.live._Find_first(); x < W; x = s.live._Find_next(x)) {
      const auto &next = s.neighbor[x];
      const int degree = next.count();
      if (!degree)
        return winner;
      if (left == 1 || degree == 1)
        continue;
      if (degree == 2 || degree == 3) {
        const int a = next._Find_first(), b = next._Find_next(a);
        const bool ab =
            s.neighbor[a][b] && !line[joins[a * cells.size() + b]][x];
        if (degree == 2) {
          if (ab)
            return winner;
        } else {
          const int c = next._Find_next(b);
          const bool ac =
              s.neighbor[a][c] && !line[joins[a * cells.size() + c]][x];
          const bool bc =
              s.neighbor[b][c] && !line[joins[b * cells.size() + c]][x];
          int edges = ab + ac + bc;
          if (edges == 2 ||
              (edges == 3 && line[joins[a * cells.size() + b]][c]))
            return winner;
        }
        continue;
      }
      order[count++] =
          (winner || left <= 4 ? degree : int(W) - degree) * int(W) + int(x);
    }
    std::sort(order.begin(), order.begin() + count);
    for (int i = 0; i < count; ++i) {
      int x = order[i] % int(W);
      auto &child = stack[depth + 1];
      child.live = s.neighbor[x];
      bool immediate = false;
      for (size_t y = child.live._Find_first(); y < W;
           y = child.live._Find_next(y)) {
        child.neighbor[y] = next_pair(s, x, y);
        if (child.neighbor[y].none()) {
          immediate = true;
          break;
        }
      }
      if (!immediate && force(depth + 1, left - 1, !winner) == winner)
        return winner;
    }
    return !winner;
  }

  int win_choice(int depth, int left, int preferred) {
    const auto &s = stack[depth];
    std::vector<std::pair<int, int>> order;
    for (size_t x = s.live._Find_first(); x < W; x = s.live._Find_next(x))
      order.emplace_back(
          cells[x] == preferred ? -1 : int(s.neighbor[x].count()), x);
    std::sort(order.begin(), order.end());
    for (auto [score, x] : order) {
      advance(depth, x);
      if (force(depth + 1, left - 1, false))
        return cells[x];
    }
    return -1;
  }

  void cover(int deadline) {
    std::vector<std::pair<int, int>> order;
    for (size_t x = 0; x < cells.size(); ++x)
      order.emplace_back(-int(stack[0].neighbor[x].count()), x);
    std::sort(order.begin(), order.end());
    std::vector<int> choices(cells.size());
    for (auto [score, x] : order) {
      advance(0, x);
      choices[x] = win_choice(1, deadline - size - 1, -1);
      if (choices[x] < 0) {
        std::cout << "-1\n";
        return;
      }
    }
    for (int r : choices)
      std::cout << r << ' ';
    std::cout << '\n';
  }

  void row(int deadline) {
    for (size_t x = 0; x < cells.size(); ++x) {
      int preferred;
      if (!(std::cin >> preferred))
        throw std::runtime_error("missing row entry");
      advance(0, x);
      std::cout << win_choice(1, deadline - size - 1, preferred) << ' ';
    }
    int extra;
    if (std::cin >> extra)
      throw std::runtime_error("trailing row entry");
    std::cout << '\n';
  }
};

template <size_t W>
void run(int q, int limit, const std::vector<int> &seed,
         const std::string &mode) {
  int left = limit - int(seed.size()) - 2;
  if (left < 0)
    throw std::runtime_error("deadline precedes seed");
  auto game = std::make_unique<Game<W>>(q, seed, left);
  if (mode == "row")
    game->row(limit);
  else if (mode == "cover")
    game->cover(limit);
  else if (mode == "candidates") {
    std::vector<std::pair<int, int>> order;
    for (size_t i = 0; i < game->cells.size(); ++i)
      order.emplace_back(game->stack[0].neighbor[i].count(), game->cells[i]);
    std::sort(order.begin(), order.end());
    for (auto [score, p] : order)
      std::cout << p << ' ';
    std::cout << '\n';
  } else if (mode == "value")
    std::cout << game->force(0, left, left % 2 != 0) << '\n';
  else
    throw std::runtime_error("unknown operation");
}

int main(int argc, char **argv) {
  if (argc < 6)
    throw std::runtime_error("expected mode, order, deadline and affine seed");
  std::string mode = argv[1];
  int q = std::stoi(argv[2]), limit = std::stoi(argv[3]);
  if (q != 29 && q != 31)
    throw std::runtime_error("unsupported order");
  std::vector<int> seed;
  for (int i = 4; i < argc; ++i)
    seed.push_back(std::stoi(argv[i]));
  if (seed.size() >= 7 || (q == 29 && seed.size() >= 6)) {
    try {
      run<256>(q, limit, seed, mode);
      return 0;
    } catch (const std::length_error &) {
    }
  }
  try {
    run<384>(q, limit, seed, mode);
  } catch (const std::length_error &) {
    run<768>(q, limit, seed, mode);
  }
}
