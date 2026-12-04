\\ Loaded after the depth-chart and selector definitions, without their runners.

fs_proper_peak(order) = {
  local(block_cache=Map());
  my(peak=0, witness=[]);
  forstep(k=2,8,2, forsubset([10,k],subset,
    my(T=vecextract(order,Vec(subset)), e=sel_precision(T)[2]);
    if(e>peak,peak=e;witness=T)
  ));
  [peak,witness]
};

fs_specs(h) = {
  my(pins=[1..6], offsets=[0,1]);
  my(parameters=if(h,[[-1,0,0,-1],[-1,0,0,0]],
                    [[-1,-1,-1,-1],[-1,-1,-1,0]]));
  concat([fc_quartic()],apply(s->[pins,s,mp_rows(test_slopes,pins,s,offsets)],parameters))
};

fs_word_checks(specs, weights, point) = {
  local(sample=point,slot_weights=weights);
  my(W=chart_weights([1..10]), out=List());
  for(j=1,#specs,
    my(C=chart_association(specs[j]), V=vector(1024,i,C[i]*3^(W[i]*point)));
    V/=content(V);
    my(pivot=1);
    while(V[pivot]%3==0,pivot++);
    my(floor_weight=if(j==1,[4,0,0],[3,1,0]));
    if(W[pivot]!=floor_weight,error("word must attain the structural depth floor"));
    for(i=1,#C,if(C[i],
      if(vecmin(W[i]-floor_weight)<0,error("word below its structural floor",j,i))
    ));
    listput(out,[pivot,W[pivot],valuation(C[pivot],3)])
  );
  Vec(out)
};

fs_run() = {
  local(test_slopes=[0,1,2,3,4,5,12,7,8,9]);
  my(weights=vector(10,i,if(i<=6,[1,1,(i-1)%3],[1,0,0])));
  for(h=0,1,
    my(order=if(h,[7,8,9,10,1,4,2,5,3,6],[7,8,9,10,1,2,3,4,5,6]));
    my(peak=fs_proper_peak(vecextract(test_slopes,order)));
    my(sample=[3,30,h]~, anchor=[3,5,h]~, specs=fs_specs(h));
    my(result=chart_minor(3,weights,sample,specs));
    if(!chart_face(result,sample,anchor,[1,1,0]) || result[2]!=[1,2,3],
      error("cubic strip certificate failed",h,result[1]));
    my(words=fs_word_checks(specs,weights,sample), full=1+vecmax(apply(w->w[3],words)));
    my(digits=max(1+peak[1],full));
    if(digits!=if(h,11,7) || words !=
      [[961,[4,0,0],4],[194,[3,1,0],2+h],[194,[3,1,0],2+h]],
      error("unexpected slope precision",h,digits,words));
    print(["strip",h,"proper inverse peak and support",peak,
      "full word guards",words,"digits",digits,"rank",result[1],
      "affine inequalities",matsize(result[5])[1],"net weight",result[4]]);
  )
};

iferr(fs_run(),err,print(err);quit(1));
quit;
