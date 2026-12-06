\\ Resource calibration; no regulator or ratio. Run under an external time/RSS monitor.
if(getenv("PILOT_80")=="1",default(parisizemax,3300000000),default(parisizemax,1600000000));
default(nbthreads,1);
if(getenv("PILOT_80")=="1",default(realprecision,80),default(realprecision,45));
E=ellinit([1,1,0,416,-9617]);
L=lfunsympow(E,3);
print("version = ",version(),"; precision = ",default(realprecision));
print("cost = ",lfuncost(L,[2,0,0],2));
iferr(v=lfun(L,2,2),e,print("ERROR ",errname(e));quit(1));
print("Lsecond_at_2 = ",v);
print("stack = ",getstack());
quit;
