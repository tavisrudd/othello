from mpmath import *
mp.dps=40
d=gamma(mpf(1)/8)*gamma(mpf(3)/8)/(6*pi*gamma(mpf(5)/8)*gamma(mpf(7)/8))
EG=9*d/20+4/(3*pi**2*d)
print('d0',d,'E|G|',EG,'E|T|',EG/sqrt(5))
print('d2 via relation',(mpf(-896)/323*sqrt(5)*d+mpf(89600)/2907*EG/sqrt(5))/sqrt(5),' 71680/(8721 pi^2 d0)',mpf(71680)/(8721*pi**2*d))
