from fractions import Fraction as Q
from math import isqrt
import sys


def root(q):
    scale = 1 << 96
    a = isqrt((q.numerator << 192) // q.denominator)
    assert a*a <= q*scale**2 < (a+1)**2
    return Q(a, scale), Q(a+1, scale)


def atan_inv(m):
    a = sum(Q((-1)**j, (2*j+1)*m**(2*j+1)) for j in range(32))
    return a, a + Q(1,65*m**65)


def agm(a, b, n=3):
    for _ in range(n):
        a, b = ((a[0]+b[0])/2, (a[1]+b[1])/2), (root(a[0]*b[0])[0],root(a[1]*b[1])[1])
    return min(a[0], b[0]), max(a[1], b[1])


def sample(x, pi):
    out = [Q(0), Q(0)]
    for sign, divisor in ((1,20),(-1,80)):
        h = x/divisor
        q = Q(1,4)+sign*Q(25,2)*h+1000*h*h
        z = 5+sign*80*h
        s = [Q(5,2)*h*z*t for t in root(z)]
        a = root(q+s[0])[0], root(q+s[1])[1]
        b = root(2*s[0])[0], root(2*s[1])[1]
        mean = agm(a,b)
        for i in (0,1):
            out[i] += pi[i]*root(Q(2))[i]/(divisor*mean[1-i])
    return tuple(out)


def show(interval, digits=9):
    scale = 10**digits
    def dec(a):
        return f'{a//scale}.{a%scale:0{digits}d}'
    lo, hi = interval
    assert 0 <= lo <= hi
    return '['+dec(int(lo*scale))+', '+dec(-((-hi*scale)//1))+']'


def main():
    if not __debug__:
        raise RuntimeError("Run Python without -O so that all checks execute")
    a, b = atan_inv(5), atan_inv(239)
    pi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    ln2 = 2*sum(Q(1, (2*j+1)*3**(2*j+1)) for j in range(32))
    log128 = 7*ln2, 7*(ln2+Q(2,65*3**65)*Q(9,8))
    assert sum(Q(9,10)**j / f for j,f in enumerate([1,1,2,6,24])) > 1+root(Q(2))[1]
    assert 2*root(Q(2)/Q('.248'))[1]/16 < Q('.356')
    assert Q(1,4)-Q(25,2)/10240 >= Q('.248')
    assert Q(1,4)+Q(25,2)/2560+Q(1000,2560**2)<Q('.256')
    assert Q(5,2)*8/80 >= Q(1,4) and Q(5,2)*8/20 > Q('.256')
    print('Python',sys.version.split()[0], 'sqrt: 96 fractional bits, series: 32 terms, AGM: 3 steps')
    print('pi',show(pi,20),'log(128)',show(log128,20))
    nodes = [164,242,343,460,585,712,839,964]
    mids = [None,194,282,390,511,638,765,891]
    rows = {}
    print('point x enclosure printed_thousandths max_error_upper status')
    for key, data in [('E',nodes),('M',mids)]:
        for j,n in enumerate(data):
            if n is None:
                continue
            x = Q(1,2**j) if key=='E' else Q(3,2**(j+1))
            interval = sample(x,pi)
            rows[key,j] = interval
            error = max(abs(t-Q(n,1000)) for t in interval)
            print(key+str(j),x,show(interval),n,show((0,error)).split(', ')[1][:-1], 'PASS' if error < Q('.003') else 'FAIL')
    def sums(E,M):
        mid = sum(M[j]*Q(1,2**j) for j in range(1,8))
        trap = sum((E[j-1]+E[j])*Q(1,2**(j+1)) for j in range(1,8))
        return mid,trap
    estimated = sums([Q(n,1000) for n in nodes],[None]+[Q(n,1000) for n in mids[1:]])
    err = Q(3,1000)*Q(127,128)
    padded = estimated[0]-err,estimated[1]+err
    print('printed sums',*estimated,'error',err,'padded',*padded,show(padded,12))
    bounds = [sums([rows['E',j][i] for j in range(8)],[None]+[rows['M',j][i] for j in range(1,8)]) for i in (0,1)]
    mid,trap = zip(*bounds)
    print('mid',show(mid),'trap',show(trap))
    tail = rows['E',7][0]/128, Q('.356')*(Q('2.4')+log128[1]/2)/128
    print('tail',show(tail))
    T = mid[0]+tail[0],trap[1]+tail[1]
    k = tuple(v-1 for v in root(Q(2)))
    kp = root(1-k[1]**2)[0],root(1-k[0]**2)[1]
    mean = agm((Q(1),Q(1)),kp)
    K = pi[0]/(2*mean[1]),pi[1]/(2*mean[0])
    target = tuple(4*k[i]*K[i]**2/15 for i in range(2))
    ratio = (T[0]/target[1])**2,(T[1]/target[0])**2
    print('T',show(T),'K',show(K,13),'T_star',show(target,13),'R',show(ratio))
    assert all(max(abs(t-Q(n,1000)) for t in rows[key,j])<Q('.003') for key,data in [('E',nodes),('M',mids)] for j,n in enumerate(data) if n is not None)
    assert padded[0]>Q('.2840') and padded[1]<Q('.3000') and tail[1]<Q('.0135')
    assert padded[0]+Q('.961')/128>Q('.290') and padded[1]+Q('.0135')<Q('.314')
    assert Q('.290')<T[0]<=T[1]<Q('.314') and Q('.299')<target[0]<=target[1]<Q('.300')
    for pair in [((Q(290,300))**2,(Q(314,299))**2),ratio]:
        largest = max(n for n in range(1,100) if 1-Q(1,n)<pair[0] and pair[1]<1+Q(1,n))
        print('largest sufficient grid denominator',largest,'for',show(pair))
        assert largest >= 8
        assert 1-Q(1,largest+1) >= pair[0] or 1+Q(1,largest+1) <= pair[1]
    print('PASS: 15 entries, both sums, tail bounds, strict separations')


if __name__ == '__main__':
    main()
