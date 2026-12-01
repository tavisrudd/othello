#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using Row = std::array<int, 6>;

struct ResiduePlace {
    int prime, radicand, slope, constant, alpha_real, alpha_imaginary;
    std::array<std::array<std::vector<int>, 6>, 3> contributions;

    bool passes(const Row& indices) const {
        std::array<int, 3> coordinates{};
        for (int i = 0; i < 3; ++i) {
            for (int j = 0; j < 6; ++j) {
                coordinates[i] += contributions[i][j][indices[j]];
            }
            coordinates[i] %= prime;
        }
        const std::int64_t u = coordinates[0], v = coordinates[1], w = coordinates[2];
        const auto norm = (u*u - radicand*v*v) % prime;
        const auto cube_real = (u*u*u + 3*radicand*u*v*v) % prime;
        const auto cube_imaginary = (3*u*u*v + radicand*v*v*v) % prime;
        return (alpha_real*cube_imaginary + alpha_imaginary*cube_real
                - slope*norm*w - constant*w*w*w) % prime == 0;
    }
};

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    const int bound = std::stoi(argv[1]);
    if (bound < 1) return 2;
    std::vector<ResiduePlace> places;
    int prime, root;
    while (std::cin >> prime >> root) {
        ResiduePlace place{};
        place.prime = prime;
        if (!(std::cin >> place.radicand >> place.slope >> place.constant
                       >> place.alpha_real >> place.alpha_imaginary)) return 2;
        for (int j = 0; j < 6; ++j) {
            for (auto& coordinate : place.contributions) {
                int basis_value;
                if (!(std::cin >> basis_value)) return 2;
                for (int t = -bound; t <= bound; ++t) {
                    coordinate[j].push_back((basis_value*t % prime + prime) % prime);
                }
            }
        }
        places.push_back(std::move(place));
    }
    if (places.empty()) return 2;

    std::vector<std::uint64_t> counts(places.size()+1);
    Row indices{};
    auto enumerate = [&](auto&& self, int j, int common_divisor) -> void {
        if (j < 6) {
            // Use the sign in which the first nonzero coordinate is positive.
            for (int t = common_divisor ? -bound : 0; t <= bound; ++t) {
                indices[j] = t + bound;
                self(self, j+1, std::gcd(common_divisor, t));
            }
            return;
        }
        if (common_divisor != 1) return;
        ++counts[0];
        for (std::size_t i = 0; i < places.size(); ++i) {
            if (!places[i].passes(indices)) return;
            ++counts[i+1];
        }
        for (int index : indices) std::cout << index-bound << ' ';
        std::cout << '\n';
    };
    enumerate(enumerate, 0, 0);
    for (auto count : counts) std::cerr << count << ' ';
    std::cerr << '\n';
}
