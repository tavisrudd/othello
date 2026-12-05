// Socket-free exhaustive radius-two geometry scan; C++17, no dependencies.
// Build: c++ -O2 -std=c++17 notes/C1320/dyadic-profile-scan.cpp -o /tmp/dyadic-profile-scan
// Run: /tmp/dyadic-profile-scan [--any-hub] > rows.txt
// stdout: ten single-digit occurrence counts, profile bitmask A..E, diameter.
// stderr: bounded aggregate counts. Center 0; children 1,2,3;
// leaves 4,5 under 1; 6,7 under 2; 8,9 under 3.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <string>
#include <vector>

using Counts = std::array<int,10>;
using Lex = std::array<int,3>;
static int dista[10][10], first[10][10];
static std::vector<int> adj[10];
static Counts counts{}, red{};
static bool any_hub = false;
static std::uint64_t compositions = 0, eligible = 0, emitted = 0;
static std::array<std::uint64_t,5> profile_blocks{};
static int best_score;
static Lex best_lex;
static unsigned best_mask;

static void arm_counts(int hub, const Counts& blue,
                       std::array<int,10>& b, std::array<int,10>& r) {
    b.fill(0); r.fill(0);
    for (int j=0;j<10;++j) if (j!=hub) {
        b[first[hub][j]] += blue[j];
        r[first[hub][j]] += red[j];
    }
}

static unsigned profile(int hub, const Counts& blue) {
    if (counts[hub]<1 || counts[hub]>4) return 0;
    const int k=blue[hub];
    if (k<1) return 0;
    std::array<int,10> b{},r{};
    arm_counts(hub,blue,b,r);
    std::vector<int> occupied;
    for (int next:adj[hub]) {
        if (r[next]>b[next] || (b[next]<=1 && r[next]!=0)) return 0;
        if (b[next]) occupied.push_back(b[next]);
    }
    if (k+int(occupied.size())!=4) return 0;
    std::sort(occupied.begin(),occupied.end(),std::greater<int>());
    if (k==1 && occupied==std::vector<int>{3,1,1}) return 1u;
    if (k==1 && occupied==std::vector<int>{2,2,1}) return 2u;
    if (k==2 && occupied==std::vector<int>{3,1}) return 4u;
    if (k==2 && occupied==std::vector<int>{2,2}) return 8u;
    if (k==3 && occupied==std::vector<int>{3}) return 16u;
    return 0;
}

static void partition() {
    Counts blue{};
    for (int i=0;i<10;++i) blue[i]=counts[i]-red[i];
    int score=0;
    for (int i=0;i<10;++i) for (int j=i+1;j<10;++j)
        score += dista[i][j]*(red[i]*red[j]+blue[i]*blue[j]);
    if (score<best_score) return;
    Lex lex{};
    for (int hub=0;hub<10;++hub) if (blue[hub]) {
        std::array<int,10> b{},r{};
        arm_counts(hub,blue,b,r);
        int demand=blue[hub];
        for (int next:adj[hub]) demand += (b[next]!=0);
        assert(demand<=6);
        if (demand>=4) ++lex[6-demand];
    }
    if (score==best_score && lex>best_lex) return;
    unsigned mask=0;
    if (any_hub) {
        for (int hub=0;hub<10;++hub) mask |= profile(hub,blue);
    } else mask=profile(0,blue);
    if (score>best_score || lex<best_lex) {
        best_score=score; best_lex=lex; best_mask=mask;
    } else best_mask |= mask;
}

static void free_counts(int at,int remaining) {
    if (at==9) {
        if (remaining<=counts[at]) { red[at]=remaining; partition(); }
        return;
    }
    for (int n=0;n<=std::min(remaining,counts[at]);++n) {
        red[at]=n;
        free_counts(at+1,remaining-n);
    }
}

static void block() {
    ++compositions;
    for (int n:counts) if (n>4) return;
    if (!any_hub && (counts[0]<1 || counts[0]>4)) return;
    ++eligible;
    best_score=-1; best_lex={100,100,100}; best_mask=0;
    free_counts(0,4);
    if (!best_mask) return;
    int diameter=0;
    for (int i=0;i<10;++i) if (counts[i])
        for (int j=i+1;j<10;++j) if (counts[j])
            diameter=std::max(diameter,dista[i][j]);
    for (int n:counts) std::cout << char('0'+n);
    std::cout << ' ' << best_mask << ' ' << diameter << '\n';
    ++emitted;
    for (int bit=0;bit<5;++bit) if (best_mask&(1u<<bit)) ++profile_blocks[bit];
}

static void all_counts(int at,int remaining) {
    if (at==9) { counts[at]=remaining; block(); return; }
    for (int n=0;n<=remaining;++n) {
        counts[at]=n;
        all_counts(at+1,remaining-n);
    }
}

int main(int argc,char**argv) {
    if (argc==2 && std::string(argv[1])=="--any-hub") any_hub=true;
    else if (argc!=1) { std::cerr << "usage: dyadic-profile-scan [--any-hub]\n"; return 2; }
    const int parents[9]={0,0,0,1,1,2,2,3,3};
    for (int j=1;j<10;++j) {
        adj[j].push_back(parents[j-1]); adj[parents[j-1]].push_back(j);
    }
    for (int root=0;root<10;++root) {
        std::fill(dista[root],dista[root]+10,-1);
        std::vector<int> queue{root}; dista[root][root]=0;
        for (std::size_t q=0;q<queue.size();++q) {
            int i=queue[q];
            for (int j:adj[i]) if (dista[root][j]<0) {
                dista[root][j]=dista[root][i]+1;
                first[root][j]=(i==root?j:first[root][i]);
                queue.push_back(j);
            }
        }
    }
    all_counts(0,10);
    assert(compositions==92378);
    std::cerr << "compositions="<<compositions<<" eligible="<<eligible
              <<" emitted="<<emitted<<" profile_blocks=";
    for (int i=0;i<5;++i) std::cerr << (i?",":"") << profile_blocks[i];
    std::cerr << '\n';
}
