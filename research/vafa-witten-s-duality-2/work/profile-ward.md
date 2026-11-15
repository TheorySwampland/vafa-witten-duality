# Profile Ward identity and bulk bound

Date: 2026-11-15. Status: new exact residue identity and analytic estimate, awaiting independent review. These results concern the full one-box background trace. They do not yet justify the large-mass finite part defining \(R_3\).

## Result

The one-box profile insertion admits an absolute bound polynomial in the background size. Consequently its complete normalized Nekrasov–Okounkov average is holomorphic for \(|Q|<1\) at every fixed nonreal mass parameter \(u\), locally uniformly away from the real \(u\)-axis.

More strongly, on the positive measure slice \(u=iv\), \(v\ge1\),

\[
\boxed{
\left\langle\sum_{\mu=\lambda+\square}|K_{ab}(\lambda,\mu;iv)|\right\rangle
\le C_{r,R}v,
\qquad 0\le Q\le R<1.
}
\tag{1}
\]

The normalized average of the absolute removal sum satisfies the same estimate. This controls the full bulk insertion after normalization, not only the empty background or the polynomial part of an individual attachment.

There is also an exact two-term Ward combination whose apparent poles on the unshifted integer lattice cancel in the NO average. Its remaining shifted poles describe the contact terms that still prevent a scalar evaluation.

## Profile measure

Use the notation and exact one-box kernels of [the ribbon note](ribbon-bound.md). In particular, \(r=a+b\), \(M=ru\), and

\[
\langle f\rangle_{Q,u}
=\frac{1}{Z(Q,u)}\sum_\lambda Q^{|\lambda|}D_\lambda(ru)f_\lambda,
\qquad Z(Q,u)=P(Q)^{r^2u^2-1}.
\]

The rational Maya profile \(Y_\lambda\) has simple real zeros at the addable positions \(x\) and simple real poles at the removable positions \(y\). Its interlacing partial fractions are

\[
\frac1{Y_\lambda(z)}=\sum_x\frac{w_x}{z-x},
\qquad
Y_\lambda(z)=z-1-\sum_y\frac{v_y}{z-y},
\tag{2}
\]

where

\[
w_x=\frac1{Y'_\lambda(x)}=\frac{H_\lambda}{H_{\lambda+\square_x}}>0,
\qquad v_y=-\operatorname{Res}_{z=y}Y_\lambda(z)>0.
\]

The first identity follows from the one-box hook-ratio formula; interlacing gives the sign in the second. The expansion

\[
Y_\lambda(z)=z-1-\frac{|\lambda|}{z}+O(z^{-2})
\]

can also be read directly from the box-product form of \(Y_\lambda\). It gives the exact moments

\[
\sum_xw_x=1,\qquad
\sum_xw_x(x-1)=0,\qquad
\sum_xw_x(x-1)^2=|\lambda|,
\qquad
\sum_yv_y=|\lambda|.
\tag{3}
\]

Thus the addable-position residues form a probability measure with variance \(|\lambda|\). This positivity is independent of the mass parameter.

## Shape-uniform estimate

For \(z\) in either half-plane, (2) gives

\[
\left|\frac1{Y_\lambda(z)}\right|\le\frac1{|\operatorname{Im}z|},
\qquad
|Y_\lambda(z)|\le|z-1|+\frac{|\lambda|}{|\operatorname{Im}z|}.
\tag{4}
\]

Put \(N=|\lambda|\). At an addable root \(x\), the kernel is

\[
K_{ab}(\lambda,\lambda+\square_x;u)
=\left(1-\frac1{b^2u^2}\right)w_x
\frac{Y_\lambda(x-bu)Y_\lambda(x+ru)}{Y_\lambda(x+au)}.
\tag{5}
\]

Applying (4), then summing with (3), yields an explicit bound of the form

\[
\sum_x|K_{ab}|
\le C_{a,b}
\frac{|1-1/(b^2u^2)|}{|\operatorname{Im}u|}
\left(N+|u|^2+\frac{N^2}{|\operatorname{Im}u|^2}\right).
\tag{6}
\]

The constant depends only on the fixed color-block sizes. No factor exponential in the partition size is lost. In particular, for \(u=iv\), \(v\ge1\),

\[
\sum_x|K_{ab}|\le C_{a,b}
\left(v+\frac Nv+\frac{N^2}{v^3}\right).
\tag{7}
\]

This improvement over a bound using the largest corner alone is important: the exact second moment in (3) replaces a worst-case \(N^2\) corner-distance loss by \(N\).

## Full trace at fixed parameter

For any fixed complex \(u\),

\[
|D_\lambda(ru)|
\le\prod_{\square\in\lambda}
\left(1+\frac{r^2|u|^2}{h(\square)^2}\right).
\]

The NO identity evaluates the positive majorant:

\[
\sum_\lambda t^{|\lambda|}
\prod_{\square\in\lambda}\left(1+\frac{r^2|u|^2}{h(\square)^2}\right)
=P(t)^{-r^2|u|^2-1},\qquad 0\le t<1.
\tag{8}
\]

Multiplying by the degree-two polynomial in \(N\) appearing in (6) amounts to applying a polynomial in \(t\partial_t\) to (8). This proves absolute convergence of the unnormalized addition trace on \(|Q|<1\), uniformly on compact sets of nonreal \(u\). The same conclusion holds for the removal trace by its exact reindexing relation. The denominator \(Z(Q,u)\) is holomorphic and nonzero in the unit disk, with the branch fixed by \(Z(0,u)=1\). Thus the normalized traces are holomorphic there as well.

This establishes convergence for the entire one-box bulk observable at each fixed nonreal parameter. It is stronger than counting the allowed ribbon diagrams, but it is not uniform at the parameter limit needed for the finite part.

## Linear bound on the positive slice

When \(u=iv\) and \(Q\) is real in \([0,1)\), the normalized weights are positive. Set \(\theta=r^2v^2+1\) and

\[
L_1(Q)=\sum_{k\ge1}\frac{kQ^k}{1-Q^k},
\qquad
L_2(Q)=\sum_{k\ge1}\frac{k^2Q^k}{(1-Q^k)^2}.
\]

Logarithmic differentiation of \(Z=P(Q)^{-\theta}\) gives

\[
\langle N\rangle=\theta L_1(Q),
\qquad
\langle N^2\rangle=\theta^2L_1(Q)^2+\theta L_2(Q).
\tag{9}
\]

On \(0\le Q\le R<1\), the two functions are bounded. Averaging (7) and using \(v\ge1\) proves (1).

The absolute removal sum has normalized expectation exactly \(Q\) times that of the absolute addition sum: the detailed-balance multiplier \(D_\lambda(ru)/D_\mu(ru)\) is positive on this slice. Consequently

\[
|\langle C_\lambda\rangle_{Q,iv}|\le C_{r,R}v,
\qquad C_\lambda=\mathcal A_\lambda-\mathcal U_\lambda.
\tag{10}
\]

The bound preserves the bulk normalization. Passing to general complex \(Q\) by an absolute-value estimate instead introduces the ratio \(P(|Q|)^{-\theta}/|P(Q)|^{-\theta}\), which can grow exponentially in \(v^2\). Therefore (10) does not by itself prove a uniform holomorphic large-mass limit or permit exchanging a finite part with the \(Q\)-series.

## Two-term Ward cancellation

Define the two spectral ratios

\[
R_\lambda(z;u)=\frac{Y_\lambda(z-bu)Y_\lambda(z+ru)}{Y_\lambda(z)Y_\lambda(z+au)},
\qquad
S_\lambda(z;u)=\frac{Y_\lambda(z)Y_\lambda(z-bu)}{Y_\lambda(z+au)Y_\lambda(z-ru)}.
\]

Then the formal NO average

\[
\boxed{
\mathcal H(z;Q,u)=
Q\left(1-\frac1{b^2u^2}\right)\langle R_\lambda(z;u)\rangle
+\left(1-\frac1{a^2u^2}\right)\langle S_\lambda(z;u)\rangle
}
\tag{11}
\]

has no poles on the unshifted integer lattice in \(z\), coefficient by coefficient in \(Q\), for nonreal \(u\).

Indeed, a pole of \(R_\lambda\) at an addable root \(x\) pairs with the pole of \(S_\mu\) at the same location for \(\mu=\lambda+\square_x\). Their residues are respectively \(K_{ab}/c_b\) and \(-U_{ba}/c_a\), where \(c_k=1-1/(k^2u^2)\). Detailed balance gives \(D_\lambda K_{ab}=D_\mu U_{ba}\), and the additional power of \(Q\) in (11) exactly matches the size increase. The residues therefore cancel pairwise, with all backgrounds included.

For rank three, put \(a=2,b=1\), and write the mass-shift ratio \(F_\lambda(z)=Y_\lambda(z+3u)/Y_\lambda(z)\). The two terms have the concise forms

\[
R_\lambda(z)=\frac{F_\lambda(z)}{F_\lambda(z-u)},
\qquad
S_\lambda(z)=\frac{F_\lambda(z-3u)}{F_\lambda(z-u)}.
\]

The remaining poles lie on the shifted profile lattices. Their cancellation would require additional probe/contact terms; (11) is not claimed to be an entire qq-character or a closed scalar equation. Its value at infinity is \(Qc_b+c_a\), and its coefficient of \(z^{-1}\) vanishes, but those asymptotics do not determine a meromorphic function with the remaining shifted poles.

The separately recorded [exact qq-character source](profile-ward-source.md) supplies an infinite auxiliary-partition Ward identity for the same NO measure. Its fundamental insertion differs from the fractional-mass probe in (11). The spectral ratio above identifies precisely where a contact-term completion or a higher-character construction would need to act.
