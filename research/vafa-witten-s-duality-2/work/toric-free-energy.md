# Toric finite part and self-dual evaluation

Date: 2026-11-15. Status: new formal derivation, awaiting independent review. The general-rank series isolated below remains open. The [rank-three continuation](rank-three-convergence.md) now evaluates its connected contour expression at $r=3$ and proves positive cusp-convergence radius for $R_3$, $\overline B_3$ and $J$; the quadratic identity and global continuation remain unproved.

## Result

Let \(Z_r(q;x,z;m)\) be the cohomological adjoint Nekrasov series in the conventions of [the analytic note](convergence.md), with arithmetic framing \(a_j=jm\), \(0\le j<r\). Write \(P(q)=\prod_{n\ge1}(1-q^n)\). There is an exact self-dual evaluation

\[
\boxed{
Z_r(q;\hbar,-\hbar;m)
=P(q^r)^{r^2m^2/\hbar^2-1}.
}
\tag{1}
\]

For mass one define the coefficientwise finite part

\[
\Psi_r(q;b)=\operatorname{CT}_{s=0}\log Z_r(q;s,bs;1).
\]

The toric comparison and zero-degree blowup ratio imply, without assuming a complete small-equivariant-parameter expansion,

\[
\boxed{
\Psi_r(q;b)=F_r(q)+R_r(q)\frac{(1+b)^2}{b},
\qquad F_r(q)=-\log P(q^r).
}
\tag{2}
\]

Here

\[
\boxed{
\log\overline A_r=12F_r,
\qquad
\log\overline B_r=R_r-F_r,
\qquad
\log J_r=F_r-R_r.
}
\tag{3}
\]

The bars denote the universal series with constant term one, and \(J_r=\overline B_r^{-1}\) is the individual zero-exceptional-degree blowup ratio. Thus the missing rank-three datum is exactly one refined finite-part coefficient. The prepotential and the self-dual genus-one coefficient do not determine it.

## Partition collapse

At \(x=\hbar,z=-\hbar\), let

\[
h_{\lambda\mu}(i,j)=\lambda_i-j+\mu'_j-i+1
\]

be the relative hook. For neighboring colors, one of the two adjoint numerator factors becomes \(-\hbar h_{\lambda\mu}(i,j)\). If two neighboring partitions differ, take their first differing row \(i\), and call the larger row length \(\lambda_i>\mu_i\). At the rightmost box \((i,\lambda_i)\), the arm is zero. Earlier rows agree, so \(\mu'_{\lambda_i}=i-1\). The relative hook is therefore zero. This produces a zero numerator factor.

For generic \(\hbar/m\), the corresponding denominator is nonzero, and no other denominator vanishes. Therefore only tuples with

\[
\lambda_0=\lambda_1=\cdots=\lambda_{r-1}=\lambda
\]

survive. The equality holds as a rational identity, so choosing generic parameters entails no loss.

For a box of \(\lambda\) with ordinary hook length \(h\), put \(t=\hbar h/m\). The product of all color factors telescopes:

\[
\prod_{d=-(r-1)}^{r-1}
\left(\frac{(d-t-1)(d-t+1)}{(d-t)^2}\right)^{r-|d|}
=\frac{t^2-r^2}{t^2}.
\]

Consequently

\[
Z_r(q;\hbar,-\hbar;m)
=\sum_\lambda q^{r|\lambda|}
\prod_{\square\in\lambda}
\left(1-\frac{r^2m^2}{\hbar^2h(\square)^2}\right).
\]

The Nekrasov–Okounkov hook identity, [equation (6.12)](https://arxiv.org/html/hep-th/0306238#S6.SS2), gives (1). This derivation concerns the instanton series; no classical or one-loop prefactor is included. In particular,

\[
\log Z_r(q;\hbar,-\hbar;m)
=\frac{r^2m^2}{\hbar^2}\log P(q^r)-\log P(q^r).
\]

Both coefficients are convergent series for \(|q|<1\). This exact slice does not control the neighboring anisotropic direction.

## Rational finite part

For each fixed \(q\)-degree, \(\Psi_r(q;b)\) is a rational function of \(b\). Before cancellation, all denominators that can give poles in \(b\) at the finite part arise from self-color hook factors

\[
-\ell+b(A+1),\qquad-(\ell+1)+bA,
\]

where \(A,\ell\ge0\). Thus their finite zeros lie on the nonnegative real axis. Off-diagonal denominator factors have a nonzero integer constant term in \(s\), so expansion at zero introduces no additional \(b\)-denominator. Taking the formal logarithm, products and finite parts preserves this pole-location restriction.

Swapping the two coordinate axes gives

\[
\Psi_r(b^{-1})=\Psi_r(b).
\tag{4}
\]

The constant term is unchanged when the scaling variable is multiplied by a nonzero constant, so this identity applies to the chosen definition of the finite part.

The supplied [Arbesfeld–Kool–Laarakker comparison](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), Proposition `prop:main` and equation `eqn:univdef`, identifies the coefficientwise zero-exceptional-degree blowup ratio with \(\overline B_r^{-1}\), as derived in the [old rank-three note](../../vafa-witten-s-duality/work/rank-three-route.md). Its two replacement charts have weights \((x,z-x)\) and \((x-z,z)\). Taking logarithms and finite parts gives

\[
\Psi_r(b-1)+\Psi_r\left(\frac b{1-b}\right)-\Psi_r(b)
=-\log\overline B_r.
\tag{5}
\]

This is an identity of rational functions of \(b\), coefficient by coefficient in \(q\).

Suppose a coefficient of \(\Psi_r\) had a positive finite pole, and let \(p\) be its largest such pole. At \(b=p+1\), the first term of (5) has a pole, while the third does not by maximality. The second term is evaluated at \(-(p+1)/p<0\), where it is regular. This is impossible. Therefore each coefficient has poles only at zero and infinity and is a Laurent polynomial.

If its polynomial degree at infinity were \(k\ge2\), then \(\Psi_r(b-1)-\Psi_r(b)\) would have a nonzero term of degree \(k-1\), while the other term tends to the finite value \(\Psi_r(-1)\). Equation (5) again gives a contradiction. Symmetry (4) now forces

\[
\Psi_r(q;b)=u_r(q)(b+b^{-1})+v_r(q).
\]

By (1), its value at \(b=-1\) is \(F_r=-\log P(q^r)\). Substituting into (5) shows \(-\log\overline B_r=v_r-3u_r\). Taking \(R_r=u_r\) proves (2) and the second identity of (3).

This proof determines the finite part directly. It does not require a theorem asserting that \(xz\log Z_r\) is jointly regular at \((x,z)=(0,0)\).

## Compact extraction

For a projective toric surface with fixed-point tangent weights \((x_\alpha,z_\alpha)\), equivariant localization gives

\[
\sum_\alpha1=e(S),
\qquad
\sum_\alpha\frac{(x_\alpha+z_\alpha)^2}{x_\alpha z_\alpha}=K_S^2.
\]

The compact product has a regular coefficientwise limit. Its logarithmic limit is therefore the sum of the finite parts, and (2) yields

\[
\log\mathsf G_{S,0}=e(S)F_r+K_S^2R_r
=12\chi(\mathcal O_S)F_r+K_S^2(R_r-F_r).
\]

Comparing two toric surfaces with independent pairs \((\chi,K^2)\), for example \(\mathbb P^2\) and \(\mathbb P^1\times\mathbb P^1\), proves the first identity of (3) as well. This recovers the known \(\overline A_r=P(q^r)^{-12}\) while identifying the other universal coefficient as a precisely defined anisotropic response.

## Second derivative target

Since \(\frac{d^2}{db^2}((1+b)^2/b)|_{b=-1}=-2\),

\[
\boxed{
R_r(q)=-\frac12\operatorname{CT}_{s=0}
\left.\frac{\partial^2}{\partial b^2}\log Z_r(q;s,bs;1)\right|_{b=-1}.
}
\tag{6}
\]

Coefficientwise differentiation and finite-part extraction commute here: the possible \(b\)-poles lie on the nonnegative real axis, a fixed positive distance from \(-1\).

This turns the unknown function into a second derivative of a completely evaluated specialization. In an individual localization term, every zero numerator at \(b=-1\) contributes at least one power of \(b+1\). Thus only tuples with at most two such zeros can contribute to the second derivative of \(Z_r\). The logarithmic derivative also uses the first derivative and the explicitly known base value. This is a more restrictive combinatorial sum than the unrestricted colored-partition expansion, but its evaluation and coefficient-growth bound remain to be established.

For orientation, the one-box expression at rank \(r>1\) is

\[
[q]Z_r=\frac{r(x-1)(z-1)(x+z)}{xz(r-1+x+z)},
\]

so \([q]R_r=-r^2/(r-1)^2\), and \([q]J_r=r^2/(r-1)^2\). In rank three this is \(9/4\), matching the normalization in the old missing-quadratic identity.

## Literature boundary

The source search does not supply an all-rank theorem evaluating (6). [Nakajima–Yoshioka, math/0311058](https://arxiv.org/html/math/0311058), Theorem 5.5 and §7, concern the pure-gauge integrand, with the explicit gravitational evaluation restricted to rank two. [Nekrasov–Okounkov](https://arxiv.org/html/hep-th/0306238) identifies the adjoint prepotential but does not give the needed refined finite part. [John–Mahato–Raman, arXiv:2208.00969v1](https://arxiv.org/html/2208.00969v1), equations (30), (33) and §6, supplies higher-rank gravitational candidates and finite-order comparisons, while leaving an all-instanton derivation open.

Those physical gravitational formulas also shift the mass by half the sum of equivariant parameters. Such a shift changes the second derivative in (6). The present definition keeps the VW mass and arithmetic framing fixed throughout, so importing a shifted-mass formula requires an explicit translation.

Proving positive radius for \(R_r\) would establish cusp convergence for \(\overline B_r\), but not automatically for every line-bundle-dependent universal function or the full SU/PSU partition function. Evaluating \(R_3\) by the old quadratic formula would settle the complete rank-three vertical expression, with the horizontal and twisted contributions still separate.
