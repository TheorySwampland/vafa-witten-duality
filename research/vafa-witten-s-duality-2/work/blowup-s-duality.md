# Blowup and the full Fourier transformation

Date: 2026-11-15. Status: exact analytic and lattice deduction, awaiting independent review. Its application to arbitrary surfaces is conditional on the all-flux geometric blowup identity stated below; that identity is a separate categorical task.

## Geometric input

Let $p:Y\to X$ be the blowup of a smooth point, with exceptional class $E$, and retain the hypotheses of the task. Write $z_{X,w}$ for its normalized flux sector, including the algebraic sector $z_{X,c}=rU_{X,c}$. Set

$$
B_k(\tau)=\frac{\Theta_{A_{r-1},k}(\tau)}{\eta(\tau)^r},\qquad k\in\mathbb Z/r.
$$

The required geometric input is the coefficientwise identity

$$
z_{Y,p^*w+kE}=B_kz_{X,w}
\tag{1}
$$

for every flux, including nontrivial Brauer classes and divisible algebraic classes. For algebraic fluxes this says $U_{Y,p^*c+kE}=B_kU_{X,c}$. The [actual wall word](adjacent-wall-word.md) determines this multiplier in the generalized untwisted category once its endpoint and properness hypotheses hold. The twisted identity must be justified in its own category; an untwisted formula alone does not establish (1).

The analytic conclusion below requires no prior convergence of the factors $z_{X,w}$. It first uses formal series identities, then transfers convergence of the two series in the stated proposition.

## Exceptional lattice

There is an orthogonal decomposition

$$
H^2(Y,\mathbb Z)=p^*H^2(X,\mathbb Z)\oplus\mathbb ZE,
\qquad E^2=-1.
$$

The exceptional class is algebraic, so the Brauer obstruction of $p^*w+kE$ equals that of $w$. Thus (1) covers precisely the decomposition of the flux group required by the proposition. If $P_{X,c}$ denotes its PSU series and $\zeta=e^{2\pi i/r}$, the finite Fourier sum gives

$$
P_{Y,p^*c+kE}=C_kP_{X,c},\qquad
C_k=\sum_{\ell\in\mathbb Z/r}\zeta^{-k\ell}B_\ell.
\tag{2}
$$

This follows because $(p^*c+kE)(p^*w+\ell E)=cw-k\ell$; there is no sign convention left to choose in (2).

For an explicit theta convention, let

$$
L=\{(m_1,\ldots,m_r)\in\mathbb Z^r:\sum_i m_i=0\},\qquad
\lambda_k=(\underbrace{1,\ldots,1}_{k},0,\ldots,0)-\frac{k}{r}(1,\ldots,1).
$$

Then $\Theta_{A_{r-1},k}=\sum_{v\in L+\lambda_k}q^{v^2/2}$, $L^*/L\cong\mathbb Z/r$, and $\lambda_k\lambda_\ell\equiv-k\ell/r\pmod{\mathbb Z}$. Poisson summation gives

$$
\Theta_{A_{r-1},k}(-1/\tau)
=\frac{(\tau/i)^{(r-1)/2}}{\sqrt r}
\sum_{\ell\in\mathbb Z/r}\zeta^{k\ell}\Theta_{A_{r-1},\ell}(\tau).
$$

The involution $v\mapsto-v$ gives $B_\ell=B_{-\ell}$. Therefore the plus Fourier exponent here equals the minus exponent in (2) after reindexing. Combining with the eta transformation yields

$$
\boxed{B_k(-1/\tau)=(r\tau/i)^{-1/2}C_k(\tau).}
\tag{3}
$$

All powers use the logarithm on the right half-plane, exactly as in the task. Since $r$ is positive, separating the factor $r^{-1/2}$ introduces no phase. The argument works at rank two as well as odd rank.

## Preservation and converse

Assume (1). Fix an algebraic $c$ and any exceptional residue $k$. Then all three clauses of the corrected proposition for $(X,c)$ hold if and only if they hold for $(Y,p^*c+kE)$, with the already established polarization and representative invariance understood.

First, theta series and $\eta^{-r}$ converge absolutely on the upper half-plane; eta has no zero there. Each $B_k$ is holomorphic and not identically zero. Equation (3) shows the same for $C_k$. Their cusp expansions have a nonzero leading monomial, so after removing that monomial their reciprocals converge in some punctured cusp neighborhood. Consequently (1) and (2) transfer absolute cusp convergence in both directions. This is a statement about the SU and PSU functions themselves, not an assertion that convergence of their sum controls every separate flux sector.

Second, multiplication or division by a nonzero holomorphic function preserves meromorphic continuation. Hence both functions in the task continue meromorphically on $X$ precisely when the corresponding functions on $Y$ do. Zeros of $B_k$ or $C_k$ cause at most permitted meromorphic poles in the reverse direction.

Finally, $\chi(\mathcal O_Y)=\chi(\mathcal O_X)$ and $e(Y)=e(X)+1$. Put $\sigma=(-1)^{(r-1)\chi(\mathcal O_X)}$. The difference between the two sides of the upstairs S-law is

$$
\begin{aligned}
&U_{Y,p^*c+kE}(-1/\tau)
-\sigma(r\tau/i)^{-(e(X)+1)/2}P_{Y,p^*c+kE}(\tau)\\
&\quad=B_k(-1/\tau)\left[
U_{X,c}(-1/\tau)
-\sigma(r\tau/i)^{-e(X)/2}P_{X,c}(\tau)
\right],
\end{aligned}
\tag{4}
$$

by (2) and (3). A meromorphic function multiplied by a nonzero holomorphic function vanishes identically exactly when the original function does. This proves the claimed equivalence, including the precise weight and sign.

## Twisted fixed-locus identification

For prime $r$ and a nonzero order-$r$ Brauer class, the task's twisted rank-$r$ sheaf invariant agrees with the signed localization of the corresponding trace-free twisted Higgs theory. This does not require every Higgs field to vanish.

Every positive-rank twisted sheaf has rank divisible by $r$, so a twisted rank-$r$ torsion-free Higgs pair has no nonzero proper saturated invariant subobject of smaller rank. It is stable. A fixed point of the Higgs-scaling action has, after the usual finite cover of that torus, a grading of its sheaf for which the Higgs field increases weight by one. All nonzero graded summands are torsion-free twisted sheaves of positive rank. Divisibility of their ranks permits only one summand. Thus the fixed Higgs field is zero, and the entire fixed locus is the projective sheaf moduli $M$ in the task.

On this locus the Higgs deformation complex has fixed tangent class $T_M^{\mathrm{vir}}$ and moving class $-(T_M^{\mathrm{vir}})^\vee\otimes t$, by equivariant Serre duality with the determinant and trace removed. Therefore, with $d=\operatorname{vd}(M)$,

$$
\operatorname{VW}_{\mathrm{tw}}(M)
=\int_{[M]^{\mathrm{vir}}}e_t((T_M^{\mathrm{vir}})^\vee)
=(-1)^d\int_{[M]^{\mathrm{vir}}}c_d(T_M^{\mathrm{vir}})
=(-1)^d e^{\mathrm{vir}}(M).
\tag{5}
$$

Only the codimension-$d$ term survives the integration. The fixed complex need not be a vector bundle, and $M$ need not be smooth. Consequently the signed normalized twisted Higgs series is exactly the nonalgebraic flux series in the proposition. A categorical twisted blowup identity in that theory would therefore give (1) for the stated invariant, without an additional Higgs-vanishing assumption.

## Application boundary

The deduction iterates through arbitrary point blowups, including infinitely near centers, wherever (1) has been established. In particular, an all-flux generalized blowup theorem would extend the all-prime K3 result and the [rank-two elliptic result](elliptic-rank-two.md) to all their iterated blowups. It would also reduce the remaining universal task to minimal surfaces. These geometric extensions are not inferred from the theta calculation alone.

The possible twisted extension is concrete: use the pulled-back Azumaya algebra in the same finite-algebra and perverse construction, and trivialize it near the exceptional fiber. The local exceptional Euler pairing should remain $r$, while prime nonzero Brauer index excludes positive factors of smaller rank. Actual descent and the reduced obstruction theory still have to be supplied. Equation (5) identifies the resulting normalized invariant with the task's twisted virtual Euler series once that categorical construction is established.
