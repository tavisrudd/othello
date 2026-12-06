default(realprecision,100);
default(nbthreads,1);
models=[[1,1,0,416,-9617],[0,1,0,-3232,57620]];
for(i=1,#models,L=lfunsympow(ellinit(models[i]),3);print("N=",L[5]," cost=",lfuncost(L,[2,0,0],2)));
quit;
