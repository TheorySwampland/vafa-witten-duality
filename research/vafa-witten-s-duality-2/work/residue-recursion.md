# Residue recursion and collision

Date: 2026-11-15. Status: new reduction and exact low-degree calculation; awaiting independent review. The general convergence question is unresolved.

## Result

For the compact cohomological toric product with trivial framing line bundles, the contribution from infinity is explicit. If the surface has \(t\) toric fixed points and the rank is \(r\), then

\[
\boxed{
f_n(0)=p_{rt}(n)-\sum_{p\ne0}\operatorname{Res}_{s=p}\frac{f_n(s)}s,
}
\tag{1}
\]

where \(p_d(n)=[q^n]\prod_{k\ge1}(1-q^k)^{-d}\). The sum runs over every finite nonzero pole of the rational coefficient \(f_n(s)\). All such poles lie in the fixed disk \(|s|\le r-1\) when global equivariant weights are \((s,is)\) and the mass is one.

The [rank-two cancellation calculation](rank-two-cancellation.md) evaluates the signed sum in (1) on \(\mathbb P^2\), using the established rank-two universal formula. It is subexponential even though an individual residue grows like \(16^n\). Thus the cancellation required by the earlier analytic route actually occurs in a solved example.

The all-rank residue theorem provides a recursive expression for isolated local poles. At the VW framing, however, pole hyperplanes collide. This is a concrete issue already in rank three: the local \(q^4\) coefficient has a double pole at \(s=-1/(1+i)\), with leading Laurent coefficient \(8775i\). A collision prescription is therefore necessary before applying the generic residue recursion.

## Source

[Sysoeva–Bykov, arXiv:2209.14949v2](https://arxiv.org/html/2209.14949v2), §§3.1 and 3.3, proves the adjoint Nekrasov residue formula. At an isolated hyperplane \(a_u-a_v=M\epsilon_1+N\epsilon_2\), with \(M,N>0\), the residue factors into \(q^{MN}\), an explicit finite product, and the partition function at a partial Weyl transform. The latter changes the selected difference to \(M\epsilon_1-N\epsilon_2\). The full local coefficients have no Coulomb poles outside the same-sign lattice cones. Individual localization terms have additional apparent poles that cancel in their sum. We use these established statements, without reviewing their proof.

The source is version-locked here to v2, dated 2023-01-23. Its generic-pair assumption appears immediately before equation (3.1); the residue formula is equation (3.2), with finite products (3.3) and (3.5). Its mass convention should be matched before using those products numerically. Below the local residue factor is defined directly in the conventions of [the convergence note](convergence.md), avoiding an implicit mass-sign conversion.

## Limit at infinity

Write the complete local coefficient as \(Z_k(\mathbf a;x,z;m)\). It is homogeneous of degree zero under common scaling of the cohomological parameters. At the trivial VW framing \(a_j=j\), and a chart with weights \((\alpha s,\beta s)\),

\[
Z_k((0,1,\ldots,r-1);\alpha s,\beta s;1)
=Z_k((0,s^{-1},\ldots,(r-1)s^{-1});\alpha,\beta;s^{-1}).
\tag{2}
\]

Here \(\alpha,\beta\) form a Gaussian-integer basis, so their ratio is nonreal. The pole theorem implies that the full rational coefficient is regular at coincident Coulomb parameters \(\mathbf a=0\): a nonzero same-sign combination \(M\alpha+N\beta\) cannot vanish. The mass dependence is polynomial. Consequently the joint limit on the right of (2) exists and equals its value at \(\mathbf a=0,m=0\).

For generic \(\mathbf a\), setting \(m=0\) makes every localization factor one. Thus the coefficient is \(p_r(k)\), independently of \(\mathbf a\), and its regular extension to \(\mathbf a=0\) has the same value. Taking the finite product of chart series gives

\[
f_n(\infty)=p_{rt}(n).
\tag{3}
\]

It is essential to take this limit in the full coefficient. Individual fixed-point terms need not have the same limit.

Every possible nonzero pole after the specialization has the form

\[
s=\frac{u-v}{M\alpha+N\beta},\qquad MN>0,
\]

for some chart and distinct colors. The denominator is a nonzero Gaussian integer, so its modulus is at least one; hence \(|s|\le r-1\). For each fixed coefficient there are only finitely many such poles. The full compact coefficient is regular at zero by the geometric comparison. Applying the residue theorem on the Riemann sphere to \(f_n(s)/s\), whose residue at infinity is \(-p_{rt}(n)\), proves (1).

This argument is restricted to trivial framing line bundles. Fixed chart-dependent shifts in the Coulomb parameters can change the limit at infinity and require separate treatment.

## Uniform pole count

The same source theorem supplies two useful bounds for the full compact coefficient. At fixed rank and fixed chart set, the order of a collided pole is bounded independently of the instanton number:

\[
\operatorname{ord}_p(f_n)\le t\binom r2.
\tag{4}
\]

Indeed, before restriction to the one-parameter VW locus the actual poles are simple along each Coulomb hyperplane. For a fixed unordered color pair and chart, at a nonzero point \(s=p\) there is at most one relevant signed lattice vector: \(\alpha,\beta\) are linearly independent over \(\mathbb R\), so \((u-v)/p=M\alpha+N\beta\) determines \((M,N)\) uniquely. Thus at most one simple divisor for that pair and chart passes through \(p\). Multiplying over charts proves (4); cancellations may lower the order.

A pole associated with the rectangle \((M,N)\) cannot appear before degree \(MN\). Consequently the number of distinct nonzero poles satisfies

\[
\#\operatorname{Pole}(f_n)
\le2t\binom r2\sum_{M=1}^n\left\lfloor\frac nM\right\rfloor
\le2t\binom r2n(1+\log n).
\tag{5}
\]

These are bounds for the summed compact coefficients, not for individual localization terms or formal quotients of series. In particular, taking a reciprocal series can increase coefficientwise pole orders. The rank-three quotient below therefore cannot simply inherit (4).

The bounds show that collision regularization needs a fixed number of derivatives for fixed rank and surface, although the number of collision locations grows. This is useful structure for a future majorant argument; it does not itself bound the derivative coefficients or the total residues exponentially.

## Isolated pole recursion

Let \(\mathcal C_{uv;M,N}\) denote the local finite-product residue coefficient, in the convention

\[
\operatorname{Res}_{a_u-a_v=M\epsilon_1+N\epsilon_2}Z(q)
=q^{MN}\mathcal C_{uv;M,N}\,Z(q;\widehat{\mathbf a}).
\]

Suppose a pole of the specialized compact product arises from one isolated local hyperplane, with \(d=a_u-a_v\) constant, \(\kappa=M\alpha+N\beta\), and \(p=d/\kappa\). The coordinate change is

\[
a_u-a_v-M\epsilon_1-N\epsilon_2=d-s\kappa.
\]

Thus the compact residue has the exact expression

\[
\operatorname{Res}_{s=p}\frac{F(q,s)}s
=-\frac{q^{MN}}{d}\,
\left.\mathcal C_{uv;M,N}
Z_\alpha(q;\widehat{\mathbf a})
\prod_{\beta\ne\alpha}Z_\beta(q;\mathbf a)\right|_{s=p}.
\tag{6}
\]

At order \(q^n\), the expression on the right only uses total degree \(n-MN\). This is a genuine degree-lowering relation. However, the changed Coulomb data generally do not retain the arithmetic progression \(a_j=j\), and only one chart is shifted. Equation (6) is therefore a recursion in an enlarged family of local data, not a closed scalar recurrence for the original compact series.

Even in rank two the new difference is \(M\epsilon_1-N\epsilon_2\), a lattice value outside the actual pole cone. The full coefficient is regular there, but individual localization terms can be singular. The generic lattice-separation estimates in Le Floch's convergence theorem cannot be applied directly at this shifted point. A bound for the grouped full coefficient is needed.

## Rank-three collision

At rank three take \(\mathbf a=(0,1,2)\), \((x,z,m)=(s,is,1)\), and set

\[
p=-\frac1{1+i}.
\]

At this point the two adjacent color differences \(-1\) both equal \(\epsilon_1+\epsilon_2\), while the difference \(-2\) equals \(2\epsilon_1+2\epsilon_2\). Hence multiple pole divisors meet. Their rectangle degrees are one, one and four. Numerator zeros delay the surviving singularity; they do not remove it altogether.

The exact calculation [residue-collision.py](residue-collision.py) sums the ordinary rank-three localization terms over \(\mathbb Q(i)(s)\). It gives

| Degree | Number of tuples | Nonzero tuple | Pole at \(p\) |
| --- | --- | --- | --- |
| 1 | 3 | 1 | None |
| 2 | 9 | 3 | None |
| 3 | 22 | 6 | \(1950(1-i)/(s-p)\) |
| 4 | 51 | 12 | \(8775i/(s-p)^2+O((s-p)^{-1})\) |

Run with:

```sh
uv run --with sympy python research/vafa-witten-s-duality-2/work/residue-collision.py
```

These are actual poles of the summed local coefficients. For the \(\mathbb P^2\) product, the other two charts have weights \((-s,(i-1)s)\) and \(((1-i)s,-is)\). At \(p\), their potential Coulomb-pole equations require mixed-sign lattice coordinates, so their full coefficients are regular. Therefore the compact \(q^4\) coefficient also has the double-pole leading term \(8775i/(s-p)^2\); lower-degree cross terms cannot cancel it.

The displayed calculation supplies a concrete obstruction to treating all specialized poles as simple. It does not determine the simple residue of the double pole or its contribution to the full signed sum.

The [blowup-ratio calculation](blowup-collision.md) shows that passing to the particular rank-three local quotient defining the missing universal datum does not remove this collision through degree four. Its fourth coefficient retains a double pole with leading coefficient \(-8775i\). This does not concern the full sum over exceptional degrees in the established blowup theorem.

## Grouping prescription

One may resolve a collision by perturbing the Coulomb parameters to \(a_j=j+\delta c_j\), with generic fixed \(c_j\). At each fixed degree, take a small \(s\)-circle around the chosen collision, enclosing every pole converging to it and no other pole. For small nonzero \(\delta\), apply the isolated formula to each enclosed pole and sum before sending \(\delta\to0\). The contour integral is regular in \(\delta\), so this sum has a well-defined limit equal to the residue of the collided rational coefficient.

Individual generic residues can diverge as \(\delta\to0\); cancellation in their sum is required. This prescription makes the algebraic recursion usable in principle at the VW point. It does not supply a uniform estimate in the instanton number.

The precise remaining analytic target is an exponential majorant for these grouped collision residues and their shifted lower-degree coefficients. A scalar recurrence or a representation that carries out the collision cancellation before taking absolute values would address that target. The rank-two eta product proves that cancellation can be sufficiently strong; the rank-three double pole explains why the generic recurrence alone does not yet provide it.
