# Projective full-flag and master construction

Date: 2026-11-15. Status: new proof of the full-flag Hilbert–Mumford identification and the corresponding fixed-locus properness, awaiting independent review. It concerns the specified common-heart exceptional walls. It does not by itself identify the entire blowup wall word or claim the final blowup identity.

## Scope and input

Fix one adjacent exceptional wall and a finite decomposition-closed set of charges. Work in the common perverse module heart, with corner idempotent $e_0$, exceptional simple $S$, and relative generator

$$
P_0=\mathcal O_Y,\qquad P_1=\mathcal O_Y(C).
$$

The coarse stability is the one in [the operational wall note](operational-blowup-wall.md): a positive module $M$ is semistable exactly when $F=e_0M$ is Gieseker semistable. Exceptional modules have the same coarse phase at the wall. The [nilpotence theorem](perverse-nilpotence.md) provides one finite coherent algebra $\mathcal A_M$ over a projective nilpotent scheme containing every required torus-fixed object. The larger elliptic-family discriminant input is available in [the big-nef bound](big-nef-higgs-bound.md).

The required numerical functions are those of [the saturation note](hm-saturation.md):

$$
p_\beta(t)=\chi(P_0,E_\beta(tH)),\qquad
h_\beta(t)=2p_\beta(t)+d_\beta,
\qquad d_\beta=-c_1(\beta)C-r_\beta.
$$

Fix the target $\alpha$. Choose the framing twist $n$ uniformly for all coarse-semistable completions and all their equal-phase factors, and put

$$
a_0=p_\alpha(n),\quad a_1=a_0+d_\alpha,
\quad R=a_0+a_1.
$$

This uniform choice does not presume the desired flag stability. Indeed, the corner sheaves form a bounded family. For $U=\mathcal A_Me_0\otimes F$, the kernel and cokernel of $U\to M$ are sums of $S$. The kernel multiplicity is bounded by $\dim\operatorname{Hom}(S,U)$, and the fixed class then bounds the cokernel multiplicity. Quotients of the bounded family $U$ and extensions by these bounded exceptional sums are bounded. The same argument applies to the finite set of corner Jordan–Hölder types and equal-phase completion factors. Hence one can choose $n$ before introducing flags, so their framing functors are exact and generated throughout.

## Projective parameter and corner frame

Set $V_i=\mathbb C^{a_i}$ and $V=V_0\oplus V_1$. Use the projective fine small-parameter pair moduli with coherent source

$$
e_0\bigl(P_0(-nH)\otimes V_0\oplus P_1(-nH)\otimes V_1\bigr).
$$

Its target is the corner sheaf $F$. The arbitrary coherent-source theorem and its applicability on the nonreduced projective support are proved in [the pair-source note](pushout-pair-source.md). Over that base, apply the [pushout module Quot construction](pushout-wall.md), and then take the full flag variety of $V$. Denote the resulting projective parameter by $X$. Its points carry $M$, the source maps

$$
\sigma_i:V_i\longrightarrow\operatorname{Fr}_i(M),
$$

and a full flag $V^{\bullet}$ in $V$. The corner is exactly $F$ in families. All modules represented here are coarse-semistable, by the corner criterion.

The basis group is

$$
G=\mathrm{GL}(V_0)\times\mathrm{GL}(V_1).
$$

The [coarse frame theorem](coarse-frame-line.md) supplies an ample linearized line $L_0$ on the pair base whose semistable locus is exactly

$$
\sigma_0:V_0\xrightarrow{\sim}H^0(F(n)).
\tag{1}
$$

We use its pullback to $X$. Its construction is explicit: if $D_n=\det p_*F(n)$ and $\pi$ forgets the pair, then

$$
L_0=\pi^*A^N\otimes D_n\otimes\det(V_0)^{-1}
$$

is ample for $N\gg0$. The determinant of $\sigma_0$ gives the invariant section detecting (1). The scalar subgroup acting on a nonzero kernel of $\sigma_0$ fixes the pair but has nonzero line weight, excluding every deficient frame.

Here and below, a nonnegative Hilbert–Mumford weight is the semistability convention.

## Zero coarse weight is the required actual filtration

Let a one-parameter subgroup have zero $L_0$ weight at a point satisfying (1). Its limit in the projective pair base again satisfies (1). This can be seen directly: multiply $\det\sigma_0$ by an invariant section of the base ample factor nonzero at the fixed coarse sheaf-moduli point. Along the equivariant affine-line orbit family this is an invariant nonzero section. Weight zero at the central fiber prevents it from acquiring a zero there.

The universal corner family along this orbit is a flat equivariant Rees family. The group acts trivially on the contraction base, so the central fiber decomposes into its weight subsheaves. That fiber is Gieseker semistable and pure; therefore every nonzero weight summand has the same reduced Hilbert polynomial. Moreover (1) is equivariant at the central fiber. Exactness of sufficiently large global sections identifies each source weight step with the full section space of the corresponding corner filtration term.

Thus, for every step of a zero-coarse-weight filtration, its generated module class $\beta$ satisfies

$$
p_\beta=u_\beta p_\alpha,
\qquad w_0=u_\beta a_0.
\tag{2}
$$

This is the needed Jordan–Hölder statement. It is obtained from the actual universal corner family and its frame, rather than from an arbitrary subrepresentation of a section-space quiver.

The module family is also a Rees family of actual $\mathcal A_M$-submodule images. At a zero-coarse-weight step, the corner term is generated by its full $V_0$ section subspace. Hence the induced part $\mathcal A_Me_0F_\beta$ in the pushout is already generated by that subspace. The module term is therefore generated by the two source weight subspaces $W_0,W_1$. Tensor products and the pushout are right exact and equivariant, so this assertion is unaffected by nonflatness of the inducing coherent source.

## The second frame and saturation

Choose $\ell\gg n$ uniformly for the module Quot family. Its relative Plücker line is

$$
D_\ell=\det p_*(M_0(\ell)\oplus M_1(\ell)).
$$

It is relatively ample: the algebra-module Quot scheme is closed in ordinary coherent-sheaf Quot, whose sufficiently large determinant line is relatively very ample. Define

$$
\chi_{\rm exc}(w_0,w_1)=w_1-\frac{a_1}{a_0}w_0,
\qquad C_{n,\ell}=2(p_\alpha(n)-p_\alpha(\ell)).
$$

After clearing denominators, the linearized line

$$
L_{m sat}
=D_\ell^R\otimes\det(V_0\oplus V_1)^{-h_\alpha(\ell)}
\otimes\chi_{\rm exc}^{-C_{n,\ell}}
\tag{3}
$$

is relatively ample. The last two factors are characters and do not change its underlying line bundle.

First, this line removes a deficient second frame. If $K=\ker\sigma_1$ has dimension $k>0$, scale $K$ and fix its complement. The pair base and module images are unchanged, so the coarse weight is zero and the generated module term is zero. Formula (3) has weight

$$
-k\bigl(h_\alpha(\ell)+C_{n,\ell}\bigr)=-Rk.
\tag{4}
$$

A sufficiently large power of $L_{m sat}$ dominates the bounded flag and auxiliary-character weights on this subgroup. Thus every final semistable point has $\ker\sigma_1=0$. Uniform regularity gives $\dim\operatorname{Fr}_1(M)=a_1$, so $\sigma_1$ is an isomorphism. Both vertex frames are now genuine bases.

Consider next a zero-coarse-weight filtration of such a point. Let $\beta$ be its actual module image. Since the source frame is injective,

$$
b=u_\beta a_0+d_\beta-w_1\ge0.
$$

The exact calculation in [the saturation note](hm-saturation.md) gives

$$
\mu_{L_{m sat}}=Rb
\tag{5}
$$

for this step. Replace its second source subspace by the full $\operatorname{Fr}_1(E_\beta)$. The submodule image is unchanged, by generation and exactness. Doing this at every step gives a nested saturated filtration. Its $L_{m sat}$ weight is zero.

For a filtration with positive successive weight gaps $c_j$, the original corrected weight is $R\sum_jc_jb_j$. Every fixed auxiliary character changes by at most a constant times $\sum_jc_jb_j$. The same holds for flag determinants because each flag intersection dimension changes by at most $b_j$. Consequently a sufficiently large saturation exponent makes every nonsaturated filtration have strictly larger total weight than its saturation. Every destabilizing filtration can be replaced by a saturated one.

## Exact auxiliary weight and central scalar

At $x=0$ KLT's full-flag stability is

$$
\left(\tau(\beta),
\frac{s\lambda(\beta)+\sum_i\mu_if_i}{r_{\rm aux}(\beta)}\right),
\qquad r_{\rm aux}(\beta)=h_\beta(n).
$$

The $\mu_i$ are positive and chosen with the generic separation specified in KLT. Since they are positive, the most destabilizing flag on a given subobject is its intersection flag. On coarse factors, $\lambda$ is a scalar multiple of $\chi_{\rm exc}$, as shown by equation (5) of [the saturation note](hm-saturation.md). Normalize $\lambda(\alpha)=0$; subtracting a constant multiple of $r_{\rm aux}$ makes this normalization without changing comparisons.

Put $T=\sum_i\mu_i\dim V^i$. The auxiliary line is the product of

$$
\bigotimes_i\det(V^i)^{-R\mu_i},
\qquad
\det(V_0\oplus V_1)^T,
$$

and the centered exceptional character realizing $-Rs\lambda$. Its weight on a saturated step is exactly

$$
-\left[R\left(s\lambda(\beta)+\sum_i\mu_if_i\right)
-r_{\rm aux}(\beta)T\right].
\tag{6}
$$

Thus nonnegative weight is precisely the KLT subobject inequality. The flag factors are positive Plücker powers; the other factors are characters.

All linearizations are trivial on the common central scalar. For $L_0$, the scalar weight of $D_n$ cancels that of $\det V_0$. In (3), $R h_\alpha(\ell)$ cancels the total determinant character and $\chi_{\rm exc}(a_0,a_1)=0$. In (6), the total flag scalar weight $-RT$ is canceled by the total-basis character $RT$. Hence the construction respects scalar rigidification; imposing an orientation leaves only the usual finite central subgroup.

Take sufficiently separated positive integral powers

$$
L_0^{N_0}\otimes L_{m sat}^{N_1}\otimes L_{m aux},
\qquad N_0\gg N_1\gg1.
\tag{7}
$$

There is one uniform choice for the finite set of needed rational auxiliary parameters. To see the dominance statement precisely, use a common equivariant projective embedding for these finitely many linearized lines, replacing them by differences of very ample lines if necessary. Their torus numerical functions are linear on a finite common rational polyhedral fan, with finitely many point states. It suffices to compare the primitive extremal rays of those cones. Choose $N_1$ larger than the finite saturation-defect ratios above, and then $N_0$ larger than every remaining ratio on rays of nonzero coarse weight. The resulting lexicographic comparison is uniform. No assertion about arbitrary unbounded section-space dimension vectors enters this choice.

The underlying line (7) is ample: $L_0$ is ample on the base, $L_{m sat}$ is relatively ample on module Quot, and the positive Plücker factors are ample on flags. Thus its GIT quotient is projective. The preceding steps identify its semistable locus with the actual KLT full-flag locus. At generic parameters semistability equals stability, as in KLT, so this is its proper stable moduli space rather than an unrelated compactification.

## The actual KLT master node

The master in [KLT's full-flag construction](source/klt-2512.23012v1/wall_crossing.tex), proof of `wc:prop:horizontal-wc`, adds a one-dimensional node $V_*$. Its arrows are

$$
V^a\xrightarrow{u}V_*,\qquad
V^b\xrightarrow{v}V_*,\qquad
v|_{V^{b-1}}=0,
$$

where $V^a$ is the first nonzero flag step and $V^b/V^{b-1}$ is the first step assigned to the other wall factor. Both source spaces after this relation are lines. The new coefficient is $-\epsilon$, with $\epsilon>0$ sufficiently small.

Choose $\epsilon$ smaller than every positive flag coefficient as well as satisfying KLT's simple-wall bound. A kernel in the original flag chain would give a pure-framing subobject of positive weight even if it included the new negative node, so the chain remains injective. The two new arrows cannot both vanish at a semistable point, since then the negative-weight node would be a destabilizing quotient. Modulo its basis change they therefore form exactly the projective bundle of one-dimensional quotients of

$$
V^a\oplus(V^b/V^{b-1}).
$$

Its tautological quotient line is $V_*$. Add $\mathcal O(1)^{R\epsilon}$ to the auxiliary line and replace $T$ in its total-basis character by $T-\epsilon$. The weight becomes the negative of the exact KLT master inequality, including the term $-\epsilon f_*$. This is an actual projective bundle of the stated quiver data and relation, rather than an unspecified variation-of-GIT master.

The same saturation proof applies: the extra line weight changes by a bounded multiple of the saturation defect. Its exponent is positive, so the underlying master line remains ample in the new projective direction. KLT's simple-wall genericity gives finite stabilizers on the master. Hence its moduli space in the finite nilpotent algebra is projective.

## Framing-independence master

The other master needed by KLT has one-dimensional nodes $V_1,V_2,V_3$ and arrows

$$
V_3\xrightarrow{c_i}V_i\xrightarrow{s_i}\operatorname{Fr}_i(M),
\qquad i=1,2.
$$

Its weights are $(\epsilon,\epsilon,1)$ with $0<\epsilon<1/(2R)$; see [the retained pair-master source](source/klt-2512.23012v1/semistable_invariants.tex), equation `eq:master-pair-stability`.

Its stability is equivalent to the following three conditions:

* Both $s_i$ are nonzero.
* The two $c_i$ are not both zero.
* The composite pair $t=(s_1c_1,s_2c_2)$ is Joyce–Song stable for source $P_1\oplus P_2$.

For necessity, a proper same-phase subobject containing $t$ gives a subrepresentation with $V_3$ present and score at least $1/(R-1)>(1+2\epsilon)/R$. The pure-framing tests give the first two conditions. Conversely, a subrepresentation omitting $V_3$ has score at most $2\epsilon<(1+2\epsilon)/R$; one containing $V_3$ has the whole module by stability of $t$, and is strict only if a remaining framing node is omitted, which lowers the score.

The source-sum pair moduli is projective by [the pushout theorem](pushout-wall.md). Over it, choose lines $L_i\subset\operatorname{Fr}_i(M)$ containing the corresponding component $t_i$. These are closed incidence conditions in the product of two relative projective bundles; if $t_i=0$, its line is arbitrary. The nonzero $t$ supplies the $V_3$ line in $L_1\oplus L_2$. This realizes the actual framing-independence master as a projective incidence space. It also accommodates different exact framing generators.

At a refined endpoint, projectivity of the needed pair space also follows from the full-flag construction itself. KLT's flag-stripping lemma identifies the endpoint full-flag space with an iterated projective-bundle cover of its Joyce–Song pair space. Properness descends along this smooth projective surjection. Concretely, universal closedness follows by taking the image of the proper cover; separatedness follows after pulling the diagonal back to the cover, where it is a proper relation inside the product of two proper spaces. The pair space is already of finite type. Thus the incidence argument applies at these endpoints as well.

The source sum needed to compare the generator framing with an ordinary pullback-line framing can be taken at the same large twist. It has types $P_0^{\oplus2}\oplus P_1$. The proof above is unchanged: replace $h_\beta=2p_\beta+d_\beta$ by $h_\beta=3p_\beta+d_\beta$, and replace the correction coefficient in (3) by $3(p_\alpha(n)-p_\alpha(\ell))$. The corrected weight is still exactly $Rb$. More generally fixed positive multiplicities of the two generator types give the same calculation. No extension to an arbitrary unverified framing functor is needed for this endpoint comparison.

## Fixed-locus properness and remaining task

Pure exceptional classes in the decomposition set are treated separately from the positive-corner pair construction. Their category is $\operatorname{add}(S)$, equivalent to finite-dimensional vector spaces, and their Higgs field is zero. A stable single pair on $S^{\oplus j}$ is a surjective linear framing and its moduli is a Grassmannian. Full flags are flags in $\operatorname{Fr}(S)\otimes\mathbb C^j$ with the natural $\mathrm{GL}_j$-action. The same positive Plücker linearization tests actual subspaces of $\mathbb C^j$ and gives a projective GIT quotient; the extra master node is the same projective-line construction. Thus the rank-zero factors required by the operational theorem also have proper auxiliary and master loci.

The original threefold moduli need not be proper. For every subtorus $T_w$ in KLT's pole-cancellation axiom, however, the uniform nilpotence bound puts every geometric fixed point in the same finite algebra used above. Its projective full-flag and master construction is invariant under both the Higgs and master tori. The fixed locus there is closed and proper. The reduced original fixed locus is the same; nilpotent thickenings do not change properness for these finite-type algebraic spaces. This supplies the required fixed-locus properness, including the mixed subtori, rather than merely boundedness.

The common-heart wall sequence, its ordinary endpoints and the numerical exceptional operator still have to be assembled and normalized together. This note establishes the full-flag/master parameter identification and properness needed for that assembly; it does not silently replace operational VW integration by ordinary or Behrend-weighted Euler integration.
