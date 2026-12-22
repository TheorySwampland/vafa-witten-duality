# Higgs endpoint of the perverse blowup wall

Date: 2026-11-15. Status: new endpoint proof for rank two on $E(n)$, $n\ge3$, awaiting independent review. The argument uses the common-heart stability and fixed-locus construction recorded in the companion notes. It does not identify an arbitrary intermediate pushforward with a Higgs sheaf on the base. The all-height extension uses [rank-two big-nef Higgs boundedness](rank-two-nef-boundedness.md), replacing the original height-three integer-gap shortcut.

## Result and convention

Let $p:Y\to X$ be the blowup of a point of a smooth projective surface, with exceptional curve $C$. Use the perverse heart whose coherent objects satisfy

$$
R^1p_*E=0,\qquad \operatorname{Hom}_Y(E,\mathcal O_C(-1))=0.
\tag{1}
$$

Its relative generator can be taken to be $G=\mathcal O_Y\oplus\mathcal O_Y(-C)$. The zero-exceptional-degree endpoint is equivalent, in families, to ordinary torsion-free Higgs sheaves on $X$, and this equivalence identifies their determinant/trace obstruction theories and ordinary Joyce–Song framings.

For the large-$m$ endpoint, take rank two on $X=E(n)$, $n\ge3$, and choose

$$
H=p^*(B+\beta F),\qquad \beta>n,
\qquad 2\beta-n>(n-2)^2,
\qquad K_YH=n-2,
\qquad c_1(E)H=0.
\tag{2}
$$

At a fixed charge, sufficiently large perverse twist $m$ gives the same Higgs semistability as twisted ordinary Higgs Gieseker semistability for $H-\epsilon C$, with $\epsilon>0$ sufficiently small. When the exceptional determinant is odd, the integral polarization $\widehat H=LH-C$, $L\gg0$, has odd determinant degree. In rank two, slope coprimality then removes the twist and gives the ordinary stable Higgs endpoint.

The large-$m$ proof below restricts all destabilizing tests to invariant subobjects. It does not infer Higgs stability from a surface moduli-space isomorphism.

## Pullback retains its exceptional torsion

For a torsion-free sheaf $F$ on the smooth surface $X$,

$$
Lp^*F=p^*F
\tag{3}
$$

is concentrated in degree zero. Locally, $F$ has a locally free resolution of length one. Its pulled-back first differential remains generically injective; its source is locally free on the integral smooth surface $Y$, so its kernel is zero. This proves (3).

The ordinary sheaf $p^*F$ can have torsion supported on $C$. It must not be replaced by its torsion-free quotient. Its derived class has first Chern class $p^*c_1(F)$, including this torsion.

The identities

$$
Rp_*\mathcal O_Y=\mathcal O_X,
\qquad
Rp_*\mathcal O_Y(C)=\mathcal O_X
\tag{4}
$$

follow from the standard blowup identity and

$$
0\to\mathcal O_Y\to\mathcal O_Y(C)\to\mathcal O_C(-1)\to0,
\qquad Rp_*\mathcal O_C(-1)=0.
$$

Projection formula gives $Rp_*p^*F=F$, and adjunction gives $\operatorname{Hom}(p^*F,\mathcal O_C(-1))=0$. Thus $p^*F$ is a coherent object of the heart (1).

Conversely, let $E$ be a coherent perverse object with $F=p_*E$ torsion-free. The perverse counit theorem gives

$$
0\to\mathcal O_C(-1)^{\oplus k}\to p^*F\to E\to0.
\tag{5}
$$

See [KT, `propdefpervcoh`](source/kt-2107.08155v1/README.md) and [Yoshioka, Proposition 2.9](source/yoshioka-1411.4955v2/README.md). If $c_1(E)C=0$, taking the first Chern class in (5) forces $k=0$. Therefore

$$
\boxed{E=p^*F.}
\tag{6}
$$

Positive semistable objects at this endpoint have no negative ordinary cohomology: such cohomology, shifted by one, is a rank-zero perverse subobject of positive generator Hilbert polynomial and contradicts purity. Their pushforward is torsion-free for the same rank-zero subobject reason. Thus (6) applies to the endpoint semistable objects, rather than being an additional condition imposed afterwards.

## Every endpoint Higgs field descends

For perfect $F,F'$ on $X$, derived adjunction and (4) give canonical identifications

$$
R\operatorname{Hom}_Y(Lp^*F,Lp^*F')
\cong R\operatorname{Hom}_X(F,F'),
\tag{7}
$$

$$
R\operatorname{Hom}_Y(Lp^*F,Lp^*F'\otimes K_Y)
\cong R\operatorname{Hom}_X(F,F'\otimes K_X).
\tag{8}
$$

Here $K_Y=p^*K_X\otimes\mathcal O_Y(C)$. The Higgs field corresponding to $\psi:F\to F K_X$ is explicitly

$$
p^*F\xrightarrow{p^*\psi}p^*(F K_X)
\xrightarrow{\,s_C\,}p^*F\otimes K_Y,
\tag{9}
$$

where $s_C$ is the canonical section of $\mathcal O_Y(C)$. Equation (8) proves that every Higgs field on $p^*F$ has this form, uniquely. It preserves trace zero and nilpotence.

This is a special assertion for (6). For a general intermediate perverse object, $p_*(E K_Y)$ need not equal $p_*E\otimes K_X$; the counterexample in [the operational wall note](operational-blowup-wall.md) remains valid.

## Stability at zero exceptional degree

Take the generator $G=\mathcal O_Y\oplus\mathcal O_Y(-C)$. Equations (4) imply

$$
Rp_*(G^\vee\otimes p^*F)=F^{\oplus2},
\qquad
P_G(p^*F;n)=2P_{H_0}(F;n).
\tag{10}
$$

Thus the reduced generator polynomial is the ordinary reduced Hilbert polynomial on $X$. This is the explicit choice of the generator in Yoshioka's Proposition 2.9 with untwisted base stability.

If $F'\subset F$ is a saturated $\psi$-invariant subsheaf, its quotient $Q$ is torsion-free. Equation (3) for $Q$ makes

$$
0\to p^*F'\to p^*F\to p^*Q\to0
\tag{11}
$$

an exact sequence of sheaves and of perverse objects. Equation (9) makes it a Higgs-compatible sequence. Therefore every base destabilizer produces an endpoint destabilizer with the same reduced polynomial.

Conversely, saturation in the actual perverse module category preserves the Higgs action. One concrete way to see this at (6) is to use the two generator vertices. By (10), both underlying vertex sheaves are $F$. A positive-rank submodule has the same generic subspace at both vertices away from $x$. Saturate that subspace in $F$ to obtain $F'$. The quotient $F/F'$ is torsion-free; the action maps preserve $F'$ because they preserve its generic subspace. In particular $F'$ is $\psi$-invariant. Its two vertices give exactly the submodule corresponding to $p^*F'$.

Passing from the original submodule to this saturation adds only a lower-dimensional quotient with nonnegative generator Hilbert polynomial. The reduced polynomial can only increase. Rank-zero submodules are absent because both vertices of (10) are torsion-free. Thus every possible endpoint destabilizer is bounded above by a pullback destabilizer from the base. Equations (10)–(11) prove equivalence of semistability, stability and equal-polynomial filtrations.

This argument can also be phrased as Yoshioka's proof: saturated perverse torsion-free subobjects and quotients have nonnegative exceptional intersection, and their sum has intersection zero, forcing both to be pullbacks. The vertex description makes preservation of the Higgs structure explicit.

## Family, trace and pair comparison

The construction is valid over nonreduced parameter schemes. For a flat family of torsion-free $F$, derived pullback has fibers concentrated in degree zero by (3); the relative flatness criterion consequently makes $Lp^*F$ a flat sheaf family. Conversely, perverse pushforward is concentrated in degree zero and commutes with base change on the endpoint. The counit (5) has zero kernel on every fiber at exceptional degree zero and is therefore an isomorphism in families.

The maps (7)–(8) commute with composition and with the universal Higgs fields. Hence they identify the actual spectral triangles

$$
R\operatorname{Hom}_{\operatorname{Tot}K}(\mathcal E,\mathcal E)
\to R\operatorname{Hom}(E,E)
\xrightarrow{[\phi,-]}
\kappa^{-1}R\operatorname{Hom}(E,EK)
\to[1]
$$

on the two surfaces. These are functorial universal-complex maps, so they also identify the Atiyah obstruction morphisms. Scalar multiplication, determinant and trace commute with the identifications; $R\Gamma(\mathcal O_Y)=R\Gamma(\mathcal O_X)$ and $H^0(K_Y)=H^0(K_X)$. The determinant/trace symmetric reductions and their scalar rigidifications therefore agree, not merely their $K$-classes.

For the ordinary base framing,

$$
R\Gamma\bigl(Y,p^*F(nH)\bigr)
=R\Gamma\bigl(X,F(nH_0)\bigr).
\tag{12}
$$

Its sufficiently large exact global-section functor, pair stability and symmetrized pair obstruction theory are identified. The framing-independence master in [the full-flag note](full-flag-master.md) compares it with the generator framing. Consequently this endpoint is the total generalized base VW invariant, including divisible classes.

## Torsion disappears at large m

Now impose (2), rank two, and a fixed numerical charge. Write

$$
D(E)=4c_2(E)-c_1(E)^2,
\qquad k_m=c_1(E)C+2m.
$$

The actual common-heart Higgs stability has the leading nef slope condition and the exceptional purity condition used in [the nilpotence note](perverse-nilpotence.md). The [all-height big-nef estimate](big-nef-higgs-bound.md) makes the discriminant of its torsion-free Higgs quotient nonnegative under (2). Its exceptional torsion multiplicity therefore satisfies

$$
\ell^2+(2k_m+2)\ell\le D(E).
\tag{13}
$$

Thus if $k_m\ge0$ and $2k_m+3>D(E)$, no positive $\ell$ is possible. Every such endpoint object is an ordinary torsion-free Higgs sheaf, slope-semistable for $H$.

The fixed-charge family of these $\mu_H$-Higgs-semistable torsion-free sheaves is bounded by [the rank-two big-nef theorem](rank-two-nef-boundedness.md). Its proof separates Higgs-stable objects, which stay semistable at one fixed nearby ample polarization, from strictly semistable objects, which are extensions of bounded rank-one families. The underlying sheaves need not be ordinary $\mu_H$-semistable. This supplies the bounded-family input in the argument of [Yoshioka, Proposition 2.6, `prop:big-m`](source/yoshioka-1411.4955v2/README.md), directly for the Higgs objects at every height.

## Uniform invariant subobject test

Consider saturated Higgs-invariant rank-one subsheaves $J\subset E$ in this bounded family with

$$
\mu_H(J)=\mu_H(E),\qquad E/J\text{ torsion-free}.
$$

Put $\delta=2c_1(J)-c_1(E)$ and write the rank-one factors as line bundles tensored with ideals of finite lengths $a,b$. The exact identity

$$
D(E)=4(a+b)-\delta^2,\qquad \delta H=0
$$

and Hodge index give finitely many $\delta$ and bounded lengths. Thus $J$ and $E/J$ lie in finitely many Picard/Hilbert families, independently of ordinary semistability of $E$. The detailed boundedness statement, including every invariant subobject rather than one chosen filtration, is proved in [the big-nef boundedness note](rank-two-nef-boundedness.md).

Since $-C$ is relatively ample, relative Serre vanishing and generation give one $m_0$ such that, for every $m\ge m_0$, all these $E,J,E/J$, after twisting by $\mathcal O_Y(-mC)$, belong to the required coherent perverse heart. Consequently a Higgs-invariant exact sheaf sequence $0\to J\to E\to E/J\to0$ is also exact in the corresponding threefold perverse heart.

There is no hidden assumption that tensoring by $K_Y$ is exact on that heart. If $A\subset E$ is an arbitrary perverse Higgs subobject, ordinary cohomology of its perverse cokernel gives

$$
0\to K\to A\to I\to0,
\qquad I=\operatorname{im}_{\operatorname{Coh}}(A\to E).
$$

Here $A,I$ belong to the coherent part of the torsion pair, and $K$ to its negative part. The coherent part is quotient-closed. Rotating the triangle therefore gives a perverse exact sequence

$$
0\to A\to I\to K[1]\to0.
\tag{14}
$$

Hence $P_G(A)\le P_G(I)$ after division by their common rank. The ordinary image $I$ is Higgs invariant. Its ordinary saturation $J\subset E$ is invariant as well: the induced map into $(E/J)K_Y$ vanishes generically and that target is torsion-free.

For a potentially destabilizing $A$, the leading $H$-slope and $\mu_H$-Higgs-semistability force $J$ to have the same $H$-slope as $E$: both $I$ and $J$ are invariant, so Higgs semistability supplies precisely the required inequality. Thus $J$ is among the bounded families already put in the heart. The quotient $J/I$ belongs to its coherent torsion-pair part because it is a quotient of $J$. Therefore

$$
0\to I\to J\to J/I\to0
\tag{15}
$$

is perverse exact, and $P_G(I)\le P_G(J)$. Every destabilizing perverse invariant test is consequently bounded above by a saturated ordinary invariant test. The converse tests are available by uniform relative Serre.

These statements hold in the actual threefold heart. For the relative generator $P_V=\rho^*P_Y$, affine pushforward from the contraction target identifies

$$
Rq_*R\mathcal Hom(P_V,\mathcal E)
\quad\text{with}\quad
Rp_*R\mathcal Hom(P_Y,\rho_*\mathcal E)
$$

after forgetting the central Higgs action. The affine forgetful functor is exact and faithful, so concentration and the perverse image construction above are inherited by the Higgs modules.

## The large-m numerical comparison

Let $\gamma$ be the fixed twisting class of the initial perverse generator; the explicit choice above has $\gamma=-C/2$. For a saturated equal-$H$-slope invariant $J$, put

$$
a=\frac{c_1(J)}{r_J}-\frac{c_1(E)}2,
\qquad
b=\frac{\chi_\gamma(J)}{r_J}-\frac{\chi_\gamma(E)}2.
$$

Generator normalization changes $\chi_\gamma/r$ only by a class-independent constant, which cancels in $b$. The perverse twisted constant comparison is exactly

$$
b-m(aC).
\tag{16}
$$

For the ample polarization $H-\epsilon C$, the ordinary twisted reduced-polynomial comparison is the lexicographic pair

$$
(-\epsilon(aC),b).
\tag{17}
$$

The finite set of classes permits a single choice

$$
m>\max_{aC\ne0}\left|\frac{b}{aC}\right|.
$$

Then (16) and (17) have the same sign, including strictness and equality. Equations (14)–(15) prove that the comparison using these saturated invariant objects is exactly the comparison in the perverse Higgs heart.

Choose $\epsilon$ before every positive proper crossing time in the finite rank-two wall set from [the big-nef boundedness note](rank-two-nef-boundedness.md). Its proof uses $D(E)=4(a+b)-\delta^2$ and uniform Hodge negativity on the compact positive-cone segment $H-\epsilon C$. Thus no wall with unequal limiting $H$-slopes accumulates at $H$. A vector perpendicular to the whole segment is a persistent equality, allowed here and handled by $aC=0$ in (16)–(17). Ordinary $H-\epsilon C$ Higgs-semistability implies $\mu_H$ Higgs-semistability, placing this side in the same bounded Higgs family. Only the equal-$H$-slope invariant tests enter the remaining comparison.

This proves the actual Higgs version of Yoshioka's Proposition 2.6 for the present fixed rank-two charge on every $E(n)$, $n\ge3$, under (2). All choices can be made uniformly for a finite decomposition-closed collection of charges; rank-one factors require only the elementary Picard/Hilbert boundedness. It proves equality of the classical semistable loci and their families; both sides are open substacks of the same Higgs object stack, so their universal complexes and trace-reduced obstruction theories coincide on this common endpoint.

## Ordinary endpoint and framing

Take $\epsilon=1/L$ and $\widehat H=LH-C$. If $c_1(E)=kC$ with $k$ odd, then

$$
c_1(E)\widehat H=k
$$

is odd. No rank-one subsheaf can have the same $\widehat H$-slope as a rank-two sheaf. Hence Higgs slope semistability is stability, and twisted Higgs Gieseker semistability agrees with ordinary Higgs Gieseker stability. The fixed twisting class in (16) therefore has no effect on this odd-exceptional endpoint.

The ordinary large-twist Joyce–Song source can be chosen among the actual generator types. At wall index $m$, its pullback-line type is

$$
\mathcal O_Y(mC)\otimes p^*\mathcal O_X(-mLH_0)
=\mathcal O_Y(-m\widehat H).
\tag{18}
$$

Since the endpoint family is bounded and $\widehat H$ is ample, sufficiently large $m$ makes this the ordinary exact framing. The other generator type differs by one exceptional twist and is uniformly regular as well. The source-sum framing-independence master uses the two generator types with one repeated; [the full-flag construction](full-flag-master.md) treats precisely these fixed positive multiplicities. Thus (18) identifies the generator-defined total invariant with the ordinary total VW invariant at the large-$m$ endpoint.

The zero-exceptional endpoint and this odd-exceptional endpoint are consequently genuine Higgs endpoints with the required family, determinant/trace and framing identifications. Together with the [adjacent-wall word](adjacent-wall-word.md) and the [mixed numerical operator](exceptional-extension-operator.md), they supply the endpoint input for the total rank-two blowup assembly. Subtracting the known vertical terms is an operation at these ordinary endpoints, not at an arbitrary intermediate perverse framing.
