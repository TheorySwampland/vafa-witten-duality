# Analytic estimate after specialization

Date: 2026-11-15. Status: new derivation, awaiting independent review. The corrected proposition remains unresolved.

## Result

The cohomological compact toric products used to extract the vertical universal functions satisfy a factorial coefficient bound after the nonequivariant specialization:

\[
|f_n(0)|\le C^n n!.
\tag{1}
\]

Here the rank, toric surface, equivariant line bundles and mass are fixed; the constant may depend on them. This gives a positive convergence radius for the ordinary Borel transform \(\sum f_n(0)q^n/n!\). It does **not** prove convergence of \(\sum f_n(0)q^n\), and it does not concern the full Higgs or twisted partition function.

Two complementary calculations explain why passing from (1) to an exponential bound requires more cancellation. A single localization summand at the shrinking contour has size at least \(\exp(\frac12 n\log n-O(n))\). Meanwhile, the [explicit column residue](column-residue.md) has size asymptotic to \(\sqrt{\cosh\pi}\,16^n/\pi\). Thus the absolute localization sum cannot furnish an exponential shrinking-contour bound, and absolute residue estimates cannot yield radius one. Neither calculation shows divergence of the geometric series.

## Setup

Use the cohomological adjoint Nekrasov factors in [Le Floch, equation (2.1)](https://arxiv.org/html/2602.19425v2#S2.SS1). For a box in a partition \(\lambda_I\), write \(A=\lambda_{I,i}-j\) and \(\ell_J=\lambda'_{J,j}-i\). The two denominator weights are

\[
d=a_I-a_J-x\ell_J+z(A+1),
\qquad
d'=a_I-a_J-x(\ell_J+1)+zA,
\]

with factors \((d-1)/d\) and \((d'+1)/d'\), respectively. Scaling fixes the nonzero mass to one. The VW framing is

\[
a_I=I+\gamma_I s,
\]

where the fixed \(\gamma_I\) account for equivariant line-bundle characters. Global torus weights are \((s,is)\); at each toric chart they become \((\alpha s,\beta s)\), where \((\alpha,\beta)\) is an integral unimodular transform of \((1,i)\). In particular, \(\alpha/\beta\) is nonreal.

Let \(F(q,s)\) be the product over the fixed finite set of charts of these rank-\(r\) series, and let \(f_n(s)=[q^n]F\). The compact geometric comparison supplies coefficientwise regularity at \(s=0\); see the supplied [Arbesfeld–Kool–Laarakker source](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), Proposition `prop:main` and equation `Gfromchi`. The argument below needs only that regularity, not the stronger Laurent-polynomial wording discussed in the [old analytic note](../../vafa-witten-s-duality/work/analytic-route.md). All estimates are on the cohomological rational factors and their coefficientwise limit.

## Shrinking contour

Fix \(n\ge1\). Across all tuples with total size \(n\), every off-diagonal denominator has the form

\[
I-J+s\eta,
\qquad |\eta|\le C_0(n+1),\quad I\ne J.
\]

Choose \(\delta>0\) so small that \(C_0\delta<1/2\). On and inside

\[
|s|=\frac{\delta}{n+1},
\tag{2}
\]

every off-diagonal denominator has modulus at least \(1/2\); its corresponding factor has modulus at most three. There are no mixed poles in this disk. The remaining possible poles of each summand occur at zero and cancel in \(f_n\) by the compact regularity statement. Cauchy's estimate therefore bounds \(|f_n(0)|\) by the supremum of \(|f_n|\) on (2).

For a diagonal pair \(I=J\), let \(h=A+\ell_I+1\) be the ordinary hook length. Linear independence of \(\alpha,\beta\) over \(\mathbb R\), and finiteness of the chart set, give a fixed \(c>0\) such that

\[
|d|,|d'|\ge c|s|h.
\]

Since \(h\le n\), each diagonal ratio is bounded on (2) by \(C_1(n+1)/h\). Thus a tuple of partitions, distributed over all charts and colors with total size \(n\), has absolute contribution at most

\[
C_2^n\frac{(n+1)^{2n}}{\prod_\lambda H_\lambda^2},
\qquad
H_\lambda=\prod_{\square\in\lambda}h(\square).
\tag{3}
\]

Let \(d\) be the number of colors times the number of charts. The hook-length formula and the regular representation of the symmetric group give

\[
\sum_{\lambda\vdash k}\frac1{H_\lambda^2}=\frac1{k!}.
\]

Consequently, summing (3) over every tuple of total size \(n\) gives

\[
\sup_{|s|=\delta/(n+1)}|f_n(s)|
\le C_2^n(n+1)^{2n}\frac{d^n}{n!}
\le C_3^n n!.
\]

The last inequality follows, for example, from \(n!\ge(n/e)^n\). This proves (1). It avoids the unavailable fixed pole-free disk by letting the disk depend on the coefficient.

## Absolute summand obstruction

The special VW framing does create zero factors, but those zeros do not make a direct termwise exponential estimate possible on (2). Consider rank two, trivial framing line bundles, and a chart with \((x,z)=(s,is)\). Put the same square partition \(\lambda=(k^k)\) in both colors, and put empty partitions in every other toric chart. Its total degree is

\[
n=2k^2.
\]

For a box of the square set

\[
u=-\ell+i(A+1),\qquad v=-(\ell+1)+iA.
\]

Multiplying the two diagonal and two off-diagonal color-pair contributions, and cancelling exactly, gives the following factor for this box:

\[
\frac{(su-1)(su-2)}{su(su+1)}
\frac{(sv+1)(sv+2)}{sv(sv-1)}.
\tag{4}
\]

On (2), \(|su|,|sv|=O(k^{-1})\), uniformly over the square. The four numerator factors and the two shifted denominator factors in (4) are therefore uniformly bounded above and below by positive constants. Since \(|u|,|v|\le\sqrt2k\), the absolute value of (4) is at least \(c_1k^2\) for large \(k\). Multiplying over the \(k^2\) boxes gives

\[
|Z_{(k^k),(k^k)}|
\ge(c_1k^2)^{k^2}
=\exp\!\left(\frac n2\log n-O(n)\right).
\tag{5}
\]

This is a nonzero summand. Hence the sum of absolute values of localization summands on this contour cannot be bounded by \(C^n\). An exponential estimate for \(f_n(0)\), if obtained through shrinking contours, must exploit cancellation among the summands or a different representation of their sum.

## Residue route

The separate [column calculation](column-residue.md) evaluates the exact residue at the previously identified pole \(s_n=-1/(n+i)\):

\[
\left|\operatorname{Res}_{s=s_n}\frac{f_n(s)}s\right|
\sim\frac{\sqrt{\cosh\pi}}\pi\,16^n.
\]

This narrows the old uncertainty. The explicit pole family has exponential growth, compatible with the proposition's modest requirement of some positive cusp-convergence radius. It prevents any subexponential bound on the sum of absolute residues. The still-promising question is whether all mixed poles admit a uniform exponential bound for the total residue sum; a residue factorization or recursion that groups cancelling terms would address precisely that question.

Even a positive answer for every vertical universal function would leave the instanton contribution, non-algebraic sectors, global meromorphic continuation and S-transformation to prove.
