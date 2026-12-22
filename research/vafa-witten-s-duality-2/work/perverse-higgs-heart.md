# Perverse heart and exceptional Higgs field

Date: 2026-11-15. Status: explicit categorical construction and exceptional-wall compatibility, awaiting independent review. These results do not yet identify the generalized virtual blowup operator.

## Result

The exceptional wall in the Kuhn–Tanaka construction has no additional Higgs-field parameters, even when the positive-rank factor has divisible charge. More precisely, let $p:Y\to X$ blow up a smooth point, let $C$ be the exceptional curve, and set $S=\mathcal O_C(-1)$. Suppose a coherent sheaf $E_0$ satisfies

$$
p_*E_0\text{ is torsion-free},
\qquad
\operatorname{Hom}_Y(E_0,\mathcal O_C(-2))=0.
\tag{1}
$$

Then every Higgs field on $E_0\oplus S^{\oplus j}$ has the form

$$
\boxed{\phi=\phi_0\oplus0.}
\tag{2}
$$

In particular, both mixed blocks vanish. Conditions (1) are part of the actual $0,1$ wall conditions, with stability of $p_*E_0$ weakened to torsion-freeness. No coprimality enters this assertion.

There is also a concrete ambient equivariant Calabi–Yau category: $V=\operatorname{Tot}K_Y$ is a small resolution of a threefold with one ordinary double point. Its relative perverse heart contains the zero-Higgs objects of the surface perverse construction. Thus the fact that $K_Y$ does not preserve the surface perverse heart is a failure of one naive presentation, not a categorical obstruction to constructing the wall in a threefold heart.

## Actual surface wall

Use [Kuhn–Tanaka, §3.1 and §4.1](source/kt-2107.08155v1/README.md), especially the source labels `propdefpervcoh`, `subsec:mstable`, and `def01stable3`. Their coherent sheaf $E$ is perverse precisely when

$$
\operatorname{Hom}_Y(E,\mathcal O_C(-1))=0;
$$

this also implies $R^1p_*E=0$. Their $m$-stability is obtained by applying this condition to $E(-mC)$. At the $0,1$ wall they impose

$$
R^1p_*E=0,\qquad p_*E\text{ stable},\qquad
\operatorname{Hom}_Y(E,\mathcal O_C(-2))=0.
\tag{3}
$$

The last condition says exactly that $E(-C)$ is a perverse coherent sheaf. Consequently, the coherent objects in the entire intermediate wall lie in the single heart $\operatorname{Per}_1(Y/X)=\operatorname{Per}_0(Y/X)\otimes\mathcal O_Y(C)$. Its exceptional wall object $S$ is unshifted in that heart. This is preferable to trying to impose both endpoint stabilities in different hearts at once.

## Canonical tensor changes the surface heart

Write $\operatorname{Per}_m=\operatorname{Per}_0\otimes\mathcal O_Y(mC)$. Since

$$
K_Y=p^*K_X\otimes\mathcal O_Y(C),
$$

canonical tensor takes $\operatorname{Per}_m$ to $\operatorname{Per}_{m+1}$, up to the pullback line bundle $p^*K_X$. It is not an exact endofunctor of a fixed surface heart.

There is already an explicit counterexample among line bundles. The sheaf $\mathcal O_Y$ is perverse, because $H^0(C,\mathcal O_C(-1))=0$, whereas

$$
\operatorname{Hom}_Y(K_Y,\mathcal O_C(-1))
\cong H^0(C,\mathcal O_C)\otimes K_X|_x^{-1}\ne0.
$$

Thus $K_Y$ is not perverse. Likewise, the perverse sheaf $\mathcal O_C(-m)$ is sent to the excluded boundary object $\mathcal O_C(-m-1)$.

Therefore one cannot simply declare a Higgs category for an exact endofunctor $-\otimes K_Y$ on $\operatorname{Per}_m$. The next construction supplies an ambient threefold heart directly.

## Small Calabi–Yau contraction

Let $\rho:V=\operatorname{Tot}K_Y\to Y$, and let $I_x$ be the ideal of the blown-up point. There is a natural morphism

$$
q:V\longrightarrow Z,
\qquad
Z=\operatorname{Spec}_X\left(\bigoplus_{n\ge0}K_X^{-n}\otimes I_x^n\right).
\tag{4}
$$

Indeed, $K_Y^{-n}=p^*K_X^{-n}\otimes\mathcal O_Y(-nC)$ and $p_*\mathcal O_Y(-nC)=I_x^n$. In local coordinates $u,v$ centered at $x$, with $K_X$ trivialized, the target is

$$
Z=\{ub-va=0\}\subset\mathbb A^4_{u,v,a,b}.
$$

The source has incidence coordinates

$$
(u,v)=\lambda(s,t),\qquad (a,b)=\mu(s,t),
\qquad [s:t]\in\mathbb P^1.
$$

It is the standard small resolution $\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-1)^{\oplus2})$. The unique exceptional curve is $C$, with normal bundle $\mathcal O_C(-1)^{\oplus2}$. The morphism is projective, and $Rq_*\mathcal O_V=\mathcal O_Z$. The canonical scaling action on $K_Y$ acts on this construction, so the contraction and its perverse heart are equivariant.

The ordinary perverse-heart construction therefore applies to $q$; see [Bridgeland, *Flops and derived categories*](https://arxiv.org/abs/math/0009053) and [Van den Bergh, *Three-dimensional flops and non-commutative rings*](https://arxiv.org/abs/math/0207170). A directly usable local relative tilting generator is

$$
P_V=\mathcal O_V\oplus\rho^*\mathcal O_Y(-C).
\tag{5}
$$

Near the exceptional curve, this restricts to $\mathcal O\oplus\mathcal O(1)$ on the resolved conifold. Higher self-Ext vanishes: after projection to $\mathbb P^1$, the relevant summands are $H^1(\mathbb P^1,\mathcal O(d+n))$ with $d\in\{-1,0,1\}$ and $n\ge0$. Generation follows from the generator $\mathcal O\oplus\mathcal O(1)$ on $\mathbb P^1$ and the affine bundle projection. Away from the exceptional curve, $q$ is an isomorphism. These local constructions give the relative heart as coherent modules over $q_*\mathcal E nd(P_V)$.

Let $j:Y\hookrightarrow V$ be the zero section and $j_0:X\hookrightarrow Z$ the zero-degree section. For $P_Y=\mathcal O_Y\oplus\mathcal O_Y(-C)$,

$$
Rq_*R\mathcal Hom_V(P_V,j_*E)
=j_{0*}Rp_*R\mathcal Hom_Y(P_Y,E).
\tag{6}
$$

The same relative generator defines the surface perverse heart. Hence (6) identifies its zero-section objects with the corresponding objects of the threefold perverse heart. Twisting by $\rho^*\mathcal O_Y(mC)$ supplies all adjacent hearts. In particular, the intermediate surface wall (3) is represented by zero-Higgs objects in one threefold heart, the twist with $m=1$.

This construction establishes an ambient heart. It does not by itself establish boundedness, properness, or the desired endpoint stability for all of its positive-rank Higgs objects.

## Exact exceptional Higgs vanishing

Since $K_Y|_C\cong\mathcal O_C(-1)$ up to the constant factor $K_X|_x$,

$$
\operatorname{Hom}_Y(S,S\otimes K_Y)
=H^0(C,\mathcal O_C(-1))=0.
$$

The two mixed blocks are

$$
\operatorname{Hom}_Y(E_0,S\otimes K_Y)
\cong\operatorname{Hom}_Y(E_0,\mathcal O_C(-2))=0,
$$

$$
\operatorname{Hom}_Y(S,E_0\otimes K_Y)
\cong\operatorname{Hom}_Y(\mathcal O_C,E_0)=0.
\tag{7}
$$

The final vanishing follows because a nonzero morphism from $\mathcal O_C$ would give a nonzero section supported at $x$ in $p_*E_0$, contradicting torsion-freeness. This proves (2). For the $m,m+1$ wall, tensor by $\mathcal O_Y(-mC)$ and replace $S$ with $S_m=\mathcal O_C(-m-1)$; Hom spaces of Higgs fields are unchanged by the simultaneous line-bundle twist.

The assertion includes multiple exceptional copies and is valid for a divisible positive-rank class. It also allows a nonzero $\phi_0$ on the full-rank summand. It consequently identifies the classical Higgs-field part of the exceptional split locus with that of $E_0$ alone.

The exceptional object is rigid in the threefold as well:

$$
\operatorname{Ext}_V^i(j_*S,j_*S)
=\begin{cases}\mathbb C,&i=0,3,\\0,&i=1,2.\end{cases}
$$

This follows directly from $N_{C/V}=\mathcal O_C(-1)^{\oplus2}$. Its higher dual term is still part of the symmetric obstruction theory. Thus absence of Higgs parameters is not a reason to discard the exceptional virtual normal contribution; that contribution is precisely what must produce the blowup multiplier.

## Opposite resolution and the base endpoint

The other small resolution has local charts

$$
(u,v,z):\quad a=uz,\ b=vz,
$$

$$
(a,b,y):\quad u=ay,\ v=by,
\qquad y=z^{-1}.
$$

The first chart is the original canonical bundle over the local base surface. Globally, this resolution $V^+$ can be constructed by compactifying $\operatorname{Tot}K_X$ to $\mathbb P_X(\mathcal O_X\oplus K_X)$, blowing up the point of the infinity section above $x$, and removing the strict transform of that section. Its canonical bundle is trivial: the canonical divisor of the compactification is minus twice the infinity section, and the discrepancy two of the point blowup cancels the exceptional contribution.

The resulting open embedding is

$$
\operatorname{Tot}K_X\hookrightarrow V^+.
$$

Its complement is an affine plane, not just one point. The original affine canonical fiber over $x$ closes to the flopped exceptional $\mathbb P^1$, whose new infinity point belongs to this affine plane. This is the geometric setting of Toda's [*Flops and the S-duality conjecture*](https://arxiv.org/abs/1311.7476v4), which gives a flop and local-canonical blowup formula for DT-type invariants; its numerical integration is not the virtual VW integration required here.

There is an exact useful endpoint statement: every compactly supported pure two-dimensional coherent sheaf on $V^+$ is supported in $\operatorname{Tot}K_X$.

To prove it, consider an irreducible two-dimensional component $T$ of its proper support. Away from $x$, every fiber of $T\to X$ is a proper closed subset of an affine line, hence finite. Thus $T$ dominates $X$ and is finite over $X\setminus\{x\}$. Multiplication by the canonical fiber coordinate has a monic characteristic polynomial there. Its coefficients are regular sections of powers of $K_X$: they are integral over the normal base ring, and their generic values lie in its fraction field. Hartogs extension across the codimension-two point extends all coefficients to $X$. The resulting monic spectral surface in $\operatorname{Tot}K_X$ is finite over $X$, hence proper and therefore closed in the separated variety $V^+$. It contains $T$ away from $x$, and so contains its closure. Thus $T$ misses the added affine plane. Purity excludes separate lower-dimensional support components there, proving the assertion.

Consequently, these pure two-dimensional sheaves are exactly ordinary torsion-free Higgs sheaves on $X$. This identifies a candidate base endpoint geometrically. It does not identify the stability path or its virtual integration with the generalized VW invariant.

One must not strengthen the support statement to all compact curves. A meromorphic spectral curve over a curve through $x$ can have a pole there and close at a nonzero point of the added affine plane. Such curve classes have positive degree on the original base, unlike the contracted exceptional class. A proposed wall stability must separate them from the exceptional factors; the pure two-dimensional endpoint argument does not remove them from the entire ambient category.

## Remaining compatibility

The exact facts established here are the threefold perverse-heart realization, the geometric base endpoint for pure two-dimensional sheaves, and the absence of exceptional self or mixed Higgs-field parameters under the actual KT wall conditions. The unproved step is a framing and stability construction on this category whose trace-reduced operational wall identity has the same exceptional operator as KT and whose endpoint is the full generalized horizontal pair operation. Additional positive-rank split loci still require the trace-cosection argument, and its compatibility with this construction must be established on the resulting master space.

## Divisible surface stability

[Yoshioka, arXiv:1411.4955v2](source/yoshioka-1411.4955v2/README.md) supplies stronger ordinary surface input than the coprime KT setup:

| Printed statement | Input supplied without coprimality |
| --- | --- |
| Proposition 2.6 | Large exceptional twist identifies perverse semistability with twisted Gieseker semistability for $H-qC$, $0<q\ll1$. |
| Proposition 2.9 | At $c_1C=0$, pullback identifies the semistable stack with the corresponding base stack. |
| §2.3, Definition 2.10 | Categorical-wall semistability is defined in one adjacent heart; its filtrations allow multiple positive-rank factors and exceptional factors. |
| Definition 2.17 and Proposition 2.18 | The wall coarse moduli is a Brill–Noether locus in base semistable moduli, with projective morphisms from both adjacent coarse moduli. |

In the paper's notation, the wall is $(\beta,C)=l-\tfrac12$, its common heart is $\mathfrak C^{l-1}$, and the exceptional factor is $S_l=\mathcal O_C(l-1)$. The wall generator satisfies $R\operatorname{Hom}(G,S_l)=0$, hence its twisted Hilbert polynomial is zero. This is a degenerate wall prescription. The exceptional-only chamber chain in the last part of §5.3 explicitly reinstates coprimality; it cannot be imported wholesale for divisible charge.

For the present notation $p:Y\to X$, a useful specialization is

$$
\beta=p^*K_X/2,
\qquad
\gamma:=\beta-K_Y/2=-C/2.
$$

Then $0<\gamma C=1/2<1$, and Proposition 2.9 identifies the zero-exceptional endpoint with **untwisted** base Gieseker semistability, including $(r,c_1,c_2)=(2,0,2n)$. Proposition 2.6 reaches $(-C/2)$-twisted Gieseker semistability on the blowup. At odd exceptional determinant and polarization $Np^*H-C$, the degree is odd, so slope coprimality removes the dependence on this rational twist. Thus both numerical endpoint types needed for the proposed comparison are available as ordinary surface moduli problems. The exceptional wall operations still change the charge; this does not identify an odd-exceptional endpoint directly with the base stack.

These results remove the absence of a divisible **surface** semistability construction as a possible obstruction. They do not prove that the framed master stacks are proper, nor that a perverse-Higgs stability has the same boundedness and endpoint properties. In particular, projectivity of an $S$-equivalence coarse space does not supply the required properness statement for a stack with positive-dimensional stabilizers. The exact next compatibility remains the extension of this stability and framing to the equivariant threefold category, with its trace-reduced obstruction theory and the full generalized pair operation.

The original [Nakajima–Yoshioka II source](source/ny-0806.0463v1/README.md) supplies the underlying no-coprimality construction: Lemma 2.8 gives base semistability with an exceptional tie-break, Theorem 2.9 gives projective coarse moduli in families, and Lemma 2.11 proves boundedness. Its §3 then reinstates coprimality for the subsequent wall argument.

There is a concrete remaining framing distinction. Pullback identifies the base section spaces exactly:

$$
R\Gamma(Y,p^*F\otimes p^*H^n)=R\Gamma(X,F\otimes H^n).
$$

However, $R\Gamma(C,\mathcal O_C(-1)\otimes p^*H^n)=0$, so these frames cannot detect the exceptional summand. The generator of the common first-wall heart is $P_1=\mathcal O_Y(C)\oplus\mathcal O_Y$, and $\operatorname{Hom}(P_1,S)\cong\mathbb C$. On the pullback endpoint its frame complex instead satisfies

$$
R\Gamma\bigl(Y,R\mathcal Hom(P_1,p^*F)\otimes p^*H^n\bigr)
\cong
R\Gamma\bigl(X,(F\otimes^{L}I_x)\otimes H^n\bigr)
\oplus R\Gamma(X,F\otimes H^n).
$$

Thus a common wall framing naturally includes point data. Framing independence or a compatible operational comparison must remove its effect before identifying the endpoint with the prescribed base pair invariant. This explicit discrepancy is present even though the unframed semistable endpoint is already identified by Proposition 2.9.
