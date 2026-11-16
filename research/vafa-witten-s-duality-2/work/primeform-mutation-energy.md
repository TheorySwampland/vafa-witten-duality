# Marked prime-form mutation energy

Date: 2026-11-15. Status: exact closed-cycle mutation identity and evaluated cap Jacobian, awaiting independent review. The remaining continuous affine pairing is displayed explicitly; it has not been identified with the critical-coordinate normalization.

## Convention

Write \(Q=q^3\) and use the normalized multiplicative prime form

\[
E(z,w)=\frac{\theta_Q(z/w)}{\sqrt{z/w}\,P(Q)^2}.
\]

Its mixed logarithmic derivative is the Bergman kernel used in [the thermal Ward equation](shuffle-ward-equation.md). The physical quadratic energy is defined on the original closed \(\kappa\)-cycles by

\[
G(h)=-\frac12\mathcal B(h,h),
\]

where \(\mathcal B\) contracts the edge sources with the pullback of \(d_zd_w\log E(z,w)\). All logarithms are continued from one marked point \(\kappa_*\). This convention fixes the energy before any integration by parts or replacement by point divisors.

On the central cycle let

\[
z_j=z_*(\kappa+j),\quad u_j=\log z_j,\quad
r_j=\partial_\kappa u_j,\qquad j=0,1,2,3.
\]

The root loops have \(A\)-windings \((1,0,0,-1)\). The period-cut gluing and logarithmic mutation are those proved in [the profile Ward equation](profile-ward-equation.md), equations (30)–(32):

\[
z_0^-=Qz_3^+,
\]

\[
f_1^-=g_1-\ell_1+i\pi,
\qquad f_2^-=g_2-\ell_2+i\pi,
\tag{1}
\]

\[
g_1=f_2^+(\kappa+1),\quad g_2=f_1^+(\kappa+2),\quad
\ell_1=\log(q^2z_3/z_1),\quad \ell_2=\log(qz_3/z_2).
\]

The locally constant \(i\pi\) in (1) means the branch obtained by continuation, not a newly chosen principal value. The complementary logarithms \(g_i\) have winding zero, while \(\ell_i\) have winding \(-1\), giving winding \(+1\) for both \(f_i^-\).

## Constant-phase terms on the closed cycle

The explicit constants in (1) do not contribute to the original quadratic energy, for a specific geometric reason. In logarithmic coordinates an \(A\)-cycle changes \(\log E\) by a constant independent of its second argument. Therefore

\[
\boxed{\oint_A d_zd_w\log E(z,w)=0.}
\tag{2}
\]

Every root loop appearing here is an integral multiple of \(A\), with no \(B\)-period. Hence integrating the Bergman kernel against a constant on any one edge gives zero. All mixed and quadratic terms containing the explicit \(i\pi\) in (1) vanish in the original closed-cycle expression by (2).

This statement is made before splitting the contour into open banks. The corresponding constants in an open-bank integration-by-parts calculation are endpoint terms and must be retained until the banks and their caps are reassembled.

## Marked integration by parts

For a continued logarithm \(h\) with winding \(n_h\), define its capped differential on the based cycle by

\[
\widehat d h=\frac{dh}{2\pi i}-n_h\delta_{\kappa_*}.
\tag{3}
\]

It has total mass zero. If \(A\) is single-valued on the cycle, ordinary integration by parts on the marked interval gives

\[
\oint\frac{h\,dA}{2\pi i}=-\int A\,\widehat d h.
\tag{4}
\]

For the prime-form logarithm, first apply (4) to its derivative in the other argument. That derivative is single-valued by the pure \(A\)-period property. Applying (4) a second time gives the marked Deligne pairing. Additive constants in the prime-form monodromy vanish against the zero masses in (3). Thus no unmarked divisor may be substituted for \(\widehat d h\).

For the two complementary edges, oriented from \(z_i\) to \(z_3\), define the pushed capped current

\[
\nu_h=-\sum_{i=1}^2
\bigl((z_3)_*-(z_i)_*\bigr)\widehat d h_i.
\tag{5}
\]

With the original contour ordering retained,

\[
\mathcal B(h,k)=\iint\log E(z,w)\,d\nu_h(z)d\nu_k(w).
\tag{6}
\]

Coincident marked points in (6) are defined by the same ordered point splitting as the original double contour. Equations (3)–(6) are identities for the original energy, not an additional regularization prescription.

## Exact quadratic mutation

On the minus bank the two geometric edges are reversed relative to the complementary edges. Therefore (1) gives the source relation

\[
\nu_-=-\nu_g+\nu_\ell
\]

in the quadratic pairing; its explicit constant-phase part vanishes by (2). Consequently the physical sign \(G=-\mathcal B/2\) gives the exact cocycle

\[
\boxed{
G_- -G_g
=\langle\nu_g,\nu_\ell\rangle_E
-\frac12\langle\nu_\ell,\nu_\ell\rangle_E,
\quad
\langle\nu,\mu\rangle_E
=\iint\log E(z,w)\,d\nu(z)d\mu(w).
}
\tag{7}
\]

Since both affine logarithms have winding \(-1\), equation (5) splits their current into

\[
\nu_\ell=\nu_{\rm aff}+D_*,
\quad
\nu_{\rm aff}=-\sum_{i=1}^2
\bigl((z_3)_*-(z_i)_*\bigr)\frac{d\ell_i}{2\pi i},
\]

\[
\boxed{D_*=[z_1(\kappa_*)]+[z_2(\kappa_*)]-2[z_3(\kappa_*)].}
\tag{8}
\]

The actual marked affine cocycle is therefore

\[
\boxed{
\begin{aligned}
G_- -G_g={}&
\langle\nu_g,\nu_{\rm aff}\rangle_E
-\frac12\langle\nu_{\rm aff},\nu_{\rm aff}\rangle_E\\
&+\langle\nu_g-\nu_{\rm aff},D_*\rangle_E
-\frac12\langle D_*,D_*\rangle_E.
\end{aligned}
}
\tag{9}
\]

Every continuous source in (9) is explicit: \(g_i\) and \(\ell_i\) are those in (1), and \(d\ell_1=(r_3-r_1)d\kappa\), \(d\ell_2=(r_3-r_2)d\kappa\). The last line contains the required marked endpoint terms. It is not permissible to retain its final self-pair alone.

The affine coefficients also have an exact quadratic primitive. If the \(i\pi\) constants are temporarily kept in the open-bank expression, their coefficients against the three endpoint potentials are

\[
\begin{pmatrix}\ell_1-i\pi\\\ell_2-i\pi\\-\ell_1-\ell_2+2i\pi\end{pmatrix}
=
\begin{pmatrix}-1&0&1\\0&-1&1\\1&1&-2\end{pmatrix}
\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}
+\begin{pmatrix}2\log q-i\pi\\\log q-i\pi\\-3\log q+2i\pi\end{pmatrix}.
\]

The corresponding one-form in the \(u_i\) is the differential of

\[
-\frac12(u_1-u_3-2\log q+i\pi)^2
-\frac12(u_2-u_3-\log q+i\pi)^2.
\tag{10}
\]

This fixes all affine coefficients and phases before the closed-cycle cancellation (2).

## Evaluated cap Jacobian

Abbreviate \(z_i=z_i(\kappa_*)\), \(r_i=r_i(\kappa_*)\). The finite factor of the ordered cap self-pair is

\[
\boxed{
J_{\rm cap}
=(r_1r_2)^{1/2}r_3^2
\frac{E(z_1,z_2)}{E(z_1,z_3)^2E(z_2,z_3)^2}.
}
\tag{11}
\]

Here the local Jacobians \(r_i\) arise because the point splitting uses the physical \(\kappa\) coordinate. They cannot be replaced by one without changing the marked energy.

The sign of the cap contribution to the physical energy is the inverse of (11). More precisely, let \(d=(1,1,-2)\) and split the first marked point to \(\kappa_*+\epsilon\). Then

\[
\boxed{
\prod_{i,j=1}^3
E\bigl(z_i(\kappa_*+\epsilon),z_j(\kappa_*)\bigr)^{d_i d_j}
=-\epsilon^6J_{\rm cap}^2\bigl(1+O(\epsilon)\bigr).
}
\tag{12}
\]

Indeed, the diagonal factors are \(-r_i\epsilon+O(\epsilon^2)\), and \(\sum_i d_i^2=6\). Reversing the off-diagonal prime forms contributes \((-1)^{\sum_{i<j}d_i d_j}=(-1)^{-3}=-1\). Thus the minus sign in (12) is the retained contact phase. The square of the normalized physical cap factor is \(-J_{\rm cap}^{-2}\); its square-root phase is fixed by the original ordered marking. Its \(q\)-dependent finite factor is \(J_{\rm cap}^{-1}\), because \(G=-\frac12\langle D_*,D_*\rangle_E\).

The mixed cap term in (9) is equally explicit once the continuous potential is formed. If

\[
V_\nu(z)=\exp\int\log E(z,w)\,d\nu(w),
\]

then its exponential is

\[
\prod_{i=1}^3
\left(\frac{V_{\nu_g}(z_i)}{V_{\nu_{\rm aff}}(z_i)}\right)^{d_i}.
\tag{13}
\]

Equations (9), (11)–(13) are the multiplicative marked cocycle, including its continuous, mixed-cap and self-cap factors.

## Lift invariance

For fixed integral lifts \(k,l\), the theta quasi-period gives

\[
\log\frac{E(Q^kz,Q^lw)}{E(z,w)}
=-(k-l)\log(z/w)
-\frac{(k-l)^2}{2}\log Q+i\pi(k-l),
\tag{14}
\]

with continuation fixing the additive phase. It is affine separately in the two logarithmic coordinates, so its mixed derivative is zero. Thus the original Bergman energy is lift-invariant pointwise.

The same statement holds in (6): each endpoint component of a capped edge measure has total mass zero, so every term on the right of (14) integrates to zero. This proves invariance of the complete marked expression (9). In contrast, shifting only the bare cap point \(z_3\mapsto Qz_3\) multiplies its prime-form factor in (11) by

\[
\frac{Q^2z_3^4}{z_1^2z_2^2}.
\tag{15}
\]

The remaining factors in (9) cancel or reallocate precisely this multiplier. The unmarked cap multiplier is therefore not an additional physical monodromy.

## Remaining evaluation

Formula (9) is the actual Gaussian mutation identity in the original marked-cycle convention. The pure phase terms, cap divisor, point-splitting phase and cap Jacobian have all been evaluated. The remaining continuous cross/self pairing in its first line, together with the mixed potential (13), is still to be combined with the complementary linear insertion.

In particular, \(J_{\rm cap}\) is a marked three-root Jacobian. It is distinct from the critical-divisor curvature evaluated in [the Szegő comparison](szego-rank-three.md). No equality between these two factors, or with the full physical rank-three response, follows merely from their being prime-form products.
