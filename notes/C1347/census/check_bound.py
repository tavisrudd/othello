from fractions import Fraction


def log_bounds(n):
    t = Fraction(n - 1, n + 1)
    terms = 120
    low = 2 * sum((t ** (2*k + 1) / (2*k + 1) for k in range(terms)), Fraction())
    upper = low + 2*t**(2*terms+1) / ((2*terms+1)*(1-t*t))
    return low, upper

bounds = [log_bounds(p) for p in (2,7,11)]
low = sum((m*b[0] for m,b in zip((64,49,36),bounds)),Fraction())
high = sum((m*b[1] for m,b in zip((64,49,36),bounds)),Fraction())
assert 613103 < 12*low*low <= 12*high*high < 613104
print('613103 < 12 log(|D|)^2 < 613104')
