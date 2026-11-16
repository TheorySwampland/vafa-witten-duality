# Cubic theta target

Date: 2026-11-15. Status: exact simplification of the proposed rank-three quadratic identity and its modular Jacobian, awaiting independent review. The equality with the geometrically defined $R_3$ is not proved here.

## Result

Set $Q=q^3$ and use the multiplicative theta product

\[
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\qquad P(Q)=\prod_{n\ge1}(1-Q^n).
\]

The two nontrivial order-three points obey

\[
t(q):=\vartheta_Q(q)=\vartheta_Q(q^2)=\frac{P(q)}{P(Q)}.
\tag{1}
\]

Define the ordinary series

\[
X(q)=\frac{27q}{t(q)^{12}},\qquad
K(q)=(1+X(q))^{1/3},\qquad K(0)=1.
\tag{2}
\]

Then the quadratic identity in [the old rank-three target](../../vafa-witten-s-duality/work/rank-three-route.md) is equivalent to the following single explicit evaluation of the convergent connected response:

\[
\boxed{
R_3(q)=\frac16\log(1+X(q))
-\log\left(\frac{1+\sqrt{1+X(q)}}2\right).
}
\tag{3}
\]

All logarithms and roots denote their branches at $q=0$. Equation (3) remains the target, not a theorem about the geometric series. Its right side has no unevaluated $A_2$ theta series or square-root discriminant involving separate $S,W$ functions.

There is an exact modular Jacobian

\[
\boxed{q\frac{d}{dq}\log X(q)=a(q)^2,}
\tag{4}
\]

where $a(q)=\Theta_{A_2,0}(q)$. Consequently (3), with $R_3(0)=0$, is equivalent to the explicit differential identity (12) below. The same $a(q)$ is a value of the actual theta current used in the convergent contour formulas, evaluated at $z=q$ with nome $Q=q^3$.

## Cubic identity and normalization

Write the cubic theta functions as

\[
a(q)=\sum_{m,n\in\mathbb Z}q^{m^2+mn+n^2},
\]

\[
c(q)=\sum_{m,n\in\mathbb Z}
q^{(m+1/3)^2+(m+1/3)(n+1/3)+(n+1/3)^2}.
\]

Thus $a=\Theta_{A_2,0}$ and $c=\Theta_{A_2,1}$ in the target convention. The shifted lattice is equivalent to the fundamental-weight coset by an integral lattice change and sign symmetry. The source identities needed here are

\[
b(q)=\frac{P(q)^3}{P(q^3)},\qquad
c(q)=3q^{1/3}\frac{P(q^3)^3}{P(q)},\qquad
a(q)^3=b(q)^3+c(q)^3.
\tag{5}
\]

These are [Borwein–Borwein–Garvan, *Some cubic modular identities of Ramanujan*, Proposition 2.2 and Theorem 2.3](https://qseries.org/fgarvan/papers/cubic.pdf). They are all-order analytic identities on $|q|<1$, not deductions from finitely many coefficients.

Since $\eta(q)^3=q^{1/8}P(q)^3$, the ordinary target series satisfy

\[
S=\frac{a}{P(q)^3},\qquad
W=\frac{q^{-1/3}c}{P(q)^3}
=3\frac{P(Q)^3}{P(q)^4}.
\]

Therefore their discriminant simplifies exactly:

\[
\boxed{
S^2-\frac{qW^3}{S}
=\frac{a^3-c^3}{aP(q)^6}
=\frac{P(q)^3}{aP(Q)^3}
=\frac1{S P(Q)^3}.
}
\tag{6}
\]

Put $K=S P(Q)=a/b$. Equations (1) and (5) give

\[
K^3=1+\left(\frac cb\right)^3
=1+27q\frac{P(Q)^{12}}{P(q)^{12}}
=1+X.
\tag{7}
\]

Hence the prescribed branch of the quadratic root is

\[
\boxed{
J_{\rm target}(q)
=\frac{K(q)+K(q)^{-1/2}}{2P(Q)},\qquad
\sqrt{S^2-qW^3/S}=\frac{K^{-1/2}}{P(Q)}.
}
\tag{8}
\]

The already proved finite-part normalization is $J=P(Q)^{-1}e^{-R_3}$. Combining it with (8) gives

\[
e^{-R_{\rm target}}
=\frac12(1+X)^{-1/6}\bigl(1+\sqrt{1+X}\bigr),
\]

which proves the equivalence with (3).

The same primary source, Corollary 2.5, also gives the useful root-free expression

\[
K(q)=1+9q\frac{P(q^9)^3}{P(q)^3}.
\tag{9}
\]

Thus the cube root in (2) is already an ordinary explicit Euler-product sum. The square root in (3) still requires its specified local branch.

## Modular Jacobian

Use $E_2(q)=1-24\sum_{n\ge1}nq^n/(1-q^n)$, and keep $P$ for the Euler product. Logarithmic differentiation of (1) gives

\[
q\frac{d}{dq}\log t(q)
=\frac{E_2(q)-3E_2(Q)+2}{24}.
\]

[Cooper, *Cubic elliptic functions*, Corollary 10.13](https://mro.massey.ac.nz/server/api/core/bitstreams/ca5cc45e-4f48-492e-bdc2-c1e105450cee/content) proves

\[
a(q)^2=\frac{3E_2(Q)-E_2(q)}2.
\tag{10}
\]

Substitution into $q\partial_q\log X=1-12q\partial_q\log t$ proves (4). In eta notation, $X=27(\eta(3\tau)/\eta(\tau))^{12}$, so (4) identifies the exact Jacobian of this modular coordinate.

Let $s_X=\sqrt{1+X}$ with constant term one. Differentiating the explicit function in (3) gives

\[
X\frac{dR_{\rm target}}{dX}
=-\frac13+\frac1{2s_X}-\frac1{6s_X^2}.
\tag{11}
\]

Consequently the target may equivalently be proved in differential form:

\[
\boxed{
q\frac{dR_3}{dq}
=a(q)^2\left[-\frac13+\frac1{2\sqrt{1+X}}-\frac1{6(1+X)}\right],
\qquad R_3(0)=0.
}
\tag{12}
\]

Using $1+X=(a/b)^3$, this is also

\[
q\frac{dR_3}{dq}
=-\frac{a^2}3+\frac12\sqrt{ab^3}-\frac{b^3}{6a},
\tag{13}
\]

where $\sqrt{ab^3}$ has constant term one. Since [the convergence theorem](rank-three-convergence.md) supplies an analytic germ for $R_3$, equality of the analytic derivatives in (12), together with the constant term, would establish the proposed quadratic identity without any separate global branch assumption.

## Torsion value of the contour current

The actual current used by the profile contour is

\[
T_Q(z)=3D_z\log\vartheta_Q(z),\qquad D_z=z\frac{\partial}{\partial z},
\]

with $Q$ fixed during the spectral derivative. The Lambert expansion of $a$ in the cited Borwein–Borwein–Garvan paper, equation (2.25), gives

\[
a(q)=1+6\sum_{n\ge1}\frac{q^n-q^{2n}}{1-q^{3n}}.
\]

On the other hand, differentiating the theta product gives

\[
D_z\log\vartheta_Q(z)
=-\sum_{n\ge1}\frac{z^n-Q^nz^{-n}}{1-Q^n}.
\]

Setting $z=q$ and $Q=q^3$ therefore proves the exact torsion evaluations

\[
\boxed{
T_Q(q)=\frac{1-a(q)}2,\qquad
T_Q(q^2)=\frac{a(q)-1}2.
}
\tag{14}
\]

The second identity also follows by differentiating $\vartheta_Q(Q/z)=\vartheta_Q(z)$. Moreover

\[
\vartheta'_Q(1)=-P(Q)^2,\qquad
b(q)=-\vartheta'_Q(1)\vartheta_Q(q)^3.
\tag{15}
\]

Thus $a$ and $b$ in (13) are given by a torsion value of the current and the theta product with its normalization at the identity.

Two further spectral derivatives make the local elliptic data explicit:

\[
D_zT_Q(q)=\frac{E_2(q)-E_2(Q)}8,
\qquad
D_z^2T_Q(q)=-\frac{c(q)^3}{9}.
\tag{16}
\]

The first follows by expanding the two positive terms after differentiating once more and collecting divisor sums. The second follows from the cubic Lambert identity in [Borwein–Borwein, *A cubic counterpart of Jacobi's identity and the AGM*, Remark 2.4(iii)](https://carmamaths.org/resources/jon/Preprints/Papers/Submitted%20Papers/Elliptic%20moments/Papers/cubic%20agm%20%281991%29.pdf):

\[
c(q)^3=27\sum_{n\ge1}\frac{n^2(q^n-q^{2n})}{1-q^{3n}}.
\]

Equations (14)–(16) express the cubic discriminant data in the same elliptic current and theta product that occur in the convergent response formula. The missing step is to evaluate that response, or its $q$ derivative, in terms of these torsion data. The identities above do not assert that the contour critical points already coincide with $q,q^2$, or that a Jacobian factor may be substituted without deriving its contribution.

## Critical-value form

The separate [profile Ward calculation](profile-ward-equation.md) constructs the elliptic coordinates

\[
x(z)=\frac{z\vartheta_Q(qz)\vartheta_Q(q^2z)}{\vartheta_Q(z)^2},\qquad
y(z)=-\frac{z\vartheta_Q(qz)^3}{\vartheta_Q(z)^3},
\]

and the Tate equation

\[
y^2+Axy+qy=x^3,
\qquad
A=\frac{a(q)t(q)}{P(Q)^2},\qquad A^3=t^{12}+27q.
\tag{17}
\]

This section only translates the target into those coordinates; the construction of (17) belongs to that separate note. Since $A=t^4(1+X)^{1/3}$, the two finite critical values of the projection to $y$ are

\[
y_\pm=\frac{q(\sqrt{1+X}\pm1)^2}{X}
=\frac{t^{12}}{27}(\sqrt{1+X}\pm1)^2.
\tag{18}
\]

Indeed, at a critical point with $dy=0$, differentiating (17) gives $3x^2=Ay$. Combining this relation with (17) gives $x=-3(y+q)/(2A)$ and then $(y+q)^2=4A^3y/27$. The branch $y_+$ has $y_+(0)=4/27$, while $y_-(0)=0$. Let $x_+$ denote the corresponding branch, with $x_+(0)=-2/9$. Writing $s_X=\sqrt{1+X}$,

\[
x_+=-\frac{t^8}{9}s_X^{1/3}(s_X+1).
\]

The complete proposed finite-part value is therefore equivalently

\[
\boxed{
e^{-R_{\rm target}}=-\frac{9x_+}{2At^4},\qquad
e^{-2R_{\rm target}}=\frac{27y_+}{4At^8},\qquad
J_{\rm target}=-\frac{9x_+}{2At^4P(Q)}.
}
\tag{19}
\]

Each normalized right side has constant term one. Thus the missing geometric identity can be stated as the evaluation of the convergent genus-one response at a specified nonvanishing critical coordinate of its elliptic curve. Formula (19) is an exact algebraic consequence of the target and the Tate model; it does not establish that the response contour equals that critical-value expression.
