from fractions import Fraction as F
import random
random.seed(1)
ok = True
for _ in range(20000):
    r = random.choice([2, 3, 5, 7, 11, 13])
    chi = random.randint(-5, 40); K2 = random.randint(-30, 60)
    e = 12*chi - K2                      # Noether
    c2 = random.randint(-40, 40); n = random.randint(-30, 30)
    vd = 2*r*n - (r-1)*c2 - (r*r-1)*chi
    a = F(-chi, 2*r) + F(r*K2, 24)
    lhs = a + F(vd, 2*r)
    rhs = n - F((r-1)*c2, 2*r) - F(r*e, 24)
    ok &= (lhs == rhs)
    # exponent lies in -r e/24 + (1/2r) Z
    ok &= ((lhs + F(r*e, 24))*2*r).denominator == 1
print("identity a + vd/2r = n - (r-1)c^2/2r - r e/24 and exponent-coset claim:", ok)
