# Uniform ordered-chain response

Date: 2026-11-15. Status: exact resummation and uniform analytic bound for ordered Cauchy chains, awaiting independent review. The completed physical shuffle matching is recorded separately.

## Result

An arbitrary number of ordered Cauchy integrations can be summed before estimating. Their common-symbol series is a dilogarithm, their single profile variation is a logarithm, and their first shift variation is a quadratic Fourier expression. All three are holomorphic in a common disk independent of the chain length. This avoids shrinking the separation between successively nested contours as the length increases.

## Ordered chain

Let \(R(z)\) be holomorphic on an annulus containing a circle \(\Gamma\) around zero. For each fixed \(S\ge1\), take descending nested circles in that annulus and define

\[
\Lambda_S(\epsilon;R)
=\operatorname{Res}_{z_1}\cdots\operatorname{Res}_{z_S}
\frac{\prod_{i=1}^S R(z_i)}
{\prod_{i=1}^{S-1}(z_i-z_{i+1}+\epsilon)},
\qquad |z_1|>\cdots>|z_S|.
\tag{1}
\]

The residue notation includes \(dz_i/(2\pi i)\). The shift is first expanded at \(\epsilon=0\), with the displayed order fixed. The empty denominator gives \(\Lambda_1=\operatorname{Res}R\).

Let \(P_-\) project a Laurent series onto its strictly negative powers. The single Cauchy integration is

\[
\mathcal C_\epsilon h(z)
=P_-h(z+\epsilon),\qquad
\mathcal C_0=P_-,\quad
\mathcal C'_0=\partial_z P_-.
\]

Thus all integrals in (1) are compositions of the same Hardy projection and multiplication by \(R\). No norm estimate uses the separate radii of the \(S\) original contours.

## Common-symbol sum

Put

\[
\mathcal F(x,\epsilon;R)
=\sum_{S\ge1}\frac{x^S}{S}\Lambda_S(\epsilon;R),
\qquad f(x,z)=\log(1-xR(z)).
\]

Then

\[
\boxed{
\mathcal F(x,0;R)
=\operatorname{Res}_z\operatorname{Li}_2(xR(z)).
}
\tag{2}
\]

In particular \(\Lambda_S(0;R)=S^{-1}\operatorname{Res}R^S\).

For a proof define \(B_\epsilon=1+x\mathcal C_\epsilon(RB_\epsilon)\). Coefficientwise,

\[
x\partial_x\mathcal F
=x\operatorname{Res}(RB_\epsilon)
=\operatorname{Res}B_\epsilon,
\tag{3}
\]

since a translation does not change the residue of a Laurent series. At zero shift, Wiener–Hopf factorization gives

\[
B_0=e^{-P_-f}.
\]

Indeed, \((1-xR)B_0=e^{P_+f}\) has no negative powers. Since products of two strictly negative Laurent series have no \(z^{-1}\) term, \(\operatorname{Res}B_0=-\operatorname{Res}f\). Integration of (3) in \(x\), with zero constant term, proves (2).

## Profile insertion

Let \(R\) vary as \(R\exp(\tau\chi)\), where \(\chi\) is holomorphic on the same annulus. Differentiating (2) gives

\[
\boxed{
\sum_{S\ge1}\frac{x^S}{S}
\operatorname{Res}_{z_1,\ldots,z_S}
\frac{\prod_iR(z_i)\sum_i\chi(z_i)}
{\prod_{i<S}(z_i-z_{i+1})}
=-\operatorname{Res}_z\chi(z)\log(1-xR(z)).
}
\tag{4}
\]

The inserted sum includes every position in the chain. Formula (4) is therefore suitable for a profile derivative or a connected hook/profile correction that is additive over the added contents.

## Shift insertion

The first shift variation is

\[
\boxed{
\left.\partial_\epsilon\mathcal F(x,\epsilon;R)\right|_0
=\frac12\operatorname{Res}_z f\,\partial_zP_-f
=-\frac12\sum_{n>0}n f_n f_{-n}.
}
\tag{5}
\]

Equivalently, on two descending circles,

\[
\left.\partial_\epsilon\mathcal F\right|_0
=-\frac12\operatorname{Res}_{z_1}\operatorname{Res}_{z_2}
\frac{\log(1-xR(z_1))\log(1-xR(z_2))}{(z_1-z_2)^2}.
\tag{6}
\]

To prove (5), put \(B=B_0\), \(b=\partial_\epsilon B_\epsilon|_0\), \(f_-=P_-f\), and \(F=1-xR\). Differentiating the equation for \(B_\epsilon\) gives

\[
b=B'+xP_-(Rb),\qquad P_-(Fb)=B'.
\]

Factor \(F=A_+A_-\), with \(A_+=e^{P_+f}\), \(A_-=e^{f_-}\), and \(B=A_-^{-1}\). Since \(b\) is strictly negative, multiplication by \(A_-\) preserves that property. The triangular inverse of multiplication by \(A_+\), followed by \(P_-\), gives

\[
b=-B P_-\bigl(F^{-1}f'_ -\bigr),
\qquad
\operatorname{Res}b=-\operatorname{Res}F^{-1}f'_-.
\tag{7}
\]

The second identity again uses that two strictly negative factors cannot contribute a residue. Since \(F^{-1}=1-x\partial_xf\) and the residue of a derivative is zero, (3) and (7) imply

\[
\partial_x\left.\partial_\epsilon\mathcal F\right|_0
=\operatorname{Res}(\partial_xf)f'_-.
\]

For this particular \(f=\log(1-xR)\), \(\operatorname{Res}(\partial_xf)\partial_zf=0\): the integrand is a derivative of a power series in \(R\). Integration by parts then shows that the right side is
\(\tfrac12\partial_x\operatorname{Res}f f'_-\). Both sides vanish at \(x=0\), proving (5). The Fourier series and double residue in (5)–(6) are the same elementary Cauchy-kernel expansion. In particular, its diagonal contact is retained.

## Uniform bound

Suppose \(R(z;Q)\) and \(\chi(z;Q)\) are holomorphic on a fixed annulus and a fixed disk \(|Q|<Q_0\), with uniform bounds there. Choose a smaller closed annulus and \(x_0>0\) so

\[
|xR(z;Q)|\le c<1
\]

uniformly for \(|x|\le x_0\), \(|Q|\le Q_1<Q_0\). The logarithm in (4)–(6) is then uniformly holomorphic. On two circles \(\rho_-<\rho_+\), its Fourier coefficients obey

\[
|f_n|\le M\rho_+^{-n},\qquad
|f_{-n}|\le M\rho_-^n.
\]

Hence

\[
\sum_{n>0}n|f_nf_{-n}|
\le M^2\frac{\rho_-/\rho_+}{(1-\rho_-/\rho_+)^2}.
\tag{8}
\]

Equations (4)–(6) therefore converge normally on a common bidisk in \((x,Q)\). Their coefficients satisfy \(|[x^S Q^N]|\le C A^S B^N\), with constants independent of \(S,N\). This is a uniform external-size estimate, rather than a separate radius for each fixed size. The substitutions \(x=q^b\), \(Q=q^3\), \(b=1,2\), preserve a positive convergence radius.

## Physical matching boundary

The common symbol is the intrinsic ratio \(R=\mathcal R_{ab}^{\rm NS}\), and the additive insertion is the complete first profile/measure response \(\chi=\Xi_{ab}-2\mathcal D_<^{\rm NS}\) from [the two-box result](two-box-lax-response.md). The regular physical current has the inherited descending chain contour with displacement \(+\delta/u\), as established in [the shuffle transition](shuffle-transition.md), equation (10). Its connected finite part is therefore the sum of (4) and (6). The pair factors are expanded only after the sourced normal-order contour has been deformed coefficientwise with all finite contact poles retained. Pointwise symmetrization at the self-dual parameter would lose the current.

The exact all-size Ext factorization and current normalization belong to [the shuffle transition](shuffle-transition.md). The present note proves the analytic resummation independently of that physical identification. Their combination and the full connected-sector allocation are stated in [the rank-three convergence theorem](rank-three-convergence.md).
