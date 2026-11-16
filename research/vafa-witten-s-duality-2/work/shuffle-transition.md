# Dressed Heisenberg shuffle contour

Date: 2026-11-15. Status: exact all-size regular-current contour, first-jet reduction and uniformly convergent connected response, awaiting independent review. The analytic resummation is proved in the linked chain note.

## Result

The generic regular insertion with external creation current \(p_S/S\) has one ordered \(S\)-variable contour over intrinsic Jack transition profiles. Its short-distance kernel is the Heisenberg shuffle kernel, rather than a sum over legal box-addition paths with a guessed factorial. Consequently disconnected skew configurations and the contacts introduced by basis variation are included by the operator formula.

The regular Ext dressing factorizes into one-body transition profiles and pair factors at nonzero masses. After the prescribed contour is deformed coefficientwise to separated scaled circles, the complete chain has overall mass degree one, independently of \(S\). Its first shape finite part therefore involves the first intrinsic profile jet and one differentiated chain edge. Pair corrections start two orders lower. The reflection correction must first be written as a covariance; the same conclusion then holds for that connected term.

## Source and convention

The primary source is [Neguţ, *Exts and the AGT relations*, arXiv:1510.05482v2](https://arxiv.org/html/1510.05482v2). Equation (2.30) gives the positive Heisenberg shuffle element

\[
\widetilde B_S
=\operatorname{Sym}\left[
\frac{\prod_{i<j}\zeta(\chi_i-\chi_j)}
{\prod_{i=1}^{S-1}(\chi_{i+1}-\chi_i+t)}\right],
\quad
\zeta(x)=\frac{(x+t_1)(x+t_2)}{x(x+t)},\quad t=t_1+t_2.
\tag{1}
\]

Theorem 3.7 specifies the shuffle action, Proposition 3.19 its fixed-point matrix coefficients, and Proposition 3.48 gives the ordered pushforward integral used below. These are statements about arbitrary external size, not merely the first Pieri generator.

Use the parameters and contents of [the one-box response](one-box-lax-response.md):

\[
\alpha=1-\delta,\quad
t_1=-\alpha,\quad t_2=1,\quad t=\delta,\quad
\chi_s=-c_s,
\]

\[
c_s=\alpha(j-1)-(i-1),\qquad
I_\delta(d)=\frac{(d-\alpha)(d+1)}{d(d+\delta)}=\zeta(d).
\tag{2}
\]

All operators are after the same fixed degree rescaling as in [the regular variation](regular-variation.md). In the physical integral-Jack basis the pure zero-Ext operator is \(\exp[-\delta C/\alpha]\), with \(C=\sum_{S>0}p_S/S\). The source's positive Heisenberg generator acts as multiplication by \(p_S\). The source uses localized fixed-point vectors \(|\lambda\rangle=J_\lambda/\Delta_\lambda\), where \(\Delta_\lambda=N^{(\delta)}_{\lambda\lambda}(0)\); this basis normalization is included in the passage to the lowering pushforward.

One can fix the normalization in every degree at once, rather than extrapolating from degree one. Comparison of the source's Ext character (3.52)–(3.53) with the present convention identifies its rank-one creation vertex \(A_t\), at \(t=\delta\), with matrix \(N_{\mu\lambda}(0)/\Delta_\lambda\) in the localized basis. Corollary 1.15 writes this vertex as \(\exp[-(\delta/\alpha)\sum_{S>0}B_{-S}/S]\). Conjugating by the diagonal Euler normalization gives the proven Carlsson–Okounkov creation vertex \(\exp[-(\delta/\alpha)\sum_{S>0}p_S/S]\) in the integral-Jack basis. Taking the formal logarithm and comparing homogeneous degrees identifies \(B_{-S}=p_S\) for every \(S\).

## Content factorization

Let \(\lambda\subseteq\mu\), \(S=|\mu|-|\lambda|\), and let \(c_1,\ldots,c_S\) be the anisotropic contents of the added cells. Define

\[
A_{\mu\lambda}(t)
=\frac{N^{(\delta)}_{\mu\lambda}(t)}{N^{(\delta)}_{\lambda\lambda}(t)},
\qquad
\mathcal I_Z(t)=\prod_{i,j=1}^{S}I_\delta(t+c_i-c_j).
\]

Then the exact identities are

\[
\boxed{
A_{\mu\lambda}(t)=\prod_{i=1}^{S}
\bigl[-Y_\lambda^{(\delta)}(c_i-\delta-t)\bigr],
}
\tag{3}
\]

\[
\boxed{
\frac{N^{(\delta)}_{\mu\mu}(t)}{N^{(\delta)}_{\lambda\lambda}(t)}
=(-1)^S A_{\mu\lambda}(t)A_{\mu\lambda}(-\delta-t)
\mathcal I_Z(t).
}
\tag{4}
\]

Equation (3) follows from linearity of the Ext character in its first tautological argument, or by iterating its first-argument box variation while keeping the second partition fixed. The one-cell multiplier is the proven [anisotropic box ratio](anisotropic-box-ratio.md). Changing both tautological arguments adds the bilinear cross term; each ordered pair of new cells contributes \(I_\delta(t+c_i-c_j)\), proving (4). The relevant Ext character is also explicit in the source, equation (3.52).

The factors in (3) may individually have zeros or poles when the added cells are not initial addable corners. The identity concerns the combined rational function. Similarly, at \(t=0\), (4) is evaluated by its common rational limit, not by assigning separate values to \(I_\delta(0)\) and \(A(-\delta)\).

## Regular fused dressing

Let \(H_{\lambda\mu}(\delta)\) be the physical regular matrix from the block trace:

\[
H_{\lambda\mu}
=\frac{\Delta_\mu W_{\lambda^a\mu^b}}{N^{(\delta)}_{\mu\lambda}(0)},
\qquad a+b=3.
\tag{5}
\]

Its diagonal is \(G_{3,\lambda}\). Define the one-body factors

\[
\mathcal R_{b,\lambda}(z)
=\frac{Y_\lambda(z+bu-\delta)Y_\lambda(z-3u)}
{Y_\lambda(z)Y_\lambda(z-au-\delta)}J_{b,\lambda}(z),
\tag{6}
\]

\[
J_{1,\lambda}=1,\qquad
J_{2,\lambda}(z)
=\frac{Y_\lambda(z-2u)Y_\lambda(z+u-\delta)}
{Y_\lambda(z-2u-\delta)Y_\lambda(z+u)},
\]

where every \(Y\) has the same anisotropy \(\delta\). Put

\[
k_1=I_\delta(-u),\qquad
k_2=\frac{I_\delta(-2u)I_\delta(-u)}{I_\delta(u)},
\tag{7}
\]

\[
P_1(d)=I_\delta(-u+d)I_\delta(-u-d),
\]

\[
P_2(d)=
\frac{I_\delta(-2u+d)I_\delta(-2u-d)
I_\delta(-u+d)I_\delta(-u-d)}
{I_\delta(u+d)I_\delta(u-d)}.
\tag{8}
\]

Using (3)–(4) in the generic color-block factorization gives

\[
\boxed{
\frac{H_{\lambda\mu}}{G_{3,\lambda}}
=k_b^S\prod_{i=1}^{S}
\bigl[Y_\lambda(c_i)\mathcal R_{b,\lambda}(c_i)\bigr]
\prod_{i<j}P_b(c_i-c_j).
}
\tag{9}
\]

The unshifted \(Y_\lambda\) in each bracket cancels the denominator in (6). Hence the regular dressing in (9) has only nonzero-mass profile shifts. This cancellation is useful when applying the pushforward to rational tautological classes.

For example, for \(b=1\) the relative block factor is

\[
\frac{G_{1,\mu}}{G_{1,\lambda}}
=\frac{R_{\mu\lambda}(-u)}{R_{\mu\lambda}(0)}.
\]

Multiplying by the cross-color factor \(A(0)A(3u-\delta)/(A(2u)A(u-\delta))\), then by \(R(0)/A(0)\) as required in (5), leaves

\[
(-1)^S\frac{A(-u)A(3u-\delta)}{A(2u)}\mathcal I_Z(-u),
\]

which is (9). The \(b=2\) case follows by the same cancellation with \(R(-2u)R(-u)/R(u)\), giving exactly (6)–(8).

## Ordered current contour

For a fixed source \(\lambda\), the complete external-size-\(S\) contraction is

\[
\mathcal T_{S,\lambda}(\delta,u)
=\frac1{G_{3,\lambda}}
\sum_{\mu\supseteq\lambda,\ |\mu|-|\lambda|=S}
H_{\lambda\mu}\left(\frac{p_S}{S}\right)_{\mu\lambda}.
\]

The source's lowering pushforward, its adjoint sign, and the change \(\chi_i=-z_i\) give

\[
\boxed{
\mathcal T_{S,\lambda}
=\frac{k_b^S}{S}
\oint_{\rm ord}
\frac{\displaystyle
\prod_{i=1}^{S}\mathcal R_{b,\lambda}(z_i)
\prod_{i<j}\frac{P_b(z_i-z_j)}{I_\delta(z_i-z_j)}}
{\displaystyle\prod_{i=1}^{S-1}(z_i-z_{i+1}+\delta)}
\prod_{i=1}^{S}\frac{dz_i}{2\pi i}.
}
\tag{10}
\]

The ordered operation is the lowering contour of source equations (3.49)–(3.50), expressed with positive finite-pole residues in the physical contents. Thus \(z_1\) is on the outer contour and \(z_S\) on the inner contour. The source's residue-at-infinity orientation, the change of contents, the lowering adjoint sign and the localized fixed-point normalization have all been absorbed into (10). At \(S=1\), it gives \(\mathcal T_{1,\lambda}=k_b\operatorname{Res}\mathcal R_{b,\lambda}\), so \(-\mathcal T_{1,\lambda}/\alpha\) is exactly \(K_{ab,\lambda}(\delta)\) of the one-box formula. This also fixes the orientation of (10).

For the structural derivation, Proposition 3.48 supplies one factor \(Y_\lambda(z_i)^{-1}\) for every lowering variable, the pair kernel \(I_\delta(z_i-z_j)^{-1}\), and the displayed open chain. Equation (9) cancels the inverse profiles. The same proposition is valid with classes pulled back from the source, so \(Y_\lambda\) is held fixed throughout. Rational mass-dependent classes are first expanded at large mass; each coefficient is a permissible tautological class. The resulting equality extends as a rational identity wherever both sides are defined.

No restriction to ribbon endpoints occurs in (10). At generic \(\delta\), multiplication by \(p_S\) has other skew shapes in its Jack expansion. They and their first shape derivatives are part of the contour.

## Coefficientwise contour deformation

Fix a common-partition degree and an external size \(S\). All diagram contents and all short shifts \(0,-\delta,\alpha,-1\) then lie in a bounded region independent of \(u\). Choose

\[
0<\rho_S<\cdots<\rho_1<\frac14.
\]

For sufficiently large \(|u|\), the ordered rectangles in (10) deform to \(|z_i|=\rho_i|u|\), with their order preserved. The larger circle encloses the poles obtained from the smaller variable by the bounded short shifts; the smaller circle excludes their opposite-order versions. Every nonzero-mass pole remains outside because the radii sum to less than the smallest nonzero mass shift. This is a coefficientwise deformation of the prescribed rational integral, not an interchange with the infinite background sum.

The rational dressing is interpreted by its large-mass expansion, so its mass poles are excluded during this deformation. Enclosing those poles would evaluate a different rational extension of the geometric pushforward.

One must retain the contour order. At the self-dual point the pointwise symmetrized shuffle expression may vanish for separated variables even when the Heisenberg operator does not. Permuting the variables also permutes their contact prescriptions, so that pointwise cancellation cannot be applied to (10).

## First mass jet

Set \(z_i=u\zeta_i\) on the scaled ordered circles. For each fixed \(S\),

\[
k_b^S=1+O(u^{-2}),\qquad
\frac{P_b(u(\zeta_i-\zeta_j))}{I_\delta(u(\zeta_i-\zeta_j))}
=1+O(u^{-2}).
\tag{11}
\]

Their first shape derivatives also have no \(u^{-1}\) term. The \(S\) endpoint differentials and the \(S-1\) chain denominators contribute \(u^S u^{-(S-1)}=u\). Hence the direct normalized first shape finite part of (10) needs only:

* The first \(u^{-1}\) intrinsic profile jet, evaluated in [the one-box Lax response](one-box-lax-response.md), applied by the product rule to the \(S\) identical one-body factors.
* The first chain variation
  \[
  \left.\partial_\delta
  \prod_{i=1}^{S-1}
  (\zeta_i-\zeta_{i+1}+\delta/u)^{-1}\right|_0
  =-\frac1u\sum_{j=1}^{S-1}
  \frac1{(\zeta_j-\zeta_{j+1})^2}
  \prod_{i\ne j}(\zeta_i-\zeta_{i+1})^{-1}.
  \]

The short-distance contacts are represented by the ordered Cauchy denominators in this limiting expression. They have not been removed by setting the pair kernel to its leading value on the separated contours.

The change from the rank-one base measure to \(G_3\) has first derivative \(-2u(S_1+S_2)\), as in the one-box proof. It must first be combined with the derivative of the normalization, leaving a covariance. The leading covariance of an ordinary-hook resolvent with a finite profile product is of order \(u^{-2}\). Thus the deterministic \(O(u^{-2})\) pair correction in (11), when multiplied by this covariance and the remaining factors of \(u\), contributes only negative mass degree. The reflection finite part therefore also depends only on the leading ordered chain and the already evaluated hook/profile covariance.

## Uniform connected response

Let \(\mathcal R=\mathcal R_{ab}^{\rm NS}\) be the common classical symbol of (6), and let

\[
\chi_{ab}=\Xi_{ab}-2\mathcal D_<^{\rm NS}
\tag{12}
\]

be its complete additive first response. Here \(\Xi_{ab}\) includes the coherent dispersion, coherent-mean change and explicit shifted arguments in [the one-box formula](one-box-lax-response.md), equation (15). The second term is the leading connected covariance with \(S_1+S_2\), in the same spectral convention; it is explicitly identified in [the two-box response](two-box-lax-response.md). Every term in (12) is already a holomorphic profile or thermal-kernel contour for sufficiently small \(Q\).

Define the normalized physical current trace

\[
\mathcal T_{ab}(\delta;x,Q)
=\frac{\operatorname{Tr}\bigl(Q^N H(\delta)C(x)\bigr)}{Z_{D0}(\delta;Q)},
\qquad C(x)=\sum_{S>0}\frac{x^S p_S}{S},
\]

with the fixed physical symmetric-function gauge understood. Equations (10)–(11), followed by the connected normalization, show that its finite shape derivative is exactly the ordered-chain profile insertion and one-edge shift insertion. The [uniform chain calculation](chain-response.md), equations (4) and (6), sums them and gives

\[
\boxed{
\begin{aligned}
\operatorname{CT}_{u=\infty}\mathcal T'_{ab}(0;x,Q)
={}&-\operatorname{Res}_{\zeta=0}
\chi_{ab}(\zeta;Q)\log\bigl(1-x\mathcal R(\zeta;Q)\bigr)\\
&-\frac12\operatorname{Res}_{\zeta_1}\operatorname{Res}_{\zeta_2}
\frac{\log(1-x\mathcal R(\zeta_1;Q))
\log(1-x\mathcal R(\zeta_2;Q))}
{(\zeta_1-\zeta_2)^2},
\qquad |\zeta_1|>|\zeta_2|.
\end{aligned}
}
\tag{13}
\]

This is the complete regular-class contribution of the block formula, not just its linear part. Indeed, writing \(\mathcal T_{ab}(0)=-F_{ab}\) and differentiating the normalized trace in the fixed physical gauge gives

\[
\mathcal T'_{ab}(0)
=\frac{\operatorname{Tr}(H_1C(x))}{Z_0}+A_0F_{ab}.
\tag{14}
\]

The degree weights in (14) are the independent \(Q,x\) weights of the left side. Passing to the Hall gauge rescales the whole creation current by \(\sqrt\alpha\); its derivative contributes a scalar multiple of the self-dual first trace, whose Laurent constant is zero. Likewise, extracting the physical zero-Ext linear coefficient introduces \(1/\alpha\), but its differentiated scalar again multiplies that same odd first trace. Neither convention produces an \(S\)-dependent normalization or alters (13).

The resulting Cauchy chain is a repeated Hardy projection on one fixed circle. Its sum and its first edge derivative have the normal-convergence estimate proved in the chain note. Thus (13) is holomorphic on a common bidisk \(|x|<x_0\), \(|Q|<Q_0\), and its coefficients satisfy

\[
\left|[x^S Q^N]\operatorname{CT}_{u=\infty}\mathcal T'_{ab}(0;x,Q)\right|
\le C A^S B^N
\tag{15}
\]

with constants independent of both \(S\) and \(N\). In particular the substitutions \(x=q^b\), \(Q=q^3\) have a positive convergence radius. This estimate comes after the ordered contour has been identified and summed; it does not estimate a growing family of separated circles.

The already evaluated linear-current response may be subtracted from (13) to isolate the complete quartic regular contribution. The separate double-creation term and other rank-three sectors retain their existing formulas. No claim about the full revised Vafa–Witten proposition follows from this analytic block calculation alone.
