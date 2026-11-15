# Source for the profile Ward identity

Date: 2026-11-15. Status: source matching and a finite-parameter consequence; no evaluation of the required finite part.

## Exact source identity

[Grekov–Nekrasov, arXiv:2403.07168v1, equations (32)–(37)](https://arxiv.org/html/2403.07168v1#S3) treats exactly the Nekrasov–Okounkov measure needed here. Put

\[
M=3u,\qquad Q=q^3,\qquad
D_\lambda(M)=\prod_{\square\in\lambda}\left(1-\frac{M^2}{h(\square)^2}\right),
\qquad
\langle F\rangle_M=
\frac{\sum_\lambda Q^{|\lambda|}D_\lambda(M)F_\lambda}
{P(Q)^{M^2-1}}.
\]

The source uses content \(c(i,j)=i-j\), so its observable at \(\hbar=1\) is the current profile with the shift

\[
Y^{\mathrm{here}}_\lambda(z)=Y^{\mathrm{source}}_\lambda(z-1).
\]

Its exact Ward theorem becomes

\[
\boxed{
\left\langle
\sum_\nu Q^{|\nu|}D_\nu(M^{-1})
\frac{\prod_{\square\in\partial_+\nu}Y_\lambda(z+Mc(\square))}
{\prod_{\square\in\partial_-\nu}Y_\lambda(z+Mc(\square))}
\right\rangle_M
=P(Q)^{M^{-2}-1}(z-1).
}
\tag{1}
\]

The auxiliary partition \(\nu\) is independent of the background \(\lambda\). In particular its first two summands are

\[
Y_\lambda(z)
+Q(1-M^{-2})\frac{Y_\lambda(z-M)Y_\lambda(z+M)}{Y_\lambda(z)}.
\]

Equation (1) is a complete auxiliary-partition identity, not polynomiality of either displayed summand separately.

The underlying general result is [Nekrasov, arXiv:1512.05388v2, §6.1, equations (145)–(147)](https://arxiv.org/html/1512.05388v2#S6.SS1). Its adjoint example is equation (153); §10.3.1 derives the uninserted partition product from its first spectral moment. Higher characters exist, but the source does not identify the present residue observable as one of them.

## Required insertion

The addition kernel in [the ribbon note](ribbon-bound.md) uses the degree-zero profile ratio

\[
\frac{Y(z-u)Y(z+3u)}{Y(z)Y(z+2u)}
=\frac{Y(z+M)/Y(z)}{Y(z+M-u)/Y(z-u)}.
\tag{2}
\]

This is a quotient of two mass-shift ratios whose starting points differ by \(u=M/3\). It is not a monomial of the fundamental expression (1), whose shifts are integral multiples of \(M\) and whose total profile degree is one. Inserting a rational spectator into (1) changes the residue cancellation; the corresponding contact terms must be derived. Dividing an already averaged Ward identity by another observable is not valid.

Grekov–Nekrasov's theta factorization, equations (38)–(52) and the appendix, is used after the \(\hbar\to0\) limit and factorization on the limit shape. It does not evaluate the finite-\(\hbar\) rational correlator (2) or its subleading finite part. In the current scaling \(\hbar=1\), \(M\to\infty\), that distinction concerns precisely the fluctuation data still needed for \(R_3\).

## Finite-parameter estimate

A direct elementary estimate does control the one-box profile observable at fixed nonreal \(u\). It does not control its large-\(u\) finite part.

For \(|\lambda|=N\), a diagonal of fixed content has at most \(\sqrt{2N}\) boxes. For any nonreal fixed shift \(v\), uniformly in integers \(k\), the product formula for \(Y\) gives

\[
\left|\frac{Y_\lambda(k+v)}{k+v-1}\right|^{\pm1}
\le \exp(C_v\sqrt N).
\tag{3}
\]

Indeed, the logarithms of the absolute values of the factors \(1-1/(k+v-1+c)^2\), and of their inverses, are bounded by a summable function of the integer \(k+c\). The finitely many small denominators are uniformly separated from zero by the nonreal shift. Multiplying the bound on diagonal multiplicity proves (3).

The residues of \(1/Y\) at its zeros are positive hook ratios \(H_\lambda/H_\mu\) for one-box additions and sum to one. The absolute residues of \(Y\) at its poles are the removal ratios \(H_\lambda/H_\nu\) and sum to \(N\). Consequently (15)–(16) in the ribbon note imply

\[
|\mathcal A_\lambda(u)|+|\mathcal U_\lambda(u)|
\le C_u(N+1)^2e^{C_u\sqrt N}.
\tag{4}
\]

Finally,

\[
|D_\lambda(3u)|\le
\prod_{\square\in\lambda}\left(1+\frac{9|u|^2}{h(\square)^2}\right).
\]

The positive majorant has partition sum \(P(t)^{-9|u|^2-1}\) for \(0<t<1\). Its coefficients are subexponential by the usual Euler-product estimate. Multiplication by (4) preserves a convergence radius of at least one in \(Q\). Thus the one-box trace is an analytic function of \(Q\) on \(|Q|<1\) for each fixed nonreal \(u\), after division by the nonvanishing NO partition product.

Constants in (3)–(4) depend on \(u\), and this argument cannot pass through the large-\(u\) finite-part extraction. The exact source Ward identity and this bound provide controlled finite-parameter data; a spectator/contact-term identity or uniform connected estimate remains necessary.
