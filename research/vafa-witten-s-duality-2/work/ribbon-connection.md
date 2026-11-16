# Regular ribbon connection

Date: 2026-11-15. Status: exact all-size ribbon formula, awaiting independent review. This removes the abstract Jack-connection insertion from the off-diagonal term. The remaining oriented relative-hook sums have not been evaluated after the normalized NO Laurent constant.

## Result

Let \(\mu/\lambda\) be a ribbon of length \(S>0\), corresponding to a Maya move \(p\to p+S\). Set

\[
C=\sum_{n>0}\frac{\alpha_{-n}}n,\qquad
A=\sum_{n>0}\frac{\alpha_n}n,\qquad
V_t=e^{-tC}e^{tA}.
\]

The argument \(t\) is dimensionless; the fused rank-three factors use \(t=ju\). Write

\[
\mathfrak B_t(\mu,\lambda)
=\frac{(CV_t)_{\mu\lambda}}{(V_t)_{\mu\lambda}},
\qquad
\mathfrak O_t(\mu,\lambda)
=\frac{[V_t,\Omega]_{\mu\lambda}}{(V_t)_{\mu\lambda}}.
\]

These are entrywise scalar quotients. Let \(c_\lambda(p,S)\) be the exact one-transfer coefficient of \([\Omega,C]\), including its Dirac-sea correction, as in [the quartic mode formula](quartic-mode-kernel.md). Then

\[
\mathfrak O_0(\mu,\lambda)=-S c_\lambda(p,S).
\tag{1}
\]

Define its regular mass-dependent remainder by

\[
\mathcal E_t(\mu,\lambda)
=\mathfrak O_t(\mu,\lambda)+S c_\lambda(p,S).
\]

It satisfies \(\mathcal E_0=0\), and has the explicit formula

\[
\boxed{
\begin{aligned}
\mathcal E_t={}&
\mathfrak B_t+\frac1t-b_0\\
&+\frac t2
\sum_{\substack{\square\in\mu\\h_{\mu\lambda}(\square)\ne0}}
\frac{A_\mu(\square)-\ell_\lambda(\square)+1}
{h_{\mu\lambda}(\square)\,[t-h_{\mu\lambda}(\square)]}\\
&+\frac t2
\sum_{\square\in\lambda}
\frac{A_\lambda(\square)-\ell_\mu(\square)-1}
{h_{\lambda\mu}(\square)\,[t+h_{\lambda\mu}(\square)]},
\end{aligned}
}
\tag{2}
\]

where

\[
\boxed{
b_0=\frac{(C^2)_{\mu\lambda}}{2C_{\mu\lambda}}
=\frac S2\sum_{k=1}^{S-1}
\frac{1-2n_{p+k}}{k(S-k)},
\qquad n_x=\mathbf1_{x\in M(\lambda)}.
}
\tag{3}
\]

The only current quotient in (2), \(\mathfrak B_t\), already has the exact removal-profile contour of [the creation-variation calculation](creation-variation-kernel.md). The other terms are explicit arm and relative-hook sums. Formula (2) contains no sum over intermediate Jack partitions and no operator inverse.

## Hook convention

For a box \(\square=(i,j)\), use

\[
A_\nu(i,j)=\nu_i-j,\qquad
\ell_\nu(i,j)=\nu'_j-i,\qquad
h_{\mu\lambda}=A_\mu+\ell_\lambda+1.
\]

The relative leg may be negative. For a one-ribbon nested pair, the dimensionless relative Ext polynomial

\[
N_{\mu\lambda}(t)
=\prod_{\square\in\mu}(t-h_{\mu\lambda}(\square))
\prod_{\square\in\lambda}(t+h_{\lambda\mu}(\square))
\]

has exactly one zero factor at \(t=0\). It occurs in the \(\mu\)-product at the last box of the first row where \(\mu\) differs from \(\lambda\); that box has \(A_\mu=0\), \(\ell_\lambda=-1\), hence \(h_{\mu\lambda}=0\). No zero occurs in the \(\lambda\)-product. This is the one-transfer case of the Maya zero-count identity used in [the ribbon trace](ribbon-trace.md).

The zero factor therefore has anisotropy slope \(A_\mu+1=1\). This fact is essential for the isolated \(1/t\) in (2).

## Physical normalized Ext derivative

Put \(\delta=\beta+1\), and keep \(t\) fixed. The dimensionless anisotropic Ext polynomial is

\[
N_{\mu\lambda}^{(\delta)}(t)
=\prod_{\square\in\mu}
\bigl(t-h_{\mu\lambda}+\delta(A_\mu+1)\bigr)
\prod_{\square\in\lambda}
\bigl(t+h_{\lambda\mu}-\delta A_\lambda\bigr).
\]

For an ordinary partition \(\nu\), define the analytic square root near \(\delta=0\) by

\[
\mathsf H_\nu(\delta)^2
=\prod_{\square\in\nu}
\bigl(h_\nu-\delta(A_\nu+1)\bigr)
\bigl(h_\nu-\delta A_\nu\bigr),
\qquad \mathsf H_\nu(0)=H_\nu.
\]

After the fixed degree phases, its normalized moving-Jack matrix is

\[
(-1)^{|\mu|}
\frac{N_{\mu\lambda}^{(\delta)}(t)}
{\mathsf H_\mu(\delta)\mathsf H_\lambda(\delta)}.
\]

At \(\delta=0\) this equals \((V_t)_{\mu\lambda}\). Its logarithmic physical derivative is

\[
\begin{aligned}
\mathfrak D_t={}&
\sum_{\square\in\mu}\frac{A_\mu+1}{t-h_{\mu\lambda}}
-\sum_{\square\in\lambda}\frac{A_\lambda}{t+h_{\lambda\mu}}\\
&+\frac12\sum_{\square\in\mu}\frac{2A_\mu+1}{h_\mu}
+\frac12\sum_{\square\in\lambda}\frac{2A_\lambda+1}{h_\lambda}.
\end{aligned}
\tag{4}
\]

The positive norm terms follow from differentiating the reciprocal square roots. In the fixed Hall space the physical derivative is
\(-CV_t+(t/2)\partial_tV_t\). Adding the moving Jack basis change therefore gives

\[
\boxed{
\mathfrak O_t
=\mathfrak B_t+\mathfrak D_t
-\frac t2\,\partial_t\log(V_t)_{\mu\lambda}.
}
\tag{5}
\]

This is the scalar version of [the regular-variation formula](regular-variation.md). If the physical mass is shifted by \(-c\delta\), both sides of the physical-versus-fixed-basis comparison acquire the same term \(-c\partial_t\log V_t\); it cancels from \(\mathfrak O_t\).

## Small-mass current expansion

Since \(\mu\) has greater degree than \(\lambda\),

\[
(V_t)_{\mu\lambda}
=-tC_{\mu\lambda}
+t^2\left(\frac12C^2-CA\right)_{\mu\lambda}
+O(t^3),
\]

\[
(CV_t)_{\mu\lambda}
=C_{\mu\lambda}
+t(-C^2+CA)_{\mu\lambda}+O(t^2).
\]

Dividing these two expansions cancels the \(CA\) terms and gives

\[
\mathfrak B_t=-\frac1t+
\frac{(C^2)_{\mu\lambda}}{2C_{\mu\lambda}}+O(t).
\tag{6}
\]

To identify the finite coefficient, write \(C_{\mu\lambda}=\varepsilon/S\), where \(\varepsilon\) is the ribbon sign. For each interior cut \(p+k\), \(1\le k<S\), there is one two-current path to the final ribbon. An empty cut has the product sign \(\varepsilon\); an occupied cut has the product sign \(-\varepsilon\), because its first move removes that intermediate particle before the second fills the hole. The path coefficient is therefore
\(\varepsilon(1-2n_{p+k})/[k(S-k)]\). Summing over cuts and dividing by \(2C_{\mu\lambda}\) proves (3).

Equation (1) also follows directly from the operator expansion. Since \(\Omega\) preserves degree, the annihilation-current part does not connect \(\lambda\) to \(\mu\), so

\[
\lim_{t\to0}
\frac{[V_t,\Omega]_{\mu\lambda}}{(V_t)_{\mu\lambda}}
=
\frac{[-C,\Omega]_{\mu\lambda}}{-C_{\mu\lambda}}
=-\frac{[\Omega,C]_{\mu\lambda}}{C_{\mu\lambda}}
=-S c_\lambda(p,S).
\tag{7}
\]

This argument includes the boundary correction in \(c_\lambda\); it does not use an unregularized spectator sum.

## Subtracting the constant

In (5), the unique zero relative hook contributes \(1/t-1/2\) from \(\mathfrak D_t-(t/2)\partial_t\log V_t\). Its pole cancels the \(-1/t\) in (6). The ordinary-hook norm terms in (4) are independent of \(t\), so they disappear when subtracting the value (7).

For every nonzero relative hook in the \(\mu\)-product,

\[
\frac{A+1-t/2}{t-h}+\frac{A+1}{h}
=\frac{t(A-\ell+1)}{2h(t-h)}.
\]

For a box in the \(\lambda\)-product,

\[
\frac{-A-t/2}{t+h}+\frac A h
=\frac{t(A-\ell-1)}{2h(t+h)}.
\]

Together with (6), these identities prove (2). They also show directly that every displayed term after the cancellation is regular at \(t=0\).

For a vacuum hook \(\mu=(R,1^h)\), \(S=R+h\), the current quotient is
\(-\partial_t\log(V_t)_{\mu\varnothing}\). Substitution into (2) telescopes to

\[
\mathcal E_t(\mu,\varnothing)
=\frac t2\left[
\sum_{k=1}^{R-1}\frac1{t-k}
-\sum_{k=1}^{h}\frac1{t+k}
\right],
\tag{8}
\]

recovering the all-size vacuum formula in [the quartic assembly](quartic-assembly.md).

## Diagonal comparison

For \(\mu=\lambda\), (5) simplifies independently to

\[
\boxed{
\mathfrak O_t(\lambda,\lambda)
=\mathfrak B_t(\lambda,\lambda)
+\sum_{\square\in\lambda}
\left[
\frac{t}{t^2-h^2}
+\frac{t^2(A-\ell)}{h(t^2-h^2)}
\right].
}
\tag{9}
\]

The last term is an oriented hook statistic. It changes sign under partition transposition, while the NO weight is invariant. Its mean therefore vanishes; its correlation with an external ribbon is a distinct insertion. The fixed-mass trace representation of that insertion is recorded in [the oriented-hook note](oriented-hook-trace.md); its required large-\(u\) extraction is not asserted here.

## One-box reduction

The [one-box connection note](one-box-connection.md) telescopes this formula to one bulk oriented hook statistic at mass $3u$, the already evaluated creation-current insertions, and explicit rational boundary sums over the added box's row and column. The arm-minus-leg weights in those boundary sums are retained. Their complete normalized Laurent constant remains unresolved.

## Remaining assembly

The combination
\(\mathfrak O_{3u}-\mathfrak O_{2u}-\mathfrak O_u\)
contains the constant \(+S c_\lambda\). Contracting with \(H_0C=-K_{ab}\) cancels the complete outer one-ribbon commutator contribution, for every background partition and every ribbon length. The exact remaining off-diagonal insertion is
\(\mathcal E_{3u}-\mathcal E_{2u}-\mathcal E_u\).

This removes one whole contact constituent. It does not identify the remaining regular insertion with the legal and blocked fusion discrepancy of [the outer-contact calculation](outer-contact.md). Establishing their cancellation, or evaluating their combined normalized Laurent constant, remains necessary for the complete quartic response.
