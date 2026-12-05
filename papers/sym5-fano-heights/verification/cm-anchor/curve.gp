default(nbthreads,1);
\\ The exact z=27 fibre and the two quadratic orders in its CM field.
E=ellinit([0,0,0,-1815,-29282]);
print("model=",E[1..5]);
print("j=",E.j);
print("discriminant=",E.disc);
print("conductor=",ellglobalred(E)[1]);
print("root_number=",ellrootno(E));
print("rank_bounds=",ellrank(E)[1..2]);
print("CM_field_discriminant=",nfdisc(y^2+3));
print("order_discriminant=",4*(-3));
print("u_squared=",(5*27-729)/(27-5));
quit;
