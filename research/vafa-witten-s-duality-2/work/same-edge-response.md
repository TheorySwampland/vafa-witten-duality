# Same-edge block trace

Date: 2026-11-15. Status: exact block decomposition and an evaluated connected double-creation contribution, awaiting independent review. The genuine first variation of the remaining Ext-ratio operator has not yet been evaluated, so the complete same-edge response is not claimed.

## Block definition

For \((a,b)=(1,2)\) or \((2,1)\), let

\[
Z_{ab}=\sum_{\lambda\subseteq\mu}q^{a|\lambda|+b|\mu|}
W_{\lambda^a\mu^b},
\qquad
B_{ab}=Z_{ab}/Z_{D0}.
\]

At \(\beta=-1\), all terms with \(\lambda\ne\mu\) vanish, so \(B_{ab}=1\). Its second logarithmic derivative combines the one-transfer second derivative and the two-transfer contribution on this one color edge, including their connected subtractions.

The remaining same-edge contribution to the response is

\[
R_{ab}=-\frac12\operatorname{CT}_{s=0}
\left.\partial_\beta^2\log B_{ab}\right|_{\beta=-1}.
\]

The complete rank-three response decomposes as \(R_3=R_{3,D0}+R_{12}+R_{1,2}+R_{2,1}\), where \(R_{12}\) is the [connected two-edge response](two-edge-response.md).

## Generic Ext factor

Keep \(x=s\), write \(z=-s+\eta\), and put \(\delta=\eta/s=\beta+1\). For a box of \(\mu\), set \(E_{\mu\lambda}=-x\ell_\lambda+z(A_\mu+1)\), and use the dimensionful Ext polynomial

\[
N_{\mu\lambda}(t)
=\prod_{\square\in\mu}(t+E_{\mu\lambda})
\prod_{\square\in\lambda}(t-E_{\lambda\mu}+\eta).
\tag{1}
\]

At \(\eta=0\), this is \(s^{|\lambda|+|\mu|}\) times the dimensionless polynomial of [the ribbon trace](ribbon-trace.md) evaluated at \(t/s\).

An unordered cross-color pair of difference \(d\) contributes

\[
\frac{N(d-1)N(d+1-\eta)}{N(d)N(d-\eta)}.
\]

At rank three both blocks have cross-color differences one and two. Their product telescopes exactly to

\[
\frac{N_{\mu\lambda}(0)N_{\mu\lambda}(3-\eta)}
{N_{\mu\lambda}(2)N_{\mu\lambda}(1-\eta)}.
\tag{2}
\]

Let \(G_{k,\lambda}\) be the full equal-partition color-block weight of size \(k\), as in [the diagonal kernel](diagonal-kernel.md). Define

\[
H_{\mu\lambda}
=G_{a,\lambda}G_{b,\mu}
\frac{N_{\mu\lambda}(3-\eta)}
{N_{\mu\lambda}(2)N_{\mu\lambda}(1-\eta)},
\qquad
\Delta_\mu=N_{\mu\mu}(0).
\tag{3}
\]

Then \(W_{\lambda^a\mu^b}=N_{\mu\lambda}(0)H_{\mu\lambda}\). Away from the self-dual point, \(G_{k,\lambda}\) is not merely the rank-one adjoint weight of mass \(k\); it includes the mass-reflection ratios proved in the diagonal note.

## Pure creation operator

Put \(\theta=-x/z=(1-\delta)^{-1}\). The [Carlsson–Okounkov Jack formula, Corollary 5](https://arxiv.org/html/0801.2565v3#S2.SS3), gives

\[
N_{\mu\lambda}(0)
=(-1)^{|\mu|}(-x)^{|\lambda|+|\mu|}
(E^{\theta-1}J_\lambda,J_\mu)_\theta,
\]

where \(E=1+e_1+e_2+\cdots\) is the ordinary elementary generating series and \(J_\lambda\) is the integral Jack basis. On the diagonal,

\[
\Delta_\mu=(-1)^{|\mu|}(-x)^{2|\mu|}\|J_\mu\|_\theta^2.
\]

Thus the matrix \(K_{0,\mu\lambda}=N_{\mu\lambda}(0)/\Delta_\mu\) is, after the degree scaling \((-x)^{-N}\), the matrix of

\[
\boxed{
K_0(\delta)=\exp\left(-\frac{\delta}{1-\delta}C_x\right),
\qquad C_x=\sum_{n>0}\frac{x^{-n}p_n}{n},
}
\tag{4}
\]

on the fixed symmetric-function/Nakajima space. The sign uses the standard elementary identity \(E=\exp\sum_{n>0}(-1)^{n-1}p_n/n\). In particular, the physical vacuum-to-one-box entry is \(-\delta/(s(1-\delta))=N_{(1),\varnothing}(0)/\Delta_{(1)}\).

The fixed-basis derivatives are therefore

\[
K_0'(0)=-C_x,
\qquad K_0''(0)=C_x^2-2C_x.
\tag{5}
\]

## Exact combined trace

Let \(\overline H\) be the operator whose fixed-point matrix has row \(\lambda\), column \(\mu\), equal to \(\Delta_\mu H_{\mu\lambda}\). Then

\[
\boxed{
Z_{ab}=\operatorname{Tr}\left(q^{aN}\overline H\,q^{bN}K_0\right),
\qquad
Z_{D0}=\operatorname{Tr}(q^{3N}\overline H).
}
\tag{6}
\]

This is an ordinary operator trace. It does not identify an entrywise ratio of Ext matrix elements with an operator inverse.

Write \(H_0=\overline H|_0\), \(H_1=\partial_\delta\overline H|_0\) in the fixed Nakajima basis, \(Z_0=P(q^3)^{9/s^2-1}\), and \(A_0=\partial_\delta\log Z_{D0}|_0\). Set

\[
F_{ab}=-Z_0^{-1}\operatorname{Tr}(q^{aN}H_0q^{bN}C_x).
\]

Differentiating (6) gives the exact combined formula

\[
\boxed{
\begin{aligned}
\left.\partial_\delta^2\log B_{ab}\right|_0
={}&\frac{\operatorname{Tr}\left(q^{aN}
[H_0q^{bN}(C_x^2-2C_x)-2H_1q^{bN}C_x]\right)}{Z_0}\\
&-2A_0F_{ab}-F_{ab}^2.
\end{aligned}
}
\tag{7}
\]

The trace is evaluated at a fixed basis. If \(S(\delta)\) is the Jack basis-change matrix, \(A=S^{-1}S'|_0\), then a moving-basis derivative of \(H\) contains \([H_0,A]\), and that of \(K_0\) contains the matching commutator. In the combined trace they cancel:

\[
\operatorname{Tr}\bigl([H_0,A]K_0'+H_0[K_0',A]\bigr)=0.
\]

The degree weights commute with \(A\). This cancellation justifies fixed-basis calculation; it does not set the genuine class variation \(H_1\) to zero. The explicit Jack connection is recorded in [its separate note](jack-connection.md).

## Double creation kernel

The \(H_0C_x^2\) term admits an exact iterated-ribbon representation including all contacts. For successive moves \(\lambda\to\mu\to\nu\) of lengths \(L,M\), use the cocycle \(\Gamma\) from [the double-ribbon kernel](double-ribbon-kernel.md). Direct cancellation in (3) gives

\[
\frac{(H_0)_{\lambda\nu}(H_0)_{\mu\mu}}
{(H_0)_{\lambda\mu}(H_0)_{\mu\nu}}
=\frac{\Gamma(3u)}{\Gamma(au)\Gamma(bu)},
\qquad u=1/s.
\tag{8}
\]

The diagonal Euler normalizations and the internal block weights cancel in this ratio. Since \((H_0)_{\mu\mu}=D_\mu(3u)\), the two creation matrix elements combine with (8) into a product of two first-ribbon kernels.

On expressing the second profile in the original background, the complete interaction becomes

\[
\boxed{
I^{\mathrm{cr}}_{L,M}(d;u)
=\frac{\Gamma(0;d)}{\Gamma(-bu;d)\Gamma(bu;d)}.
}
\tag{9}
\]

The prefactors are \((1-L^2/(b^2u^2))/L^2\) and \((1-M^2/(b^2u^2))/M^2\). The two integrands are \(g^{a,b}_{L,\lambda}(z_1)\) and \(g^{a,b}_{M,\lambda}(z_2)\), with \(z_2\) on the outer contour, exactly as in the contact prescription of the double-ribbon note. There is no extra factor two: \(C_x^2\) already sums ordered pairs of ribbon additions.

In particular, the simple poles of \(\Gamma(0)\) retain contacts producing a final single ribbon. They must not be excluded as if (9) represented only the raw two-transfer shape sector. The latter is a different decomposition. For the concrete case \(\lambda=\varnothing,L=M=1,(a,b)=(2,1)\), the two contacts give the exact expression

\[
\frac{9u^2(u^2-4)}{4u^2-1},
\]

whose Laurent constant is \(-135/16\); the iterated contour gives the same value. This check resolves the specific contact ambiguity and does not substitute for the all-size cocycle proof (8).

## Connected contour of the creation term

Center the two variables as in the double-ribbon note and put \(\delta_{12}=\zeta_2-\zeta_1\). Equation (9) gives

\[
I^{\mathrm{cr}}_{L,M}
=1+\frac{LM}{u^2}\mathcal H_b(\delta_{12})+O(u^{-4}),
\qquad
\mathcal H_b(v)=\frac1{v^2}-\frac1{(v-b)^2}-\frac1{(v+b)^2}.
\tag{10}
\]

Let \(\mathcal R_{ab}(\zeta;Q)\) be the four-profile classical ratio of [the classical-profile note](classical-profile.md), with shifts \((-b,3,0,a)\) and signs \((1,1,-1,-1)\). Let \(\mathcal C_{ab,ab}(\zeta_1,\zeta_2;Q)\) be the corresponding signed sum of its connected two-profile covariance \(\mathcal C\). Then

\[
\boxed{
\begin{aligned}
\operatorname{CT}_{u=\infty}\left[
\frac{\operatorname{Tr}(q^{aN}H_0q^{bN}C_x^2)}{Z_0}-F_{ab}^2\right]
={}&\operatorname{Res}_{\zeta_1=0}\operatorname{Res}_{\zeta_2=0}
\bigl(\mathcal C_{ab,ab}+\mathcal H_b(\zeta_2-\zeta_1)\bigr)\\
&\times\log(1-q^b\mathcal R_{ab}(\zeta_1;q^3))
\log(1-q^b\mathcal R_{ab}(\zeta_2;q^3)).
\end{aligned}
}
\tag{11}
\]

The residues use nested contours, with the second outside the first. The proof is the connected expansion of the exact kernel (9): the one-profile genus-one terms, centered shifts and prefactor corrections cancel against the product \(F_{ab}^2\); the mixed covariance and interaction (10) survive. Summing \(q^{b(L+M)}/(LM)\) gives the two logarithms.

On fixed small nested contours excluding the nonzero shifts, all profile functions converge for sufficiently small \(|q|\), and both logarithms converge normally. Thus (11) evaluates a complete connected piece, including arbitrary backgrounds, both ribbon lengths and all creation contacts.

## Remaining class variation

Equation (11) does not exhaust (7). The remaining trace includes \(H_1C_x\) and the mixed normalization term. Its fixed-point derivative is explicit before the required basis conversion. For the dimensionful Ext factor (1),

\[
\left.\partial_\delta\log N_{\mu\lambda}(t)\right|_0
=s\sum_{\square\in\mu}\frac{A_\mu+1}{t-sh_{\mu\lambda}}
-s\sum_{\square\in\lambda}\frac{A_\lambda}{t+sh_{\lambda\mu}}.
\tag{12}
\]

Apply (12), the ordinary \(t\)-derivative for the shifted arguments \(3-\eta,1-\eta\), and the diagonal block formula to (3), then subtract the Jack basis commutator to obtain the fixed-basis \(H_1\). The resulting arm-sensitive class variation has not been evaluated by (11).

Equivalently, define the genuine shape-dependent first-insertion trace

\[
F_{ab}(\delta)=-\frac{\operatorname{Tr}(q^{aN}\overline H(\delta)q^{bN}C_x)}{Z_{D0}(\delta)}.
\]

Then (7) is

\[
\partial_\delta^2\log B_{ab}|_0
=\left[\operatorname{Tr}(q^{aN}H_0q^{bN}C_x^2)/Z_0-F_{ab}^2\right]
+2\bigl(F_{ab}+F'_{ab}(0)\bigr).
\tag{13}
\]

The value \(F_{ab}(0)\) is the already evaluated first-ribbon trace. Its genuine shape derivative in (13) is the remaining requirement. The [explicit regular-variation formula](regular-variation.md) now expresses \(H_1\) in known Ext vertices, linear currents and the four-fermion Jack connection, with the gauge conversion accounted for. Converting that formula to normalized finite-Maya contours and controlling its contacts remains unproved. Neither an entrywise vertex inverse nor omission of the derivative is justified. Therefore the complete same-edge sector, and hence the full \(R_3\), is still unresolved.
