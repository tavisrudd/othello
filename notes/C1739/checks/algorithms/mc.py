# type-I error of the certified paired test (upper endpoint <= alpha), n=9, random magnitudes: exact enumeration
import itertools, random, numpy as np
random.seed(4); rej=0;tot=0;mx=0;viol=0
for _ in range(300):
    n=9; w=[random.randint(1,60) if random.random()<.5 else 100+random.randint(-9,9) for _ in range(n)]
    s=np.array([np.dot(w,e) for e in itertools.product((-1,1),repeat=n)]); 
    for a in (.01,.05,.1):
        p=np.array([(s>=x).mean() for x in s]); r=(p<=a).mean(); viol+=r>a+1e-12; mx=max(mx,r/a)
print('inclusive p-value level violations',viol,'max size/alpha',mx)
