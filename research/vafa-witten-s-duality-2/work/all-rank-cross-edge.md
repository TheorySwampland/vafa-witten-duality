# Distinct-edge response at fixed rank

Date: 2026-11-15. Status: exact three-block interaction and convergent connected contour for every fixed rank, awaiting independent review. This evaluates the distinct-edge sector; the other sectors belong to the all-rank assembly.

## Result

Fix positive integers \(a,b,c\), and put \(r=a+b+c\). Consider tuples with three consecutive constant blocks

\[
\lambda^a\mu^b\nu^c,\qquad
\lambda\subset\mu\subset\nu,
\]

where both successive differences are ribbons. Their lengths are \(L=|\mu|-|\lambda|\) and \(M=|\nu|-|\mu|\). This is the contribution with defects on the two distinct color edges after positions \(a\) and \(a+b\).

The connected second shape response of this sector is an explicitly convergent double logarithmic contour. It includes every common background, both arbitrary ribbon lengths and all sequential contacts. The exact rational interaction is

\[
\boxed{
H_{b,c}(\Delta)
=\frac1{\Delta^2}+\frac1{(\Delta+b)^2}
-\frac1{(\Delta-c)^2}-\frac1{(\Delta+b+c)^2}.
}
\tag{1}
\]

The dependence on \(a\) remains in the two profile ratios and in \(r\). No rank-three specialization is used in the derivation.

## Generic outer color rectangle

Set \(u=1/s\), \(\delta=\beta+1\), and use the dimensionless generic Ext polynomial

\[
N^{(\delta)}_{\rho\sigma}(t)
=\prod_{\square\in\rho}
\bigl(t-h_{\rho\sigma}+\delta(A_\rho+1)\bigr)
\prod_{\square\in\sigma}
\bigl(t+h_{\sigma\rho}-\delta A_\sigma\bigr).
\]

For an unordered color pair of positive difference \(d\), its cross factor is

\[
U_d[N]=
\frac{N((d-1)u)N((d+1)u-\delta)}
{N(du)N(du-\delta)}.
\tag{2}
\]

This is the generic adjoint color-pair formula of [the block trace](same-edge-response.md), before any shape specialization.

For two color intervals of lengths \(p,q\), separated by a gap of \(g\) colors, define their rectangle product by

\[
\Phi_{p,q}^{g}[N]
=\prod_{i=0}^{p-1}\prod_{j=0}^{q-1}
U_{p+g+j-i}[N].
\]

Telescoping the \(i\)-product first gives the exact generic identity

\[
\boxed{
\Phi_{p,q}^{g}[N]
=\prod_{j=0}^{q-1}
\frac{N((g+j)u)N((p+g+j+1)u-\delta)}
{N((p+g+j)u)N((g+j+1)u-\delta)}.
}
\tag{3}
\]

At \(\delta=0\), the remaining \(j\)-product telescopes as well:

\[
\left.\Phi_{p,q}^{g}[N]\right|_0
=\frac{N(gu)N((p+q+g)u)}
{N((p+g)u)N((q+g)u)}.
\tag{4}
\]

Let \(W_{\boldsymbol\lambda}(\delta)\) denote the full localization weight without its degree monomial. For the three-block tuple define

\[
\Gamma_\delta(t)=
\frac{N^{(\delta)}_{\nu\lambda}(t)
N^{(\delta)}_{\mu\mu}(t)}
{N^{(\delta)}_{\mu\lambda}(t)
N^{(\delta)}_{\nu\mu}(t)}.
\]

Cancellation of individual color pairs gives the generic identity

\[
\boxed{
\frac{W_{\lambda^a\mu^b\nu^c}(\delta)
W_{\mu^r}(\delta)}
{W_{\lambda^a\mu^{b+c}}(\delta)
W_{\mu^{a+b}\nu^c}(\delta)}
=\Phi_{a,c}^{b}[\Gamma_\delta].
}
\tag{5}
\]

Indeed, every pair lying in one block or in two adjacent blocks cancels. A pair from the first and third blocks contributes the relative Ext cross ratio \(\Gamma_\delta\) at each of the four masses in (2). These pairs form precisely the outer \(a\)-by-\(c\) rectangle, with gap \(b\). This proves (5) without replacing generic diagonal block weights by their self-dual limits.

## Two simple defects

At the self-dual point the diagonal weight is

\[
D_\lambda(ru)=\prod_{h\in H(\lambda)}\left(1-\frac{r^2u^2}{h^2}\right).
\]

Let \(K_{p,r-p}(\sigma,\rho;u)\) be the normalized first-ribbon kernel, so

\[
\left.\partial_\delta W_{\sigma^p\rho^{r-p}}\right|_0
=D_\sigma(ru)K_{p,r-p}(\sigma,\rho;u).
\]

Its all-rank Ext and profile formulas are proved in [the ribbon trace](ribbon-trace.md) and [the classical-profile calculation](classical-profile.md).

Both edge weights in the denominator of (5) have a simple zero in \(\delta\). The outer rectangle has only nonzero color masses because \(b\ge1\), so it is regular at zero for generic \(u\). Hence only its value, not its derivative, enters the second derivative of (5). Equations (4)–(5) give

\[
\boxed{
\frac{\left.\partial_\delta^2
W_{\lambda^a\mu^b\nu^c}\right|_0}{D_\lambda(ru)}
=2K_{a,b+c}(\lambda,\mu;u)
K_{a+b,c}(\mu,\nu;u)
\frac{\Gamma(bu)\Gamma(ru)}
{\Gamma((a+b)u)\Gamma((b+c)u)},
}
\tag{6}
\]

where \(\Gamma=\Gamma_0\). The factor two is the derivative of the two simple zeros.

If the two Maya moves are \(p\to p+L\) and \(q_0\to q_0+M\), with \(d=p-q_0\), the self-dual bilinear Ext character gives

\[
\boxed{
\Gamma(t;d)=
\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)}.
}
\tag{7}
\]

The same identity applies to sequential contacts, after the combined rational weight is formed.

## Common-background interaction

Let \(P_{M,\lambda}(z)=\prod_{j=0}^{M-1}Y_\lambda(z-j)\). The first ribbon updates the second profile by the exact formula

\[
\frac{P_{M,\mu}(z)}{P_{M,\lambda}(z)}
=\frac{(z+p+L)(z+p-M)}
{(z+p+L-M)(z+p)}.
\tag{8}
\]

At the second source coordinate \(z_2=-q_0\), its value after a shift by \(t\) is \(\Gamma(t)^{-1}\). The second attachment is the \((a+b,c)\) kernel, with profile shifts \((-c,r,0,a+b)\). Replacing its \(\mu\)-profile by the \(\lambda\)-profile therefore multiplies (6) by

\[
\frac{\Gamma(0)\Gamma((a+b)u)}
{\Gamma(-cu)\Gamma(ru)}.
\]

The resulting exact interaction over one common background is

\[
\boxed{
I_{a,b,c}
=\frac{\Gamma(0)\Gamma(bu)}
{\Gamma(-cu)\Gamma((b+c)u)}.
}
\tag{9}
\]

Take the first endpoint contour to select legal \(\lambda\to\mu\) additions, and the second outside it. The update (8) creates the legal second moves using the newly created particle and removes the blocked old moves. In common-background variables these contacts are the unshifted \(\Gamma(0)\) poles. They are included before the Laurent expansion. An isolated singular \(\Gamma(0)\) is never assigned a value independently of its profile factors.

Center the endpoints as

\[
z_1=(L+1)/2+u\zeta_1,\quad
z_2=(M+1)/2+u\zeta_2,\quad
\Delta=\zeta_2-\zeta_1.
\]

For any fixed nonzero color mass \(m\), or for the ordered zero-mass factor,

\[
\Gamma(mu)=
\frac{u^2(m+\Delta)^2-(L-M)^2/4}
{u^2(m+\Delta)^2-(L+M)^2/4}.
\]

Consequently

\[
I_{a,b,c}=1+\frac{LM}{u^2}H_{b,c}(\Delta)+O(u^{-4}),
\tag{10}
\]

with exactly (1).

## Connected contour

Put \(Q=q^r\). Use the rank-\(r\) classical profile and covariance

\[
\mathcal Y_r(\kappa;Q)
=\exp\operatorname{CT}_z\log(\kappa+T_r(z)),\qquad
T_r=rD_z\log\theta_Q(z),
\]

\[
\mathcal C_r(\kappa,\lambda;Q)
=\operatorname{CT}_{z,w}
\frac{K_Q(w/z)}{(\kappa+T_r(z))(\lambda+T_r(w))},
\]

\[
K_Q(v)=\sum_{n>0}n\left(\frac{v^n}{1-Q^n}
+\frac{Q^nv^{-n}}{1-Q^n}\right).
\]

Define the two ratios

\[
\mathcal R_1(\zeta;Q)=
\frac{\mathcal Y_r(\zeta-b-c)\mathcal Y_r(\zeta+r)}
{\mathcal Y_r(\zeta)\mathcal Y_r(\zeta+a)},
\quad
\mathcal R_2(\zeta;Q)=
\frac{\mathcal Y_r(\zeta-c)\mathcal Y_r(\zeta+r)}
{\mathcal Y_r(\zeta)\mathcal Y_r(\zeta+a+b)}.
\tag{11}
\]

Let \(\varepsilon=(1,1,-1,-1)\), and form the signed covariance \(\mathcal C_{12}\) by summing \(\varepsilon_i\varepsilon_j\mathcal C_r(\kappa_{1,i},\kappa_{2,j})\), with

\[
\boldsymbol\kappa_1=(\zeta_1-b-c,\zeta_1+r,\zeta_1,\zeta_1+a),
\quad
\boldsymbol\kappa_2=(\zeta_2-c,\zeta_2+r,\zeta_2,\zeta_2+a+b).
\]

Write \(F_{a,b+c}\) and \(F_{a+b,c}\) for the complete normalized first responses of these edges, and \(T_{a,b,c}\) for the normalized bare second derivative of the three-block tuples. The contribution to \(R_r\), including its mixed connected subtraction, is

\[
R_{a,b,c}=-\frac12\operatorname{CT}_{u=\infty}
\bigl(T_{a,b,c}-2F_{a,b+c}F_{a+b,c}\bigr).
\]

It has the exact evaluation

\[
\boxed{
\begin{aligned}
R_{a,b,c}(q)=-\operatorname{Res}_{\zeta_1}\operatorname{Res}_{\zeta_2}
\bigl[\mathcal C_{12}(
\zeta_1,\zeta_2;q^r)+H_{b,c}(\zeta_2-\zeta_1)\bigr]
&\log\bigl(1-q^{b+c}\mathcal R_1(\zeta_1;q^r)\bigr)\\
{}\times&\log\bigl(1-q^c\mathcal R_2(\zeta_2;q^r)\bigr).
\end{aligned}
}
\tag{12}
\]

The order is \(0<|\zeta_1|<|\zeta_2|\), with \(|\zeta_1|+|\zeta_2|<1/2\). Each residue includes its ordinary differential divided by \(2\pi i\).

For the connected derivation, the two endpoint measures supply \(u^2\). At relative order \(u^{-2}\), the product of the two profile insertions consists of their separate mean, self-covariance and finite-shift corrections, together with the mixed term \(LM\mathcal C_{12}\). Every separate correction, including both different ribbon prefactors, occurs also in the product of their independently normalized first responses and cancels. Equation (10) supplies the remaining \(LMH_{b,c}\). The resulting fixed-length coefficient is

\[
\operatorname{CT}_{u=\infty}
\bigl(T_{a,b,c}^{L,M}-2F_{a,b+c}^{L}F_{a+b,c}^{M}\bigr)
=\frac2{LM}\operatorname{Res}_{\zeta_1,\zeta_2}
\mathcal R_1^L\mathcal R_2^M(\mathcal C_{12}+H_{b,c}).
\tag{13}
\]

The degree is

\[
a|\lambda|+b|\mu|+c|\nu|
=r|\lambda|+(b+c)L+cM.
\]

Summing (13) over all \(L,M\ge1\) therefore gives the two logarithms in (12), with no additional multiplicity.

## Fixed-rank convergence

For fixed \(r\), choose the two endpoint circles as above. Every nonzero shifted pole in (1) remains outside, since \(b,c\ge1\); the zero-shift contact remains between the ordered circles. Choose auxiliary profile circles sufficiently small that \(|T_r|\) is uniformly less than every spectral argument on the endpoint contours, and then take \(|Q|\) sufficiently small. The theta products, covariance and profile ratios are uniformly holomorphic there.

More strongly, replace \(q^{b+c}\) and \(q^c\) by independent variables \(x,y\). The right side of (12) is holomorphic on a common polydisk in \((x,y,Q)\): decrease \(|x|,|y|\) until both logarithm arguments have modulus less than one uniformly. It follows that its coefficients obey a bound \(C A^L B^M D^N\). Substitution \((x,y,Q)=(q^{b+c},q^c,q^r)\) preserves a positive convergence radius.

There are only \(\binom{r-1}{2}\) triples \((a,b,c)\) for a fixed \(r\), one for each pair of distinct color edges. Their total connected contribution is therefore holomorphic near the cusp. The constants may depend on \(r\); no uniform bound as \(r\to\infty\) is asserted.

This completes the distinct-edge part needed for the all-fixed-rank finite-part convergence proof. It neither duplicates the same-edge response nor asserts a new modular identity.
