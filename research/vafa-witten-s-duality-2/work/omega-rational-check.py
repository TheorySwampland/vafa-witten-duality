"""Full rational comparison for the new cubic Omega contour proposal."""

import contextlib
import io
import runpy
from pathlib import Path
import sympy as sp

with contextlib.redirect_stdout(io.StringIO()):
    data = runpy.run_path(str(Path(__file__).with_name("omega-cubic-check.py")))
u, z = data["u"], data["z"]
exact = data["total"]

def profile(length, point):
    return sp.prod(point-k for k in range(1,length+1))

def gamma(length, width, t, d):
    return (t+d+length-width)*(t+d)/((t+d-width)*(t+d+length))

def residue_at(expr, point):
    numerator, denominator = sp.fraction(sp.cancel(expr))
    multiplicity = 0
    while sp.expand(denominator.subs(z,point)) == 0:
        denominator = sp.div(denominator,z-point,z)[0]
        multiplicity += 1
    if multiplicity == 0:
        return sp.Integer(0)
    smooth = numerator/denominator
    return sp.cancel(sp.diff(smooth,z,multiplicity-1).subs(z,point)/sp.factorial(multiplicity-1))

def integral(left,right):
    pl = profile(left,z)
    gm = profile(right,z-u)*profile(right,z+3*u)/(profile(right,z)*profile(right,z+2*u))
    answer = 0
    for k in range(1,left+1):
        outer_residue = profile(left,k-u)*profile(left,k+3*u)/(sp.diff(pl,z).subs(z,k)*profile(left,k+2*u))
        d = z-k
        g0 = gamma(left,right,0,d)
        interaction = (g0*g0-g0)/(gamma(left,right,u,d)*gamma(left,right,-u,d))
        outer_integrand = sp.cancel(outer_residue*gm*interaction)
        # All finite poles inside the outer contour: ordinary vacuum poles and
        # both unshifted contact poles. The poles translated by u are excluded.
        locations = sorted(set(range(1,right+1))|{k-left,k+right})
        answer += sum(residue_at(outer_integrand,point) for point in locations)
    prefactor = (1-left**2/u**2)*(1-right**2/u**2)/sp.Integer(left**2*right**2)
    return sp.factor(prefactor*answer)

i12 = integral(1,2)
i21 = integral(2,1)
nexact = sp.factor((i12+i21)/2)
difference = sp.factor(exact+nexact)
print("I12_full =",i12)
print("I21_full =",i21)
print("N_exact =",nexact)
print("TOTAL_Omega_plus_N_exact =",difference)
print("CT_difference =",data["ct"](difference))
print("difference_over_u_partial_fraction =",sp.apart(difference/u,u))
primitive = sp.integrate(sp.apart(difference/u,u),u,risch=True)
print("Euler_primitive =",primitive)
print("primitive_derivative_check =",sp.cancel(u*sp.diff(primitive,u)-difference))
