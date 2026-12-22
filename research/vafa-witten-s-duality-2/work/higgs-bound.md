# Discriminant bound for canonical-valued Higgs pairs

Date: 2026-11-15. Status: new derivation, awaiting independent review. This is a bound and a local repair of a wall-finiteness argument, not a proof of S-duality.

## Result

Let $X$ be a smooth complex projective surface, $H$ ample, and $(E,\phi)$ a torsion-free slope-semistable pair of rank $r$ with $\phi:E\to E\otimes L$ for a line bundle $L$. Put $k=\max\{L\cdot H,0\}$ and use the normalized discriminant

$$
\Delta(E)=\frac{c_2(E)}r-\frac{r-1}{2r^2}c_1(E)^2.
$$

Then

$$
\boxed{\Delta(E)\geq-\frac{r^2-1}{24}\frac{k^2}{H^2}.}
\tag{1}
$$

The estimate applies to the task's $L=K_X$ pairs. It is sharp when $K_X$ is ample and $H=K_X$. In particular, replacing its right-hand side by zero is generally incorrect.

## Derivation

Take the ordinary sheaf Harder–Narasimhan filtration of $E$, with torsion-free slope-semistable quotients $Q_i$ of ranks $r_i$ and strictly decreasing slopes $\mu_i=c_1(Q_i)\cdot H/r_i$.

Every adjacent gap satisfies $\mu_i-\mu_{i+1}\leq k$. Indeed, if $\mu_i>\mu_{i+1}+L\cdot H$, the standard vanishing of morphisms from larger minimum slope to smaller maximum slope gives

$$
\operatorname{Hom}(E_i,(E/E_i)\otimes L)=0.
$$

The filtration term $E_i$ would then be $\phi$-invariant. Its slope is strictly greater than that of $E$, contradicting pair semistability. If $L\cdot H\leq0$, this excludes every nontrivial HN filtration and $E$ is itself slope-semistable.

Write $x_i=c_1(Q_i)/r_i$ and $p_i=r_i/r$. Additivity of the Chern character gives the identity

$$
\Delta(E)=\sum_i p_i\Delta(Q_i)
-\frac12\sum_{i<j}p_ip_j(x_i-x_j)^2.
\tag{2}
$$

Ordinary sheaf Bogomolov gives $\Delta(Q_i)\geq0$. The Hodge index theorem gives

$$
(x_i-x_j)^2\leq\frac{(\mu_i-\mu_j)^2}{H^2}.
$$

Repeat each slope $\mu_i$ exactly $r_i$ times, obtaining a decreasing list $\nu_1,\ldots,\nu_r$. Consecutive entries differ by at most $k$, including repetitions, so $|\nu_a-\nu_b|\leq |a-b|k$. Consequently

$$
\begin{aligned}
\sum_{i<j}p_ip_j(\mu_i-\mu_j)^2
&=\frac1{r^2}\sum_{a<b}(\nu_a-\nu_b)^2\\
&\leq\frac{k^2}{r^2}\sum_{a<b}(a-b)^2
=\frac{r^2-1}{12}k^2.
\end{aligned}
$$

Substitution in (2) proves (1). Only ordinary sheaf Bogomolov, the HN filtration, the slope Hom vanishing, and Hodge index are used. In particular, this does not invoke the Bogomolov inequality for $\Omega_X^1$-valued Higgs sheaves. The distinction in the twisting bundle is essential.

The same slope argument also bounds $\mu_{\max,H}(E)$ in terms of the fixed total slope, $r$, and $L\cdot H$. Thus ordinary boundedness results for torsion-free sheaves with fixed Chern character and bounded maximum slope supply boundedness at a fixed polarization for the underlying sheaves of these pairs.

## Sharp example

Suppose $K=K_X$ is ample. Set

$$
E=\bigoplus_{j=0}^{r-1}K^{\otimes j},
$$

and let $\phi$ map the summand $K^{\otimes j}$ identically onto the summand $K^{\otimes(j-1)}\otimes K$ of $E\otimes K$ for $j>0$, and map the $j=0$ summand to zero. This is trace-free and regular nilpotent at the generic point.

A regular nilpotent Jordan block over the function field has exactly one invariant subspace of each dimension. Hence every rank-$s$ invariant subsheaf is contained in $\bigoplus_{j=0}^{s-1}K^{\otimes j}$ after saturation. Its slope is at most $(s-1)K\cdot H/2$, which is strictly smaller than $(r-1)K\cdot H/2$. The pair is slope-stable, and therefore Gieseker-stable, for every ample $H$.

Its Chern character satisfies

$$
c_1(E)=\frac{r(r-1)}2K,
\qquad
\operatorname{ch}_2(E)=\frac{r(r-1)(2r-1)}{12}K^2,
\qquad
\Delta(E)=-\frac{r^2-1}{24}K^2.
$$

Taking $H=K$ gives equality in (1). The rank-two example is $E=\mathcal O_X\oplus K_X$, with $c_2=0$ and $\Delta=-K_X^2/8$.

## Finite enlarged wall set

Let $\mathcal K$ be a compact set in the interior of the ample cone and fix a total Chern character $\alpha$ of rank $r$. The bound (1) is uniform on $\mathcal K$ and over ranks $1,\ldots,r$: choose $C$ with $\Delta(F)\geq-C$ for every relevant semistable factor.

For a decomposition $\alpha=\beta_1+\beta_2$ with positive ranks $r_1,r_2$ and $\Delta(\beta_i)\geq-C$, write $d=c_1(\beta_1)/r_1-c_1(\beta_2)/r_2$. If $d\cdot H=0$ at some $H\in\mathcal K$, then

$$
\Delta(\alpha)=\frac{r_1}r\Delta(\beta_1)+\frac{r_2}r\Delta(\beta_2)-\frac{r_1r_2}{2r^2}d^2
$$

implies a uniform lower bound on $d^2$. Hodge index gives $d^2<0$ unless $d=0$. Compactness of $\mathcal K$ makes the negative forms on the varying hyperplanes $H^\perp$ uniformly negative definite: for any fixed Euclidean norm, $-d^2\geq\epsilon\|d\|^2$ whenever $d$ is perpendicular to some $H\in\mathcal K$, for one $\epsilon>0$. Thus $d$ has bounded Euclidean norm. Its denominator divides $r_1r_2$, which ranges over a finite list. Only finitely many such rational lattice vectors, hence finitely many proper walls, occur.

The same argument for each possible intermediate total class supplies the usual filtration-level enlargement if needed in a wall-crossing construction. The displayed proof establishes finiteness of walls defined by semistable two-factor decompositions of a fixed class; it does not by itself establish every stack-theoretic hypothesis of a wall-crossing theorem.

## Application to the source

The primary source [Kuhn–Liu–Thimm, arXiv:2512.23012v1](https://arxiv.org/abs/2512.23012v1) states polarization independence for $p_g>0$, including wall polarizations and slope stability. In its [pinned source](source/klt-2512.23012v1/README.md), the proof of `vw:lem:finite-dominant-wcs-at-alpha`, around lines 484–499, uses $\Delta\geq0$ for canonical-valued Higgs factors. The sharp example above shows that auxiliary assertion fails for general type surfaces. It does not disprove the stated polarization-independence result or the task's S-duality conjecture.

Replacing the wall definition's zero bound by the uniform negative bound (1) restores the finite-wall argument at the numerical level. The fixed-polarization slope/Gieseker comparison is especially useful for [representative independence](stability.md); it does not require crossing an interval of polarizations. K3 has $K=0$, so ordinary discriminant nonnegativity already holds there.

For comparison, [Langer, *Bogomolov's inequality for Higgs sheaves in positive characteristic*, Theorem 6](https://doi.org/10.1007/s00222-014-0534-z) also treats weaker discriminant estimates through slope bounds. The argument above states the precise constant and twisting convention needed here directly; the source is not being used to identify canonical-valued pairs with cotangent-valued Higgs sheaves.

## Polar support

For the task's $K_X$-valued Gieseker-semistable pairs, slope semistability and (1) imply that a nonzero SU coefficient has exponent

$$
\lambda=r\Delta(E)-\frac{r e(X)}{24}
\geq-\frac r{24}\left(e(X)+(r^2-1)\frac{(K_X\cdot H)^2}{H^2}\right).
\tag{3}
$$

Here $p_g>0$ ensures $K_X\cdot H\geq0$. For fixed determinant the permitted exponents differ by integers, so there are only finitely many negative powers. The same bound works uniformly for any choice of algebraic flux representatives. The sharp example attains the support bound when $K_X$ is ample and $H=K_X$ at the level of stable objects; this does not assert that its virtual contribution is nonzero.

This removes an elementary support issue. It does not bound the growth of the positive-degree coefficients, and therefore does not prove any of the analytic clauses of the conjecture.
