"""Exact degree-three Omega-only trace in the Hall gauge."""

import sympy as sp

u, t, z = sp.symbols("u t z")
p1, p2, p3 = sp.symbols("p1 p2 p3")
ps = (p1, p2, p3)
monomials = (p1**3, p1*p2, p3)
schur = (
    (p1**3 + 3*p1*p2 + 2*p3)/6,
    (p1**3 - p3)/3,
    (p1**3 - 3*p1*p2 + 2*p3)/6,
)

def monomial_column(f):
    f = sp.Poly(sp.expand(f), *ps)
    return sp.Matrix([f.coeff_monomial(m) for m in monomials])

basis = sp.Matrix.hstack(*(monomial_column(f) for f in schur))
to_schur = basis.inv()
creation = (
    1 - t*p1*z + (t**2*p1**2/2 - t*p2/2)*z**2
    + (-t*p3/3 + t**2*p1*p2/2 - t**3*p1**3/6)*z**3
)

def vertex_output(f):
    shifted = f.subs({p:t+p for p in ps}, simultaneous=True)
    scaled = shifted.subs({p:p*z**k for k,p in enumerate(ps,1)}, simultaneous=True)
    return to_schur*monomial_column(sp.expand(creation*scaled).coeff(z,3))

vertex = sp.simplify(sp.Matrix.hstack(*(vertex_output(f) for f in schur)))
vacuum_column = sp.simplify(vertex_output(sp.Integer(1)))
number = to_schur*sp.diag(3,2,1)*basis
omega = sp.Matrix(3,3,lambda i,j: number[i,j]/2 if i>j else -number[i,j]/2 if i<j else 0)
c = sp.Matrix([1,-1,1])/3
vs = {j:vacuum_column.subs(t,j*u) for j in (-1,1,2,3)}
vms = {j:vertex.subs(t,j*u) for j in (-1,1,2,3)}
h = sp.Matrix([sp.factor(vms[-1][i,i]*vs[3][i]/(vs[2][i]*vs[1][i])) for i in range(3)])
comm_minus = vms[-1]*omega - omega*vms[-1]
ell = sp.Matrix([sp.cancel(comm_minus[i,i]/vms[-1][i,i]) for i in range(3)])
f = {j:sp.Matrix([sp.cancel(-(omega*vs[j])[i]/vs[j][i]) for i in range(3)]) for j in (1,2,3)}
diagonal = sp.cancel(sum(h[i]*ell[i]*c[i] for i in range(3)))
internal = sp.cancel(sum(h[i]*(f[3][i]-f[2][i]-f[1][i])*c[i] for i in range(3)))
outer = sp.cancel(-(h.T*omega*c)[0])
total = sp.factor(diagonal+internal+outer)

def ct(expr):
    numerator, denominator = sp.fraction(sp.cancel(expr))
    polynomial_part = sp.div(numerator,denominator,u)[0]
    return sp.expand(polynomial_part).coeff(u,0)

print("partition_order = (3), (21), (111)")
print("N_bos =", number)
print("Omega =", omega)
print("vacuum_column =", vacuum_column)
print("H_vacuum_row =", h)
for name, expr in (("diagonal",diagonal),("internal",internal),("outer",outer),("total",total)):
    print(name, "=",sp.factor(expr))
    print("CT_"+name,"=",ct(expr))

R = (z-1)*(z+3)/(z*(z+2))
def nested_residue(left,right):
    left_series = sp.series(R**left,z,0,left+2).removeO().expand()
    right_series = sp.series(R**right,z,0,left+2).removeO().expand()
    return sp.simplify(sum((n+1)*left_series.coeff(z,-n-1)*right_series.coeff(z,n+1) for n in range(left)))

candidate = -sum(nested_residue(left,3-left)/sp.Integer(left*(3-left)) for left in (1,2))/2
print("I12 =",nested_residue(1,2))
print("I21 =",nested_residue(2,1))
print("candidate =",candidate)
print("exact_minus_candidate =",ct(total)-candidate)
