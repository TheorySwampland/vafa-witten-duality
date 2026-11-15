# A concrete elliptic PSU target

Date: 2026-11-15. Status: conditional reduction using the proved SU formula, awaiting independent review. This gives an explicit equality still to prove; it does not evaluate its geometric left-hand side.

Continuation: [odd fiber-degree evaluation](elliptic-twisted.md) now proves the entire displayed eta term in the remaining target from those fluxes alone. [Section translation](elliptic-monodromy.md) cancels the nonalgebraic fiber-degree-zero contribution. On a very general $E(3)$ with Picard lattice $\langle B,F\rangle$, the only remaining condition for this individual electric sector is $I_0=I_F$. The [electric projection](elliptic-projection.md) already proves the exact analytic S-relation for the difference of electric sectors $B$ and $B+F$, and extends that projected relation to all primes on $E(n)$.

## Fixed example

Take the elliptic surface $X=E(3)$ described in [the explicit-formula note](explicit-formula.md), with section $B$, fiber $F$, only irreducible nodal singular fibers, and no multiple fibers. Let $r=2$ and choose $H=2B+\beta F$ with $\beta>6$ odd. Then $\chi(\mathcal O_X)=3$, $e(X)=36$, $K_X=F$, and $B^2=-3$. This is an allowed surface, polarization, prime and algebraic electric class for the task.

The complete SU formula already derived is

$$
U_B(\tau)=\frac14\left[\eta(\tau/2)^{-36}+i\eta((\tau+1)/2)^{-36}\right].
$$

The full corrected proposition for this electric class would therefore require

$$
\boxed{
F_B(\tau)=-\frac14\eta(2\tau)^{-36}
-i\,2^{16}\eta((\tau+1)/2)^{-36}.}
\tag{1}
$$

Here $F_B=\mathsf{VW}^{PSU(2)}_{X,B}$ is still the geometric finite flux sum from the input. Formula (1) is an equivalent explicit target for its S-transformation, together with the needed analytic identification.

## Transformation calculation

Write $z=(\tau+1)/2$ and

$$
\gamma=\begin{pmatrix}1&-1\\2&-1\end{pmatrix}.
$$

Then $\gamma z=(\tau-1)/(2\tau)$. The standard eta transformation gives

$$
\eta(-1/(2\tau))^{-36}=(2\tau/i)^{-18}\eta(2\tau)^{-36}.
$$

For the second term, the standard S and T eta identities imply that $\eta^{12}$ has weight six with a character sending both generators $S,T$ to $-1$. The explicit product $\gamma=TST^2S$ consequently has character $-1$, so

$$
\eta(\gamma z)^{-36}=-\tau^{-18}\eta(z)^{-36}.
$$

Thus

$$
U_B(-1/\tau)=\frac14\left[
(2\tau/i)^{-18}\eta(2\tau)^{-36}
-i\tau^{-18}\eta(z)^{-36}\right].
$$

The conjecture's sign is $(-1)^{(r-1)\chi}=-1$, so $F_B=-(2\tau/i)^{18}U_B(-1/\tau)$. Since $(2/i)^{18}=-2^{18}$, this is exactly (1). The integer weight removes branch ambiguity in this example.

A targeted numerical phase check used `uv run --with mpmath python`, 90-digit arithmetic, and 1499 factors in each eta product. The relative residual between the transformed SU expression and (1) was below $1.3\times10^{-89}$ at both $\tau=i$ and $\tau=0.2+0.9i$. The exact transformation above is the argument; this calculation only checks its implementation and phases.

## Known vertical term

Only the two algebraic fluxes $0,F$ have nonzero vertical contribution. The explicit formula gives

$$
V_0=-\frac18\eta(2\tau)^{-36},\qquad
V_F=+\frac18\eta(2\tau)^{-36}.
$$

Their Fourier weights for electric class $B$ are respectively $1,-1$, because $B\cdot F=1$. Hence their complete contribution to $F_B$ is

$$
V_0-V_F=-\frac14\eta(2\tau)^{-36}.
$$

This agrees with the first term of the target, including its sign and vacuum power. No S-duality has been used to calculate that vertical term.

## Remaining geometric equality

For algebraic flux $a$, let $I_a$ denote its normalized generalized horizontal contribution, so $z_a=I_a+V_a$. For nonalgebraic $w$, keep $z_w$ as the twisted virtual-Euler series in the problem. The remaining exact target is

$$
\boxed{
\sum_{a\in A}(-1)^{B\cdot a}I_a(\tau)
+\sum_{w\notin A}(-1)^{B\cdot w}z_w(\tau)
=-i\,2^{16}\eta((\tau+1)/2)^{-36}.}
\tag{2}
$$

All terms on the left have their geometric definitions fixed by the input; none is defined by (2). Since $\eta((\tau+1)/2)^{-36}=i q^{-3/4}(1+O(q^{1/2}))$, its right side begins with $2^{16}q^{-3/4}$. This is a concrete coefficient-level target as well as a meromorphic identity target.

Proving (2) as an equality of formal series would already supply convergence and continuation of this particular geometric PSU sum, because its right side is holomorphic on the upper half-plane and absolutely convergent there. Combined with the independently established SU formula and the vertical evaluation, it would settle every clause for this one allowed electric sector. It would still leave other surfaces, ranks and electric classes.

The strongest continuation is to evaluate the left side by fiber degeneration or by the [joint phase projection](modular-constraint.md). The equality of the known vertical terms is a compatibility consequence, not evidence that the uncomputed horizontal and twisted equality must hold.
