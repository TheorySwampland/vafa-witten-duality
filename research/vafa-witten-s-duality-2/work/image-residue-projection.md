# Inner-image residue projection

Date: 2026-11-15. Status: exact residue projection for the folded auxiliary occupation sum, awaiting independent review. It does not identify that sum with the complete rank-three shape response.

## Projection

Let \(z(\kappa)=z_*(\kappa)\) be the intrinsic inverse branch from [the profile Ward equation](profile-ward-equation.md), and define

\[
X_n(\kappa)=q^n\frac{z(\kappa+n)}{z(\kappa)},\qquad
F_n(\kappa)=\frac{X_n(\kappa)}{1-X_n(\kappa)}.
\]

Fix a sufficiently small endpoint radius \(\rho<1/3\), then take \(|q|\) sufficiently small. The folded auxiliary occupation sum supplied by the three-residue Ward calculation has the literal constant term

\[
\mathcal H(x)
=\sum_{\substack{n>0\\3\nmid n}}
\frac1{n^2}\sum_{p=-n}^{-1}F_n(x+p+1).
\tag{1}
\]

For this observable the residue projection is

\[
\boxed{
\operatorname{Res}_{x=0}\mathcal H(x)
=
\operatorname{Res}_{\kappa=0}
\left[
\frac{X_1(\kappa)}{1-X_1(\kappa)}
+\frac14\frac{X_2(\kappa)}{1-X_2(\kappa)}
\right].
}
\tag{2}
\]

Every inner-image index \(n=3k+b>3\) cancels under this projection. The two surviving activities are exactly the physical ratios for \(b=1,2\).

## Proof

The inverse profile has its two central branch clusters at \(\kappa=0,3\). On the fixed circles around all other integer spectral arguments, it is holomorphic and bounded away from zero uniformly for \(|q|\) small. This follows from
\(z(\kappa)=\mathcal Y_-(\kappa)/\mathcal Y_-(\kappa-3)\), the convergent small-symbol expansion of \(\mathcal Y_-\), and the uniform large-\(\kappa\) limit \(z(\kappa)\to1\).

Consequently \(X_n\) can have a nonanalytic cluster only at

\[
-n,\qquad 3-n,\qquad 0,\qquad 3.
\]

On the remaining integer-centered disks, \(|X_n|<1\) uniformly after decreasing \(|q|\). In particular \(1-X_n\) has no additional zero there. This holds uniformly for \(n\ge4\): away from the displayed clusters the profile ratios stay bounded, while \(q^n\) decays geometrically.

The \(p\)-sum in (1) shifts the \(x\)-circle to the \(\kappa\)-circles centered at

\[
-n+1,-n+2,\ldots,0.
\]

For \(n>3\), exactly two of these can contribute: the circles centered at \(0\) and \(a_n=3-n\). The inverse-coordinate reflection gives

\[
z(3-\kappa)=z(\kappa)^{-1},
\]

and therefore

\[
X_n(a_n-\kappa)
=q^n\frac{z(3-\kappa)}{z(3-n-\kappa)}
=q^n\frac{z(\kappa+n)}{z(\kappa)}
=X_n(\kappa).
\tag{3}
\]

The substitution \(\kappa=a_n-t\) transforms the circle about \(a_n\) to the circle about zero and contributes the minus sign from its differential. Its residue is therefore the negative of the zero-centered residue. This proves cancellation for every \(n>3\).

For \(n=1,2\), the circle about \(a_n=3-n\) lies outside the shifted range, so only the zero-centered circle remains. Their factors \(1/n^2\) give (2). Normal convergence of the \(q^n/n^2\) tail permits the sum and contour integral to be interchanged; the same argument is also valid coefficientwise.

No pole or branch cluster is evaluated in isolation inside its disk. The contour identity uses the entire cluster and the prescribed continued inverse-profile branch.

## Weighted form and boundary

If \(\varphi(x)\) is holomorphic on the endpoint disk and is independent of \(p\), the same two contributing circles give, for \(n>3\),

\[
\boxed{
\sum_{p=-n}^{-1}\operatorname{Res}_{x=0}
\varphi(x)F_n(x+p+1)
=
\operatorname{Res}_{\kappa=0}
\bigl(\varphi(\kappa)-\varphi(-\kappa)\bigr)F_n(\kappa).
}
\tag{4}
\]

In particular every holomorphic even weight preserves the cancellation. A weight with its own central branch or pole is outside this argument: it can produce residues even when \(F_n(x+p+1)\) itself is regular. Such a weight must remain inside the literal folded Ward expression.

Formula (2) is an observable projection, rather than an assumed identification of the folded occupation trace with the refined shape response. To use it for the missing common period in [the marked-cycle calculation](marked-cycle-response.md), the remaining terms of that Ward equation must be projected with the same contour and shown to equal the actual physical insertion.
