# Thermal Ward equation and prime-form reduction

Date: 2026-11-15. Status: exact shifted-covariance identity and cancellation of the explicit quadratic contact kernels, awaiting independent review. Identification of the resulting full scalar response with the proposed rank-three quadratic root remains open.

## Result

The three-step difference of the thermal profile covariance is the pullback of an elliptic prime-form kernel, with one ordinary Cauchy kernel subtracted. The subtraction cancels every explicit rational interaction in the completed same-edge and distinct-edge quadratic terms. Consequently their whole quadratic part is an elliptic prime-form energy. No residual Wiener–Hopf factor appears in this covariance identity.

This is an all-order contour identity. It does not use a finite coefficient match and does not yet identify the exponential of the complete response with a critical value.

## Symbol and inverse branch

Write

\[
Q=q^3,\qquad P(Q)=\prod_{n\ge1}(1-Q^n),\qquad
\theta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\]

\[
T(z)=3D_z\log\theta_Q(z),\qquad F_\kappa(z)=\kappa+T(z),
\qquad f_\kappa(z)=\log F_\kappa(z).
\]

All Fourier decompositions initially use a sufficiently small auxiliary circle on which \(|T|<|\kappa|\) for the finite set of spectral arguments involved. Let \(z_\kappa\) be the inverse branch

\[
F_\kappa(z_\kappa)=0,\qquad
z_\kappa=\frac{\kappa}{\kappa+3}+O(Q).
\tag{1}
\]

The [profile Ward equation](profile-ward-equation.md) proves

\[
\frac{\mathcal Y(\kappa)}{\mathcal Y(\kappa+3)}=z_\kappa,
\qquad T(Qz)=T(z)-3.
\tag{2}
\]

The zero in (1) is the specified inverse branch. For example, \(Qz_\kappa\) is an inner zero of \(F_{\kappa+3}\), whereas its canonical outer zero is generally different.

Define

\[
g_\kappa=f_\kappa-f_{\kappa+3},\qquad
v_\kappa=\partial_\kappa\log z_\kappa.
\]

## Exact thermal identity

For auxiliary Laurent series \(f,g\), use the thermal bilinear form

\[
\mathcal B_Q(f,g)
=\sum_{n>0}\frac{n}{1-Q^n}
\left(f_n g_{-n}+Q^n f_{-n}g_n\right).
\tag{3}
\]

It is the same kernel as the connected profile covariance in [the classical-profile calculation](classical-profile.md). In particular, differentiating the spectral arguments in (3) inserts the resolvents \(F_\kappa^{-1}\) used there.

Then

\[
\boxed{
\mathcal B_Q(g_\kappa,g_\lambda)
=\log\left[
\frac{3P(Q)^2 z_\kappa\,
\theta_Q(z_\lambda/z_\kappa)}
{(\kappa-\lambda)\theta_Q(z_\kappa)\theta_Q(z_\lambda)}
\right].
}
\tag{4}
\]

The logarithm is the branch with value zero at \(Q=0\). The apparent diagonal singularity at \(\kappa=\lambda\) is removable. The expression is symmetric in the two spectral variables by \(\theta_Q(x^{-1})=-x^{-1}\theta_Q(x)\).

### Fourier shift

Moving the auxiliary circle from radius \(\rho\) to \(Q\rho\) crosses the inner zero \(Qz_\kappa\) and pole \(Q\) of \(F_{\kappa+3}\). With the logarithmic branches fixed by (2), the exact nonzero Fourier-mode relations are

\[
(f_{\kappa+3})_n
=Q^{-n}\left((f_\kappa)_n+\frac{z_\kappa^{-n}-1}{n}\right),
\qquad n>0,
\]

\[
(f_{\kappa+3})_{-n}
=Q^n\left((f_\kappa)_{-n}-\frac{z_\kappa^n-1}{n}\right).
\tag{5}
\]

The zero mode is \((f_{\kappa+3})_0=(f_\kappa)_0-\log z_\kappa\). Formula (5) follows equally by removing the zero and pole before continuing the logarithm between the two circles.

There is also an elementary unweighted symmetry:

\[
\sum_{n>0}n(f_\kappa)_n(f_\lambda)_{-n}
=\sum_{n>0}n(f_\lambda)_n(f_\kappa)_{-n}.
\tag{6}
\]

Their difference is \(\operatorname{CT}_z(D_zf_\kappa)f_\lambda\), which is the constant term of a derivative of an analytic function of \(T(z)\). The same statement holds with either spectral parameter shifted by three.

### Cancellation of the auxiliary factors

For one positive mode write

\[
t=Q^n,\quad A_\kappa=(f_\kappa)_n,\quad B_\kappa=(f_\kappa)_{-n},\quad
U_\kappa=\frac{z_\kappa^{-n}-1}{n},\quad
V_\kappa=\frac{z_\kappa^n-1}{n}.
\]

Equation (5) gives

\[
(g_\kappa)_n=-\frac{(1-t)A_\kappa+U_\kappa}{t},\qquad
(g_\kappa)_{-n}=(1-t)B_\kappa+tV_\kappa.
\]

Expanding (3), then applying (6) once to \((f_\kappa,f_\lambda)\) and once to \((f_{\kappa+3},f_\lambda)\), cancels every bilinear bulk term. What remains is

\[
\begin{aligned}
\mathcal B_Q(g_\kappa,g_\lambda)
={}&-\sum_{n>0}n(A_\kappa V_\lambda+B_\kappa U_\lambda)\\
&-\sum_{n>0}\frac{n}{1-Q^n}
(U_\kappa V_\lambda+Q^nV_\kappa U_\lambda).
\end{aligned}
\tag{7}
\]

The first line is the regularized difference \(-f_\kappa(z_\lambda)+f_\kappa(1)\). The second is evaluated using

\[
\log\theta_Q(x)
=-\sum_{n>0}\frac{x^n+Q^nx^{-n}}{n(1-Q^n)}.
\]

Since \(F_\kappa(z_\lambda)=\kappa-\lambda\), the combined expression becomes

\[
\log\left[
\frac{-3P(Q)^2\theta_Q(z_\lambda/z_\kappa)}
{(\kappa-\lambda)\theta_Q(1/z_\kappa)\theta_Q(z_\lambda)}
\right],
\]

where the common pole limit is

\[
\lim_{z\to1}F_\kappa(z)\theta_Q(z)=-3P(Q)^2.
\]

Theta inversion gives (4). One rigorous way to avoid separate divergent logarithms in this manipulation is to differentiate (7) in both spectral arguments first, on a chamber \(Q<|z_\lambda/z_\kappa|<1\). The differentiated theta series converges there. Integration back is fixed by the limits \(\kappa\to\infty\) and \(\lambda\to\infty\), where both sides of (4) vanish. Analytic continuation then gives the identity on the spectral annuli used in the response formulas.

At \(Q=0\), the argument of the logarithm in (4) is exactly one, because \(z_\kappa=\kappa/(\kappa+3)\). This fixes the remaining logarithmic branch.

## Prime-form covariance

Differentiating (4) gives the shifted profile kernel

\[
\boxed{
\mathcal K(\kappa,\lambda)
:=\partial_\kappa\partial_\lambda
\mathcal B_Q(g_\kappa,g_\lambda)
=-v_\kappa v_\lambda
D_x^2\log\theta_Q(x)\big|_{x=z_\lambda/z_\kappa}
-\frac1{(\kappa-\lambda)^2}.
}
\tag{8}
\]

Call the first term \(\mathcal K_E\). It is the pullback of the elliptic prime-form bidifferential. The last term is the ordinary Cauchy kernel with its displayed minus sign. At \(Q=0\), \(\mathcal K_E=(\kappa-\lambda)^{-2}\), so (8) vanishes as required for the empty bulk background.

In the original profile convention,

\[
\log\mathcal R_{ab}(\zeta)
=\operatorname{CT}g_{\zeta-b}-\operatorname{CT}g_\zeta.
\tag{9}
\]

Therefore its connected covariance is the corresponding signed difference of (8).

## Exact contact cancellation in the quadratic sector

For a single edge with block size \(b\), let \(\Delta=\zeta_1-\zeta_2\). The Cauchy portion of its signed covariance is

\[
-\frac2{\Delta^2}
+\frac1{(\Delta-b)^2}+\frac1{(\Delta+b)^2}.
\tag{10}
\]

This cancels exactly the explicit rational interaction in [the completed same-edge formula](rank-three-convergence.md), equation (4). The entire quadratic kernel for that edge is thus the signed \(b\)-difference of \(\mathcal K_E\), with the original ordered contours retained.

For the distinct edges \(b_1=2\), \(b_2=1\), use the ordering and \(\Delta=\zeta_2-\zeta_1\) of [the two-edge response](two-edge-response.md). The signed Cauchy part is

\[
-\frac1{\Delta^2}-\frac1{(\Delta+1)^2}
+\frac1{(\Delta-1)^2}+\frac1{(\Delta+2)^2}
=-H(\Delta).
\tag{11}
\]

It cancels that sector's complete explicit rational interaction as well. Thus all same-edge and distinct-edge quadratic contributions combine into one prime-form energy, with the two signed edge sources determined by (9).

This cancellation is between two evaluated pieces of the assembled response. It does not discard a contact as a total derivative and does not use the earlier rejected pure-contour proposal.

## Dispersion as a Szegő derivative

There is a useful companion identity for the linear insertion. Define the ordinary Szegő energy

\[
E_\kappa=\sum_{n>0}n(f_\kappa)_n(f_\kappa)_{-n}.
\]

The dispersive profile response of [the Lax calculation](lax-profile-response.md) satisfies

\[
\boxed{\Psi(\kappa;Q)=\frac12\partial_\kappa E_\kappa.}
\tag{12}
\]

Indeed, differentiating \(E_\kappa\) produces two Fourier pairings. They agree because
\(\operatorname{CT}(D_zf_\kappa)/F_\kappa=0\), the constant term of \(-D_z(F_\kappa^{-1})\).

Removing the outer zero \(z_\kappa\) and pole \(1\) before applying (5) also gives

\[
\boxed{
E_{\kappa+3}-E_\kappa
=2\bigl(f_{\kappa,-}(z_\kappa)-f_{\kappa,-}(1)\bigr)
-\log\left[-\frac{(1-z_\kappa)^2T'(z_\kappa)}3\right],
}
\tag{13}
\]

where \(f_{\kappa,-}\) is the strictly negative Fourier part. The evaluations are regularized by the zero/pole removal; the remaining factors are analytic there. Unlike (4), this unweighted one-argument identity retains a Wiener–Hopf term. It must not be dropped before combining the complete linear and equal-partition contributions.

## Differential transport form

For any one-edge logarithm \(f(\zeta,q)=\log(1-X(\zeta,q))\), suppose its exact heat flow is written as \(\dot f=V\partial_\zeta f\), where a dot denotes \(q\partial_q\). Differentiating the complete regular expression, preserving the nested contours, gives

\[
\boxed{
\dot R_{\rm reg}
=-\operatorname{Res}\bigl[\dot\chi-\partial_\zeta(\chi V)\bigr]f
+\frac12\operatorname{Res}_{\zeta_1,\zeta_2}
\mathcal M_V(\zeta_1,\zeta_2)f(\zeta_1)f(\zeta_2),
}
\tag{14}
\]

\[
\mathcal M_V
=\frac{V'(\zeta_1)+V'(\zeta_2)}{(\zeta_1-\zeta_2)^2}
-\frac{2(V(\zeta_1)-V(\zeta_2))}{(\zeta_1-\zeta_2)^3}.
\]

The apparent diagonal pole cancels, with value \(V'''/6\). Equation (14) is an exact contour Ward equation, obtained by integration by parts in each variable. The profile heat equation supplies \(V=\dot{\log X}/\partial_\zeta\log X\) wherever that quotient is regular, with continuation elsewhere. This formula retains the contact term; it does not yet reduce the full scalar derivative to a modular expression.

## Remaining scalar identification

Equation (8) and the cancellations (10)–(11) remove the nongeometric quadratic kernels from the full response. The two critical points of the three-torsion elliptic map are identified in the profile Ward note. Evaluating the resulting prime-form energy, together with the linear dispersion/coherent terms and the equal-partition contribution, is still required to identify \(J=P(q^3)^{-1}e^{-R_3}\) with the proposed algebraic branch. No such identification is asserted here.
