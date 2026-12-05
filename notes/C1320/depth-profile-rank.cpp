// Exact binary word ranks of pair and four-leaf quartet products.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Words=std::array<std::uint64_t,16>;
using Sites=std::array<int,6>;
struct Factor { int support; const Words* words; };
static Words pairs[10][10][16], quartets[1024][16];
static std::array<std::vector<Factor>,10> first;
static Words basis[1024], universe;
static bool occupied[1024];
static int dimension;

static void insert(Words v) {
    for (int i=0;i<16;++i) {
        while (v[i]) {
            int pivot=64*i+__builtin_ctzll(v[i]);
            if (!occupied[pivot]) {
                basis[pivot]=v; occupied[pivot]=true; ++dimension; return;
            }
            for (int j=i;j<16;++j) v[j]^=basis[pivot][j];
        }
    }
}

static void products(int rest,const Words& partial) {
    if (dimension==42) return;
    if (!rest) { insert(partial); return; }
    for (const auto& f:first[__builtin_ctz(rest)]) {
        if ((rest & f.support)!=f.support) continue;
        Words v;
        for (int j=0;j<16;++j) v[j]=partial[j]&(*f.words)[j];
        products(rest^f.support,v);
        if (dimension==42) return;
    }
}

static void init_words() {
    universe.fill(~std::uint64_t(0));
    for (int i=0;i<10;++i) for (int j=i+1;j<10;++j) {
        for (int w=0;w<1024;++w) {
            int local=((w>>i)&1)+2*((w>>j)&1);
            for (int m=0;m<16;++m) if ((m>>local)&1)
                pairs[i][j][m][w/64]|=std::uint64_t(1)<<(w%64);
        }
    }
    for (int subset=1;subset<1024;++subset) if (__builtin_popcount(unsigned(subset))==4) {
        for (int w=0;w<1024;++w) {
            int trans=w&subset;
            if (__builtin_popcount(unsigned(trans))!=1) continue;
            int j=__builtin_popcount(unsigned(subset & (trans-1)));
            for (int m=1;m<16;++m) if ((m>>j)&1)
                quartets[subset][m][w/64]|=std::uint64_t(1)<<(w%64);
        }
    }
}

static int rank(const Sites& counts,const int pair_masks[6][6],
                const std::vector<std::array<int,4>>& quads,const std::vector<int>& sig) {
    std::array<int,10> label{};
    int n=0;
    for (int j=0;j<6;++j) for (int k=0;k<counts[j];++k) label.at(n++)=j;
    if (n!=10) throw std::runtime_error("expected ten slots");
    for (auto& fs:first) fs.clear();
    for (int i=0;i<10;++i) for (int j=i+1;j<10;++j)
        first[i].push_back({(1<<i)|(1<<j),&pairs[i][j][pair_masks[label[i]][label[j]]]});
    for (int b=1;b<1024;++b) if (__builtin_popcount(unsigned(b))==4) {
        int types[4],k=0;
        for (int i=0;i<10;++i) if (b&(1<<i)) types[k++]=label[i];
        for (std::size_t t=0;t<quads.size();++t) {
            int found=0,m=0;
            for (int j=0;j<4;++j) for (int q=0;q<4;++q)
                if (types[j]==quads[t][q]) {
                    found|=1<<q;
                    if ((sig[t]>>q)&1) m|=1<<j;
                }
            if (found==15) first[__builtin_ctz(b)].push_back({b,&quartets[b][m]});
        }
    }
    std::fill(occupied,occupied+1024,false);
    dimension=0; products(1023,universe);
    return dimension;
}

int main() {
    init_words();
    int topologies; std::cin>>topologies;
    for (int t=0;t<topologies;++t) {
        int ns,nc,nq; std::cin>>ns>>nc>>nq;
        int pair_masks[6][6]={};
        for (int i=0;i<6;++i) for (int j=i;j<6;++j) std::cin>>pair_masks[i][j];
        std::vector<std::array<int,4>> quads(nq);
        for (auto& q:quads) for (auto& j:q) std::cin>>j;
        std::vector<std::vector<int>> sigs(ns,std::vector<int>(nq));
        for (auto& s:sigs) for (auto& x:s) std::cin>>x;
        std::vector<Sites> counts(nc);
        for (auto& c:counts) for (auto& n:c) std::cin>>n;
        if (!std::cin) return 2;
        for (const auto& s:sigs) for (const auto& c:counts)
            std::cout.put(char(rank(c,pair_masks,quads,s)));
    }
}
