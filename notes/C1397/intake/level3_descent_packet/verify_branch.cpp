#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using I = int64_t;
I isqrt(I n) {
    I r=std::sqrt(static_cast<long double>(n));
    while((r+1)*(r+1)<=n)++r;
    while(r*r>n)--r;
    return r;
}
int main(){
    const int H=5000000; const I C=12288000;
    std::vector<int> ds{1};
    for(int p:{2,3,5,11,23,31}) {auto old=ds;for(int d:old)ds.push_back(d*p);}
    std::vector<bool> prime(H+1,true), good(H+1,true);
    prime[0]=prime[1]=false;
    for(int p=2;p<=H;++p)if(prime[p]){
        if(I(p)*p<=H)for(I j=I(p)*p;j<=H;j+=p)prime[j]=false;
        if(p==3||p==5||(p%3==1&&(p%5==2||p%5==3)))for(int j=p;j<=H;j+=p)good[j]=false;
    }
    int n; std::cin>>n;
    struct Filter {int p;std::vector<bool> ok;std::vector<int> inv;};
    std::vector<Filter> filters;
    for(int i=0;i<n;++i){int p,k;std::cin>>p>>k;Filter f{p,std::vector<bool>(p+1,false),std::vector<int>(p,0)};while(k--){int r;std::cin>>r;f.ok[r]=true;}
        for(int x=1;x<p;++x)for(int y=1;y<p;++y)if(x*y%p==1){f.inv[x]=y;break;}
        filters.push_back(f);}
    std::sort(filters.begin(),filters.end(),[](const Filter&a,const Filter&b){return double(std::count(a.ok.begin(),a.ok.end(),true))/(a.p+1)<double(std::count(b.ok.begin(),b.ok.end(),true))/(b.p+1);});
    I primitive=0,residue=0;
    for(int b=1;b<=H;++b)if(good[b])for(int d:ds){
        I low=(C*b-H+d-1)/d, high=(C*b+H)/d;
        I L=isqrt(low);if(L*L<low)++L;
        I R=isqrt(high);
        for(I x=L;x<=R;++x){
            I a=I(d)*x*x-C*b;
            if(std::gcd(a,I(b))!=1)continue;
            ++primitive;bool ok=true;
            for(const auto& f:filters){int r=b%f.p?int((a%f.p+f.p)%f.p)*f.inv[b%f.p]%f.p:f.p;if(!f.ok[r]){ok=false;break;}}
            if(ok){++residue;std::cout<<a<<' '<<b<<' '<<d<<' '<<x<<'\n';}
        }
    }
    std::cerr<<"primitive with permitted denominator: "<<primitive<<"; residue survivors: "<<residue<<'\n';
}
