\\ C1320: independent test of the integral association conjecture on octets.
\\ Run from the Othello root with PARI/GP 2.17.x:
\\   gp -fq -s 1G notes/C1320/octet-association.gp </dev/null
\\ C1320_CROSSCHECK=1 additionally loads the C1311 slot routines (read only)
\\ and compares every Smith form and covolume with that second construction.
\\
\\ Conventions.  A slot is a 2x2 integer matrix whose columns x_i, p^d z_i are
\\ a basis of the elliptic lattice L_i in one common rational marking.  All
\\ tensors are stored as multilinear FORMS by their values on the 2^n basis
\\ words (bit i-1 of the word selects the column in slot i).  The C1311
\\ routines store the Poincare-dual coefficients (signed word complement);
\\ the two descriptions differ by one unimodular map of Z^(2^n), so every
\\ index and Smith form agrees.

a_require(ok,reason)=if(!ok,error(reason));
a_positions(mask,n)=select(i->bittest(mask,i-1),[1..n]);
a_subword(word,ids)=sum(i=1,#ids,bittest(word,ids[i]-1)*2^(i-1));

\\ H, method A: integral kernel of the sl2 action on forms.
\\ X.(S_i e_k) = sum_l A_i[l,k] S_i e_l with A_i = S_i^-1 X S_i.
a_sl2_equations(slots)={
  my(n=#slots,N=2^n,gens=[[0,1;0,0],[0,0;1,0]],m=matrix(2*N,N));
  for(g=1,2,for(i=1,n,
    my(a=slots[i]^(-1)*gens[g]*slots[i]);
    for(w=0,N-1,
      my(k=bittest(w,i-1));
      for(l=0,1,
        my(w2=w-k*2^(i-1)+l*2^(i-1));
        m[(g-1)*N+w+1,w2+1]+=a[l+1,k+1]))));
  return(m);
};
a_invariant_lattice(slots)=mathnf(matrixqz(matker(a_sl2_equations(slots)),-2));

\\ H, method B: saturation of the span of all perfect-matching bracket monomials.
a_matchings(ids)={
  if(#ids==0,return([[]]));
  my(out=List());
  for(j=2,#ids,
    my(rest=vector(#ids-2,k,ids[if(k<j-1,k+1,k+2)]));
    foreach(a_matchings(rest),m,listput(out,concat([[ids[1],ids[j]]],m))));
  return(Vec(out));
};
a_bracket_lattice(slots)={
  my(n=#slots,N=2^n,ms=a_matchings([1..n]),a=matrix(N,#ms));
  for(c=1,#ms,for(w=0,N-1,
    a[w+1,c]=prod(k=1,#ms[c],
      matdet(matconcat([slots[ms[c][k][1]][,1+bittest(w,ms[c][k][1]-1)],
                        slots[ms[c][k][2]][,1+bittest(w,ms[c][k][2]-1)]])))));
  return(mathnf(matrixqz(vecextract(a,matindexrank(a)[2]),-2)));
};

\\ Exact coordinates in a saturated basis b, verified by substitution.
a_coord_setup(b)={my(ix=matindexrank(b)[1]);[ix,matrix(#ix,matsize(b)[2],i,j,b[ix[i],j])^(-1)]};
a_coords(b,cs,x)={
  my(y=cs[2]*vector(#cs[1],i,x[cs[1][i]])~);
  a_require(b*y==x,"vector outside the rational Hodge span");
  a_require(denominator(y)==1,"nonintegral Hodge coordinates");
  return(y);
};

\\ P: products of the saturated invariant lattices on complementary proper
\\ even supports, in coordinates of the basis b of H.
a_proper_coords(slots,b,cs)={
  my(n=#slots,N=2^n,total=N-1,cols=List());
  for(mask=1,total-1,if(bittest(mask,0)&&hammingweight(mask)%2==0,
    my(ids=a_positions(mask,n),jds=a_positions(total-mask,n));
    my(left=a_invariant_lattice(vector(#ids,i,slots[ids[i]])));
    my(right=a_invariant_lattice(vector(#jds,i,slots[jds[i]])));
    for(i=1,matsize(left)[2],for(j=1,matsize(right)[2],
      my(x=vector(N,w,left[1+a_subword(w-1,ids),i]*right[1+a_subword(w-1,jds),j])~);
      listput(cols,a_coords(b,cs,x))))));
  return(matconcat(Vec(cols)));
};

\\ Column (i,k) of a plane is v_i (x) S_i e_k in Q^r (x) Q^2.
a_plane_columns(slots,rows)={
  my(n=#slots,r=matsize(rows)[2],c=matrix(2*r,2*n));
  for(i=1,n,for(j=1,r,for(k=1,2,for(h=1,2,
    c[2*j-2+h,2*i-2+k]=rows[i,j]*slots[i][h,k]))));
  return(c);
};
a_word_dets(cols)={
  my(n=matsize(cols)[1]);
  vector(2^n,w,matdet(matrix(n,n,i,j,cols[i,2*j-1+bittest(w-1,j-1)])))~;
};
\\ Covolume of the lattice of all 2n columns: gcd of all maximal minors.
a_covolume(cols)={
  my(d=denominator(cols),h=mathnf(d*cols));
  return(abs(matdet(h))/d^matsize(cols)[1]);
};
\\ [covolume, class of the connected image, primitive class]; 0 if degenerate.
a_plane_class(slots,rows)={
  my(c=a_plane_columns(slots,rows));
  if(matrank(c)<matsize(c)[1],return(0));
  my(d=a_word_dets(c));
  if(d==0,return(0));
  my(vol=a_covolume(c),cls=d/vol);
  a_require(denominator(cls)==1,"nonintegral fundamental class");
  return([vol,cls,cls/content(cls)]);
};

\\ Balancing lemma, executed: row scalings after which the class of the actual
\\ connected image is primitive and equal to the primitive class up to sign.
a_balance(slots,rows,pc)={
  my(n=#slots,lam=vector(n,i,1),ps=factor(content(pc[2]))[,1]~);
  foreach(ps,p,
    my(c=a_plane_columns(slots,rows),d=a_word_dets(c),best=-1,bv=+oo);
    for(w=1,#d,if(d[w]!=0&&valuation(d[w],p)<bv,bv=valuation(d[w],p);best=w-1));
    my(B=matrix(n,n,i,j,c[i,2*j-1+bittest(best,j-1)]));
    my(Q=matrix(n,n,i,j,c[i,2*j-bittest(best,j-1)]),M=B^(-1)*Q,pot=vector(n),changed=1,rounds=0);
    while(changed,
      changed=0;rounds++;a_require(rounds<=n+1,"negative cycle in balancing");
      for(i=1,n,for(j=1,n,if(M[i,j]!=0,
        my(t=pot[j]+valuation(M[i,j],p));
        if(t<pot[i],pot[i]=t;changed=1)))));
    for(i=1,n,lam[i]*=p^(pot[i]-vecmin(pot))));
  my(pc2=a_plane_class(slots,matdiagonal(lam)*rows));
  a_require(content(pc2[2])==1,"balancing left a nonprimitive class");
  a_require(pc2[2]==pc[3]||pc2[2]==-pc[3],"balancing changed the line");
  return([lam,pc2[1]]);
};

\\ Smith data of P in H: the maps H -> Z/d_k for the nontrivial factors.
a_quotient_data(pc)={
  my(s=matsnf(pc,1),U=s[1],D=s[3],r=matsize(pc)[1],sh=matsize(D)[2]-r,ds=List(),us=List());
  a_require(matrank(pc)==r,"P is not of full rank");
  forstep(i=r,1,-1,my(d=abs(D[i,i+sh]));if(d!=1,listput(ds,d);listput(us,U[i,])));
  return([Vec(ds),Vec(us)]);
};
a_smith(m)=vecsort(select(x->x!=1,matsnf(mathnf(m))));

a_setup(slots)={
  my(H=a_invariant_lattice(slots));
  a_require(H==a_bracket_lattice(slots),"the two constructions of H differ");
  my(cs=a_coord_setup(H),pc=a_proper_coords(slots,H,cs));
  return([slots,H,cs,mathnf(pc),a_quotient_data(pc)]);
};
a_image(S,y)=vector(#S[5][1],k,lift(Mod(S[5][2][k]*y,S[5][1][k])));

\\ Sampling distributions.  xs[i] is the primitive ray of slot i.
\\   U(R)     entries independent uniform integers in [-R,R]
\\   V(k,R)   cubic Veronese rows of the rays plus p^k U(R)
\\   T(R)     row i = a_i nu(x_i) + b_i D(x_i,u), with a_i, b_i and the common
\\            u in Z^3 uniform in [-R,R]; D(x,u) has u-proportional adjacent
\\            differences, so all words of degree at most one vanish
\\   TP(k,R)  T(R) plus p^k U(R)
a_rand(R)=matrix(8,4,i,j,random(2*R+1)-R);
a_nu(x)=vector(4,k,x[1]^(4-k)*x[2]^(k-1));
a_dd(x,u)={
  if(x[1]!=0,
    [0,u[1]*x[1]^2,u[2]*x[1]^2+x[2]*u[1]*x[1],u[3]*x[1]^2+x[2]*u[2]*x[1]+x[2]^2*u[1]],
    [-u[1]*x[2],-u[2]*x[2],-u[3]*x[2],0]);
};
a_ver(xs)=matrix(8,4,i,j,a_nu(xs[i])[j]);
a_tan(xs,R)={
  my(u=vector(3,k,random(2*R+1)-R),w=matrix(8,4));
  for(i=1,8,
    my(a=random(2*R+1)-R,b=random(2*R+1)-R,v=a*a_nu(xs[i])+b*a_dd(xs[i],u));
    for(j=1,4,w[i,j]=v[j]));
  return(w);
};
a_sample(blk,p,xs)={
  my(kind=blk[1],k=blk[2],R=blk[3]);
  if(kind=="U",return(a_rand(R)));
  if(kind=="V",return(a_ver(xs)+p^k*a_rand(R)));
  if(kind=="T",return(a_tan(xs,R)));
  if(kind=="TP",my(t=a_tan(xs,R));return(t+p^k*a_rand(R)));
  error("unknown distribution");
};

a_rowsjson(m)=vector(matsize(m)[1],i,m[i,]);
a_join(v)=Str("[",strjoin(v,","),"]");
a_factjson(x)={my(f=factor(x));vector(matsize(f)[1],i,[f[i,1],f[i,2]])};
a_witness(S,rows,pc,label,k)={
  my(y=a_coords(S[2],S[3],pc[3]),bal=a_balance(S[1],rows,pc));
  return(Str("{\"source\":\"",label,"\",\"sample\":",k,",\"rows\":",a_rowsjson(rows),
    ",\"covolume\":",a_factjson(pc[1]),",\"raw_content\":",content(pc[2]),
    ",\"balancing_row_scalings\":",bal[1],",\"balanced_covolume\":",a_factjson(bal[2]),
    ",\"image_in_H_mod_P\":",a_image(S,y),
    ",\"smith_P_plus_class\":",a_smith(matconcat([S[4],y])),"}"));
};

\\ One octet: blocks are [kind,k,R,count]; block b uses setrand(seed+b).
a_octet(label,p,slots,blocks,seed)={
  my(S=a_setup(slots),xs=vector(8,i,slots[i][,1]~),ds=S[5][1],g=#ds);
  for(k=1,g,a_require(ds[k]==p^valuation(ds[k],p),"quotient is not a p-group"));
  my(span=S[4],seen=Map(),wit=List(),wraw=List(),pair=List(),bj=List(),kd=Map());
  for(b=1,#blocks,
    setrand(seed+b);
    my(tal=Map(),zero=0,balanced=0);
    for(k=1,blocks[b][4],
      my(rows=a_sample(blocks[b],p,xs),pc=a_plane_class(slots,rows));
      if(pc===0,zero++;next);
      my(y=a_coords(S[2],S[3],pc[3]),im=a_image(S,y),key=im%p);
      a_balance(slots,rows,pc);balanced++;
      mapput(tal,im,if(mapisdefined(tal,im),mapget(tal,im),0)+1);
      if(key!=0,mapput(kd,[blocks[b][1],key],1));
      if(key!=0&&!mapisdefined(seen,key),
        mapput(seen,key,1);span=mathnf(matconcat([span,y]));
        listput(pair,key);
        listput(wraw,[rows,pc[1],a_smith(matconcat([S[4],y]))]);
        listput(wit,a_witness(S,rows,pc,Str(blocks[b][1],"(",blocks[b][2],",",blocks[b][3],")"),k))));
    my(ks=vecsort(Vec(tal)));
    listput(bj,Str("{\"distribution\":\"",blocks[b][1],"\",\"k\":",blocks[b][2],",\"R\":",blocks[b][3],
      ",\"seed\":",seed+b,",\"count\":",blocks[b][4],",\"degenerate\":",zero,",\"balanced\":",balanced,
      ",\"images\":",vector(#ks,i,[ks[i],mapget(tal,ks[i])]),
      ",\"smith_P_plus_witnesses_so_far\":",a_smith(span),"}")));
  my(pm=if(#pair,matconcat(apply(v->v~,Vec(pair)))~,matrix(0,g)));
  my(rk=if(#pair,matrank(pm*Mod(1,p)),0),und=if(rk<g&&#pair,lift(matker(pm*Mod(1,p)))~,if(#pair,[],"\"all\"")));
  return([S,Str("{\"label\":\"",label,"\",\"p\":",p,",\"slots\":",apply(a_rowsjson,slots),
    ",\"hodge_rank\":",matsize(S[2])[2],",\"quotient_H_mod_P\":",ds,
    ",\"blocks\":",a_join(Vec(bj)),",\"witnesses\":",a_join(Vec(wit)),
    ",\"pairing_mod_p\":",a_rowsjson(pm),",\"pairing_rank\":",rk,
    ",\"undetected_functionals\":",und,
    ",\"nonzero_reductions_by_distribution\":",a_join(apply(e->Str("[\"",e[1],"\",",e[2],"]"),vecsort(Vec(kd)))),
    ",\"final_smith\":",a_smith(span),",\"generated\":",if(a_smith(span)==[],"true","false"),"}"),Vec(wraw),a_smith(span)]);
};

\\ Positive control: the perturbed Veronese pencil on the index-16 octet.
a_control(S)={
  my(slots=S[1],base=matrix(8,4,i,j,(i-1)^(j-1)),out=List());
  my(vc=a_plane_class(slots,base));
  my(rows=base);rows[8,]=[1,7,49,471];
  my(pc=a_plane_class(slots,rows),ya=a_coords(S[2],S[3],pc[2]));
  my(ord=S[5][1][1]/gcd(S[5][1][1],a_image(S,ya)[1]));
  a_require(S[5][1]==[16]&&pc[1]==2^24&&content(pc[2])==3&&ord==16,"control failed");
  a_require(a_smith(matconcat([S[4],ya]))==[],"actual class does not generate");
  my(sweep=vector(10,s,
    my(r=base);r[8,4]=343+2^(s-1);
    my(q=a_plane_class(slots,r),im=a_image(S,a_coords(S[2],S[3],q[3]))[1]);
    my(o=16/gcd(16,im));
    a_require(o==2^min(4,max(0,s-1-3)),"pencil order formula");
    [s-1,o]));
  return(Str("{\"veronese_covolume\":",a_factjson(vc[1]),",\"veronese_raw_content\":",content(vc[2]),
    ",\"t\":128,\"last_row\":[1,7,49,471],\"covolume\":",a_factjson(pc[1]),
    ",\"actual_class_content\":",content(pc[2]),
    ",\"actual_class_image_in_Z16\":",a_image(S,ya)[1],",\"actual_class_order\":",ord,
    ",\"smith_P_plus_actual_class\":",a_smith(matconcat([S[4],ya])),
    ",\"primitive_order_by_v2_t\":",sweep,"}"));
};

\\ Optional second construction via the C1311 routines (form of P, covolumes,
\\ and Smith forms after adjoining each witness class).
a_crosscheck(o)={
  my(S=o[1],slots=S[1],proper=proper_blocks(slots),nt=(v->select(x->x!=1,v)),all=proper);
  a_require(vecsort(S[5][1])==nt(smith_nonzero(proper)),"C1311 proper quotient differs");
  foreach(o[3],w,
    my(ic=image_cycle(slots,w[1]));
    a_require(ic[1]==w[2],"C1311 covolume differs");
    a_require(nt(smith_nonzero(matconcat([proper,primitive(ic[2])])))==w[3],"C1311 witness Smith form differs");
    all=matconcat([all,primitive(ic[2])]));
  a_require(nt(smith_nonzero(all))==o[4],"C1311 final Smith form differs");
  return(1+#o[3]);
};

a_frames(p,rs,ds)=vector(8,i,[1,0;rs[i],p^ds[i]]);

\\ Scan mode (C1320_SCAN=1): random octets with distinct affine rays in
\\ [0,rmax) and depths uniform in [dmin,dmax]; one setrand(seed) per family.
\\ Classes with nonzero reduction in H/(P+pH) are adjoined as they occur.
a_try(S,p,span,blk,xs,n)={
  for(k=1,n,
    my(pc=a_plane_class(S[1],a_sample(blk,p,xs)));
    if(pc===0,next);
    my(y=a_coords(S[2],S[3],pc[3]));
    if(a_image(S,y)%p!=0,span=mathnf(matconcat([span,y]))));
  return(span);
};
a_scan(p,cnt,rmax,dmin,dmax,seed)={
  my(out=List());
  setrand(seed);
  for(c=1,cnt,
    my(rs=[]);
    while(#rs<8,my(t=random(rmax));if(!vecsearch(vecsort(rs),t),rs=concat(rs,[t])));
    my(ds=vector(8,i,dmin+random(dmax-dmin+1)),slots=a_frames(p,rs,ds),S=a_setup(slots));
    my(xs=vector(8,i,[1,rs[i]]),span=S[4],sv=[],used=0);
    if(#S[5][1],
      for(k=1,dmax+6,if(a_smith(span)!=[],span=a_try(S,p,span,["V",k,3],xs,60);used+=60));
      sv=a_smith(span);
      if(sv!=[],span=a_try(S,p,span,["T",0,5],xs,600);used+=600);
      for(k=dmax,dmax+6,if(a_smith(span)!=[],span=a_try(S,p,span,["TP",k,5],xs,100);used+=100)));
    listput(out,Str("{\"p\":",p,",\"rays\":",rs,",\"depths\":",ds,",\"quotient_H_mod_P\":",S[5][1],
      ",\"smith_after_V\":",sv,",\"smith_final\":",a_smith(span),",\"planes_sampled\":",used,"}")));
  return(a_join(Vec(out)));
};
a_main()={
  if(getenv("C1320_SCAN")=="1",
    print("{\"binary\":",a_scan(2,20,64,5,8,1320801),",\"ternary\":",a_scan(3,12,27,2,4,1320802),"}");
    return);
  my(vk=k->["V",k,3,200],os=List());
  my(u1=["U",0,3,400],u2=["U",0,50,400],t1=["T",0,5,600],t2=["T",0,50,600]);
  \\ 1. Positive control: H/P = Z/16.
  listput(os,a_octet("affine slopes 0..7, binary depth 6",2,a_frames(2,[0..7],vector(8,i,6)),
    [u1,u2,vk(3),vk(4),vk(5),vk(6),vk(7),vk(8)],1320100));
  my(ctl=a_control(os[1][1]));
  \\ 2. Two-generator octets of the C1311 stretched family, b = 2.
  my(st=[0,8,13,21,26,37,38,41],dl=[1,3,3,0,0,3,0,4]);
  listput(os,a_octet("stretched octet, b=2, N=6",2,a_frames(2,st,vector(8,i,6+dl[i])),
    [u1,u2,vk(5),vk(6),vk(7),vk(8),vk(9),vk(10),t1,t2,["TP",10,5,400],["TP",12,5,400]],1320200));
  listput(os,a_octet("stretched octet, b=2, N=8",2,a_frames(2,st,vector(8,i,8+dl[i])),
    [u1,vk(8),vk(10),vk(12),t1,["TP",14,5,400]],1320300));
  \\ 3. Further types at two and three.
  my(br=concat(vector(6,i,[1,0;[0,2,4,6,1,3][i],32]),[[0,-32;1,0],[2,-32;1,0]]));
  listput(os,a_octet("three binary branches, depth 5",2,br,[u1,vk(3),vk(4),vk(5),vk(6),vk(7),t1],1320400));
  listput(os,a_octet("affine slopes 0..7, binary depths 7,5,7,7,5,7,3,4",2,
    a_frames(2,[0..7],[7,5,7,7,5,7,3,4]),[u1,vk(3),vk(4),vk(5),vk(6),vk(7),vk(8),t1],1320500));
  listput(os,a_octet("affine slopes 0..7, ternary depth 3",3,a_frames(3,[0..7],vector(8,i,3)),
    [u1,vk(2),vk(3),vk(4),vk(5),t1],1320600));
  my(s3=vector(8,i,subst(Pol(binary(st[i])),'x,3)));
  listput(os,a_octet("stretched octet, b=3, N=6",3,a_frames(3,s3,vector(8,i,6+dl[i])),
    [u1,vk(5),vk(6),vk(7),vk(8),vk(9),vk(10),t1,t2,["TP",10,5,400],["TP",12,5,400]],1320700));
  if(getenv("C1320_CROSSCHECK")=="1",
    transfer_library_only=1;read("notes/C1311/quartet-transfer.gp");
    print("{\"crosscheck_comparisons\":",vector(#os,i,a_crosscheck(os[i])),"}"),
    print("{\"control\":",ctl,",\"octets\":",a_join(vector(#os,i,os[i][2])),"}"));
};
if(c1320_library_only!=1,iferr(a_main(),failure,print(failure);quit(1)));
