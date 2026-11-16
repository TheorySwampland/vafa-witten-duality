# The remaining rank-two function on very general $E(n)$

Date: 2026-11-15. Status: exact all-height evaluation and a necessary-and-sufficient reduction, awaiting independent review. The single unevaluated function is the generalized zero-flux horizontal series at even charges.

## Result

Let $X=E(n)$, $n\ge3$, be very general, with section $B$, fiber $F$, and $\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF$. Write

$$
U_c=\mathsf{VW}^{SU(2)}_{X,c},\qquad
P_c=\mathsf{VW}^{PSU(2)}_{X,c},\qquad
I=I_0,
$$

and set

$$
s=(-1)^n,\qquad \rho=(-i)^n,\qquad M=2^{6n-2},
$$

$$
D_0=\eta(\tau/2)^{-12n},\qquad
D_1=\eta((\tau+1)/2)^{-12n},\qquad
D_2=\eta(2\tau)^{-12n}.
$$

The complete formulas for the four algebraic electric classes are

| $c\bmod2$ | $U_c$ | $P_c$ |
| --- | --- | --- |
| $0$ | $\frac12 I+\frac{s}{16}D_2$ | $I+M^2D_0$ |
| $F$ | $-\frac{s}{16}D_2$ | $I-M^2D_0$ |
| $B$ | $\frac14(D_0+\rho D_1)$ | $I+\frac{s}{4}D_2+i^nMD_1$ |
| $B+F$ | $\frac14(D_0-\rho D_1)$ | $I+\frac{s}{4}D_2-i^nMD_1$ |

These are identities of the geometrically defined formal series. No convergence of $I$ is asserted. Its support satisfies

$$
I=q^{-n}\sum_{\substack{N\in\mathbb Z\\N\ {\rm even}}}h_Nq^N,
\tag{1}
$$

by [the all-height determinant comparison](all-height-horizontal.md). The known vanishing at negative and minimal positive charge applies in addition.

The full convergence, continuation, and S-transformation target at rank two on this surface is equivalent to

$$
\boxed{I_0=0\quad\text{as a formal geometric series}.}
\tag{2}
$$

In fact the target for the single electric class $F$ already forces (2). This deduction permits meromorphic continuation with interior poles.

## Flux input and phase

The [low-genus theorem and twisted consequence](low-genus-bisection.md), [all-height horizontal comparison](all-height-horizontal.md), and [coprime-fiber evaluation](elliptic-coprime-degree.md) give all fluxes except $I$. With $z_w=\mathsf{VW}_{X,w}$, the algebraic fiber-line sectors are

$$
z_0=I+\frac{s}{8}D_2,\qquad
z_F=-\frac{s}{8}D_2.
\tag{3}
$$

Every nonalgebraic flux with $wF=0$ has $z_w=0$.

The integral unimodular splitting is

$$
H^2(X,\mathbb Z)=\langle B,F\rangle\perp T,
\qquad
\operatorname{rk}T=12n-4,\qquad \operatorname{sign}(T)=-8n.
$$

The lattice $T$ is even, including when $n$ is odd. Write

$$
q_T(t)=\frac{t^2}{2}\pmod2.
$$

For an odd-fiber-degree flux

$$
w=B+bF+t,\qquad b\in\mathbb F_2,\quad t\in T/2T,
$$

the coprime formula gives

$$
z_w=\frac12\left(D_0+\rho(-1)^{b+q_T(t)}D_1\right).
\tag{4}
$$

To see its phase directly, an integral lift has square $-n+2b+t^2$, so the Hilbert-scheme congruence is

$$
\kappa(w)=-\frac{\xi^2+3n}{2}
=-n-b-\frac{t^2}{2}\pmod2.
$$

The eta filter has phase

$$
e^{\pi i(n/2-\kappa(w))}
=e^{3\pi in/2}(-1)^{b+q_T(t)}
=\rho(-1)^{b+q_T(t)}.
$$

For $t=0$ and $b=0,1$, dividing (4) by two gives the two SU entries of odd fiber degree. The other SU entries follow from (3). The phase values are

$$
\begin{array}{c|rrrr}
n\bmod4&0&1&2&3\\ \hline
s&1&-1&1&-1\\
\rho&1&-i&-1&i\\
i^n&1&i&-1&-i.
\end{array}
$$

## Complete Fourier sum

The quadratic Gauss sum on the even unimodular complement is

$$
\sum_{t\in T/2T}(-1)^{q_T(t)}=2^{6n-2}=M,
\qquad |T/2T|=M^2.
\tag{5}
$$

Its sign is positive because the signature phase is $e^{\pi i(-8n)/4}=1$.

For electric $c=aB+dF$, $a,d\in\mathbb F_2$, the pairing with an odd-degree flux is

$$
(-1)^{c\cdot(B+bF+t)}
=(-1)^{-na+d+ab}
=s^a(-1)^{d+ab}.
\tag{6}
$$

The fiber-degree-zero part of the full Fourier sum is, by (3),

$$
z_0+(-1)^az_F
=I+\frac{s}{8}\bigl(1-(-1)^a\bigr)D_2.
\tag{7}
$$

There are no nonalgebraic contributions left in this part.

If $a=0$, summing (4) over $b$ cancels its $D_1$ term. Equations (5) and (6) give

$$
\sum_{wF=1}(-1)^{c\cdot w}z_w
=(-1)^dM^2D_0.
\tag{8}
$$

If $a=1$, summing over $b$ instead cancels $D_0$ and doubles the quadratic term. Thus

$$
\sum_{wF=1}(-1)^{c\cdot w}z_w
=s(-1)^d\rho MD_1
=(-1)^di^nMD_1.
\tag{9}
$$

Combining (7) with (8) or (9) proves every PSU entry in the table. In particular, the zero-electric formulas are derived from the full flux sum:

$$
\boxed{
P_0=I+2^{12n-4}\eta(\tau/2)^{-12n},\qquad
P_F=I-2^{12n-4}\eta(\tau/2)^{-12n}.
}
\tag{10}
$$

## Exact S-transformation

Put

$$
W(\tau)=\left(\frac{2\tau}{i}\right)^{-6n}.
$$

The eta transformations are

$$
D_0(-1/\tau)=W D_2,\qquad
D_2(-1/\tau)=2^{12n}W D_0,\qquad
D_1(-1/\tau)=2^{6n}W D_1.
\tag{11}
$$

For the last identity, set $z=(\tau+1)/2$ and use

$$
\gamma=\begin{pmatrix}1&-1\\2&-1\end{pmatrix},
\qquad
\gamma z=\frac{\tau-1}{2\tau}.
$$

The sign character of $\eta^{12}$ gives

$$
\eta(\gamma z)^{12}=-\tau^6\eta(z)^{12}.
$$

Therefore $D_1(-1/\tau)=s\tau^{-6n}D_1=2^{6n}WD_1$. This includes the sign for odd $n$; replacing the multiplier by $\tau^{-6n}$ would be incorrect there. The weight has integral exponent, consistent with the branch fixed in the input.

Whenever $I$ has the analytic realization required by the target, the discrepancies in its four S-identities are exactly

$$
\begin{aligned}
U_0(-1/\tau)-sWP_0(\tau)
&=\frac12I(-1/\tau)-sWI(\tau),\\
U_F(-1/\tau)-sWP_F(\tau)
&=-sWI(\tau),\\
U_{B+\ell F}(-1/\tau)-sWP_{B+\ell F}(\tau)
&=-sWI(\tau),\qquad \ell=0,1.
\end{aligned}
\tag{12}
$$

All evaluated eta terms cancel, using $M^2=2^{12n-4}$, $M=2^{6n-2}$, and $si^n=\rho$.

Assume the full target, or just its convergence, continuation, and S-identity for $c=F$. By (10), subtracting the known eta function from $P_F$ recovers a convergent cusp realization and meromorphic continuation of $I$. The second line of (12) then gives $I=0$ as a meromorphic function because $sW$ never vanishes on $\mathbb H$. Uniqueness of the convergent Fourier expansion gives the formal vanishing (2). No formal substitution of $-1/\tau$ into $I$ is used.

Conversely, if (2) holds geometrically, the table consists entirely of finite eta combinations. Their Euler products converge absolutely on $\mathbb H$, and eta has no zero there, so every listed SU and PSU function is holomorphic on $\mathbb H$. Equations (11) prove all four target identities with the precise factor $(-1)^n(2\tau/i)^{-6n}$. Representative and polarization invariance extend these four classes to every algebraic lift and every polarization in the task.

Thus all analytic uncertainty and the remaining rank-two geometric uncertainty on very general $E(n)$ are confined to the single divisible even-charge series $I_0$. The equivalence does not prove its vanishing.
