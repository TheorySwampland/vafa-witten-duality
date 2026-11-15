# Creation-current variation kernel

Date: 2026-11-15. Status: new exact contour evaluation and positive-radius theorem for the left-creation part of the regular variation, awaiting independent review. Connection and other parts of the full response are separate.

## Result

The entrywise quotient

\[
B_j(\mu,\lambda;u)=\frac{(CV_j)_{\mu\lambda}}{(V_j)_{\mu\lambda}},
\qquad C=\sum_{M>0}\frac{\alpha_{-M}}M,
\quad V_j=e^{-juC}e^{juA},
\]

has an exact removal-profile contour. After contraction with the external one-ribbon current, it becomes a double contour over a single NO background, including every contact. Its Laurent constant is a finite expression in the already evaluated profile mean and covariance, followed by explicitly convergent polylogarithm sums.

This proves positive cusp-convergence radius for every left-creation quotient required in [the regular variation](regular-variation.md), including its diagonal factors. No operator inverse is substituted for an entrywise quotient.

## Exact removal contour

Let \(P_{M,\lambda}(z)=\prod_{k=0}^{M-1}Y_\lambda(z-k)\). Then, for nonzero \(j\) and generic \(u\),

\[
\boxed{
B_j(\mu,\lambda;u)
=\sum_{M\ge1}\frac1{M^2}
\sum_{z:\,P_{M,\mu}\text{ has a pole}}
\operatorname{Res}_z
\frac{P_{M,\mu}(z)}{P_{M,\lambda}(z+ju)}.
}
\tag{1}
\]

The sum is finite for fixed \(\mu\): its poles describe the legal removals of an \(M\)-ribbon from \(\mu\).

To prove (1), write \(\nu\subset\mu\) for such a removal, with \(\nu\to\mu\) the Maya move \(p\to p+M\), of height \(h\). The ribbon rule gives \(C_{\mu\nu}=(-1)^h/M\). In the orthonormal Hall convention,

\[
(V_j)_{\alpha\beta}
=\frac{N_{\alpha\beta}(ju)}{(-1)^{|\alpha|}H_\alpha H_\beta}.
\]

Changing only the first argument of the Ext polynomial gives

\[
\frac{N_{\mu\lambda}(t)}{N_{\nu\lambda}(t)}
=P_{M,\lambda}(t-p).
\]

Also

\[
\operatorname{Res}_{z=-p}P_{M,\mu}(z)
=(-1)^{M+h}M\frac{H_\mu}{H_\nu}.
\]

Combining these three identities shows that the summand in \((CV_j)_{\mu\lambda}/(V_j)_{\mu\lambda}\) is exactly the corresponding residue in (1), including its sign and factor \(M^{-2}\).

## Contraction with an external ribbon

Fix \((a,b)=(1,2)\) or \((2,1)\), so \(a+b=3\), and let the external ribbon be \(\lambda\to\mu\), with Maya move \(p\to p+L\). Let \(K_{ab}(\lambda,\mu;u)\), \(g_{L,\lambda}^{a,b}\), and \(c_L^{a,b}=(1-L^2/(b^2u^2))/L^2\) be the kernels of [the ribbon trace](ribbon-trace.md).

There are three required insertions:

\[
B_j^{\rm off}=B_j(\mu,\lambda),\qquad
B_j^{\rm left}=B_j(\lambda,\lambda),\qquad
B_j^{\rm right}=B_j(\mu,\mu).
\]

Define their normalized sums by

\[
\mathcal F_j^{\mathsf t}(q,u)
=\frac1{Z_0}\sum_{\lambda}\sum_{\mu/\lambda\text{ ribbon}}
q^{3|\lambda|+bL}D_\lambda(3u)
K_{ab}(\lambda,\mu;u)B_j^{\mathsf t},
\tag{2}
\]

where \(Z_0=P(q^3)^{9u^2-1}\) and \(\mathsf t\) is one of `off`, `left`, `right`.

For \(d=z_2-z_1\), use

\[
\Gamma_{L,M}(t;d)=
\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)}.
\]

The exact profile update is \(P_{M,\mu}(z_2+t)/P_{M,\lambda}(z_2+t)=\Gamma(t;d)^{-1}\) after the external residue at \(z_1=-p\). Therefore the common-background interactions are

\[
I^{\rm off}=\Gamma(0)^{-1},\qquad
I^{\rm left}=1,\qquad
I^{\rm right}=\frac{\Gamma(ju)}{\Gamma(0)}.
\tag{3}
\]

For each \(L,M\), the exact contribution to (2) is the NO average of

\[
\boxed{
\frac{c_L^{a,b}(u)}{M^2}
\operatorname{CTRes}_{z_1,z_2}
g_{L,\lambda}^{a,b}(z_1;u)
\frac{P_{M,\lambda}(z_2)}{P_{M,\lambda}(z_2+ju)}
I^{\mathsf t}_{L,M}(z_2-z_1;u).
}
\tag{4}
\]

The external degree is \(q^{bL}\). There is no extra \(q^M\): the internal creation current is part of a vertex variation, rather than a second physical color-edge change.

## Contact prescription

Take the first endpoint contour inside the second. For each fixed coefficient, both may be large circles of radii \(\rho_1|u|<\rho_2|u|\), with \(\rho_1+\rho_2<1/2\), and \(|u|\) larger than the finitely many endpoint positions involved. All nonzero mass-shifted poles stay outside.

Taking the first residues selects legal external additions. In the `off` and `right` cases the interaction \(\Gamma(0)^{-1}\) then changes the internal removal poles from those of \(\lambda\) to those of \(\mu\). Its new contacts are at

\[
d=0,\qquad d=M-L.
\]

They correspond to removals into the position vacated by the external ribbon, or removals of the particle it created. These contacts are included in (4). When \(M=L\), the two factors coincide; cancellation with the unshifted profile factor leaves the correct single removal of the external ribbon. The zeros at the other two endpoint relations remove blocked old removals. This follows from the exact profile update, so no finite value is assigned to a singular isolated interaction factor.

As a normalization example, for \(\lambda=\varnothing\), \(L=M=1\), the `off` internal residue is \(-1/(ju)\), exactly \((CV_j)_{(1),\varnothing}/(V_j)_{(1),\varnothing}\). Thus the first external coefficient of (2) has Laurent constant \(3b/(aj)\).

## Evaluated Laurent constant

Use the classical profile \(\mathcal Y\), mean correction \(L_1\), and covariance \(\mathcal C\) evaluated in [the classical-profile note](classical-profile.md). Put \(Q=q^3\),

\[
R(\zeta_1;Q)=
\frac{\mathcal Y(\zeta_1-b;Q)\mathcal Y(\zeta_1+3;Q)}
{\mathcal Y(\zeta_1;Q)\mathcal Y(\zeta_1+a;Q)},
\qquad
T_j(\zeta_2;Q)=\frac{\mathcal Y(\zeta_2;Q)}{\mathcal Y(\zeta_2+j;Q)}.
\]

For the external ratio use shifts \(\boldsymbol\kappa_R=(\zeta_1-b,\zeta_1+3,\zeta_1,\zeta_1+a)\) and signs \(\varepsilon_R=(1,1,-1,-1)\). For the internal ratio use \(\boldsymbol\kappa_T=(\zeta_2,\zeta_2+j)\) and \(\varepsilon_T=(1,-1)\). Define

\[
A_R=\sum_i\varepsilon_{R,i}L_1(\kappa_{R,i}),
\qquad
B_R=\frac12\sum_{i,k}\varepsilon_{R,i}\varepsilon_{R,k}
\mathcal C(\kappa_{R,i},\kappa_{R,k}),
\]

with \(A_T,B_T\) defined in the same way, and

\[
C_{RT}=\sum_{i,k}\varepsilon_{R,i}\varepsilon_{T,k}
\mathcal C(\kappa_{R,i},\kappa_{T,k}).
\]

All these functions have parameter \(Q\). Center the endpoints by

\[
z_1=(L+1)/2+u\zeta_1,
\qquad z_2=(M+1)/2+u\zeta_2,
\qquad \Delta=\zeta_2-\zeta_1.
\]

The interactions in (3) then have expansion \(I^{\mathsf t}=1+LMu^{-2}H^{\mathsf t}+O(u^{-4})\), where

\[
H^{\rm left}=0,\qquad
H^{\rm off}=-\Delta^{-2},\qquad
H^{\rm right}=(\Delta+j)^{-2}-\Delta^{-2}.
\tag{5}
\]

The ordered endpoint contours retain these contact terms. In particular, a \(\Delta^{-2}\) integral is not replaced by a vanishing total derivative.

For fixed lengths, the evaluated Laurent constant of (4) is

\[
\begin{aligned}
\frac1{L^2M^2}\operatorname{CTRes}_{\zeta_1,\zeta_2}R^LT_j^M
\Big[&LA_R+L^2B_R+
\frac{L(L^2-1)}{24}\partial_{\zeta_1}^2\log R-\frac{L^2}{b^2}\\
&+MA_T+M^2B_T+
\frac{M(M^2-1)}{24}\partial_{\zeta_2}^2\log T_j\\
&+LM(C_{RT}+H^{\mathsf t})\Big].
\end{aligned}
\tag{6}
\]

This follows from the known first two profile cumulants and the symmetric finite shifts inside each \(P_L\) or \(P_M\). The two endpoint differentials contribute \(u^2\); only the relative \(u^{-2}\) terms enter the constant.

Set \(X=q^bR\), \(Y=T_j\), and \(\operatorname{Li}_s(z)=\sum_{n\ge1}z^n/n^s\), allowing the indices \(s=0,-1\). Summing (6) over every \(L,M\ge1\) gives the finite contour expression

\[
\boxed{
\begin{aligned}
E_j^{\mathsf t}(q):=\operatorname{CT}_{u=\infty}\mathcal F_j^{\mathsf t}
=\operatorname{CTRes}_{\zeta_1,\zeta_2}\Bigg\{&
\left[A_R\operatorname{Li}_1(X)
+(B_R-b^{-2})\operatorname{Li}_0(X)
+\frac{\partial_{\zeta_1}^2\log R}{24}
\big(\operatorname{Li}_{-1}(X)-\operatorname{Li}_1(X)\big)\right]
\operatorname{Li}_2(Y)\\
&+\operatorname{Li}_2(X)
\left[A_T\operatorname{Li}_1(Y)+B_T\operatorname{Li}_0(Y)
+\frac{\partial_{\zeta_2}^2\log T_j}{24}
\big(\operatorname{Li}_{-1}(Y)-\operatorname{Li}_1(Y)\big)\right]\\
&+(C_{RT}+H^{\mathsf t})
\operatorname{Li}_1(X)\operatorname{Li}_1(Y)
\Bigg\}.
\end{aligned}
}
\tag{7}
\]

The contours are fixed nested circles \(0<\rho_1<\rho_2\), \(\rho_1+\rho_2<1/2\), with their indicated orientation and differentials. Formula (7) is an evaluated bulk trace, not an unspecified matrix sum.

## Convergence

At \(Q=0\), \(\mathcal Y(\kappa;0)=\kappa\), so

\[
T_j(\zeta_2;0)=\frac{\zeta_2}{\zeta_2+j}.
\]

For every nonzero integer \(j\) needed here, the small second circle has \(|T_j|<1\). The classical-profile formulas are uniformly holomorphic on these compact endpoint contours for sufficiently small \(|Q|\), so this strict bound persists. Decrease \(|q|\) further until \(|q^bR|<1\) uniformly as well. Every polylogarithm series in (7), including those of indices zero and minus one, then converges normally. All covariance and interaction kernels are bounded on the ordered contours. This proves that \(E_j^{\mathsf t}\) is holomorphic near \(q=0\), hence has exponentially bounded coefficients.

This also explains why the absence of an internal degree factor \(q^M\) is harmless: the internal spectral ratio itself provides a strict geometric factor. At each original coefficient the removal sum was finite; equation (7) is its normally convergent resummation after the justified Laurent-coefficient evaluation.

## Parity and assembly convention

The complete contractions \(\mathcal F_j^{\mathsf t}\) are even Laurent series in \(u\). Indeed,

\[
Y_{\lambda^t}(z)=-Y_\lambda(2-z),
\]

so the centered products obey

\[
P_{n,\lambda^t}((n+1)/2+u\kappa)
=(-1)^nP_{n,\lambda}((n+1)/2-u\kappa).
\]

The signs cancel in the balanced ratios. The NO weight is invariant under transposition and under \(u\mapsto-u\); the centered cocycles, prefactor and two endpoint differentials are even. Thus

\[
\operatorname{CT}_{u=\infty}\big(u\mathcal F_j^{\mathsf t}\big)=0.
\tag{8}
\]

If the raw \(CV_j\) summands in equation (2) of [the regular variation](regular-variation.md) are kept separate from all \(V_jA\) summands, their off-diagonal coefficients are

\[
-\frac{3u}{2}B_3+(1+u)B_2+\frac u2B_1.
\]

By (8), that particular allocation retains only \(B_2\) in its Laurent constant. It must not be combined with a mass-shift formula obtained from a different allocation. In the decomposition used to assemble the remaining response,

\[
P_{j,c}=-CV_j+\left(\frac j2-\frac c u\right)\partial_jV_j,
\]

the pure-creation off-diagonal combination is instead

\[
-B_3^{\rm off}+B_2^{\rm off}+B_1^{\rm off}.
\]

All three coefficients are constant, so all three must be retained. Their mass-derivative counterpart is then handled separately. The pure-creation diagonal coefficients are

\[
\gamma_1(-1)=-1,
\qquad
\gamma_2(-2)=-1,\quad\gamma_2(-1)=-1,\quad\gamma_2(1)=1,
\]

with every other \(\gamma\) zero. Since \((H_0)_{\lambda\mu}C_{\mu\lambda}=-D_\lambda(3u)K_{ab}(\lambda,\mu;u)\), the pure-creation part of the regular-variation trace in this mass-split allocation has Laurent constant

\[
\boxed{
-\left(-E_3^{\rm off}+E_2^{\rm off}+E_1^{\rm off}\right)
-\sum_j\gamma_a(j)E_j^{\rm left}
-\sum_j\gamma_b(j)E_j^{\rm right}.
}
\tag{9}
\]

Every term in (9) is evaluated by (7) and has positive convergence radius. This allocation retains the mass-shift terms exactly once.

## Connected simplification

Let \(\mathcal F_{ab}\) be the complete normalized external first-response trace, and let

\[
G_j(Q,u)=\left\langle B_j(\lambda,\lambda;u)\right\rangle_{Q,3u}.
\]

The latter uses the internal removal contour alone, with the same \(M^{-2}\) prefactor and profile ratio \(T_j\). For each of the three interaction types define

\[
\Xi_j^{\mathsf t}(q)=\operatorname{CT}_{u=\infty}
\left(\mathcal F_j^{\mathsf t}-\mathcal F_{ab}G_j\right).
\]

Subtracting the product of the two separately normalized traces cancels every one-profile mean correction, self-covariance, finite-shift correction, and external prefactor correction in (6). The cross-covariance and interaction remain. Consequently

\[
\boxed{
\Xi_j^{\mathsf t}(q)=
\operatorname{CTRes}_{\zeta_1,\zeta_2}
\left(C_{RT}+H^{\mathsf t}\right)
\log\left(1-q^bR\right)\log\left(1-T_j\right).
}
\tag{10}
\]

The two negative signs in \(\operatorname{Li}_1=-\log(1-z)\) cancel. Equation (10) retains the same ordered contours and contact terms as (4). Its convergence follows from the same strict bounds on \(|q^bR|\) and \(|T_j|\) used for (7).

With the mean subtraction allocated to the pure-creation part consistently with the mass-split decomposition, its connected contribution is the negative weighted sum

\[
-\left(-\Xi_3^{\rm off}+\Xi_2^{\rm off}+\Xi_1^{\rm off}\right)
-\sum_j\gamma_a(j)\Xi_j^{\rm left}
-\sum_j\gamma_b(j)\Xi_j^{\rm right}.
\]

The overall minus sign comes from the external relation \(H_0C=-D_\lambda K_{ab}\), not from reversing an internal contour. Dilation, mass-shift, and Jack-connection contributions are assembled separately; no convergence claim for an unassembled term is inferred here.
