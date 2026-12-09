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
  for(int i=0;i<d;i++)q*=11;
  int a[]={0,0,0,1,1,0,1},c[]={0,0,1,4,2,2,2};
  low=1;for(int i=0;i<d/2;i++)low*=11;high=q/low;
  auto tab=[](int n){vector<int> v(n*n);for(int x=0;x<n;x++)for(int y=0;y<n;y++){int s=0,m=1,u=x,w=y;while(u||w){s+=((u%11+w%11)%11)*m;u/=11;w/=11;m*=11;}v[x*n+y]=s;}return v;};
  loadd=tab(low);hiadd=tab(high);ng.resize(q);
  for(int x=0;x<q;x++){int u=x,m=1,s=0;while(u){s+=((11-u%11)%11)*m;u/=11;m*=11;}ng[x]=s;}
  auto raw=[&](int x,int y){int z[14]={},xx[7]={},yy[7]={};for(int i=0;i<d;i++){xx[i]=x%11;yy[i]=y%11;x/=11;y/=11;}for(int i=0;i<d;i++)for(int j=0;j<d;j++)z[i+j]+=xx[i]*yy[j];for(int i=2*d-2;i>=d;i--){int k=z[i]%11;z[i-d]+= (11-c[d])*k;if(d>1)z[i-d+1]+=(11-a[d])*k;}int s=0;for(int i=d-1;i>=0;i--)s=s*11+z[i]%11;return s;};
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
   assert(!ns.empty());if(ns.size()==1){if(f.q<=1331)assert(ns[0]==brute());return ns[0];}}
  fallback++;return brute();
 }
};
EC curve(const F&f,int t){
 int u=f.sub(t,5),v=f.add(t,3),w=f.add(t,5);
 int A=f.mul(6,f.mul(f.sq(u),f.mul(v,w)));
 int B=f.mul(10,f.mul(f.mul(f.sq(u),u),f.mul(w,f.sub(f.add(f.sq(t),f.mul(7,t)),5))));
 assert(f.add(f.mul(4,f.mul(f.sq(A),A)),f.mul(5,f.sq(B)))!=0);
 return {f,A,B};
}
I h7(int a,int q){I hm=1,h=a;for(int n=2;n<=7;n++){I next=I(a)*h-I(q)*hm;hm=h;h=next;}return h;}
Pt phi_frob(const EC&E,int t,Pt P,int q){
 const F&f=E.f; if(P.x<0)return O;int r=f.mul(3,f.mul(f.sub(t,5),f.add(t,5))); if(P.x==r)return O;
 int u=f.sub(P.x,r),v=f.divi(1,u),v2=f.sq(v),s=E.rhs(r),k=f.add(f.mul(3,f.sq(r)),E.A);
 int x=f.add(P.x,f.add(f.mul(2,f.mul(k,v)),f.mul(4,f.mul(s,v2))));
 int y=f.mul(P.y,f.sub(f.sub(1,f.mul(2,f.mul(k,v2))),f.mul(8,f.mul(s,f.mul(v2,v)))));
 int t2=f.sq(t); return {f.powi(f.divi(x,t2),q),f.powi(f.divi(y,f.mul(t2,t)),q)};
}
int twisted_trace(const EC&E,int t,int q,int&fallback){
 const F&f=E.f;assert(f.q==q*q); int a=f.q+1-E.order(fallback);int b2=3*(a+2*q);assert(b2>=0);int b=int(sqrt(b2));assert(b*b==b2);if(!b)return 0;
 bool pos=true,neg=true;
 for(int x=0;x<f.q && pos&&neg;x++){
  int rhs=E.rhs(x);if(f.chi(rhs)<0)continue; Pt P={x,f.sqrt(rhs)};
  Pt C=phi_frob(E,t,P,q);assert(C.x<0||f.sq(C.y)==E.rhs(C.x));assert(phi_frob(E,t,C,q)==E.times(P,3));
  Pt D=E.times(C,b), R=E.times(P,3*(q+1));pos&=D==R;neg&=E.neg(D)==R;
 }
 if(pos==neg){cerr<<"AMBIGUOUS q="<<q<<" t="<<t<<" b="<<b<<" a="<<a<<"\n";throw 1;}
 return pos?b:-b;
}
int main(int argc,char**argv){int mode=argc>1?stoi(argv[1]):0;
 if(mode!=2)for(int d=1;d<=5;d++){
  F f(d);int q=f.q;vector<bool> seen(q);I sum=0;int fallback=0,orbits=0,good=0;
  for(int t=0;t<q;t++){
   if(seen[t])continue;int s=t,k=0;do{seen[s]=true;k++;s=f.powi(s,11);}while(s!=t);
   if(t==0||t==5||t==6)continue;
   int a=q+1-curve(f,t).order(fallback);sum+=k*h7(a,q);orbits++;good+=k;
  }
  assert(good==q-3);cout<<"ordinary,"<<d<<","<<q<<","<<good<<","<<orbits<<","<<fallback<<","<<dec(-sum-2)<<endl;
 }
 if(mode!=1)for(int d=1;d<=3;d++){
  F f(2*d);int q=int(sqrt(f.q));assert(q*q==f.q);I sum=0;int fallback=0,good=0;assert(f.lg[3]%(q+1)==0);int j0=f.lg[3]/(q+1);
  for(int j=0;j<q+1;j++){
   int t=f.ex[j0+j*(q-1)];assert(f.mul(t,f.powi(t,q))==3);if(t==5||t==6)continue;
   int b=twisted_trace(curve(f,t),t,q,fallback);sum+=h7(b,3*q);good++;
  }
  assert(good==q-1);cout<<"twisted,"<<d<<","<<q<<","<<good<<","<<good<<","<<fallback<<","<<dec(-sum)<<endl;
 }
}
