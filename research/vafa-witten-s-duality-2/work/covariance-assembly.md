# Rank-three covariance assembly

Date: 2026-11-15. Status: exact algebraic assembly of the completed contour formulas, awaiting independent review. This identifies their Gaussian quadratic source and the residual scalar term. It does not by itself prove the proposed quadratic identity for the rank-three series.

## Thermal source

Use the original profile convention of [the classical-profile calculation](classical-profile.md), put \(Q=q^3\), and let \(T(z)=3z\partial_z\log\vartheta_Q(z)\). For \(b=1,2\), put \(a=3-b\) and

\[
\mathcal R_b(\zeta)=\frac{\mathcal Y(\zeta-b)\mathcal Y(\zeta+3)}
{\mathcal Y(\zeta)\mathcal Y(\zeta+a)},\qquad
f_b(\zeta)=\log(1-q^b\mathcal R_b(\zeta)).
\]

Let \(\boldsymbol c_b=(-b,3,0,a)\) and \(\boldsymbol\varepsilon=(1,1,-1,-1)\). Define the auxiliary source

\[
P_b(z)=\operatorname{Res}_{\zeta=0}
f_b(\zeta)\sum_{i=1}^4
\frac{\varepsilon_i}{\zeta+c_{b,i}+T(z)},\qquad P=P_1+P_2.
\tag{1}
\]

The hook sources are

\[
G_j(z)=-\operatorname{CT}_v
\log\left(1-\frac{T(z)+T(v)}j\right),\qquad
G_\Sigma=G_1+G_2.
\]

Write

\[
\mathcal B_Q(F,G)=\operatorname{CT}_{z,w}K_Q(w/z)F(z)G(w),
\]

\[
K_Q(x)=\sum_{n>0}n\left(\frac{x^n}{1-Q^n}
+\frac{Q^nx^{-n}}{1-Q^n}\right).
\tag{2}
\]

All source functions in (1) are analytic functions of the single scalar \(T(z)\) on sufficiently small fixed auxiliary circles. The same holds for every \(G_j\). The usual nested chamber is \(|Q|<|w/z|<1\).

## Symmetry and square

For arbitrary Laurent functions the ordered bilinear form (2) need not be symmetric. Its antisymmetric part is

\[
\mathcal B_Q(F,G)-\mathcal B_Q(G,F)
=-\operatorname{CT}_z F(z)D G(z),\qquad D=z\partial_z.
\tag{3}
\]

For the present sources \(F=F_0(T)\), \(G=G_0(T)\), the right side is the constant term of a total derivative and vanishes. Thus symmetry is justified on this source space, rather than assumed for arbitrary insertions.

The covariance terms in [the completed rank-three assembly](rank-three-convergence.md) have the following exact allocation:

* Both same-edge profile covariances give \(-\tfrac12\mathcal B_Q(P_b,P_b)\).
* The two-distinct-edge covariance gives \(-\mathcal B_Q(P_2,P_1)\).
* The reflection-normalization insertion gives \(-2\mathcal B_Q(G_\Sigma,P_b)\) for each branch.
* The equal-partition sector gives \(-2\mathcal B_Q(G_\Sigma,G_\Sigma+G_3)\).

The reflection sign is sensitive to the profile convention. In intrinsic coordinates the term is \(+2\operatorname{Res}_\zeta\mathcal D_<^{\rm NS}f_b^{\rm NS}\). Since \(f_b^{\rm NS}(\zeta)=f_b(-\zeta)\) and \(\mathcal D_<^{\rm NS}(\zeta)=\mathcal D_<^{\rm old}(-\zeta)\), changing coordinates introduces a negative residue and gives the sign displayed above.

Set

\[
\boxed{\mathcal S=P_1+P_2+2G_\Sigma.}
\tag{4}
\]

Adding the four allocations and using (3) gives

\[
\boxed{
R_3^{\rm thermal}
=-\frac12\mathcal B_Q(\mathcal S,\mathcal S)
-2\mathcal B_Q(G_\Sigma,G_3).
}
\tag{5}
\]

This completes the square without omitting the rank-one mass covariance.

If \(\mathcal S(z)=\sum_n\mathcal S_nz^n\), the square is the thermal Szegő quadratic form

\[
\boxed{
\mathcal B_Q(\mathcal S,\mathcal S)
=\sum_{n>0}n\frac{1+Q^n}{1-Q^n}
\mathcal S_n\mathcal S_{-n}.
}
\tag{6}
\]

The zero mode has no effect. On the fixed annuli used in the convergence proof, this Fourier series converges normally for sufficiently small \(q\).

## Residual scalar

The last term in (5) can be evaluated without a covariance kernel. Temporarily let the NO mass be \(ru\), keep the test mass \(j\) fixed, and let \(U_j(Q;r)\) be the leading hook-resolvent symbol from [the diagonal response](diagonal-response.md). Differentiating the normalized measure gives

\[
\partial_rU_j=2\mathcal B_Q(G_j,G_r).
\tag{7}
\]

Indeed, its logarithmic density derivative is \(2u^2S_r\), and the connected covariance of \(S_j,S_r\) starts at \(u^{-2}\). The symbol \(U_j\) is homogeneous of degree one in the joint variables \((j,r)\). Hence, at \(r=3\),

\[
-2\mathcal B_Q(G_\Sigma,G_3)
=-\frac13\sum_{j=1}^2(U_j-j\partial_jU_j).
\]

Equivalently, putting \(A=T(z)+T(w)\),

\[
\boxed{
\mathcal E_{\rm bg}(Q):=-2\mathcal B_Q(G_\Sigma,G_3)
=\frac16\operatorname{CT}_{z,w}
A\log\bigl((1-A)(1-A/2)\bigr).
}
\tag{8}
\]

The logarithm is the convergent branch expanded at \(A=0\). This is an explicit scalar background correction, not an omitted square term.

## Endpoint kernel

The remaining rational quadratic terms also have one source after translation. Put

\[
k(v)=\frac2{v^2}-\frac1{(v-1)^2}-\frac1{(v+1)^2},
\]

\[
H(v)=\frac1{v^2}+\frac1{(v+1)^2}
-\frac1{(v-1)^2}-\frac1{(v+2)^2}.
\]

The two-branch endpoint kernel matrix, in the order \((b=2,b=1)\), is

\[
\mathsf E(v)=
\begin{pmatrix}
\displaystyle\frac2{v^2}-\frac1{(v-2)^2}-\frac1{(v+2)^2}&H(v)\\[5pt]
H(-v)&k(v)
\end{pmatrix}.
\tag{9}
\]

The identities

\[
H(v)=k(v)+k(v+1),\qquad
\mathsf E_{22}(v)=2k(v)+k(v-1)+k(v+1)
\tag{10}
\]

factor this matrix through the scalar kernel \(k\). More explicitly, let \(\iota_c f\) be the contour current obtained by translating the contour of \(f(\zeta)d\zeta\) by \(c\), and set

\[
\boxed{\mathcal F=\iota_0 f_1+\iota_0 f_2+\iota_{-1}f_2.}
\tag{11}
\]

Its \(k\)-quadratic form is exactly

\[
\mathcal Q_k(\mathcal F,\mathcal F)
=\sum_{b,c\in\{2,1\}}\oint\!\oint
f_b(\zeta_1)\mathsf E_{bc}(\zeta_2-\zeta_1)
f_c(\zeta_2)\,\frac{d\zeta_1d\zeta_2}{(2\pi i)^2}.
\tag{12}
\]

Every contour in (11) retains the nesting inherited from its corresponding term in the original assembly. In particular, the \(b=2\) contour is inside the \(b=1\) contour in the mixed term. Translating a contour is an exact change of variables; merging the translated copies or reversing the contact order without its residue correction is not justified by (10).

## Full algebraic allocation

Let \(X_b(\zeta)=\Xi_{ab}^{\rm NS}(-\zeta)\), with \(\Xi\) exactly as in the one-box response. Combining (5), (8), and (12) with the noncovariance linear insertion gives the complete contour assembly

\[
\boxed{
R_3(q)=\sum_{b=1}^2\operatorname{Res}_{\zeta=0}X_b(\zeta)f_b(\zeta)
+\mathcal E_{\rm bg}(q^3)
-\frac12\left[
\mathcal B_{q^3}(\mathcal S,\mathcal S)
+\mathcal Q_k(\mathcal F,\mathcal F)
\right].
}
\tag{13}
\]

Thus all explicitly thermal covariances and all rational endpoint quadratics form one Gaussian quadratic functional on the direct-sum source \((\mathcal S,\mathcal F)\). The first term still contains the evaluated coherent and dispersive response, and (8) is its explicit scalar companion. Turning this representation into an elliptic determinant or the proposed rank-three quadratic requires an additional identity; (13) does not assume one.

The subsequent [elliptic covariance Ward identity](bergman-covariance.md) supplies that next exact reduction: its Cauchy contact cancels the entire matrix (9), and the hook cross terms transform by the one-slot identity. Its equation (15) replaces the direct-sum quadratic in (13) by one elliptic-kernel energy with source \(\mathcal J+2G_\Sigma\). The algebraic identity for the resulting series still requires evaluating that energy and the remaining scalar and linear terms.
