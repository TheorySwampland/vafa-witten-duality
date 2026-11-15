# A completed profile trace

Date: 2026-11-15. Status: specialization of an established qq-character identity, with a new exact factorization connecting it to the ribbon kernels; awaiting independent review.

## Evaluated observable

Let

\[
D_\lambda(m)=\prod_{\square\in\lambda}\left(1-\frac{m^2}{h(\square)^2}\right),
\qquad
\langle f\rangle_m=
\frac{\sum_\lambda Q^{|\lambda|}D_\lambda(m)f_\lambda}
{P(Q)^{m^2-1}}.
\]

The Maya profile \(Y_\lambda(z)\) in [the ribbon note](ribbon-bound.md) has vacuum value \(z-1\). Set \(\widehat Y_\lambda(x)=Y_\lambda(x+1)\), so its vacuum value is \(x\). Define the completed rational observable

\[
\begin{aligned}
\mathcal X_\lambda(x)={}&\widehat Y_\lambda(x)
\sum_\mu Q^{|\mu|}D_\mu(1/m)\\
&\times\prod_{(i,j)\in\mu}
\frac{\widehat Y_\lambda(x+(i-j-1)m)
\widehat Y_\lambda(x+(i-j+1)m)}
{\widehat Y_\lambda(x+(i-j)m)^2}.
\end{aligned}
\tag{1}
\]

The sum is coefficientwise finite in \(Q\). Its full normalized NO expectation is explicitly

\[
\boxed{\langle\mathcal X_\lambda(x)\rangle_m
=xP(Q)^{m^{-2}-1}.}
\tag{2}
\]

This evaluates an infinite rational profile insertion, rather than replacing it by an unevaluated operator trace.

The relevant primary theorem is [Nekrasov, arXiv:1512.05388v2, §6.1 and equation (153)](https://arxiv.org/html/1512.05388v2#S7.SS1.SSS2). The same explicit adjoint formula is recorded in [Kimura–Lee, arXiv:2210.05949v3, equations (23)–(28)](https://arxiv.org/html/2210.05949v3#S2.SS2). Specializing its gauge rank to one and its equivariant parameters to \((1,-1)\) gives (1): the auxiliary hook weight becomes \(D_\mu(1/m)\), and the auxiliary content is \((i-j)m\).

The qq-character theorem says the expectation is polynomial of degree one in \(x\). Since \(\widehat Y_\lambda(x)=x+O(x^{-1})\), every ratio in (1) equals \(1+O(x^{-2})\). The leading coefficient is therefore \(\sum_\mu Q^{|\mu|}D_\mu(1/m)=P(Q)^{m^{-2}-1}\), while the constant coefficient vanishes. This fixes the polynomial to (2).

The statement is formal in \(Q\), with generic nonzero \(m\), and extends wherever its rational coefficients are defined. It does not assert convergence of an uncompleted insertion after a large-mass finite-part operation.

## Rank-three factorization

For the mass \(m=3u\) relevant to the rank-three NO background, define

\[
R_1(z)=\frac{Y(z-u)Y(z+3u)}{Y(z)Y(z+2u)},
\qquad
R_2(z)=\frac{Y(z-2u)Y(z+3u)}{Y(z)Y(z+u)}.
\]

These are the rational kernels for the complementary color blocks in the one-box ribbon calculation. Direct cancellation gives

\[
\boxed{R_2(z)=R_1(z-u)R_1(z),}
\tag{3}
\]

\[
\boxed{R_1(z)R_1(z+u)R_1(z+2u)
=\frac{Y(z-u)Y(z+5u)}{Y(z+2u)^2}.}
\tag{4}
\]

The right side of (4) is exactly the mass-\(3u\) root factor in (1), centered at \(z+2u\). Thus the ribbon kernels are shifted factors of a rational expression whose full qq-completion has the evaluated expectation (2).

Equations (3)–(4) do not identify either factor with the completed qq-character. In particular, replacing the mass-\(3u\), self-dual NO background by a theory with mass \(u\) and equivariant sum \(2u\) would reproduce the arguments in \(R_1\) but change the averaging measure. No such replacement is made here.

The useful remaining question is whether a compatible fractional or insertion Ward identity controls the individual factors in (3)–(4), including their residue contours. The completed identity (2) supplies one exact constraint, but does not alone evaluate the proper ribbon remainder or the connected response \(R_3\).
