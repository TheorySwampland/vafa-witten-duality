# Operational blowup wall and the framing obstruction

Date: 2026-11-15. Status: exact categorical identity and a specific failed framing construction, awaiting independent review. No generalized virtual blowup formula is claimed.

## Result

The proposed blowup route now has an existing categorical model that includes divisible charges. [Toda, *Flops and the S-duality conjecture*, arXiv:1311.7476v4](source/toda-1311.7476v4/README.md), constructs the required canonical-bundle flop and proves a Hall-algebra conjugation identity without base coprimality. His numerical integration is a different invariant, so its blowup formula cannot be substituted for the horizontal VW invariant.

The first concrete problem in transferring that identity to the supplied operational theorem is its framing axiom. Toda's identity lives in a further slope tilt of the perverse heart. The usual exact framing on the perverse heart is not an exact framing on that tilt; neither taking its degree-zero cohomology nor taking the sum of its two cohomology groups repairs this. An explicit short exact sequence below proves the failure.

A useful alternative remains: realize each adjacent KT wall in a common un-tilted threefold perverse heart. The [perverse Higgs note](perverse-higgs-heart.md) proves that the full zero-Higgs wall and its exceptional summand lie in such a heart, and that every Higgs field on an exceptional split has zero mixed blocks. Relative tilting gives an exact framing there. What is still needed is a stability path in that heart with the required endpoints and proper torus-fixed framed master spaces.

## The actual categorical identity

Write

$$
q:V\longrightarrow Z
$$

for a small contraction of a $(-1,-1)$ curve, and fix a slope $\mu$ for two-dimensional objects using an ample class $\omega$ on a projective compactification of $Z$. In Toda's notation, for $p=0,-1$ there are perverse hearts ${}^p\!\operatorname{Per}(V/Z)$ and exceptional torsion pairs

$$
({}^p\mathcal T,{}^p\mathcal F)
\subset\operatorname{Coh}_0(V/Z),
\qquad
{}^p\!\operatorname{Per}_0(V/Z)
=\langle{}^p\mathcal F[1],{}^p\mathcal T\rangle.
$$

Here $\operatorname{Coh}_0(V/Z)$ includes sheaves whose pushforward has zero-dimensional support. In particular it includes skyscraper sheaves away from the exceptional curve, not only finitely many exceptional simple objects. Restricting to support on the surface still leaves skyscrapers at every point of that surface. Let $\mathcal C^\mu$ be the category of slope-semistable pure two-dimensional sheaves of slope $\mu$. Toda then makes a further slope tilt and takes its fixed-slope abelian subcategory ${}^p\mathcal B^\mu$. Every object in it has a unique three-step filtration with factors in

$$
{}^p\mathcal F,\qquad
\mathcal C^\mu,\qquad
{}^p\mathcal T[-1],
\tag{1}
$$

in that order. These are the assertions labelled `prop:filt` and `lem:C` in [the retained source](source/toda-1311.7476v4/main.tex). The proposition labelled `prop:bound` proves boundedness for each fixed Mukai vector, including divisible vectors. The flop equivalence identifies the two corresponding categories ${}^0\mathcal B^\mu$ and ${}^{-1}\mathcal B^\mu$.

Let $\delta_{\mathcal D}$ denote the completed Hall-algebra stack function of a category $\mathcal D$. The filtration (1) gives the exact identity

$$
\delta_{{}^p\mathcal B^\mu}
=\delta_{{}^p\mathcal F}*
\delta_{\mathcal C^\mu}*
\delta_{{}^p\mathcal T[-1]}.
$$

Using the exceptional torsion pair gives the conjugation form

$$
\boxed{
\delta_{{}^p\mathcal F}*
\delta_{\mathcal C^\mu}*
\delta_{{}^p\mathcal F}^{-1}
=
\delta_{{}^p\mathcal B^\mu}*
\delta_{{}^p\!\operatorname{Per}_0(V/Z)[-1]}^{-1}.
}
\tag{2}
$$

This is the source equation labelled `form:delta2`. It treats the entire positive-dimensional semistable stack, including its strictly semistable locus. It is therefore already the correct categorical form of an exceptional-wall operator, before choosing numerical integration. No assumption that a pushforward is stable is needed for (2).

The same paper's §4 realizes a surface blowup by

$$
V^- =\operatorname{Tot}(K_{\operatorname{Bl}_xX})
\longrightarrow
\operatorname{Spec}_X\!\left(\bigoplus_{n\ge0}I_x^nK_X^{-n}\right)
\longleftarrow V^+.
\tag{3}
$$

The second resolution contains $\operatorname{Tot}(K_X)$ as an open neighborhood of $X$. The detailed realization and endpoint support statement are recorded in [the perverse Higgs note](perverse-higgs-heart.md). Thus the relevant geometry and a divisible-charge Hall identity exist; the missing result is their passage through the correct operational obstruction theory and framing construction.

## The exact failed axiom

Kuhn–Liu–Thimm define a framing functor in Definition `bg:def:framing-functor` of [their source](source/klt-2512.23012v1/background.tex). It must be a complex-linear exact functor on a full exact open subcategory, induce an injection on endomorphisms, and have dimension determined by the numerical class. Their restricted-category version retains these requirements; see `es:assump:it:framing-functor` in [the additional-feature source](source/klt-2512.23012v1/additional_features.tex).

On the un-tilted perverse heart, a relative projective generator $P$ and a sufficiently large ample twist give the standard framing

$$
\operatorname{Fr}_N(A)
=H^0\!\left(Z,
Rq_*R\mathcal Hom(P,A)\otimes\mathcal O_Z(N)\right).
\tag{4}
$$

On a bounded regular open subcategory, the object inside global sections is a module sheaf, and (4) is exact and detects endomorphisms. This is the same reason ordinary global sections frame sufficiently regular sheaves.

It does not frame ${}^p\mathcal B^\mu$. For a skyscraper sheaf $Q$ away from the contracted curve, $Q[-1]$ is a nonzero object of ${}^p\mathcal T[-1]\subset{}^p\mathcal B^\mu$. Its transformed complex has cohomology in degree one, so the degree-zero functor in (4) sends it to zero. This directly violates faithfulness on endomorphisms.

Taking both cohomology groups also fails exactness. Choose a nonzero quotient

$$
F\twoheadrightarrow Q,
\qquad F'=\ker(F\to Q),
$$

where $F$ is a slope-semistable pure two-dimensional sheaf which also belongs to the un-tilted perverse heart, and $Q$ has finite length away from the exceptional locus. One can take the structure sheaf of the compact zero-section surface and a point quotient away from the curve; the kernel remains perverse. Both $F$ and $F'$ belong to $\mathcal C^\mu$: a zero-dimensional modification preserves slope semistability. Rotating the usual sheaf triangle gives a short exact sequence in ${}^p\mathcal B^\mu$,

$$
0\longrightarrow Q[-1]\longrightarrow F'\longrightarrow F\longrightarrow0.
\tag{5}
$$

Choose $N$ sufficiently large for the bounded collection $F,F',Q$. The associated derived global-section sequence contains the nonzero, indeed surjective, connecting map

$$
H^0(\Phi_N(F))\longrightarrow
H^1(\Phi_N(Q[-1]))=H^0(\Phi_N(Q)),
$$

where $\Phi_N$ denotes the complex in (4) followed by derived global sections. On these objects, the proposed total-cohomology framing would have dimensions

$$
\dim\operatorname{Fr}(F')
=\dim\operatorname{Fr}(F)-\dim\operatorname{Fr}(Q),
\qquad
\dim\operatorname{Fr}(Q[-1])=\dim\operatorname{Fr}(Q)>0.
$$

Exactness on (5) would instead require the first dimension to be the sum of the latter two. Thus this proposed repair is impossible.

This is a failure of the displayed natural framing constructions, not a proof that no admissible framing for ${}^p\mathcal B^\mu$ can exist. Toda's boundedness theorem alone does not provide one. Nor does an equality of stack functions automatically give an equality of operational virtual classes: the operational theory supplies its own framed stability wall theorem rather than an integration map on all motivic Hall stack functions.

## A common-heart continuation

There is an alternative which avoids (5). For the adjacent surface wall with exceptional object

$$
Q_m=\mathcal O_E(-m-1),
$$

the KT $m,m+1$ wall objects are coherent objects in the next perverse heart. Their zero-section pushforwards and $Q_m$ therefore lie together in one un-tilted threefold perverse heart. The relative projective generator gives an admissible framing on bounded regular loci there.

The exceptional Higgs calculation in [the companion note](perverse-higgs-heart.md) establishes, without base coprimality, that a wall object $A\oplus Q_m^{\oplus j}$ has Higgs field $\phi_A\oplus0$. Consequently the additional Higgs directions do not alter the exceptional split object's shape. The [trace and framing note](trace-framed-flop.md) proves the corresponding mixed fixed-locus compatibility: the exceptional determinant is canonical and independent of the framing bundle, so the determinant/trace fiber is the positive reduced moduli factor times the ordinary exceptional factor. Symmetric trace reduction acts only on the positive factor, leaving the cross-Ext complex moving. Two positive-rank summands instead retain an extra $H^2(\mathcal O_X)$ obstruction factor and their lifted master contribution vanishes.

To turn this into a proved operational identity, construct weak stability conditions in that common heart whose adjacent chambers reproduce the generalized KT endpoints, verify their framed torus-fixed properness, and identify the zero-Higgs restriction of the symmetrized obstruction theory with the surface-pair operation. Under those identifications the exceptional fixed-locus operator is the already evaluated KLT operator, while the extra positive-rank split loci are killed by the lifted trace cosection. Its formal scalar coefficients were established in [the source investigation](divisible-blowup-source.md); no new local coefficient calculation is required.

The present result is therefore an exact Hall conjugation and a concrete framing obstruction to its direct operational import, together with a common-heart construction that avoids that obstruction at the level of objects. The generalized operator identity, and hence the remaining $I_0$ vanishing, is still open.

## A genuine weak stability at the degenerate wall

The new source input [Yoshioka, arXiv:1411.4955v2, §2](source/yoshioka-1411.4955v2/README.md) supplies semistable surface endpoints and projective wall contractions without coprimality. At a categorical wall its bundle $G$ annihilates the exceptional simple $S$: its polynomial $P_G(S;t)$ is identically zero. This is why $G$ itself cannot be the faithful auxiliary framing. It does not prevent encoding the wall inequality by a genuine weak stability.

Fix the target class $\alpha$ of positive surface rank $r_\alpha$. On the common un-tilted module heart choose a faithful relative projective generator $P$. Let $H_P(A;t)$ be the Hilbert polynomial of its module image, with respect to an ample line bundle on the contraction base. It is eventually positive for every nonzero object. Define the additive polynomial

$$
\Delta_G(A;t)
=r_\alpha P_G(A;t)-r(A)P_G(\alpha;t),
$$

and the class function

$$
\tau_G(A)=\frac{\Delta_G(A;t)}{H_P(A;t)}
\in\mathbb Q(t),
\tag{6}
$$

where rational functions are ordered by their values for sufficiently large positive $t$. Both numerator and denominator are additive on exact sequences, and the denominator is positive. The weighted-average identity therefore proves the weak see-saw axiom for (6).

For an object $E$ of class $\alpha$, $\tau_G(E)=0$. Its semistability condition is exactly

$$
r_\alpha P_G(A;t)\le r(A)P_G(\alpha;t)
$$

for every subobject $A\subset E$, which is Yoshioka's wall inequality. The exceptional object now has a defined value $\tau_G(S)=0$, while $H_P(S;t)>0$. Thus it is an equal-phase permitted factor, rather than an invisible framing object or an inert class.

This construction concerns the weak see-saw axiom and the fixed-charge inequality. It does not by itself prove the required Harder–Narasimhan, openness, boundedness, or framed-master properness assertions for all Higgs objects. On a finite bounded collection of relevant classes, evaluation $H_P(-;N)$ for sufficiently large $N$ also supplies a positive integer auxiliary rank and the exact generator framing. The full operational framing-independence theorem, rather than ordinary line-framing alone, is then needed to identify the ordinary endpoint invariant. Working with the total VW invariant and subsequently subtracting the proved vertical multiplier avoids a separate assumption about horizontal invariance under arbitrary generator framings.

## Ordinary pushforward does not push forward the Higgs field

There is a specific obstruction to promoting the surface endpoint theorem by simply adding Higgs fields. It already occurs on an ordinary semistable surface wall.

Let $\pi:Y\to X$ blow up $x$, choose $y\ne x$, and write $C$ for the exceptional divisor. On $E(3)$ choose

$$
\psi\in H^0(X,K_X),\qquad \psi(x)\ne0.
$$

Such a section exists because $K_X=F$ is basepoint-free. Set

$$
E=\mathcal O_Y(-C)\oplus\pi^*I_y.
$$

This is torsion-free, has determinant $-C$ and second Chern class one, and satisfies

$$
R^1\pi_*E=0,\qquad
\operatorname{Hom}(E,\mathcal O_C(-1))=
\operatorname{Hom}(E,\mathcal O_C(-2))=0.
$$

Moreover

$$
\pi_*E=I_x\oplus I_y
$$

is Gieseker semistable: the two rank-one factors have identical Hilbert polynomials. Hence it belongs to the divisible surface wall under discussion.

Since $K_Y=\pi^*K_X+C$, there is a nonzero trace-free nilpotent field

$$
\phi:\pi^*I_y\xrightarrow{\ \psi\ }
\pi^*K_X=\mathcal O_Y(-C)\otimes K_Y,
\qquad
\phi|_{\mathcal O_Y(-C)}=0.
\tag{7}
$$

Its pushforward has an off-diagonal map $I_y\to K_X$. At $x$, the source is $\mathcal O_{X,x}$ and the map is multiplication by the unit $\psi(x)$. Its image therefore does not lie in $I_xK_X$. Consequently it does not define a Higgs field

$$
I_x\oplus I_y\longrightarrow (I_x\oplus I_y)\otimes K_X.
$$

The actual target of the pushed morphism is instead

$$
\pi_*(E\otimes K_Y)
=K_X\oplus I_yK_X,
$$

whose first summand is larger. Thus ordinary pushforward of the perverse sheaf is not a functor from these wall Higgs objects to base $K_X$-Higgs pairs. Surface endpoint isomorphisms alone cannot establish that Higgs endpoint identification, and base Higgs boundedness cannot be invoked through this naive pushforward.

The example does not obstruct the threefold flop equivalence, which retains the missing exceptional information. It also does not affect the proved mixed fixed-locus trace reduction. It singles out the extra compatibility that the genuine threefold construction must provide.

## Uniform support for the properness test

The [nilpotence note](perverse-nilpotence.md) advances the actual KLT properness axiom for the common-heart route. The wall stability (6) has precisely the two properties used there: a nonzero rank-zero idempotent component has positive wall polynomial, and the leading positive-rank comparison is the ordinary nef $H$-slope comparison.

In the rank-two $E(3)$ zero-flux case, take $H=\pi^*(B+\beta F)$. Then $K_YH=1$ and every relevant positive-rank factor has slope zero. For a rank-two torsion-free Higgs quotient, a destabilizing line of integer degree $d\ge1$ could fail to be invariant only through a map to the other line tensored with $K_Y$. That would require $2d\le1$. Hence the underlying quotient is already ordinary slope semistable, and the ordinary Bogomolov lower bound suffices.

For an adjacent wall put $E'=E(-mC)$, $k_m=c_1(E')C$, $D=c_1(E)^2-4\operatorname{ch}_2(E)$, and let $\ell$ be the generic curve length of its exceptional torsion. The note proves

$$
\ell^2+(2k_m+2)\ell\le D,
\qquad
\phi^{2+\ell}=0
\tag{8}
$$

for every relevant torus-fixed object. The bound also applies to the subtori $T_w\subset T_{\mathrm{Higgs}}\times T_{\mathrm{master}}$ required by KLT's pole-cancellation lemma: their projection to the Higgs torus is nontrivial, and (8) is independent of their character weights.

Consequently these fixed objects are modules over one finite coherent algebra $\mathcal A/\mathcal I_+^M\mathcal A$ on the projective surface, for a uniform $M$ on the fixed finite charge set. Its module condition cuts out a closed locus in an ordinary projective Quot scheme; flags and a projectivized master line remain projective constructions.

The remaining properness step is therefore specific: identify the intended KLT framed and master semistability loci with the GIT semistability loci in this projective construction. Once that identification is made, the quotient proves properness. Boundedness or the support bound alone is not being substituted for this step. The mixed operational wall operation and its numerical rigidity are separately developed in [the exceptional extension note](exceptional-extension-operator.md).

## Idempotent form of the coarse wall

There is a way to separate the degenerate coarse wall from the faithful auxiliary framing. Normalize an adjacent wall by tensoring so that its exceptional object is $S=\mathcal O_C(-1)$ and its common-heart generator is $\mathcal O_Y(C)\oplus\mathcal O_Y$. Let $e_0$ be the idempotent for the second summand. The corresponding conifold algebra has

$$
e_0\mathcal A e_0=\mathcal R,
\qquad
\mathcal A/\mathcal A e_0\mathcal A\cong\mathbb C_x,
\tag{9}
$$

where $\mathcal R$ is the central Rees algebra. The second statement is also visible in the two-vertex conifold quiver: deleting vertex zero and every incident arrow leaves the single exceptional vertex with no loop. These identities persist after the central nilpotence quotient, with corner algebra $\mathcal R_M$.

At this wall the bundle $G$ is $\mathcal O_Y$, so its polynomial is the Hilbert polynomial of

$$
M_0=e_0M.
$$

For every coherent $\mathcal R_M$-submodule $N_0\subset M_0$, form the image

$$
N=\operatorname{im}\!\left(
\mathcal A_M e_0\otimes_{\mathcal R_M}N_0\longrightarrow M
\right).
$$

It is a coherent $\mathcal A_M$-submodule, and $e_0N=N_0$. Conversely, the $e_0$ component of every $\mathcal A_M$-submodule is an $\mathcal R_M$-submodule. Rank and the wall polynomial both depend only on this component. Consequently

$$
\boxed{
M\text{ is coarse-wall semistable}
\iff
M_0\text{ is Gieseker semistable as an }\mathcal R_M\text{-module}.
}
\tag{10}
$$

Subobjects with $e_0N=0$ are precisely exceptional objects and have equality in the coarse wall inequality. They are retained and are distinguished later by the auxiliary framing stability.

Since $\mathcal R_M$ is a finite commutative algebra over the projective surface, $M_0$ is a coherent sheaf on a projective scheme. Its fixed-polynomial Gieseker moduli is therefore the ordinary projective semistable sheaf moduli problem, including divisible classes. This gives a precise projective base for a relative construction of the exceptional completion and flags, rather than trying to encode surface rank by arbitrary section-space dimension vectors.

The relative completion still requires a proof. The counit

$$
\mathcal A_Me_0\otimes_{\mathcal R_M}M_0\longrightarrow M
$$

has kernel and cokernel annihilated by $e_0$, hence supported in the exceptional simple category by (9). Write the source as $U$. Over the bounded family of $M_0$, the coherent sheaves $U$ form a bounded family. A kernel $S^{\oplus k}\subset U$ has $k\le\dim\operatorname{Hom}_{\mathcal A_M}(S,U)$, uniformly bounded; the fixed class of $M$ then bounds the cokernel multiplicity as well. Thus only finitely many exceptional kernel/cokernel dimensions occur.

The other idempotent component of $M$ itself is generally not finite-dimensional; it agrees with the Morita-determined positive-rank component away from the node. A finite relative representation or Grassmannian presentation must therefore account for these exceptional kernels and cokernels, rather than treating the entire other component as a finite vector space.

One adjacent case is now proved in families. If $\operatorname{Hom}(M,S)=0$, the counit is surjective, since a nonzero exceptional cokernel would have a quotient $S$. Conversely, every quotient of $U$ has this vanishing. The closed $\mathcal A_M$-module Quot scheme of $U$ is projective even when $U$ is not flat over the base family. Select its open-and-closed part where the $e_0$ Hilbert polynomial equals that of $M_0$. The surjection $M_0\to e_0M$ then has zero kernel on every fiber and is an isomorphism universally. This is a projective family presentation of the generated chamber, as proved in [the finite algebra note](finite-algebra-git.md).

The naive coinduced presentation does not commute with base change, as the same note demonstrates explicitly. Its completed repair uses a finite locally free presentation of the corner bimodule, flat families $C_0,C_1$, and a closed kernel-Quot construction computing the fresh fiberwise Hom after every base change. Thus both generated and cogenerated completion functors are projective in families. The [pushout wall construction](pushout-wall.md) also proves projectivity for a single coarse-wall Joyce–Song pair, by an exact stability equivalence with a coherent-source pair on the corner. The counterexamples remain useful diagnostics of the invalid presentations. Matching the full flag and master inequalities with the actual Hilbert–Mumford stability remains unresolved.

## Equivariant grading in a finite presentation

Once a bounded module/flag presentation by finite-dimensional section spaces is fixed, torus-fixed lifts do not introduce an additional infinite grading problem. Fix one subtorus $T_w$ from KLT's properness axiom and choose bases of its weight spaces. Every nonzero matrix entry of a homogeneous algebra or framing arrow imposes an equation

$$
a_i-a_j=b_{ij},
$$

where the right side is the known $T_w$-weight of that arrow. The orientation and nonzero master-line coordinates impose further integer linear equations on the $a_i$. All coefficients belong to a finite set because the dimensions, arrows and determinant-line exponents have been fixed.

There are finitely many patterns of nonzero matrix entries. For each pattern, a nontrivial homogeneous kernel of this system, after quotienting the common scalar where necessary, would exponentiate to a positive-dimensional diagonal automorphism group of the framed master object. This contradicts its finite stabilizer. Hence each pattern has at most one normalized rational weight list. Passing to the finite torus cover required to realize that list gives an actual equivariant lift.

Therefore, for each fixed $T_w$, only finitely many normalized equivariant grading types occur. A bound uniform in the integers defining all possible $T_w$ is unnecessary: properness is required separately for each subtorus. The support bound (8), which is needed to choose the finite algebra, is uniform in those integers. This grading argument is conditional only on the finite presentation and the already required finite-stabilizer property; it does not replace the unresolved GIT stability identification.
