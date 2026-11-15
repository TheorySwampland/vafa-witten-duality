# Elliptic-surface and blowup route

Date: 2026-11-15. Status: exploratory deductions from quoted theorems; awaiting independent review. The revised proposition remains unresolved. The result below gives explicit complete SU sectors beyond K3 at every prime rank, together with all vertical sectors of a larger family. It does not identify the complete PSU sum.

## Convention

Write $U_c=\mathsf{VW}^{SU(r)}_{X,c}$, and decompose

\[
rU_c=I_c+V_c,
\]

where $I_c$ and $V_c$ are the horizontal and vertical contributions with the problem's vacuum factor included. Thus $V_c/r$, not $V_c$, is the contribution to the SU function. At prime rank, the cosection theorem eliminates the other fixed-locus partitions, including in the generalized semistable construction; see [Arbesfeld–Kool–Laarakker](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), introduction, lines 378–392.

The same source's Laarakker theorem, lines 428–450, applies to the vertical branch for every polarization, including strictly semistable classes. Its cohomological specialization is

\[
V_c=A_r^{\chi}B^{K^2}
\sum_{a_1,\ldots,a_{r-1}}
\delta_{c,\sum_i ia_i}
\prod_i\operatorname{SW}(a_i)
\prod_{i\le j}C_{ij}^{a_i\cdot a_j},
\qquad
A_r=\frac{(-1)^{r-1}}{r}\eta(r\tau)^{-12}.
\]

Indeed, the factor $(y^{1/2}-y^{-1/2})/\sqrt{\phi_{-2,1}(q^r,y^r)}$ tends to $1/r$. This records the factor that can otherwise be lost when specializing the refined formula.

## All-prime vertical evaluation on $E(n)$

Let $X=E(n)$, $n\ge2$, be an elliptic surface over $\mathbb P^1$ with a section $B$, only irreducible nodal singular fibers, and no multiple fibers. Write $F$ for its fiber class. Then

\[
\chi(\mathcal O_X)=n,\quad e(X)=12n,\quad K=(n-2)F,\quad
F^2=0,\quad B\cdot F=1,\quad B^2=-n.
\]

The Seiberg–Witten data are

\[
\operatorname{SW}(mF)=(-1)^m\binom{n-2}{m},\qquad 0\le m\le n-2.
\]

These geometric data and conventions are recorded in [Göttsche–Kool, §6.2](https://arxiv.org/html/1703.07196v4#S6.SS2). Because $F^2=K^2=0$, every unknown $B,C_{ij}$ disappears from the vertical formula. Since $B\cdot F=1$, $F$ is primitive modulo every prime.

If $c\bmod r\notin\langle F\rangle$, then $V_c=0$. If $c\equiv kF\pmod r$, define

\[
P_{n,r}(k)=
\sum_{m_1,\ldots,m_{r-1}=0}^{n-2}
\mathbf1_{\sum_i im_i\equiv k\ (r)}
\prod_i(-1)^{m_i}\binom{n-2}{m_i}.
\]

With $\zeta=e^{2\pi i/r}$, the finite Fourier filter gives

\[
P_{n,r}(k)=\frac1r\sum_{j=0}^{r-1}\zeta^{-jk}
\left[\prod_{i=1}^{r-1}(1-\zeta^{ji})\right]^{n-2}.
\]

For $n>2$, the $j=0$ term is zero. Primality implies that each nonzero $j$ permutes the nontrivial $r$-th roots, so the product in brackets equals $r$. Consequently

\[
P_{n,r}(k)=r^{n-3}(r\mathbf1_{k=0}-1).
\]

Thus the full vertical contribution at every prime rank is

\[
\boxed{
V_c(\tau)=
\begin{cases}
\displaystyle
\frac{(-1)^{(r-1)n}}{r^3}
(r\mathbf1_{k=0}-1)\eta(r\tau)^{-12n},
&c\equiv kF\pmod r,\ n>2,\\[4pt]
0,&c\bmod r\notin\langle F\rangle.
\end{cases}}
\]

For $n=2$, the separate evaluation is $V_c=r^{-2}\mathbf1_{c\equiv0}\eta(r\tau)^{-24}$, agreeing with the vertical multiple-cover term in the K3 normalization. The $n>2$ formula includes semistable zero determinant and has an actual analytic meaning: eta has no zeros on $\mathbb H$, and its product converges normally there.

## Complete SU sector from fiber degeneration

A useful additional primary source is [Nikolas Kuhn, *Degeneration of Sheaves on Fibered Surfaces*, Theorem 1.4](https://doi.org/10.1112/mod.2025.10011), published 2025-12-31. The [pinned theorem HTML](source/kuhn-2025-theorem-1-4.html) preserves the exact published statement and retrieval metadata. It computes virtual elliptic genera for fiber-coprime ranks and a minimal multisection determinant, summed over additions of the fiber. Its Euler specialization supplies the following deduction for the section $B$.

The theorem assumes that $H$ is ample and that stability equals semistability for the relevant rank and determinant, for every discriminant. It does **not** require $H$ itself to be close to the fiber ray. In [the paper's §1.1](https://www.cambridge.org/core/journals/moduli/article/degeneration-of-sheaves-on-fibered-surfaces/F9771B3578673814211A681E2DA717DB), the passage from fiber stability to arbitrary such $H$ uses polarization independence for $p_g>0$; the proof in §4.7 invokes that passage explicitly. The text denotes the minimal multisection class by $D$ and then by $c_1$; here both are specialized to $B$. To avoid any ambiguity about the fiber-twisted summands, impose coprimality for every $B+\ell F$ below. This is stronger than merely checking $B\cdot H$.

Fix $c_\ell=B+\ell F$, $0\le\ell<r$, and a polarization for which all these determinants are slope-coprime to $r$. Such a fixed polarization exists: take $H=rB+\beta F$, with $\beta>rn$ and $\gcd(\beta,r)=1$; then $c_\ell\cdot H\equiv\beta\pmod r$. On the stated irreducible-fiber surface this $H$ is ample.

Let

\[
\sum_{N\ge0}h_Nt^N=\prod_{m\ge1}(1-t^m)^{-12n}.
\]

Kuhn's equality, specialized to Euler characteristic, says that the sum of the moduli series for $c_0,\ldots,c_{r-1}$, with exponent equal to virtual dimension, is $\sum_Nh_Np^{2N}$. Their supports are disjoint. In fact

\[
\frac{\operatorname{vd}(c_\ell,c_2)}2
=rc_2-\frac{r(r-1)n}{2}-(r-1)\ell
\equiv\kappa_\ell\pmod r,
\qquad
\kappa_\ell=-\frac{r(r-1)n}{2}-(r-1)\ell\in\mathbb Z.
\]

The residues $\kappa_\ell$ run through all of $\mathbb Z/r$. Therefore the equality of the summed series determines each sector coefficient separately:

\[
e^{\rm vir}\bigl(M_H(r,c_\ell,c_2)\bigr)=h_{\operatorname{vd}/2}.
\]

Each $c_\ell\cdot F=1$, so $c_\ell\bmod r\notin\langle F\rangle$, and the preceding vertical vanishing applies. At prime rank, no other fixed-locus partition contributes. Hence these are complete SU functions:

\[
\boxed{
U_{c_\ell}(\tau)=\frac1r q^{-n/(2r)}
\sum_{\substack{N\ge0\\N\equiv\kappa_\ell\ (r)}}h_Nq^{N/r}
=\frac1{r^2}\sum_{j=0}^{r-1}
e^{2\pi i j(n/2-\kappa_\ell)/r}
\eta\!\left(\frac{\tau+j}{r}\right)^{-12n}.}
\]

The phase uses the analytic eta function with its usual $e^{\pi i\tau/12}$ leading term. This avoids ambiguity in fractional powers. These SU series converge absolutely for every $\operatorname{Im}\tau>0$ and are holomorphic on $\mathbb H$. For example, on $E(3)$, rank two, $c=B$,

\[
U_B(\tau)=\frac14\left[\eta(\tau/2)^{-36}+i\eta((\tau+1)/2)^{-36}\right]
=18q^{-1/4}+O(q^{3/4}).
\]

This proves the SU analytic clauses for these data; it does not prove the PSU analytic clauses or the S-transformation.

## Blowup reduction

Let $p:\widehat X\to X$ be a blowup with exceptional class $E$, and write $\widehat c=p^*c+kE$. Define

\[
\mathcal B_{r,k}(\tau)=\frac{\Theta_{A_{r-1},k}(\tau)}{\eta(\tau)^r}.
\]

The vertical formula and the proved AKL blowup relation give

\[
\widehat V_{\widehat c}=\mathcal B_{r,k}V_c.
\]

Here is the factorization. Each basic class upstairs is $p^*a_i+\epsilon_iE$, $\epsilon_i\in\{0,1\}$, with the same SW value as $a_i$. Its intersection contributes $-\epsilon_i\epsilon_j$, and $K^2$ decreases by one. Thus the exceptional factor for $I=\{i:\epsilon_i=1\}$ is $C_I^{-1}=B^{-1}\prod_{i\le j\in I}C_{ij}^{-1}$. The determinant condition selects $\sum_{i\in I}i\equiv k\pmod r$. Finite Fourier inversion of AKL's proved identity

\[
\sum_I\zeta^{j\sum_{i\in I}i}C_I^{-1}
=\Theta_{A_{r-1}^{\vee},j}/\eta^r
\]

selects exactly the root-lattice coset theta $\Theta_{A_{r-1},k}/\eta^r$. Iterating gives explicit vertical series for every blowup of $E(n)$, at every prime rank.

For the horizontal contribution, [Kuhn–Leigh–Tanaka, Theorem 1.4 and Corollary 1.7](https://arxiv.org/html/2205.12953v2) prove the same multiplier when $\gcd(r,c\cdot H)=1$ on the base. Their blowup polarization is near $p^*H$, and its distance may depend on $c_2$. Converting their virtual-dimension variable by $t=q^{1/(2r)}$ gives an extra $q^{r/24}$; the change $a_{\widehat X}-a_X=-r/24$ cancels it. The normalized multiplier is precisely $\mathcal B_{r,k}$.

Base determinant $c=rD$ violates the KLT coprimality hypothesis for every $H$. Thus this theorem cannot supply all the algebraic sectors even on a blowup of K3. Its statement also does not cover the non-algebraic twisted sectors. A complete blowup transfer of S-duality needs both missing extensions, together with a justified fixed-polarization interpretation; finite Fourier factorization would then supply the modular transformation. This is an exact next target, not a completed transfer theorem.

## Remaining obstacle

The explicit $E(n)$ SU sectors have fiber degree one; the computed vertical series have determinant in the fiber line. Together they do not exhaust all algebraic horizontal sectors, and none of these arguments evaluates the required non-algebraic fluxes. In particular, fluxes of fiber degree zero remain in the finite PSU sum even when the chosen electric determinant has fiber degree one. The most useful continuation is a twisted version of the fiber degeneration theorem, or a geometric argument for their aggregated Fourier sums. Replacing the missing counts by functions inferred from S-duality would assume the desired conclusion.
