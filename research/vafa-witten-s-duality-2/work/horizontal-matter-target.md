# Horizontal matter-response target

Date: 2026-11-15. Status: exact source identification and a new local target, awaiting independent review. The proposed rank-three adjoint quadratic does not by itself evaluate the matter insertion below.

## Actual rank-two input

The rank-two horizontal Hilbert-scheme series of Göttsche–Kool is defined directly by its total-Chern integrand in [the pinned source, lines 1697–1704](source/gk-1703.07196v4/main.tex#L1697). At a pair of partitions $(\lambda,\mu)$, let $W_{\lambda,\mu}$ be the weights of the framed rank-two tangent representation at Coulomb parameters $(-a,a)$, and let $v_\square$ be the tautological weights within each color. Its local partition function is

$$
\mathcal Z_{\rm hor}
=
\sum_{\lambda,\mu}q^{|\lambda|+|\mu|}
\prod_{\omega\in W_{\lambda,\mu}}\frac{1+\omega}{\omega}
\prod_{\square\in\lambda}(m-a+v_\square)
\prod_{\square\in\mu}(m+a+v_\square).
\tag{1}
$$

All weights retain the source's equivariant convention. In particular, the tautological weight at the first box is zero. Formula (1) is the unambiguous total-Chern definition, with one adjoint and one fundamental insertion.

The paper's [local comparison, lines 1705–1720](source/gk-1703.07196v4/main.tex#L1705) substitutes

$$
a=s+\frac{c-2a_1}{2},\qquad
m=s+\frac c2,\qquad M=0.
\tag{2}
$$

Its [compact toric expansion, lines 1748–1758](source/gk-1703.07196v4/main.tex#L1748) evaluates the required derivatives at $(a,m,M)=(s,s,0)$.

There is an additive-mass convention issue to resolve before applying an external Nekrasov theorem. The paper [defines its adjoint numerator](source/gk-1703.07196v4/main.tex#L1687) as $e(T_{M(n)}\otimes e^M)$ with additive equivariant parameter $M$. Literally setting this mass to zero gives $\prod\omega$ and cancels the localization denominator, whereas its actual horizontal integrand contains $\prod(1+\omega)$. Thus (1) corresponds to ordinary additive adjoint mass one. The printed $M=0$ can represent it only after a shift $M_{\rm shifted}=M_{\rm ordinary}-1$, a shift not made explicit in that appendix. In this note the required specialization is $(a,m,M_{\rm shifted})=(s,s,0)$ and is always defined by (1). No claim is made that literal ordinary mass zero computes the horizontal invariant.

## Seven precise responses

Put $\mathcal F=\log\mathcal Z_{\rm hor}$. The needed weak regularity statement is that $\epsilon_1\epsilon_2\mathcal F$ has an expansion

$$
\epsilon_1\epsilon_2\mathcal F
=
F_0+(\epsilon_1+\epsilon_2)H
+(\epsilon_1+\epsilon_2)^2G_1
+\epsilon_1\epsilon_2G_2
+O(\epsilon^3).
\tag{3}
$$

The source explicitly treats the analogous statement as a conjecture; see [lines 1723–1740](source/gk-1703.07196v4/main.tex#L1723). Its adjoint-plus-fundamental theory is not covered merely by citing the pure-gauge or adjoint-only Nekrasov evaluation.

Assuming (3), comparison with the proved seven-function universality gives the following exact response identities, evaluated at $a=m=s$:

$$
\begin{aligned}
\log A_1&=\tfrac12F_{0,aa},\\
\log A_2&=-\tfrac12(F_{0,aa}+F_{0,am}),\\
\log A_3&=\tfrac18(F_{0,aa}+2F_{0,am}+F_{0,mm}),\\
\log A_4&=-H_a,\\
\log A_5&=\tfrac12(H_a+H_m),\\
\log A_6&=G_1-G_2,\\
\log A_7&=12G_2.
\end{aligned}
\tag{4}
$$

Here $A_1,\ldots,A_7$ multiply respectively $a_1^2,a_1c,c^2,a_1K,cK,K^2,\chi$. These formulas follow by expanding [the source's equation at lines 1751–1755](source/gk-1703.07196v4/main.tex#L1751) and using $c_2(X)=12\chi-K^2$. They specify all the local responses needed, rather than requesting an unrestricted two-mass partition-function evaluation.

An all-order proof should therefore establish (3) for the actual series (1), determine the seven responses (4), and evaluate their one-variable Mochizuki residue into the rank-two dual-theta coefficient formula. A closed adjoint-only ratio supplies none of the fundamental-mass derivatives automatically.

## First-box release and its insertion

Set

$$
\delta=m-a,\qquad \sigma=m+a.
$$

At $\delta=0$, the fundamental factor of every nonempty $\lambda$ contains its first-box factor $\delta$. For generic equivariant parameters, the undeformed local sum therefore forces $\lambda=\varnothing$. This recovers the exact empty-color simplification already used in the compact toric calculation.

For $\lambda\ne\varnothing$, write its remaining tautological weights as $v_1,\ldots,v_{|\lambda|-1}$. The fundamental factor has the exact derivatives

$$
\left.\partial_\delta
\left[\delta\prod_j(\delta+v_j)\right]\right|_{\delta=0}
=\prod_jv_j,
$$

$$
\left.\partial_\delta^2
\left[\delta\prod_j(\delta+v_j)\right]\right|_{\delta=0}
=
2\left(\prod_jv_j\right)\sum_jv_j^{-1}.
\tag{5}
$$

Thus the next marked-profile identity has concrete inserted observables: the first derivative releases the previously forbidden color with weight $\prod_jv_j$, and the second inserts its reciprocal-content sum. Connected derivatives are taken after summing, through $\log\mathcal Z_{\rm hor}$.

At fixed $\sigma$, changing $\delta$ also changes $a=(\sigma-\delta)/2$, so the second derivative includes the framing derivative of the adjoint tangent factor. This term must be retained; (5) is the fundamental part, not the whole response. The corresponding mixed derivatives and the quadratic equivariant terms in (3) are the other components of the target (4). These are natural candidates for the existing marked-profile and qq-character machinery.

## Rank-three distinction and transfer

The proven rank-three horizontal calculation has eleven auxiliary series

$$
A_1(s_1,s_2,q),\ldots,A_{11}(s_1,s_2,q)
$$

and an iterated two-variable residue. Its numerical exponents are

$$
a_1^2,\ a_1a_2,\ a_2^2,\ a_2a_3,\ a_3^2,\ a_1a_3,\
a_1K,\ a_2K,\ a_3K,\ K^2,\ \chi.
$$

The exact references are [Göttsche–Kool, arXiv:1808.03245v3, Theorem 2.2, equation (13), and Proposition 2.6](https://arxiv.org/html/1808.03245v3#S2.SS2). These functions are not the four small horizontal functions $D_0,D_{11},D_{22},D_{12}$ predicted by the modular formula. Evaluating the two-variable residue into that small structure remains a new theorem.

An all-rank generalized horizontal blowup identity would remove the separate divisible-charge problem once the stable coefficient formula is proved: on a one-point blowup, the determinant $\pi^*c+e$ pairs coprimely with $rL\pi^*H-e$, and the nonzero theta/eta multiplier can be divided out. It does not evaluate (1), the responses (4), or the rank-three iterated residue. The seven/eleven toric series are auxiliary integrals, so a positive-$p_g$ operational VW theorem cannot be applied to them without an additional identification.
