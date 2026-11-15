# Complete linear-current response

Date: 2026-11-15. Status: evaluated all-size constituent with positive convergence radius, awaiting independent review. The quartic Jack-connection variation remains separate.

## Result

The entire linear-Heisenberg part of the regular same-edge variation is evaluated by convergent profile contours. For each block \((a,b)=(1,2)\) or \((2,1)\),

\[
R_{\rm linear}^{a,b}=R_{\rm shift}^{a,b}+R_{\rm cr}^{a,b}.
\tag{1}
\]

The dilation contribution is zero. The two nonzero terms are given by (6) and (10). Every background and both ribbon lengths are included. These terms belong to the remaining regular variation, and do not duplicate the already evaluated connected double-creation piece.

## Exact allocation

In the Hall gauge of [the regular-variation note](regular-variation.md),

\[
V_j=e^{-juC}e^{juA},\qquad
\partial_jV_j=u(-CV_j+V_jA).
\]

Consequently

\[
\boxed{P_{j,c}=-CV_j+\left(\frac j2-\frac c u\right)\partial_jV_j.}
\tag{2}
\]

Applying the entrywise Leibniz rule to the fused matrix gives

\[
H_{1,\rm linear}=H_{\rm dil}+H_{\rm shift}+H_{\rm cr},
\qquad H_{\rm dil}=\frac u2\partial_uH_0,
\]

\[
\frac{(H_{\rm shift})_{\lambda\mu}}{(H_0)_{\lambda\mu}}
=\frac1u\left(\partial_1\log(V_1)_{\mu\lambda}
-\partial_3\log(V_3)_{\mu\lambda}\right).
\]

For each constituent \(T\), preserve the connected normalization:

\[
R_T^{a,b}=\operatorname{CT}_{u=\infty}
\left[\frac{\operatorname{Tr}(q^{aN}H_Tq^{bN}C)}{Z_0}+A_TF_{ab}\right],
\]

\[
A_T=\frac{\operatorname{Tr}(q^{3N}H_T)}{Z_0},\qquad
F_{ab}=-\frac{\operatorname{Tr}(q^{aN}H_0q^{bN}C)}{Z_0},
\qquad Z_0=P(q^3)^{9u^2-1}.
\tag{3}
\]

This allocation uses the pure \(-CV_j\) term in (2). It is different from retaining only the left-creation term in the unrearranged formula for \(P_{j,c}\).

## Dilation

At fixed \(q\),

\[
\frac{\operatorname{Tr}(q^{aN}H_{\rm dil}q^{bN}C)}{Z_0}
=-\frac u2\partial_uF_{ab}
-\frac u2(\partial_u\log Z_0)F_{ab}.
\]

The second term cancels against \(A_{\rm dil}F_{ab}\). The Laurent constant of the remaining logarithmic derivative is zero:

\[
\boxed{R_{\rm dil}^{a,b}=0.}
\tag{4}
\]

No parity assumption is needed.

## Shift contribution

Use the functions of [the classical-profile note](classical-profile.md), with \(Q=q^3\). For the outer ribbon put

\[
\kappa_i=\zeta+c_i,\quad c_i=(-b,3,0,a),\quad
\varepsilon_i=(1,1,-1,-1),
\]

\[
\mathcal R_{ab}(\zeta;Q)=\prod_i\mathcal Y(\kappa_i;Q)^{\varepsilon_i},
\qquad X=q^b\mathcal R_{ab}(\zeta;q^3).
\]

Let \(G_j\) be the hook symbol in [the diagonal response](diagonal-response.md), and define

\[
\mathcal D_j(\zeta;Q)=
\sum_i\varepsilon_i\operatorname{CT}_{z,w}
\frac{K_Q(w/z)G_j(z;Q)}{\kappa_i+T(w)},
\]

\[
\mathcal D_{\rm prof}(\zeta;Q)=
\partial_\zeta\log\frac{\mathcal Y(\zeta+1;Q)}{\mathcal Y(\zeta+3;Q)}.
\tag{5}
\]

Then the fully connected shift contribution is

\[
\boxed{
R_{\rm shift}^{a,b}
=\operatorname{Res}_{\zeta=0}
\left[2(\mathcal D_1-\mathcal D_3)+\mathcal D_{\rm prof}\right]
\log(1-X).
}
\tag{6}
\]

The [shift-current response](shift-current-response.md) gives the full derivative calculation and convergence proof. Its exact ribbon insertion is

\[
2u(S_1-S_3)+
\partial_z\log\frac{P_{L,\lambda}(z+u)}{P_{L,\lambda}(z+3u)}.
\]

The unconnected hook means cancel against \(A_{\rm shift}=2u(J_1-J_3)\). The remaining hook/profile covariance and classical profile derivative give (6). Both mass arguments are shifted together; an incorrect relative sign in their independent derivatives would change the result.

## Finite creation-current kernel

For every nonzero integer \(j\) used below, set

\[
c_j(\mu,\lambda;u)=\frac{(CV_j)_{\mu\lambda}}{(V_j)_{\mu\lambda}}.
\]

There is an exact removal-contour identity:

\[
\boxed{
c_j(\mu,\lambda;u)=
\sum_{M\ge1}\frac1{M^2}
\operatorname{Res}_{z\approx ju}
\frac{P_{M,\mu}(z-ju)}{P_{M,\lambda}(z)}.
}
\tag{7}
\]

The contour encloses the numerator's removal poles translated by \(ju\), and excludes the denominator cluster near zero. Only \(M\le|\mu|\) contribute.

For a direct proof, sum the matrix product \(CV_j\) over \(\nu\) with \(\mu/\nu\) a ribbon of length \(M\), height \(h\), and Maya move \(p\to p+M\). The matrix element of \(C\) is \((-1)^h/M\). The finite-Maya Ext product gives

\[
\frac{(V_j)_{\nu\lambda}}{(V_j)_{\mu\lambda}}
=(-1)^M\frac{H_\mu}{H_\nu}
\frac{N_{\nu\lambda}(ju)}{N_{\mu\lambda}(ju)},\qquad
\frac{N_{\mu\lambda}(ju)}{N_{\nu\lambda}(ju)}
=P_{M,\lambda}(ju-p),
\]

\[
\operatorname{Res}_{z=-p}P_{M,\mu}(z)
=(-1)^{M+h}M\frac{H_\mu}{H_\nu}.
\]

Substitution matches every term with its residue in (7). This finite proof requires no regularization of a divergent right-creation expansion.

## Evaluated connected current

Combine (7) with an outer ribbon \(\lambda\to\mu\). The three types are base diagonal \(c_j(\lambda,\lambda)\), target diagonal \(c_j(\mu,\mu)\), and off-diagonal \(c_j(\mu,\lambda)\).

Use centered spectral variables: \(\zeta_1\) circles zero, while \(\zeta_2\) circles \(j\), with small radii \(\rho_1<\rho_2\). Put

\[
X=q^b\mathcal R_{ab}(\zeta_1;q^3),\qquad
Y=\frac{\mathcal Y(\zeta_2-j;q^3)}{\mathcal Y(\zeta_2;q^3)}.
\]

Let \(\mathcal C_{o,c}\) be the signed covariance between the outer four-profile ratio and the current's two profiles with shifts \((-j,0)\) and signs \((1,-1)\). For \(d=\zeta_2-\zeta_1\), define

\[
\mathcal H_j^{\rm base}=0,\qquad
\mathcal H_j^{\rm target}=d^{-2}-(d-j)^{-2},\qquad
\mathcal H_j^{\rm off}=-(d-j)^{-2}.
\]

The complete connected contraction is

\[
\boxed{
\Xi_j^\tau=
\operatorname{Res}_{\zeta_1\approx0}\operatorname{Res}_{\zeta_2\approx j}
(\mathcal C_{o,c}+\mathcal H_j^\tau)
\log(1-X)\log(1-Y).
}
\tag{8}
\]

It equals the Laurent constant of the joint all-length outer-ribbon/current trace minus \(F_{ab}\langle c_j(\lambda,\lambda)\rangle\). The complete profile derivation is in [the creation-variation kernel](creation-variation-kernel.md).

In the shifted-contour convention of (8), the exact update factors are \(1\), \(\Gamma(0)/\Gamma(-ju)\), and \(\Gamma(-ju)^{-1}\). Their centered \(u^{-2}\) terms give \(LM\mathcal H_j^\tau\). The contour includes every created removal contact, while profile zeros cancel illegal moves. The mixed NO covariance contributes \(LM\mathcal C_{o,c}\); all one-profile genus-one terms cancel against the separate means. Summing \(X^LY^M/(LM)\) gives (8).

At \(Q=0\), \(Y=(\zeta_2-j)/\zeta_2\), so a sufficiently small circle about \(j\) has \(|Y|<1\). This persists for small \(|q|\), and \(|X|<1\) also holds. Thus the internal current sum converges without an extra \(q^M\) factor. The separated contours keep every covariance and contact denominator uniformly controlled. Equation (8) is holomorphic near \(q=0\).

## Complete creation assembly

Define the finite lists

\[
\gamma_1(-1)=-1,
\]

\[
\gamma_2(-2)=-1,\qquad\gamma_2(-1)=-1,\qquad\gamma_2(1)=1,
\]

\[
\gamma_{\rm off}(3)=-1,\qquad
\gamma_{\rm off}(2)=1,\qquad
\gamma_{\rm off}(1)=1,
\tag{9}
\]

with other entries zero. They are the entrywise logarithmic derivatives of the two diagonal factors and \(V_3/(V_2V_1)\). Then

\[
\boxed{
R_{\rm cr}^{a,b}=
-\sum_j\left[
\gamma_a(j)\Xi_j^{\rm base}
+\gamma_b(j)\Xi_j^{\rm target}
+\gamma_{\rm off}(j)\Xi_j^{\rm off}
\right].
}
\tag{10}
\]

The minus sign comes from \(H_0C=-W'\). The connected contractions include the creation normalization term.

Explicitly, transposition and the mass derivative give
\(\langle c_j(\lambda,\lambda)\rangle=-uJ_j\), with \(J_{-j}=-J_j\). Hence

\[
A_{\rm cr}=-4uJ_1-2uJ_2+uJ_3.
\tag{11}
\]

This is exactly the sum of the diagonal means subtracted in (8), with coefficients (9).

## Remaining quartic sector

Equations (4), (6) and (10) complete every linear-current \(P_{j,c}\) contribution. The commutators \([V_j,\Omega]\), together with the final subtraction \([H_0,\Omega]\), are not included.

Their diagonal normalization is zero, because

\[
A_{\rm dil}+A_{\rm shift}+A_{\rm cr}
=9u^2\log P(Q)-u(2J_1+2J_2+J_3)=A_0.
\]

Therefore \(A_\Omega=0\), and the remaining regular same-edge response is precisely

\[
\operatorname{CT}_{u=\infty}
\frac{\operatorname{Tr}(q^{aN}H_\Omega q^{bN}C)}{Z_0}.
\]

Here \(H_\Omega\) is specified by [the regular-variation formula](regular-variation.md). Its quartic Fourier/contact evaluation is not proved by the linear-current theorem. No full same-edge or full \(R_3\) conclusion is asserted.
