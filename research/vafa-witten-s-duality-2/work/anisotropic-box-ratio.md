# Anisotropic one-box Ext ratio

Date: 2026-11-15. Status: exact rational identity, awaiting independent review.

## Result

Put \(\alpha=1-\delta\). For \(\mu=\lambda\cup\{(i,j)\}\), with one-based row and column coordinates, define the added-box content

\[
c_s=\alpha(j-1)-(i-1).
\]

Use the anisotropic Ext polynomial of [the ribbon connection](ribbon-connection.md):

\[
N_{\mu\lambda}^{(\delta)}(t)
=\prod_{\square\in\mu}
\bigl(t-\alpha(A_\mu+1)-\ell_\lambda\bigr)
\prod_{\square\in\lambda}
\bigl(t+\alpha A_\lambda+\ell_\mu+1\bigr).
\]

Let \(T_\lambda^{(\delta)}(x)\) be the Nazarov–Sklyanin transition resolvent with parameters \((\epsilon_1,\epsilon_2)=(\alpha,-1)\). Then

\[
\boxed{
\frac{N_{\mu\lambda}^{(\delta)}(t)}{N_{\lambda\lambda}^{(\delta)}(t)}
=-\frac1{T_\lambda^{(\delta)}(c_s-\delta-t)}.
}
\tag{1}
\]

There is no additional factor after the shift by \(-\delta\) is included. In particular, the new relative Ext zero is \(t=-\delta\), rather than \(t=0\) away from the self-dual slice.

## Transition resolvent

[Mickler–Moll, arXiv:2211.01586v2, Theorem 2.2 and equation (2.4)](https://arxiv.org/html/2211.01586v2#S2.SS2) identifies the eigenvalue of \(\pi_0(x-\mathcal L)^{-1}\) with

\[
T_\lambda^{(\delta)}(x)
=\frac{\prod_{r\in\mathcal R_\lambda}
(x-c_r-\alpha+1)}
{\prod_{s\in\mathcal A_\lambda}(x-c_s)}.
\]

Here \(\mathcal A_\lambda,\mathcal R_\lambda\) are the addable and removable box sets. The source's outer corner is the removable corner shifted by \((1,1)\), whose content changes by \(\alpha-1=-\delta\). Set \(Y_\lambda^{(\delta)}=1/T_\lambda^{(\delta)}\). For any \(L\ge\operatorname{length}(\lambda)\), the corner product telescopes to

\[
Y_\lambda^{(\delta)}(x)
=(x+L)\prod_{k=1}^{L}
\frac{x-\alpha\lambda_k+k-1}{x-\alpha\lambda_k+k}.
\tag{2}
\]

The source initially proves its self-adjoint spectral assertion for real parameters in the positive inner-product range. Equation (2), and the Ext identity proved below, are rational identities and extend to generic complex \(\delta\).

## Direct Ext calculation

Since the box \((i,j)\) is addable, \(\lambda_i=j-1\) and \(\lambda'_j=i-1\). The new box contributes \(t+\delta\). Only the first-product factors in row \(i\) and the second-product factors in column \(j\) change. Therefore the left side of (1) is

\[
\begin{aligned}
(t+\delta)
&\prod_{l=1}^{j-1}
\frac{t-\alpha(j-l+1)-(\lambda'_l-i)}
{t-\alpha(j-l)-(\lambda'_l-i)}\\
&\times\prod_{k=1}^{i-1}
\frac{t+\alpha(\lambda_k-j)+i-k+1}
{t+\alpha(\lambda_k-j)+i-k}.
\end{aligned}
\tag{3}
\]

This formula retains the different row and column increments: \(-\alpha\) for the first family and \(+1\) for the second.

Choose \(L\ge\max(\operatorname{length}(\lambda),i)\), padding with zero rows if necessary, and set \(x=c_s-\delta-t=\alpha j-i-t\) in (2). After changing signs,

\[
-Y_\lambda^{(\delta)}(x)
=(t+i-\alpha j-L)
\prod_{k=1}^{L}
\frac{t+\alpha(\lambda_k-j)+i-k+1}
{t+\alpha(\lambda_k-j)+i-k}.
\tag{4}
\]

The factors with \(k<i\) reproduce the column product in (3). The factor with \(k=i\) is \((t+\delta)/(t-\alpha)\). The remaining tail is converted to the row product by the boundary identity below. Thus (4) equals (3), proving (1).

## Boundary telescoping

Let \(\nu=(\lambda_{i+1},\ldots,\lambda_L)\), \(h=L-i\), \(w=j-1\), and \(v=t-\alpha j\). The tail partition lies inside a \(w\)-by-\(h\) rectangle. Its conjugate satisfies \(\nu'_l=\lambda'_l-i\) for \(1\le l\le w\). The required identity is

\[
\boxed{
\prod_{l=1}^{w}
\frac{v+\alpha(l-1)-\nu'_l}{v+\alpha l-\nu'_l}
=\frac{v-h}{v+\alpha w}
\prod_{k=1}^{h}
\frac{v+\alpha\nu_k-k+1}{v+\alpha\nu_k-k}.
}
\tag{5}
\]

For the empty tail, both sides telescope to \(v/(v+\alpha w)\). Adding a box at \((k,l)\) changes both sides by the same multiplier

\[
\frac{(v+\alpha(l-1)-k)(v+\alpha l-k+1)}
{(v+\alpha l-k)(v+\alpha(l-1)-k+1)}.
\]

Induction on \(|\nu|\) proves (5), including padded zero rows and empty products. Its denominator \(v+\alpha w=t-\alpha\) cancels the extra row factor in (4) exactly as required.

## Variation formula

For generic \(t\), differentiating (1) at fixed \(t\) gives a concise version of the row/column variation:

\[
\boxed{
\partial_\delta\log
\frac{N_{\mu\lambda}^{(\delta)}(t)}{N_{\lambda\lambda}^{(\delta)}(t)}
=-\left.\partial_\delta\log T_\lambda^{(\delta)}(x)\right|_x
+j\,\partial_x\log T_\lambda^{(\delta)}(x),
\quad x=c_s-\delta-t.
}
\tag{6}
\]

The coefficient \(j\) follows from \(\partial_\delta x=-j\); it includes both the added content and the outer-corner shift. Omitting the latter would replace \(j\) by \(j-1\) and miss the relative Ext zero's derivative.

Equation (6) concerns the scalar resolvent eigenvalue. Passing to a fixed-Hall-space operator derivative must still respect the moving Jack eigenbasis. The identity supplies the exact anisotropic profile to which that operator calculation should be applied; it does not by itself evaluate the normalized all-background trace or its Laurent finite part.

## Norm and transition residue

Retain the same one-box pair and abbreviate

\[
A(t)=\frac{N_{\mu\lambda}^{(\delta)}(t)}{N_{\lambda\lambda}^{(\delta)}(t)},
\qquad
R(t)=\frac{N_{\mu\mu}^{(\delta)}(t)}{N_{\lambda\lambda}^{(\delta)}(t)},
\qquad
I_\delta(t)=\frac{(t-\alpha)(t+1)}{t(t+\delta)}.
\]

The exact identities are

\[
\boxed{R(t)=-I_\delta(t)A(t)A(-\delta-t),}
\tag{7}
\]

\[
\boxed{R(0)=-\frac{\alpha}{\delta}A(0)A'(-\delta).}
\tag{8}
\]

To prove (7), first exchange the two products in the Ext definition. Their factors give the duality

\[
N_{\lambda\mu}^{(\delta)}(t)
=(-1)^{|\lambda|+|\mu|}N_{\mu\lambda}^{(\delta)}(-\delta-t).
\]

In particular, the diagonal polynomial is invariant under \(t\mapsto-\delta-t\). Next form the local cross ratio

\[
\frac{N_{\mu\mu}^{(\delta)}(t)N_{\lambda\lambda}^{(\delta)}(t)}
{N_{\mu\lambda}^{(\delta)}(t)N_{\lambda\mu}^{(\delta)}(t)}
=\frac{(t-\alpha)(t+1)}{t(t+\delta)}.
\tag{9}
\]

All factors pairing the unchanged diagram with itself or with the added box cancel between numerator and denominator. The added box paired with itself leaves the two diagonal factors \(t-\alpha,t+1\), and the two mixed factors \(t,t+\delta\). This gives (9). Since \(|\mu|+|\lambda|\) is odd, Ext duality turns (9) into (7).

By (1), \(A(-\delta)=0\), and at generic anisotropy this zero is simple. Expanding \(I_\delta(t)\sim-\alpha/(\delta t)\) and \(A(-\delta-t)=-tA'(-\delta)+O(t^2)\) at zero proves (8).

Let

\[
\tau_s=\operatorname{Res}_{x=c_s}T_\lambda^{(\delta)}(x).
\]

Equation (1) gives \(A'(-\delta)=1/\tau_s\). Consequently the norm-weighted edge factor is exactly

\[
\boxed{
\frac{A(0)}{\delta R(0)}=-\frac{\tau_s}{\alpha},
\qquad
R(0)=\frac{\alpha}{\delta\,T_\lambda^{(\delta)}(c_s-\delta)\tau_s}.
}
\tag{10}
\]

These are rational identities, initially interpreted at generic nonzero \(\delta\). Their self-dual limits are obtained after cancellation; for example (8) tends to \(-Y_\lambda'(c_s)^2\), consistently with the ordinary hook-norm ratio.
