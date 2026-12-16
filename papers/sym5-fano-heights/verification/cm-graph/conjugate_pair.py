def coefficients(z):
    d = z-5
    root = (-27*d**2*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27))
    quotient = (-27*d**2*(z+27)*(z+243), 54*d**3*(z+27)*(z*z-486*z-19683))
    return root, quotient
