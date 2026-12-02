\\ Run from the Othello root. For six elliptic factors, test every unordered
\\ multiset of vertices in a fixed Bruhat--Tits tree ball, up to root symmetries.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");
tree_vertices(p,radius)={
  my(out=List([[0,1,0]]));
  for(d=1,radius,
    for(t=0,p^d-1,listput(out,[d,1,t]));
    for(t=0,p^(d-1)-1,listput(out,[d,p*t,1]));
  );
  return(Vec(out));
};
vertex_permutation(vertices,g,p)={
  my(lookup=Map(),perm=vector(#vertices));
  for(i=1,#vertices,mapput(lookup,vertices[i],i));
  for(i=1,#vertices,
    my(d=vertices[i][1]);
    if(d==0,perm[i]=1;next);
    my(z=g*[vertices[i][2],vertices[i][3]]~,q=p^d);
    my(key=if(z[1]%p,[d,1,lift(Mod(z[2],q)/z[1])],[d,lift(Mod(z[1],q)/z[2]),1]));
    perm[i]=mapget(lookup,key);
  );
  return(perm);
};
pack_tuple(v,base)=sum(i=1,#v,v[i]*base^(i-1));
visit_orbit(verts,gens,base)={
  my(queue=List([verts]),i=1,seen=Map());
  mapput(seen,pack_tuple(verts,base),1);
  while(i<=#queue,
    my(v=queue[i]);i++;
    for(g=1,#gens,
      my(w=vecsort(vector(#v,j,gens[g][v[j]])),key=pack_tuple(w,base));
      if(!mapisdefined(seen,key),mapput(seen,key,1);listput(queue,w));
    );
  );
  return(vector(#queue,j,pack_tuple(queue[j],base)));
};
slot(v,p)={
  my(q=p^v[1]);
  if(v[2]==1,return([1,0;v[3],q]),return([v[2],-q;1,0]));
};
\\ The six determinant words in a minimum transversal expose an integral
\\ basis after pairwise row scalings. Compute the scalings and check the index.
balance(slots,rows,p)={
  my(n=#slots,cols=matrix(n,2*n),best=+oo,pivot=0);
  for(i=1,n,for(j=1,n/2,for(k=1,2,for(h=1,2,
    cols[2*j-2+h,2*i-2+k]=rows[i,j]*slots[i][h,k];
  ))));
  for(m=0,2^n-1,
    my(b=vector(n,i,2*i-1+bittest(m,i-1)),det=matdet(vecextract(cols,[1..n],b)));
    if(det && valuation(det,p)<best,best=valuation(det,p);pivot=m);
  );
  if(best==+oo,return([]));
  my(b=vector(n,i,2*i-1+bittest(pivot,i-1)),mates=vector(n,i,4*i-1-b[i]));
  my(a=vecextract(cols,[1..n],b)^(-1)*vecextract(cols,[1..n],mates),w=vector(n));
  for(k=1,n,for(i=1,n,for(j=1,n,if(a[i,j],w[i]=min(w[i],w[j]+valuation(a[i,j],p))))));
  for(i=1,n,for(j=1,n,if(a[i,j],require(w[i]<=w[j]+valuation(a[i,j],p),"Negative exchange cycle"))));
  w=w-vecmin(w)*vector(n,i,1);
  return([matdiagonal(vector(n,i,p^w[i]))*rows,w,pivot]);
};
\\ Choose boundary lifts inside the specified slots; these changes do not
\\ alter the target lattice. An optional offset separates coincident lifts.
conic_rows(slots,offset)={
  my(r=matrix(#slots,3));
  for(i=1,#slots,
    my(v=slots[i][,1]+offset*i*slots[i][,2]);
    r[i,]=[v[1]^2,v[1]*v[2],v[2]^2];
  );
  return(r);
};
smallest_pendant(vertices,p)={
  my(n=#vertices,dist=matrix(n,n));
  for(i=1,n,for(j=1,n,
    my(x=vertices[i],y=vertices[j],cross=x[2]*y[3]-x[3]*y[2],h=min(x[1],y[1]));
    if(cross,h=min(h,valuation(cross,p)));
    dist[i,j]=x[1]+y[1]-2*h;
  ));
  my(best=+oo);
  for(i=1,n,for(j=1,n,if(j!=i,for(k=j+1,n,if(k!=i,
    best=min(best,(dist[i,j]+dist[i,k]-dist[j,k])/2);
  )))));
  return(best);
};
increment(counts,key,delta)={
  my(old=0);
  mapisdefined(counts,key,&old);
  return(old+delta);
};
\\ Ten complementary triple coordinates on the saturated five-dimensional block.
\\ Their normalized normals and the proper products determine a cyclic quotient.
hyperplane_indices(slots,proper)={
  my(n=#slots,lattice=satcols(proper),normals=List());
  for(mask=1,2^n-1,if(bittest(mask,0) && hammingweight(mask)==3,
    my(line=vector(2^n,t,prod(i=1,n,slots[i][1+bittest(mask,i-1),1+bittest(t-1,i-1)])));
    listput(normals,primitive(line*lattice));
  ));
  my(a=normals[1],g=0);
  for(t=2,#normals,
    my(b=normals[t]);
    for(i=1,5,for(j=i+1,5,g=gcd(g,a[i]*b[j]-a[j]*b[i])));
  );
  require(g>0,"Triple hyperplanes have independent rational normals");
  my(values=a*matinverseimage(lattice,proper));
  return([g,gcd(g,content(values))]);
};
check_ball(p,radius)={
  my(vertices=tree_vertices(p,radius),n=#vertices,gens=vector(4));
  my(g=[ [0,1;1,0],[1,0;1,1],[if(p==2,3,2),0;0,1],[if(p==2,5,1),0;0,1] ]);
  for(i=1,4,gens[i]=vertex_permutation(vertices,g[i],p));
  my(seen=Map(),orbits=0,total=0,hist=Map(),orphans=List(),mismatch=List(),weighted=0);
  my(nontrivial=0,balanced_needed=0,sample=[],hyper=Map());
  forvec(v=vector(6,i,[1,n]),
    if(mapisdefined(seen,pack_tuple(v,n+1)),next);
    my(keys=visit_orbit(v,gens,n+1),multiplicity=#keys);
    for(i=1,#keys,mapput(seen,keys[i],1));
    total+=multiplicity;orbits++;
    my(target=vector(6,i,vertices[v[i]]),slots=vector(6,i,slot(target[i],p)));
    my(m=smallest_pendant(target,p),order=1);
    if(#Set(v)>=4,
      my(proper=proper_blocks(slots),s=smith_nonzero(proper));
      require(#s==5,"Proper product rank");
      order=vecprod(s);
      require(s[4]==1,"Noncyclic indecomposable quotient in the tested ball");
      if(s[4]!=1 || order!=p^m,listput(mismatch,[v,s,m]));
      if(order>1,
        nontrivial++;weighted+=multiplicity;
        my(indices=hyperplane_indices(slots,proper),profile=[order,indices[1],indices[2]]);
        mapput(hyper,profile,increment(hyper,profile,multiplicity));
        my(pool=proper,plain=proper,closed=0);
        for(offset=0,3,
          my(rows=conic_rows(slots,offset),balanced=balance(slots,rows,p));
          if(#balanced==0,next);
          my(probe=image_cycle(slots,balanced[1]),col=probe[2]);
          require(content(col)%p!=0,"Balanced image is imprimitive");
          pool=mathnf(matconcat([pool,col]));
          plain=mathnf(matconcat([plain,image_cycle(slots,rows)[2]]));
          if(vecprod(smith_nonzero(pool))==1,
            if(vecprod(smith_nonzero(plain))>1,
              balanced_needed++;if(#sample==0,sample=[v,offset,balanced[2],balanced[3]]);
            );
            closed=1;break;
          );
        );
        if(!closed,listput(orphans,[v,order,smith_nonzero(pool)]));
      );
    );
    mapput(hist,order,increment(hist,order,multiplicity));
  ,1);
  require(total==binomial(n+5,6),"Multiset orbit coverage");
  my(histogram=vector(matsize(Mat(hist))[1],i,Vec(Mat(hist)[i,])));
  require(#orphans==0,"Some candidate pools did not saturate");
  my(profiles=vector(matsize(Mat(hyper))[1],i,Vec(Mat(hyper)[i,])));
  return([p,radius,n,total,orbits,nontrivial,weighted,histogram,balanced_needed,sample,Vec(mismatch),#orphans,profiles]);
};
\\ Certify the extremal triple functional and the conic pullback index.
check_three_pairs(p,contacts,depths,skew=0)={
  my(rays=[[1,0],[1,p^contacts[1]],[1,1],[1,1+p^contacts[2]],[0,1],[p^contacts[3],1]]);
  my(slots=vector(6,i,if(rays[i][1]==1,[1,0;rays[i][2],p^depths[i]],[rays[i][1],-p^depths[i];1,0])));
  my(h=+oo);
  for(i=1,6,for(j=i+1,6,
    my(x=rays[i],y=rays[j],c=x[1]*y[2]-x[2]*y[1]);
    if(c,h=min(h,depths[i]+depths[j]+valuation(c,p)));
  ));
  my(image=image_cycle(slots,veronese(slots,3)),indexval=valuation(image[1],p));
  require(indexval==vecmin(contacts)+h,"Conic index exponent in the three-pair family");
  my(lattice=satcols(matching_columns(slots)),mask=21);
  my(line=vector(64,t,prod(i=1,6,slots[i][1+bittest(mask,i-1),1+bittest(t-1,i-1)])));
  my(normal=primitive(line*lattice),value=abs(normal*matinverseimage(lattice,image[2])));
  if(skew,
    my(proper=proper_blocks(slots),weights=balance(slots,veronese(slots,3),p));
    my(weighted=image_cycle(slots,weights[1]),second=abs(normal*matinverseimage(lattice,weighted[2])));
    my(indices=hyperplane_indices(slots,proper));
    require(indices[2]%p!=0 || valuation(second,p)==0,"Unresolved skew three-pair control");
    return([depths[3],vecprod(smith_nonzero(proper)),indices[2],valuation(value,p),valuation(second,p)]);
  );
  require(value && valuation(value,p)==0,"Conic misses the primitive triple normal");
  return([p,contacts,depths,indexval,value]);
};
binary_sample_rows()={
  my(v=tree_vertices(2,3),ids=[2,2,12,14,19,20],s=vector(6,i,slot(v[ids[i]],2)));
  my(q=proper_blocks(s),b=balance(s,conic_rows(s,1),2),col=image_cycle(s,b[1])[2]);
  my(d=matconcat([q,col]));
  return(vector(matsize(d)[2],i,select(j->d[j+1,i]%2,[0..63])));
};
main_planes()={
  my(binary=check_ball(2,3),ternary=check_ball(3,2));
  my(pairs=[check_three_pairs(2,[1,1,1],[2,2,2,2,2,2]),check_three_pairs(2,[4,2,7],[8,8,8,8,8,8]),check_three_pairs(3,[2,5,4],[7,7,7,7,7,7]),check_three_pairs(5,[3,2,1],[4,7,5,8,7,9])]);
  my(skews=vector(7,i,check_three_pairs(2,[1,1,1],[2,2,i+2,i+2,i+2,i+2],1)));
  print("{\"fields\":[\"prime\",\"radius\",\"vertices\",\"six_multisets\",\"orbits\",\"nonzero_orbits\",\"nonzero_multisets\",\"quotient_histogram\",\"orbits_requiring_balance_at_stop\",\"balance_sample\",\"shortest_pendant_exceptions\",\"unsaturated_orbits\",\"lower_product_index_hyperplane_index_combined_index_and_count\"],\"balls\":[",binary,",",ternary,"],\"three_pair_cases_prime_contacts_depths_index_exponent_normal_value\":",pairs,",\"skew_depth_product_index_combined_index_raw_and_balanced_normal_valuations\":",skews,",\"binary_sample_rows\":",binary_sample_rows(),"}");
};
iferr(main_planes(),failure,print(failure);quit(1));
