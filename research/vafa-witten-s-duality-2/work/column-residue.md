# Growth of a column residue

Date: 2026-11-15. Status: new derivation, awaiting independent review.

## Result

The moving pole identified in the [old analytic note](../../vafa-witten-s-duality/work/analytic-route.md) has an explicitly evaluable residue. For the rank-two framed-sheaf product on the auxiliary toric surface \(\mathbb P^2\), specialize the cohomological parameters to \((x,z,m)=(s,bs,1)\), with \(b\notin\mathbb R\), and the Coulomb parameters to \((a_0,a_1)=(0,1)\). Let \(f_n(s)\) be the coefficient of \(q^n\) in the product over the three toric charts. At

\[
p_n=-\frac1{n+b},\qquad n\ge1,
\]

the exact residue is

\[
\boxed{
R_n(b):=\operatorname{Res}_{s=p_n}\frac{f_n(s)}s
=\frac{\Gamma(1-b)\Gamma(2n+b+1)\Gamma(2n+2b+1)}
{b\Gamma(1+2b)(n+b)^2\Gamma(n-b)\Gamma(n+b)\Gamma(n+1)\Gamma(n)}.
}
\tag{1}
\]

Its large-\(n\) behavior is

\[
R_n(b)=\frac{\Gamma(1-b)}{\pi b\Gamma(1+2b)}
(2n)^{3b}16^n\bigl(1+O(n^{-1})\bigr).
\tag{2}
\]

Here \((2n)^{3b}=\exp(3b\log(2n))\), with the ordinary real logarithm. In particular,

\[
\boxed{
|R_n(i)|\sim\frac{\sqrt{\cosh\pi}}\pi\,16^n.
}
\tag{3}
\]

Thus any estimate of the sum of absolute values of all residues inside a fixed contour must allow exponential growth. A subexponential absolute-residue estimate is impossible. Formula (3) does not rule out exponential bounds sufficient for positive cusp-convergence radius, or cancellations in the signed sum of residues.

## Product calculation

The old note identifies a unique singular localization contribution at this pole: the partition of color zero is empty, that of color one is the column \((1^n)\), and all \(n\) boxes lie in the first toric chart. The other charts contain no boxes. The inherited pole argument is used without a new review.

For this tuple, the two self-color factors and two cross-color factors at the \(i\)-th box give

\[
Q_n(s)=\prod_{i=1}^{n}
\frac{(b-n+i)s-1}{(b-n+i)s}
\frac{1-(n-i+1)s}{-(n-i+1)s}
\frac{(i+b)s}{1+(i+b)s}
\frac{2+(i-1)s}{1+(i-1)s}.
\tag{4}
\]

This uses the arm/leg convention and adjoint-matter factors recorded in the old note, originally from [Le Floch, equation (2.1)](https://arxiv.org/html/2602.19425v2). For \(n=1\), (4) reduces to

\[
Q_1(s)=\frac{2(s-1)(bs-1)(1+b)}{bs(1+(1+b)s)},
\]

the one-box formula in that note after substituting \((x,z,m)=(s,bs,1)\).

Only the third factor with \(i=n\) is singular at \(p_n\). Dividing that factor by \(s\) gives

\[
\frac{n+b}{1+(n+b)s}=\frac1{s-p_n},
\]

so its residue is exactly one. Evaluating every other factor at \(p_n\), and setting \(k=n-i\) in the self-color terms, gives

\[
R_n(b)=
\prod_{k=0}^{n-1}\frac{n+2b-k}{b-k}\frac{n+b+k+1}{k+1}
\prod_{i=1}^{n-1}\frac{-(i+b)}{n-i}
\prod_{i=1}^{n}\frac{2n+2b-i+1}{n+b-i+1}.
\tag{5}
\]

Convert each finite product to gamma functions. The signs cancel using

\[
\Gamma(b-n+1)=(-1)^{n-1}
\frac{\Gamma(b)\Gamma(1-b)}{\Gamma(n-b)}.
\]

Then use \(\Gamma(n+b+1)=(n+b)\Gamma(n+b)\) to obtain (1). Nonreal \(b\) avoids every exceptional denominator in this calculation. Direct symbolic residue evaluation for \(n=1,2,3\), using `uv run --with sympy python`, agrees with (1). For example,

\[
R_1(b)=\frac{2(b+2)(2b+1)}b,
\]

\[
R_2(b)=-\frac{2(b+1)(b+3)(b+4)(2b+1)(2b+3)}{b(b-1)}.
\]

## Asymptotic calculation

For fixed nonreal \(b\), the standard gamma-ratio asymptotic gives

\[
\Gamma(2n+b+1)\Gamma(2n+2b+1)
=\Gamma(2n+1)^2(2n)^{3b}(1+O(n^{-1})),
\]

\[
(n+b)^2\Gamma(n-b)\Gamma(n+b)\Gamma(n+1)\Gamma(n)
=n^3\Gamma(n)^4(1+O(n^{-1})).
\]

The central-binomial asymptotic implies

\[
\frac{\Gamma(2n+1)^2}{n^3\Gamma(n)^4}
=\frac{16^n}{\pi}(1+O(n^{-1})),
\]

which proves (2). For \(b=i\), \(|(2n)^{3i}|=1\) and

\[
\frac{|\Gamma(1-i)|^2}{|\Gamma(1+2i)|^2}
=\frac{\pi/\sinh\pi}{2\pi/\sinh(2\pi)}
=\cosh\pi,
\]

giving (3).

## Scope

For any fixed contour radius \(\delta>0\) whose boundary avoids poles, \(|p_n|<\delta\) for all sufficiently large \(n\). Consequently the sum of absolute residue magnitudes inside the contour is at least \(|R_n(i)|\). This closes one possible route to the subexponential residue bound considered in the old unit.

The estimate concerns a localization expression on an auxiliary toric surface, not the target proposition on a surface with \(p_g>0\). Neither the signed total residue nor the nonequivariant coefficient \(f_n(0)\) is determined by this single pole. In particular, it does not prove divergence of any Vafa–Witten series. A bound on the signed total, a cancellation mechanism, or an exponential absolute-residue bound remains useful for the analytic route.
