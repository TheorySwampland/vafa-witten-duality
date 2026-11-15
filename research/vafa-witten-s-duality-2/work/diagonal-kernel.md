# Connected equal-partition kernel

Date: 2026-11-15. Status: new exact reduction, awaiting independent review. This identifies the complete connected equal-partition sector; mixed terms with other defect sectors remain separate.

## Result

Let \(Z_{D0}(q;s,\beta)\) be the sum of rank-\(r\) localization terms with all color partitions equal, at framing \(a_i=i\) and equivariant parameters \((s,\beta s)\). Put \(Q=q^r\), \(u=1/s\), and

\[
S_j(\lambda;u)=\sum_{h\in H(\lambda)}\frac{j}{j^2u^2-h^2},
\qquad S_< =\sum_{j=1}^{r-1}S_j,
\]

where the normalized expectation below uses NO mass \(ru\) and parameter \(Q\). The exact first shape response is

\[
\boxed{
\mathcal A_0(u):=
\left.\partial_\beta\log Z_{D0}\right|_{\beta=-1}
=r^2u^2\log P(Q)
-u\left(2\langle S_<\rangle+\langle S_r\rangle\right),
\qquad
\langle S_r\rangle=r\log P(Q).
}
\tag{1}
\]

The complete connected second shape finite part simplifies further:

\[
\boxed{
\operatorname{CT}_{s=0}
\left.\partial_\beta^2\log Z_{D0}\right|_{\beta=-1}
=4\operatorname{CT}_{u=\infty}
u^2\operatorname{Cov}_{ru,Q}(S_<,S_<+S_r).
}
\tag{2}
\]

Thus the equal-partition contribution to \(R_r\), including its own connected subtraction, is

\[
\boxed{
R_{r,D0}=-2\operatorname{CT}_{u=\infty}
u^2\operatorname{Cov}_{ru,Q}(S_<,S_<+S_r).
}
\tag{3}
\]

The disappearance of arm-sensitive terms in (2) is proved by comparison with a rank-one adjoint partition function. It is not an assumption that the raw second shape derivative depends only on ordinary hooks.

## First derivative from color weights

For a box of the common partition, write

\[
h=A+\ell+1,\qquad k=A-\ell,\qquad x=sh,
\qquad c_d=r-|d|\quad (|d|<r).
\]

At the self-dual point both denominator weights for color difference \(d\) equal \(d-x\). Holding the framing fixed and differentiating the adjoint mass at one gives

\[
M_r(x)=\sum_d c_d
\left(\frac1{d-x+1}-\frac1{d-x-1}\right).
\]

The first finite difference of the triangular sequence \(c_d\) gives

\[
\boxed{
M_r(x)=4\sum_{j=1}^{r-1}\frac{j}{j^2-x^2}
+\frac{2r}{r^2-x^2}.
}
\tag{4}
\]

Indeed, after shifting the summation indices, the coefficient of \((j-x)^{-1}\) is two for \(1\le j<r\), one for \(j=r\), and the negative of these values at \(-j\).

Direct differentiation of the shape-dependent factors gives the logarithmic first derivative of the full equal-partition term:

\[
\sum_{h\in H(\lambda)}
\left[
\frac{r^2}{r^2-s^2h^2}
-\frac{s}{2}M_r(sh)
+\frac{r^2k}{h(r^2-s^2h^2)}
\right].
\tag{5}
\]

For example, the two arm coefficients are \(A+1=(h+k+1)/2\) and \(A=(h+k-1)/2\). Their sum multiplies the derivative of the telescoped self-dual weight \(1-r^2/(s^2h^2)\), and their difference multiplies (4), proving (5).

The NO weight is unchanged by partition transposition, while \(k\mapsto-k\). Therefore the last term in (5) has zero expectation. The first term has expectation

\[
\frac u2\partial_u\log P(Q)^{r^2u^2-1}
=r^2u^2\log P(Q).
\]

Substitution of (4) proves (1). In particular,

\[
\langle S_r\rangle
=\frac1{2ru}\partial_u\log P(Q)^{r^2u^2-1}
=r\log P(Q),
\]

so only the smaller-mass hook resolvents require further evaluation.

## Exact rank-one factorization

Set \(\delta=\beta+1\), \(\eta=s\delta\), and for each box let

\[
E=-sh+\eta(A+1),\qquad B=E-\eta.
\]

Define the rank-one adjoint factor of mass \(j\) by

\[
F_j(E,B)=\frac{(E-j)(B+j)}{EB}.
\]

The full color product at this box has the exact factorization

\[
\boxed{
\prod_{d=-(r-1)}^{r-1}
\left(\frac{d+E-1}{d+E}\frac{d+B+1}{d+B}\right)^{c_d}
=F_r(E,B)\prod_{j=1}^{r-1}\frac{F_j(E,B)}{F_{-j}(E,B)}.
}
\tag{6}
\]

For a short proof put \(P_r(t)=\prod_d(t+d)^{c_d}\). The left side is \(P_r(E-1)P_r(B+1)/(P_r(E)P_r(B))\). The first finite differences of \(c_d\) reduce this to the right side.

Consequently, for the complete equal-partition weight,

\[
W_\lambda(\delta)=U_{r,\lambda}(\delta)\exp G_\lambda(\delta),
\]

\[
U_{r,\lambda}=\prod_{\square\in\lambda}F_r(E,B),
\qquad
G_\lambda=\sum_{\square\in\lambda}\sum_{j=1}^{r-1}
\log\frac{F_j(E,B)}{F_{-j}(E,B)}.
\tag{7}
\]

The sum of \(U_{r,\lambda}\) is the ordinary rank-one adjoint series of mass \(r\), evaluated by the [Carlsson–Okounkov trace formula](https://arxiv.org/html/0801.2565v3#S2.SS1):

\[
Z_U(Q;s,\beta)=
P(Q)^{-(s-r)(\beta s-r)/(\beta s^2)}.
\tag{8}
\]

At \(\delta=0\), \(G_\lambda=0\) and the normalized \(U\)-measure is exactly the NO measure \(D_\lambda(ru)\).

## Connected cancellation

Write

\[
V_j(\lambda;s)=\sum_h\frac{j}{j^2-s^2h^2},
\qquad V_< =\sum_{j<r}V_j,
\]

\[
E_r(\lambda;s)=\sum_h\frac{r^2}{r^2-s^2h^2},
\qquad
C_r(\lambda;s)=\sum_{\square\in\lambda}
\frac{r^2(A-\ell)}{h(r^2-s^2h^2)}.
\]

All derivatives in this section are with respect to \(\delta\), which equals the shape derivative. Put \(R_j(E)=2j/(E^2-j^2)\). Expanding the logarithmic ratios in (7) gives

\[
G'_\lambda(0)=-2sV_<,
\qquad
G''_\lambda(0)=s^2\sum_{\square,j<r}(h+k)R'_j(-sh).
\tag{9}
\]

The logarithmic derivative of the rank-one base weight is

\[
A_U(\lambda):=\left.\partial_\delta\log U_{r,\lambda}\right|_0
=E_r+C_r-sV_r.
\tag{10}
\]

Expanding \(\log Z_{D0}=\log Z_U+\log\langle e^{G(\delta)}\rangle_{U(\delta)}\) to second order yields the exact normalized identity

\[
\left.\partial_\delta^2\log Z_{D0}\right|_0
=\left.\partial_\delta^2\log Z_U\right|_0
+\langle G''\rangle+\operatorname{Var}(G')
+2\operatorname{Cov}(G',A_U).
\tag{11}
\]

Now take the Laurent constant in \(s\).

* Formula (8) gives \(\partial_\delta^2\log Z_U|_0=2(r^2/s^2-r/s)\log P(Q)\), with no constant term.
* In \(\langle G''\rangle\), transposition removes \(k\). Since \(R'_j\) is odd, the remaining expression is odd in \(s\), and its constant term vanishes.
* \(\operatorname{Cov}(G',C_r)=0\) by transposition.
* \(\operatorname{Cov}(G',E_r)\) is odd in \(s\), since the NO measure and both hook sums are even.

The surviving terms in (11) are therefore

\[
4s^2\operatorname{Var}(V_<)
+4s^2\operatorname{Cov}(V_<,V_r)
=4s^2\operatorname{Cov}(V_<,V_<+V_r).
\]

Finally \(V_j=u^2S_j\), so this is \(4u^2\operatorname{Cov}(S_<,S_<+S_r)\). This proves (2) and (3).

The raw second logarithmic derivative does contain squared arm/leg asymmetry. The cancellation above uses the entire rank-one base trace and the connected correction in (11). Dropping the asymmetry in individual terms would not reproduce the argument.

## Sector boundary

At \(\beta=-1\), \(Z_{D0}=Z_0=P(Q)^{r^2u^2-1}\). Thus (2) equals the normalized bare second derivative of the \(D=0\) terms minus the square of their normalized first derivative. It excludes cross products between \(D=0\) and \(D=1\), and excludes the \(D=1\) and \(D=2\) bare second derivatives. Those must be assembled separately in the full \(R_r\).

At rank three, the input to (3) is only the leading connected NO covariance of \(S_1+S_2\) with \(S_1+S_2+S_3\). The [diagonal response](diagonal-response.md), equations (13)–(17), evaluates that covariance by the profile/Wick calculus and obtains a convergent contour formula for the complete connected \(D=0\) sector. It also evaluates the needed first-response Laurent coefficients and their connected subtraction.
