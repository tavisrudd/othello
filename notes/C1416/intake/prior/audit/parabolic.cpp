#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I=__int128_t;
string dec(I n){if(!n)return "0";bool neg=n<0;if(neg)n=-n;string s;while(n){s+=char('0'+n%10);n/=10;}if(neg)s+='-';reverse(s.begin(),s.end());return s;}
struct F {
 int d,q,low,high; vector<int> ex,lg,ng,loadd,hiadd;
 F(int d):d(d),q(1){
  for(int i=0;i<d;i++)q*=7;
  int a[]={0,0,0,1,1,3,0,6},c[]={0,0,1,1,1,1,2,1};
  low=1;for(int i=0;i<d/2;i++)low*=7;high=q/low;
  auto tab=[](int n){vector<int> v(n*n);for(int x=0;x<n;x++)for(int y=0;y<n;y++){int s=0,m=1,u=x,w=y;while(u||w){s+=((u%7+w%7)%7)*m;u/=7;w/=7;m*=7;}v[x*n+y]=s;}return v;};
  loadd=tab(low);hiadd=tab(high);ng.resize(q);
  for(int x=0;x<q;x++){int u=x,m=1,s=0;while(u){s+=((7-u%7)%7)*m;u/=7;m*=7;}ng[x]=s;}
  auto raw=[&](int x,int y){int z[14]={},xx[7]={},yy[7]={};for(int i=0;i<d;i++){xx[i]=x%7;yy[i]=y%7;x/=7;y/=7;}for(int i=0;i<d;i++)for(int j=0;j<d;j++)z[i+j]+=xx[i]*yy[j];for(int i=2*d-2;i>=d;i--){int k=z[i]%7;z[i-d]+= (7-c[d])*k;if(d>1)z[i-d+1]+=(7-a[d])*k;}int s=0;for(int i=d-1;i>=0;i--)s=s*7+z[i]%7;return s;};
  lg.assign(q,-1);ex.resize(2*(q-1));bool ok=false;
  for(int g=2;g<q&&!ok;g++){
   int v=1,i=0;do{ex[i++]=v;v=raw(v,g);}while(v!=1&&i<q-1);if(i==q-1&&v==1){ok=true;for(int j=0;j<i;j++){lg[ex[j]]=j;ex[j+i]=ex[j];}}}
  assert(ok);for(int x=1;x<q;x++)assert(lg[x]>=0);cerr<<"field d="<<d<<" q="<<q<<" ready\n";
 }
 int add(int x,int y)const{return loadd[(x%low)*low+y%low]+low*hiadd[(x/low)*high+y/low];}
 int sub(int x,int y)const{return add(x,ng[y]);}
 int mul(int x,int y)const{return x&&y?ex[lg[x]+lg[y]]:0;}
 int divi(int x,int y)const{assert(y);return x?ex[lg[x]+q-1-lg[y]]:0;}
 int sq(int x)const{return mul(x,x);}
 int powi(int x,int n)const{return n==0?1:x?ex[(int64_t(lg[x])*n)%(q-1)]:0;}
 int chi(int x)const{return x?(lg[x]&1?-1:1):0;}
 int sqrt(int x)const{assert(chi(x)>=0);return x?ex[lg[x]/2]:0;}
};
struct Pt{int x,y;bool operator==(const Pt&o)const{return x==o.x&&y==o.y;}};
const Pt O={-1,0};
struct EC{
 const F&f;int A,B;
 Pt plus(Pt p,Pt r)const{
  if(p.x<0)return r;if(r.x<0)return p;int m;
  if(p.x==r.x){if(p.y!=r.y||!p.y)return O;m=f.divi(f.add(f.mul(3,f.sq(p.x)),A),f.mul(2,p.y));}
  else m=f.divi(f.sub(r.y,p.y),f.sub(r.x,p.x));
  int x=f.sub(f.sub(f.sq(m),p.x),r.x);return {x,f.sub(f.mul(m,f.sub(p.x,x)),p.y)};
 }
 Pt neg(Pt p)const{return p.x<0?p:Pt{p.x,f.ng[p.y]};}
 Pt times(Pt p,int n)const{Pt r=O;for(;n;n>>=1,p=plus(p,p))if(n&1)r=plus(r,p);return r;}
 int rhs(int x)const{return f.add(f.mul(x,f.add(f.sq(x),A)),B);}
 int brute()const{int n=f.q+1;for(int x=0;x<f.q;x++)n+=f.chi(rhs(x));return n;}
 uint64_t key(Pt p)const{return p.x<0?0:1+uint64_t(p.x)*f.q+p.y;}
 vector<int> possible(Pt p,int L,int U)const{
  int m=int(sqrt(U-L+1))+1;vector<pair<uint64_t,int>> baby;baby.reserve(m);Pt r=O;
  for(int i=0;i<m;i++,r=plus(r,p))baby.emplace_back(key(r),i);
  sort(baby.begin(),baby.end());Pt jump=neg(r);r=neg(times(p,L));vector<int> ns;
  for(int j=0;L+j*m<=U;j++,r=plus(r,jump)){
   uint64_t k=key(r);auto it=lower_bound(baby.begin(),baby.end(),make_pair(k,-1));
   for(;it!=baby.end()&&it->first==k;it++){int n=L+j*m+it->second;if(n<=U)ns.push_back(n);}}
  sort(ns.begin(),ns.end());return ns;
 }
 int order(int &fallback)const{
  int h=int(sqrt(4.0*f.q));while((h+1LL)*(h+1)<=4LL*f.q)h++;while(1LL*h*h>4LL*f.q)h--;
  int L=f.q+1-h,U=f.q+1+h;vector<int> ns;int found=0;
  for(int x=0;x<f.q&&found<12;x++){int y2=rhs(x);if(f.chi(y2)<0)continue;Pt p={x,f.sqrt(y2)};found++;
   if(ns.empty())ns=possible(p,L,U);else{vector<int> nxt;for(int n:ns)if(times(p,n)==O)nxt.push_back(n);ns.swap(nxt);}
   assert(!ns.empty());if(ns.size()==1){if(f.q<=343)assert(ns[0]==brute());return ns[0];}}
  fallback++;return brute();
 }
};
int main(int argc,char**argv){int first=argc>1?stoi(argv[1]):1,last=argc>2?stoi(argv[2]):7;
 for(int d=first;d<=last;d++){
  F f(d);int q=f.q;vector<bool> seen(q);I sum=0;int fallback=0,orbits=0,good=0;
  for(int t=0;t<q;t++){
   if(seen[t])continue;int s=t,k=0;do{seen[s]=true;k++;s=f.powi(s,7);}while(s!=t);
   if(t==0||t==5||t==1)continue;
   int u=f.sub(t,5),v=f.add(t,3),w=f.add(t,27%7);
   int A=f.mul((7-27%7)%7,f.mul(f.sq(u),f.mul(v,w)));
   int B=f.mul(54%7,f.mul(f.mul(f.sq(u),u),f.mul(w,f.sub(f.add(f.sq(t),f.mul(18%7,t)),27%7))));
   assert(f.add(f.mul(4,f.mul(f.sq(A),A)),f.mul(27%7,f.sq(B)))!=0);
   int a=q+1-EC{f,A,B}.order(fallback);I hm=1,h=a;
   for(int n=2;n<=7;n++){I next=I(a)*h-I(q)*hm;hm=h;h=next;}
   sum+=k*h;orbits++;good+=k;
  }
  assert(good==q-3);
  sum+=(d%2?-1:1)+1;
  cout<<d<<","<<q<<","<<good<<","<<orbits<<","<<fallback<<","<<dec(-sum)<<endl;
 }
}
