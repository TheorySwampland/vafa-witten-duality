# Rank-two residue cancellation

Date: 2026-11-15. Status: deduction from the established rank-two universal formula, awaiting independent review. This determines an auxiliary toric series and its signed residue growth; it does not settle the full corrected proposition.

## Exact product

Let \(f_n(s)\) be the rank-two \(\mathbb P^2\) compact toric coefficient with trivial framing line bundles used in [the analytic estimate](convergence.md), and set

\[
G(q)=\sum_{n\ge0}g_nq^n,\qquad g_n=f_n(0).
\]

Write \(P(q)=\prod_{m\ge1}(1-q^m)\) and \(\theta(q)=\sum_{k\in\mathbb Z}q^{k^2}\). Then

\[
\boxed{
G(q)=P(q^2)^{-12}\left(\frac{P(q)^2}{\theta(q)}\right)^9
=\frac{P(q)^{36}P(q^4)^{18}}{P(q^2)^{57}}.
}
\tag{1}
\]

The supplied [Arbesfeld–Kool–Laarakker source](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), equation `eqn:univdef`, gives \(\mathsf G_{S,0}=\overline A^{\chi(\mathcal O_S)}\overline B^{K_S^2}\). Its rank-two formula immediately before Corollary 1.7, together with the normalizations `eqn:defCij`, gives

\[
\left.\overline A\right|_{y=1}=P(q^2)^{-12},
\qquad
\left.\overline B\right|_{y=1}=\frac{P(q)^2}{\theta(q)}.
\]

Indeed, the factor \([2]_y(y^{1/2}-y^{-1/2})=y-y^{-1}\) cancels the leading factor in \(\phi_{-2,1}(q^2,y^2)^{1/2}\); its product with \(\Delta(q^2)^{1/2}\) leaves \(P(q^2)^{12}\) at \(y=1\). For \(\mathbb P^2\), \(\chi=1\) and \(K^2=9\), proving the first equality of (1). The [Jacobi product](https://dlmf.nist.gov/20.5.E3) gives

\[
\theta(q)=\prod_{m\ge1}(1-q^{2m})(1+q^{2m-1})^2
=\frac{P(q^2)^5}{P(q)^2P(q^4)^2},
\]

proving the second equality. Here \(q\) is the formal variable appearing in the displayed sum defining \(\theta\); this avoids the two different nome conventions for theta and eta functions.

For \(q=e^{2\pi i\tau}\), the equivalent eta expression is

\[
G(q)=q^{1/4}\frac{\eta(\tau)^{36}\eta(4\tau)^{18}}{\eta(2\tau)^{57}}.
\]

All Euler products in (1) are holomorphic and nonzero for \(|q|<1\).

## Coefficient bound

A useful sign pattern is exact:

\[
G(-q)
=\prod_{\substack{m\ge1\\m\;\mathrm{even}}}(1-q^m)^{-3}
\prod_{\substack{m\ge1\\m\;\mathrm{odd}}}
\left(\frac{1+q^m}{1-q^m}\right)^{18}.
\tag{2}
\]

Thus \(g_n=(-1)^na_n\), where every \(a_n\) is nonnegative. Coefficientwise,

\[
G(-q)\preceq\prod_{m\ge1}(1-q^m)^{-36}.
\]

For an odd factor this follows from \((1+q^m)^{18}\preceq(1-q^m)^{-18}\); the even factors require only \(3\le36\). Setting \(q=e^{-t}\), the elementary estimate

\[
\log\prod_{m\ge1}(1-e^{-tm})^{-36}
=36\sum_{k\ge1}\frac1{k(e^{tk}-1)}
\le\frac{6\pi^2}{t}
\]

therefore gives

\[
|g_n|=a_n\le\exp\left(nt+\frac{6\pi^2}{t}\right).
\]

Taking \(t=\pi\sqrt{6/n}\) proves the explicit subexponential estimate

\[
\boxed{|g_n|\le e^{2\pi\sqrt{6n}}\quad(n\ge1).}
\tag{3}
\]

This is much stronger than the general Gevrey-1 bound in the earlier note. Its proof uses the established rank-two evaluation, so it is not an independent route to that evaluation.

## Scalar recurrence

Logarithmic differentiation of (1) gives an exact recurrence with elementary arithmetic coefficients. Set

\[
b_k=-36\sigma_1(k)
+114\,\mathbf1_{2\mid k}\sigma_1(k/2)
-72\,\mathbf1_{4\mid k}\sigma_1(k/4),
\]

where \(\sigma_1(k)=\sum_{d\mid k}d\). Then

\[
\boxed{g_0=1,\qquad ng_n=\sum_{k=1}^n b_kg_{n-k}.}
\tag{4}
\]

In particular,

\[
G(q)=1-36q+651q^2-7932q^3+73665q^4-558828q^5+\cdots.
\]

These coefficients were obtained from (4) by exact integer arithmetic with `uv run python`. The first coefficient agrees with the existing one-box computation. No new comparison of the already established geometric theorem was undertaken.

For a recurrence with positive coefficients, write \(a_n=(-1)^ng_n\) and replace \(b_k\) by \(\widetilde b_k=(-1)^kb_k\). If \(k=2^vm\) with \(m\) odd, then

\[
\widetilde b_k=
\begin{cases}
36\sigma_1(m),&v=0,\\
6(2^v-1)\sigma_1(m),&v\ge1.
\end{cases}
\]

The positivity in (2) is therefore also visible directly in the recurrence.

## Signed residue sum

Summing over **all** finite nonzero poles gives an exact answer. Let \(p_d(n)=[q^n]P(q)^{-d}\), the number of \(d\)-colored partitions. Then

\[
\boxed{
\mathcal R_n:=\sum_{p\ne0}\operatorname{Res}_{s=p}\frac{f_n(s)}s
=p_6(n)-g_n.
}
\tag{5}
\]

The sum includes the ordinary residue of any higher-order pole. For every fixed \(n\), it is a finite sum because \(f_n\) is rational.

The needed behavior at infinity follows from the actual Coulomb-pole theorem of [Sysoeva–Bykov, §3.1](https://arxiv.org/html/2209.14949v2#S3.SS1). Full local coefficients have poles only at differences \(a_u-a_v=m\epsilon_1+n\epsilon_2\) with \(mn>0\). Thus for nonreal \(\epsilon_1/\epsilon_2\), the full rank-two coefficient is regular when the two Coulomb parameters coincide. Scaling \(s\to\infty\) sends the mass and Coulomb difference to zero while fixing the chart weights. At mass zero each generic fixed-point ratio is one, so regular continuation gives the two-colored partition coefficient. Taking the product over three charts proves

\[
f_n(\infty)=p_6(n).
\]

This is a limit of the **full** local coefficient; individual fixed-point terms can have indeterminate limits at coincident framing. Applying the residue theorem on the sphere gives (5), since the residues at zero and infinity are respectively \(g_n\) and \(-p_6(n)\).

The same possible-pole description also places every nonzero pole inside \(|s|\le1\): the charts are integral unimodular transforms of \((s,is)\), so each pole is \(s=\pm1/(u+iv)\) with integers \((u,v)\ne(0,0)\). Hence (5) is the residue sum inside any circle of radius greater than one.

The elementary partition bound above gives \(p_6(n)\le e^{2\pi\sqrt n}\). Together with (3), this yields

\[
|\mathcal R_n|\le2e^{2\pi\sqrt{6n}}.
\]

The [column residue](column-residue.md) at \(p_n=-1/(n+i)\) has magnitude asymptotic to \(\sqrt{\cosh\pi}\,16^n/\pi\). Consequently the sum over **all other poles** obeys

\[
\sum_{\substack{p\ne0\\p\ne p_n}}
\operatorname{Res}_{s=p}\frac{f_n(s)}s
=-R_n(i)+O\!\left(e^{2\pi\sqrt{6n}}\right).
\tag{6}
\]

After division by \(R_n(i)\), the error is \(O(\exp[-n\log16+2\pi\sqrt{6n}])\). Thus exponentially large residues really do cancel to subexponential size in this model. This cancellation is required by known geometry, rather than merely a hoped-for possibility. The first total residues are \(\mathcal R_1=42\) and \(\mathcal R_2=-624\).

## Remaining mechanism

Equation (6) establishes the size of the cancellation but does not identify a local pairing of poles or a residue recursion that enforces it. Formula (4) is a scalar recurrence for the specialized compact series, obtained from its evaluated product. A higher-rank analogue derived directly from geometry or residues, without assuming an unknown closed formula, would be a substantive new route to convergence. The existing rank-three summed blowup relation does not supply such a recurrence for its still-undetermined individual contribution.

The auxiliary surface \(\mathbb P^2\) has \(p_g=0\); its role here is to determine universal integrals. No assertion about the full target PSU partition function follows from (1)–(6).
