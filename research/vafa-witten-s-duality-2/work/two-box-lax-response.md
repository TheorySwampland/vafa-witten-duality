# Two-box Lax response

Date: 2026-11-15. Status: exact generic contour and evaluated connected response for external size two, with a positive-radius bound, awaiting independent review. Together with the preceding one-box result this settles external sizes one and two, not the full same-edge or quartic series.

## Result

Every background partition and every skew difference of size two is included in the formula below. In particular, disconnected pairs of boxes are retained; their first-order activation under the Jack connection is part of the result. An exact generic-shape contour reduces the connected Laurent constant to the already evaluated first dispersive profile jet and first profile covariance. No higher dispersion insertion is required.

The key cancellation occurs before large-mass extraction: the polynomial part of the two-box interaction becomes the disconnected square, while its antisymmetric linear term integrates to zero. The remaining interaction is of order $u^{-2}$. This is what permits the same first-jet calculation used for external size one.

## Exact generic contour

Retain $\alpha=1-\delta$, $a+b=3$, and the generic Jack profile $Y^{(\delta)}_\lambda$, scalar $p_b(\delta,u)$, and extra factor $J_b(\delta,z)$ from [the one-box response](one-box-lax-response.md), equations (7)–(8). Write its integrand as

\[
g_\lambda^{(\delta)}(z)
=\frac{Y^{(\delta)}_\lambda(z+bu-\delta)Y^{(\delta)}_\lambda(z-3u)}
{Y^{(\delta)}_\lambda(z)Y^{(\delta)}_\lambda(z-au-\delta)}J_b(\delta,z),
\quad
A_\lambda(\delta)=\oint g_\lambda^{(\delta)}(z)\,\frac{dz}{2\pi i}.
\tag{1}
\]

The size-one normalized weight is $-\delta p_b A_\lambda$. Define

\[
\Gamma_\delta(m;d)
=\frac{(m+d)(m+d+\delta)}{(m+d-\alpha)(m+d+1)}.
\tag{2}
\]

The exact two-box interaction is

\[
\mathcal I_1(\delta,d)
=\frac{\Gamma_\delta(-\delta;d)}
{\Gamma_\delta(-u;d)\Gamma_\delta(u-\delta;d)},
\]

\[
\mathcal I_2(\delta,d)
=\frac{\Gamma_\delta(-\delta;d)\Gamma_\delta(u;d)\Gamma_\delta(-u-\delta;d)}
{\Gamma_\delta(-2u;d)\Gamma_\delta(u-\delta;d)
\Gamma_\delta(2u-\delta;d)\Gamma_\delta(-u;d)}.
\tag{3}
\]

For the complete physical weight one has

\[
\boxed{
\sum_{\substack{\lambda\subset\mu\\|\mu|-|\lambda|=2}}
\frac{W_{\lambda^a\mu^b}(\delta)}{G_{3,\lambda}(\delta)}
=\frac{\delta p_b(\delta,u)^2}{2}
\oint\!\oint(d+\delta)
g_\lambda^{(\delta)}(z_1)g_\lambda^{(\delta)}(z_2)
\mathcal I_b(\delta,d)\,
\frac{dz_1dz_2}{(2\pi i)^2},
\qquad d=z_1-z_2.
}
\tag{4}
\]

The second contour surrounds the first and all the newly created addable-box poles. At each fixed background degree, after $z_i=u\zeta_i$ it is enough to use fixed nested small circles, with the second outside the first. The nonzero mass shifts stay outside both contours.

For completeness, the exact path-counting argument underlying (4) does not assume a ribbon shape. If the two boxes have consecutive contents $c_s,c_t$, put $d_+=c_t-c_s$ and

\[
w_\delta(d_+)=-\frac{(d_+-1)(d_++\alpha)}{2\delta d_+}.
\]

For a disconnected pair both orders occur and $w(d_+)+w(-d_+)=1$. A horizontal or vertical domino has one allowed order, respectively $d_+=\alpha$ or $d_+=-1$, and both have weight one. Thus the weighted ordered paths count every final skew diagram once. The generic Ext cross ratio along a two-step path is $\Gamma_\delta(m;c_s-c_t)$. Multiplying the zero-mass cross ratio by the symmetrizer gives

\[
w_\delta(-d)\Gamma_\delta(0;d)=\frac{d+\delta}{2\delta}.
\]

The two one-box weights provide $\delta^2p_b^2$; pulling the second profile back to $\lambda$ gives exactly (3)–(4). This also cancels the opposite, inadmissible contact poles. The detailed Ext calculation and contour prescription are recorded in [the two-box kernel note](two-box-ext-kernel.md). The equivalent Jack identity $p_2=e_1^2-2e_2$, including its disconnected coefficients, is derived in [the Pieri note](two-box-pieri.md).

## Connected cancellation

Let $\langle\cdot\rangle_{G,\delta}$ denote the normalized common-partition measure $Q^{|\lambda|}G_{3,\lambda}(\delta)$. Introduce an independent external-size variable $x$, and write the normalized block series as

\[
B_{ab}(\delta;Q,x)=1+x B_1(\delta;Q)+x^2 B_2(\delta;Q)+\cdots.
\]

Set

\[
\mathscr J_\lambda(\delta)
=\oint\!\oint(d+\delta)g_\lambda^{(\delta)}(z_1)g_\lambda^{(\delta)}(z_2)
\bigl(\mathcal I_b(\delta,d)-1\bigr)
\frac{dz_1dz_2}{(2\pi i)^2}.
\tag{5}
\]

Without the interaction, the integral containing $d=z_1-z_2$ is zero: the two one-variable factors are identical, and both separated integrals enclose the same background poles. Hence (4) gives

\[
B_1=-\delta p_b\langle A\rangle_{G,\delta},\qquad
B_2=\frac{\delta p_b^2}{2}\langle\mathscr J\rangle_{G,\delta}
+\frac{\delta^2p_b^2}{2}\langle A^2\rangle_{G,\delta}.
\]

It follows identically, before any finite-part extraction, that

\[
\boxed{
[x^2]\log B_{ab}
=\frac{\delta p_b^2}{2}\langle\mathscr J\rangle_{G,\delta}
+\frac{\delta^2p_b^2}{2}
\operatorname{Var}_{G,\delta}(A).
}
\tag{6}
\]

This formula retains the normalization and disconnected subtraction. In particular, the unbounded common partition is not estimated by absolute values before the cancellation.

## Finite interaction jet

Put $\Delta=\zeta_1-\zeta_2$. Direct expansion of (2)–(3) gives

\[
\mathcal I_b(\delta,u\Delta)
=1+\frac{1-\delta}{u^2}h_b(\Delta)
+\frac{(1-\delta)\delta}{u^3}k_b(\Delta)+O(u^{-4}),
\tag{7}
\]

where

\[
h_b(v)=\frac1{v^2}-\frac1{(v-b)^2}-\frac1{(v+b)^2},
\]

\[
k_1(v)=\frac1{v^3}+\frac1{(v-1)^3}-\frac1{(v+1)^3},
\]

\[
k_2(v)=\frac1{v^3}+\frac2{(v-1)^3}-\frac2{(v+1)^3}
+\frac1{(v-2)^3}-\frac1{(v+2)^3}.
\tag{8}
\]

These expansions are uniform on the fixed nested endpoint circles. The proper integral (5) has leading mass order $u$: the two differentials supply $u^2$, $d$ supplies $u$, and $\mathcal I_b-1$ supplies $u^{-2}$. Its shape derivative's Laurent constant therefore uses only the $u^{-1}$ profile jet. Terms with a thermal Wick contraction start two mass orders lower and cannot contribute to this proper part. The variance in (6), separately, uses exactly the already evaluated first connected covariance.

## Evaluated contour

Use the intrinsic convention of [the one-box note](one-box-lax-response.md): $\mathcal R=\mathcal R_{ab}^{\rm NS}$, with shape jet $\Xi_{ab}$. Let

\[
\mathcal D_<^{\rm NS}(\zeta;Q)
=\mathcal D_1^{ab}(-\zeta;Q)+\mathcal D_2^{ab}(-\zeta;Q),
\qquad
\chi_{ab}(\zeta;Q)=\Xi_{ab}(\zeta;Q)-2\mathcal D_<^{\rm NS}(\zeta;Q).
\tag{9}
\]

Here the $\mathcal D_j^{ab}$ on the right use the original profile convention and the explicit thermal-kernel evaluation in [the shifted-current note](shift-current-response.md), equation (4). The reflection derivative of $G_3$ is $-2u(S_1+S_2)$, so the second term in (9) is precisely the connected measure correction. It is the same normalized insertion that appears in the complete size-one result.

Let $\mathcal C_{ab,ab}^{\rm NS}(\zeta_1,\zeta_2;Q)$ be the leading connected covariance of the two logarithmic four-profile ratios. Equivalently it is $\mathcal C_{ab,ab}(-\zeta_1,-\zeta_2;Q)$ in the convention of [the classical-profile note](classical-profile.md), with both endpoint variables negated. It is an explicit signed sum of the previously evaluated thermal double contour.

Then the full connected external-size-two response is

\[
\boxed{
\begin{aligned}
[x^2]R_{ab}(Q,x)
=-\frac12\operatorname{Res}_{\zeta_1=0}\operatorname{Res}_{\zeta_2=0}
\mathcal R(\zeta_1;Q)\mathcal R(\zeta_2;Q)
\Big[&\mathcal C_{ab,ab}^{\rm NS}(\zeta_1,\zeta_2;Q)
+h_b(\Delta)+\Delta k_b(\Delta)\\
&+\Delta h_b(\Delta)
\bigl(\chi_{ab}(\zeta_1;Q)+\chi_{ab}(\zeta_2;Q)\bigr)\Big].
\end{aligned}
}
\tag{10}
\]

The residues retain the nested contours of (4). In particular, the poles at $\Delta=0$ encode the created-box contacts and are not discarded.

To derive (10), differentiate (6) twice and apply $R_{ab}=-\tfrac12\operatorname{CT}_u\partial_\delta^2\log B_{ab}|_0$. The variance term gives $-\tfrac12\operatorname{Res}\operatorname{Res}\mathcal R_1\mathcal R_2\mathcal C^{\rm NS}$. In (5), the first profile jet contributes $\Delta h_b(\Xi_1+\Xi_2)$, the explicit $+\delta$ contributes $h_b$, and the $u^{-3}$ interaction derivative contributes $\Delta k_b$. Normalizing the generic rank-one trace and then restoring the reflection factor gives $-2\Delta h_b(\mathcal D_{<,1}^{\rm NS}+\mathcal D_{<,2}^{\rm NS})$, which completes (9).

Finally, $p_b(0,u)^2$ has constant term one and only even negative corrections. Its derivative also has only even powers. The undifferentiated proper integral at $\delta=0$ is odd in $u$, so no derivative of $p_b^2$ contributes. The covariance has order $u^0$, so its prefactor can be replaced by one for this finite part. These observations account for every scalar factor in (10).

## Positive-radius bound

Choose fixed nested endpoint circles sufficiently small to exclude all nonzero shifts in (8)–(10). Their difference stays uniformly away from zero on the product contour. The classical profile, first dispersive jet and hook/profile covariance are holomorphic on a common sufficiently small disk in $Q$, by their previously established auxiliary-annulus bounds. The profile covariance has the same property. All rational kernels in (10) are bounded on the fixed contours. Thus the integral converges normally and is holomorphic in $Q$ near zero. Cauchy's estimate gives an exponential bound on its coefficients.

This proves positive radius for the complete external-size-two connected response, and hence for its quartic connection part after subtracting the already evaluated double-creation and linear-current contributions. The proof includes all background sizes and all two-box skew diagrams. It supplies no uniform bound as the external size tends to infinity; sizes $S\ge3$ and the complete rank-three analytic problem remain open.
