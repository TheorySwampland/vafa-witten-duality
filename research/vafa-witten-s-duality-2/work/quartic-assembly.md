# Quartic contact assembly

Date: 2026-11-15. Status: exact contact assembly with the all-size analytic continuation completed in the linked chain and rank-three notes, awaiting independent review.

## Current state

* **Completed identity:** the outer commutator has a positive-transfer representation with all legal, blocked and Dirac-sea contacts specified. Its one-transfer contact cancels the internal mass-independent part exactly, giving (5). The [regular ribbon formula](ribbon-connection.md) removes all intermediate Jack-partition sums.
* **Completed analytic sector:** the [all-size shuffle contour](shuffle-transition.md) and [ordered-chain resummation](chain-response.md) evaluate the complete regular variation with a uniform coefficient bound \(C A^S B^N\). The creation-vertex comparison fixes the physical current normalization for every \(S\). The [fixed-rank extension](all-rank-convergence.md) now proves cusp convergence of \(R_r\), \(\overline B_r\), and \(J_r\) for every fixed integer \(r\ge2\); constants may depend on \(r\).
* **Rejected shortcut:** the pure unrestricted positive double contour misses a nonzero background response; (9) gives an exact counterexample. The vacuum coefficient matches do not establish the proposed identity.
* **Completed identity:** [the rank-three quadratic](rank-three-identity.md) now follows from the actual [exceptional-flux ratio](exceptional-cycle.md), the geometric blowup sum, and the evaluated [classical first-response period](classical-period.md). The marked outer residue fixes the Tate branch. The proof does not rely on identifying two candidate analytic branches with geometric flux terms.
* **Preserved diagnostic:** the [connected determinant](connected-determinant.md) and [marked-cycle calculation](marked-cycle-response.md) give exact one-loop Ward and contact identities, but their direct global energy matching remains incomplete. The geometric/classical proof bypasses that route; it is not being declared solved.
* **Odd-rank extension:** [the classical period](prime-rank-period.md) and [the actual staircase flux](staircase-period.md) give \(J_r^{\rm stair}/J_r=q^{r(r^2-1)/24}/\prod_{b\le(r-1)/2}Y_b\), with every \(Y_b\) a specified marked torsion critical value. Higher rank has additional flux terms, so this one ratio does not determine all universal functions.
* **Remaining boundary:** all new results await independent review. The rank-three [elliptic sector map](rank-three-elliptic.md) still requires the zero-fiber horizontal equalities and twisted aggregate for full S-duality; its vertical terms were already explicit on this family. Higher-prime-rank universal-function identification, horizontal comparisons and the full S-law remain separate tasks.

## Result

The entire one-transfer contact of the outer Jack commutator cancels an explicit, mass-independent part of the three internal off-diagonal commutators. This holds for every background partition and every external ribbon, before taking a Laurent constant or a normalized expectation. It includes the Dirac-sea boundary correction.

This cancellation does not remove the created-contact discrepancy of an unrestricted positive double contour. Both its legal-fusion and blocked-fusion terms remain in the reduced target below. In particular, it does not identify the outer commutator with that unrestricted contour.

## Exact constant at zero mass

Use the Hall-space vertices and connection of [the regular variation](regular-variation.md):

\[
V_t=e^{-tC}e^{tA},\qquad
C=\sum_{n>0}\frac{\alpha_{-n}}n,\qquad
A=\sum_{n>0}\frac{\alpha_n}n.
\]

Here \(t\) is the dimensionless mass, so the physical vertex \(V_j\) in that note is \(V_{ju}\). Let \(\mu/\lambda\) be a ribbon of length \(S>0\), associated to the Maya move \(p\to p+S\), and let \(\varepsilon\) be its fermion sign. Define

\[
\mathcal B_t(\mu,\lambda)
=\frac{[V_t,\Omega]_{\mu\lambda}}{(V_t)_{\mu\lambda}},
\qquad
c_\lambda(p,S)
=\frac{[\Omega,C]_{\mu\lambda}}{\varepsilon}.
\tag{1}
\]

The exact contact coefficient is given in [the mode kernel](quartic-mode-kernel.md), including its term \(-1/(2S)\). Since \(\Omega\) preserves degree,

\[
V_t=I+t(-C+A)+O(t^2),\qquad
(V_t)_{\mu\lambda}=-tC_{\mu\lambda}+O(t^2),
\]

\[
[V_t,\Omega]_{\mu\lambda}
=t[\Omega,C]_{\mu\lambda}+O(t^2).
\]

The ribbon coefficient is \(C_{\mu\lambda}=\varepsilon/S\). Thus the apparent quotient singularity at zero is removable, and

\[
\boxed{
\mathcal B_0(\mu,\lambda)=-S c_\lambda(p,S).
}
\tag{2}
\]

Set

\[
\mathcal E_t(\mu,\lambda)
=\mathcal B_t(\mu,\lambda)+S c_\lambda(p,S).
\tag{3}
\]

Then \(\mathcal E_t\) is a rational function regular at zero, with \(\mathcal E_0=0\). This is an exact decomposition, with no estimate on its behavior at large mass implied.

The [regular ribbon connection](ribbon-connection.md), equation (2), further evaluates \(\mathcal E_t\) for every ribbon using the already evaluated creation-current quotient, a finite cut-occupation sum, and explicit oriented relative-hook sums. No intermediate Jack-partition sum remains in that formula.

## Cancellation in the physical trace

Fix \((a,b)=(1,2)\) or \((2,1)\). The off-diagonal part of the entrywise variation is

\[
\mathcal B_{3u}-\mathcal B_{2u}-\mathcal B_u
=S c_\lambda(p,S)
+\mathcal E_{3u}-\mathcal E_{2u}-\mathcal E_u.
\tag{4}
\]

Write \(K_{ab}(\lambda,\mu;u)\) for the normalized first-ribbon weight. Its exact Hall-space relation is

\[
(H_0)_{\lambda\mu}C_{\mu\lambda}
=-D_\lambda(3u)K_{ab}(\lambda,\mu;u).
\]

Consequently the first term in (4) contributes

\[
-D_\lambda(3u)S c_\lambda(p,S)K_{ab}(\lambda,\mu;u)
\]

to the internal variation. The outer term is \(-H_0[\Omega,C]\), whose one-transfer contact contributes the opposite expression. Therefore these two terms cancel exactly, separately for every legal external ribbon. The cancellation includes the constant \(-C/2\) boundary operator, without first dropping its eventual Laurent constant.

## Reduced target

For a diagonal matrix entry put

\[
\mathcal J_t(\lambda)
=\frac{[V_t,\Omega]_{\lambda\lambda}}{(V_t)_{\lambda\lambda}}.
\]

The identities \(V_t^T=V_{-t}\) and \(\Omega^T=-\Omega\) imply \(\mathcal J_{-t}=\mathcal J_t\). Thus the two diagonal factors of the fused matrix contribute precisely

\[
\mathcal J_{au}(\lambda)+\mathcal J_{bu}(\mu),
\]

including when the size-two block is initially written as \(V_{-2}V_{-1}/V_1\) entrywise.

Let \(\mathcal D_\lambda^{a,b}(q,u)\) be the genuine four-distinct-endpoint part of the positive double contour specified in [the outer contact note](outer-contact.md). With \(Q=q^3\), the entire remaining quartic trace is exactly

\[
\boxed{
\begin{aligned}
R_\Omega^{a,b}
=-\operatorname{CT}_{u=\infty}
\Bigg\langle \mathcal D_\lambda^{a,b}
+\sum_{\mu/\lambda\,\mathrm{ribbon}}q^{bS}K_{ab}(\lambda,\mu;u)
\Big[&\mathcal J_{au}(\lambda)+\mathcal J_{bu}(\mu)\\
&+\mathcal E_{3u}(\mu,\lambda)
-\mathcal E_{2u}(\mu,\lambda)
-\mathcal E_u(\mu,\lambda)\Big]
\Bigg\rangle_{Q,3u}.
\end{aligned}
}
\tag{5}
\]

No explicit outer one-transfer contact remains in (5). The zero diagonal normalization of the full connection contribution, proved in [the linear-current response](linear-current-response.md), means no additional product of means is omitted here.

If \(\mathcal N\) denotes the unrestricted positive double contour and \(\mathcal C^{\rm legal},\mathcal C^{\rm blocked}\) its two created-contact sums, then the exact relation is

\[
\mathcal D=\mathcal N-\sum_{S\ge2}q^{bS}
(\mathcal C_{\lambda,S}^{\rm legal}+\mathcal C_{\lambda,S}^{\rm blocked}).
\tag{6}
\]

Thus completion by the already convergent \(-\operatorname{CT}\langle\mathcal N\rangle\) would require the vanishing of the Laurent constant of the difference between the ribbon sum in (5) and the contact sum in (6). Neither (2) nor (5) proves that remaining identity.

In fact that proposed vanishing fails in the presence of a nonempty background, as the exact calculation below shows. The remaining difference must be evaluated or bounded as an additional background response.

## Explicit vacuum hook

When \(\lambda=\varnothing\), write the ribbon as the hook \(\mu=(R,1^h)\), with \(S=R+h\). Its source is \(p=-(h+1)\). Then the regular part in (3) has the all-length evaluation

\[
\boxed{
\mathcal E_t((R,1^h),\varnothing)
=\frac t2\left(
\sum_{k=1}^{R-1}\frac1{t-k}
-\sum_{k=1}^{h}\frac1{t+k}
\right).
}
\tag{7}
\]

The formula is regular at zero and vanishes there. Empty sums are zero. It evaluates an actual internal commutator quotient for every hook, rather than only its first few coefficients.

For a direct derivation, the vacuum column is the Schur specialization

\[
v_\mu(t)=(V_t)_{\mu\varnothing}
=s_\mu[p_n=-t],\qquad
\partial_t\log v_\mu(t)
=\sum_{k=0}^{R-1}\frac1{t-k}
+\sum_{k=1}^{h}\frac1{t+k}.
\]

Since \(A|\varnothing\rangle=0\), the pure current quotient is \((CV_t)_{\mu\varnothing}/v_\mu=-\partial_t\log v_\mu\). Differentiating the normalized Ext product in the moving Jack basis, and subtracting the explicit linear variation, gives

\[
\mathcal B_t
=\sum_{\square\in\mu}\frac{A_\mu(\square)+1}{t-h_{\mu\varnothing}(\square)}
+\frac12\sum_{\square\in\mu}\frac{2A_\mu(\square)+1}{h_\mu(\square)}
-\left(1+\frac t2\right)\partial_t\log v_\mu(t).
\tag{8}
\]

The first row has relative hook values \(0,1,\ldots,R-1\), and the remaining column has values \(-1,\ldots,-h\). The ordinary-hook normalization satisfies

\[
\sum_{\square\in\mu}\frac{2A_\mu(\square)+1}{h_\mu(\square)}
=\frac{2R-1}{S}+2(R-1)-H_{R-1}+H_h.
\]

Substitution in (8) yields

\[
\mathcal B_t
=\frac{S-2h-1}{2S}+\frac{H_h-H_{R-1}}2
+\frac t2\left(
\sum_{k=1}^{R-1}\frac1{t-k}
-\sum_{k=1}^{h}\frac1{t+k}
\right).
\]

The first two terms equal \(-S c_\varnothing(-(h+1),S)\), by the exact vacuum-contact formula in the mode note. This proves (7) and independently exhibits the constant cancellation in this all-length subcase.

## First background response

Keep the NO parameter \(Q\) and the external ribbon variable \(x\) independent, replacing \(q^{bS}\) by \(x^S\). The unrestricted positive double contour starts at \(x^2\), for every \(Q\). Nevertheless the full quartic trace has

\[
\boxed{
[Qx]R_\Omega^{2,1}=\frac{27}{16},\qquad
[Qx]R_\Omega^{1,2}=54.
}
\tag{9}
\]

Thus the agreement of the vacuum coefficients with the double contour does not extend to the complete background trace. Formula (9) tests a different constituent from the earlier compact toric coefficient calculations.

Here is a direct two-dimensional derivation. The unique background is \(\lambda=(1)\), with external one-box additions \(\mu=(2)\) and \((1,1)\). In that order,

\[
\Omega_2=\begin{pmatrix}0&-1/4\\1/4&0\end{pmatrix},\qquad
(V_t)_{(2),(1)}=v(t):=\frac{t(t-2)(t+1)}2.
\]

The other off-diagonal entry is \((V_t)_{(1,1),(1)}=-v(-t)\). Therefore

\[
f(t):=\mathcal B_t((2),(1))
=\frac{(t+2)(t-1)}{4(t-2)(t+1)},
\]

\[
J(t):=\mathcal J_t((2))
=\frac{t^2(t^2-3)}{2(t^2-1)(t^2-4)}.
\]

Put \(D(t)=(1-t^2)(1-t^2/4)\). The fused matrix entry and its full insertion are

\[
H(u)=(1-a^2u^2)D(bu)\frac{v(3u)}{v(2u)v(u)},
\]

\[
L(u)=J(bu)+f(3u)-f(2u)-f(u)+\frac14.
\]

The \(+1/4\) comes from the exact outer commutator, whose one-box contact coefficient to \((2)\) is \(-1/4\). The sum over both final shapes is

\[
H(u)L(u)+H(-u)L(-u).
\]

There is no charge-normalization subtraction at \([Qx]\), since the vacuum one-box quartic trace vanishes. The two resulting rational functions are

\[
\frac{27u^2(u^4+15u^2-6)}
{4(u^2-4)(u^2-1)(4u^2-1)}
\quad\text{for }(a,b)=(2,1),
\]

\[
\frac{27u^2(16u^4+9u^2-12)}
{2(u^2-4)^2(4u^2-1)}
\quad\text{for }(a,b)=(1,2).
\]

Their limits at infinity give (9). The exact constant-contact cancellation (4) is preserved; the nonzero coefficient lies in the remaining diagonal and regular internal insertion in (5).

The complete series of this external one-box background response is subsequently evaluated and proved convergent in [the one-box Lax response](one-box-lax-response.md). Its generic-shape transition contour includes the extra profile shifts and reflection covariance that the pure positive double contour omitted.

## Scope

The general identity (2) and cancellation (4) are exact operator consequences. Formula (7) evaluates their internal regular remainder for every vacuum hook. The subsequent [shuffle and chain argument](rank-three-convergence.md) evaluates the full regular trace in (5) together with its previously separated linear part and proves a uniform bound over every external size. Combining the completed sectors proves cusp convergence for \(R_3\), \(\overline B_3\), and \(J\). The later [geometric/classical argument](rank-three-identity.md) also proves the rank-three quadratic identity. All new results await independent review; the universal modular statement retains its horizontal, twisted and higher-rank requirements.
