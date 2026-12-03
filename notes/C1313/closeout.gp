\\ C1313 closeout: divided squares of divisors against Hermitian matrices, relative trace and
\\ norm indices, and the local content of the permanent form for Eisenstein models.
\\ Run from the Othello root with C1313_LIBRARY=1.
read("notes/C1313/trace-ideal.gp");

\\ ---- relative indices in the real cubic order ----
realData(pol) = {
  my(K=nfinit(pol), root=polroots(pol)[1], bar=0);
  foreach(nfgaloisconj(K), s, if(abs(subst(lift(s),x,root)-conj(root))<1e-20, bar=s));
  my(C=matconcat(vector(6,j,nfalgtobasis(K,nfgaloisapply(K,bar,nfbasistoalg(K,matid(6)[,j]))))));
  my(plus=matkerint(C-matid(6)), W=vector(6,h,matconcat(vector(6,j,nfeltmul(K,matid(6)[,h],matid(6)[,j])))));
  my(inPlus(v)=matinverseimage(plus,v), index(L)=abs(matdet(mathnf(matconcat(L)))));
  my(traces=vector(6,j,inPlus(matid(6)[,j]+C[,j])), norms=List());
  for(i=1,6, for(j=i,6,
    my(v=if(i==j,matid(6)[,i],matid(6)[,i]+matid(6)[,j]));
    listput(norms,inPlus(nfalgtobasis(K,nfbasistoalg(K,nfeltmul(K,v,C*v)))))));
  [plus, W, index(traces), index(Vec(norms)), matconcat(traces), C]
};

\\ ---- divided squares on A x A modulo products of two divisors ----
\\ Returns the F_2-rank of the image of D -> D^2/2 in the cokernel, the index of the ideal
\\ a = {x real : x NS(A) maps to zero}, the index of a^2+2O_F, and whether the kernel is a NS(A^2)+2NS(A^2).
hermitianTest(pol) = {
  my(data=fieldData(pol), lattices=pairLattices(data[1]), rd=realData(pol), plus=rd[1], W=rd[2]);
  my(L=divisorList(lattices,2), rows=Map(), count=0, cols=List(), squares=List());
  for(h=1,#L, for(k=h,#L, listput(cols,wedge(L[h][1],L[k][1]))));
  for(h=1,#L,
    my(sq=wedge(L[h][1],L[h][1]));
    foreach(sq,term, require(term[2]%2==0, "divided square is integral"));
    listput(squares,apply(term->[term[1],term[2]/2],sq)));
  foreach(concat(Vec(cols),Vec(squares)),form, foreach(form,term, if(!mapisdefined(rows,term[1]), count++; mapput(rows,term[1],count))));
  my(column(form)=my(v=vector(count)~); foreach(form,term, v[mapget(rows,term[1])]=term[2]); v);
  my(M=matconcat(apply(column,Vec(cols))), S=matsnf(M,1), U=S[1], D=S[3]);
  my(bad=select(i->i<=matsize(D)[2] && D[i,i]!=0 && abs(D[i,i])!=1, [1..count]));
  my(bad2=List()); for(i=1,matsize(D)[1], for(j=1,matsize(D)[2], if(abs(D[i,j])>1, listput(bad2,[i,D[i,j]]))));
  require(apply(v->abs(v[2]),Vec(bad2))==[2,2,2,2] || vecsort(apply(v->abs(v[2]),Vec(bad2)))==[2,2,2,2], "cokernel is (Z/2)^4");
  my(G=matrix(#bad2,#L,i,h,(U*column(squares[h]))[bad2[i][1]]%2));
  \\ additivity is automatic; the kernel modulo two:
  my(kernel=mathnf(matconcat([lift(matker(Mod(G,2))),2*matid(#L)])));
  \\ real multiplications on the self and cross lattices, in the bases of pairLattices
  my(A=vector(3,i,sum(h=1,6,plus[h,i]*W[h])));
  my(act(B,i)=matinverseimage(B,matrix(36,36,r,c,if((r-1)%6==(c-1)%6,A[i][1+(r-1)\6,1+(c-1)\6]))*B));
  my(R=vector(3,i,act(lattices[1],i)), Q=vector(3,i,act(lattices[2],i)));
  my(big(i)=matconcat(matdiagonal([R[i],Q[i],R[i]])));
  \\ the ideal a, in coordinates on the basis plus: x with x*NS(A) inside the kernel
  my(G1=G[,1..3], cond=matconcat(vector(3,i,concat(vector(3,j,(G1*R[i][,j])~))~)));
  my(ideal=mathnf(matconcat([lift(matker(Mod(cond,2))),2*matid(3)])));
  my(mult=vector(3,i,matinverseimage(plus,A[i]*plus)), el(v)=sum(i=1,3,v[i]*mult[i]));
  my(square=mathnf(matconcat([matconcat(vector(3,i,el(ideal[,i])*ideal)),2*matid(3)])));
  my(predicted=mathnf(matconcat([matconcat(vector(3,i,sum(k=1,3,ideal[k,i]*big(k)))),2*matid(#L)])));
  \\ length of O_F/Tr(O_K) at the ideal: index of Tr(O_K)+a^4 (a power of two, capped at sixteen)
  my(power=ideal); for(k=2,4, power=mathnf(matconcat(vector(3,i,el(ideal[,i])*power))));
  my(traceLength=valuation(abs(matdet(mathnf(matconcat([rd[5],power])))),2));
  [matrank(Mod(G,2)), abs(matdet(ideal)), abs(matdet(square)), kernel==predicted, traceLength,
   #profileSmith(lattices,[4,2])[4], #profileSmith(lattices,[2,2,2])[4]]
};

\\ ---- local content of the permanent form on Z[pi] for an Eisenstein polynomial at p ----
localContent(pol,p) = {
  localprec(100);
  my(e=poldegree(pol), r=polroots(pol), content=0);
  my(P=matrix(e,e,i,k,r[i]^(k-1)));
  forvec(v=vector(e,i,[1,e]),
    my(value=0);
    forperm(e,s,value+=prod(i=1,e,P[s[i],v[i]]));
    require(abs(value-round(real(value)))<1e-30, "permanent is not close to an integer");
    content=gcd(content,round(real(value))), 1);
  my(traceIdeal=0); for(k=0,e-1, traceIdeal=gcd(traceIdeal,round(real(sum(i=1,e,r[i]^k)))));
  [valuation(content,p), valuation(e!,p), valuation(traceIdeal,p)]
};
models = {[
  [x^2+2*x+2,2],[x^3+3*x+3,3],[x^3+3*x^2+3,3],
  [x^4-4*x^2+2,2],[x^4+2*x+2,2],[x^4+2*x^3+2,2],[x^4+2*x^2+2,2],[x^4+2*x^3+2*x^2+2,2],[x^4+3,3],
  [x^5+5,5],[x^5+5*x^4+5,5],[x^5+2,2],[x^5+3,3],
  [x^6+2,2],[x^6+2*x^5+2,2],[x^6+2*x^3+2,2],[x^6+2*x^4+2*x+2,2],
  [x^6+3,3],[x^6+3*x^5+3,3],[x^6+3*x^3+3,3],[x^6+5,5]
]};
\\ ---- real multiplication only: derivations of sl_2 over the real cubic field ----
rmLattices(pol) = {
  my(data=fieldData(pol), rd=realData(pol), der=concat(data[1],vector(6,h,rd[2][h]*rd[6])));
  my(swap=matrix(36,36,r,c,(r-1)\6==(c-1)%6 && (r-1)%6==(c-1)\6));
  my(D=matconcat(vector(#der,h,matrix(36,36,r,c,
    if((r-1)%6==(c-1)%6,der[h][1+(r-1)\6,1+(c-1)\6])+if((r-1)\6==(c-1)\6,der[h][1+(r-1)%6,1+(c-1)%6])))~));
  my(cross=matkerint(D), self=matkerint(matconcat([D;swap+matid(36)])));
  require(matsize(cross)==[36,3] && matsize(self)==[36,3], "ranks of the real-multiplication pair lattices");
  [self, cross]
};
cmHodgeRank=hodgeRank;
rmHodgeRank(profile) = {
  my(slot=prod(i=1,3,(1+'y*'t^(16^(i-1)))*('t^(16^(i-1))+'y)), total=prod(i=1,3,1-'t^(2*16^(i-1))));
  foreach(profile,d, total*=polcoef(slot,d,'y));
  polcoef(total,273*#profile,'t)
};
rmProfiles=[[4],[3,1],[2,2],[2,1,1],[1,1,1,1],[6],[5,1],[4,2],[3,3]];
extra = {[
  ["disc148-sqrt-2", polcompositum(x^3-x^2-3*x+1,x^2+2)[1]],
  ["disc568-sqrt-2", polcompositum(x^3-x^2-6*x-2,x^2+2)[1]],
  ["disc756-i", polcompositum(x^3-6*x+2,x^2+1)[1]],
  ["disc1300-i", polcompositum(x^3-10*x-10,x^2+1)[1]]
]};
{
print1("{\"schema\":1,\"hermitian\":[");
my(done=0);
foreach(concat(fields,extra),f, if(vecmax(apply(P->P.e,idealprimedec(fieldData(f[2])[2],2)))>1,
  my(t=hermitianTest(f[2]));
  print1(if(done,",",""),"{\"label\":\"",f[1],"\",\"divided_square_image_rank\":",t[1],",\"ideal_index\":",t[2],
    ",\"ideal_square_plus_two_index\":",t[3],",\"kernel_is_ideal_times_divisors\":",if(t[4],"true","false"),
    ",\"trace_length_at_ideal\":",t[5],",\"two_rank_42\":",t[6],",\"two_rank_222\":",t[7],"}");
  done=1));
print1("],\n\"relative_indices\":[");
for(i=1,#fields, my(d=realData(fields[i][2]));
  print1(if(i>1,",",""),"{\"label\":\"",fields[i][1],"\",\"trace_index\":",d[3],",\"norm_span_index\":",d[4],"}"));
print1("],\n\"real_multiplication\":[");
hodgeRank=rmHodgeRank;
my(rmLabels=["zeta7","zeta9","disc148-sqrt-3","disc568-sqrt-7","disc756-sqrt-7","disc321-i"], rmDone=0);
foreach(fields,f, if(#select(l->l==f[1],rmLabels),
  my(lat=rmLattices(f[2]));
  print1(if(rmDone,",",""),"{\"label\":\"",f[1],"\",\"profiles\":[");
  for(i=1,#rmProfiles, my(result=profileSmith(lat,rmProfiles[i]));
    print1(if(i>1,",",""),"{\"profile\":",rmProfiles[i],",\"rank\":",result[3],",\"nonunit_smith\":",result[4],"}"));
  print1("]}");
  rmDone=1));
hodgeRank=cmHodgeRank;
print1("],\n\"local_content\":[");
for(i=1,#models, my(t=localContent(models[i][1],models[i][2]));
  print1(if(i>1,",",""),"{\"eisenstein\":\"",models[i][1],"\",\"p\":",models[i][2],",\"content_valuation\":",t[1],
    ",\"factorial_valuation\":",t[2],",\"trace_ideal_valuation\":",t[3],"}"));
print("]}");
}
