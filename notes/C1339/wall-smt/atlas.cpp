// Reassemble labelled rows from the finite torus fibres of individual boxes.
#include "torus.hpp"
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <tuple>
#include <vector>

namespace {
using Square =
    std::array<Vec, 3>; // origin in half-units, two side vectors in full units
struct Weights {
  std::array<long long, 31> tents{};
  std::array<long long, 5> squared{};
  long long index = 0;
  void add(const Weights &rhs) {
    for (int i = 0; i < 31; ++i)
      tents[i] += rhs.tents[i];
    for (int i = 0; i < 5; ++i)
      squared[i] += rhs.squared[i];
    index += rhs.index;
  }
};
using Atlas = std::vector<Square>;
int mod3(int n) { return (n % 3 + 3) % 3; }
void orient(Vec &col, Vec &origin) {
  int lead =
      *std::find_if(col.begin(), col.end(), [](int a) { return a != 0; });
  if (lead < 0)
    for (int j = 0; j < 5; ++j) {
      origin[j] = mod3(origin[j] + col[j] / 2);
      col[j] = -col[j];
    }
}
Square canonical(Square s) {
  orient(s[1], s[0]);
  orient(s[2], s[0]);
  if (s[2] < s[1])
    std::swap(s[1], s[2]);
  return s;
}
std::vector<int> numbers(std::string s) {
  for (auto &c : s)
    if (c < '0' || c > '9')
      c = ' ';
  std::istringstream in(s);
  std::vector<int> all;
  int a;
  while (in >> a)
    all.push_back(a);
  return all;
}
std::array<Atlas, 2> load(const char *path) {
  Atlas z, w;
  std::array<Vec, 6> axes{};
  axes[5].fill(-6);
  for (int i = 0; i < 5; ++i)
    axes[i][i] = 6;
  for (int i = 0; i < 6; ++i)
    for (int j = 0; j < i; ++j)
      z.push_back(canonical(Square{Vec{}, axes[i], axes[j]}));
  std::map<std::pair<int, int>, Vec> components;
  std::ifstream file(path);
  std::string line;
  while (std::getline(file, line)) {
    if (!line.starts_with("component ") && !line.starts_with("node-pair "))
      continue;
    auto ns = numbers(line);
    if (line.starts_with("component ")) {
      assert(ns.size() == 7);
      Vec v{};
      for (int j = 0; j < 5; ++j) {
        assert(ns[j + 2] % 2 == 0);
        v[j] = ns[j + 2] / 2;
      }
      assert(components.emplace(std::pair{ns[0], ns[1]}, v).second);
    } else {
      assert(ns.size() == 6);
      auto o = components.at({ns[2], 0}), x = components.at({0, ns[4]});
      auto opp = components.at({ns[3], 0}), y = components.at({0, ns[5]});
      Vec a{}, b{};
      for (int j = 0; j < 5; ++j) {
        a[j] = 2 * (mod3(x[j] - o[j] + 1) - 1);
        b[j] = 2 * (mod3(y[j] - o[j] + 1) - 1);
        assert(mod3(o[j] + (a[j] + b[j]) / 2) == opp[j]);
      }
      w.push_back(canonical(Square{o, a, b}));
    }
  }
  assert(z.size() == 15 && w.size() == 45 && components.size() == 21);
  return {z, w};
}
struct Action {
  Vec p;
  unsigned mask;
  Square apply(const Square &s) const {
    Square t{};
    for (int i = 0; i < 3; ++i)
      for (int j = 0; j < 5; ++j) {
        int n = s[i][p[j]] * ((mask >> j & 1) ? -1 : 1);
        t[i][j] = i ? n : mod3(n);
      }
    return canonical(t);
  }
  int sign() const {
    int parity = std::popcount(mask);
    for (int j = 0; j < 5; ++j)
      for (int i = 0; i < j; ++i)
        parity += (p[i] > p[j]);
    return parity % 2 ? -1 : 1;
  }
};
struct Job {
  Vec origin;
  int target;
};
struct Family {
  std::vector<std::vector<int>> labels;
  std::vector<Weights> weights;
  std::map<Cols, std::vector<Job>> shapes;
  Family(const Atlas &left, const Atlas &right,
         const std::vector<Action> &actions) {
    std::map<Square, int> ids;
    for (auto &a : actions) {
      auto &row = labels.emplace_back();
      for (auto &s : right) {
        auto key = a.apply(s);
        if (!ids.contains(key)) {
          int id = ids.size();
          ids.emplace(key, id);
        }
        row.push_back(ids.at(key));
      }
    }
    weights.resize(ids.size());
    for (auto &[right_box, id] : ids)
      for (auto &left_box : left) {
        Cols sides{left_box[1], left_box[2], right_box[1], right_box[2]};
        std::sort(sides.begin(), sides.end());
        Vec o{};
        for (int i = 0; i < 5; ++i)
          o[i] = mod3(left_box[0][i] + right_box[0][i]);
        shapes[sides].push_back({o, id});
      }
  }
  void write(const std::string &name,
             const std::vector<Action> &actions) const {
    for (size_t i = 0; i < actions.size(); ++i) {
      const auto &a = actions[i];
      Weights w;
      for (auto target : labels[i])
        w.add(weights[target]);
      std::cout << "g " << name << " ";
      for (auto j : a.p)
        std::cout << j;
      std::cout << " " << a.mask << " " << a.sign();
      auto degrees = w.squared;
      for (auto &x : degrees) {
        assert(x % 81 == 0);
        x /= 81;
        std::cout << " " << x;
      }
      std::cout << " " << w.index;
      for (int s = 1; s < 32; ++s) {
        long long anchor = -w.tents[s - 1];
        for (int j = 0; j < 5; ++j)
          if (s >> j & 1)
            anchor += 4 * degrees[j];
        std::cout << " " << anchor;
      }
      std::cout << '\n';
    }
  }
};
} // namespace
int main(int argc, char **argv) {
  if (argc != 4) {
    std::cerr << "usage: atlas marked-incidences gate-table full|example\n";
    return 2;
  }
  auto [z, w] = load(argv[1]);
  Gate gate{};
  int d, r, pos, neg, t;
  std::ifstream gates(argv[2]);
  while (gates >> d >> r >> pos >> neg >> t) {
    assert(d > 0 && d < 128 && r >= 0 && r < 3 * d);
    gate.accept[d][r][0] = pos;
    gate.accept[d][r][1] = neg;
    gate.accept[d][r][2] = t;
  }
  assert(gates.eof());
  const std::string mode = argv[3];
  assert(mode == "full" || mode == "example" || mode == "denominators");
  std::set<int> denominators;
  std::vector<Action> actions;
  Vec p{0, 1, 2, 3, 4};
  do {
    for (unsigned mask = 0; mask < 32; ++mask)
      if (mode != "example" || (p == Vec{4, 2, 0, 1, 3} && mask == 28))
        actions.push_back({p, mask});
  } while (std::next_permutation(p.begin(), p.end()));
  for (std::string name : {"ZZ", "ZW", "WW"}) {
    Family family(name[0] == 'Z' ? z : w, name[1] == 'Z' ? z : w, actions);
    long long boxes = 0, fibres = 0;
    for (auto &[sides, jobs] : family.shapes) {
      Cols cols = sides;
      std::array<int, 4> lengths{};
      long long volume = 1;
      for (int i = 0; i < 4; ++i) {
        for (auto x : cols[i])
          lengths[i] = std::gcd(lengths[i], x);
        for (auto &x : cols[i])
          x /= lengths[i];
        volume *= lengths[i];
      }
      if (mode == "denominators") {
        torus_detail::Matrix m{};
        for (int i = 0; i < 5; ++i)
          for (int j = 0; j < 4; ++j)
            m[i][j] = cols[j][i];
        Vec coef{};
        for (int i = 0; i < 5; ++i)
          coef[i] = (i & 1 ? -1 : 1) * torus_detail::minor4(m, i, 4);
        for (int n = 1; n < 243; ++n) {
          int v = n, x = 0;
          for (auto c : coef) {
            const int digit = v % 3;
            x += c * (digit == 2 ? -1 : digit);
            v /= 3;
          }
          if (x)
            denominators.insert(std::abs(x));
        }
        continue;
      }
      Shape shape(cols);
      Weights base;
      long long index = 0;
      for (int i = 0; i < 5; ++i) {
        auto minor = shape.minors[i] * volume;
        index = std::gcd(index, minor);
        base.squared[i] = minor * minor;
      }
      base.index = index * index;
      boxes += jobs.size();
      if (index == 0)
        continue;
      std::sort(jobs.begin(), jobs.end(),
                [](auto &a, auto &b) { return a.origin < b.origin; });
      Vec previous{-1, -1, -1, -1, -1};
      for (auto &job : jobs) {
        if (previous != job.origin) {
          base.tents = shape.measure(job.origin, lengths, gate);
          previous = job.origin;
          ++fibres;
        }
        family.weights[job.target].add(base);
      }
    }
    if (mode == "denominators")
      continue;
    family.write(name, actions);
    std::cerr << name << " signed actions=" << actions.size()
              << " boxes=" << boxes << " shapes=" << family.shapes.size()
              << " distinct transverse box inputs=" << fibres << "\n";
  }
  for (int d : denominators)
    std::cout << d << "\n";
}
