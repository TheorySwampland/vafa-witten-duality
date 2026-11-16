# Horizontal Cauchy Ward identity

Date: 2026-11-15. Status: exact finite canonical Ward identity and lattice-pole cancellation, awaiting independent review. The remaining shifted poles are not eliminated, and no polynomial spectral curve is asserted.

## Canonical ensemble

Use the notation of [the finite fermion determinant](horizontal-fermion-determinant.md). Fix a finite lattice $\{0,\ldots,L-1\}$ and a particle number $k\le L$. For a $k$-element subset $P=\{p_1,\ldots,p_k\}$, set

$$
W(P)=\prod_i\omega(p_i)
\prod_{i<j}\varphi(p_i-p_j),
\qquad
\varphi(d)=\frac{d^2}{d^2-t^2}.
\tag{1}
$$

The content cutoff $n$ entering $\omega$ is a fixed parameter; the physical rectangular trace selects $k=n$ and $L=n+\ell$. The argument works at every fixed $k$ without taking a grand canonical sum.

Let $\langle\cdot\rangle$ denote the expectation obtained by dividing the finite weighted sum by $\sum_{|P|=k}W(P)$. The identities may instead be multiplied by this denominator, and then require no nonvanishing assumption. All parameters are initially generic. In particular $t\notin\mathbb Z$, so the particle interaction and rates below have no collision with shifted lattice poles.

The exact Pearson relation is

$$
\frac{\omega(a+1)}{\omega(a)}=\frac{A(a)}{B(a+1)},
\tag{2}
$$

where

$$
\begin{aligned}
A(a)&=-hq\,(a+1-n-\alpha-t)(a+1-n-\alpha+t)
(a+1+t)(a+1-t),\\
B(a)&=(a-n-\alpha)a^2.
\end{aligned}
\tag{3}
$$

The four factors in the displayed expression for $A$ are multiplied. These are exactly the one-particle weights of the determinant note; $q$ occurs once in $A$ and does not occur in $B$.

## Detailed balance

For $d_{ij}=p_i-p_j$, define rational forward and backward rates

$$
U_i(P)=A(p_i)\prod_{j\ne i}
\frac{(d_{ij}+1)(d_{ij}+t)}{d_{ij}(d_{ij}+t+1)},
\tag{4}
$$

$$
D_i(P)=B(p_i)\prod_{j\ne i}
\frac{(d_{ij}-1)(d_{ij}-t)}{d_{ij}(d_{ij}-t-1)}.
\tag{5}
$$

These are algebraic rates, not a claim of a positive Markov process. A forward rate vanishes if $p_i+1$ is occupied, and a backward rate vanishes if $p_i-1$ is occupied. Also $D_i=0$ when $p_i=0$, by $B(0)=0$.

Write $P^+=P\setminus\{p_i\}\cup\{p_i+1\}$ for an allowed forward move. The elementary identity

$$
\frac{\displaystyle\frac{(d+1)(d+t)}{d(d+t+1)}}
{\displaystyle\frac{d(d+1-t)}{(d+1)(d-t)}}
=\frac{(d+1)^2(d^2-t^2)}{d^2((d+1)^2-t^2)}
=\frac{\varphi(d+1)}{\varphi(d)}
\tag{6}
$$

and the Pearson relation imply

$$
\boxed{W(P)U_i(P)=W(P^+)D_i(P^+).}
\tag{7}
$$

Thus reindexing the finite sum by the move $P\leftrightarrow P^+$ proves, for every test function $f$ defined at the required lattice points,

$$
\boxed{
\left\langle\sum_i\bigl(U_i(P)f(p_i+1)-D_i(P)f(p_i)\bigr)\right\rangle
=f(L)\left\langle\sum_{p_i=L-1}U_i(P)\right\rangle.
}
\tag{8}
$$

This is the exact upper-boundary term. There is no lower-boundary term. Blocked interior moves vanish in (4) and (5), so no occupancy indicators have been dropped.

For a boundary-free finite identity, replace

$$
A_L(a)=(L-1-a)A(a),\qquad
B_L(a)=(L-a)B(a).
\tag{9}
$$

The ratio $A_L(a)/B_L(a+1)$ agrees with (2) on every interior edge. The corresponding rates $U_i^{(L)},D_i^{(L)}$ satisfy the same balance equation and vanish at both outer boundaries. Consequently

$$
\boxed{
\left\langle\sum_i\bigl(U_i^{(L)}f(p_i+1)-D_i^{(L)}f(p_i)\bigr)\right\rangle=0.
}
\tag{10}
$$

The original boundary term is also harmless for fixed-coefficient removal of the upper cutoff. In the physical case $k=n$, $L=n+\ell$, a configuration containing $L-1$ corresponds to a partition with first row $\ell$, hence size at least $\ell$. The forward rate contributes one further $q$. After division by the vacuum monomial, the right-hand side of (8) is $O(q^{\ell+1})$ for a $q$-independent test function. This is a coefficientwise statement, not an analytic limit.

## Characteristic polynomial and pole cancellation

For a configuration $P$, put

$$
Q_P(z)=\prod_{i=1}^k(z-p_i).
$$

The boundary-free rates have the exact expressions

$$
U_i^{(L)}=\frac{t+1}{t}\,
\frac{A_L(p_i)Q_P(p_i+1)Q_P(p_i+t)}
{Q_P'(p_i)Q_P(p_i+t+1)},
\tag{11}
$$

$$
D_i^{(L)}=-\frac{t+1}{t}\,
\frac{B_L(p_i)Q_P(p_i-1)Q_P(p_i-t)}
{Q_P'(p_i)Q_P(p_i-t-1)}.
\tag{12}
$$

The minus sign in (12) is the self-factor $p_i-1-p_i=-1$; it is needed for the Ward cancellation.

Define the two-term averaged rational observable

$$
\begin{aligned}
\mathscr R_L(z)=\left\langle
&A_L(z-1)\frac{Q_P(z)Q_P(z+t-1)}{Q_P(z-1)Q_P(z+t)}\\
&+B_L(z)\frac{Q_P(z-1)Q_P(z-t)}{Q_P(z)Q_P(z-t-1)}
\right\rangle.
\end{aligned}
\tag{13}
$$

At an integer $s\in\{0,\ldots,L\}$, the first term can have a pole only from a particle at $s-1$, and its residue is $tU_i^{(L)}/(t+1)$. The second term can have a pole only from a particle at $s$, and its residue is $-tD_i^{(L)}/(t+1)$. Taking the test function in (10) to be the indicator of the point $s$ proves cancellation of these residues. All these poles are at most simple, so

$$
\boxed{\mathscr R_L(z)\text{ has no pole on the integer lattice}.}
\tag{14}
$$

This is a direct canonical cancellation theorem. It does not require extracting a coefficient from a nonlinear grand canonical equation.

There are still possible secondary poles

$$
z=p_i-t\qquad\text{and}\qquad z=p_i+t+1,
\tag{15}
$$

from the other denominators in (13). The balance proof does not cancel them. Thus (14) cannot be promoted to polynomiality, a finite-degree quantum curve, or a closed scalar Painlevé equation. An affine completion of the observable would have to account for precisely these secondary poles.

At integral $t$, individual rates or interaction factors may be singular even when the original determinant is regular. Any specialization must therefore be taken after clearing denominators or using the original finite determinant. Termwise substitution into (4), (5), or (13) is not justified by this note.

## Consequence

Equations (8), (10), and (13)–(15) give an exact governing identity for the actual fixed-particle Cauchy ensemble. They complement the determinant's structured-matrix equation and any grand canonical KP embedding. Their unresolved part is explicit: the shifted poles, followed by the connected small-$h$ limit and the horizontal transverse-mass responses.
