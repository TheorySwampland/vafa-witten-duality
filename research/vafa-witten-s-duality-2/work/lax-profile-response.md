# Dispersive profile response

Date: 2026-11-15. Status: evaluated Toeplitz-resolvent constituent with a positive-radius bound, awaiting independent review. Its matching to the physical one-box sector is completed in the linked response note; larger external sizes remain separate.

## Result

The first dispersion insertion in a classical Nazarov–Sklyanin transition resolvent has an explicit convergent rational-profile contour. An unbounded auxiliary diagonal operator becomes a summable Fourier derivative after the vacuum matrix element is taken. This supplies one analytic ingredient for the one-box connection; it is not an evaluation of that entire physical sector.

The [Nazarov–Sklyanin hierarchy](https://arxiv.org/html/1309.6464v2#S6) represents Jack observables using a bosonic Lax matrix. In the convention of [Mickler–Moll, equations (1.5)–(1.6) and Theorem 2.2](https://arxiv.org/html/2211.01586v2#S2), its auxiliary matrix has a diagonal term \(\overline\varepsilon D\), where \(D e_n=n e_n\), and Toeplitz creation and annihilation terms. The vacuum resolvent is the transition-measure transform of the anisotropic diagram. At the Schur point its inverse is the ordinary centered Maya profile, after the explicit sign and spectral-coordinate convention is fixed.

## Analytic symbol

Use the already evaluated classical current

\[
T(z;Q)=3z\partial_z\log\vartheta_Q(z),\qquad
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty.
\]

Fix a compact set of nonzero spectral arguments \(\kappa\). Choose an annulus around a small circle and then \(|Q|\) sufficiently small that \(|T(z;Q)|<|\kappa|\) uniformly on the annulus. Put

\[
F_\kappa(z)=\kappa+T(z;Q),\qquad
f_\kappa(z)=\log F_\kappa(z)=\sum_{n\in\mathbb Z}f_n z^n.
\]

The logarithm is fixed by expansion at \(T=0\). Write

\[
a_\kappa(z)=\exp\left(-\sum_{n\ge0}f_nz^n\right),\qquad
b_\kappa(z)=\exp\left(-\sum_{n<0}f_nz^n\right).
\tag{1}
\]

Thus \(a_\kappa b_\kappa=F_\kappa^{-1}\), with \(b_\kappa(\infty)=1\). Let \(\mathsf T(F)\) be the Toeplitz matrix with entry \(F_{i-j}\), \(i,j\ge0\), and set

\[
R_\kappa=\mathsf T(F_\kappa)^{-1}.
\]

All these operators can be taken on a weighted Hardy space associated to the chosen circle.

## Explicit dispersion derivative

For the classical deformation \(\mathsf L_\epsilon=\mathsf T(-T)+\epsilon D\), define its vacuum resolvent and inverse profile by

\[
G_\epsilon(\kappa)=\langle e_0,(\kappa-\mathsf L_\epsilon)^{-1}e_0\rangle,
\qquad \mathcal Y_\epsilon(\kappa)=G_\epsilon(\kappa)^{-1}.
\]

Only the derivative at \(\epsilon=0\) is needed; no global boundedness assertion for \(\mathsf L_\epsilon\) is made. Then

\[
\boxed{
\left.\partial_\epsilon\log\mathcal Y_\epsilon(\kappa)\right|_0
=\Psi(\kappa;Q)
=\operatorname{CT}_z
\frac{D_z\Pi_{>0}\log(\kappa+T(z;Q))}{\kappa+T(z;Q)}.
}
\tag{2}
\]

Equivalently,

\[
\Psi(\kappa;Q)=-\sum_{n>0}n\,(a_\kappa)_n(b_\kappa)_{-n}.
\tag{3}
\]

To prove this, Wiener–Hopf factorization gives

\[
R_\kappa=\mathsf T(a_\kappa)\mathsf T(b_\kappa),\quad
(R_\kappa)_{00}=e^{-f_0},\quad
(R_\kappa)_{0n}=e^{-f_0}(b_\kappa)_{-n},\quad
(R_\kappa)_{n0}=(a_\kappa)_n.
\]

The resolvent derivative is \(R_\kappa D R_\kappa\). Hence

\[
\left.\partial_\epsilon\log\mathcal Y_\epsilon\right|_0
=-\frac{(R_\kappa D R_\kappa)_{00}}{(R_\kappa)_{00}}
=-\sum_{n>0}n\,(a_\kappa)_n(b_\kappa)_{-n}.
\]

Finally \(D_za_\kappa=-a_\kappa D_z\Pi_{>0}f_\kappa\); taking a constant term proves (2). At zero dispersion, \(\mathcal Y_0=e^{f_0}\), exactly the classical profile of [the bulk calculation](classical-profile.md).

## Positive-radius bound

Take two circles of radii \(\rho_-<\rho_+\) inside the symbol annulus. Analyticity of the two factors gives constants \(M_a,M_b\), uniform for \(Q\) in a fixed sufficiently small disk and \(\kappa\) on its compact set, such that

\[
|(a_\kappa)_n|\le M_a\rho_+^{-n},\qquad
|(b_\kappa)_{-n}|\le M_b\rho_-^n.
\]

Consequently

\[
|\Psi(\kappa;Q)|
\le M_aM_b\frac{\rho_-/\rho_+}{(1-\rho_-/\rho_+)^2}.
\tag{4}
\]

This proves normal convergence of (3) and holomorphy in \(Q\). It also justifies the single \(D\) insertion even though \(D\) is unbounded on the full Hardy space. Every fixed finite product of profiles has first dispersion derivative obtained by the Leibniz rule and is holomorphic on the same disk. Contour residues with separated fixed spectral contours preserve this conclusion.

## Coherent trace interpretation

Suppose a scaled quantum Lax matrix is written after a coherent shift as

\[
\widehat{\mathsf L}_u
=\mathsf T(-T)+u^{-1}(\epsilon D+\widehat X),
\]

where \(\widehat X\) is linear in centered Heisenberg modes with a mass-independent Gaussian covariance. In the formal resolvent expansion, every word with one \(\widehat X\) has zero expectation. A nonzero Wick contraction uses at least two such factors and starts at \(u^{-2}\). Thus the coefficient of \(\epsilon/u\) in the logarithm of its normalized inverse vacuum resolvent is exactly (2). This coefficientwise statement also holds for fixed products of the commuting transition-profile observables.

The physical generic-shape trace additionally changes the coherent mean, the metric scale and the arguments of the relative Ext profile. Those changes must be inserted explicitly. In particular, the anisotropic Ext ratio may shift the addable-corner spectral argument by an extra multiple of the shape parameter. Identifying the dispersion term alone with the full quartic response would omit these terms.

The [one-box reduction](one-box-connection.md) retains the necessary boundary and oriented-hook contributions. The [one-box Lax response](one-box-lax-response.md) now supplies the exact generic-shape transition contour, the coherent-mean correction and argument shifts, and the ordinary-hook covariance needed for that physical sector. Together they prove convergence for every background with external size one. Formula (2) alone does not set the additional physical terms to zero, and the argument does not yet cover larger external sizes.
