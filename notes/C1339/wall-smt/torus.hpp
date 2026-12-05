#pragma once

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <set>
#include <vector>

using Vec = std::array<int, 5>;
using Cols = std::array<Vec, 4>;

struct Gate {
  bool accept[128][384][3]{};
};

namespace torus_detail {
using Matrix = std::array<std::array<long long, 5>, 5>;
using Residue = std::array<int, 5>;

inline long long determinant(const Matrix &a, int n) {
  std::array<int, 5> p{0, 1, 2, 3, 4};
  long long result = 0;
  do {
    int inversions = 0;
    long long term = 1;
    for (int i = 0; i < n; ++i) {
      term *= a[i][p[i]];
      for (int j = 0; j < i; ++j)
        inversions += p[j] > p[i];
    }
    result += (inversions & 1) ? -term : term;
  } while (std::next_permutation(p.begin(), p.begin() + n));
  return result;
}

inline int mod(long long x, int m) {
  int r = static_cast<int>(x % m);
  return r < 0 ? r + m : r;
}

inline long long minor4(const Matrix &a, int row, int col) {
  Matrix b{};
  int ii = 0;
  for (int i = 0; i < 5; ++i) {
    if (i == row)
      continue;
    int jj = 0;
    for (int j = 0; j < 5; ++j) {
      if (j != col)
        b[ii][jj++] = a[i][j];
    }
    ++ii;
  }
  return determinant(b, 4);
}

struct Ray {
  int support;
  unsigned decks = 0;
  int d;
  Matrix inverse_numerator;
  std::vector<Residue> kernel;
  std::array<unsigned, 4> positive_decks{};
};
} // namespace torus_detail

struct Shape {
  std::array<long long, 5> minors{};

  explicit Shape(const Cols &dirs) {
    using namespace torus_detail;
    Matrix matrix{};
    for (int i = 0; i < 5; ++i)
      for (int j = 0; j < 4; ++j) {
        assert(std::abs(dirs[j][i]) <= 1);
        matrix[i][j] = dirs[j][i];
      }
    for (int i = 0; i < 5; ++i) {
      Matrix block{};
      int row = 0;
      for (int k = 0; k < 5; ++k) {
        if (k == i)
          continue;
        for (int j = 0; j < 4; ++j)
          block[row][j] = matrix[k][j];
        ++row;
      }
      minors[i] = (i & 1 ? -1 : 1) * determinant(block, 4);
    }
    if (std::all_of(minors.begin(), minors.end(),
                    [](auto m) { return m == 0; }))
      return;
    // Each cofactor in the first four inverse rows is linear in the fifth
    // column. Its five values on the coordinate vectors determine every signed
    // ray.
    std::array<Matrix, 5> basis{};
    for (int ell = 0; ell < 5; ++ell) {
      for (int j = 0; j < 5; ++j)
        matrix[j][4] = (ell == j);
      for (int i = 0; i < 4; ++i)
        for (int j = 0; j < 5; ++j)
          basis[ell][i][j] = ((i + j) & 1 ? -1 : 1) * minor4(matrix, j, i);
    }
    constexpr std::array<long long, 5> h{1, 257, 66049, 16974593, 4362470401LL};
    for (int support = 1; support < 32; ++support) {
      const int first = support & -support;
      const int variable = support ^ first;
      int negative = variable;
      for (;;) {
        for (int i = 0; i < 5; ++i)
          matrix[i][4] =
              (support & (1 << i)) ? ((negative & (1 << i)) ? 1 : -1) : 0;
        long long determinant_signed = 0;
        for (int j = 0; j < 5; ++j)
          determinant_signed += minors[j] * matrix[j][4];
        if (determinant_signed != 0) {
          Ray ray{};
          ray.support = support;
          ray.d = static_cast<int>(std::abs(determinant_signed));
          assert(ray.d < 128);
          for (int i = 0; i < 5; ++i)
            for (int j = 0; j < 5; ++j) {
              long long value = i == 4 ? minors[j] : 0;
              if (i < 4)
                for (int ell = 0; ell < 5; ++ell)
                  value += matrix[ell][4] * basis[ell][i][j];
              ray.inverse_numerator[i][j] =
                  (determinant_signed < 0 ? -value : value);
            }
          for (int i = 0; i < 5; ++i)
            for (int j = 0; j < 5; ++j) {
              long long value = 0;
              for (int k = 0; k < 5; ++k)
                value += matrix[i][k] * ray.inverse_numerator[k][j];
              assert(value == (i == j ? ray.d : 0));
            }
          std::set<Residue> seen;
          ray.kernel.push_back({});
          seen.insert(Residue{});
          for (std::size_t pos = 0; pos < ray.kernel.size(); ++pos) {
            const Residue current = ray.kernel[pos];
            for (int column = 0; column < 5; ++column) {
              Residue next{};
              for (int i = 0; i < 5; ++i)
                next[i] =
                    mod(current[i] + ray.inverse_numerator[i][column], ray.d);
              if (seen.insert(next).second)
                ray.kernel.push_back(next);
            }
          }
          assert(ray.kernel.size() == static_cast<std::size_t>(ray.d));
          for (int deck = 0; deck < 32; ++deck) {
            int deck_negative = deck & support;
            if (deck_negative != negative &&
                deck_negative != (negative ^ support))
              continue;
            ray.decks |= 1u << deck;
            for (int i = 0; i < 4; ++i) {
              long long derivative = 0;
              for (int j = 0; j < 5; ++j)
                derivative += ray.inverse_numerator[i][j] *
                              ((deck & (1 << j)) ? -h[j] : h[j]);
              assert(derivative != 0);
              if (derivative > 0)
                ray.positive_decks[i] |= 1u << deck;
            }
          }
          rays.push_back(std::move(ray));
        }
        if (negative == 0)
          break;
        negative = (negative - 1) & variable;
      }
    }
  }

  std::array<long long, 31> measure(const Vec &bhalf,
                                    const std::array<int, 4> &lengths,
                                    const Gate &gate) const {
    using namespace torus_detail;
    long long scale = 2;
    for (int length : lengths) {
      assert(length == 2 || length == 6);
      scale *= length;
    }
    std::array<long long, 31> result{};
    for (const Ray &ray : rays) {
      const int modulus = 3 * ray.d;
      Residue origin{};
      for (int i = 0; i < 5; ++i) {
        long long n = 0;
        for (int j = 0; j < 5; ++j)
          n -= ray.inverse_numerator[i][j] * bhalf[j];
        origin[i] = mod(n, modulus);
      }
      for (const Residue &k : ray.kernel) {
        Residue r{};
        for (int i = 0; i < 5; ++i)
          r[i] = (origin[i] + 3 * k[i]) % modulus;
        if (!gate.accept[ray.d][r[4]][2])
          continue;
        unsigned admitted = ray.decks;
        for (int i = 0; i < 4 && admitted; ++i) {
          if (lengths[i] == 6)
            continue;
          const bool plus = gate.accept[ray.d][r[i]][0];
          const bool minus = gate.accept[ray.d][r[i]][1];
          admitted &= (plus ? ray.positive_decks[i] : 0u) |
                      (minus ? ~ray.positive_decks[i] : 0u);
        }
        const int dist = std::min(r[4], modulus - r[4]);
        result[ray.support - 1] +=
            scale * (ray.d - dist) * __builtin_popcount(admitted);
      }
    }
    return result;
  }

private:
  std::vector<torus_detail::Ray> rays;
};
