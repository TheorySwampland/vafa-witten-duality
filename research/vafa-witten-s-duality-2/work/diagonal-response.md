# Equal-partition first response

Date: 2026-11-15. Status: new all-background evaluation and convergence theorem, awaiting independent review. This completes the equal-partition connected sector and the first-response data needed for the full connected subtraction in \(R_3\); other second-response sectors remain.

## Result

The equal-partition contribution to the first shape derivative is exactly reducible to finitely many NO hook resolvents. Their two required large-mass coefficients have explicit convergent theta-kernel contour evaluations. Together with the completed one-transfer calculation, this evaluates the entire connected-subtraction term in the definition of \(R_3\).

The final section additionally evaluates the complete equal-partition connected second response. Its arm/leg terms cancel through an exact rank-one comparison, leaving a finite hook-resolvent covariance that the same Wick calculation evaluates.

Write \(u=1/s\), \(Q=q^r\), and normalize all traces by

\[
Z_0=P(Q)^{r^2u^2-1}.
\]

Let \(\mathcal A_0\) be the equal-partition contribution to \(T_1/Z_0\). Define

\[
J_j(Q,u)=\left\langle\sum_{h\in H(\lambda)}
\frac{j}{j^2u^2-h^2}\right\rangle_{Q,ru}.
\]

Then

\[
\boxed{
\mathcal A_0(Q,u)
=r^2u^2\log P(Q)
-u\left(2\sum_{j=1}^{r-1}J_j(Q,u)+J_r(Q,u)\right).
}
\tag{1}
\]

Every \(J_j\) has the coefficientwise expansion

\[
J_j(Q,u)=U_j(Q)+u^{-2}V_j(Q)+O(u^{-4}),
\tag{2}
\]

where \(U_j,V_j\) are evaluated explicitly below and are holomorphic near \(Q=0\). In particular, there are no positive powers of \(u\) in \(J_j\).

One resolvent is already completely elementary:

\[
\boxed{J_r(Q,u)=r\log P(Q).}
\tag{2a}
\]

Indeed, \(2ruJ_r=\partial_u\log Z_0\). Therefore only \(J_1,J_2\) require the profile evaluation at rank three; \(U_r=r\log P\) and \(V_r=0\).

## Fixed-framing derivation

The axis-swap and intrinsic mass-shift identities are already proved in [the ribbon trace](ribbon-trace.md), equations (19)–(20). They fix the even part of the first response, but not its odd part. They apply also to the equal-partition sum: transposition preserves that sum, and reversing the framing preserves an all-equal tuple.

At fixed framing \(a_i=i\), keep the adjoint mass \(m\) independent. For one ordinary hook \(h\) of a common partition, the self-dual factor is

\[
\prod_{d=-(r-1)}^{r-1}
\left(\frac{(d-sh)^2-m^2}{(d-sh)^2}\right)^{r-|d|}.
\]

Differentiate its logarithm at \(m=1\). Partial fractions and the second differences of the triangular multiplicities give

\[
\left.\partial_m\log W_{\lambda^r}\right|_{m=1}
=\sum_{h\in H(\lambda)}
\left(4\sum_{j=1}^{r-1}\frac{j}{j^2-s^2h^2}
+\frac{2r}{r^2-s^2h^2}\right).
\tag{3}
\]

The odd shape response is \(-s/2\) times this fixed-framing mass derivative. The even response follows from the known self-dual product. After NO normalization, these statements give (1).

Thus the hook reduction in (1) is derived for this specific first derivative. No assertion that a general anisotropic second insertion depends only on ordinary hooks is used. An explicit color-factor derivation is also recorded in [the diagonal kernel note](diagonal-kernel.md).

## Evaluated hook resolvent

Use the functions from [the bulk profile calculation](classical-profile.md):

\[
T(z)=r z\partial_z\log\vartheta_Q(z),
\qquad
S(Q)=\sum_{n\ge1}\sigma_1(n)Q^n,
\qquad D=z\partial_z,
\]

\[
K_Q(w/z)=\sum_{n>0}n\left(
\frac{(w/z)^n}{1-Q^n}+\frac{Q^n(z/w)^n}{1-Q^n}\right).
\]

All double constant terms involving \(K_Q\) use nested circles with \(|Q|<|w/z|<1\). Put \(A=T(z)+T(w)\). Then

\[
\boxed{
U_j(Q)=\frac12\operatorname{CT}_{z,w}
\left[(j-A)\log\left(1-\frac Aj\right)+A\right].
}
\tag{4}
\]

The linear term has zero constant term but makes the regular expansion at \(A=0\) explicit. The next coefficient is

\[
\boxed{
\begin{aligned}
V_j(Q)={}&S(Q)\operatorname{CT}_{z,w}\frac1{j-A}
-\frac1{24}\operatorname{CT}_{z,w}
\left(\frac1{j-A}-\frac1j\right)\\
&-\frac1{12}\operatorname{CT}_{z,w}
\frac{(DT(w))^2}{(j-A)^3}
-\frac12\operatorname{CT}_{z,w}
\frac{K_Q(w/z)}{j-T(z)+T(w)}.
\end{aligned}
}
\tag{5}
\]

These expressions contain no partition sum and include the unbounded NO background.

## Tangent-character proof

For centered Maya positions \(c=k+1/2\), put

\[
E_\lambda(v)=\sum_{k\in\mathbb Z}
(\mathbf1_{k\in M(\lambda)}-\mathbf1_{k<0})e^{v(k+1/2)},
\qquad B(v)=\frac1{2\sinh(v/2)}.
\]

The ordinary hook character has the exact finite identity

\[
2\sum_{h\in H(\lambda)}\cosh(hv)
=B(v)\big(E_\lambda(v)-E_\lambda(-v)\big)
-E_\lambda(v)E_\lambda(-v).
\tag{6}
\]

This is the diagonal Ext-character identity written using occupied Maya positions. It can also be checked directly by cancelling the boundary products: the full occupied series is \(B(v)+E_\lambda(v)\), and the tangent character is minus its product with the series at \(-v\), minus \(B(v)^2\).

Let

\[
M(h)=\operatorname{CT}_z e^{hT(z)},
\qquad N(h)=\operatorname{CT}_z e^{hT(z)}(DT(z))^2.
\]

The exact one-point trace expansion from the bulk-profile note gives

\[
\langle E_\lambda(h/u)\rangle
=u f_0(h)+u^{-1}f_1(h)+O(u^{-3}),
\]

\[
f_0(h)=\frac{M(h)-1}{h},
\qquad
f_1(h)=hS(Q)M(h)-\frac h{24}(M(h)-1)-\frac{h^3}{24}N(h).
\]

The leading connected covariance is

\[
\langle E_\lambda(h/u)E_\lambda(-h/u)\rangle^{\rm conn}
=\operatorname{CT}_{z,w}K_Q(w/z)e^{h(T(z)-T(w))}+O(u^{-2}).
\]

Transposition makes the averaged one-point deviation odd in \(h\). Substituting these expressions into (6) yields

\[
2\left\langle\sum_h\cosh(hv/u)\right\rangle
=u^2\mathcal H_0(v)+\mathcal H_1(v)+O(u^{-2}),
\tag{7}
\]

\[
\mathcal H_0(v)=\frac{M(v)^2-1}{v^2},
\]

\[
\mathcal H_1(v)=2S(Q)M(v)^2-\frac{M(v)^2-1}{12}
-\frac{v^2}{12}M(v)N(v)
-\operatorname{CT}_{z,w}K_Q(w/z)e^{v(T(z)-T(w))}.
\tag{8}
\]

The same moment-degree estimate also shows that the normalized moment \(\langle\sum_hh^{2k}\rangle\) has degree at most \(2k+2\) in the mass. Therefore (2) has no hidden positive powers of \(u\).

The formal Laplace transform

\[
U_j=\frac12\int_0^\infty e^{-jv}\mathcal H_0(v)\,dv,
\qquad
V_j=\frac12\int_0^\infty e^{-jv}\mathcal H_1(v)\,dv
\tag{9}
\]

converts the even hook moments in (7) into the resolvent expansion (2). Evaluating these integrals gives (4)–(5). In the first integral, replace \(e^{vA}-1\) by \(e^{vA}-1-vA\); its removed linear constant term is zero. The elementary integral is

\[
\int_0^\infty e^{-jv}\frac{e^{vA}-1-vA}{v^2}\,dv
=(j-A)\log(1-A/j)+A.
\]

Thus the Laplace transform is regular at zero and has the stated logarithmic branch.

## Analytic bound

Choose the auxiliary circles sufficiently small, and then take \(|Q|\) sufficiently small, so that

\[
|T(z)|+|T(w)|<\frac12
\]

uniformly on them. The finite set \(j=1,\ldots,r\) then has denominators bounded away from zero in (4)–(5). Choose the circles nested and reduce \(|Q|\) further to ensure normal convergence of \(K_Q\). The logarithm, rational factors and all theta kernels are uniformly holomorphic, proving a common positive convergence radius for all \(U_j,V_j\).

Equivalently, the integrals in (9) converge absolutely after these contour choices. The finite-part evaluation therefore leads to convergent functions, rather than a bound obtained by taking absolute values of the original localization terms.

## Complete first-response subtraction

Let \(F^{(1)}_+(q)\) and \(F^{(1)}_-(q)\) be the sums over all one-transfer branches of the already evaluated coefficients in equations (18)–(19) of [the bulk profile note](classical-profile.md). Set

\[
F_+(q)=F^{(1)}_+(q)-2\sum_{j=1}^{r-1}U_j(q^r)-r\log P(q^r),
\]

\[
F_-(q)=F^{(1)}_-(q)-2\sum_{j=1}^{r-1}V_j(q^r).
\tag{10}
\]

Both are explicitly evaluated holomorphic series near \(q=0\). Only defects zero and one contribute to the first derivative, so this exhausts its normalized trace. The exact parity identity and the degree bounds give

\[
\frac{T_1}{Z_0}
=r^2u^2\log P(q^r)+uF_+(q)+u^{-1}F_-(q)+O(u^{-3}).
\tag{11}
\]

The remainder is odd in \(u\); the only even part is the displayed \(u^2\) term. Consequently

\[
\boxed{
\frac12\operatorname{CT}_{u=\infty}
\left(\frac{T_1}{Z_0}\right)^2
=F_+(q)F_-(q).
}
\tag{12}
\]

At rank three, (12) completes the full connected-subtraction term required in \(R_3=-\frac12\operatorname{CT}(T_2/Z_0)+\frac12\operatorname{CT}(T_1/Z_0)^2\). The second-response trace still contains equal-partition, one-edge and two-transfer pieces not evaluated by (12). In assembling the completed two-distinct-edge contribution, its already included mixed subtraction must not be counted a second time.

## Complete connected equal-partition sector

Let \(Z_{D=0}(q;s,\beta)\) denote the local sum restricted to equal tuples \(\lambda^r\), and define its connected contribution

\[
R_0(q)=-\frac12\operatorname{CT}_{u=\infty}
\left.\partial_\beta^2\log Z_{D=0}(q;s,\beta)\right|_{\beta=-1}.
\]

For a profile variable \(z\), put

\[
G_j(z;Q)=-\operatorname{CT}_{v}
\log\left(1-\frac{T(z)+T(v)}j\right),
\qquad G_\Sigma=\sum_{j=1}^{r-1}G_j.
\tag{13}
\]

Then the full equal-partition connected sector is

\[
\boxed{
R_0(q)=-2\operatorname{CT}_{z,w}
K_{q^r}(w/z)\,
G_\Sigma(z;q^r)\bigl(G_\Sigma(w;q^r)+G_r(w;q^r)\bigr).
}
\tag{14}
\]

All auxiliary circles are nested where required by \(K\), and otherwise may be chosen independently sufficiently small. Equation (14) is holomorphic for sufficiently small \(|q|\), by the same uniform contour bounds used above. It includes every background partition and the equal-partition self-connected subtraction.

### Rank-one comparison

For a box write \(E=-x\ell+z(A+1)\), \(\eta=x+z\), and let

\[
F_j(E,\eta)=\frac{(E-j)(E-\eta+j)}{E(E-\eta)}.
\]

Telescoping the color multiplicities gives the exact equal-partition factorization at general shape:

\[
W_{\lambda^r}(x,z)
=\prod_{\square\in\lambda}F_r(E,\eta)
\prod_{j=1}^{r-1}\prod_{\square\in\lambda}
\frac{F_j(E,\eta)}{F_{-j}(E,\eta)}.
\tag{15}
\]

The first factor is the rank-one adjoint weight of mass \(r\). Its partition sum is the established rank-one Ext trace

\[
\sum_\lambda Q^{|\lambda|}\prod_\square F_r(E,\eta)
=P(Q)^{-(x-r)(z-r)/(xz)}.
\]

At \(x=s,z=\beta s,\beta=-1\), the ratio factor in (15) equals one. Write its logarithm as \(G\), and temporarily use the unscaled statistic

\[
V_j(\lambda,s)=\sum_h\frac{j}{j^2-s^2h^2},
\qquad V_\Sigma=\sum_{j<r}V_j.
\]

Direct differentiation gives \(G'=-2sV_\Sigma\). The second derivative of the rank-one free energy has only powers \(s^{-2},s^{-1}\), and therefore has zero Laurent constant. In differentiating the normalized expectation of \(e^G\), the second logarithmic derivative is

\[
\partial_\beta^2\log Z_{D=0}
=\partial_\beta^2\log Z_{\rm rank\,one}
+\langle G''\rangle+\operatorname{Var}(G')
+2\operatorname{Cov}(G',\partial_\beta\log W_{\rm rank\,one}).
\]

Transposition and parity now matter. The arm-minus-leg term in the rank-one first derivative is transposition-odd, whereas \(G'\) is transposition-even, so their covariance vanishes. Its remaining even part has an odd-in-\(s\) covariance with \(G'\), and contributes no Laurent constant. The same parity argument removes \(\langle G''\rangle\). The surviving odd part of the rank-one first derivative is \(-sV_r\). Consequently

\[
\operatorname{CT}_{s=0}\partial_\beta^2\log Z_{D=0}
=4\operatorname{CT}_{s=0}s^2
\operatorname{Cov}_{\rm NO}(V_\Sigma,V_\Sigma+V_r).
\tag{16}
\]

The [diagonal kernel derivation](diagonal-kernel.md) records the explicit arm/leg derivatives and these cancellations. In particular, (16) is obtained after assembly of the connected expression; replacing the original second insertion by a hook-only statistic termwise would not be justified.

### Covariance evaluation

Let \(S_j(\lambda,u)=\sum_hj/(j^2u^2-h^2)\), so \(V_j=u^2S_j\). The leading classical symbol of this statistic is the functional \(U_j(T)\) in (4). Its variation with respect to the current at \(z\) is

\[
\frac{\delta U_j}{\delta T(z)}
=-\operatorname{CT}_{v}\log\left(1-\frac{T(z)+T(v)}j\right)=G_j(z).
\]

The connected covariance at order \(u^{-2}\) comes from one Wick contraction between the two classical symbols. Thus

\[
\boxed{
[u^{-2}]\operatorname{Cov}_{\rm NO}(S_j,S_k)
=\operatorname{CT}_{z,w}K_Q(w/z)G_j(z)G_k(w).
}
\tag{17}
\]

This follows from the same connected moment-degree bound used for the profile covariance: lower current-degree terms and two or more cross-contractions have lower mass degree. Equations (16)–(17), together with the factor \(-1/2\) defining \(R_0\), prove (14).

This completes the equal-partition connected second sector. The remaining one-edge second insertions and the two-transfer same-edge sector still have to be evaluated and combined with the already completed two-distinct-edge sector. When assembling \(R_3\), use a consistent connected-sector decomposition: (14) already includes the \(D=0\) self-subtraction, and the two-edge theorem already includes its mixed one-transfer subtraction.
