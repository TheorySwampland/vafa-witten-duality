# Two-box transition contour

Date: 2026-11-15. Status: exact generic-shape physical contour and connected subtraction, awaiting independent review. The contour includes both dominoes and disconnected two-box additions. Its completed analytic evaluation and positive-radius theorem are in [the two-box Lax response](two-box-lax-response.md).

## Result

For every partition \(\lambda\), the complete external-size-two fused block has a two-variable contour in the intrinsic Jack transition profile. A rational path weight counts disconnected additions once and retains both kinds of domino contact. After the connected subtraction, its pair interaction is \(O(u^{-2})\). Consequently its mass expansion has the same leading power \(u\) as the one-box response; no third dispersive jet is required.

Put \(\delta=\beta+1\), \(\alpha=1-\delta\), and \(a+b=3\). Use the intrinsic profile \(Y_\lambda^{(\delta)}\), one-box prefactor \(p_b\), and reflection factor \(J_b\) from [the one-box Lax response](one-box-lax-response.md). For brevity set

\[
\Phi_{b,\lambda}(\delta,z)
=\frac{Y_\lambda^{(\delta)}(z+bu-\delta)
Y_\lambda^{(\delta)}(z-3u)}
{Y_\lambda^{(\delta)}(z)
Y_\lambda^{(\delta)}(z-au-\delta)}J_b(\delta,z),
\]

\[
I_\delta(t)=\frac{(t-\alpha)(t+1)}{t(t+\delta)}
=1-\frac{\alpha}{t(t+\delta)}.
\tag{1}
\]

The complete one-box kernel is
\(K_{1,\lambda}=-p_b\oint\Phi_{b,\lambda}\,dz/(2\pi i)\).
Define the complete two-box kernel by

\[
K_{2,\lambda}(\delta)
=\sum_{\substack{\mu\supset\lambda\\|\mu|-|\lambda|=2}}
\frac{W_{\lambda^a\mu^b}(\delta)}
{\delta G_{3,\lambda}(\delta)}.
\tag{2}
\]

Then

\[
\boxed{
K_{2,\lambda}
=\frac{p_b^2}{2}
\oint\!\!\oint
\Phi_{b,\lambda}(\delta,z_1)
\Phi_{b,\lambda}(\delta,z_2)
(\delta-d)\,\mathcal I_b(\delta,d;u)
\frac{dz_1\,dz_2}{(2\pi i)^2},
\quad d=z_2-z_1,
}
\tag{3}
\]

where

\[
\mathcal I_b(\delta,d;u)=\frac{M_b(\delta,d;u)}{I_\delta(d)},
\]

\[
\boxed{
\begin{aligned}
M_b(\delta,d;u)={}&
I_\delta(bu-\delta+d)I_\delta(bu-\delta-d)\\
&\times
\left[
\frac{I_\delta(u-\delta+d)I_\delta(u-\delta-d)}
{I_\delta(u+d)I_\delta(u-d)}
\right]^{\mathbf1_{b=2}}.
\end{aligned}
}
\tag{4}
\]

The first contour selects addable boxes of \(\lambda\). After such a residue, the second contour selects precisely the addable boxes of the partition obtained by that addition. In particular it includes the forward contact divisors \(d=\alpha,-1\). The reverse divisors \(d=-\alpha,1\) are absent. Color-shifted poles remain outside.

## Generic Ext cocycle

The anisotropic content of a box \(s=(j-1,i-1)\) is
\(c_s=\alpha(j-1)-(i-1)\). The one-box boundary identity gives

\[
\frac{N_{\lambda+s,\lambda}^{(\delta)}(t)}
{N_{\lambda\lambda}^{(\delta)}(t)}
=-Y_\lambda^{(\delta)}(c_s-\delta-t),
\]

\[
Y_{\lambda+s}^{(\delta)}(z)
=Y_\lambda^{(\delta)}(z)\,I_\delta(z-c_s).
\tag{5}
\]

More generally, changing the first partition by several boxes multiplies the corresponding first-argument factors:

\[
\frac{N_{\mu\lambda}^{(\delta)}(t)}
{N_{\lambda\lambda}^{(\delta)}(t)}
=\prod_{s\in\mu\setminus\lambda}
\bigl[-Y_\lambda^{(\delta)}(c_s-\delta-t)\bigr].
\tag{6}
\]

The finite-boundary proof and arbitrary first-argument formulation are recorded in [the two-box cocycle](two-box-cocycle.md). Equivalently, (6) follows from the linear dependence of the relative Ext character on the tautological character of its first partition; its mixed term is bilinear in the two partition characters.

Choose a legal path \(\lambda\to\nu=\lambda+s\to\mu=\nu+t\), and put \(d=c_t-c_s\). Using
\(I_\delta(-\delta-z)=I_\delta(z)\), equations (5)–(6) give

\[
\Gamma_\delta(m;d)
:=\frac{N_{\mu\lambda}^{(\delta)}(m)
N_{\nu\nu}^{(\delta)}(m)}
{N_{\nu\lambda}^{(\delta)}(m)
N_{\mu\nu}^{(\delta)}(m)}
=\frac1{I_\delta(m-d)}.
\tag{7}
\]

The generic rank-three color fusion therefore gives the exact physical ratio

\[
\frac{W_{\lambda^a\mu^b}/G_{3,\lambda}}
{(W_{\lambda^a\nu^b}/G_{3,\lambda})
(W_{\nu^a\mu^b}/G_{3,\nu})}
=
\frac{I_\delta(2u-d)I_\delta(u-\delta-d)}
{I_\delta(-d)I_\delta(3u-\delta-d)}.
\tag{8}
\]

This is an identity for the complete physical weights, including their generic diagonal color-block factors.

Express both one-box contours in the initial profile using (5). All shifted factors in (8) then cancel except the symmetric pair interaction

\[
\mathcal J_b(\delta,d;u)
=\frac{M_b(\delta,d;u)}
{I_\delta(d)I_\delta(-d)}.
\tag{9}
\]

Thus each legal path has the physical residue
\(\delta^2p_b^2\Phi(z_1)\Phi(z_2)\mathcal J_b(d)\).
The symmetry of (9) expresses the independence of the final physical weight from the chosen order of two disconnected additions. It does not yet count each final partition once.

## Exact path weight

Define

\[
\boxed{
w_\delta(d)=-\frac{(d-1)(d+\alpha)}{2\delta d}.
}
\tag{10}
\]

For generic \(\delta\),

\[
w_\delta(d)+w_\delta(-d)=1,\qquad
w_\delta(\alpha)=w_\delta(-1)=1.
\tag{11}
\]

Every two-box skew shape is either a horizontal domino, a vertical domino, or two disconnected boxes. A disconnected shape has two legal addition orders, with content differences \(d,-d\); their weighted contributions sum to its physical weight by the first identity in (11). A horizontal or vertical domino has exactly one legal order, with difference \(\alpha\) or \(-1\), respectively; its weight is one by the other identities.

Therefore multiplying every legal path residue by \(w_\delta(d)\) counts every final partition exactly once. The apparently singular factor at \(\delta=0\) is necessary: a domino has only a simple anisotropy zero, while disconnected additions have a double zero.

The elementary cancellation

\[
\delta^2w_\delta(d)\mathcal J_b(\delta,d;u)
=\frac{\delta(\delta-d)}2
\frac{M_b(\delta,d;u)}{I_\delta(d)}
\]

proves (3). Equivalently, its pair factor before division by the overall \(\delta\) is

\[
-\frac{\delta}{2}\,
\frac{d(d^2-\delta^2)}
{(d-\alpha)(d+1)}M_b(\delta,d;u).
\tag{12}
\]

The reverse-contact factors \(d+\alpha\) and \(d-1\) have cancelled. The surviving forward contacts are exactly those required for the two dominoes.

## Contact completeness

After the first residue at an original addable content \(c_s\), the unshifted denominator in the second variable is

\[
Y_\lambda^{(\delta)}(z_2)I_\delta(z_2-c_s)
=Y_{\lambda+s}^{(\delta)}(z_2).
\tag{13}
\]

Thus the old chosen pole is removed, the newly addable horizontal or vertical box is included, and a proposed contact blocked by an old boundary pole cancels automatically. The second poles are exactly the addable boxes of the updated partition; there are no isolated artificial double-pole contacts to classify after specializing \(\delta=0\).

The detailed local argument is in [the two-box contact note](two-box-contact.md). For each fixed background degree, choose nested circles of radius proportional to \(u\), with the second separated from the first by more than \(1+|\alpha|+|\delta|\), and both small relative to the nonzero mass shifts. This gives one contour prescription for generic \(\delta\) near zero. All identities then extend to \(\delta=0\) by rational continuation. No separate zero-slope replacement is made at a singular isolated contact.

## Connected subtraction

Write
\(\mathcal I_b=1+(\mathcal I_b-1)\), and define

\[
\mathcal K_{2,\lambda}^{\rm conn}(\delta)
=\frac{p_b^2}{2}
\oint\!\!\oint\Phi(z_1)\Phi(z_2)
(\delta-d)(\mathcal I_b-1)
\frac{dz_1\,dz_2}{(2\pi i)^2}.
\tag{14}
\]

The integral of \(d\Phi(z_1)\Phi(z_2)\) with no pair interaction is zero: the two one-variable contours enclose the same profile poles, so the two products of moments cancel. Consequently (3) gives the exact identity

\[
\boxed{
K_{2,\lambda}
=\frac{\delta}{2}K_{1,\lambda}^2
+\mathcal K_{2,\lambda}^{\rm conn}.
}
\tag{15}
\]

Normalize the background average by the actual generic \(G_{3,\lambda}\), with independent weight \(Q^{|\lambda|}\), and introduce an independent external variable \(x\). The external-size-two coefficient of the logarithmic block is therefore

\[
[x^2]\log B_{ab}
=\delta\left\langle\mathcal K_{2,\lambda}^{\rm conn}(\delta)\right\rangle_{G_3,Q}
+\frac{\delta^2}{2}
\operatorname{Cov}_{G_3,Q}(K_{1,\lambda},K_{1,\lambda}).
\tag{16}
\]

Its complete connected response is

\[
\boxed{
[x^2]R_{ab}
=-\operatorname{CT}_{u=\infty}
\left[
\left.\partial_\delta
\left\langle\mathcal K_{2,\lambda}^{\rm conn}(\delta)\right\rangle_{G_3,Q}
\right|_0
+\frac12\operatorname{Cov}_{\rm NO}(K_{1,\lambda}(0),K_{1,\lambda}(0))
\right].
}
\tag{17}
\]

This formula includes disconnected two-box states, both dominoes, all backgrounds, and the connected square subtraction.

Under \(z_i=u\zeta_i\), the interaction satisfies
\(\mathcal I_b-1=O(u^{-2})\) on fixed separated endpoint circles. Hence (14) is \(u\) times a bounded classical profile expression, and its derivative's Laurent constant uses only the first coherent shape jet. The covariance in (17) is the already controlled thermal two-profile contraction. The normalization change from the rank-one Gaussian factor to \(G_3\) retains its hook-profile covariance, exactly as in the one-box calculation.

The [two-box Lax response](two-box-lax-response.md) evaluates (17) by an explicit convergent double contour, using the first coherent shape jet, the two-profile covariance, and the diagonal normalization correction. Its endpoint difference is \(\Delta=\zeta_1-\zeta_2\), opposite to \(d/u\) here. Together the two notes give a complete all-background positive-radius result at external size two. They do not supply a bound uniform in the external size or settle the complete rank-three response.
