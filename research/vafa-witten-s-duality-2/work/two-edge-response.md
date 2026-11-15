# Connected response of two distinct edges

Date: 2026-11-15. Status: new all-size evaluation and convergence theorem for one complete connected sector, awaiting independent review. The full rank-three response \(R_3\) remains unresolved.

## Result

The rank-three second shape derivative has a sector in which one ribbon is added on each of the two color edges. Including the corresponding mixed connected subtraction, its NO-normalized Laurent constant has an explicit convergent double-contour expression. The result includes every common background partition, every pair of ribbon lengths, and the contact terms where the second move uses the particle created by the first.

Let \(u=1/s\), \(Q=q^3\), and let \(\mathcal F_{1,2}(q,u)\) and \(\mathcal F_{2,1}(q,u)\) be the normalized one-ribbon first-derivative branches from [the ribbon trace](ribbon-trace.md): their color-block sizes are respectively \((a,b)=(1,2)\) and \((2,1)\). Let \(\mathcal T_{12}(q,u)\) be the normalized second-derivative sum over all chains

\[
\lambda\subset\mu\subset\nu,
\qquad \mu/\lambda\text{ and }\nu/\mu\text{ ribbons}.
\]

Define this sector's contribution to \(R_3\) by

\[
R_{12}(q)=-\frac12\operatorname{CT}_{u=\infty}
\left(\mathcal T_{12}-2\mathcal F_{1,2}\mathcal F_{2,1}\right).
\tag{1}
\]

Using the already evaluated classical profile \(\mathcal Y\) and connected profile covariance \(\mathcal C\) from [the bulk profile calculation](classical-profile.md), put

\[
\mathcal R_1(\zeta_1;Q)=
\frac{\mathcal Y(\zeta_1-2;Q)\mathcal Y(\zeta_1+3;Q)}
{\mathcal Y(\zeta_1;Q)\mathcal Y(\zeta_1+1;Q)},
\]

\[
\mathcal R_2(\zeta_2;Q)=
\frac{\mathcal Y(\zeta_2-1;Q)\mathcal Y(\zeta_2+3;Q)}
{\mathcal Y(\zeta_2;Q)\mathcal Y(\zeta_2+2;Q)}.
\]

Let \(\varepsilon=(1,1,-1,-1)\),

\[
\boldsymbol\kappa_1=(\zeta_1-2,\zeta_1+3,\zeta_1,\zeta_1+1),
\quad
\boldsymbol\kappa_2=(\zeta_2-1,\zeta_2+3,\zeta_2,\zeta_2+2),
\]

\[
\mathcal C_{12}(\zeta_1,\zeta_2;Q)
=\sum_{i,j=1}^4\varepsilon_i\varepsilon_j
\mathcal C(\kappa_{1,i},\kappa_{2,j};Q),
\]

and define the rational interaction

\[
H(\delta)=\frac1{\delta^2}+\frac1{(\delta+1)^2}
-\frac1{(\delta-1)^2}-\frac1{(\delta+2)^2}.
\]

Then

\[
\boxed{
\begin{aligned}
R_{12}(q)=-\operatorname{CTRes}_{\zeta_1,\zeta_2}
\Big[&\big(\mathcal C_{12}(\zeta_1,\zeta_2;q^3)
+H(\zeta_2-\zeta_1)\big)\\
&\times\log\big(1-q^2\mathcal R_1(\zeta_1;q^3)\big)
\log\big(1-q\mathcal R_2(\zeta_2;q^3)\big)\Big].
\end{aligned}
}
\tag{2}
\]

Here \(\operatorname{CTRes}\) means the ordinary double contour integral divided by \((2\pi i)^2\), with differentials \(d\zeta_1d\zeta_2\), on fixed circles

\[
0<|\zeta_1|=\rho_1<|\zeta_2|=\rho_2,
\qquad \rho_1+\rho_2<\frac12.
\tag{3}
\]

The second circle encloses the contact divisor \(\zeta_2=\zeta_1\). The shifted interaction poles at differences \(-1,1,-2\) remain outside. This convention is part of the formula.

The right side is holomorphic for sufficiently small \(|q|\). In particular, the complete connected sector (1) has positive cusp-convergence radius.

## Exact two-ribbon interaction

Suppose the first ribbon is a Maya move \(p\to p+L\), and the second is \(q_0\to q_0+M\) in the intermediate partition \(\mu\). Set \(d=p-q_0\). For the Ext polynomials of the ribbon note, define

\[
\Gamma(t)=\frac{N_{\nu\lambda}(t)N_{\mu\mu}(t)}
{N_{\mu\lambda}(t)N_{\nu\mu}(t)}.
\]

Their relative-hook character is bilinear in the two Maya occupation sets. Changing the two sets by these single moves therefore gives the exact four-factor expression

\[
\boxed{
\Gamma(t)=\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)}.
}
\tag{4}
\]

Dividing the explicit two-edge kernel (10) of the ribbon note by the two one-edge kernels yields

\[
\frac{\ddot W_{\lambda,\mu,\nu}}{D_\lambda(3u)}
=2K_{1,2}(\lambda,\mu;u)K_{2,1}(\mu,\nu;u)
\frac{\Gamma(u)\Gamma(3u)}{\Gamma(2u)^2}.
\tag{5}
\]

This is an algebraic identity, not a probabilistic independence assumption. The factor two is the second derivative of the two simple numerator zeros.

The first move changes the base profile by

\[
\frac{Y_\mu(z)}{Y_\lambda(z)}
=\frac{(z+p+L)(z+p-1)}{(z+p+L-1)(z+p)}.
\]

Consequently, for \(P_{M,\lambda}(z)=\prod_{j=0}^{M-1}Y_\lambda(z-j)\),

\[
\frac{P_{M,\mu}(z)}{P_{M,\lambda}(z)}
=\frac{(z+p+L)(z+p-M)}{(z+p+L-M)(z+p)}.
\tag{6}
\]

At the second endpoint \(z_2=-q_0\), this is \(\Gamma(t)^{-1}\) after shifting \(z=z_2+t\). Substituting (6) into the second one-ribbon contour replaces its \(\mu\)-profile by the \(\lambda\)-profile and changes the interaction in (5) to

\[
\boxed{I=\frac{\Gamma(0)\Gamma(u)}{\Gamma(-u)\Gamma(2u)}.}
\tag{7}
\]

The two profile factors now use the same NO background, which is precisely the form treated by the connected trace calculation.

## Contact prescription

The detailed finite-endpoint derivation is recorded in [the double-ribbon kernel note](double-ribbon-kernel.md). It is useful to spell out why (7) does not discard overlapping moves.

Before extracting the mass Laurent coefficient, choose the first endpoint contour to enclose the unshifted zeros of \(P_{L,\lambda}\). After its residue at \(z_1=-p\), choose the second contour outside the first, enclosing the unshifted zeros of \(P_{M,\mu}\). Equation (6) is an exact equality of rational functions. Its extra zeros create precisely the legal moves involving the newly created particle; its poles cancel the vacated or newly occupied positions which are no longer legal.

In the common-background form these contacts appear as the unshifted factors of \(\Gamma(0)\), including poles at \(z_2=z_1-L\) and \(z_2=z_1+M\). The remaining factors of (7) have nonzero mass shifts. For each fixed coefficient and fixed pair \((L,M)\), the scaled nested circles (3), with \(u\) formally large, include the unshifted contacts and exclude those mass-shifted poles. Thus the iterated contour is exactly the sum over all legal consecutive ribbon moves, including contacts. It is not a sum restricted to disjoint moves in the original background.

## Laurent constant and connected subtraction

Center both endpoint variables:

\[
z_1=\frac{L+1}{2}+u\zeta_1,
\qquad
z_2=\frac{M+1}{2}+u\zeta_2,
\qquad \delta=\zeta_2-\zeta_1.
\]

Then (4) becomes

\[
\Gamma(cu)=
\frac{u^2(c+\delta)^2-(L-M)^2/4}
{u^2(c+\delta)^2-(L+M)^2/4}.
\]

Hence

\[
I=1+\frac{LM}{u^2}H(\delta)+O(u^{-4}).
\tag{8}
\]

The two endpoint differentials supply \(u^2\). The full NO expectation of the common-background profile product has leading term \(\mathcal R_1^L\mathcal R_2^M\). At relative order \(u^{-2}\), it contains all the single-profile corrections from each one-ribbon trace, plus the cross-cumulant

\[
LM\,\mathcal C_{12}.
\]

The single-profile corrections include the mean term \(L_1\), self-covariance, the symmetric finite shifts of the \(L\) or \(M\) profile arguments, and the two one-ribbon prefactors. Every one of these also occurs in the product of the two separately normalized one-ribbon traces. Therefore the subtraction in (1) cancels them exactly, along with the leading \(u^2\) term.

For fixed lengths, the remaining Laurent constant is

\[
\operatorname{CT}_{u=\infty}
\left(\mathcal T_{12}^{L,M}-2\mathcal F_{1,2}^{L}\mathcal F_{2,1}^{M}\right)
=\frac{2}{LM}\operatorname{CTRes}_{\zeta_1,\zeta_2}
\mathcal R_1^L\mathcal R_2^M
\big(\mathcal C_{12}+H\big).
\tag{9}
\]

The physical degrees of the ribbons are \(2L\) and \(M\). Summing (9) with weight \(q^{2L+M}\), and using \(\sum_{L\ge1}X^L/L=-\log(1-X)\), proves (2) with the factor \(-1/2\) in (1).

## Convergence and scope

The classical profile and covariance are given by explicit convergent theta-kernel contours. On the compact endpoint circles (3), all four shifted profile arguments stay away from zero. Their auxiliary circles can be chosen uniformly, and a sufficiently small common radius in \(Q\) makes all profile expressions holomorphic and bounded. The difference \(\delta\) stays away from zero on the integration contours, while the shifted poles of \(H\) are excluded by (3).

Decrease \(|q|\) further until both \(|q^2\mathcal R_1|<1\) and \(|q\mathcal R_2|<1\) uniformly. The logarithm series then converge normally, proving holomorphy and a positive convergence radius. This argument performs the connected subtraction before taking bounds. It does not estimate the two large raw terms separately.

The result is one complete connected component of the second derivative defining \(R_3\). It leaves the equal-partition response, the one-edge single-transfer second derivative, the two-transfer contribution on the same edge, and their remaining connected subtractions to assemble. It proves neither the old rank-three quadratic identity nor the full SU/PSU S-transformation.
