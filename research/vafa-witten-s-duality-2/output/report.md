# Progress on the corrected Vafa–Witten proposition

Research date: 2026-11-15. **Status: unresolved; exploration remains active. All new deductions await independent review.**

The research proceeds under the corrected normalization in [the authoritative input](../input/23-vafa-witten-s-duality.md). The previous quartic-K3 counterexample is inapplicable. On the specified elliptic surfaces, every flux of nonzero fiber degree is evaluated at every prime rank. On rank-two $E(3)$, a new exact determinant comparison identifies $Z_0=I_F$ and proves $I_0=I_F$ at every odd charge. Combining that geometric identity with the modular-group relations shows that the full target on a very general $E(3)$ is equivalent to vanishing of four residual series. This vanishing and the general proposition remain unresolved.

## All-prime elliptic projection

Let $X=E(n)$, $n\ge3$, have section $B$, fiber $F$, and only irreducible nodal singular fibers. Choose $H=rB+\beta F$ with $\beta>rn$ and $\gcd(\beta,r)=1$. With $\zeta=e^{2\pi i/r}$, define

$$
\mathcal U_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}\mathsf{VW}^{SU(r)}_{X,B+\ell F},
\qquad
\mathcal P_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}\mathsf{VW}^{PSU(r)}_{X,B+\ell F}.
$$

For every $m=1,\ldots,r-1$, the [all-coprime derivation](../work/elliptic-coprime-degree.md) evaluates both projections as eta functions, proves absolute convergence and holomorphic continuation, and gives

$$
\mathcal U_m(-1/\tau)=(-1)^{(r-1)n}
\left(\frac{r\tau}{i}\right)^{-6n}\mathcal P_m(\tau).
$$

Yoshioka's complete Hodge-polynomial comparison and generic-fiber stability identify the virtual Euler counts with Hilbert-scheme Euler numbers at every coprime fiber degree. The supplied PGL–SL theorem transfers this evaluation to nonalgebraic fluxes. Character projection selects a nonzero degree, and a lattice Gauss sum evaluates its aggregate. This extends the [earlier degree-one proof](../work/elliptic-projection.md). Finite Fourier inversion establishes the same analytic S-relation for every difference between electric sectors $B+\ell F$. Their common average is still missing; convergence of a difference does not imply convergence of its individual terms.

## Geometric progress

The [stability derivation](../work/stability.md) combines the additional Kuhn–Liu–Thimm wall-crossing theorem with Jiang–Kool's formulas to obtain the full corrected proposition on projective K3 surfaces for every polarization and every prime rank. Equality with the known formulas holds coefficientwise, including wall and strictly semistable charges. Their finite discriminant-function expressions establish convergence, continuation and the S-transformation.

The same note derives algebraic representative invariance from fixed-polarization slope/Gieseker comparison. Tensoring by a line bundle of class $\gamma$ shifts

$$
(c,n)\longmapsto
\left(c+r\gamma,\ n+(r-1)c\gamma+\frac{r(r-1)}2\gamma^2\right),
$$

and preserves the virtual dimension, its parity, and every normalization factor. This removes representative choice as a separate obstruction, subject to the quoted semistable wall-crossing construction.

A concrete auxiliary issue in that source prompted the [sharp Higgs bound](../work/higgs-bound.md). For a rank-$r$ slope-semistable canonical-valued Higgs pair,

$$
\frac{c_2(E)}r-\frac{r-1}{2r^2}c_1(E)^2
\geq-\frac{r^2-1}{24}\frac{(K_X\cdot H)^2}{H^2}.
$$

The proof uses the slope gaps of the underlying sheaf's HN filtration. The nilpotent chain $\bigoplus_{j=0}^{r-1}K_X^{\otimes j}$ attains equality when $K_X$ is ample and $H=K_X$. Thus nonnegative discriminant is not a valid general bound for these pairs. The replacement proves finite polar support and finiteness of an enlarged numerical wall set. This is a local repair of the identified argument, not a refutation or a complete review of the wall-crossing theorem.

## Explicit family beyond K3

The [elliptic-surface derivation](../work/explicit-formula.md) evaluates the complete SU function at every prime rank on elliptic surfaces $E(n)$ with section $B$, fiber $F$, and determinants $B+\ell F$, using Kuhn's fiber-degeneration theorem. The note states the surface and polarization hypotheses precisely. It gives finite eta-function expressions, hence absolute convergence and holomorphic continuation for those SU functions.

It also evaluates the vertical contribution for every determinant on $E(n)$, including generalized zero-flux classes. For $n>2$, write $rU_c=I_c+V_c$. If $c\equiv kF\pmod r$, the result is

$$
V_c(\tau)=\frac{(-1)^{(r-1)n}}{r^3}
\left(r\mathbf1_{k=0}-1\right)\eta(r\tau)^{-12n};
$$

otherwise $V_c=0$. All unknown higher-rank vertical universal functions disappear because the relevant basic classes have zero pairwise intersection. The proved vertical blowup identity extends this evaluation to blowups of these surfaces.

The [odd-fiber twisted evaluation](../work/elliptic-twisted.md) now proves the entire rank-two $E(3)$ odd-fiber aggregate $-i2^{16}\eta((\tau+1)/2)^{-36}$. Separately, the [nearby-section translation argument](../work/elliptic-monodromy.md) proves $z_{w+F}=z_w$ for nonalgebraic fluxes of fiber degree zero at every prime rank on these $E(n)$. Their full contribution cancels whenever the electric fiber degree is nonzero. This argument uses finite-coefficient deformation comparison, an actual fiberwise translation, and the quoted polarization theorem; it does not assume arbitrary lattice isometries preserve counts.

On a very general $E(3)$ with $\operatorname{NS}(X)=\langle B,F\rangle$, the complete electric-$B$ identity therefore reduces to the single generalized horizontal equality $I_0=I_F$. Indeed the geometric PSU series is

$$
\mathsf{VW}^{PSU(2)}_{X,B}
=-\frac14\eta(2\tau)^{-36}
-i2^{16}\eta((\tau+1)/2)^{-36}+I_0-I_F.
$$

The [horizontal note](../work/elliptic-horizontal.md) proves vanishing for $I_F$ coefficients with $c_2<6$ and for $I_0$ at odd $c_2<6$ and $c_2=0$. The [point-collision calculation](../work/horizontal-collision.md) proves $[q^{-1}]I_0=0$, the strictly semistable $c_2=2$ coefficient. The new [determinant comparison](../work/twisted-boundary.md) proves equality of $I_0$ and $I_F$ at every odd second Chern class, without evaluating the universal functions. Their difference is therefore supported only at even charges. Its first remaining coefficient is $c_2=4$, at exponent $q^1$.

The charge-two proof uses the explicit point-Quot scheme, Siebert's formula for the full Fulton class, and an exact ordered-flag cycle identity. The terms reduce to a projective-bundle integral over the canonical elliptic fiber. Homogeneity and invariance under tensoring the source bundle force that integral to vanish. This avoids the previously proposed global splitting of obstruction theories and extends the result to all the stated sectioned $E(3)$ surfaces with irreducible fibers, without a Picard-rank-two restriction. The [incidence derivation](../work/collision-incidence.md) gives the same cycle calculation on a smooth support-diagonal resolution.

The [horizontal-average reduction](../work/horizontal-average.md) generalizes this condition. On a very general $E(n)$ at prime rank, rationality and the prime cyclotomic polynomial give

$$
\sum_{b=0}^{r-1}\zeta^b I_{bF}=0
\quad\Longleftrightarrow\quad
I_0=I_F=\cdots=I_{(r-1)F}.
$$

Together with the evaluated sectors and translation cancellation, this equality is equivalent to all individual electric identities of nonzero fiber degree on this surface. The common horizontal value need not be evaluated, because it cancels in those PSU sums. Zero-fiber-degree electric identities are still outside this reduction.

The [surface-class comparison](../work/horizontal-comparison.md) identifies the normalized horizontal coefficient as $e^{\mathrm{vir}}(P_\nu^0)/\chi_\nu$. Its expansion contains Joyce's homogeneous surface-class Euler pairing plus explicit higher-relative-Chern terms. Their general semistable vanishing is not proved; the charge-two result computes their total contribution in that example without assuming termwise vanishing.

The new [charge-four classification](../work/horizontal-charge-four.md) gives exactly three double-dual types: the trivial bundle with a length-four point defect, a charge-two Serre bundle with a length-two defect, and a slope-stable charge-four bundle. It provides proper Quot/GIT models and an explicit affine-line extension stratum with attachment to the punctual type. The entire [slope-stable bundle locus](../work/charge-four-bundle.md) is smooth of dimension seven and has ordinary Euler characteristic zero, including doubled and nodal supporting fibers. The full proper pair space has components of different dimensions. Its horizontal virtual Euler number still requires their scheme-theoretic attachment and Fulton class; the open Euler calculation cannot be substituted for that operation.

At every rank $r>1$ on $E(n)$, $n\ge2$, the [minimal-charge theorem](../work/minimal-charge.md) proves that no semistable trivial-determinant sheaf has $0<c_2<r$, and that all sheaves at $c_2=r$ are evaluation kernels of length-$r$ point sheaves. The [family continuation](../work/horizontal-fulton-route.md) upgrades this to a functorial point-Quot presentation of the horizontal pair scheme, including nonreduced bases, and gives its precise obstruction correction. On $E(3)$ only three Fulton components occur at every rank. At rank three the standard component vanishes, leaving two localized tautological integrals on single-fiber support. These are a new finite higher-rank target, not a completed vanishing calculation.

## Zero-fiber electric sector

The [twisted-sector reduction](../work/fiber-zero-twisted.md) uses actual marked-section monodromy and explicit smooth Weierstrass comparison surfaces. On rank-two $E(3)$, all nonalgebraic zero-fiber sectors are one of two geometric series $Z_0,Z_1$. The new [boundary comparison](../work/twisted-boundary.md) proves $Z_0=I_F$ at every coefficient. Its key step is to twist an algebraic representative of the nontrivial shell and a fiber-line representative so that their squares, canonical pairings and all Mochizuki numerical inputs agree, while the required positivity holds. The twist is chosen separately for each coefficient. A second comparison gives the all-odd-charge $I_0=I_F$ result above.

An independent exact toric localization calculation evaluates the virtual-dimension-nine odd-shell coefficient as $42174-42174=0$. The resulting support bounds are $Z_0=I_F=O(q^3)$ and $Z_1=O(q^{5/2})$. These are formal bounds; the remaining series have not been proved convergent.

For a very general surface, put $J=I_0+I_F$, $M_0=2^{32}+2^{16}-2$, and $M_1=2^{32}-2^{16}$. Once $I_0=I_F$, the remaining zero-electric transformation is the single coupled relation

$$
J(-1/\tau)=2^{-16}\tau^{-18}
\bigl(J+M_0Z_0+M_1Z_1\bigr)(\tau).
$$

The [scalar modular reformulation](../work/elliptic-modular-remainder.md) expresses this as weight-$-18$ modularity for $\Gamma_0(2)$ together with two translation projections. The new geometric identity makes $J=2Z_0$ under the target. Writing $G=J|_{-18}S$, the even projection gives $G+G|T=(2^{16}+1)J$. Therefore the full-level trace $J+J|S+J|ST$ equals $(2^{16}+2)J$. The trace is invariant under the full modular group, so $J$ is too; substituting back forces $J=0$ and then $Z_1=0$.

Consequently the complete target on this very general $E(3)$ is equivalent to

$$
I_0=I_F=Z_0=Z_1=0.
$$

This deduction allows meromorphic poles and does not assume negative-weight holomorphy. The earlier nonzero meromorphic test functions violate $Z_0=I_F$ and are excluded by the new geometry. The equivalence does not prove geometric vanishing: it identifies the exact remaining requirement, and any nonzero coefficient would disprove this special case.

## Analytic progress

The [new analytic estimate](../work/convergence.md) improves the earlier failure of a fixed-contour limit argument. Shrinking the contour with the coefficient number gives

$$
|f_n(0)|\leq C^n n!
$$

for fixed compact toric products used to extract vertical universal functions. Thus their Borel transforms have positive radius of convergence. The original series need not converge from this estimate alone.

The [exact moving-pole calculation](../work/column-residue.md) gives, for the rank-two auxiliary $\mathbb P^2$ product,

$$
\left|\operatorname{Res}_{s=-1/(n+i)}\frac{f_n(s)}s\right|
\sim\frac{\sqrt{\cosh\pi}}\pi\,16^n.
$$

This rules out a subexponential estimate for the sum of absolute residue magnitudes. It remains compatible with the exponential estimate sufficient for some positive cusp-convergence radius. A separate family of square-partition summands grows faster than exponentially on shrinking contours, so a successful argument must use cancellation or a different representation.

The [new rank-two cancellation formula](../work/rank-two-cancellation.md) proves that the signed sum over all poles is nevertheless subexponential in this solved model. Writing $P(q)=\prod_{m\ge1}(1-q^m)$, the compact specialized series is $P(q)^{36}P(q^4)^{18}/P(q^2)^{57}$, and the other poles cancel the $16^n$ column residue up to subexponential error.

The [all-rank recursion](../work/residue-recursion.md) isolates the remaining analytic issue: collision groups and lower-degree coefficients at shifted Coulomb data. It bounds pole order independently of degree and the number of possible poles by $O(n\log n)$ for fixed rank and chart set. Exact rank-three computations show that a double pole survives even in [the local blowup ratio](../work/blowup-collision.md); the individual quotient does not eliminate this obstruction.

The [finite-product estimate](../work/grouped-residue-bound.md) now bounds the elementary rectangle residue factors and fixed-order regularized derivatives exponentially in rectangle area. Their shifted centers lie in [finite permutation orbits](../work/weyl-residue-orbit.md), with bounded active-chain length. Uniform estimates on the remaining regular coefficient jets or on the complete shifted chart product are still missing. A [rational countermodel](../work/interpolation-bound.md) proves that pole geometry and generic convergence alone cannot supply the required specialization bound; it is not a counterexample involving geometric invariants.

A different route now isolates the missing universal datum explicitly. The [toric finite-part derivation](../work/toric-free-energy.md) evaluates the self-dual local series and proves

$$
R_r(q)=-\frac12\operatorname{CT}_{s=0}
\left.\partial_b^2\log Z_r(q;s,bs;1)\right|_{b=-1},
\qquad
\log\overline B_r=R_r+\log\prod_{k\ge1}(1-q^{rk}).
$$

The [self-dual defect calculation](../work/self-dual-defect.md) restricts that derivative to nested partition chains with at most two Maya particle-hole transfers. The uninserted partition sum is known exactly. Evaluating or bounding the remaining connected inserted sum is the most concrete new analytic target; it has not yet been done.

The [ribbon trace](../work/ribbon-trace.md) gives exact all-size insertion kernels, and the [ribbon moment identity](../work/ribbon-bound.md) cancels their high polynomial growth. The new [classical-profile calculation](../work/classical-profile.md) evaluates the full bulk one-point trace by theta functions, derives a classical profile factorization, and computes its first connected correction. It then sums the complete one-transfer first response over every background partition and every ribbon length. Both needed Laurent coefficients, $u$ and $u^{-1}$, are explicit contour expressions involving logarithms and a dilogarithm, with positive cusp-convergence radius.

This includes the proper rational contribution previously missing from the bare-sector argument. The [profile Ward calculation](../work/profile-ward.md) also establishes fixed-mass convergence and pole cancellation. A further [two-edge calculation](../work/two-edge-response.md) evaluates the complete connected rank-three sector with one ribbon on each distinct color edge as a convergent double contour. The connected subtraction cancels all single-profile corrections, leaving the thermal cross-covariance and an explicit endpoint interaction. Both ribbon-length sums and all contact moves are included. Equal-partition and same-edge second-response sectors remain; no convergence claim is made for the full $R_3$.

## Modular reduction

The [modular constraint note](../work/modular-constraint.md) combines the exact T phases already fixed by the exponent lattice with the restricted algebraic-electric Fourier transform. It refines the older coset aggregates into sums over joint intersection and quadratic-phase shells. This makes the required twisted comparison more precise without assuming an individual-sector S-transformation absent from the stated proposition.

## Remaining target

The full proposition still requires each individual electric sector on every specified surface and prime rank, actual cusp convergence, global meromorphic continuation, and its exact S-identity. On rank-two $E(3)$ the next horizontal coefficient is $c_2=4$; all odd-charge comparisons are complete, but the required all-series vanishing remains. The parallel analytic target is the remaining second-response sectors of $R_3$, with the grouped-residue approach retained as another route. No general resolution or counterexample is claimed.

The [research-state record](../work/README.md) lists the durable derivations and continuation targets. The unit remains active, with no claimed general resolution.
