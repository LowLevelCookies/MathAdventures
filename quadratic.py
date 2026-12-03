# BETA
import cmath
# Quadratic Formula // ax**2 + bx + c = 0  -> x = (-b +- sqrt(b**2 - 4ac))/2a  
# a b c -> (z1, z2)
def quadraticRoot(a, b, c):
  if a == 0:
    raise ValueError("Not a quadratic")
    return 0
  else:
    D = b**2 - 4*a*c
    if D < 0:
      print("Solution  with Imaginary Numbers")
    z1 = ((b + cmath.sqrt(D))/2*a)
    z2 = ((-b + cmath.sqrt(D))/2*a)
    return (z2, z1)

print(quadraticRoot(1, -1, 2))
