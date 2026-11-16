# Outer commutator contact discrepancy

Date: 2026-11-15. Status: exact all-size contact decomposition, awaiting independent review. The discrepancy is specified below; its complete normalized NO expectation has not been evaluated here.

## Result

The unrestricted nested contour with interaction

\[
\frac{\Gamma_{L,M}(0;d)^2-\Gamma_{L,M}(0;d)}
{2\Gamma_{L,M}(bu;d)\Gamma_{L,M}(-bu;d)}
\tag{1}
\]

has two kinds of extra contact after its genuine four-distinct-endpoint residues are removed:

* Legal final-ribbon fusion, with the exact cut sum (7).
* Blocked fusion, with the exact quadratic occupation insertion (9). These contacts have no legal final partition and cannot be included in the one-ribbon commutator coefficient.

The blocked term is absent from the simple \(\Gamma(0)\) creation-square kernel. Its presence for the double-pole kernel is why the unrestricted contour cannot be identified with the exact outer commutator merely by assembling legal final ribbons.

## Convention

Fix \(a+b=3\), and set

\[
P_{S,\lambda}(z)=\prod_{j=0}^{S-1}Y_\lambda(z-j),
\qquad
g_S(z)=\frac{P_{S,\lambda}(z-bu)P_{S,\lambda}(z+3u)}
{P_{S,\lambda}(z)P_{S,\lambda}(z+au)},
\]

\[
c_S(u)=\frac{1-S^2/(b^2u^2)}{S^2}.
\tag{2}
\]

Write \(n_x=\mathbf1_{x\in M(\lambda)}\), and

\[
\Gamma_{L,M}(t;d)=
\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)},
\qquad S=L+M.
\]

The fixed-length nested integrand considered here is

\[
c_Lc_M g_L(z_1)g_M(z_2)
\frac{\Gamma(0;z_2-z_1)^2-\Gamma(0;z_2-z_1)}
{2\Gamma(bu;z_2-z_1)\Gamma(-bu;z_2-z_1)}\,dz_1dz_2.
\tag{3}
\]

The first endpoint residues select original legal additions. The second contour is outside the first and includes the two fusion divisors \(z_2=z_1-L\) and \(z_2=z_1+M\). All nonzero color-shifted poles remain outside. This is the coefficientwise contour convention used in [the double-ribbon note](double-ribbon-kernel.md).

## Local fused residue

Define the symmetric scalar

\[
\begin{aligned}
\kappa_{L,M}(u)={}&
\frac{2S}{b^2u^2-S^2}
-\frac{2L}{b^2u^2-L^2}
-\frac{2M}{b^2u^2-M^2}\\
&-\frac{S}{LM}+\frac2S.
\end{aligned}
\tag{4}
\]

At \(d=-L\), the local expansion of \(\Gamma(0;d)\) has residue \(-LM/S\) and constant term \(1-LM/S^2\). At \(d=M\), its residue has the opposite sign and its constant term is the same. Moreover,

\[
\left.\frac{c_Lc_M}{\Gamma(bu;d)\Gamma(-bu;d)}\right|_{d=-L,M}
=\frac{S^2}{L^2M^2}c_S.
\]

The logarithmic derivative of this last prefactor at \(d=-L\) is

\[
\frac{2S}{b^2u^2-S^2}
-\frac{2L}{b^2u^2-L^2}
-\frac{2M}{b^2u^2-M^2},
\]

and at \(d=M\) its negative. Since
\(P_L(z)P_M(z-L)=P_S(z)\), and hence \(g_L(z)g_M(z-L)=g_S(z)\), the two local fused residues are

\[
\frac12c_Sg_S(z)
\left(\partial_z\log g_M(z-L)+\kappa_{L,M}\right),
\tag{5a}
\]

\[
\frac12c_Sg_S(z)
\left(\partial_z\log g_M(z)-\kappa_{L,M}\right).
\tag{5b}
\]

In (5a), \(z=z_1\) is the final ribbon's source coordinate. In (5b), \(z=z_1+M\). These formulas describe the contact residue, but the subsequent source residue still carries the original first-move legality condition. Reversing this order can add residues that were not present in the nested prescription.

## Legal final ribbon

Fix an original legal final move \(p\to p+S\), so \(n_p=1\), \(n_{p+S}=0\), and let \(z_0=-p\). For each cut \(1\le k<S\):

* If \(n_{p+k}=0\), the legal contact first moves \(p\to p+k\), then the created particle to \(p+S\). Its contribution is the source residue of (5a) with \(L=k,M=S-k\).
* If \(n_{p+k}=1\), the legal contact first moves that particle to \(p+S\), then fills its vacated position from \(p\). Its contribution is the source residue of (5b) with \(L=S-k,M=k\).

Put \(h=\sum_{k=1}^{S-1}n_{p+k}\). Since \(g_S=g_kg_{S-k}(z-k)\), the full legal-contact sum at this source is initially

\[
\begin{aligned}
\frac12c_S\operatorname{Res}_{z=z_0}g_S(z)
\Bigg[&(S-1-h)\partial_z\log g_S(z)\\
&+\sum_{k=1}^{S-1}(2n_{p+k}-1)
\left(\partial_z\log g_k(z)-\kappa_{k,S-k}\right)\Bigg].
\end{aligned}
\tag{6}
\]

The first term is a constant multiple of \(g'_S\), whose residue at this fixed source is zero. Therefore

\[
\boxed{
\mathcal C_{\lambda,S}^{\rm legal}(u)
=\frac{c_S}{2}
\sum_{\substack{p\in M(\lambda)\\p+S\notin M(\lambda)}}
\operatorname{Res}_{z=-p}g_S(z)
\sum_{k=1}^{S-1}(2n_{p+k}-1)
\left(\partial_z\log g_k(z)-\kappa_{k,S-k}(u)\right).
}
\tag{7}
\]

The residue in (7) applies to the entire product, including the logarithmic derivative. It cannot be replaced by the value of that derivative when \(g_k\) has a pole at the same source.

This is a local total-derivative simplification after every legal intermediate cut has been accounted for. It does not discard the blocked contacts below and does not identify a contour-order difference with a sum of created contacts.

## Blocked fusion

Suppose the first move \(p\to p+L\) is legal but \(p+S\) is already occupied. The would-be second move of the created particle is blocked. At the contact, \(g_M\) has a simple zero. This zero kills the simple \(\Gamma(0)\) contribution, but a double pole from \(\Gamma(0)^2\) leaves a residue.

Write local coordinates \(z_1=-p+x\), \(z_2=-p-L+y\). Then

\[
g_L\sim\frac{\alpha}{x},
\qquad g_M\sim\beta y,
\qquad
\Gamma(0)\sim-\frac{LM}{S(y-x)}.
\]

Take the first residue in \(x\), then the contact residue in \(y\). The surviving contribution is

\[
\frac12c_Sg_S(-p).
\tag{8}
\]

Here \(g_S\) is regular at \(-p\), since both endpoints are occupied. The relation \(\alpha\beta=g_S(-p)\) follows from the fused product identity. The same local computation applies when both final endpoints are holes and the intermediate position is occupied: the first move is from the intermediate particle to the final target, while the attempted second source is absent.

Thus all blocked contacts are

\[
\boxed{
\mathcal C_{\lambda,S}^{\rm blocked}(u)
=\frac{c_S}{2}\sum_{p\in\mathbb Z}B_{p,S}(\lambda)g_S(-p),
}
\tag{9}
\]

where

\[
\begin{aligned}
B_{p,S}={}&n_pn_{p+S}\sum_{k=1}^{S-1}(1-n_{p+k})\\
&+(1-n_p)(1-n_{p+S})\sum_{k=1}^{S-1}n_{p+k}.
\end{aligned}
\tag{10}
\]

The sum is finite for a finite-energy Maya configuration. Although (10) appears cubic, its cubic terms cancel:

\[
\boxed{
B_{p,S}=\sum_{k=1}^{S-1}
\left(n_pn_{p+S}+n_{p+k}-n_pn_{p+k}-n_{p+S}n_{p+k}\right).
}
\tag{11}
\]

Equivalently it is half the sum of
\((n_p-n_{p+k})^2+(n_{p+k}-n_{p+S})^2-(n_p-n_{p+S})^2\).
It vanishes for unequal endpoint occupations, so the values of \(g_S\) in (9) are always taken at regular points. This is a quadratic density insertion, rather than an unspecified higher correlation.

The separate [blocked-contact calculation](blocked-contact.md) records the local proof and a nonzero Laurent-constant example. Thus this term cannot be omitted on the assumption that every fused contact either produces a legal ribbon or vanishes.

## Exact discrepancy

Let \(\mathcal N_\lambda^{a,b}(q,u)\) be the unrestricted nested sum of (3), including \(q^{b(L+M)}\), and let \(\mathcal D_\lambda^{a,b}\) be the same sum restricted to original legal moves with four distinct endpoints. The contact classification proves

\[
\boxed{
\mathcal N_\lambda^{a,b}-\mathcal D_\lambda^{a,b}
=\sum_{S\ge2}q^{bS}
\left(\mathcal C_{\lambda,S}^{\rm legal}
+\mathcal C_{\lambda,S}^{\rm blocked}\right).
}
\tag{12}
\]

For comparison, the exact one-transfer matrix coefficient of the outer commutator is given in [the quartic note](quartic-commutator.md). Its dressed contribution to \(\operatorname{Tr}(q^{aN}H_0q^{bN}[\Omega,C])/Z_0\), before the outer minus sign, is

\[
-\sum_{S\ge1}q^{bS}
\sum_{\text{legal }p}S\,c_\lambda(p,S)K_{ab}(\lambda,\lambda+(p\to p+S);u),
\tag{13}
\]

\[
c_\lambda(p,S)
=-\frac{A''(0)}{4S A'(0)}
+\frac{h+1/2}{S^2}-\frac1{2S},
\qquad A(t)=P_{S,\lambda}(t-p).
\]

Consequently (12) must be removed from an unrestricted-contour representation, and (13) inserted, when its four-distinct part is matched to the genuine quartic channel. The Dirac-sea term in (13) is retained exactly; it is not generated by treating every contact as a legal fusion.

Equations (7), (9) and (13) specify the entire contact discrepancy. The shifted profile derivatives in (7) and the quadratic density observable (11) remain to be averaged or combined with the other connection terms. No vanishing of these quantities or completion of the outer trace is asserted here.

The statement in the direct same-edge discussion that all created contacts have final Maya distance one should therefore be read more narrowly: legal fusion has that final distance, while the unrestricted double-pole contour also has blocked fusion. Its prescription to subtract all created contacts remains valid, and its genuine two-transfer and Ext-cocycle formulas are unaffected.
