# Progress on the corrected Vafa–Witten proposition

Research date: 2026-11-15. **Status: unresolved; exploration remains active. All new deductions await independent review.**

The research proceeds under the corrected normalization in [the authoritative input](../input/23-vafa-witten-s-duality.md). The previous quartic-K3 counterexample is inapplicable. The strongest new result is an exact analytic S-transformation for an electric projection on elliptic surfaces at every prime rank. The general proposition, which concerns each individual electric class on every allowed surface, remains unresolved.

## All-prime elliptic projection

Let $X=E(n)$, $n\ge3$, have section $B$, fiber $F$, and only irreducible nodal singular fibers. Choose $H=rB+\beta F$ with $\beta>rn$ and $\gcd(\beta,r)=1$. With $\zeta=e^{2\pi i/r}$, define

$$
\mathcal U=\sum_{\ell=0}^{r-1}\zeta^{-\ell}\mathsf{VW}^{SU(r)}_{X,B+\ell F},
\qquad
\mathcal P=\sum_{\ell=0}^{r-1}\zeta^{-\ell}\mathsf{VW}^{PSU(r)}_{X,B+\ell F}.
$$

The [complete derivation](../work/elliptic-projection.md) evaluates both projections as eta functions, proves absolute convergence and holomorphic continuation, and gives

$$
\mathcal U(-1/\tau)=(-1)^{(r-1)n}
\left(\frac{r\tau}{i}\right)^{-6n}\mathcal P(\tau).
$$

The proof first evaluates every flux of fiber degree one using the coprime PGL–SL comparison and Kuhn's fiber-degeneration theorem. Character projection selects exactly these fluxes; a lattice Gauss sum evaluates their aggregate. This establishes an actual geometric S-relation beyond K3 without assuming values for the unresolved fiber-degree-zero sectors. It does not establish convergence or S-duality of each individual PSU series.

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

The [horizontal note](../work/elliptic-horizontal.md) proves vanishing for $I_F$ coefficients with $c_2<6$ and for $I_0$ at odd $c_2<6$ and $c_2=0$. The semistable coefficients $c_2=2,4$ and the all-coefficient equality remain unsettled. It gives an exact residual Mochizuki expression and a possible structural comparison route. The [spectral note](../work/elliptic-spectral.md) constructs stable sheaves with repeated-section support, showing why that nonempty locus must be handled in any spectral vanishing proof.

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

## Modular reduction

The [modular constraint note](../work/modular-constraint.md) combines the exact T phases already fixed by the exponent lattice with the restricted algebraic-electric Fourier transform. It refines the older coset aggregates into sums over joint intersection and quadratic-phase shells. This makes the required twisted comparison more precise without assuming an individual-sector S-transformation absent from the stated proposition.

## Remaining target

The full proposition still requires each individual electric sector on every specified surface and prime rank, actual cusp convergence, global meromorphic continuation, and its exact S-identity. The closest complete non-K3 example is now the generalized horizontal comparison $I_0=I_F$ on $E(3)$. The parallel analytic target is an exponential estimate for grouped collision residues and their shifted recursive inputs. Neither remaining statement is proved by the present notes.

The [research-state record](../work/README.md) lists the durable derivations and continuation targets. The unit remains active, with no claimed general resolution.
