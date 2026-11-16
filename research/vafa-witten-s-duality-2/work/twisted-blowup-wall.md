# Brauer twist in the perverse blowup wall

Date: 2026-11-15. Status: twisting-specific categorical, projectivity, trace and charge compatibility, awaiting independent review. The operational wall construction and its untwisted assembly are used from the companion work; this note explains their extension to a fixed nonzero Brauer class and does not replace that construction by a claim of local triviality.

## Setting and result

Let $p:Y\to X$ blow up a point $x$ of a smooth projective surface, with exceptional curve $C$. Fix a prime $r$ and a nonzero class $\alpha\in\operatorname{Br}(X)[r]$. Its index is $r$ in the present surface setting. Fix a $\mu_r$-gerbe $\mathcal G\to X$ representing a lift $w$ of $\alpha$, and pull it back to every space in

$$
V^- =\operatorname{Tot}K_Y\longrightarrow Z\longleftarrow V^+,
\qquad
Z=\operatorname{Spec}_X\bigoplus_{n\ge0}K_X^{-n}I_x^n.
$$

All positive-rank objects below have geometric twisted rank $r$. The categorical constructions use weight-one sheaves on this fixed gerbe, equivalently modules for a fixed Azumaya algebra. They do not use a global untwisting line bundle.

The twisting-specific inputs of the untwisted wall construction extend as follows:

* The common perverse heart is the module category of the conifold algebra tensored with the pulled-back Azumaya algebra.
* The noncommutative corner has projective pair moduli through its equivalent weight-one gerbe category. The existing finite-algebra completion, flag and master construction then uses the same module operations.
* The exceptional simple still has multiplicity one as a twisted sheaf on $C$, determinant $\mathcal O_Y(C)$, and mixed threefold Euler pairing $r$ with a positive-rank object. Its ordinary Azumaya-module rank must not be substituted for this geometric rank.
* The determinant/trace reduction and the exact framings descend globally through Morita equivalence. At minimal rank, no split into two positive-rank factors exists.

Consequently, once the operational wall construction is applied with these twisted inputs, its local multiplier is the same

$$
\mathcal B_{r,k}=\frac{\Theta_{A_{r-1},k}}{\eta^r}.
\tag{1}
$$

The target flux is $p^*w+kC$. Its precise realization is by the determinant $\mathcal O_Y(kC)$ in the fixed pullback Brauer category, as explained below. No extra factor of $r$, Azumaya degree, or gerbe degree enters (1).

## Global category and its corner

Choose a weight-one locally free sheaf $T$ on $\mathcal G$ of rank $d$, and let

$$
\mathcal D=\pi_*\mathcal E nd(T)^{\mathrm{op}}
$$

be the corresponding degree-$d$ Azumaya algebra on $X$. One may choose $d=r$ here, but retaining $d$ makes the Morita normalization visible. The equivalence

$$
F\longmapsto\pi_*\mathcal Hom(T,F)
$$

between weight-one sheaves and left $\mathcal D$-modules is the one in [van Bree–Gholampour–Jiang–Kool, §2.2, Proposition labelled `prp:gerbe-equivalence`](../input/arxiv-2308.02288v2/source/main.tex). Their period-index theorem supplies the required rank-$r$ reference object in the current setting.

Use the relative perverse generator $P$ from [the heart construction](perverse-higgs-heart.md). With a consistent left-module convention, put

$$
\mathcal A=q_*\mathcal E nd(P)^{\mathrm{op}},
\qquad
\mathcal A_\alpha=\mathcal A\otimes_{\mathcal O_Z}\mathcal D_Z.
\tag{2}
$$

The twisted generator is $P\otimes T$. Projection formula identifies its endomorphism algebra with (2). Its module functor is

$$
F\longmapsto Rq_*R\mathcal Hom(P\otimes T,F).
\tag{3}
$$

This is a global construction: Morita equivalence removes the gerbe twist into $\mathcal D$-modules, and the relative perverse equivalence then applies. Both equivalences commute with base change and preserve the actual Hom complexes. The choice of an opposite algebra records the left/right convention only.

If $e$ is the nonexceptional idempotent and $\mathcal R=e\mathcal Ae$, then

$$
e\mathcal A_\alpha e=\mathcal D_Z\otimes\mathcal R.
\tag{4}
$$

This corner is usually not commutative. Nevertheless, the exact idempotent argument remains valid: every corner submodule $N_0\subset eM$ lifts to

$$
\operatorname{im}\bigl(\mathcal A_\alpha e
\otimes_{e\mathcal A_\alpha e}N_0\longrightarrow M\bigr),
$$

whose $e$ component is exactly $N_0$. Thus coarse-wall semistability is semistability in the Azumaya corner category. It is not ordinary sheaf semistability after forgetting the Azumaya action.

## Projective corner pairs and exact framing

For the uniform nilpotent support used in the master construction, let $\mathcal R_N$ be the truncated Rees algebra and $Z_N=\operatorname{Spec}_X\mathcal R_N$. This is projective. Its corner algebra $\mathcal D\otimes\mathcal R_N$ is Azumaya over $Z_N$ and is equivalent to weight-one sheaves on the pulled-back gerbe $\mathcal G_N\to Z_N$.

This gerbe satisfies the projective Deligne–Mumford hypothesis in [Yijie Lin's pair theorem](source/lin-2006.16530v5/README.md). Indeed, its coarse space is projective and it has the generating sheaf

$$
\mathcal T=\bigoplus_{i=0}^{r-1}T^{\otimes i}.
$$

Every irreducible character of the stabilizer $\mu_r$ occurs in its fibers. Lin's equivalent criterion for projectivity is precisely projective coarse moduli together with a generating sheaf. This argument also covers the nonreduced scheme $Z_N$.

For a weight-one target $F$, tame pushdown kills all summands except $i=1$, so the modified Hilbert polynomial is

$$
P_{\mathcal T}(F;n)
=\chi\bigl(Z_N,\pi_*\mathcal Hom(T,F)\otimes H_0^n\bigr).
\tag{5}
$$

It is the Hilbert polynomial of the Azumaya module. The weight-one condition is an open-and-closed condition in a flat family, because character projectors split the tame inertia action. Lin's projective coherent-source pair moduli therefore restricts to the required projective corner pair moduli. No ordinary section of a twisted sheaf is required: the source is a weight-one coherent sheaf, equivalently an Azumaya module.

The pushout, generated and cogenerated completion constructions in [the finite-algebra note](finite-algebra-git.md) and [the pair-source note](pushout-pair-source.md) use tensor products, finite presentations, kernels, cokernels and module Quot schemes. Their algebraic arguments do not require the corner to be commutative. Commutativity was used to obtain the projective corner pair base, which (5) now replaces. Kernel invariance under the finite algebra remains closed, and the universal constructions retain their stated base-change compatibility.

The exact faithful auxiliary framing is

$$
\operatorname{Fr}_n(F)
=H^0\bigl(Z,Rq_*R\mathcal Hom(P\otimes T,F)\otimes L^n\bigr)
$$

on a common regular exact open subcategory. It is exact, injective on endomorphisms, has dimension determined by the numerical class, and is a vector bundle in flat families, for the same relative-generator and regularity reasons as the untwisted framing. The numerical class and Hilbert polynomial here are those of (3), so the Azumaya degree is consistently included in the auxiliary framing rank. Framing independence then returns the intrinsic invariant; it does not redefine the physical rank as $dr$.

## Exceptional simple and local rank

The Azumaya algebra splits over the completed local ring at $x$. Choose a splitting pulled back from that formal base. Its restriction to $C$ gives a weight-one line $\ell$ on the restricted gerbe. Define

$$
S_m^\alpha=i_*\bigl(\ell\otimes\mathcal O_C(-m-1)\bigr).
\tag{6}
$$

This is a global twisted sheaf supported on $C$, even though no weight-one line exists on the whole surface. Its reduced curve multiplicity is one. Under Azumaya Morita equivalence its underlying ordinary sheaf has rank $d$ along $C$; a positive twisted rank-$r$ object has ordinary Azumaya-module rank $dr$. These factors disappear in $\mathcal D$-linear Hom.

A different splitting pulled back from the formal base acts by Morita equivalence and a degree-zero line on $C$. It identifies the exceptional object, its Hom complexes and its determinant. An arbitrary change of neutralization on $C$ should not be used to relabel $m$ without tracking that line twist.

In the local untwisted normalization,

$$
\operatorname{ch}(S_m^\alpha)=(0,C,-m-\tfrac12),
\qquad
\det(S_m^\alpha\otimes U)=\mathcal O_Y((\operatorname{rk}U)C).
\tag{7}
$$

The determinant is an ordinary descended line because the virtual surface rank is zero. Formally near $C$, the usual two-term resolution cancels both the twisting line and the two copies of $\det U$. The canonical trivialization away from $C$ glues this identification globally. In particular, no character of the parameter group $\operatorname{GL}(U)$ remains.

For positive twisted rank $r$, local Riemann–Roch gives

$$
\chi_Y(F,S_m^\alpha)=-rm-c_1(F)C,
\qquad
\chi_Y(S_m^\alpha,F)=-rm-r-c_1(F)C.
$$

The pullback reference $B$-field pairs trivially with $C$, so these local pairings are unambiguous. Hence

$$
\boxed{\chi_{V^-}(F,S_m^\alpha)=r,
\qquad \chi_{V^-}(S_m^\alpha,F)=-r.}
\tag{8}
$$

The exceptional self-Ext complex has only $\mathbb C$ in degrees zero and three, as in the ordinary $(-1,-1)$ curve. The self and mixed Higgs vanishing under the adjacent wall conditions is also unchanged: all three Hom computations are supported formally at $C$, where Morita equivalence identifies them with the computations in [the heart note](perverse-higgs-heart.md).

## Trace and the positive-rank factor

For a twisted perfect complex $F$, its endomorphism complex has inertia weight zero and descends to the surface. The scalar inclusion and its intrinsic trace satisfy

$$
\operatorname{tr}(\mathrm{id}_F)=\operatorname{rk}_{\mathrm{tw}}F.
$$

If $M=\pi_*\mathcal Hom(T,F)$ is its Azumaya module, this trace is

$$
\operatorname{tr}_{\mathrm{tw}}=rac1d\operatorname{tr}_{\mathcal O}(M)
\quad\text{on }\mathcal D\text{-linear endomorphisms}.
\tag{9}
$$

Thus the scalar splitting is divided by the geometric rank $r$, not by $dr$ or $r^2$. The normalization is preserved by local Morita equivalence and glues; cyclicity makes it compatible with the Higgs commutator and the spectral deformation triangle.

Equations (7) and (9) give the same mixed fixed-locus reduction as in [the trace note](trace-framed-flop.md): the positive-rank factor carries the fixed-determinant trace-free theory, the exceptional factor carries its ordinary spherical theory, and the cross-Ext complex is moving. The determinant change is $jC$ for $j$ exceptional copies. The universal extension triangles and their Atiyah maps commute with Morita equivalence, so this is a comparison of obstruction complexes, not just of Euler pairings.

At index $r$, a twisted sheaf with smaller positive rank does not exist: its generic rank would have to be divisible by the index. Accordingly a total twisted rank-$r$ object cannot split into two positive-rank factors. The extra positive-rank wall strata present in the untwisted divisible problem are absent here. If a larger total rank were considered, their relative trace block would still be the same block as in the untwisted argument.

All Ext groups and traces above are computed after tame pushdown of the weight-zero endomorphism complexes. This matches the twisted-sheaf moduli convention in the input sources. It does not introduce an integration over the gerbe's fundamental class or a new factor $1/r$.

## Flux and determinant

The Brauer class of $p^*w+kC$ is still $p^*\alpha$. To track the lift, keep the fixed pullback category and impose twisted determinant $\mathcal O_Y(kC)$. With the input convention

$$
\operatorname{ch}_{\mathcal D}^{\xi}=e^{\xi/r}\operatorname{ch}_{\mathcal D},
$$

its integral first Chern class is $p^*\xi+kC$, hence its flux is exactly $p^*w+kC$. The distinction between the Brauer class and its $\mu_r$ lift is essential.

One can normalize this determinant back to zero by changing the rank-$r$ reference twisted bundle. If the new reference has determinant $\mathcal O_Y(kC)$, the surface identity

$$
\frac{\operatorname{ch}(R)^\vee}
{\sqrt{\operatorname{ch}\mathcal E nd(R)}}
=e^{-kC/r}
$$

shows that the normalized twisted Chern character changes by $e^{-kC/r}$. Simultaneously changing the integral lift from $p^*\xi$ to $p^*\xi+kC$ cancels this factor. The physical Chern character, discriminant, virtual dimension and $q$ grading agree exactly. The reference change preserves the derived endomorphism and trace complexes. Details are in [the flux-lift note](twisted-flux-lift.md).

The exceptional determinant changes in (7) therefore select the same local coset $\sum_i m_i=k$ as in the untwisted calculation. Its quadratic exponent is

$$
\frac12\sum_{i=1}^r(m_i-k/r)^2,
$$

which is the $A_{r-1}$ coset theta in (1). The existing vacuum-normalization conversion supplies $\eta^{-r}$ exactly as in the untwisted blowup formula.

## Endpoint and scope

At the local-canonical endpoint, every rank-$r$ torsion-free twisted sheaf is stable for every polarization. A scaling-fixed trace-free Higgs field is nilpotent. If it were nonzero at the generic point, its image would have a smaller positive twisted rank, contradicting the index condition. It therefore vanishes generically and, by torsion-freeness, everywhere.

Thus the localized endpoint invariant is precisely the signed virtual Euler number of the zero-Higgs sheaf moduli. This does not say that arbitrary nonfixed Higgs fields vanish. It identifies the endpoint used in the target twisted sector.

The index condition also simplifies the large-wall endpoint independently of a general all-rank untwisted endpoint theorem. At a fixed charge, write $c=c_1^{\mathrm{tw}}(E)C$. The exceptional torsion bound has the form $\ell^2+(2c+2rm+r)\ell\le D$, with $D$ fixed in the local twisted normalization. Here $c=-k$ for exceptional determinant $kC$; the two integers must not be confused. For sufficiently large $m$, the bound forces $\ell=0$. The remaining sheaves are torsion-free of minimal twisted rank and hence automatically stable. Their fixed-charge moduli are projective by the input twisted-sheaf theorem, so the underlying family is bounded. Uniform Serre vanishing then supplies the remaining large-$m$ exceptional Hom vanishing. There are no smaller positive-rank stability tests to compare. This argument concerns total rank equal to the prime period/index; it does not assert the same simplification for a composite total rank or for a proper multiple of the index.

The zero-exceptional pullback endpoint, the large-wall endpoint, and flop transport of the trace use derived tensor, Hom, adjunction and canonical translation. They commute with tensoring by the pulled-back Azumaya algebra and can be checked on a splitting cover; the maps themselves are global and descend. The same is true of the finite-algebra flag and master Hilbert–Mumford inequalities: they concern actual submodules and their frame subspaces, and Morita equivalence preserves these objects. The required projective corner base is supplied above, rather than inferred from local splitting.

For torus-fixed support, the ordinary torsion argument is applied in the local Morita normalization at $C$. The positive torsion-free twisted quotient is automatically stable, and has the usual nonnegative twisted discriminant. In the input formulation, this also follows from the double-dual Azumaya comparison and nonnegativity of its second Chern class; see [BGJK, Proposition `prop:HS` and Corollary `cor:HS`](../input/arxiv-2308.02288v2/source/main.tex). The resulting exceptional-length bound and closed truncated-Rees condition are unchanged. In fact a nilpotent Higgs operator is already zero on the positive torsion-free quotient, so only the bounded exceptional torsion remains. The finite-algebra/gerbe construction above then supplies the corresponding projective fixed-locus parameter spaces.

These arguments establish the additional inputs required by a Brauer twist. They leave no global untwisting assumption, commutative-corner assumption, or exceptional rank-normalization assumption in the extension. Applying the separately assembled operational wall identity with these inputs gives the twisted blowup multiplier (1) for each nonalgebraic flux. The status of the underlying operational construction remains the status stated in its own assembly record; local splitting alone is not being offered as its proof.
