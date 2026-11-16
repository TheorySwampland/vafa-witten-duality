# Folded quantum Ward identity

Date: 2026-11-15. Status: exact rank-three next-order Ward identity with an explicitly summed auxiliary hook insertion, awaiting independent review. Its identification with the remaining common period of the refined response is separate and is not assumed.

## Source and normalization

The affine-$A_0$ $qq$-character identity is polynomiality of a normalized average, with rank entering through the degree of the $Y$ observable. The finite-parameter formula is [Nekrasov, equation (153), with the polynomiality statement (147)](https://arxiv.org/html/1512.05388v2). The geometric regularity proof is supplied by [the companion crossed-instanton paper](https://arxiv.org/html/1701.00189v3), using [the compactness theorem](https://arxiv.org/html/1608.07272v2). This is a coefficientwise theorem at generic parameters, followed by rational specialization, not a convergence assertion uniform in the equivariant parameter.

[Grekov–Nekrasov, equations (35)–(37)](https://arxiv.org/html/2403.07168v1#S3) use its normalized rank-one form. In the auxiliary partition sum, the mass and the self-dual parameter are interchanged. The exact auxiliary normalization at mass $m$ is $P(r)^{\hbar^2/m^2-1}$. This fixes the sign of the $\log P$ term below. Their main factorization (42) retains this normalization; the appendix's displayed (97) and (100) use different normalized/unnormalized conventions, so the calculation below uses the direct product identity instead.

All statements in this note concern $\epsilon_1=-\epsilon_2=\hbar$. A transverse Jack-shape derivative cannot be inferred merely by identifying an unrefined genus-one coefficient. The purpose of the folding is to give an explicit observable relation which can be compared to the already evaluated refined energy.

## Product and exact folding

For any commuting scalar function $Y$, define

\[
\mathscr F_{r,m}[Y](x,z)
=Y(x)\prod_{n\ge0}\left(1-zr^n\frac{Y(x+(n+1)m)}{Y(x+nm)}\right)
\prod_{n\ge1}\left(1-z^{-1}r^n\frac{Y(x-nm)}{Y(x-(n-1)m)}\right).
\tag{1}
\]

The Frobenius expansion identifies (1) with the theta transform of the unnormalized uniform auxiliary-partition sum. It is an algebraic product identity and applies before taking an outer expectation.

Set $Q=q^3$ and $Y_3(x)=Y(x)Y(x-1)Y(x-2)$. Splitting the activity index into its three residue classes gives the pointwise identity

\[
\boxed{
\mathscr F_{q,1}[Y_3](x,z)
=\prod_{r=0}^2\mathscr F_{Q,3}[Y](x+r-2,q^rz).
}
\tag{2}
\]

Indeed, $Y_3(x+n+1)/Y_3(x+n)=Y(x+n+1)/Y(x+n-2)$. Write $n=3k+r$ in both positive-particle and negative-hole factors of (1); the prefactors multiply to $Y_3(x)$ as well. No limit-shape substitution is used in (2).

For the outer self-dual rank-one NO measure of mass three and nome $Q$, its classical profile obeys

\[
K_r(x,z):=\mathscr F_{Q,3}[Y](x+r-2,q^rz)
=U_r(x,z)\theta_Q(q^rz),
\quad U_r=x+r-2+T_Q(q^rz).
\tag{3}
\]

Since $\prod_{r=0}^2\theta_Q(q^rz)=\theta_q(z)$, the classical rank-three product is $K=\theta_q(z)U_0U_1U_2$.

## Exact rank-three character polynomial

At the arithmetic framing $(0,1,2)$ and self-dual weights, the rank-three partition sum collapses to the NO measure of mass three with nome $Q$. The rank-three observable is exactly $Y_3$ in (2). The specialization is legitimate coefficientwise for generic $\hbar$ and spectral parameter: the character insertion does not cancel the framing-independent zeros of unequal colored partitions.

Put $t=x-1$ and $\mathsf S(r)=\sum_{n\ge1}nr^n/(1-r^n)$. The normalized character polynomial is exactly

\[
\boxed{
P_{3,\hbar}(t)=t^3-(p_0+\hbar^2p_2)t,
\quad
p_0=1+3\mathsf S(q)-27\mathsf S(Q),
\quad p_2=3\bigl(\mathsf S(Q)-\mathsf S(q)\bigr).
}
\tag{4}
\]

For a derivation, let $N=|\lambda|$ in the outer NO ensemble and $M=|\nu|$ in the auxiliary ensemble. Expansion of the fixed-partition observable at infinity gives

\[
Y_3(t+1)=t^3-(1+3\hbar^2N)t-6\hbar^3\sum_{\lambda}c+O(t^{-1}).
\]

The auxiliary corner moments are $\sum\varepsilon c=0$, $\sum\varepsilon c^2=2M$, and $\sum\varepsilon c^3=6\sum_\nu c$. Thus its boundary product has linear coefficient $-(1+3M+3\hbar^2N)$; its constant term is odd under transposition. Both measures are transposition invariant. Their exact size means are

\[
\langle N\rangle=(1-9/\hbar^2)\mathsf S(Q),\qquad
\langle M\rangle=(1-\hbar^2)\mathsf S(q).
\]

Polynomiality removes all negative spectral powers, proving (4) at every nome degree. This is an expansion in the spectral variable, not a finite instanton coefficient test.

The order-$\hbar^2$ part of its theta transform is

\[
\Delta K=-p_2(t+D_z)\theta_q(z).
\]

Because $\sum_rU_r=3(t+D_z\log\theta_q)$, its normalized form is particularly simple:

\[
\boxed{
\frac{\Delta K}{K}
=\bigl(\mathsf S(q)-\mathsf S(Q)\bigr)
\sum_{0\le r<s\le2}\frac1{U_rU_s}.
}
\tag{5}
\]

## Summing the auxiliary hook insertion

For a Maya occupation configuration $n_p$, the inverse-square hook statistic is

\[
H_\nu=\sum_{\square\in\nu}h(\square)^{-2}
=\sum_{p>q}\frac{n_p(1-n_q)}{(p-q)^2}.
\tag{6}
\]

This identity follows from the occupied-position/hole bijection for hooks. It is invariant under the common charge translation used in the Frobenius theta transform.

In the product (1), the transformed auxiliary occupations are independent. Define, for every integer $p$,

\[
a_p=q^p\frac{Y(x+p+1)}{Y(x+p-2)},\qquad r_p=za_p,
\qquad \rho_p=-\frac{r_p}{1-r_p}.
\tag{7}
\]

For $p\ge0$, $\rho_p$ is the particle mean; for $p<0$, $1-\rho_p$ is the hole mean. The full auxiliary insertion is therefore exactly

\[
\boxed{
H_q(x,z)=\sum_{p>l}\frac{\rho_p(1-\rho_l)}{(p-l)^2}.
}
\tag{8}
\]

It is an explicit sum over one-particle means, not an unevaluated partition covariance. The tails converge normally away from activity poles because $r_p$ tends geometrically to zero or infinity in the two directions.

Write $p=3k+r$, $r=0,1,2$. The occupations within one residue class are precisely those of the corresponding factor in (2). Hence

\[
H_q=\frac19\sum_{r=0}^2H_{Q,r}+H_{\rm cross},
\]

\[
\boxed{
H_{\rm cross}
=\sum_{\substack{n>0\\3\nmid n}}\frac1{n^2}
\sum_{p\in\mathbb Z}\rho_{p+n}(1-\rho_p).
}
\tag{9}
\]

The same-residue terms in (8) carry the factor $1/9$ from their hook distance. This factor is essential for the cancellation below.

## Folded next-order equation

Let $\mathcal C_{rs}^{\mathscr F}$ denote the coefficient of $\hbar^2$ in the connected covariance of the logarithms of the two random products on the right of (2). It is explicitly determined by the already evaluated NO profile covariance. More concretely, if $\gamma_{k,r}=\rho_{3k+r}-\mathbf1_{k<0}$, then the linear charge of the $r$th logarithm on $\log Y(x+r-2+3k)$ is

\[
j_{k,r}=\mathbf1_{k=0}+\gamma_{k-1,r}-\gamma_{k,r}.
\]

Thus $\mathcal C_{rs}^{\mathscr F}=\sum_{k,l}j_{k,r}j_{l,s}\mathcal C(x+r-2+3k,x+s-2+3l)$ in the source's plus-profile convention. The sums are normally convergent on admissible domains, or coefficientwise formal in the nome.

The finite-$\hbar$ rank-one Ward formula gives the correction $(\log P(Q)+H_{Q,r})/9$ to each factor's normalized mean. The rank-three formula gives $\log P(q)+H_q+\Delta K/K$ to their product. Subtracting the three one-factor equations, and using (9), proves

\[
\boxed{
\sum_{0\le r<s\le2}\mathcal C_{rs}^{\mathscr F}
=\log P(q)-\frac13\log P(Q)
+H_{\rm cross}
+\bigl(\mathsf S(q)-\mathsf S(Q)\bigr)
\sum_{r<s}\frac1{U_rU_s}.
}
\tag{10}
\]

The individual genus-one means cancel in this equation. All auxiliary inverse-hook insertions have been summed explicitly, and the only polynomial correction is the known scalar term (5). Formula (10) is the concrete all-instanton consequence of the folded quantum Ward identity.

## Physical ratios and the marked pinch

The exact spectral Ward equation gives $Y(\kappa)/Y(\kappa-3)=z_*(\kappa)$. Thus (7) becomes

\[
a_p=q^pz_*(x+p+1),\qquad
\frac{a_{p+n}}{a_p}
=\mathsf X_n(x+p+1),\quad
\mathsf X_n(\kappa)=q^n\frac{z_*(\kappa+n)}{z_*(\kappa)}.
\tag{11}
\]

For $n=1,2$, these are exactly the physical logarithmic symbols, including their powers of $q$.

In the vacuum fugacity chamber, the Laurent prescription has $\operatorname{CT}_z\rho_p=\mathbf1_{p<0}$. The elementary identity

\[
\rho_{p+n}(1-\rho_p)
=\frac{\mathsf X_n}{\mathsf X_n-1}(\rho_{p+n}-\rho_p)
\]

therefore yields the exact projection

\[
\boxed{
\operatorname{CT}_z H_{\rm cross}
=\sum_{\substack{n>0\\3\nmid n}}\frac1{n^2}
\sum_{p=-n}^{-1}
\frac{\mathsf X_n(x+p+1)}{1-\mathsf X_n(x+p+1)}.
}
\tag{12}
\]

The chamber exists on the initial fixed endpoint circles for sufficiently small $q$. Continuing inward can pinch it when two adjacent activities coincide; equation (12) continues meromorphically and retains that pole. In particular the $p=-1,0$ pinch is exactly $1-\mathsf X_1(x)=0$, the unique marked zero in the annulus proved in [the profile Ward note](profile-ward-equation.md), equation (35). Thus the source has identified the same marked physical cycle, not merely a curve with the same discriminant.

The scalar term (5) has matching local geometry. Simultaneous zeros $U_r=U_s=0$ satisfy the three-torsion critical equation, and the Jacobian in coordinates $(x,\log z)$ is

\[
\det\frac{\partial(U_r,U_s)}{\partial(x,\log z)}
=DT_Q(q^sz)-DT_Q(q^rz).
\tag{13}
\]

Its mixed residue is therefore governed by the already evaluated marked critical curvature. These explicit projections are candidates for fixing the common elliptic period left by local two-cycle welding.

## Remaining matching

Equation (10) is proved for the self-dual character, with the exact rank-three folding and normalizations retained. Equations (11)–(13) give a literal relation to the physical logarithmic currents and their marked pinch. The additional step is an explicit contour projection of (10) that equals the common period $I_1+I_2$, together with the already fixed quadratic/background terms, in [the connected energy](connected-determinant.md). That equality has not yet been established here.

Accordingly this note neither infers the refined response from an unrefined genus-one coefficient nor claims the rank-three quadratic formula. It supplies a new exact Ward constraint with no unsummed auxiliary hook observable and with a specified critical-point scalar, suitable for the remaining period calculation.
