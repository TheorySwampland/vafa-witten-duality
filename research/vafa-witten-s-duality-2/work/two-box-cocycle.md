# Generic two-box Ext cocycle

Date: 2026-11-15. Status: exact rational identity and physical two-box contour, awaiting independent review. The formula includes disconnected additions and both domino contacts. Its all-background shape-response evaluation is a separate step.

## Convention

Put \(\alpha=1-\delta\), and retain the dimensionless Ext and intrinsic Jack-profile conventions of [the one-box response](one-box-lax-response.md):

\[
N_{\rho\lambda}^{(\delta)}(m)
=\prod_{\square\in\rho}
\bigl(m-\alpha(A_\rho+1)-\ell_\lambda\bigr)
\prod_{\square\in\lambda}
\bigl(m+\alpha A_\lambda+\ell_\rho+1\bigr).
\]

For a box \(s=(i,j)\) in one-based coordinates, let

\[
c_s=\alpha(j-1)-(i-1),\qquad
Y_\lambda(z)=\bigl(T_\lambda(z)\bigr)^{-1},\qquad
I_\delta(z)=\frac{(z-\alpha)(z+1)}{z(z+\delta)}.
\tag{1}
\]

The superscript \((\delta)\) on \(Y,T,N\) is suppressed below. In particular,

\[
I_\delta(-\delta-z)=I_\delta(z).
\tag{2}
\]

Let \(\lambda\subset\nu\subset\mu\) be successive one-box additions \(s\), then \(t\), and set \(d=c_t-c_s\). A created horizontal neighbor has \(d=\alpha\); a created vertical neighbor has \(d=-1\).

## First-argument multiplication

The first-argument addition rule extends beyond a one-box pair:

\[
\boxed{
\frac{N_{\mu\lambda}(m)}{N_{\lambda\lambda}(m)}
=\prod_{s\in\mu\setminus\lambda}
\bigl[-Y_\lambda(c_s-\delta-m)\bigr].
}
\tag{3}
\]

Thus each new box is evaluated in the original profile, even when it is only addable after earlier boxes have been inserted.

Here is a finite-product proof. Suppose \(\rho\supseteq\lambda\) and the next box is \((i,j)\). Put \(h=\lambda'_j\) and \(v=m-\alpha j+i\). Only the first-product factors in row \(i\) and the second-product factors in column \(j\) change. The ratio is

\[
\begin{aligned}
\frac{N_{\rho+(i,j),\lambda}(m)}{N_{\rho\lambda}(m)}
={}&\bigl(v+\alpha(j-1)-h\bigr)
\prod_{l=1}^{j-1}
\frac{v+\alpha(l-1)-\lambda'_l}
{v+\alpha l-\lambda'_l}\\
&\times\prod_{k=1}^{h}
\frac{v+\alpha\lambda_k-k+1}
{v+\alpha\lambda_k-k}.
\end{aligned}
\tag{4}
\]

The intermediate partition enters only through the coordinate \((i,j)\). Choose \(L\ge\operatorname{length}(\lambda)\), and split the rows at \(h\). The tail \((\lambda_{h+1},\ldots,\lambda_L)\) lies in a \((j-1)\)-by-\((L-h)\) rectangle. Applying [the finite boundary identity](anisotropic-box-ratio.md), equation (5), to that tail cancels the first factor in (4) and gives

\[
(v-L)\prod_{k=1}^{L}
\frac{v+\alpha\lambda_k-k+1}
{v+\alpha\lambda_k-k}
=-Y_\lambda(-v).
\]

Since \(-v=c_s-\delta-m\), this proves each multiplication step and hence (3), including adjacent additions. No argument from a formal inverse Ext operator is used.

## Local cocycle

The finite row formula for the transition profile gives its exact update:

\[
\boxed{Y_\nu(z)=Y_\lambda(z)I_\delta(z-c_s).}
\tag{5}
\]

Write

\[
A_s(m)=-Y_\lambda(c_s-\delta-m),\qquad
A_t(m)=-Y_\lambda(c_t-\delta-m),\qquad
A_{t|s}(m)=\frac{N_{\mu\nu}(m)}{N_{\nu\nu}(m)}.
\]

Equations (2) and (5) imply

\[
A_{t|s}(m)=A_t(m)I_\delta(m-d),\qquad
\frac{N_{\mu\lambda}(m)}{N_{\lambda\lambda}(m)}=A_s(m)A_t(m).
\]

Therefore the requested cocycle is

\[
\boxed{
\frac{N_{\mu\lambda}(m)N_{\nu\nu}(m)}
{N_{\nu\lambda}(m)N_{\mu\nu}(m)}
=\Gamma_\delta(m;d):=\frac1{I_\delta(m-d)}.
}
\tag{6}
\]

This is valid for disconnected additions and for both adjacent contacts. It is initially a rational identity at generic parameters, so cancellation precedes specialization to \(\delta=0\).

## Diagonal norm

Let

\[
A_{\mathrm{tot}}(m)=A_s(m)A_t(m),\qquad
R_{\mathrm{tot}}(m)=\frac{N_{\mu\mu}(m)}{N_{\lambda\lambda}(m)}.
\]

Multiply the two one-box norm identities from [the anisotropic box ratio](anisotropic-box-ratio.md). Using (2) to reflect the second relative factor gives

\[
\boxed{
R_{\mathrm{tot}}(m)
=I_\delta(m)^2A_{\mathrm{tot}}(m)A_{\mathrm{tot}}(-\delta-m)
I_\delta(m-d)I_\delta(m+d).
}
\tag{7}
\]

For \(\tau_s^\lambda=\operatorname{Res}_{z=c_s}T_\lambda(z)\) and \(\tau_t^\nu=\operatorname{Res}_{z=c_t}T_\nu(z)\), the norm-weighted zero-Ext entry is

\[
\boxed{
\frac{N_{\mu\lambda}(0)}{N_{\mu\mu}(0)}
=\frac{\delta^2}{\alpha^2}
\frac{\tau_s^\lambda\tau_t^\nu}{I_\delta(-d)}.
}
\tag{8}
\]

For disconnected additions, \(\tau_t^\nu=\tau_t^\lambda/I_\delta(d)\), making (8) manifestly independent of their order. If the second box is created by the first, its transition residue is instead

\[
\tau_t^\nu=
\begin{cases}
\displaystyle\frac{\alpha}{(1+\alpha)Y_\lambda(c_s+\alpha)},&d=\alpha,\\[5pt]
\displaystyle-\frac{\alpha}{(1+\alpha)Y_\lambda(c_s-1)},&d=-1.
\end{cases}
\tag{9}
\]

These follow from \(I'_\delta(\alpha)=(1+\alpha)/\alpha\) and \(I'_\delta(-1)=-(1+\alpha)/\alpha\). A geometrically forbidden candidate has zero residue after the profile cancellation. Formula (8) is the same in all cases; the apparent \(\delta^{-1}\) in its contact factor produces the expected single zero for a domino.

## Physical block interaction

Let \((a,b)=(2,1)\) or \((1,2)\), and normalize the physical block by

\[
\mathcal E_{\lambda\mu}
=\frac{W_{\lambda^a\mu^b}}{G_{3,\lambda}}.
\]

The generic block fusion gives

\[
\mathcal E_{\lambda\mu}
=\frac{G_{b,\mu}}{G_{b,\lambda}}
\frac{A_{\mathrm{tot}}(0)A_{\mathrm{tot}}(3u-\delta)}
{A_{\mathrm{tot}}(2u)A_{\mathrm{tot}}(u-\delta)}.
\]

The diagonal block factors telescope along a path, so (6) yields

\[
\boxed{
\frac{\mathcal E_{\lambda\mu}}
{\mathcal E_{\lambda\nu}\mathcal E_{\nu\mu}}
=\frac{I_\delta(2u-d)I_\delta(u-\delta-d)}
{I_\delta(-d)I_\delta(3u-\delta-d)}.
}
\tag{10}
\]

Use exactly the prefactor and profile integrand of the one-box contour:

\[
p_1=\frac{I_\delta(-u)}\alpha,\qquad
p_2=\frac{I_\delta(-2u)I_\delta(-u)}{\alpha I_\delta(u)},
\]

\[
\Phi_{b,\lambda}(z)
=\frac{Y_\lambda(z+bu-\delta)Y_\lambda(z-3u)}
{Y_\lambda(z)Y_\lambda(z-au-\delta)}
\left[
\frac{Y_\lambda(z-2u)Y_\lambda(z+u-\delta)}
{Y_\lambda(z-2u-\delta)Y_\lambda(z+u)}
\right]^{\mathbf1_{b=2}}.
\tag{11}
\]

Thus a one-box weight is \(-\delta p_b\operatorname{Res}\Phi_{b,\lambda}\). Reexpress the second one-box profile through (5), then multiply by (10). All the rank-three cross shifts cancel except for the symmetric mass numerator

\[
\boxed{
\mathcal M_b(d)
=I_\delta(bu-\delta+d)I_\delta(bu-\delta-d)
\left[
\frac{I_\delta(u-\delta+d)I_\delta(u-\delta-d)}
{I_\delta(u+d)I_\delta(u-d)}
\right]^{\mathbf1_{b=2}}.
}
\tag{12}
\]

For a fixed legal path, the complete rebased interaction is

\[
\mathcal J_b(d)=\frac{\mathcal M_b(d)}{I_\delta(d)I_\delta(-d)}.
\tag{13}
\]

In particular, both (12) and (13) are even in \(d\). The extra mass-reflection ratio for \(b=2\) is retained.

## Path selector and exact two-box contour

A disconnected two-box skew shape has two legal orders; a horizontal or vertical domino has one. The rational selector

\[
\boxed{w_\delta(d)=\frac{(1-d)(d+\alpha)}{2\delta d}}
\tag{14}
\]

has precisely the required identities:

\[
w_\delta(d)+w_\delta(-d)=1,\qquad
w_\delta(\alpha)=w_\delta(-1)=1,\qquad
w_\delta(1)=w_\delta(-\alpha)=0.
\]

Weighting each legal ordered path by (14) therefore counts each physical two-box skew shape once. At zero Ext mass it gives the exact Pieri form

\[
\frac{N_{\mu\lambda}(0)}{N_{\mu\mu}(0)}
=\frac{\delta}{2\alpha^2}
\sum_{\lambda\to\nu\to\mu}
(\delta-d)\tau_s^\lambda\tau_t^\nu,
\tag{15}
\]

because \(w_\delta(d)/I_\delta(-d)=(\delta-d)/(2\delta)\). The selector also cancels the two reverse contact poles in (13). Explicitly,

\[
\frac{\delta^2w_\delta(d)}{I_\delta(d)I_\delta(-d)}
=-\frac\delta2\frac{d(d^2-\delta^2)}{(d-\alpha)(d+1)}.
\tag{16}
\]

Consequently the complete physical external-size-two sector, at a fixed background, is the exact contour

\[
\boxed{
\begin{aligned}
\sum_{\substack{\mu\supset\lambda\\|\mu|-|\lambda|=2}}
\frac{W_{\lambda^a\mu^b}(\delta)}{G_{3,\lambda}(\delta)}
={}&-\frac\delta2p_b(\delta,u)^2
\oint\!\oint
\Phi_{b,\lambda}(z_1)\Phi_{b,\lambda}(z_2)\\
&\times\frac{d(d^2-\delta^2)}{(d-\alpha)(d+1)}
\mathcal M_b(d)\,
\frac{dz_2}{2\pi i}\frac{dz_1}{2\pi i},
\qquad d=z_2-z_1.
\end{aligned}}
\tag{17}
\]

The first residues are at the addable contents of \(\lambda\). After choosing the first box, the second contour includes the original addable contents and the forward created candidates \(d=\alpha,-1\). The latter contribute only when they are actual addable boxes of \(\nu\), by the profile cancellation in (9). The reverse poles \(d=-\alpha,1\) have cancelled in (16), and \(d=0\) is regular. The nonzero mass-shift poles are excluded.

At any fixed background degree, the two contours can equivalently be taken as nested scaled circles \(z_i=u\zeta_i\), with the second circle outside the first, for sufficiently large \(u\). The finite forward contact shifts are then enclosed, while the mass-shift poles remain outside. Unlike an unselected path sum, (17) counts disconnected pairs once and retains each domino contact once.

Formula (17) is an exact finite product of the intrinsic transition profiles with a rational two-variable kernel. It supplies the generic-shape input for applying the same Lax and normalized-trace calculus as in the one-box sector. A positive-radius theorem for its complete second response still requires that evaluation and the connected subtraction; neither is asserted by the cocycle alone.
