# Rank-three finite-part convergence

Date: 2026-11-15. Status: completed analytic assembly, awaiting independent review. This proves positive cusp-convergence radius for the rank-three finite-part series described below. It does not prove the revised Vafa–Witten proposition, modular continuation, or the proposed rank-three quadratic identity.

## Result

The connected rank-three shape response

\[
R_3(q)=-\frac12\operatorname{CT}_{u=\infty}
\left.\partial_\delta^2\log Z_3(q;u^{-1},(-1+\delta)u^{-1})\right|_{\delta=0}
\tag{1}
\]

has positive radius of convergence. The remaining same-edge regular trace admits an all-size ordered-current contour. Its sum over external size is evaluated by a logarithm and a quadratic Cauchy-kernel integral. Together with the previously evaluated equal-partition and two-distinct-edge sectors, this exhausts (1).

In particular the formal series

\[
\overline B_3(q)=P(q^3)e^{R_3(q)},\qquad
J(q)=P(q^3)^{-1}e^{-R_3(q)},\qquad
P(Q)=\prod_{n\ge1}(1-Q^n),
\tag{2}
\]

are holomorphic near \(q=0\), with nonzero constant terms. The identification (2) is the finite-part normalization proved in [the toric free-energy note](toric-free-energy.md).

## Complete regular response

Keep the background variable \(Q\) and external variable \(x\) independent for now. For \((a,b)=(1,2)\) or \((2,1)\), use the intrinsic Jack classical ratio and its complete first insertion from [the one-box](one-box-lax-response.md) and [two-box](two-box-lax-response.md) calculations:

\[
\mathcal R_{ab}^{\rm NS}(\zeta;Q)
=\frac{\mathcal Y(\zeta+b;Q)\mathcal Y(\zeta-3;Q)}
{\mathcal Y(\zeta;Q)\mathcal Y(\zeta-a;Q)},
\qquad
\chi_{ab}=\Xi_{ab}-2\mathcal D_<^{\rm NS}.
\]

The function \(\Xi\) includes the intrinsic dispersion derivative, the coherent-mean variation, and every explicit mass/reflection argument shift. The function \(\mathcal D_<^{\rm NS}\) is the connected hook/profile covariance for \(S_1+S_2\). Both have already evaluated theta/Wiener–Hopf formulas and are holomorphic on fixed spectral annuli for small \(Q\).

Put

\[
f_{ab}(\zeta;x,Q)=\log\bigl(1-x\mathcal R_{ab}^{\rm NS}(\zeta;Q)\bigr).
\]

The complete regular class variation, including its connected diagonal normalization, is

\[
\boxed{
\begin{aligned}
\mathfrak R_{ab}^{\rm reg}(x,Q)
={}&-\operatorname{Res}_{\zeta=0}\chi_{ab}(\zeta;Q)f_{ab}(\zeta;x,Q)\\
&-\frac12\operatorname{Res}_{\zeta_1=0}\operatorname{Res}_{\zeta_2=0}
\frac{f_{ab}(\zeta_1;x,Q)f_{ab}(\zeta_2;x,Q)}{(\zeta_1-\zeta_2)^2}.
\end{aligned}
}
\tag{3}
\]

The double residue uses descending circles \(|\zeta_1|>|\zeta_2|\), and includes the Cauchy contact. Formula (3) includes the linear-current and quartic-connection parts together; the earlier linear formula must not be added to it again.

Here is the chain of exact reductions proving (3).

* [The shuffle transition](shuffle-transition.md), equation (10), is an all-size identity for the physical current \(p_S/S\). It follows from Neguţ's ordered Heisenberg pushforward with the fused Ext dressing, including all generic Jack skew configurations. The creation-vertex identity fixes its normalization for every \(S\).
* At fixed coefficient and fixed \(S\), the prescribed contours deform to descending scaled circles while retaining their bounded contact shifts. The \(S\) differentials and \(S-1\) chain denominators leave overall mass degree one. The first shape finite part therefore needs just the first profile jet and one differentiated chain edge. The remaining pair factors are \(1+O(u^{-2})\).
* The reflection derivative is first combined with the normalization into a covariance. Its leading hook/profile covariance is \(O(u^{-2})\), so the same pair corrections contribute only negative mass degree. This gives precisely the additive insertion \(\chi\).
* [The ordered-chain response](chain-response.md), equations (4) and (6), sums both surviving terms for every external size and proves normal convergence in a common bidisk in \((x,Q)\). It yields (3), without a length-dependent contour estimate.

These steps preserve the original connected trace. They do not identify an entrywise Ext quotient with an operator inverse or discard the zero-energy contacts.

## Complete same-edge response

Let \(\mathcal C_{ab,ab}^{\rm NS}(\zeta_1,\zeta_2;Q)\) be the signed connected covariance of the two four-profile ratios. It is the explicit thermal covariance from [the classical profile](classical-profile.md), expressed in intrinsic coordinates. Define

\[
\mathcal H_b(\Delta)=\frac1{\Delta^2}
-\frac1{(\Delta-b)^2}-\frac1{(\Delta+b)^2}.
\]

The contact-inclusive double-creation term was evaluated in [the same-edge response](same-edge-response.md), equation (11). Adding it to (3) gives the entire connected same-edge block:

\[
\boxed{
\begin{aligned}
\mathfrak R_{ab}(x,Q)
={}&-\operatorname{Res}_{\zeta=0}\chi_{ab}(\zeta;Q)f_{ab}(\zeta;x,Q)\\
&-\frac12\operatorname{Res}_{\zeta_1=0}\operatorname{Res}_{\zeta_2=0}
\left[
\mathcal C_{ab,ab}^{\rm NS}(\zeta_1,\zeta_2;Q)
+\frac{2}{\Delta^2}
-\frac1{(\Delta-b)^2}-\frac1{(\Delta+b)^2}
\right]f_{ab}(\zeta_1;x,Q)f_{ab}(\zeta_2;x,Q),
\end{aligned}
}
\tag{4}
\]

where \(\Delta=\zeta_1-\zeta_2\). The terms proportional to a single undifferentiated creation current have zero mass Laurent constant, as established in the original block-trace reduction. Formula (4) includes every background partition and every external size, including the disconnected configurations activated away from the Schur point.

## Assembly of the local response

Let \(R_0(q)\) denote the complete equal-partition connected sector of [the diagonal response](diagonal-response.md), equation (14), and let \(R_{\rm cross}(q)\) denote the complete connected sector with one ribbon on each distinct edge of [the two-edge response](two-edge-response.md), equation (2). Then

\[
\boxed{
R_3(q)=R_0(q)
+\mathfrak R_{1,2}(q^2,q^3)
+\mathfrak R_{2,1}(q,q^3)
+R_{\rm cross}(q).
}
\tag{5}
\]

To check the allocation directly, divide the full partition function by the equal-partition series and write its shape expansion as

\[
\frac{Z_3}{Z_{D0}}
=1+\delta(F_1+F_2)
+\delta^2(G_1+G_2+G_{12})+O(\delta^3).
\]

The two same-edge logarithms contribute \(G_i-F_i^2/2\). The remaining mixed term is \(G_{12}-F_1F_2\), which is exactly the connected subtraction already included in \(R_{\rm cross}\). The equal-partition logarithm supplies \(R_0\). The Maya-defect truncation proves that no other configurations contribute at order \(\delta^2\). Thus (5) neither omits nor repeats any first-response subtraction.

## Uniform convergence

Choose fixed small nested endpoint circles, excluding all nonzero shifted interaction poles. The classical profiles, their first dispersive responses, and the two types of covariance are uniformly holomorphic for \(|Q|\) small on these compact contours. Choose \(|x|\) small enough that \(|x\mathcal R_{ab}^{\rm NS}|<1\) there. The ordered-chain theorem proves a common bidisk and a bound \(C A^S B^N\) for the coefficient of \(x^S Q^N\) in (3). The double-creation formula has the same normal-convergence property. Hence (4) is jointly holomorphic in that bidisk.

Substituting \((x,Q)=(q^b,q^3)\), for \(b=1,2\), gives positive radius in \(q\). The earlier contour bounds for \(R_0\) and \(R_{\rm cross}\) also hold on a sufficiently small common disk. Equation (5) proves (1), and Cauchy's estimate yields constants \(C,A>0\) with

\[
|[q^n]R_3(q)|\le CA^n.
\tag{6}
\]

Exponentiation and the nonvanishing Euler product then prove the assertion about (2).

## Boundary

The theorem concerns the specialized rank-three connected finite part, not convergence of the entire equivariant partition function uniformly near the nonequivariant point. It supplies no analytic continuation beyond the proved disk and no modular transformation. In particular, the old quadratic identity for \(J\), the higher-prime-rank analytic problem, and the revised universal Vafa–Witten statement are not consequences of the contour bound alone.

The failed pure outer-contour candidate remains false: its omission of the background response is documented in [the quartic assembly](quartic-assembly.md), equation (9). Formula (3) includes that response through \(\chi\); it does not revive the rejected shortcut.
