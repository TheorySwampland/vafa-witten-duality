# Internal quartic variation kernel

Date: 2026-11-15. Status: exact profile formula for a fixed quartic family, awaiting independent review. Its normalized large-mass Laurent coefficient has not been evaluated.

## Result

Fix positive integers \(h,n\) in the [Jack-connection kernel](jack-connection.md), while summing over every translation of the four Maya positions. The internal entrywise commutator

\[
B_j^{\Omega,(h,n)}(\mu,\lambda;u)
=\frac{(V_j\Omega_{h,n}-\Omega_{h,n}V_j)_{\mu\lambda}}
{(V_j)_{\mu\lambda}}
\]

has an exact formula involving two rational profile ratios and a double-pole selector. It includes every background partition and every legal translation, and can be contracted with the full external ribbon sum.

The selector has an ordinary contour realization, but its periodic factor prevents a direct use of the existing Laurent expansion at large mass. No convergence theorem for this quartic constituent or the full \(R_3\) follows merely from the formula.

## Fixed family

With the notation of the connection note, put

\[
\Omega_{h,n}=\omega_{h,n}\sum_{b\in\mathbb Z}
(X_{b,h,n}^{\dagger}-X_{b,h,n}),
\qquad
\omega_{h,n}=\frac{h}{2n(n+h)},
\]

\[
X_{b,h,n}=
\psi_{b+h+n}\psi_{b-n}\psi_b^*\psi_{b+h}^*.
\]

The outward move replaces occupied \((b+h,b)\) by \((b+h+n,b-n)\). Its inverse is the inward move. Pauli exclusion removes a term unless both targets are empty. Both moves preserve partition size.

Write \(D=h+n\). An outward move is equivalently an upward ribbon move \(p\to p+n\) and a downward ribbon move \(q+n\to q\), with

\[
p-q=D.
\]

The inward case has \(p-q=-D\). Since \(D>n\), the four endpoints are distinct. The product of the two ribbon signs equals the sign of the corresponding quartic matrix element, with the fermion order displayed above.

## Double-pole formula

Let \(P_{n,\lambda}(z)=\prod_{k=0}^{n-1}Y_\lambda(z-k)\), and define

\[
F_L(z)=\frac{P_{n,\lambda}(z+ju)}{P_{n,\mu}(z)},
\qquad
F_R(z)=\frac{P_{n,\mu}(z-ju)}{P_{n,\lambda}(z)}.
\tag{1}
\]

For a rational function \(F\) of this form, define

\[
\mathfrak D_D(F)=
\sum_{k\in\mathbb Z}
[(z-k)^{-2}]\,\frac{F(z)}{F(z+D)}.
\tag{2}
\]

The sum concerns the unshifted integer poles only; the mass-shifted poles are excluded. At generic \(u\), all unshifted poles have order at most two, and the sum is finite.

Then

\[
\boxed{
\begin{aligned}
B_j^{\Omega,(h,n)}(\mu,\lambda;u)
={}&\frac{\omega_{h,n}}{n^2}
\left(1-\frac{n^2}{D^2}\right)\\
&\times\left[
\mathfrak D_D(F_R)+\mathfrak D_D(F_L)
-\mathfrak D_{-D}(F_R)-\mathfrak D_{-D}(F_L)
\right].
\end{aligned}
}
\tag{3}
\]

This is an entrywise identity. It does not treat an Ext quotient as a composition with an inverse vertex.

## Residue derivation

Consider a base partition \(\alpha\), and make the upward move \(p\to p+n\), producing \(\rho\). Next remove the ribbon \(q\to q+n\), producing \(\nu\). Let \(\sigma\) be the product of their ribbon signs. The hook-ratio residue identities give

\[
\operatorname{Res}_{z_1=-p}\frac1{P_{n,\alpha}(z_1)}
=(-1)^{n+h_1+1}n\frac{H_\alpha}{H_\rho},
\]

\[
\operatorname{Res}_{z_2=-q}P_{n,\rho}(z_2)
=(-1)^{n+h_2}n\frac{H_\rho}{H_\nu}.
\]

Thus their product is \(-n^2\sigma H_\alpha/H_\nu\). The profile update from the upward move is

\[
\frac{P_{n,\rho}(z_2)}{P_{n,\alpha}(z_2)}
=\frac{(z_2-z_1)^2-n^2}{(z_2-z_1)^2}
\]

after the first residue. At fixed separation \(z_2-z_1=\pm D\), this gives \(1-n^2/D^2\).

For the left product \(\Omega V_j\), take \(\alpha=\mu\). Changing only the first Ext argument gives

\[
\frac{(V_j)_{\nu\lambda}}{(V_j)_{\mu\lambda}}
=\frac{H_\mu}{H_\nu}
\frac{P_{n,\lambda}(ju-p)}{P_{n,\lambda}(ju-q)}.
\]

The size sign cancels because \(|\nu|=|\mu|\). Its two residues are therefore those of \(F_L(z_1)/F_L(z_2)\). The skew-adjoint connection gives a minus sign for the outward left-product contribution and a plus sign for the inward contribution after the hook conversion.

For the right product \(V_j\Omega\), take \(\alpha=\lambda\). The symmetry \(N_{\alpha\beta}(t)=(-1)^{|\alpha|+|\beta|}N_{\beta\alpha}(-t)\) changes the second-argument ratio to

\[
\frac{(V_j)_{\mu\nu}}{(V_j)_{\mu\lambda}}
=\frac{H_\lambda}{H_\nu}
\frac{P_{n,\mu}(-ju-p)}{P_{n,\mu}(-ju-q)}.
\]

This supplies \(F_R\), with the opposite left/right signs. Subtracting the two products gives (3).

Finally, at a legal pair with \(z_1=k\), \(z_2=k+D\), the product of the simple residues of \(F(z_1)\) and \(1/F(z_2)\) is exactly the coefficient of \((z-k)^{-2}\) in \(F(z)/F(z+D)\). If only one of the two moves is legal, there is at most a simple pole and (2) discards it. This explains why a double-pole selector, rather than an unrestricted ordinary residue, is required.

## Ordinary contour realization

Let

\[
E(z)=\frac{e^{2\pi iz}-1}{2\pi i}.
\]

For every integer \(k\), \(E(k)=0\) and \(E'(k)=1\). Therefore

\[
\boxed{
\mathfrak D_D(F)=\frac1{2\pi i}\oint_{\mathcal C}
E(z)\frac{F(z)}{F(z+D)}\,dz,
}
\tag{4}
\]

where \(\mathcal C\) encloses all unshifted integer poles and excludes the mass-shifted poles. The zeros of \(E\) remove every simple-pole contribution; its derivative retains precisely the double-pole coefficient. A finite union of small circles or a sufficiently thin rectangle around the relevant real integers gives a valid coefficientwise contour.

This prescription includes every legal translation of the fixed quartic family and excludes partial moves automatically. It is initially taken at generic nonreal \(u\), then extended as the rational identity (3).

## External-ribbon dressing

When \(\lambda\to\mu\) is the external ribbon \(p_0\to p_0+L\), put \(z_0=-p_0\). After taking that external endpoint residue, the update to the common background is

\[
F_L(z)=
\frac{P_{n,\lambda}(z+ju)}{P_{n,\lambda}(z)}
\Gamma_{L,n}(0;z-z_0),
\]

\[
F_R(z)=
\frac{P_{n,\lambda}(z-ju)}{P_{n,\lambda}(z)}
\Gamma_{L,n}(-ju;z-z_0)^{-1}.
\tag{5}
\]

Insert these functions into (3)–(4), multiply by the exact outer kernel \(c_L^{a,b}g_{L,\lambda}^{a,b}(z_0;u)\), and sum with degree \(q^{3|\lambda|+bL}\). This is an explicit common-background contour representation for the fixed \((h,n)\) internal commutator contracted with every external ribbon length.

The external endpoint residue is taken first. That order ensures that profile factors in (5) correctly create or remove quartic moves involving the new external particle or hole. No contact is assigned a value before the rational profile factors are combined. The factor \(H_0C=-D_\lambda(3u)K_{ab}\) supplies the same overall sign in the physical trace as in the linear-current calculation.

## First quartic family

For \(h=n=1\), \(D=2\), and the coefficient multiplying the four selectors in (3) is \(3/16\). Thus the smallest family already has a concrete all-background formula with no unevaluated sum over translated fermion matrix elements.

As a normalization example take \(\mu=\lambda=(1,1)\) and \(t=ju\). Its only nonzero transition in this family is to \((2)\). Formula (3) gives

\[
B_j^{\Omega,(1,1)}((1,1),(1,1);u)
=-\frac{t^2(t^2-3)}{2(t^2-1)(t^2-4)}.
\]

The same result follows directly from \(\Omega_{(2),(1,1)}=-1/4\), the two Ext entries, and their common diagonal weight. This exact symbolic check fixes the signs and normalization of the new kernel; it does not revisit the earlier anisotropic moving-pole calculations.

## Remaining limit

At each instanton degree only finitely many \((h,n)\) and translations are possible, so summing (3) gives a formal expression for the full internal connection. The coefficient \(\omega_{h,n}/n^2\) is bounded by \(1/(2n^3)\), but that fact alone does not control the profile ratios or the unrestricted gap sum.

More importantly, the periodic selector in (4) becomes \(e^{2\pi iu\zeta}\) after a scaled endpoint substitution. It is not a Laurent series at \(u=\infty\). Hence the existing classical-profile Wick formulas cannot be applied to (4) by merely scaling its contour and expanding. A tagged point-splitting identity, an exact fermionic correlation formula implementing the selector, or a separate uniform estimate is still required.

This note supplies an actual fixed-family quartic profile contour, with correct legal-move selection and external contacts. It proves neither its large-mass finite-part convergence nor completion of the full quartic response.
