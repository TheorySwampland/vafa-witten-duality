# Trace reduction and framing across the blowup flop

Date: 2026-11-15. Status: new categorical derivation, awaiting independent review. The trace reduction and a framing on the ordinary perverse heart are constructed below. An operational stability path with identified endpoints and proper auxiliary fixed loci is still required; this note does not assert the generalized VW blowup formula.

## Setting

Let $p:Y\to X$ be the blowup of a smooth projective surface at $x$, with exceptional curve $C$, and put $V^-=\operatorname{Tot}K_Y$. Use the small contraction and opposite resolution constructed in [the perverse-heart note](perverse-higgs-heart.md):

$$
V^-\longrightarrow Z\longleftarrow V^+,
\qquad
Z=\operatorname{Spec}_X\bigoplus_{n\geq0}K_X^{-n}I_x^n.
$$

The opposite resolution contains $\operatorname{Tot}K_X$, and every proper pure two-dimensional coherent sheaf on $V^+$ is supported in this open set. Write $\kappa$ for canonical-fiber scaling and $W=H^0(X,K_X)=H^0(Y,K_Y)$. The intended application has $H^1(\mathcal O_X)=0$ and $\dim W>0$.

The main consequence of the construction is the following precise rule for a simple framed wall, whenever that wall has been realized with KLT's auxiliary spaces:

* A splitting with two positive surface-rank factors has zero trace-reduced operational contribution.
* A splitting into one positive-rank factor and copies of the exceptional simple has the ordinary exceptional obstruction theory and the trace-reduced positive-rank obstruction theory. Its cross-Ext contribution remains, and is not killed by the surface cosection.

This rule applies to divisible positive-rank classes. It does not compute the exceptional operator. The categorical Hall identity and the remaining endpoint problem are recorded separately in [the operational blowup note](operational-blowup-wall.md).

## Derived trace block

Let $\rho:V^-\to Y$ be the bundle projection. For a perfect complex $\mathcal E$ with proper support, $P=R\rho_*\mathcal E$ is a perfect complex on $Y$. Indeed, $\rho$ is affine, and its restriction to the proper support is finite. The $\operatorname{Sym}K_Y^{-1}$-module structure gives a derived Higgs operator $\phi:P\to P\otimes K_Y$.

The usual two-term resolution of a module over this symmetric algebra gives the derived spectral triangle

$$
R\operatorname{Hom}_{V^-}(\mathcal E,\mathcal E)
\longrightarrow R\operatorname{Hom}_Y(P,P)
\xrightarrow{[\phi,-]}
R\operatorname{Hom}_Y(P,P\otimes K_Y)
\longrightarrow[1].
\tag{1}
$$

The last term carries the appropriate canonical-scaling character. This resolution works for complexes and families, so (1) does not require $P$ to be a torsion-free sheaf in degree zero. In particular, it applies to objects of the perverse heart and Toda's further tilt.

For nonzero virtual surface rank $r=\operatorname{rank}P$, scalar multiplication and derived trace satisfy

$$
R\Gamma(\mathcal O_Y)\xrightarrow{\mathrm{id}_P}
R\operatorname{Hom}_Y(P,P)
\xrightarrow{\operatorname{tr}}R\Gamma(\mathcal O_Y),
\qquad
\operatorname{tr}\circ\mathrm{id}_P=r.
\tag{2}
$$

The same holds after tensoring the target by $K_Y$. Division by $r$ splits both maps. The commutator in (1) kills the scalar block and has trace zero, so the splitting is compatible with the triangle, rather than merely an equality of $K$-classes.

Determinant of the perfect complex $P$ and trace of $\phi$ consequently supply the same symmetric restriction as for ordinary Higgs sheaves. Before rigidification, use the positive-degree truncation of $R\Gamma(\mathcal O_Y)$; after rigidification remove the full scalar block and its Serre-dual block. The resulting triangle is

$$
R\operatorname{Hom}_{V^-}(\mathcal E,\mathcal E)_\perp
\longrightarrow R\operatorname{Hom}_Y(P,P)_0
\xrightarrow{[\phi,-]}
R\operatorname{Hom}_Y(P,P\otimes K_Y)_0
\longrightarrow[1].
\tag{3}
$$

This extends the construction described in [KLT, `VW.tex`, §`sec:VW-TT-obstruction-theory`](source/klt-2512.23012v1/VW.tex), using the perfect-complex determinant and trace in place of the sheaf determinant and trace. The extension is at the level of the universal complex: the scalar and trace morphisms commute with base change and are invariant under the scalar gerbe. Thus they descend to the rigidified moduli stack and can be pulled back along the framed-stack constructions.

## Two positive-rank factors

Suppose a simple master fixed locus has underlying object $\mathcal E_1\oplus\mathcal E_2$, with positive surface ranks $r_1,r_2$. Total fixed determinant and total trace zero impose

$$
\det P_1\otimes\det P_2=L,
\qquad
\operatorname{tr}\phi_1+\operatorname{tr}\phi_2=0.
\tag{4}
$$

This is generally not the product of two individually fixed-determinant, trace-free stacks. Each factor has the scalar block (2); (4) removes only the diagonal block. For $a\in R\Gamma(\mathcal O_Y)$, the relative scalar

$$
a\longmapsto
\operatorname{diag}(r_2a\,\mathrm{id}_{P_1},-r_1a\,\mathrm{id}_{P_2})
\tag{5}
$$

has total trace zero. Its nondegenerate dual block is likewise present. The remaining block in the obstruction theory is

$$
R\Gamma(\mathcal O_Y)^\vee[-1]
\oplus
\kappa\,R\Gamma(K_Y)^\vee.
\tag{6}
$$

In particular, it yields $p_g(Y)$ surjective genuine, weight-zero cosections of the obstruction sheaf. The relative scalar (5) has master-torus weight zero, so these are cosections of the fixed obstruction theory, not of its discarded moving part.

KLT's Lemma `lem:lifting-Obs-cosections` lifts these morphisms of obstruction theories through the symmetrized pullback defining the auxiliary framed fixed locus. Cosection localization then makes its virtual class, and its operational invariant, zero. This is exactly the mechanism of [KLT, `VW.tex`, §`sec:VW-proof-end`](source/klt-2512.23012v1/VW.tex), now expressed using (1) for the relevant heart.

For a split into $k$ positive-rank factors, $k-1$ relative scalar blocks survive. Equivalently, at the simple-wall level every binary split with two positive-rank branches vanishes. Iterated terms can therefore survive only if they have one positive-rank leaf and exceptional leaves.

One must not cite the abstract reduced theorem as an automatic substitute for this argument. KLT explicitly notes after §`sec:VW-proof-end` that its reduced-invariant theorem is not directly applicable to VW, because the cosections live on the unrestricted stack while the invariant is on the determinant-and-trace fiber. The actual fixed-locus comparison above is the required version.

## Exceptional factor

For the $0,1$ wall, put $S=\mathcal O_C(-1)$. Its canonical resolution on $Y$ is

$$
0\longrightarrow\mathcal O_Y
\longrightarrow\mathcal O_Y(C)
\longrightarrow S\longrightarrow0.
\tag{7}
$$

For a rank-$j$ vector bundle $U$ on an arbitrary parameter scheme, (7) gives the canonical determinant identity

$$
\det(S\boxtimes U)=\mathcal O_Y(jC).
\tag{8}
$$

The two copies of $\det U$ cancel, so (8) has no residual character of $\operatorname{GL}(U)$. A shift by $[-1]$ reverses the determinant; a simultaneous line-bundle twist of $S$ leaves its determinant unchanged because its rank is zero. Thus the same identity applies to every adjacent exceptional simple $S_m=\mathcal O_C(-m-1)$.

There is no rank-zero analogue of the split block (2): the trace of scalar multiplication is zero. More concretely,

$$
\operatorname{Hom}_Y(S,S\otimes K_Y)=H^0(C,\mathcal O_C(-1))=0,
\qquad
\operatorname{Ext}^2_Y(S,S)=0.
\tag{9}
$$

Consequently the exceptional object has no surface trace obstruction quotient $H^2(\mathcal O_Y)$. Its threefold obstruction theory remains the ordinary spherical one, with self-Ext in degrees $0$ and $3$; it must not be reduced by another copy of $p_g(Y)$.

On the actual KT split locus, the mixed Higgs blocks also vanish under the wall conditions, as proved in [the perverse-heart note](perverse-higgs-heart.md). Hence the total determinant-and-trace fiber for

$$
(P_0,\phi_0)\oplus(S\otimes U,0)
$$

is precisely

$$
\mathfrak N_{\beta,L(-jC)}\times B\operatorname{GL}_j.
\tag{10}
$$

At the master fixed locus, trace is zero on the off-diagonal Hom blocks. Equations (7)–(10) show that symmetric restriction acts solely on the positive-rank block. Its fixed obstruction theory is therefore the direct sum of the trace-reduced positive-rank theory and the ordinary exceptional theory. The cross-Ext complexes retain their master-torus weights and constitute the moving normal theory.

Thus the Cartesian product and obstruction-theory compatibility needed by the operational master calculation hold on this mixed locus. There is no extra genuine cosection to make it vanish. A useful mnemonic is $o(\beta)=p_g$ for positive rank and $o(j[S_m])=0$; the actual proof is (7)–(10), not an invocation of a reduced wall formula with this numerical assignment.

## Flop transport of the trace pair

The trace block can be identified through the flop without choosing a surface projection of $V^+$. A form $\omega\in W$ acts on $V^-$ by canonical-fiber translation. Its pullback to $Y$ vanishes along $C$, so this action fixes the flopping curve and descends to $Z$.

Locally write the conifold as $ub-va=0$. If $\omega=f(u,v)\,du\wedge dv$, its action is

$$
(u,v,a,b)\longmapsto
(u,v,a+u f(u,v),b+v f(u,v)).
\tag{11}
$$

On the $\operatorname{Tot}K_X$ chart of $V^+$, where $a=uz,b=vz$, (11) is $z\mapsto z+f(u,v)$. This translation extends to $\mathbb P_X(\mathcal O_X\oplus K_X)$, fixes the infinity section and the blown-up infinity point, and hence extends to $V^+$. The two resolutions and their correspondence are therefore equivariant for the additive group $W$, with canonical scaling acting on $W$ by its natural weight.

The Fourier–Mukai kernel of the flop correspondence inherits this equivariance. It also preserves the Calabi–Yau pairing: the canonical volume form agrees on the common open set, and fiber translation preserves it. Consequently the infinitesimal $W$-action and its Serre-dual obstruction quotient are identified under the derived equivalence.

On the local-canonical endpoint, this infinitesimal action is exactly the scalar Higgs deformation $\phi\mapsto\phi+\omega\,\mathrm{id}$. Its trace changes by $r\omega$. The same rank $r$ is seen on both sides outside $x$, so the normalized splitting is identified. Trace sections agree on $X\setminus\{x\}$ and extend uniquely across $x$. Scalar automorphisms and their Calabi–Yau duals are also preserved.

For $H^1(\mathcal O_X)=0$, these are all components of the scalar block: $H^1(\mathcal O_Y)=0$ as well. Fixing the determinant component, with its exceptional twist tracked by (8), therefore gives the same determinant-and-trace symmetric reduction at the two local-canonical endpoints. For irregular surfaces one would additionally need compatibility of the $\operatorname{Pic}^0$ action; it is not needed here.

This transport statement concerns the reduction and the derived obstruction pairing. It does not establish that the chosen stability conditions or auxiliary pair spaces on the two sides are the required ones.

## Exact framing in the perverse heart

Let $\mathcal P$ be the relative tilting generator for $q:V^-\to Z$, with the appropriate twist for the chosen adjacent heart. The explicit local generator is $\mathcal O_{V^-}\oplus\rho^*\mathcal O_Y(-C)$. The resulting equivalence sends the ordinary relative perverse heart to coherent modules over

$$
\mathcal A=q_*\mathcal E nd(\mathcal P),
\qquad
\Psi(\mathcal E)=Rq_*R\mathcal Hom(\mathcal P,\mathcal E).
$$

Choose a very ample linearized line bundle $L$ on the quasiprojective $Z$. On the full exact open subcategory where the underlying coherent $\mathcal O_Z$-module $\Psi(\mathcal E)$ is $k$-regular, define

$$
\operatorname{Fr}_k(\mathcal E)
=H^0\bigl(Z,\Psi(\mathcal E)\otimes L^k\bigr).
\tag{12}
$$

Supports are proper, so these vector spaces are finite dimensional. The module equivalence is exact; regularity kills higher cohomology, so (12) is exact on this subcategory. Global generation makes its map on endomorphisms injective. Cohomology and base change make it a vector bundle on the moduli stack, and its dimension is the Euler characteristic, hence depends only on the numerical class. The domain is open, invariant under isomorphisms and direct summands. Finally, a bounded finite union of wall families admits one common $k$.

These are precisely the requirements of [KLT, `background.tex`, Definition `bg:def:framing-functor`](source/klt-2512.23012v1/background.tex). Its positive dimension also provides an additive auxiliary rank on this exact subcategory, including exceptional objects. Extending the rank function to every permissible class in a global application is a separate hypothesis; for a bounded finite collection closed under the relevant wall decompositions, the common $k$ supplies it on that collection. Ordinary surface rank would not suffice because exceptional factors have rank zero.

This establishes an actual family of exact framings for the ordinary perverse heart. It is not a proof of HN existence, endpoint stability, boundedness of all intervening objects, or properness of framed/master fixed loci. KLT lists those separately in `es:assump:semistable-invariants` and `es:assump:wall-crossing`; see [the retained additional-feature source](source/klt-2512.23012v1/additional_features.tex).

## Further tilt and remaining construction

Toda's $\mathcal B_\mu$ is a further HRS tilt, containing both positive two-dimensional objects $F$ and $\operatorname{Per}_0[-1]$. It is not the ordinary perverse heart. Accordingly, $\Psi$ has cohomology in two degrees on this category, and (12) is not an exact faithful framing there.

Here $\operatorname{Per}_0$ means objects whose contraction pushforward is zero-dimensional. Toda's §`subsec:perv` explicitly includes both arbitrary zero-dimensional objects and objects supported on contracted curves. Thus a proposed replacement framing must handle more than copies of one exceptional simple.

The failure is concrete. An elementary quotient $F\twoheadrightarrow Q$ in the perverse heart, with $Q$ zero-dimensional and $F,\ker(F\to Q)$ of the fixed two-dimensional slope, becomes an exact sequence

$$
0\longrightarrow Q[-1]\longrightarrow\ker(F\to Q)
\longrightarrow F\longrightarrow0
\tag{13}
$$

in the tilted category. Taking $H^0\Psi$ kills $Q[-1]$. Taking $H^0\Psi\oplus H^1\Psi$ does not repair exactness: the connecting map $\Psi(F)\to\Psi(Q)$ in the long cohomology sequence is the nonzero quotient. This is a failure of the proposed framing construction, not a proof that no framing exists.

KLT's perverse BS example does not supply the missing result: [its `DT-PT-BS.tex`, §`sec:PT-BS-WCF-proof-end`](source/klt-2512.23012v1/DT-PT-BS.tex) uses an equivalence of the relevant perverse category with an actual coherent-sheaf category, not an arbitrary further tilt.

The available repair is to build the adjacent exceptional wall in the single ordinary perverse heart containing the KT $0,1$ wall, use (12), and vary a King-type stability parameter for its exceptional simple. To finish this route one must identify both endpoint semistable loci with the required generalized Higgs/KT objects, prove the HN and boundedness conditions for that parameter, and establish properness of the auxiliary torus-fixed pair and master loci. Once those concrete spaces exist, the trace reduction, mixed product comparison, and vanishing of two-positive-rank terms above are available at the obstruction-theory level. Toda's Hall identity alone does not provide those operational spaces.

## Source pin

* [Kuhn–Liu–Thimm, arXiv:2512.23012v1](https://arxiv.org/abs/2512.23012v1): `VW.tex`, labels `sec:VW-TT-obstruction-theory`, `sec:VW-proof-H1-H2-nonzero`, `sec:VW-proof-end`; `background.tex`, `bg:def:framing-functor`; `additional_features.tex`, `lem:lifting-Obs-cosections`, `es:assump:semistable-invariants`, `es:thm:wcf`, and the caveat distinguishing abstract reduced invariants from VW restriction. The three newly retained source files were copied unchanged from the already downloaded v1 archive.
* [Toda, arXiv:1311.7476v4](https://arxiv.org/abs/1311.7476v4): [retained source](source/toda-1311.7476v4/main.tex), the definition of $\mathcal B_\mu$ in §`subsec:Tilt`, and the categorical wall identity discussed in the companion operational note.
* [The perverse-heart construction](perverse-higgs-heart.md) supplies the local conifold, relative generator, endpoint support lemma, and exact vanishing of exceptional mixed Higgs blocks used here.
