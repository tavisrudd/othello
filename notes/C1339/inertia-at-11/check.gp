A=matrix(5,5,i,j,if(i<=j,binomial(j,i-1)*3^(j-i+1),0));
print("raw_smith=",matsnf(A));
for(b=0,1,F=matrix(5,5,i,j,if(i<=j,binomial(j-1,i-1)*11^(6-j)*b^(j-i),0)); D=F-1331*matid(5); print("b=",b," fixed_smith=",matsnf(concat(A,D))));
U=matrix(6,6,i,j,if(i<=j,binomial(j-1,i-1)*3^(j-i),0));
Ui=mattranspose(U^-1)-matid(6); Ad=matrix(5,5,i,j,Ui[i+1,j]);
print("dual_raw_smith=",matsnf(Ad));
for(b=0,1,F=matrix(6,6,i,j,if(i<=j,binomial(j-1,i-1)*11^(6-j)*b^(j-i)/121,0)); D=121*(mattranspose(F^-1)-matid(6)); Dd=matrix(5,5,i,j,D[i+1,j+1]); print("dual_b=",b," fixed_smith=",matsnf(concat(Ad,Dd))));
