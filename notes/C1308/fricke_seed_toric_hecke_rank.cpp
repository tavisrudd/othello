// Compute an exact finite-field rank from a row-major byte matrix on stdin.
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <vector>

#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular.h>

int main(int argc, char** argv) {
    const bool kernel = argc == 5 && std::strcmp(argv[4], "--kernel") == 0;
    if (argc != 4 && !kernel) {
        std::fprintf(stderr, "usage: rank PRIME ROWS COLUMNS [--kernel]\n");
        return 2;
    }
    const auto prime = std::strtoul(argv[1], nullptr, 10);
    const auto rows = std::strtoul(argv[2], nullptr, 10);
    const auto cols = std::strtoul(argv[3], nullptr, 10);
    if (prime <= 3 || prime >= 256 || !rows || !cols) {
        std::fprintf(stderr, "unsupported field characteristic or dimensions\n");
        return 2;
    }

    std::vector<float> matrix(rows * cols);
    std::vector<std::uint8_t> source(cols);
    for (std::size_t row = 0; row < rows; ++row) {
        if (std::fread(source.data(), 1, cols, stdin) != cols) {
            std::fprintf(stderr, "incomplete input\n");
            return 2;
        }
        for (std::size_t col = 0; col < cols; ++col) {
            if (source[col] >= prime) {
                std::fprintf(stderr, "noncanonical residue\n");
                return 2;
            }
            matrix[row * cols + col] = source[col];
        }
    }
    if (std::fgetc(stdin) != EOF) {
        std::fprintf(stderr, "unexpected trailing input\n");
        return 2;
    }

    const Givaro::Modular<float> field(prime);
    if (!kernel) {
        const auto rank = FFPACK::Rank(field, rows, cols, matrix.data(), cols);
        std::printf("%zu\n", rank);
        return 0;
    }
    float* basis = nullptr;
    std::size_t stride = 0;
    std::size_t dimension = 0;
    FFPACK::NullSpaceBasis(field, FFLAS::FflasRight, rows, cols, matrix.data(), cols,
                          basis, stride, dimension);
    std::printf("%zu\n", cols - dimension);
    for (std::size_t i = 0; i < cols; ++i) {
        for (std::size_t j = 0; j < dimension; ++j) {
            const auto entry = static_cast<int>(basis[i * stride + j]);
            std::printf("%d ", entry);
        }
    }
    std::putchar('\n');
    if (basis) {
        FFLAS::fflas_delete(basis);
    }
}
