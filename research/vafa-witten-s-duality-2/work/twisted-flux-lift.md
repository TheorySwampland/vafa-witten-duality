# Twisted determinant and exceptional flux

Date: 2026-11-15. Status: exact flux and exceptional-charge bookkeeping for the proposed twisted blowup construction, awaiting independent review. No global twisted blowup theorem is inferred solely from local splitting.

## One category for every exceptional flux

Let $p:Y\to X$ blow up a point, with exceptional class $C$, and let $w\in H^2(X,\mu_r)$ have Brauer image $\alpha$. Fix a degree-$r$ reference Azumaya algebra for $w$, pull it back to $Y$, and work in its single Brauer-twisted category. On the corresponding reference gerbe, rank-$r$ sheaves with determinant $\mathcal O_Y(kC)$ represent the flux

$$
\boxed{p^*w+k[C]\in H^2(Y,\mu_r).}
\tag{1}
$$

This gives a model for all exceptional fluxes without replacing the pulled-back Azumaya algebra at every wall. It is essential to distinguish the Brauer class, which stays $p^*\alpha$, from its $\mu_r$ lift, which changes with $k$.

The sign in (1) is fixed by the source's Chern-character convention. [BGJK, Definition `def:chern-character`](../input/arxiv-2308.02288v2/source/main.tex), uses

$$
\operatorname{ch}_{\mathcal A}^{\xi}(F)
=e^{\xi/r}\operatorname{ch}_{\mathcal A}(F),
$$

where $[\xi]=w(\mathcal A)$. [Jiang–Kool, Proposition `integrality` and its proof](../input/arxiv-2006.10368v2/source/main.tex), proves that the integral first Chern class $D$ of this expression reduces to the object's Stiefel–Whitney class. At rank $r$,

$$
D=\xi+c_1^{\mathrm{tw}}(F).
$$

Thus $c_1^{\mathrm{tw}}(F)=kC$ gives exactly (1). This is also consistent with the explicit source calibration $w(\mathbb P(E^\vee))=[c_1(E)]$ in the split case.

## Reference change preserves the target grading

There is a global comparison with the target's zero-twisted-first-Chern convention. Choose a locally free rank-$r$ twisted reference sheaf $R$ in the fixed category with

$$
\det R=\mathcal O_Y(kC).
$$

Such a reference exists: the period-index existence theorem supplies a degree-$r$ Azumaya algebra with Stiefel–Whitney class $p^*w+kC$. Its Brauer class is $p^*\alpha$, so Morita equivalence supplies a locally free twisted reference in the original category. Its first Chern class differs from $kC$ by $r\gamma$; tensoring by the corresponding ordinary line bundle removes that difference. The integral Lefschetz theorem applies because the difference is algebraic. These are the same degree-$r$ existence and Morita inputs used in the authoritative BGJK definition.

Use $R$ as the new reference. The surface identity

$$
\frac{\operatorname{ch}(R)^\vee}
{\sqrt{\operatorname{ch}(\mathcal E nd R)}}
=e^{-c_1(R)/r}
$$

shows that the normalized Chern character transforms by

$$
\operatorname{ch}_{\mathrm{new}}(F)
=e^{-kC/r}\operatorname{ch}_{\mathrm{old}}(F).
\tag{2}
$$

In particular, determinant $kC$ becomes zero twisted first Chern class. If $\xi_{\mathrm{new}}=p^*\xi+kC$, then

$$
e^{\xi_{\mathrm{new}}/r}\operatorname{ch}_{\mathrm{new}}(F)
=e^{p^*\xi/r}\operatorname{ch}_{\mathrm{old}}(F).
\tag{3}
$$

Thus the integral Chern character, discriminant, virtual dimension and normalized $q$-exponent are preserved exactly. Morita equivalence also identifies the derived endomorphism complex and its trace reduction. Formula (3), rather than an uncalibrated root-gerbe sign, is the appropriate way to identify the wall problem with the sector in the task.

Root-gerbe notation expresses the same determinant normalization on a common cover. If $L=\mathcal O_Y(kC)$ and $T$ is the tautological line on the gerbe of $r$th roots of $L$, then

$$
\det(F\otimes T^{-1})=\det F\otimes L^{-1}=\mathcal O.
$$

This tensor operation takes place on the fiber product with that root gerbe. It does not assert that $T$ exists on $Y$, or that there is a global rank-one $p^*\alpha$-twisted sheaf. Descending it uses the appropriate contracted band. The source's flux label is determined by (1)–(3); reversing a root-gerbe band must not be silently combined with the same sign for the Kummer lift. The fixed-category model avoids this convention issue altogether.

## Exceptional simple and its determinant

The pulled-back reference gerbe is neutral along $C$, since it is pulled back from the point $x$. Choose a neutralization there, with weight-one line $\ell$ satisfying $\ell^{\otimes r}\cong\mathcal O_C$. The exceptional simple at the $m,m+1$ wall is

$$
S_m=\ell\otimes\mathcal O_C(-m-1).
$$

Its reduced curve multiplicity is one. Under the degree-$r$ Azumaya equivalence its ordinary $\mathcal O_C$-rank is $r$, while a positive twisted-rank-$r$ sheaf corresponds to an ordinary rank-$r^2$ Azumaya module. Neither of these ordinary module ranks replaces the twisted rank in the exceptional operator.

In the fixed reference convention,

$$
\operatorname{ch}^{\mathrm{tw}}(S_m)
=\left(0,C,-m-\tfrac12\right),
\qquad \det S_m\cong\mathcal O_Y(C).
\tag{4}
$$

The determinant is untwisted because $S_m$ has virtual rank zero. An exact sequence with quotient $S_m$ therefore changes the positive factor's determinant by $+C$, precisely the increment in (1). The local neutralization is sufficient for this calculation; it does not extend to a neutralization of the Brauer class on all of $Y$.

## Mixed Euler form and theta label

Let $F$ have twisted rank $r$. Local Morita equivalence along $C$ reduces the mixed Ext calculation to the ordinary rank-$r$ calculation, and surface Riemann–Roch gives

$$
\chi_Y(F,S_m)=-rm-c_1^{\mathrm{tw}}(F)C,
$$

$$
\chi_Y(S_m,F)=-rm-r-c_1^{\mathrm{tw}}(F)C.
$$

Hence, in $\operatorname{Tot}K_Y$,

$$
\boxed{\chi(F,S_m)=r,\qquad\chi(S_m,F)=-r.}
\tag{5}
$$

There is no additional factor of $r$ from the Azumaya presentation. The local field and extension operator is consequently normalized by the same twisted rank as in the untwisted problem.

Finally, a local splitting with integer exceptional coefficients $m_1,\ldots,m_r$ and total determinant $kC$ has $\sum_i m_i=k$. Its discriminant contribution is

$$
\frac12\sum_{i=1}^r m_i^2-\frac{k^2}{2r}
=\frac12\sum_{i=1}^r\left(m_i-\frac{k}{r}\right)^2.
$$

This is the $A_{r-1}$ coset labelled by $k$. After the standard vacuum normalization, the local candidate multiplier is therefore

$$
\frac{\Theta_{A_{r-1},k}}{\eta^r}.
$$

The unrefined theta function also satisfies $\Theta_{A_{r-1},k}=\Theta_{A_{r-1},-k}$, but this symmetry is not used to determine the flux sign in (1). The global wall identity, properness and trace-compatible operational comparison are separate inputs treated in [the twisted blowup note](twisted-blowup-wall.md).
