# Horizontal Nekrasov regularity from compact geometry

Date: 2026-11-15. Status: new coefficientwise regularity proof and exact finite-jet reduction, awaiting independent review. It does not evaluate the horizontal universal functions or prove their analytic convergence.

## Result and mass convention

Let \(Z(x,z;a,m,M;q)\) be the rank-two cohomological framed instanton series with tangent Euler ratio \(e(T\otimes\mathbb C_M)/e(T)\) and one fundamental Euler factor \(e(V\otimes\mathbb C_m)\). The framing weights are \((-a,a)\). Put \(F=\log Z\).

For generic auxiliary masses \((a,m,M)\), the following is a formal identity coefficient by coefficient in \(q\):

\[
\boxed{xzF(x,z;a,m,M;q)\text{ is regular at }(x,z)=(0,0).}
\tag{1}
\]

The coefficients are rational functions of the masses. Thus (1) also holds after any specialization of the masses at which those coefficient functions are defined. This proves the `weakNEK` assumption used in Appendix B of [Göttsche–Kool](source/gk-1703.07196v4/README.md), after correcting the mass convention explained next.

The actual horizontal local integrand in their equation `Zcomb` has numerator \(c(T)\). With the displayed Euler-class definition of their \(Z^{\rm inst}\), this is **physical adjoint mass \(M=1\)**, since \(c(T)=e(T\otimes\mathbb C_1)\). The appendix writes \(M=0\); this can only be used if \(M\) is redefined as displacement from physical mass one. Its displayed definition does not make that redefinition. This note always uses physical mass.

The discrepancy is visible at one instanton without a convention-dependent choice of the cross weight. On \(m=a\), the fixed point of framing weight \(-a\) is killed by the fundamental Euler factor. The remaining fixed point has fundamental weight \(2a\), tangent weights \(x,z,w,x+z-w\), and \(w\to\pm2a\) at \(x=z=0\). At physical \(M=0\), the tangent Euler ratio cancels and the coefficient is \(2a\). For the actual total-Chern numerator it instead has leading term

\[
[q]Z=\frac{4a^2-1}{2a\,xz}+O_{\rm hom}(-1).
\tag{2}
\]

No result for the ordinary adjoint-only theory is being imported into the simultaneous adjoint-plus-fundamental problem.

## Compact extension of the local integrand

Take a smooth projective toric surface \(S\), two line bundles \(L_1,L_2\), an adjoint line bundle \(A\), and a common fundamental line bundle \(D\). On

\[
S^{[n_1]}\times S^{[n_2]}\times S
\]

let \(I_i\) be the universal ideals and let \(p\) denote projection to the product of Hilbert schemes. Introduce framing characters \(e_1=-a,e_2=a\), and define the perfect virtual bundle

\[
\mathcal E_A=
\sum_{i,j=1}^2\left[
R\Gamma(A L_jL_i^{-1})\otimes\mathcal O
-Rp_*R\mathcal Hom(I_iL_i,I_jL_jA)
\right]\otimes\mathbb C_{e_j-e_i}.
\tag{3}
\]

The normalization by the empty-ideal term makes the contribution supported on the finite point schemes. The fundamental bundle is

\[
\mathcal V_D=\bigoplus_{i=1}^2(DL_i)^{[n_i]}\otimes\mathbb C_{e_i}.
\]

Write \(T_i\) for the tangent bundle of the \(i\)-th Hilbert scheme. Define the compact auxiliary integral

\[
\mathcal Z_{S;L_1,L_2,A,D}
=\sum_{n_1,n_2\ge0}q^{n_1+n_2}
\int_{S^{[n_1]}\times S^{[n_2]}}
\frac{e(\mathcal E_A\otimes\mathbb C_M)
e(\mathcal V_D\otimes\mathbb C_m)}
{e(\mathcal E_{\mathcal O}-T_1-T_2)}.
\tag{4}
\]

Euler classes of virtual bundles are interpreted in the localized auxiliary equivariant ring. This is legitimate at generic masses: the denominator in (4) has only the nonzero framing characters \(\pm2a\), while any denominator introduced by the virtual numerator has generic characters among \(M,M\pm2a\). For the diagonal terms, \(\chi(\mathcal O)-R\mathcal Hom_p(I_i,I_i)=T_i\); this is the Hilbert-scheme tangent identity proved in the same source before its universality theorem.

Consequently every coefficient of (4) is regular when the *surface* torus parameters tend to zero. Properness of the product of Hilbert schemes is the relevant input. Neither a compact moduli space of framed instantons nor an unproved local Nekrasov limit is used.

At a toric vertex with tangent weights \((x_\sigma,z_\sigma)\), let the restrictions of \(L_i,A,D\) have additive weights \(l_{i,\sigma},A_\sigma,D_\sigma\). Equivariant localization gives the exact product

\[
\mathcal Z_{S;L_1,L_2,A,D}
=\prod_\sigma Z\left(
x_\sigma,z_\sigma;
a+\frac{l_{2,\sigma}-l_{1,\sigma}}2,
m+D_\sigma+\frac{l_{1,\sigma}+l_{2,\sigma}}2,
M+A_\sigma;q\right).
\tag{5}
\]

Indeed the local restriction of (3) is the ordinary framed tangent character multiplied by the character of \(A\). The rank-one diagonal terms in its denominator cancel the tangent localization denominators exactly as in Göttsche–Kool's `Zcomb`. The normalized difference in (3) has finite support, so there is no additional vacuum factor in (5). This is the same local-support calculation as their toric factorization, now retaining arbitrary adjoint and fundamental line bundles.

## Shifted blowup cocycle

Blow up one toric vertex with tangent weights \((x,z)\). The new weights are \((x,z-x)\) and \((x-z,z)\). The exceptional line bundle can be linearized with weights \(x,z\) at these vertices and zero at every unchanged vertex; reversing the sign of this convention only reverses all shifts below.

The compact products for the surface and its blowup both have regular nonequivariant limits, and have constant term one in \(q\). Their logarithmic difference therefore proves that

\[
\begin{aligned}
&F(x,z-x;a+u x,m+v x,M+w x;q)\\
&\quad+F(x-z,z;a+u z,m+v z,M+w z;q)
-F(x,z;a,m,M;q)
\end{aligned}
\tag{6}
\]

is regular at \(x=z=0\) for every integer triple \((u,v,w)\). The three independent shifts are realized respectively by

* \((L_1,L_2)=(\mathcal O(-C),\mathcal O(C))\);
* \(D=\mathcal O(C)\);
* \(A=\mathcal O(C)\).

This is a statement about compact auxiliary Hilbert-scheme integrals. It does not require the generalized VW blowup theorem being developed elsewhere in this unit.

## Classification of a possible pole

Fix a coefficient \(q^n\), with \(n>0\), and write its homogeneous expansion in \((x,z)\). There are only finitely many negative homogeneous terms. Denote the degree \(-N\) term by \(F_{n,-N}\).

For generic masses, all off-diagonal framing factors and all adjoint numerator denominators have nonzero constant term at \(x=z=0\). The only possible nonzero finite poles of a negative homogeneous term as a rational function of \(\beta=z/x\) are therefore the positive rational slopes of same-color tangent hook weights. Axis exchange makes the term symmetric in \(x,z\).

Set all shifts in (6) to zero. The negative homogeneous part satisfies

\[
F_{n,-N}(x,z-x)+F_{n,-N}(x-z,z)-F_{n,-N}(x,z)=0.
\tag{7}
\]

If its rational function of \(\beta\) had a largest positive finite pole \(p\), substitution at \(\beta=p+1\) would leave a pole only in the first summand: the second argument is negative and the third is beyond the largest pole. Hence all such poles cancel. The function is a Laurent polynomial.

The elementary Laurent-polynomial classification proved in [the exceptional-cycle note](exceptional-cycle.md) now applies. Its full negative-degree list is

\[
\begin{array}{ll}
N=1:&d_n(x^{-1}+z^{-1}),\\
N=2:&c_n/(xz),\\
N\ge3\text{ odd}:&b_{n,N}(x^{-N}+z^{-N}),\\
N\ge4\text{ even}:&0.
\end{array}
\tag{8}
\]

The coefficients here are rational functions of \((a,m,M)\). The odd terms in (8) really satisfy the unshifted cocycle; compact geometry with only pulled-back line bundles would not exclude them.

## Exceptional line bundles remove every higher odd pole

Suppose a fixed coefficient has a nonzero odd term of highest pole degree \(N\ge3\). Subtract (6) with zero shifts from (6) with a unit shift in any one mass \(\mu\in\{a,m,M\}\). Its degree \(1-N\) term is

\[
\partial_\mu b_{n,N}\,
\left[x^{1-N}+z^{1-N}-(z-x)^{1-N}\right].
\tag{9}
\]

This follows by expanding the shifted coefficient to first order. For odd \(N\), the two cross terms combine as

\[
x(z-x)^{-N}+z(x-z)^{-N}=-(z-x)^{1-N}.
\]

No lower pole can contribute at degree \(1-N\), and every higher pole has already been excluded by the choice of \(N\). The bracket in (9) is a nonzero homogeneous rational function of negative degree. Regularity of (6) forces

\[
\partial_a b_{n,N}=\partial_m b_{n,N}
=\partial_M b_{n,N}=0.
\tag{10}
\]

Thus \(b_{n,N}\) is a constant. The local coefficient of \(q^n\) has total weight degree \(n\): the adjoint Euler ratio has degree zero and the fundamental Euler factor has rank \(n\). Products occurring in \([q^n]\log Z\) have the same degree. Therefore \(b_{n,N}\) is homogeneous of degree \(n+N\) in the masses. Since \(n+N>0\), a constant with this homogeneity is zero. This contradiction eliminates the highest odd pole; descending induction removes every \(N\ge3\).

Only the first two negative-degree lines of (8) remain. To obtain actual regularity, rather than merely a bound on total pole degree, one must also control every homogeneous term of nonnegative degree. Here the unshifted cocycle has a polynomial right-hand side, because the compact logarithmic difference is regular. The largest-positive-slope argument still applies: a polynomial defect has no finite poles. Thus each such term is a symmetric Laurent polynomial in \(x,z\).

Let its total degree be \(d\ge0\), and suppose its highest pole order along \(z=0\) is \(k>1\). In \(x^d f(z/x)\), write the leading term of \(f(\beta)\) near zero as \(b\beta^{-k}\). The first transformed summand is regular at \(\beta=0\), while the second minus the original has leading term

\[
b\beta^{-k}\bigl((1-\beta)^{d+k}-1\bigr)
=-(d+k)b\beta^{1-k}+O(\beta^{2-k}).
\]

Terms of lower pole order cannot cancel it, and the polynomial defect has no pole. Since \(d+k>0\), this is impossible. By symmetry the pole order along either axis is at most one. Therefore multiplication by \(xz\) makes every nonnegative homogeneous term polynomial as well. Together with the two allowed negative-degree terms, this proves (1) in the formal local ring, not just along generic rays.

The argument is coefficientwise and uses no analytic exchange of an infinite instanton sum with a limit. It extends by the same construction to any fixed rank and any number of fundamental factors: the mass-degree of the coefficient is then \(nN_f\), and \(nN_f+N>0\) still eliminates the constant odd pole. No corresponding higher-rank closed evaluation is inferred.

## Unconditional four-function reduction

By axis symmetry and (1), there are coefficientwise mass-rational series \(F_0,H,G_1,G_2\) such that

\[
xz\log Z=F_0+(x+z)H+(x+z)^2G_1+xzG_2+O_{\rm hom}(3).
\tag{11}
\]

Applying localization to a compact surface, with the original horizontal color and fundamental line bundles, gives Göttsche–Kool's four-function formula without the previously conditional regularity assumption:

\[
\begin{aligned}
\log\mathsf Z_S(a_1,c_1,s,1,q)
={}&\frac{(c_1-2a_1)^2}{8}F_{0,aa}
+\frac{(c_1-2a_1)c_1}{4}F_{0,am}
+\frac{c_1^2}{8}F_{0,mm}\\
&+\frac{(c_1-2a_1)K_S}{2}H_a
+\frac{c_1K_S}{2}H_m
+K_S^2G_1+c_2(S)G_2.
\end{aligned}
\tag{12}
\]

All functions on the right are evaluated at \((a,m,M)=(s,s,1)\). The source's surface-weight sign convention is used in (12); its derivation from (5) is unchanged except for the corrected physical mass. Universality then extends the equality from toric surfaces to every smooth projective surface, exactly as in the source.

This result does not identify the four functions with periods. In particular it supplies neither the necessary residue evaluation in \(s\) nor a coefficient-growth bound for the full horizontal series.

## A smaller exact response problem on the mass slice

The fundamental factor supplies another reduction that is independent of (1). Put \(\delta=m-a\), retain \(x\), and write \(z=-x+\eta\). For a box \((i,j)\) of the partition in the \(-a\) color, its fundamental weight is

\[
\delta+(i-1)x+(j-1)z
=\delta+(i-j)x+(j-1)\eta.
\]

In particular each diagonal box \((i,i)\) supplies the linear factor \(\delta+(i-1)\eta\). If the partition has Durfee length \(d\), its fixed-point weight is divisible by

\[
\prod_{i=1}^{d}\bigl(\delta+(i-1)\eta\bigr).
\tag{13}
\]

At generic \((x,a,M)\), the remaining tangent denominators are regular in \((\delta,\eta)\) near zero: ordinary self-dual hooks are nonzero, and cross framing weights are generic. Consequently the entire two-jet of the local partition function at \(\delta=\eta=0\) receives contributions only from partitions of Durfee length at most two in that color. The zero-jet has that partition empty. Since \(Z(0)=1\) as a \(q\)-series, the same finite-jet support statement holds after passing to the logarithm by the usual connected subtraction.

This reduces the needed normal mass and shape derivatives to partitions with at most two Frobenius pairs, together with one unrestricted background partition. It is not a cutoff on total size, and it does not turn the unrestricted background into the unmodified NO measure. The fundamental factor leaves a content-dependent deformation of that measure; importing the existing arithmetic-framing NO formulas without this deformation would be incorrect.

The background itself has the following exact expression. Set \(x=h,z=-h\), \(A_0=2a\), and use content \(c=i-j\). The self-color tangent pairs give the NO hook weight, while the cross-color tangent pairs have weights \(\pm(A_0+hc)\). Therefore

\[
\boxed{
Z(h,-h;a,a,M;q)
=\sum_\lambda q^{|\lambda|}
\prod_{H\in H(\lambda)}\left(1-\frac{M^2}{h^2H^2}\right)
\prod_{(i,j)\in\lambda}
\frac{(A_0+h(i-j))^2-M^2}{A_0+h(i-j)}.
}
\tag{14}
\]

For each row, the relative hooks against the empty partition run through the same multiset as the row's contents, in reverse order; this supplies the cross-color claim without assuming the two tangent representations agree term by term. At \(M=0\), (14) reduces to the fundamental-only fixed-point sum, as it should.

Equation (14) also gives an exact free-fermion representation. Write

\[
r(k)=\frac{(A_0-hk)^2-M^2}{A_0-hk},\qquad
\frac{R_j}{R_{j-1}}=r(j).
\]

The content product equals

\[
\prod_{i\ge1}\frac{R_{\lambda_i-i}}{R_{-i}}.
\]

Let \(\mathcal D_r\) be the diagonal fermion operator with this eigenvalue, normalized to one on the vacuum. With the NO vertex \(V_t\) and charge-zero Fock conventions of [the classical-profile note](classical-profile.md), one has the coefficientwise identity

\[
Z(h,-h;a,a,M;q)
=\operatorname{Tr}_{\mathcal F_0}
q^{L_0}V_{M/h}\mathcal D_r.
\tag{15}
\]

Both \(V_{M/h}\) and \(\mathcal D_r\) are products of exponentials of fermion bilinears; the second follows from the displayed product over shifted occupied modes. Thus the new background is still a free-fermion trace, with a diagonal content potential. It is not the oscillator Gaussian state used for the undeformed NO average: the diagonal content potential is nonlinear in Heisenberg modes. Equations (14)–(15) identify the precise new trace whose classical limit and two-jet response are needed, rather than an unspecified change of measure.

## Source scope and next calculation

[Gasparim–Liu, Theorems 5.14 and 5.20](https://arxiv.org/html/0808.0884v2#S5.SS4) treat adjoint-only and fundamental-only local cases separately, and their general compact-to-local discussion does not state an evaluation of the simultaneous matter model used here. [Nekrasov's quiver framework, equations (78), (139), and (147)](https://arxiv.org/html/1512.05388v2#S3.SS6) gives the corresponding box-addition factor, but an adjoint loop with one fundamental flavor has positive beta coefficient in that source's convention. The reflected term has spectral degree \(r+1\), so the fixed-degree polynomial conclusion of the conformal affine case cannot be applied unchanged.

The next concrete problem is therefore the content-deformed one-partition background and its at-most-two-Frobenius-pair response from (13), or an equivalent growing-degree Ward equation. The regularity needed to define its four leading functions is now proved by (1). A closed period formula and the eventual Mochizuki residue remain separate research tasks.
