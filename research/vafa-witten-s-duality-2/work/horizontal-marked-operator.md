# Marked horizontal fundamental operator

Date: 2026-11-15. Status: exact boundary vertex, charge-projected formal trace and all-size marked-current contour, awaiting independent review. The analytic transfer at the end is conditional on the stated semiclassical profile jets of the content-deformed background; fixed-equivariant-parameter convergence is not claimed.

## Result and scope

The first-color fundamental insertion is a Carlsson–Okounkov boundary vertex. Its complete normal-mass jet is obtained from one creation current and its square, including every disconnected configuration. Along the combined direction required for the horizontal response, the regular dressing has an exact all-size Heisenberg contour with one rational profile symbol. Its principal symbol is

\[
\boxed{
\mathcal R_{\rm mark}(\zeta)
=\frac{M^2-\zeta^2}{\zeta}
\frac{\mathcal Y(A+\zeta+M)\mathcal Y(A+\zeta-M)}
{\mathcal Y(A+\zeta)^2},\qquad A=2a.
}
\tag{1}
\]

The sign, the power of \(h\), and the second-color fundamental deformation are retained below. The operator construction does not replace a Hadamard ratio of Ext entries by an inverse Ext operator.

The background is the content-deformed free-fermion trace in [the horizontal regularity note](horizontal-regularity.md), not the undeformed NO state. Its fixed-\(h\) instanton series can have zero radius. All fermionic determinants in this note are therefore coefficientwise formal identities unless a separate semiclassical jet estimate is explicitly assumed.

## Boundary vertex for both deformation parameters

Keep \(h=\epsilon_1\) and \(a\) fixed, set

\[
\eta=\epsilon_1+\epsilon_2,\qquad
\delta=m-a,\qquad
\varepsilon=\eta/h,\quad d=\delta/h,\quad
\alpha=1-\varepsilon,
\quad t=M/h,\quad v=A/h.
\]

The first-color fundamental factor is

\[
P_\lambda(\delta,\eta)
=\prod_{(i,j)\in\lambda}
\bigl(\delta+h(i-j)+(j-1)\eta\bigr).
\]

Reversing the cells within each row gives the exact identity

\[
\boxed{P_\lambda(\delta,\eta)=N_{\lambda\varnothing}^{(\eta)}(\delta-\eta).}
\tag{2}
\]

The Carlsson–Okounkov normalized vertex, transported to the fixed Hall space and applied to the vacuum, is consequently

\[
\boxed{
K(\delta,\eta)|0\rangle
=\exp\left(-\frac{\delta}{h\sqrt\alpha}C\right)|0\rangle,
\qquad C=\sum_{S>0}\frac{\alpha_{-S}}S.
}
\tag{3}
\]

The annihilation exponential disappears on the vacuum. The corresponding matrix coefficient is \(P_\lambda/[(-h)^{|\lambda|}\sqrt{j_\lambda(\alpha)}]\), with the same integral-Jack norm and degree phases as the regular-variation convention. In the fixed physical symmetric-function gauge the creation coefficient is \(-\delta/(h\alpha)\), with the explicit degree-rescaled current of that gauge.

In particular, the Hall-space jets are

\[
K_\delta|_0=-\frac Ch,
\qquad K_{\delta\delta}|_0=\frac{C^2}{h^2},
\qquad K_{\delta\eta}|_0=-\frac{C}{2h^2},
\]

\[
\boxed{(\partial_\delta^2+2\partial_\delta\partial_\eta)K|_0
=\frac{C^2-C}{h^2}.}
\tag{4}
\]

Also \(K(0,\eta)|0\rangle=|0\rangle\) identically. Hence the pure \(\eta^2\) derivative of the marked block is zero. This permits evaluation of the required combined derivative along \(\delta=\eta\), without claiming that an arbitrary two-parameter mass derivative is a pure shape derivative.

At \(\eta=0\), (3) is equally the hook-content identity

\[
P_\lambda(\delta,0)
=(-h)^{|\lambda|}H_\lambda
\langle\lambda|e^{-(\delta/h)C}|0\rangle.
\tag{5}
\]

Thus its first jet has one Frobenius pair and its second has at most two. The operator \(C^2\) includes both disconnected pairs and the contacts producing a single ribbon; it must not be restricted to the Durfee-two endpoints alone.

## Exact self-dual conditional content operator

Write \(c=j-i\) for ordinary content, and use the centered transition profile \(Y_\mu\). Ext-character linearity in the second partition gives

\[
\frac{N_{\mu\lambda}(v)}{N_{\mu\varnothing}(v)}
=\prod_{s\in\lambda}Y_\mu(v+c_s).
\tag{6}
\]

Therefore the cross-adjoint factor relative to the empty first color is the exact scalar content product

\[
\prod_{s\in\lambda}\Phi_\mu(v+c_s),\qquad
\Phi_\mu(w)=\frac{Y_\mu(w+t)Y_\mu(w-t)}{Y_\mu(w)^2}.
\tag{7}
\]

For fixed \(\mu\), the full self-dual marked sum is consequently

\[
\mathscr Z_\mu(\delta)
=\sum_\lambda q_1^{|\lambda|}D_\lambda(t)
\prod_{s\in\lambda}\bigl[(\delta-hc_s)\Phi_\mu(v+c_s)\bigr].
\tag{8}
\]

The outer background weight still contains the second-color factor
\(\prod_{s\in\mu}(A+\delta-hc_s)\). It has not been held constant while differentiating \(\delta\).

Equation (8) is a precise hypergeometric content deformation of a NO vertex. Let

\[
\rho_\mu(k;\delta)=(\delta-hk)\Phi_\mu(v+k),\qquad
R_k/R_{k-1}=\rho_\mu(k;\delta).
\]

The content product is \(\prod_iR_{\lambda_i-i}/R_{-i}\), so it is a diagonal exponential of fermion number operators at generic \(\delta\). At \(\delta=0\), its positive-Maya-mode weights vanish, and its charge-zero action reduces to the vacuum projector. Differentiating a nonsingular exponential logarithm at this point would be invalid; (3), or the finite determinant below, supplies its regular jet.

For an exact finite-cutoff expression, use modes \(-K,\ldots,L\), with vacuum occupied modes \(-K,\ldots,-1\). Let \(\mathsf U_t\) be the one-particle matrix of the normally ordered CO vertex, and let \(\mathsf A\) be diagonal with entries \(q_1^kR_k\). Then

\[
\boxed{
\mathscr Z_\mu(\delta)
=\lim_{K,L\to\infty}
\frac{[\xi^K]\det(1+\xi\mathsf U_t\mathsf A)}
{\prod_{i=1}^{K}q_1^{-i}R_{-i}}.
}
\tag{9}
\]

The limit means coefficientwise stabilization in \(q_1\). The coefficient \([\xi^K]\) is the essential charge-zero projection. At fixed instanton degree, sufficiently large cutoffs reproduce every matrix entry involved. The CO matrix is kept in its ordered product form; commuting its two triangular factors before taking the vacuum normalization would introduce an incorrect central factor.

Since \(R_k\) for \(k\ge0\) has one factor \(\delta\), the first two derivatives of (9) select one or two particle-hole pairs. By complementary-minor identities these are respectively \(2\times2\) and \(4\times4\) minors of the Gaussian particle-hole kernel. This is a finite-jet identity, not a trace-class estimate for the infinite determinant.

## Combined direction and regular dressing

Now impose \(\delta=\eta\), or \(d=\varepsilon\), at fixed \(a,h\). By (2), the two fundamental factors become

\[
N_{\lambda\varnothing}^{(\eta)}(0),\qquad
N_{\mu\varnothing}^{(\eta)}(A).
\]

In dimensionless variables the exact second-color baseline is

\[
\boxed{
G_\mu(\varepsilon)
=D_\mu^{(\varepsilon)}(t)
\prod_{s\in\mu}
\frac{(v+t+\varepsilon-c_s)(v-t-c_s)}{v-c_s},
\quad c_s=\alpha(j-1)-(i-1).
}
\tag{10}
\]

Its physical degree weight is \((q_2h)^{|\mu|}\). In particular the second-color fundamental deformation is incorporated in (10). The self-dual value is exactly the content-deformed background of the horizontal regularity note.

The relative cross factor remains a content product, now with

\[
\Phi_\mu^{(\varepsilon)}(w)
=\frac{Y_\mu^{(\varepsilon)}(w+t)
Y_\mu^{(\varepsilon)}(w-t-\varepsilon)}
{Y_\mu^{(\varepsilon)}(w)Y_\mu^{(\varepsilon)}(w-\varepsilon)}.
\tag{11}
\]

After dividing the first-color fundamental by its Euler norm, the regular coefficient for that color is

\[
H_{\lambda;\mu}(\varepsilon)
=N_{\lambda\lambda}^{(\varepsilon)}(t)
\prod_{s\in\lambda}\Phi_\mu^{(\varepsilon)}(v+c_s).
\tag{12}
\]

This is the class to which the creation current is contracted. Its self-Ext factor has the exact content decomposition

\[
N_{\lambda\lambda}^{(\varepsilon)}(t)
=\prod_{s\in\lambda}(t+\varepsilon-c_s)(t+c_s)
\prod_{s,s'\in\lambda}I_\varepsilon(t+c_s-c_{s'}),
\]

\[
I_\varepsilon(w)=\frac{(w-\alpha)(w+1)}{w(w+\varepsilon)}.
\tag{13}
\]

Thus the regular class, including its self-interaction, is a finite product of rational content functions. No unknown intermediate Jack matrix entry remains.

## All-size boundary-current contour

The source vacuum in the Heisenberg pushforward contributes \(1/z\). Define

\[
b_\mu^{(\varepsilon)}(z)
=\frac{(t+\varepsilon-z)(t+z)}z\,
\Phi_\mu^{(\varepsilon)}(v+z).
\]

The ordered Heisenberg formula used in [the shuffle transition](shuffle-transition.md) gives, for every \(S\ge1\),

\[
\boxed{
\begin{aligned}
\sum_{|\lambda|=S}H_{\lambda;\mu}
\left(\frac{p_S}{S}\right)_{\lambda\varnothing}
={}&\frac{I_\varepsilon(t)^S}{S}
\oint_{\rm ord}
\frac{\prod_{i=1}^{S}b_\mu^{(\varepsilon)}(z_i)}
{\prod_{i=1}^{S-1}(z_i-z_{i+1}+\varepsilon)}\\
&\times\prod_{i<j}
\frac{I_\varepsilon(t+z_i-z_j)I_\varepsilon(t-z_i+z_j)}
{I_\varepsilon(z_i-z_j)}
\prod_i\frac{dz_i}{2\pi i}.
\end{aligned}
}
\tag{14}
\]

The physical external degree factor is \((q_1h)^S\). The contours have descending radii and the inherited geometric/contact prescription. At each fixed coefficient, they can be scaled while excluding the nonzero mass poles. Equation (14) contains all the generic Jack skew states activated by the boundary current, including those absent from a ribbon-only expansion.

Set \(z_i=\zeta_i/h\). Each cell factor in (14) has leading degree \(h^{-1}\), and the factor \((q_1h)^S\) cancels those \(S\) powers. The \(S\) differentials and \(S-1\) chain denominators leave exactly one further \(h^{-1}\), independently of \(S\). The leading scaled cell is (1). The pair and scalar factors are \(1+O(h^2)\), including their first \(\varepsilon\)-derivatives.

This pins the leading release sign. If \(\mathcal T\) denotes the normalized creation-current contraction, then the boundary vertex gives \(\partial_\delta\log B|_0=-\mathcal T/h\). The ordered-chain identity therefore gives

\[
\boxed{
g_{\rm release}
:=-[h^{-2}]\,\partial_\delta\log B
=\operatorname{Res}_{\zeta=0}\operatorname{Li}_2(q_1\mathcal R_{\rm mark}(\zeta)),
}
\tag{15}
\]

whenever the background principal profile factorization used to define \(\mathcal Y\) exists. The left notation means the leading prepotential coefficient, equivalently \(-\operatorname{CT}_h h^2\partial_\delta\log B\). For the empty second-color background, the zero equation \(1-q_1\mathcal R_{\rm mark}=0\) is exactly

\[
\zeta(\zeta+A)^2
+q_1(\zeta^2-M^2)((\zeta+A)^2-M^2)=0.
\]

This follows directly from the one-body symbol, without matching a finite instanton coefficient.

## Exact connected operator allocation

Let \(Z_b\) be the first-color-empty series, retaining both \(\delta\) and \(\eta\), and put \(B=Z/Z_b\). Normalize the regular boundary functional by \(Z_b\), and write its contractions with \(C,C^2\) as \(\mathcal T,\mathcal U\). Equation (4) gives the exact identity

\[
\boxed{
h^2(\partial_\delta^2+2\partial_\delta\partial_\eta)\log B\big|_0
=\mathcal U-\mathcal T-\mathcal T^2
-2h(\partial_\delta+\partial_\eta)\mathcal T\big|_0.
}
\tag{16}
\]

The derivatives of \(\mathcal T\) include the regular dressing and the second-color fundamental factor. Axis exchange makes \(\partial_\delta\log B\) even in \(h\), hence \(\mathcal T=-h\partial_\delta\log B\) is odd and has zero Laurent constant. Therefore the marked part of the requested horizontal response is

\[
\boxed{
R_{\rm mark}
=-\operatorname{CT}_h(\mathcal U-\mathcal T^2)
+2\operatorname{CT}_h\partial_\varepsilon
\mathcal T(\delta=\eta=h\varepsilon)\big|_0.
}
\tag{17}
\]

The first-color-empty contribution remains separate. Formula (17) is twice the standard \(-\tfrac12\partial_\varepsilon^2\log B\) allocation; this factor must not be lost when importing the ordered-chain calculation.

## Required background jets and analytic transfer

The exact contour (14) reduces the remaining analytic input to the normalized content-deformed background. Sufficient data are:

* Principal factorization of finite balanced transition-profile products into a function \(\mathcal Y(\kappa;q_2)\), holomorphic on the required fixed spectral annuli for small \(q_2\).
* An additive first \(h\)-coefficient \(\mathcal J_{\rm mat}(\kappa;q_2)\) in their normalized \(\varepsilon\)-derivative along (10).
* A holomorphic leading connected profile covariance of order \(h^2\), with its first parameter jet controlled at that order.

These are semiclassical coefficient statements. They do not follow from fixed-\(h\) Fredholm trace convergence, which is false in general here.

Given these inputs, write \(\ell=\log\mathcal Y\). The complete marked one-body first insertion is

\[
\boxed{
\begin{aligned}
\chi_{\rm mark}(\zeta)={}&
\mathcal J_{\rm mat}(A+\zeta+M)
+\mathcal J_{\rm mat}(A+\zeta-M)
-2\mathcal J_{\rm mat}(A+\zeta)\\
&+\frac1{M-\zeta}
-\ell'(A+\zeta-M)+\ell'(A+\zeta).
\end{aligned}
}
\tag{18}
\]

The second line differentiates the self-Ext cell factor and both explicit \(-\varepsilon\) profile shifts in (11). The background normalization and its second-color mass change belong to \(\mathcal J_{\rm mat}\), rather than an omitted separate mean.

The Hardy-chain theorem then sums the regular derivative over every \(S\): it is the logarithmic insertion \(-\operatorname{Res}\chi_{\rm mark}\log(1-q_1\mathcal R_{\rm mark})\) plus the universal quadratic Cauchy term. The connected two-current term uses the stated background covariance and the explicit mass interaction

\[
H_M(\Delta)=\frac1{\Delta^2}
-\frac1{(\Delta-M)^2}-\frac1{(\Delta+M)^2}.
\tag{19}
\]

Its logarithmic resummation has the same normally convergent form. On fixed endpoint annuli with \(|q_1\mathcal R_{\rm mark}|<1\), these formulas give a common bidisk and an exponential bound in both external size and background degree. Thus no further all-length marked-block estimate is required once the three background jets above are established. Their proof and evaluation for the content-deformed state, followed by the eventual Coulomb-parameter residue, remain outside this operator reduction.
