default(nbthreads,1);
\\ Symmetric-power root-number metadata and CM-factor quotients.
E=ellinit([0,0,0,-1815,-29282]);
L1=lfunsympow(E,1); L3=lfunsympow(E,3); L5=lfunsympow(E,5);
if(type(L1[6])!="t_INT" || type(L3[6])!="t_INT" || type(L5[6])!="t_INT",error("root metadata is not integral"));
if(abs(L1[6])!=1||abs(L3[6])!=1||abs(L5[6])!=1,error("root metadata is not a sign"));
print("symmetric_power_signs=",[L1[6],L3[6],L5[6]]);
print("factor_sign_psi_psi3_psi5=",[L1[6],L3[6]/L1[6],L5[6]/L3[6]]);
print("symmetric_power_conductors=",[L1[5],L3[5],L5[5]]);
print("sign_types=",[type(L1[6]),type(L3[6]),type(L5[6])]);
quit;
