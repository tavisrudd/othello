"""Upper bounds for the two moved graph equations, in the six coordinates of a line."""
from fractions import Fraction
from dataclasses import dataclass
from math import comb
import json

@dataclass(frozen=True)
class Size:
    leaves: int
    def __add__(self, other):
        return Size(self.leaves + other.leaves)
    __sub__ = __mul__ = __truediv__ = __add__
    def __pow__(self, n):
        assert n >= 1
        return Size(self.leaves*n)


one = Size(1)
# Each affine-linear edge form on either row has at most 7 terms.
# Its coefficients and the quotient chart constants have height < 1000.
linear = Size(14)
minor = linear*linear-linear*linear
v0,v1,y0,y1,h0,h1 = [minor/minor]*6
xc,xs,ys = [one]*3
slope = ys*(h1+y0+y1*v1)/(xs*v1)
intercept = ys*(h0+y1*v0)-slope*(xc+xs*v0)
x = slope**2-(one*xc+xs*(one*v0+v1**2))
y = slope*x+intercept

def phi(x,y):
    # Root minimal curve, x of the order-three kernel equals 99.
    t = x-one
    X = (x+one/t+one/t**2)/one
    Y = y*(one-one/t**2-one/t**3)/one
    return X,Y

X,Y = phi(x,y)
GX,GY = phi(one*X,one*Y)
H = ((Y+GY)/(X-GX))**2-X-GX
D = (H-one).leaves
assert D >= (X-one).leaves
# Ordinary affine Bezout counts points and KPS Corollary 2.11 bounds heights.
degree_product = 3**4*D**2
joint_height = 6*1001*max(10000,D)
line_height = (6*joint_height+24)*degree_product
image_height = X.leaves*(line_height+1001)
# At most two inverse signs, two marks, 120 permutations and sum of absolute
# coefficients 25 for two normalized graphs. Drop both averaging denominators.
sum_length = 2*2*120*25*degree_product
# The height of 2[O] differs from the x height by less than 44 and h_hat(P)>1.
bound_squared = sum_length**2 * (image_height+44)
limit = 10**((len(str(bound_squared))+1)//2)
assert bound_squared < limit**2

a,b = -1815,-29282
xp = Fraction(209,4)
for unused in range(3):
    xp = (xp**4-2*a*xp**2-8*b*xp+a*a)/(4*(xp**3+a*xp+b))
assert max(abs(xp.numerator),xp.denominator).bit_length() == 257
print(json.dumps(dict(edge_coordinate_leaves=[x.leaves,y.leaves],image_x_leaves=X.leaves,
                      graph_degree_bound=D,degree_product=degree_product,
                      joint_coefficient_height_upper=joint_height,
                      line_height_upper=line_height, image_height_upper=image_height,
                      sum_length_upper=sum_length,multiplier_abs_lt=limit,
                      generator_eight_x_bits=257),sort_keys=True,indent=2))
