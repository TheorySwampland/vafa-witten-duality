# Rank-three quadratic identity

Date: 2026-11-15. Status: completed geometric and classical-period proof, awaiting independent review. This determines the missing cohomological rank-three vertical universal function. It does not prove the full revised Vafa–Witten statement.

## Theorem

Let \(J=\overline B_3^{-1}=P(q^3)^{-1}e^{-R_3}\) be the actual zero-color-flux blowup ratio, with the order of specialization fixed in [the original rank-three construction](../../vafa-witten-s-duality/work/rank-three-route.md). Put

\[
P(q)=\prod_{n\ge1}(1-q^n),\qquad
a(q)=\Theta_{A_2,0}(q),\qquad
S(q)=\frac{a(q)}{P(q)^3},\qquad
W(q)=\frac{3P(q^3)^3}{P(q)^4}.
\]

Then

\[
\boxed{
J(q)^2-S(q)J(q)+\frac{qW(q)^3}{4S(q)}=0,
\qquad J(0)=1.
}
\tag{1}
\]

These are identities of the geometrically defined formal series and of their analytic germs at the cusp. Their positive convergence radius was established separately in [the rank-three convergence theorem](rank-three-convergence.md).

## Geometric normalization

Write \(J_{\rm exc}\) for the actual exceptional color-degree contribution \((1,0,-1)\). The supplied blowup theorem gives the geometric sum

\[
J+J_{\rm exc}=S.
\tag{2}
\]

The [exceptional-cycle calculation](exceptional-cycle.md) proves, without identifying either term by analytic branch exchange,

\[
\boxed{
\frac{J_{\rm exc}}{J}
=\frac{27q}{4}P(q^3)^9\exp F_+(q).
}
\tag{3}
\]

Here \(F_+\) is the coefficient of \(u\) in the complete first shape response at the self-dual point. The proof uses the actual shifted framing of the exceptional charts, adjoint-mass reflection, and homogeneity. It also proves the needed polar bound: homogeneous blowup cocycles with poles only on the coordinate axes consist of \(C/(xz)\), \(D(1/x+1/z)\), and higher odd boundary terms; regularity of the actual exceptional contribution eliminates all the latter. At rank three the remaining polar coefficients are \(C=-9\log P(q^3)\) and \(D=-F_+\). The finite difference in the exceptional charts then gives (3), including its factor \(27q/4\).

Thus the previously missing common normalization is fixed by geometry once this first, classical period is evaluated. No genus-one determinant identification is required for this step.

## Classical period

Set \(Q=q^3\), \(\mathsf s(Q)=\sum_{n\ge1}\sigma_1(n)Q^n\), and

\[
T(z)=3D_z\log\vartheta_Q(z),\qquad D_z=z\partial_z.
\]

Let \(z(\kappa)\) be the intrinsic inverse branch \(T(z(\kappa))=\kappa\), and write

\[
v(\kappa)=(D_zT)(z(\kappa)),\qquad
X_b(\kappa)=q^b\frac{z(\kappa+b)}{z(\kappa)},\quad b=1,2.
\]

The completed first-response formula is

\[
F_+=-\sum_{b=1}^2\operatorname{Res}_{\kappa=0}\operatorname{Li}_2(X_b)
-2U_1(Q)-2U_2(Q)-3\log P(Q),
\tag{4}
\]

where \(U_j\) are the evaluated ordinary-hook means. Its exact evaluation is

\[
\boxed{
F_+(q)=-\log\left(\frac{27y_+(q)}4\right)-9\log P(Q).
}
\tag{5}
\]

Here \(y_+\) is the nonvanishing critical value, with \(y_+(0)=4/27\), of the elliptic function

\[
y(w)=-w\frac{\vartheta_Q(qw)^3}{\vartheta_Q(w)^3}.
\]

The complete sign, contour and pole derivation is in [the classical-period proof](classical-period.md). The main identities are recorded next to make the mechanism explicit.

## Heat and cycle calculation

The theta heat equation gives

\[
D_qT=(T-3/2)D_zT+\frac32D_z^2T,
\qquad
D_q\log X_b=-\frac32\left[
\frac{D_z^2T}{D_zT}(z(\kappa+b))
-\frac{D_z^2T}{D_zT}(z(\kappa))\right].
\]

Put \(\rho(X)=X/(1-X)\),

\[
I_b=\operatorname{Res}_{\kappa=0}
\rho(X_b)\frac{(v(\kappa+b)-v(\kappa))^2}{v(\kappa)v(\kappa+b)},
\]

\[
V_j=\operatorname{CT}_{z,w}
\frac{(D_zT(z))^2}{j-T(z)-T(w)},\qquad V_\Sigma=V_1+V_2.
\]

Differentiating (4) and integrating by parts gives

\[
D_qF_+=\frac32(I_1+I_2)+3V_\Sigma+9\mathsf s(Q).
\tag{6}
\]

Take a neck circle with \(|q|^{3/2}\ll\eta\ll|q|\). Across the central inverse cut, \(z(\kappa)\) exchanges with \(Qz(\kappa+3)\). Since \(\rho(X^{-1})=-1-\rho(X)\), complementary cut welding and reflection give

\[
I_1^{\rm neck}+I_2^{\rm neck}
=-\operatorname{Res}_{\kappa=0}
\frac{(v(\kappa+1)-v(\kappa))^2}{v(\kappa)v(\kappa+1)}.
\tag{7}
\]

This fixes the sum of the classical activities. The different, unresolved common-mode issue for the earlier logarithmic genus-one cycle calculation is not used here.

There is exactly one zero of \(1-X_1\) between the neck and the original endpoint circle, and no zero of \(1-X_2\). The marked-annulus argument in [the spectral Ward note](profile-ward-equation.md) proves this by winding, with the uniform asymptotics \(\mathcal R_{2,1}^{\rm NS}\sim3/(2\kappa)\), \(\mathcal R_{1,2}^{\rm NS}\sim6/\kappa\). It selects the actual nonvanishing critical branch of \(y\). If \(w_+\) is its elliptic point, put

\[
\Delta v=D_zT(qw_+)-D_zT(w_+).
\]

The crossed activity residue is \(-\Delta v\), and the critical-value heat identity is

\[
D_q\log y_+=1+\frac32\Delta v.
\tag{8}
\]

## Ordinary-hook residue

The remaining NO identity is

\[
\boxed{
\operatorname{Res}_{\kappa=0}
\frac{(v(\kappa+1)-v(\kappa))^2}{v(\kappa)v(\kappa+1)}
=2V_\Sigma+\frac23-12\mathsf s(Q).
}
\tag{9}
\]

One direct proof uses a single period enlargement in
\((D_wT(w))^2/[T(w)-T(z)-j]\). Its crossed inverse root contributes \(\operatorname{CT}_z v(T(z)+j)\). The crossed theta pole has, with \(w=e^t\),

\[
T(e^t)=\frac3t+\frac32+\frac{E_2(Q)}4t+O(t^3),
\]

\[
\operatorname{Res}_{t=0}
\frac{(D_wT)^2}{T-\xi}\,dt
=\frac{(\xi-3/2)^2}{3}-\frac34E_2(Q).
\]

Using \(\operatorname{CT}T^2=-18\mathsf s(Q)\) and \(E_2(Q)=1-24\mathsf s(Q)\), the averaged pole is \(j^2/3-j+12\mathsf s(Q)\). The period difference on the other side is \(V_j+V_{3-j}\). Together with \(\partial_\kappa\log z=1/v\), this proves (9) for \(j=1\), equivalently \(j=2\).

Substituting (7)–(9), including the single crossed critical residue, into (6) yields

\[
D_qF_+=27\mathsf s(Q)-1-\frac32\Delta v
=27\mathsf s(Q)-D_q\log y_+.
\]

The cusp values \(F_+(0)=0\), \(y_+(0)=4/27\) prove (5). This argument uses all-order contour identities and the actual marked branch, not a finite coefficient comparison.

## Tate algebra and conclusion

The exact spectral model in [the Ward note](profile-ward-equation.md) is

\[
y^2+Axy+qy=x^3,
\qquad
A^3=\frac{a(q)^3P(q)^3}{P(Q)^9}.
\]

Its nonzero critical values satisfy

\[
(y_++q)^2=\frac{4A^3}{27}y_+.
\]

Equations (3) and (5) identify the actual exceptional ratio as \(r=q/y_+\). Thus (2) gives

\[
J=\frac{S}{1+r},\qquad
\frac{r}{(1+r)^2}=\frac{27q}{4A^3}.
\]

Consequently

\[
J(S-J)=\frac{S^2r}{(1+r)^2}
=\frac{qW^3}{4S},
\]

which proves (1), with the cusp branch fixed by \(r(0)=0\). Equivalently the already convergent finite part now has the closed value

\[
\boxed{
R_3=\frac13\log(1+r)+\frac23\log(1-r),\qquad r=q/y_+.
}
\tag{10}
\]

## Scope

The proof uses the actual two geometric blowup contributions to fix the normalization. It bypasses the direct marked genus-one determinant evaluation retained in [the cycle diagnostic](marked-cycle-response.md); that alternative route is not being declared complete.

Equation (1) supplies the missing rank-three cohomological vertical universal identity. Complementary Seiberg–Witten basic-class pairing makes full vertical expressions symmetric in the two roots, so the branch-independent continuation argument in the original rank-three note applies. Individual algebraic roots are not thereby asserted to be globally single-valued meromorphic functions. Horizontal invariants, twisted comparison, and the all-prime universal statement remain separate requirements.
