# Connected determinant reduction

Date: 2026-11-15. Status: exact full-response quadratic reduction and determinant identities, awaiting independent review. The rank-three quadratic equation remains unproved. No coefficient comparison is used below.

## Complete response in one elliptic energy

The completed [rank-three convergence formula](rank-three-convergence.md) includes the equal-partition sector, both same-edge sectors, their regular class variation, and the sector with one transfer on each distinct edge. All of their covariance and rational-contact terms can be combined before attempting the remaining evaluation.

Use the old plus-profile coordinates for this combination:

\[
T(z)=3D_z\log\theta_Q(z),\quad
K_Q(x)=-D_x^2\log\theta_Q(x),\quad Q=q^3,
\]

\[
\mathcal Y_+(\kappa)
=\kappa\exp\operatorname{CT}_z\log(1+T(z)/\kappa).
\]

For \(b=1,2\), put \(a=3-b\) and

\[
R_b(\zeta)=
\frac{\mathcal Y_+(\zeta-b)\mathcal Y_+(\zeta+3)}
{\mathcal Y_+(\zeta)\mathcal Y_+(\zeta+a)},
\qquad
f_b(\zeta)=\log(1-q^bR_b(\zeta)).
\tag{1}
\]

Let \(G_j\) be the already evaluated hook sources,

\[
G_j(z)=-\operatorname{CT}_w
\log\left(1-\frac{T(z)+T(w)}j\right),\qquad G_\Sigma=G_1+G_2.
\]

Let \(z_\kappa\) be the principal root of \(\kappa+T(z_\kappa)=0\), with
\(z_\kappa\to\kappa/(\kappa+3)\) at \(Q=0\), and put
\(a_\kappa=(DT(z_\kappa))^{-1}\). Define the root-contour current by

\[
\langle\mathcal J,A\rangle
=\sum_{b=1}^2\operatorname{Res}_{\zeta=0}f_b(\zeta)
\left[
a_\zeta A(z_\zeta)
-a_{\zeta-b}A(z_{\zeta-b})
\right].
\tag{2}
\]

The elliptic bilinear form \(\mathcal B_Q^{\rm ell}\) pairs these root contours, or ordinary auxiliary densities, using \(K_Q(w/z)\). Its radial order is inherited from the physical endpoint contours; a contact contour is never merged with a translated copy without its residue.

The full response is exactly

\[
\boxed{
R_3(q)=
\sum_{b=1}^2\operatorname{Res}_{\zeta=0}X_b(\zeta)f_b(\zeta)
+\mathcal E_{\rm bg}(Q)
-\frac12\mathcal B_Q^{\rm ell}
\bigl(\mathcal J+2G_\Sigma,\mathcal J+2G_\Sigma\bigr),
}
\tag{3}
\]

where \(X_b(\zeta)=\Xi_{ab}^{\rm NS}(-\zeta)\), including its dispersion, coherent mean and explicit argument shifts. The connected hook/profile correction has already been absorbed in \(2G_\Sigma\), so \(X_b\) is \(\Xi\), not the further corrected \(\chi\). Using \(\chi\) again in (3) would double-count that correction.

The remaining scalar is explicit:

\[
\boxed{
\mathcal E_{\rm bg}(Q)
=-2\mathcal B_Q(G_\Sigma,G_3)
=\frac16\operatorname{CT}_{z,w}
A\log\bigl((1-A)(1-A/2)\bigr),
\quad A=T(z)+T(w).
}
\tag{4}
\]

The complete derivation and the Fourier normalization are in [the covariance assembly](covariance-assembly.md) and [the elliptic covariance identity](bergman-covariance.md). Equation (3) is a reduction of the entire geometric response, not only an isolated pole sector.

## Why the contact disappears

Write

\[
F_\kappa(z)=\frac1{\kappa+T(z)},\qquad
\mathcal C(\kappa,\lambda)
=\operatorname{CT}_{z,w}K_Q(w/z)F_\kappa(z)F_\lambda(w).
\]

The theta quasi-period and the ellipticity of \(K_Q\) give the exact Ward identity

\[
\boxed{
\Delta_3^\kappa\Delta_3^\lambda\mathcal C(\kappa,\lambda)
=a_\kappa a_\lambda K_Q(z_\lambda/z_\kappa)
-\frac1{(\kappa-\lambda)^2},
\quad
\Delta_3^\kappa H=H(\kappa+3)-H(\kappa).
}
\tag{5}
\]

The first contour enlargement crosses a root and a kernel double pole. The latter integrates to zero because it is a local primitive in \(T\). The second enlargement has a surviving double-pole residue equal to the negative Cauchy term in (5). This is the contact required by the original trace.

The four-profile charge of branch \(b\) is the finite difference of one endpoint dipole:

\[
F_{\zeta-b}+F_{\zeta+3}-F_\zeta-F_{\zeta+a}
=\Delta_3(F_\zeta-F_{\zeta-b}).
\tag{6}
\]

Applying (5) to two such dipoles produces an elliptic root pairing minus

\[
E_{bc}(v)=\frac1{v^2}-\frac1{(v-c)^2}
-\frac1{(v+b)^2}+\frac1{(v+b-c)^2}.
\tag{7}
\]

For \(b=c\), (7) is exactly the full same-edge rational kernel. For \((b,c)=(2,1)\), it is exactly the distinct-edge interaction \(H(v)\). Thus every rational endpoint quadratic cancels the Cauchy correction in (5). No independent rational contact term remains outside (3).

The corresponding prime-form primitive is fixed, including its diagonal normalization:

\[
\mathfrak e_Q(\kappa,\lambda)
=\frac{\theta_Q(z_\lambda/z_\kappa)}
{P(Q)^2\sqrt{z_\lambda/z_\kappa}\,(\kappa-\lambda)},
\]

\[
\partial_\kappa\partial_\lambda\log\mathfrak e_Q
=\Delta_3^\kappa\Delta_3^\lambda\mathcal C,
\qquad
\mathfrak e_Q(\kappa,\kappa)=-a_\kappa.
\tag{8}
\]

This supplies a precise elliptic prime form for the quadratic sector. It does not by itself evaluate the nonconstant root current in (2).

## Actual scalar determinant for the regular block

There is also an exact Fredholm determinant formulation before the full elliptic assembly. On an admissible annulus define

\[
S(f)=\sum_{n>0}n f_n f_{-n},\qquad
E(e^f)=\det[T(e^f)T(e^{-f})]=e^{S(f)}.
\tag{9}
\]

The analytic symbols used here satisfy the scalar strong Szegő hypotheses; see [Basor–Widom, equations (1) and (4)](https://arxiv.org/html/math/9909010). The Toeplitz operators are defined after rescaling the chosen contour to the unit circle.

The [dispersive-determinant calculation](dispersive-determinant.md) proves the full identity
\(\chi_{ab}=\partial_\zeta h_{ab}\), where \(h_{ab}=\log W_{ab}\) and \(W_{ab}\) is an explicit four-shift ratio of modified auxiliary determinants and classical profiles. Its modification retains the coherent mean, connected reflection covariance and the \(b=2\) explicit reflection shift.

Set

\[
k_{ab}=(\Pi_{>0}^\zeta-\Pi_{<0}^\zeta)h_{ab},\qquad
\Phi_{ab,x}=(1-x\mathcal R_{ab}^{\rm NS})e^{2k_{ab}}.
\]

Then the entire regular block, including its chain Cauchy contact, is

\[
\boxed{
\mathfrak R_{ab}^{\rm reg}(x,Q)
=-\frac12\log
\frac{E_\zeta(\Phi_{ab,x})}{E_\zeta(\Phi_{ab,0})}.
}
\tag{10}
\]

To check the factor, define the unhalved cross term
\(B(f,g)=S(f+g)-S(f)-S(g)\). Laurent multiplication gives
\(\operatorname{Res}fh'=B(f,k)\). Expanding
\(S(f+2k)-S(2k)=S(f)+2B(f,k)\) proves (10).

Formula (10) is an actual normalized scalar Fredholm determinant. It is not a quotient of Ext operators. It can be used with the separately allocated equal-partition, double-creation and distinct-edge contributions, or replaced by the fully combined formula (3). These are alternative exact allocations; adding their common terms together would repeat contributions.

## Spectral index and remaining factor

The intrinsic symbol is additive under the spectral period. It is not a scalar elliptic function with multiplicative monodromy. Its modified determinant therefore has a nontrivial contour index, which matters when trying to use the prime form in (8).

For the intrinsic symbol \(F_\kappa(w)=\kappa-\sigma_Q(w)\), the one-period enlargement crosses one zero \(\alpha\) and the pole \(\beta=Q^{-1}\). The exact intrinsic determinant cocycle is

\[
\frac{E_w(F_{\kappa+3})}{E_w(F_\kappa)}
=-\frac{3\beta}
{(\alpha-\beta)^2F'_\kappa(\alpha)}
\left[\frac{\nu_\kappa(\alpha)}{\nu_\kappa(\beta)}\right]^2,
\tag{11}
\]

with \(\nu_\kappa\) the exterior Wiener–Hopf factor. The mass-balanced four-shift ratio reduces to two copies of (11), but its exterior factors remain.

For the complete physical modification, the coherent multiplier
\((Qw;Q)_\infty^2\) turns the crossed pole into another zero. There are then two crossed zeros and a winding change of two. The corrected two-zero cocycle and its remaining reflection factor are proved in [the determinant note](dispersive-determinant.md), equations (26)–(27). Applying (11) unchanged to the physical modified symbol would lose both this index term and the connected reflection dressing.

The newer zero-pair formula in [the profile Ward note](profile-ward-equation.md) cancels the vacuum and thermal pole factors before taking the three-step spectral difference. It reduces the double image-pair sum to root-to-image boundary terms. This is a more economical form of the same remaining factor, but the cancellation against the full energy (3) has not yet been completed.

The physical specialization has an additional sheet issue: \(Q=q^3\), \(x_1=q\), and \(x_2=q^2\), so the profile branch scale \(Q^{1/2}=q^{3/2}\) lies between the two external scales. In the \(b=2\) critical equation, the root participating in \(z_\kappa=q^2z_{\kappa+2}\) can be an inner image of the inverse profile rather than its canonical outer branch. For example the branch near \(z_{\kappa+2}=-2\) gives \(z_\kappa\sim-2q^2\), while the canonical inverse root at the same \(\kappa\sim-3q/2\) is of order \(q\). Thus neither endpoint cycle can be replaced by a chosen principal critical zero in isolation.

The reflection \(\zeta\mapsto a-\zeta\) preserves the logarithmic symbol but sends the original zero-centered endpoint contour to the contour centered at \(a\). Relating these cycles requires the image-root and Wiener–Hopf factors, including the cuts crossed during their deformation. Their local reflection identity alone does not justify averaging the two cycles. This cycle normalization is retained in (2)–(3).

## Reflected one-body factor

In intrinsic coordinates let \(z_\kappa=z_*(\kappa)\), so \(T(z_\kappa)=\kappa\), and write
\(r_\kappa=\partial_\kappa\log z_\kappa\),
\(G_\kappa=\partial_\kappa\log\mathcal Y_{\rm NS}(\kappa)\).
The exact image-pair cancellation and reflection identity in [the profile Ward note](profile-ward-equation.md) give

\[
\Xi_{ab}(\zeta)
=B(\zeta+b)-B(\zeta)-\sum_{j=1}^b r_{\zeta+j},
\]

\[
B(\kappa)-B(3-\kappa)
=G_\kappa+(\kappa/3-1)r_\kappa,
\qquad z_{3-\kappa}=z_\kappa^{-1}.
\tag{12}
\]

The right side has the explicit prime-form primitive

\[
U(\kappa)
=\frac{\mathcal Y_{\rm NS}(\kappa)\theta_Q(z_\kappa)}{z_\kappa},
\qquad
\partial_\kappa\log U
=G_\kappa+(\kappa/3-1)r_\kappa.
\]

Indeed \(D\log\theta_Q(z_\kappa)=\kappa/3\). Substituting (12) and using
\(r_{3-\kappa}=r_\kappa\) proves the full reflected insertion identity

\[
\boxed{
\Xi_{ab}(\zeta)+\Xi_{ab}(a-\zeta)
=\partial_\zeta\log\mathcal P_b(\zeta),
\quad
\mathcal P_b(\zeta)
=\frac{U(\zeta+b)}
{U(\zeta)\,z_\zeta z_{\zeta+b}
\prod_{j=1}^{b-1}z_{\zeta+j}^{\,2}}.
}
\tag{13}
\]

The two physical branches satisfy

\[
\mathcal P_2(\zeta)=\mathcal P_1(\zeta)\mathcal P_1(\zeta+1).
\tag{14}
\]

This agrees with the one-step translation factorization of the endpoint quadratic kernels in the covariance assembly. Thus both the reflected linear insertion and the quadratic endpoint interaction factor through one elementary shift. Equation (13) is a local equality on the root branches; the distinction between the zero-centered cycle and its reflected \(a\)-centered cycle remains in force.

## Exact heat equation for the quadratic kernel

The Jacobi heat equation gives

\[
D_qT=(T-\tfrac32)DT+\tfrac32D^2T,
\qquad D_q=q\partial_q,\quad Q=q^3.
\]

Since \(K_Q=-DT/3\), it follows exactly that

\[
\boxed{
D_qK_Q(x)
=(T(x)-\tfrac32)D_xK_Q(x)
+\frac32D_x^2K_Q(x)-3K_Q(x)^2.
}
\tag{15}
\]

Thus differentiation of the quadratic term in (3) produces a transport term, a second derivative and a fully explicit coincident-square term. The source motion is also known from the inverse-root heat equation. Equation (12), together with the complete determinant correction in (10), is a concrete differential route to the evaluation; setting the coincident term to zero would omit the projective-connection contribution.

## Precise remaining evaluation

The convergence result normalizes \(J=P(q^3)^{-1}e^{-R_3}\). The desired quadratic is equivalent to

\[
R_3(q)=
-\log P(q^3)
-\log\left[
\frac{S(q)+\sqrt{S(q)^2-qW(q)^3/S(q)}}2
\right],
\tag{16}
\]

with the cusp branch of every logarithm and square root. The elliptic degree-three map and its marked critical value give the equivalent target in [the profile Ward equation](profile-ward-equation.md), equations (14)–(16).

Equations (3), (8), and (10) prove that the complete response has an elliptic prime-form energy and normalized determinant representation, with all contacts and background terms fixed. What remains is an evaluation of this particular energy or its heat derivative, including its marked critical point and scalar normalization. Identifying the spectral curve, recognizing the zero divisor of the logarithms, or quoting a bare Hurwitz tau-function does not establish (13). No equality in (13) is asserted here.
