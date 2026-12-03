\\ Run from the Othello root with PARI/GP 2.17.3.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

qb_vertices(R,arm)={
  my(v=List([[0,0,0]]));
  for(d=1,R,
    forstep(i=0,2^d-1,if(arm,2,1),listput(v,[d,0,i]));
    if(!arm,forstep(i=0,2^d-1,2,listput(v,[d,1,i]))));
  Vec(v)
};
qb_frame(v)=if(v[2],[v[3],2^v[1];1,0],[1,0;v[3],2^v[1]]);
qb_move(v,g)={
  if(!v[1],return(v));
  my(u=g*qb_frame(v)[,1],b=2^v[1]);
  if(u[1]%2,[v[1],0,lift(Mod(u[2],b)/u[1])],
            [v[1],1,lift(Mod(u[1],b)/u[2])])
};
qb_standard()={
  my(ms=a_matchings([1..8]),raw=matrix(256,#ms,i,j,
    prod(k=1,4,my(edge=ms[j][k]);bittest(i-1,edge[2]-1)-bittest(i-1,edge[1]-1))));
  my(cols=matindexrank(raw)[2]);
  a_require(#cols==14,"rational invariant rank");
  Vec(vecextract(raw,[1..256],Vec(cols))~)
};
qb_diagonal(B)={matrix(192,matsize(B)[2],i,j,
  my(w=(i-1)\3,k=(i-1)%3);
  if(k==1,B[4*w+2,j]+B[4*w+3,j],B[4*w+1+3*(k==2),j]))};
qb_rank(t,control)={
  my(rows=qb_start);
  for(k=1,6,
    my(m=qb_frames[t[k]],step=2^(k+1));
    forstep(j=1,256,2*step,for(i=j,j+step-1,
      my(v=rows[i],w=rows[i+step]);
      rows[i]=m[1,1]*v+m[2,1]*w;rows[i+step]=m[1,2]*v+m[2,2]*w)));
  my(raw=Mat(rows)~,H=mathnf(raw~)~,A=qb_diagonal(raw)*H^(-1));
  a_require(denominator(A)==1,"saturated source");
  if(control,
    my(slots=concat([matid(2),matid(2)],apply(j->qb_frames[j],t)),
       independent=qb_diagonal(a_invariant_lattice(slots)));
    a_require(matrank(Mod(independent,2))==9,"Lie algebra control"));
  if(qb_jobs && control,
    my(words=vector(14,k,select(i->A[i+1,k]%2,[0..191])));
    print("{\"label\":\"quadratic-diagonal\",\"coordinate_count\":192,\"generators\":",words,"}"));
  matrank(Mod(A,2))
};
\\ Stars and bars gives a dense index for a nondecreasing sextuple.
qb_pack(t)=1+sum(i=1,6,qb_choose[t[i],i]);
qb_orbit(t)={
  my(q=List([t]),i=1);qb_seen[qb_pack(t)]=1;
  while(i<=#q,
    my(a=q[i]);i++;
    foreach(qb_perms,s,
      my(b=vecsort(apply(j->s[j],a)),z=qb_pack(b));
      if(!qb_seen[z],qb_seen[z]=1;listput(q,b))));
  #q
};
qb_check(R,arm)={
  my(v=qb_vertices(R,arm),lookup=Map(),g=[[0,1;1,0],[1,0;1,1],[-1,0;0,1],[5,0;0,1]]);
  if(arm,g[1]=[1,1;0,1];g[2]=[1,0;2,1]);
  for(j=1,#v,mapput(lookup,v[j],j));
  qb_perms=apply(m->vector(#v,j,mapget(lookup,qb_move(v[j],m))),g);
  foreach(qb_perms,s,a_require(vecsort(s)==[1..#v],"ball permutation"));
  qb_frames=apply(qb_frame,v);
  qb_choose=matrix(#v,6,j,k,binomial(j+k-2,k));
  qb_seen=vectorsmall(binomial(#v+5,6));
  my(n=0,mass=0,ctrl=0);
  forvec(t=vector(6,j,[1,#v]),
    if(!qb_seen[qb_pack(t)],
      my(check=n%701==0);ctrl+=check;
      a_require(qb_rank(t,check)==9,Str("diagonal rank at ",t));
      n++;mass+=qb_orbit(t)),1);
  a_require(mass==binomial(#v+5,6),"orbit coverage");
  [R,arm,#v,n,mass,ctrl]
};
qb_main()={
  qb_jobs=getenv("QUADRATIC_RANK_JOBS")=="1";qb_start=qb_standard();
  my(a=qb_check(3,0),b=qb_check(5,1));
  if(!qb_jobs,print("{\"ball_and_arm\":[",a,",",b,"],\"diagonal_rank\":9}"))
};
iferr(qb_main(),err,print(err);quit(1));quit;
