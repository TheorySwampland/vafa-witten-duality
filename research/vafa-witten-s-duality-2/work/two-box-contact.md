# Generic two-box transition contour

Date: 2026-11-15. Status: exact generic-shape path weight and contact prescription, awaiting independent review. The resulting finite two-profile contour includes disconnected additions and both domino orientations. Its normalized shape derivative is assembled in the parallel response calculation.

## Result

Put \(\alpha=1-\delta\). Let \(\lambda\subset\mu\) with \(|\mu|-|\lambda|=2\), and sum over the one-box paths \(\lambda\xrightarrow{s}\nu\xrightarrow{t}\mu\). With intrinsic Jack contents \(c_s,c_t\), set \(d=c_t-c_s\). If \(\tau_s^\lambda\) and \(\tau_t^\nu\) are the corresponding transition residues, then

\[
\boxed{
\frac{N^{(\delta)}_{\mu\lambda}(0)}{N^{(\delta)}_{\mu\mu}(0)}
=\frac{\delta}{2\alpha^2}
\sum_{\lambda\to\nu\to\mu}
(\delta-d)\tau_s^\lambda\tau_t^\nu.
}
\tag{1}
\]

This identity has the correct order \(\delta^2\) for two disconnected boxes and order \(\delta\) for a horizontal or vertical domino. No self-dual contact weight is assigned separately.

The same path weighting converts the full generic physical fused factor into the double Jack-profile contour (8). Its only finite interaction poles describe actual new addable boxes. In particular, reverse contacts that produced complications in separated self-dual connection terms are absent from this combined physical contour.

## Intrinsic profile update

Use the generic Ext and Jack profile conventions of [the one-box response](one-box-lax-response.md):

\[
I_\delta(z)=\frac{(z-\alpha)(z+1)}{z(z+\delta)},
\qquad
A_s^\lambda(t)=-Y_\lambda^{(\delta)}(c_s-\delta-t),
\]

\[
Y_\nu^{(\delta)}(z)=Y_\lambda^{(\delta)}(z)I_\delta(z-c_s),
\qquad \nu=\lambda+s.
\tag{2}
\]

The transition residue is \(\tau_s^\lambda=\operatorname{Res}_{z=c_s}1/Y_\lambda^{(\delta)}(z)\). The one-box Euler identity reads

\[
\frac{N^{(\delta)}_{\nu\lambda}(0)}{N^{(\delta)}_{\nu\nu}(0)}
=-\frac{\delta}{\alpha}\tau_s^\lambda.
\tag{3}
\]

Changing the first Ext argument by two boxes multiplies its row-change factors. Since \(I_\delta(z)=I_\delta(-\delta-z)\), the exact two-step Ext cocycle is

\[
\frac{N^{(\delta)}_{\mu\lambda}(t)N^{(\delta)}_{\nu\nu}(t)}
{N^{(\delta)}_{\nu\lambda}(t)N^{(\delta)}_{\mu\nu}(t)}
=\frac1{I_\delta(t-d)}.
\tag{4}
\]

Equivalently, the second row-change factor in the intermediate background differs from the original-background factor by \(I_\delta(t-d)\). This follows directly from (2); the full dressing derivation is recorded in [the generic two-box cocycle note](two-box-cocycle.md).

Combining (3) and (4) at zero gives, for each individual legal path,

\[
\frac{N^{(\delta)}_{\mu\lambda}(0)}{N^{(\delta)}_{\mu\mu}(0)}
=\frac{\delta^2}{\alpha^2}
\frac{\tau_s^\lambda\tau_t^\nu}{I_\delta(-d)}.
\tag{5}
\]

The right side is independent of the chosen path, although its separate factors depend on the order.

## Path selector

Define the rational weight

\[
\omega_\delta(d)=-\frac{(d-1)(d+\alpha)}{2\delta d}.
\tag{6}
\]

It obeys

\[
\omega_\delta(d)+\omega_\delta(-d)=1,
\quad
\omega_\delta(\alpha)=\omega_\delta(-1)=1,
\quad
\omega_\delta(1)=\omega_\delta(-\alpha)=0.
\]

Two disconnected added boxes admit both orders, with content differences \(d,-d\). A horizontal domino has one legal order with \(d=\alpha\), and a vertical domino one with \(d=-1\). Thus the sum of \(\omega_\delta\) over the legal paths of every final two-box shape is one.

Multiply (5) by this weight and sum over paths. The elementary identity

\[
\frac{\omega_\delta(d)}{I_\delta(-d)}
=\frac{\delta-d}{2\delta}
\]

proves (1). Although (6) itself has a pole at \(\delta=0\), the combined expression (1) has no such pole. In the disconnected case its two ordered summands cancel the order-\(\delta\) term. In a domino there is only the legal order, and the order-\(\delta\) term remains. This multiplicity is fixed before taking shape derivatives.

## Full physical contour

For \(a+b=3\), define the one-box integrand from [the one-box note](one-box-lax-response.md) by

\[
\Phi_{b,\lambda}(z)=
\frac{Y_\lambda^{(\delta)}(z+bu-\delta)Y_\lambda^{(\delta)}(z-3u)}
{Y_\lambda^{(\delta)}(z)Y_\lambda^{(\delta)}(z-au-\delta)}
\mathfrak j_b(z),
\]

\[
\mathfrak j_1=1,\qquad
\mathfrak j_2(z)=
\frac{Y_\lambda^{(\delta)}(z-2u)Y_\lambda^{(\delta)}(z+u-\delta)}
{Y_\lambda^{(\delta)}(z-2u-\delta)Y_\lambda^{(\delta)}(z+u)}.
\]

Retain its scalar prefactor

\[
p_1=\frac{I_\delta(-u)}\alpha,
\qquad
p_2=\frac{I_\delta(-2u)I_\delta(-u)}{\alpha I_\delta(u)}.
\]

The per-path generic Ext dressing, followed by expressing the second profile in the original background, has the symmetric interaction

\[
\mathcal J_b(d)=\frac{\mathcal M_b(d)}{I_\delta(d)I_\delta(-d)},
\]

\[
\mathcal M_b(d)=
I_\delta(bu-\delta+d)I_\delta(bu-\delta-d)
\left(
\frac{I_\delta(u-\delta+d)I_\delta(u-\delta-d)}
{I_\delta(u+d)I_\delta(u-d)}
\right)^{\mathbf1_{b=2}}.
\tag{7}
\]

The last factor retains the generic mass-reflection correction for the two-color block. Let \(G_{3,\lambda}(\delta)\) be the actual equal-partition rank-three weight. The complete physical external-size-two sum is

\[
\boxed{
\sum_{\substack{\mu\supset\lambda\\|\mu|-|\lambda|=2}}
\frac{W_{\lambda^a\mu^b}(\delta)}{G_{3,\lambda}(\delta)}
=\delta^2p_b^2
\oint_{C_2}\oint_{C_1}
\Phi_{b,\lambda}(z_1)\Phi_{b,\lambda}(z_2)
\omega_\delta(z_2-z_1)\mathcal J_b(z_2-z_1)
\frac{dz_1dz_2}{(2\pi i)^2}.
}
\tag{8}
\]

The first contour is inside the second. The scalar and cocycle calculation of the physical dressing is in the generic two-box cocycle note; the path count and the complete contact prescription in (8) follow from the next section.

It is useful to combine the apparently singular factors before any expansion:

\[
\boxed{
\delta^2\omega_\delta(d)\mathcal J_b(d)
=-\frac\delta2\,
\frac{d(d^2-\delta^2)}{(d-\alpha)(d+1)}\,
\mathcal M_b(d).
}
\tag{9}
\]

In particular, the complete kernel is regular in \(\delta\) near zero. Formula (9) is the appropriate expression for differentiation.

## Contact proof

First take an original addable-content residue at \(z_1=c_s\). The only bounded-difference interaction poles that survive (9) are at

\[
d=\alpha,\qquad d=-1.
\]

They are precisely the possible new horizontal and vertical addable boxes of \(\nu=\lambda+s\). The poles at \(d=-\alpha,1\), present before weighting through \(1/I_\delta(-d)\), have been canceled by (6). The repeated choice \(d=0\) is canceled as well.

More invariantly, factor the combined interaction as

\[
\delta^2\omega_\delta(d)\mathcal J_b(d)
=\frac{\delta(\delta-d)}2\,
\frac{\mathcal M_b(d)}{I_\delta(d)}.
\tag{10}
\]

For bounded \(d\), the factor \(\mathcal M_b\) and all color-shifted profile factors are regular at generic large \(u\). Therefore the unshifted second denominator is exactly

\[
Y_\lambda^{(\delta)}(z_2)I_\delta(z_2-c_s)
=Y_\nu^{(\delta)}(z_2).
\tag{11}
\]

Its poles as an inverse profile are the actual addable contents of \(\nu\). If a potential new contact is blocked by the old boundary, the zero of \(I_\delta\) meets an old pole of \(Y_\lambda\) and cancels in (11); no extra residue remains. The chosen old addable box is removed by the pole of \(I_\delta\) at zero. Other original addable boxes remain and correspond to disconnected additions.

At a new domino contact the selector has value one. At the two old-addable residues associated with a disconnected pair, the selector weights add to one, while the physical per-path factor is the same by (5) and the generic dressing cocycle. Hence every final physical two-box shape appears exactly once in (8).

For a precise contour choice, fix a common-partition degree and choose generic \(\delta\) near zero. There are finitely many boundary contents. Take \(C_1:|z_1|=\rho_1|u|\), \(C_2:|z_2|=\rho_2|u|\), with fixed \(0<\rho_1<\rho_2\) and \(\rho_1+\rho_2<1/3\). For sufficiently large \(|u|\), \(C_1\) encloses the original addable contents, \(C_2\) encloses their bounded shifts by \(\alpha,-1,-\delta\), and every nonzero color-shifted pole stays outside. No contact divisor meets the product contour. The inner integral selects the first original box, and the outer integral then uses exactly (11).

The argument first establishes the identity for generic parameters. Both sides are rational coefficientwise, and the combined kernel (9) has no spurious \(\delta^{-1}\) singularity. Rational continuation therefore gives its shape derivatives at \(\delta=0\), preserving the same contour prescription. This proof does not isolate a Jack-connection commutator or import self-dual domino contacts from a separate decomposition.

## Scope

Equation (8) is a finite generic-shape physical contour for the entire external-size-two sector, including both domino orientations and disconnected additions over every background. It is stronger than a formula restricted to two distinct self-dual transfers. The subsequent NO normalization, coherent Lax derivative and convergence estimate must use the actual generic diagonal weight and the reflection correction retained in (7).
