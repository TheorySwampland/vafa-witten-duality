# Marked prime-form cycle

Date: 2026-11-15. Status: exact mutation, marking and heat identities, awaiting independent review. One explicitly displayed affine cross/self integral still has to be combined with the linear cycle response. The rank-three scalar evaluation is not proved here.

## Current result

The closed spectral-cycle Gaussian energy has an exact two-edge mutation formula. The constant \(\log(-1)\) terms are null for its original Bergman pairing because the relevant geometric loops have pure \(A\)-periods; this is proved before reducing to differentiated logarithms. That reduction requires marked caps. Their charge is essential and cancels the apparent bare lift anomaly.

A separate Frobenius–Stickelberger calculation gives a local heat Ward identity for the moving prime form. It reduces its covariant heat source to a quadratic spectral difference and two one-point terms. This supplies a differential form of the remaining cycle comparison, but the transport and affine cross terms have not been set to zero.

## Cycle convention

Use the intrinsic inverse coordinate of [the profile Ward equation](profile-ward-equation.md), and write

\[
z_i(\kappa)=z_*(\kappa+i;Q),\qquad
Q=q^3,\qquad X_i=q\frac{z_{i+1}}{z_i}.
\]

The physical logarithms are

\[
f_1(\kappa)=\log(1-X_0),\qquad
f_2(\kappa)=\log(1-X_0X_1).
\]

Take a small positively oriented closed \(\kappa\)-circle \(\Gamma\), with a fixed basepoint \(\kappa_*\), enclosing the central inverse cut. Each logarithm is continued along the parametrized circle; its endpoint value is retained separately from its initial value. Two copies of \(\Gamma\) use the inherited nested point splitting.

At sufficiently small \(q\), the winding numbers of the root loops are

\[
\operatorname{wind}(z_0,z_1,z_2,z_3)=(1,0,0,-1).
\tag{1}
\]

These follow at \(Q=0\) from \(z_*(\kappa)=\kappa/(\kappa-3)\), and remain unchanged because no root or pole crosses the chosen loops. The original and shifted plus logarithms used below have zero winding. Their arguments remain in the logarithmic chamber for small external variables on \(\Gamma\).

Normalize the prime form by

\[
\mathsf E(z,w)=\frac{\theta_Q(z/w)}{\sqrt{z/w}\,P(Q)^2},
\qquad P(Q)=\prod_{n\ge1}(1-Q^n).
\tag{2}
\]

For a test field \(\phi\), define an oriented edge functional

\[
\mathcal L_{ij}[h](\phi)
=\frac1{2\pi i}\oint_\Gamma h(\kappa)
\,d_\kappa\bigl(\phi(z_j(\kappa))-\phi(z_i(\kappa))\bigr).
\tag{3}
\]

Its Gaussian pairing is obtained from the pullback of \(d_zd_w\log\mathsf E(z,w)\), with the original nested order. When different edge functionals are paired, use the symmetrized bilinear form \(\mathcal B_s\); its quadratic value equals that of the original ordered form. Write

\[
\mathcal G(\mathcal J)=-\frac12\mathcal B_s(\mathcal J,\mathcal J).
\]

This is the quadratic energy identified in [the thermal Ward reduction](shuffle-ward-equation.md). The convention concerns the physical closed-cycle expression, rather than an unmarked divisor surrogate.

## Exact mutation

Across the central cut the continued root is \(z_0^-=Qz_3^+\). Put

\[
g_1=f_2^+(\kappa+1),\qquad g_2=f_1^+(\kappa+2),
\]

\[
\ell_1=\log(X_1X_2)=\log\left(q^2\frac{z_3}{z_1}\right),\qquad
\ell_2=\log X_2=\log\left(q\frac{z_3}{z_2}\right).
\]

The exact logarithmic mutation, with one consistent continuation of \(\log(-1)=i\pi\), is

\[
f_1^-=g_1-\ell_1+i\pi,\qquad
f_2^-=g_2-\ell_2+i\pi.
\tag{4}
\]

By (1), \(\operatorname{wind}\ell_1=\operatorname{wind}\ell_2=-1\), hence each \(f_b^-\) has winding \(+1\). These integer windings are stable throughout the chosen small-\(q\) chamber.

Define

\[
\mathcal J_{\rm comp}=\mathcal L_{13}[g_1]+\mathcal L_{23}[g_2],\quad
\mathcal J_{\rm aff}=\mathcal L_{13}[\ell_1]+\mathcal L_{23}[\ell_2],
\quad \mathcal J_{\rm const}=\mathcal L_{13}[1]+\mathcal L_{23}[1].
\]

The reversed minus edges give

\[
\boxed{\mathcal J^-=-\mathcal J_{\rm comp}+\mathcal J_{\rm aff}-i\pi\mathcal J_{\rm const}.}
\tag{5}
\]

The complete constant term has been retained in (5). Its pairing with every current in this chamber vanishes. Indeed, the integral of the prime-form bidifferential along a geometric \(A\)-loop is zero: the logarithm of the prime form changes by a constant under its \(A\)-monodromy, independent of the second argument. Differentiating that argument removes the constant. Contractible parts of the loop add no contribution because the bidifferential has no simple-pole residue. The nested contours keep coincident points separated. Therefore \(\mathcal J_{\rm const}\) is null for the original Gaussian pairing.

Substitution in \(\mathcal G\) now proves the actual energy mutation

\[
\boxed{
\mathcal G(\mathcal J^-)-\mathcal G(\mathcal J_{\rm comp})
=\mathcal B_s(\mathcal J_{\rm comp},\mathcal J_{\rm aff})
-\frac12\mathcal B_s(\mathcal J_{\rm aff},\mathcal J_{\rm aff}).
}
\tag{6}
\]

It is legitimate to remove \(i\pi\) here only after the period argument. Formula (6) retains the continuous affine current and does not replace it by its total winding charge.

## Marked integration by parts

For a continued logarithm \(h\), let \(w_h=(h_{\rm end}-h_{\rm start})/(2\pi i)\). If \(\phi\) is single-valued on the corresponding marked path, then

\[
\frac1{2\pi i}\oint h\,d\phi
=w_h\phi(\kappa_*^{\rm end})
-\int\phi\frac{dh}{2\pi i}.
\tag{7}
\]

Equivalently, introduce the capped measure

\[
\widehat\nu_h=\frac{dh}{2\pi i}-w_h\delta_{\kappa_*^{\rm end}},
\qquad \int\widehat\nu_h=0.
\tag{8}
\]

The right side of (7) is \(-\int\phi\widehat\nu_h\). If \(\phi\) itself has monodromy \(\Delta\phi\), the additional term is \(h_{\rm start}\Delta\phi/(2\pi i)\). For the first integration by parts in the Bergman pairing, \(\phi\) is a derivative of \(\log\mathsf E\), so its relevant \(A\)-period is zero. After the first capped measure is inserted, its zero mass removes the constant prime-form period in the second integration. Thus the physical quadratic energy is exactly the pairing of these capped measures, with the inherited point splitting.

For the affine current, the unmarked differential measures have total charge

\[
D=[z_1(\kappa_*)]+[z_2(\kappa_*)]-2[z_3(\kappa_*)].
\tag{9}
\]

With definition (8), the caps contribute \(-D\). Each component of the final capped current has zero mass. Forgetting these caps would change (6).

The complete local point-split calculation is in [the mutation-energy note](primeform-mutation-energy.md). If \(r_i=\partial_\kappa\log z_i(\kappa_*)\), its cap Jacobian is

\[
\mathcal J_{\rm cap}
=(r_1r_2)^{1/2}r_3^2
\frac{\mathsf E(z_1,z_2)}
{\mathsf E(z_1,z_3)^2\mathsf E(z_2,z_3)^2}.
\tag{10}
\]

For the physical sign \(-\tfrac12\), the finite cap energy is \(-\log\mathcal J_{\rm cap}\), up to its fixed marked square-root phase. More precisely, the ordered pairing of the charge vector \((1,1,-2)\) with its displaced copy is
\(-\epsilon^6\mathcal J_{\rm cap}^2(1+O(\epsilon))\). This records the universal sign and the self-contact power rather than silently setting them to one. Its \(q\)-dependent logarithmic derivative is unambiguously \(-D_q\log\mathcal J_{\rm cap}\).

## Lift cocycle and its cancellation

The explicit prime form has

\[
\mathsf E(Q^m z,Q^n w)
=(-1)^{m-n}Q^{-(m-n)^2/2}
(z/w)^{-(m-n)}\mathsf E(z,w).
\tag{11}
\]

For a neutral but unmarked charge distribution, let \(M=\int m\,d\nu\) and \(Z=\int\log z\,d\nu\). Its symmetric Gaussian lift anomaly is

\[
-\frac12M^2\log Q-MZ,
\tag{12}
\]

apart from the fixed ordered sign phase. The bare divisor (9), with only the third vertex lifted, has \(M=-2\); differentiating its first term alone would give \(-6\).

That is not the physical cycle answer. The capped measures (8) have zero mass on each marked component, so their \(M\) is zero. The cap, continuous and mixed terms cancel the full lift multiplier. This agrees with the pointwise invariance of \(d_zd_w\log\mathsf E\) under a \(Q\)-lift. A bare \(-6\) must therefore not be inserted into the differential target independently of the caps.

## Local prime-form heat Ward equation

There is a useful differential identity that does not require discarding any of these terms. Put \(u_i=\log z_*(\kappa_i)\), and define

\[
p_i=D T(z_i),\qquad H_i=\frac{D^2T(z_i)}{DT(z_i)},\qquad
d=\kappa_i-\kappa_j,\qquad t_{ij}=T(z_i/z_j).
\]

The heat equation and inverse velocity in the profile Ward note imply the exact moving-point formula

\[
\boxed{
D_q\log\mathsf E(z_i,z_j)
=-\frac{d^2}{6}-\frac{p_i+p_j}{2}
-\frac{t_{ij}-3/2}{2}(H_i-H_j).
}
\tag{13}
\]

Here each \(\kappa_i\) is held fixed by \(D_q=q\partial_q\). Equivalently,

\[
\left[D_q+\frac32H_i\partial_{u_i}+\frac32H_j\partial_{u_j}\right]
\log\mathsf E(z_i,z_j)
=-\frac{(\kappa_i-\kappa_j)^2}{6}-\frac{p_i+p_j}{2}.
\tag{14}
\]

For the proof, set \(Z(u)=T(e^u)/3-1/2\). Its expansion is \(Z(u)=u^{-1}+E_2(Q)u/12+O(u^3)\); it differs from the Weierstrass zeta function by that linear term. The [Frobenius–Stickelberger identity](https://dlmf.nist.gov/23.10.E6) therefore gives

\[
(t_{ij}-d-3/2)^2
+3\bigl(DT(z_i/z_j)+p_i+p_j\bigr)
=\frac94E_2(Q).
\tag{15}
\]

At fixed ratio \(x\), the theta heat equation gives

\[
D_q\log\mathsf E(x)
=\frac12DT(x)+\frac16T(x)^2-\frac12T(x)+9\mathsf S(Q),
\quad E_2=1-24\mathsf S.
\]

The moving ratio has velocity \(D_q(u_i-u_j)=-d-\tfrac32(H_i-H_j)\). Inserting (15) cancels every \(\mathsf S\), affine \(T\) and constant term, leaving (13).

The physical symbol \(\log(1-q^b z_j/z_i)\), and its affine logarithm, satisfy the same homogeneous covariant flow when \(\kappa_j-\kappa_i=b\). However, the transport vector in (14) does not preserve the single spectral parameter of a multi-vertex edge. Its contribution cannot be removed as an ordinary contour derivative without combining the linear cycle response.

The inhomogeneous source on the right of (14) has a useful exact cancellation. Every capped edge measure has both zero total charge and zero first spectral moment:

\[
\sum_s\int d\widehat\nu_s=0,
\qquad
\sum_s\int\kappa_s\,d\widehat\nu_s
=\int\bigl[(\kappa+j)-(\kappa+i)\bigr]d\widehat\nu_h
=(j-i)\int d\widehat\nu_h=0.
\tag{14a}
\]

The statement persists under sums of edges. Pairing the right side of (14) with any two such measures therefore gives zero: the terms \(p_i+p_j\) are separable, while the quadratic spectral difference reduces to the product of their first moments. Thus the quadratic energy has no surviving bulk heat source after the marked moment constraints. Its remaining variation is precisely the transport of the constrained edge currents and their marked endpoints; setting that transport to zero would still be unjustified.

This transport also has an explicit local form. Write \(X=q^{j-i}z_j/z_i\), \(f=\log(1-X)\), and \(v_i=-3H_i/2\). On the Gaussian quotient by the vanishing moments (14a), the effective heat transport of a test field is \(\phi_i\mapsto v_i\partial_{u_i}\phi_i\), while \(\dot f=f_\ell(v_j-v_i)\), \(\ell=\log X\). Differentiating (3) and integrating by parts, with the caps retained for nonzero-winding branches, gives

\[
\begin{aligned}
\nabla_q\mathcal L_{ij}[f](\phi)
&=\frac1{2\pi i}\oint
f_\ell\bigl(\partial_{u_j}\phi_j-\partial_{u_i}\phi_i\bigr)
(v_j\,du_i-v_i\,du_j)\\
&=\frac{3}{2}\frac1{2\pi i}\oint
\frac{X}{1-X}\,
\frac{D^2T(z_j)-D^2T(z_i)}{p_i p_j}
\bigl(\partial_{u_j}\phi_j-\partial_{u_i}\phi_i\bigr)\,d\kappa.
\end{aligned}
\tag{14b}
\]

Here \(du_i=d\kappa/p_i\). Formula (14b) makes the remaining transport insertion meromorphic: beyond the original inverse-cut singularities, its new poles occur precisely at the physical critical divisor \(1-X=0\). Cancellation of the inverse-cut terms with the linear cycle response is still needed before replacing this integral by its critical residues.

## Curvature normalization

Let \(t=\theta_Q(q)\), and use the unscaled Tate curve \(Y^2+AXY+qY=X^3\) from the Ward note. Its invariant differential in the multiplicative parameter is

\[
DX=-\frac{P(Q)^2}{t}(2Y+AX+q),\qquad
DY=-\frac{P(Q)^2}{t}(3X^2-AY).
\]

At the canonical critical point, write \(r=q/Y_+\). The critical-divisor pairing defined with prime form (2) is

\[
\boxed{
\mathscr E_{\rm crit}=\frac{D^2\log F}{3}
=\frac{P(Q)^4}{t^2}X_+(1-r).
}
\tag{16}
\]

Thus the two equivalent forms of the proposed scalar evaluation are

\[
e^{R_3}\stackrel{?}{=}
\frac{\sqrt A}{P(Q)^4}\frac{\mathscr E_{\rm crit}}{X_+}
=\frac{\sqrt A}{t^2}(1-r).
\tag{17}
\]

Replacing \(\mathscr E_{\rm crit}\) by \(X_+(1-r)\) requires rescaling it by \(t^2/P(Q)^4\). Equation (16) fixes that distinction; no previously established prime-form or Tate identity is changed.

## Explicit remaining integral

Define

\[
K_{ij,kl}(\kappa,\lambda)
=d_\kappa d_\lambda\log
\frac{\mathsf E(z_j(\kappa),z_l(\lambda))
\mathsf E(z_i(\kappa),z_k(\lambda))}
{\mathsf E(z_j(\kappa),z_k(\lambda))
\mathsf E(z_i(\kappa),z_l(\lambda))}.
\]

With \(e,d\in\{13,23\}\), \(g_{13}=g_1\), \(g_{23}=g_2\), and the analogous \(\ell\), the unresolved right side of (6) is the single explicit expression

\[
\boxed{
\mathfrak C_{A_2}
=\frac12\sum_{e,d}
\frac1{(2\pi i)^2}\oint\!\oint
\bigl[g_e(\kappa)\ell_d(\lambda)
+\ell_e(\kappa)g_d(\lambda)
-\ell_e(\kappa)\ell_d(\lambda)\bigr]
K_{e,d}(\kappa,\lambda).
}
\tag{18}
\]

Every root, logarithm, contour and marking in (18) is specified above. The equivalent differentiated-log expression includes the caps (8) and their self factor (10). The remaining task is to combine (18), or its heat derivative via (13), with the linear cycle cancellation and evaluate the resulting marked endpoint expression. The critical Jacobian (16) cannot be substituted for (18) merely because the two expressions share a candidate divisor.
