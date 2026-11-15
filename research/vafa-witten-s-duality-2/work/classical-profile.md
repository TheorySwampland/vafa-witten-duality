# Classical limit of the bulk profile

Date: 2026-11-15. Status: new exact trace calculation, awaiting independent review. The result evaluates a proper bulk observable and its classical rational-ratio limit; it does not determine the full connected anisotropic response \(R_3\).

## Result

Let

\[
\langle f\rangle_{Q,t}
=\frac{\sum_\lambda Q^{|\lambda|}D_\lambda(t)f(\lambda)}{P(Q)^{t^2-1}},
\qquad
D_\lambda(t)=\prod_{h\in H(\lambda)}(1-t^2/h^2),
\]

and use the rational profile \(Y_\lambda\) from [the ribbon note](ribbon-bound.md). Its vacuum value is \(Y_\varnothing(v)=v-1\). Define

\[
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\qquad
T_Q(z)=r z\frac{d}{dz}\log\vartheta_Q(z),
\]

\[
L(\kappa;Q)=\operatorname{CT}_z\log\left(1+\frac{T_Q(z)}\kappa\right),
\qquad
\mathcal Y(\kappa;Q)=\kappa e^{L(\kappa;Q)}.
\tag{1}
\]

The constant term is taken on a small circle, and the logarithm is expanded from \(Q=0\) as described below. For every fixed nonzero \(\kappa\), the resulting series has positive convergence radius in \(Q\). The following is a coefficientwise Laurent-constant identity, with \(t=ru\):

\[
\boxed{
\operatorname{CT}_{u=\infty}
\left\langle\log\frac{Y_\lambda(\kappa u)}{\kappa u-1}\right\rangle_{Q,ru}
=L(\kappa;Q).
}
\tag{2}
\]

Moreover, for finitely many nonzero \(\kappa_i\) and fixed integer exponents \(\varepsilon_i\),

\[
\boxed{
\operatorname{CT}_{u=\infty}
\left\langle\prod_i
\left(\frac{Y_\lambda(\kappa_i u)}{\kappa_i u-1}\right)^{\varepsilon_i}
\right\rangle_{Q,ru}
=\exp\left(\sum_i\varepsilon_iL(\kappa_i;Q)\right).
}
\tag{3}
\]

Thus this classical factorization includes the full unbounded background sum. It is not obtained by dropping the proper rational part of each fixed-background insertion.

## One-point trace

Put

\[
\Theta_Q(x)=(x^{1/2}-x^{-1/2})
\frac{(Qx;Q)_\infty(Q/x;Q)_\infty}{P(Q)^2}.
\]

The exact oriented Maya one-point function is

\[
\boxed{
\left\langle\sum_{j\ge1}x^{\lambda_j-j+1/2}\right\rangle_{Q,t}
=\frac1{\Theta_Q(x)}\operatorname{CT}_z
\left(\frac{\vartheta_Q(xz)}{\vartheta_Q(z)}\right)^t.
}
\tag{4}
\]

The vacuum tail is interpreted as \((x^{1/2}-x^{-1/2})^{-1}\); its subtraction makes every coefficient in \(Q\) a finite Laurent polynomial in \(x^{1/2}\).

For completeness, (4) follows directly from the Ext vertex used in [the ribbon trace](ribbon-trace.md). In the Heisenberg normalization \([\alpha_n,\alpha_{-n}]=n\), the insertion giving the NO diagonal weight is

\[
V_t=\exp\left(t\sum_{n>0}\frac{\alpha_{-n}}n\right)
\exp\left(-t\sum_{n>0}\frac{\alpha_n}n\right).
\]

The trace is over the charge-zero bosonic Fock space. For each oscillator, normalized means of operators placed to the right of \(V_t\) are

\[
\langle\alpha_n\rangle=\frac{tQ^n}{1-Q^n},
\qquad
\langle\alpha_{-n}\rangle=-\frac{t}{1-Q^n}.
\]

Bosonization of the fermion bilocal producing the Maya sum gives creation exponent \((x^n-1)z^n\alpha_{-n}/n\) and annihilation exponent \((1-x^{-n})z^{-n}\alpha_n/n\). Their thermal covariance produces \(1/\Theta_Q(x)\). Their means produce

\[
\exp\left[-t\sum_{n>0}
\frac{(x^n-1)z^n+Q^n(x^{-n}-1)z^{-n}}{n(1-Q^n)}\right]
=\left(\frac{\vartheta_Q(xz)}{\vartheta_Q(z)}\right)^t.
\]

Taking the bilocal constant term proves (4). This is a Gaussian trace evaluation, with no conjectural modular formula for the rank-three series involved.

## Moment degree

Let \(M(\lambda)=\{\lambda_i-i\}\), and define the shifted occupation moments

\[
p_k(\lambda)=\sum_{j\in\mathbb Z}
\bigl(\mathbf1_{j\in M(\lambda)}-\mathbf1_{j<0}\bigr)j^k.
\]

The charge condition gives \(p_0=0\). Expanding the bilocal at \(x=e^w\) shows that the operator for \(p_k\) is a sum of normally ordered Heisenberg monomials with at most \(k+1\) factors: the bilocal has one simple pole in \(w\), and each Heisenberg factor contributes at least one power of \(w\).

The normalized thermal state with the coherent insertion \(V_t\) is Gaussian. Its means are linear in \(t\), and its connected two-point contractions are independent of \(t\). A connected Wick graph involving \(N\) moment vertices needs at least \(N-1\) contractions between vertices. Consequently

\[
\deg_t\langle p_{k_1}\cdots p_{k_N}\rangle^{\mathrm{conn}}_{Q,t}
\le\sum_i k_i-N+2.
\tag{5}
\]

This statement is coefficientwise in \(Q\). Normal-ordering corrections only lower the number of Heisenberg factors. For \(N=1\), (5) gives degree at most \(k+1\).

Set \(x=e^{w/u}\), \(t=ru\) in (4). Its leading term in \(u\), after subtracting the vacuum tail, is

\[
\frac1u\left\langle\sum_j
(\mathbf1_{j\in M(\lambda)}-\mathbf1_{j<0})e^{wj/u}\right\rangle_{Q,ru}
\longrightarrow
\frac{\operatorname{CT}_z e^{wT_Q(z)}-1}{w}.
\]

Hence the highest-degree coefficient of every moment is explicitly

\[
\left[u^{k+1}\right]\langle p_k\rangle_{Q,ru}
=\frac1{k+1}\operatorname{CT}_z T_Q(z)^{k+1}.
\tag{6}
\]

The half-integer convention in (4) does not change these highest-degree coefficients.

## Profile extraction

The profile is a multiplicative occupation statistic:

\[
\log\frac{Y_\lambda(v)}{v-1}
=\sum_j(\mathbf1_{j\in M(\lambda)}-\mathbf1_{j<0})
\bigl(\log(v+j)-\log(v-1+j)\bigr).
\]

Its coefficient of \(v^{-m}\) is a linear combination of moments up to \(p_{m-1}\). Only that highest moment can contribute a Laurent constant after \(v=\kappa u\) and \(t=ru\). Applying (6) and summing over \(m\) gives exactly (2).

For a connected product of \(N\) logarithmic profiles, (5) shows that its largest Laurent power at infinity is \(u^{2-2N}\). Therefore every connected cumulant with \(N\ge2\) has strictly negative powers, whereas the first cumulant has largest power zero. The cumulant expansion of the exponential then proves (3). This is also why a fixed-background proper rational function can have a nonzero bulk constant after normalization.

At each fixed \(Q\)-degree the normalized weight is polynomial in \(t\) of bounded degree, so only finitely many inverse-spectral-parameter terms contribute to the displayed Laurent constant. The coefficientwise operations above are therefore well-defined.

## Analytic meaning

Choose a circle \(|z|=\rho<1\) sufficiently small that

\[
\frac{r\rho}{1-\rho}<\frac{|\kappa|}{2}.
\]

At \(Q=0\), \(T_0(z)=-rz/(1-z)\). For all sufficiently small \(|Q|\), the product defining \(\vartheta_Q\) and its logarithmic derivative converge uniformly on this circle, and \(|T_Q(z)|<|\kappa|\). Thus the logarithm in (1) is its convergent power series, and its contour constant term is holomorphic in \(Q\). For finitely many \(\kappa_i\), choose a common circle and a common positive \(Q\)-radius. This proves convergence of the evaluated series in (2) and (3).

At fixed mass \(t\), formula (4) also gives an analytic evaluation of the ordinary proper logarithmic derivative of the profile. Let

\[
c_j(Q,t)=[x^j]\left(
\frac{x^{-1/2}}{\Theta_Q(x)}\operatorname{CT}_z
\left(\frac{\vartheta_Q(xz)}{\vartheta_Q(z)}\right)^t
-\frac1{x-1}\right).
\]

The subtracted expression is holomorphic in an annulus containing \(|x|=1\), for \(|Q|<1\), with the removable value at \(x=1\) understood. Its coefficients decay exponentially in both directions. Therefore

\[
\left\langle\partial_v\log Y_\lambda(v)\right\rangle_{Q,t}
=\frac1{v-1}+\sum_{j\in\mathbb Z}c_j(Q,t)
\left(\frac1{v+j}-\frac1{v-1+j}\right)
\tag{7}
\]

converges normally on compact sets away from its integer poles. This evaluates a nontrivial proper oriented-profile observable, rather than only a hook statistic or a polynomial part.

## One-box consequence

For the one-box addition diagonal in equation (15) of [the ribbon bound](ribbon-bound.md), put its spectral variable equal to \(\zeta u\). All unshifted Maya zeros lie near \(\zeta=0\) in the coefficientwise \(u\to\infty\) expansion; shifted poles near \(-a\) are excluded by a small \(\zeta\)-circle. Since the contour differential contributes \(u\), equation (3) gives the exact coefficient

\[
\boxed{
[u^1]\langle\mathcal A_\lambda(u)\rangle_{Q,ru}
=\operatorname{Res}_{\zeta=0}
\frac{\mathcal Y(\zeta-b;Q)\mathcal Y(\zeta+r;Q)}
{\mathcal Y(\zeta;Q)\mathcal Y(\zeta+a;Q)}.
}
\tag{8}
\]

Here the residue is a formal \(Q\)-series defined by a small fixed \(\zeta\)-circle. A further small common radius in \(Q\) makes the integral analytic, by the uniform version of the preceding argument. At \(Q=0\) it equals the vacuum value \(-br/a\). The \(Q\)-dependent correction includes the proper rational insertion averaged over every background.

The same reasoning supplies classical contour limits for the removal integrand. The full \(R_3\) still requires the second shape insertion and its connected finite part, including subleading profile cumulants. Equation (8) does not identify that genus-one quantity with its classical approximation.

## First connected correction

The same trace calculation also evaluates the first subleading term and the leading connected two-profile covariance. Center the spectral convention by putting

\[
\widetilde Y_\lambda(X)=Y_\lambda(X+1),
\qquad
B_\lambda(\kappa,u)=\log\frac{\widetilde Y_\lambda(\kappa u)}{\kappa u},
\qquad
S(Q)=\sum_{n\ge1}\sigma_1(n)Q^n.
\]

This centering uses Maya positions \(\lambda_i-i+1/2\). Define \(D=z\,d/dz\). Then

\[
\boxed{
\langle B_\lambda(\kappa,u)\rangle_{Q,ru}
=L(\kappa;Q)+u^{-2}L_1(\kappa;Q)+O(u^{-4}),
}
\tag{9}
\]

where the remainder is coefficientwise in \(Q\), and

\[
\boxed{
L_1(\kappa;Q)
=-S(Q)\operatorname{CT}_z\frac1{(\kappa+T_Q(z))^2}
+\frac14\operatorname{CT}_z
\frac{(DT_Q(z))^2}{(\kappa+T_Q(z))^4}.
}
\tag{10}
\]

For the covariance, use nested circles with \(|Q|<|w/z|<1\) and set

\[
K_Q(w/z)=\sum_{n>0}n
\left(\frac{(w/z)^n}{1-Q^n}
+\frac{Q^n(z/w)^n}{1-Q^n}\right).
\]

The leading connected two-profile term is

\[
\boxed{
\langle B_\lambda(\kappa_1,u)B_\lambda(\kappa_2,u)\rangle^{\rm conn}_{Q,ru}
=u^{-2}\mathcal C(\kappa_1,\kappa_2;Q)+O(u^{-4}),
}
\tag{11}
\]

\[
\boxed{
\mathcal C(\kappa_1,\kappa_2;Q)
=\operatorname{CT}_{z,w}
\frac{K_Q(w/z)}{(\kappa_1+T_Q(z))(\kappa_2+T_Q(w))}.
}
\tag{12}
\]

The double constant term is ordered by the displayed chamber. Since the underlying occupation moments commute, the resulting coefficient is symmetric in \(\kappa_1,\kappa_2\).

Here is an explicit derivation of (10). In (4) put \(x=e^{h/u}\), and subtract the centered vacuum tail. Expanding the theta prefactor and exponent to order \(u^{-1}\) gives

\[
\begin{aligned}
\left\langle\sum_j\delta n_j e^{h(j+1/2)/u}\right\rangle
={}&\frac u h\left(\operatorname{CT}_z e^{hT_Q(z)}-1\right)\\
&+\frac1u\left[
hS(Q)\operatorname{CT}_z e^{hT_Q(z)}
-\frac h{24}\left(\operatorname{CT}_z e^{hT_Q(z)}-1\right)
-\frac{h^3}{24}\operatorname{CT}_z e^{hT_Q(z)}(DT_Q(z))^2
\right]+O(u^{-3}).
\end{aligned}
\tag{13}
\]

The apparent order-zero term vanishes by constant-term integration by parts. The identity
\(\operatorname{CT}e^{hT}D^2T=-h\operatorname{CT}e^{hT}(DT)^2\)
combines the two second-order exponent terms. The theta prefactor supplies \(S(Q)=(1-E_2(Q))/24\); this is not its logarithmic \(Q\)-derivative.

Now expand

\[
\log\frac{X+c+1/2}{X+c-1/2}
=\frac1{X+c}+\frac1{12(X+c)^3}+\cdots.
\]

Substitution of the highest and next-highest moment coefficients from (13) gives (10). The \(1/24\) vacuum terms cancel against the cubic correction in this last expansion. Formula (12) follows from connected Wick graphs with one contraction between the two moment vertices: the highest symbols differentiate to \((\kappa_i+T)^{-1}\), and the contraction is exactly \(K_Q\). Graphs with two or more contractions have lower mass degree and do not enter (11).

Consequently a finite rational profile insertion has the evaluated expansion

\[
\begin{aligned}
\left\langle\exp\left(\sum_i\varepsilon_iB_\lambda(\kappa_i,u)\right)\right\rangle
={}&\exp\left(\sum_i\varepsilon_iL(\kappa_i;Q)\right)\\
&\times\left[1+u^{-2}\left(
\sum_i\varepsilon_iL_1(\kappa_i;Q)
+\frac12\sum_{i,j}\varepsilon_i\varepsilon_j
\mathcal C(\kappa_i,\kappa_j;Q)
\right)+O(u^{-4})\right].
\end{aligned}
\tag{14}
\]

All three displayed contour functions are holomorphic for sufficiently small \(|Q|\): choose nested fixed circles on which \(|T_Q|<\min_i|\kappa_i|\), and then decrease \(|Q|\) to satisfy the contraction-kernel chamber. Uniform convergence permits the constant-term integrals. Thus (14) is an analytic evaluation of the first connected correction to a finite proper bulk profile ratio.

To return to the uncentered arguments in (8), replace each \(\kappa_i\) by \(\kappa_i-u^{-1}\) and expand; the resulting ordinary \(\kappa\)-derivatives account for the shift. The full second shape derivative still contains the ribbon insertions and sums that have not yet been reduced to a finite combination of these evaluated profile ratios. No full evaluation of \(R_3\) is asserted.

## Summation over every ribbon length

The endpoint product admits an exact profile realization for every ribbon length, not just one box. Set

\[
P_{\ell,\lambda}(z)=\prod_{j=0}^{\ell-1}Y_\lambda(z-j).
\]

For a legal Maya move \(p\to p+\ell\), equation (4) of [the ribbon trace](ribbon-trace.md) is
\(A(t)=P_{\ell,\lambda}(t-p)\).
Indeed, the product of Maya ratios telescopes to \((t-p+y)/(t-p-\ell+y)\), and the vacuum prefactors give exactly the finite polynomial in that equation. After cancellation, zeros of \(P_{\ell,\lambda}\) are precisely \(-p\) for legal moves. They are simple. Thus the complete normalized ribbon attachment is

\[
\mathcal A_{\lambda,\ell}^{a,b}(u)
=\frac{1-\ell^2/(b^2u^2)}{\ell^2}
\sum_{z:\,P_{\ell,\lambda}(z)=0}\operatorname{Res}_z
\frac{P_{\ell,\lambda}(z-bu)P_{\ell,\lambda}(z+ru)}
{P_{\ell,\lambda}(z)P_{\ell,\lambda}(z+au)}.
\tag{15}
\]

Let the four shifts be \(c_i=(-b,r,0,a)\) with signs \(\varepsilon_i=(1,1,-1,-1)\), and write \(\kappa_i=\zeta+c_i\). Define

\[
\mathcal R(\zeta;Q)=\frac{\mathcal Y(\zeta-b;Q)\mathcal Y(\zeta+r;Q)}
{\mathcal Y(\zeta;Q)\mathcal Y(\zeta+a;Q)},
\]

\[
\mathcal A(\zeta;Q)=\sum_i\varepsilon_iL_1(\kappa_i;Q),
\qquad
\mathcal B(\zeta;Q)=\frac12\sum_{i,j}\varepsilon_i\varepsilon_j
\mathcal C(\kappa_i,\kappa_j;Q).
\]

In (15), make the centered substitution

\[
z=\frac{\ell+1}{2}+u\zeta,
\qquad
\delta_j=\frac{\ell-1}{2}-j.
\]

Then \(P_{\ell,\lambda}(z+cu)=\prod_j\widetilde Y_\lambda(u(\zeta+c)+\delta_j)\). The identities

\[
\sum_j\delta_j=0,
\qquad
\sum_j\delta_j^2=\frac{\ell(\ell^2-1)}{12}
\]

and the evaluated profile cumulants give

\[
\boxed{
[u^1]\langle\mathcal A_{\lambda,\ell}^{a,b}(u)\rangle_{Q,ru}
=\frac1{\ell^2}\operatorname{Res}_{\zeta=0}\mathcal R(\zeta;Q)^\ell,
}
\tag{16}
\]

\[
\boxed{
\begin{aligned}
[u^{-1}]\langle\mathcal A_{\lambda,\ell}^{a,b}(u)\rangle_{Q,ru}
={}&\frac1{\ell^2}\operatorname{Res}_{\zeta=0}\mathcal R^\ell
\left[
\ell\mathcal A+\ell^2\mathcal B
+\frac{\ell(\ell^2-1)}{24}\partial_\zeta^2\log\mathcal R
-\frac{\ell^2}{b^2}
\right].
\end{aligned}
}
\tag{17}
\]

These formulas include the promoted proper rational remainder from every background partition. The factor multiplying \(\partial_\zeta^2\log\mathcal R\) includes both the shifted vacuum profile and the shifted logarithmic insertion; omitting the vacuum factor would miss its \(-1/\kappa_i^2\) contribution.

Now set \(Q=q^r\) and \(X=q^b\mathcal R(\zeta;q^r)\). The sum over all ribbon lengths is explicit:

\[
\boxed{
\sum_{\ell\ge1}q^{b\ell}[u^1]
\langle\mathcal A_{\lambda,\ell}^{a,b}\rangle_{q^r,ru}
=\operatorname{Res}_{\zeta=0}\operatorname{Li}_2(X),
}
\tag{18}
\]

\[
\boxed{
\begin{aligned}
\sum_{\ell\ge1}q^{b\ell}[u^{-1}]
\langle\mathcal A_{\lambda,\ell}^{a,b}\rangle_{q^r,ru}
={}&\operatorname{Res}_{\zeta=0}\Bigg[
-\mathcal A\log(1-X)
+\left(\mathcal B-\frac1{b^2}\right)\frac X{1-X}\\
&\quad+\frac{\partial_\zeta^2\log\mathcal R}{24}
\left(\frac X{(1-X)^2}+\log(1-X)\right)
\Bigg].
\end{aligned}
}
\tag{19}
\]

Both right sides are holomorphic for sufficiently small \(|q|\). Choose a small fixed \(\zeta\)-circle excluding \(-a,b,-r\), choose the auxiliary nested profile circles uniformly for its four shifted arguments, and decrease \(|q|\) until \(|X|<1\) everywhere on the \(\zeta\)-circle. The polylogarithm and logarithm series then converge normally. Consequently both Laurent coefficients of the complete NO-normalized one-transfer first-derivative trace have positive cusp-convergence radius, with the entire background and ribbon-length sums included.

At \(Q=0\), (16) reproduces the earlier background-independent coefficient \(c_\ell^{a,b}\). Equations (16)–(19) additionally evaluate its full bulk correction. They concern the \(D=1\) part of the first shape derivative. The equal-partition derivative and the remaining second-derivative defect sectors must still be assembled to determine \(R_3\).
