# Elliptic covariance Ward identity

Date: 2026-11-15. Status: exact contour identity and quadratic assembly, awaiting independent review. The identity retains the Cauchy contact and converts the completed rank-three quadratic terms into one elliptic-kernel energy. It does not yet evaluate the remaining source or prove the proposed rank-three algebraic equation.

## Convention and root

Use the plus-profile convention of [the classical-profile calculation](classical-profile.md), with

\[
T(z)=3z\partial_z\log\vartheta_Q(z),\qquad
F_\kappa(z)=\frac1{\kappa+T(z)},\qquad
\mathcal C(\kappa,\lambda)
=\operatorname{CT}_{z,w}K_Q(w/z)F_\kappa(z)F_\lambda(w).
\tag{1}
\]

The kernel and quasi-period are

\[
K_Q(x)=-\bigl(x\partial_x\bigr)^2\log\vartheta_Q(x),\qquad
K_Q(Qx)=K_Q(x),\qquad T(Qz)=T(z)-3.
\tag{2}
\]

The series for \(K_Q\) is initially used in the chamber \(|Q|<|w/z|<1\); elsewhere (2) specifies its meromorphic continuation.

For \(\kappa\) in a compact set disjoint from \(0,-3\), let \(z_\kappa\) be the root of

\[
\kappa+T(z_\kappa)=0
\]

that deforms from \(z_\kappa=\kappa/(\kappa+3)\) at \(Q=0\). Set

\[
a_\kappa=\frac1{(DT)(z_\kappa)},\qquad
\partial_\kappa\log z_\kappa=-a_\kappa.
\tag{3}
\]

The root can be characterized by a one-period annulus. Choose a sufficiently small circle \(|z|=\rho\) on which \(|T(z)|<\min(|\kappa|,|\kappa+3|)\), then decrease \(|Q|\). The annulus between this circle and its \(Q^{-1}\)-dilate contains one pole of \(T\), and the inner and outer boundary values of \(\kappa+T\) have zero winding. Hence it contains exactly one zero, namely \(z_\kappa\). This gives the root branch required by the contour shift.

## Double finite difference

Define \(\Delta_3^\kappa H(\kappa)=H(\kappa+3)-H(\kappa)\). Then

\[
\boxed{
\Delta_3^\kappa\Delta_3^\lambda\mathcal C(\kappa,\lambda)
=a_\kappa a_\lambda K_Q(z_\lambda/z_\kappa)
-\frac1{(\kappa-\lambda)^2}.
}
\tag{4}
\]

The last term is part of the identity, not a removable choice of contour convention.

To prove (4), first use \(F_{\kappa+3}(z)=F_\kappa(z/Q)\). Shifting the \(z\)-contour through one period converts the difference in the first variable into the sum of two residues. The root gives

\[
a_\kappa\operatorname{CT}_w K_Q(w/z_\kappa)F_\lambda(w).
\]

The crossed kernel pole at \(z=w/Q\) gives

\[
\operatorname{CT}_wF_\lambda(w)D F_{\kappa+3}(w)=0.
\tag{5}
\]

Indeed its integrand is a function of \(T(w)\) times \(DT(w)\), with a local analytic primitive on the small auxiliary contour. This proves the one-slot relation

\[
\Delta_3^\kappa\mathcal C(\kappa,\lambda)
=a_\kappa\operatorname{CT}_wK_Q(w/z_\kappa)F_\lambda(w).
\tag{6}
\]

Now shift the \(w\)-contour through one period. Its root residue is the first term of (4). The kernel pole at \(w=z_\kappa\) contributes

\[
a_\kappa D F_\lambda(z_\kappa)
=-\frac{a_\kappa DT(z_\kappa)}{(\lambda-\kappa)^2}
=-\frac1{(\kappa-\lambda)^2},
\]

which proves the contact term. In logarithmic local coordinate the kernel has principal part \((\log(w/z_\kappa))^{-2}\), so this derivative residue has no extra simple-pole contribution. The calculation is initially made with distinct spectral variables and then continued meromorphically.

## Prime-form normalization

Let \(P(Q)=\prod_{n\ge1}(1-Q^n)\). A symmetric normalized primitive of (4) is

\[
\mathfrak e_Q(\kappa,\lambda)
=\frac{\vartheta_Q(z_\lambda/z_\kappa)}
{P(Q)^2\sqrt{z_\lambda/z_\kappa}\,(\kappa-\lambda)}.
\tag{7}
\]

The local square-root branch is immaterial to its mixed logarithmic derivative. Equations (2)–(3) give

\[
\boxed{
\Delta_3^\kappa\Delta_3^\lambda\mathcal C(\kappa,\lambda)
=\partial_\kappa\partial_\lambda\log\mathfrak e_Q(\kappa,\lambda).
}
\tag{8}
\]

Since \(\vartheta'_Q(1)=-P(Q)^2\), the regularized diagonal is

\[
\mathfrak e_Q(\kappa,\kappa)=-a_\kappa.
\tag{9}
\]

At \(Q=0\), (7) becomes \(3/\sqrt{\kappa\lambda(\kappa+3)(\lambda+3)}\), a product of one-variable factors. Its mixed logarithmic derivative is therefore zero, consistently with (1). This normalization follows from the contour derivation and does not discard a diagonal constant.

## Endpoint cancellation

For a color branch \(b\in\{1,2\}\), put \(a=3-b\), and use \(f_b\) from [the covariance assembly](covariance-assembly.md). Its four-profile charge is

\[
\nu_b(\zeta;z)
=F_{\zeta-b}(z)+F_{\zeta+3}(z)-F_\zeta(z)-F_{\zeta+a}(z)
=\Delta_3\bigl(F_\zeta-F_{\zeta-b}\bigr)(z).
\tag{10}
\]

Thus it is the finite difference of the endpoint dipole \(\mu_b(\zeta)=\delta_\zeta-\delta_{\zeta-b}\). Applying (4) to two such dipoles gives the elliptic root kernel minus

\[
E_{bc}(v)
=\frac1{v^2}-\frac1{(v-c)^2}-\frac1{(v+b)^2}
+\frac1{(v+b-c)^2},\qquad v=\zeta_2-\zeta_1.
\tag{11}
\]

For \(b=c\), this is

\[
E_{bb}(v)=\frac2{v^2}-\frac1{(v-b)^2}-\frac1{(v+b)^2}.
\]

For \((b,c)=(2,1)\), it is exactly

\[
E_{21}(v)=\frac1{v^2}+\frac1{(v+1)^2}
-\frac1{(v-1)^2}-\frac1{(v+2)^2}=H(v).
\]

These are all the rational endpoint kernels in the completed rank-three response. Their addition cancels the negative Cauchy term of (4), with the original nested endpoint contours retained. This includes the same-edge double contact coefficient and the asymmetric shifted interaction between distinct edges.

## One elliptic source

Define a root-contour current \(\mathcal J\) by its action on a meromorphic test function \(A\):

\[
\boxed{
\langle\mathcal J,A\rangle
=\sum_{b=1}^2\operatorname{Res}_{\zeta=0}f_b(\zeta)
\left[a_\zeta A(z_\zeta)-a_{\zeta-b}A(z_{\zeta-b})\right].
}
\tag{12}
\]

Pair this current, or an ordinary auxiliary contour density, with the same elliptic kernel \(K_Q(w/z)\). The resulting bilinear form is denoted by \(\mathcal B_Q^{\rm ell}\), with every contour order inherited from (4) and the original endpoint formulas.

The one-slot proof also applies with \(F_\lambda(w)\) replaced by any analytic function \(G(T(w))\): the crossed kernel residue still has the primitive used in (5). Consequently

\[
\mathcal B_Q(G,P_1+P_2)=\mathcal B_Q^{\rm ell}(G,\mathcal J)
\tag{13}
\]

for the hook sources \(G_j\). Together, (4), (10), and (11) give

\[
\mathcal B_Q(P,P)+\mathcal Q_{\rm endpoint}
=\mathcal B_Q^{\rm ell}(\mathcal J,\mathcal J).
\tag{14}
\]

The full rank-three response can therefore be written as one elliptic Gaussian energy:

\[
\boxed{
R_3(q)=\sum_{b=1}^2\operatorname{Res}_{\zeta=0}X_b(\zeta)f_b(\zeta)
+\mathcal E_{\rm bg}(q^3)
-\frac12\mathcal B_{q^3}^{\rm ell}
\bigl(\mathcal J+2G_\Sigma,\mathcal J+2G_\Sigma\bigr).
}
\tag{15}
\]

Here \(X_b=\Xi_{ab}^{\rm NS}(-\zeta)\) is the full coherent/dispersive insertion, and

\[
\mathcal E_{\rm bg}(Q)
=-2\mathcal B_Q(G_\Sigma,G_3)
=\frac16\operatorname{CT}_{z,w}
(T(z)+T(w))\log\bigl((1-T(z)-T(w))(1-(T(z)+T(w))/2)\bigr)
\]

is the residual scalar proved in the covariance assembly. Formula (15) keeps it explicitly. No independent rational endpoint quadratic remains outside the elliptic energy.

The finite-difference Ward identity, its Cauchy contact, and the source reduction (15) are exact consequences of the established contour formulas. Further evaluation of the root current, the remaining linear insertion, and the scalar background term is required before drawing an algebraic or modular conclusion for the rank-three series.
