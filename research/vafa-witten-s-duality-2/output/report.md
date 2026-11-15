# Progress on the corrected Vafa–Witten proposition

Research date: 2026-11-15. **Status: unresolved; exploration remains active. All new deductions await independent review.**

The research unit has started under the corrected normalization in [the authoritative input](../input/23-vafa-witten-s-duality.md). The previous quartic-K3 counterexample is inapplicable. The present work supplies special-case results, a geometric bound, and sharper analytic and Fourier reductions; it neither proves nor disproves the general proposition.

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

These results do not evaluate the complete PSU sum. In particular, fiber-degree-zero fluxes remain necessary even when the electric determinant has fiber degree one. The general semistable horizontal sector and non-algebraic twisted sectors are the next geometric obstacles.

The [rank-two $E(3)$ reduction](../work/elliptic-target.md) turns this obstacle into one explicit target: the weighted sum of generalized horizontal and non-algebraic twisted sectors for electric class $B$ must equal $-i2^{16}\eta((\tau+1)/2)^{-36}$. The separately calculated vertical sum already matches the remaining term $-\eta(2\tau)^{-36}/4$. The uncomputed target has leading coefficient $2^{16}q^{-3/4}$; it is a proposed geometric identity to prove, not a value assigned to the unknown invariants.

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

## Modular reduction

The [modular constraint note](../work/modular-constraint.md) combines the exact T phases already fixed by the exponent lattice with the restricted algebraic-electric Fourier transform. It refines the older coset aggregates into sums over joint intersection and quadratic-phase shells. This makes the required twisted comparison more precise without assuming an individual-sector S-transformation absent from the stated proposition.

## Remaining target

The full proposition still requires all untwisted and twisted contributions on every specified surface and prime rank, actual cusp convergence, global meromorphic continuation, and the exact S-identity. The strongest next route is to extend the elliptic fiber-degeneration calculation to the required twisted shell aggregates. A second route is an exponential bound for the complete mixed-pole residue sum. Neither is supplied by the present notes.

The [research-state record](../work/README.md) lists the durable derivations and continuation targets. The unit remains active, with no claimed general resolution.
