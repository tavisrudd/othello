#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

struct Place {
    int p, a;
    std::vector<uint8_t> allowed;
    std::array<std::vector<int>, 8> contributions;
    bool test(const std::array<int, 4>& row) const {
        auto sum = [&](int offset) {
            return contributions[offset][row[0]] + contributions[offset+1][row[1]]
                + contributions[offset+2][row[2]] + contributions[offset+3][row[3]];
        };
        return allowed[(sum(0)%p)*p+sum(4)%p];
    }
};

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    int bound = std::atoi(argv[1]);
    std::vector<Place> places;
    int p, x, d, a, b, real, imag;
    while (std::cin >> p >> x >> d >> a >> b >> real >> imag) {
        Place place{p, x};
        int u[4], v[4];
        for (int i=0; i<4; ++i) std::cin >> u[i] >> v[i];
        auto mod = [p](int64_t n) { return (n%p+p)%p; };
        std::vector<uint8_t> roots(p*p);
        for (int n=0; n<p; ++n)
            for (int w=0; w<p; ++w)
                roots[n*p+mod((int64_t)b*w*w*w+(int64_t)a*n*w)] = 1;
        place.allowed.resize(p*p);
        for (int m=0; m<p; ++m) {
            for (int n=0; n<p; ++n) {
                int norm=mod(m*m-d*n*n);
                int cre=mod((int64_t)m*m*m+3LL*d*m*n*n);
                int cim=mod(3LL*m*m*n+(int64_t)d*n*n*n);
                place.allowed[m*p+n]=roots[norm*p+mod(real*cim+imag*cre)];
            }
        }
        for (int i=0; i<4; ++i) {
            for (int c=-bound; c<=bound; ++c) {
                place.contributions[i].push_back(mod(c*u[i]));
                place.contributions[i+4].push_back(mod(c*v[i]));
            }
        }
        places.push_back(std::move(place));
    }
    std::vector<uint64_t> counts(places.size()+1);
    for (int i=0; i<=bound; ++i)
        for (int j=(i? -bound:0); j<=bound; ++j)
            for (int k=(i||j? -bound:0); k<=bound; ++k)
                for (int l=(i||j||k? -bound:1); l<=bound; ++l) {
                    std::array<int,4> row{i+bound,j+bound,k+bound,l+bound};
                    if (std::gcd(std::gcd(i,j),std::gcd(k,l)) != 1) continue;
                    ++counts[0];
                    size_t n=0;
                    for (; n<places.size() && places[n].test(row); ++n) ++counts[n+1];
                    if (n==places.size()) std::cout<<i<<' '<<j<<' '<<k<<' '<<l<<'\n';
                }
    for (auto n:counts) std::cerr<<n<<' ';
    std::cerr<<'\n';
}
