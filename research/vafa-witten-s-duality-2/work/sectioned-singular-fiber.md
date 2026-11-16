# Rank-two algebraic sector with arbitrary singular fiber

Date: 2026-11-15. Status: new complete algebraic-sector evaluation for arbitrary singular fibers, and full rank-two S-duality for integral singular fibers, awaiting independent review. Reducible or additive fibers are allowed in the algebraic theorem. For the full PSU theorem the argument below allows nodal and cuspidal fibers; targets with reducible fibers retain a separate twisted-transport issue.

## Result

Let $f:X\to\mathbb P^1$ be a relatively minimal smooth projective elliptic surface with a section $B$, with $H_1(X,\mathbb Z)=0$ and $n=\chi(\mathcal O_X)\ge3$. Let $F$ be its fiber class. No condition is imposed on its singular fiber types. A section excludes multiple fibers. The canonical bundle formula and adjunction give

$$
K_X=(n-2)F,\qquad F^2=0,\qquad BF=1,\qquad B^2=-n.
\tag{1}
$$

Every rank-two algebraic sector has the same value as on the sectioned nodal family, for every polarization and algebraic representative. In particular,

$$
\boxed{I_{X,c}=0\qquad(cF\equiv0\pmod2),}
\tag{2}
$$

including the generalized zero-flux series. Put

$$
D_0=\eta(\tau/2)^{-12n},\qquad
D_1=\eta((\tau+1)/2)^{-12n},\qquad
D_2=\eta(2\tau)^{-12n}.
$$

Then the target SU normalization is

$$
\boxed{
\mathsf{VW}^{SU(2)}_{X,c}=
\begin{cases}
\dfrac14\bigl(D_0+i^{c^2}D_1\bigr),&cF\text{ odd},\\[4pt]
\dfrac{(-1)^n}{16}D_2,&c\equiv0\pmod2,\\[4pt]
-\dfrac{(-1)^n}{16}D_2,&c\equiv F\pmod2,\\[4pt]
0,&cF\text{ even},\ c\not\equiv0,F\pmod2.
\end{cases}}
\tag{3}
$$

The first Chern class is integral and algebraic. Thus every algebraic sector has absolute cusp convergence and holomorphic continuation to the upper half-plane on this larger surface class. If every fiber is integral, the nonalgebraic terms are also evaluated by the projective-family argument below. In that case the full rank-two target holds, including the S-transformation and both analytic clauses, even if cuspidal fibers occur or the $j$-invariant is identically zero. For targets with reducible fibers, formula (3) alone does not evaluate the nonalgebraic terms in the PSU Fourier sum.

## Seiberg–Witten input without a nodality hypothesis

Choose $n-2$ distinct smooth fibers. Their disjoint union is a reduced canonical divisor by (1). [Göttsche–Kool, proved Lemma `lemm3`](source/gk-1703.07196v4/main.tex) states that on a surface with $b_1=0$, $p_g>0$ and a reduced canonical divisor with disjoint irreducible components, the basic classes are the subset sums of those components, with the specified multiplicities and signs. Each smooth fiber has trivial normal bundle and $h^0(N_{F/X})=1$. Consequently

$$
\operatorname{SW}(lF)=(-1)^l\binom{n-2}{l},
\qquad 0\le l\le n-2,
\tag{4}
$$

and there are no other basic classes. This use of the lemma is proved independently of the conjectural formula discussed later in that source. Reducible singular-fiber components do not add basic classes to (4).

The actual vertical formula therefore has exactly the same specialization as in [the explicit elliptic formula](explicit-formula.md). In rank two its only nonzero fluxes are $0$ and $F$, with the two vertical values in (3). The primitive fiber condition follows from $BF=1$.

## Even determinant outside zero flux

The [extra-Picard comparison](extra-picard-horizontal.md) applies unchanged once (4) is known. Here is the only polarization modification needed for a reducible-fiber target.

For a fixed charge with $c\bmod2\ne0$, choose a compact neighborhood of an arbitrary ample class $A$, rather than of $B+\beta F$. The ordinary rank-one wall normals $\zeta=2D-c$ satisfy $\zeta^2\ge-\Delta$, and cannot vanish because $c\bmod2\ne0$. Hodge index bounds their lattice norm on that neighborhood. A generic integral ample class there therefore makes every slope-semistable sheaf of the charge slope-stable. The same choice works under all tensor shifts because both $\Delta$ and the wall normal are unchanged.

After tensoring, assume $cF=0$. The comparison with the explicitly nodal auxiliary surface uses determinants

$$
c''=c+2B+2kF,\qquad
c'=a+mF'+2B',
$$

where the auxiliary norm and odd $m$ are chosen as in the cited comparison. The universal Mochizuki inputs depend only on $c^2,cB,n$ and the Seiberg–Witten data (4). They therefore agree exactly with the nodal comparison. Since $FH>0$ for every ample $H$, taking $k$ large makes the required determinant degrees and Euler characteristic positive even though $B+\beta F$ need not be ample on the target. Stable equals semistable by the chosen chamber.

The auxiliary invariant is zero by the already proved twisted comparison. Mochizuki universality gives zero on $X$. Tensoring back is an isomorphism of the chosen stable moduli and obstruction theories. Full VW polarization and representative invariance, with the explicit vertical contribution subtracted, yields (2) for every nonzero even-fiber flux.

## Zero flux from an arbitrary target blowup

Blow up a point on a smooth fiber away from $B$, with exceptional class $e$. The all-height comparison determinant on the target is

$$
c''=2B+(m-2k)F+e,\qquad
C_2=N+m-n-2k,
\tag{5}
$$

with $m$ even and large. Use an arbitrary integral ample $A$ on $X$ and the ample class $\widehat H=LA-e$ for sufficiently large even $L$. Then $c''\widehat H$ is odd. It tends to infinity with $m$ because $AF>0$. Thus stable equals semistable, and all large-determinant hypotheses of the proved Mochizuki formula hold.

The basic classes upstairs are $lF+\epsilon e$, with $\epsilon=0,1$, and the same coefficients as on the nodal comparison blowup. For the norm-$-8k$ auxiliary determinant in [the all-height exceptional proof](all-height-exceptional.md), the seven inputs are exactly

$$
(-\epsilon,\ 2l-\epsilon,\ 4m-4n-8k-1,\ -\epsilon,\ 2n-5,\ -1,\ n).
\tag{6}
$$

Thus that proof gives $\widehat I_e=0$ on this arbitrary singular-fiber target as well. Its auxiliary comparison surface remains nodal; no twisted vanishing on the target is used. Tensoring $c''$ by $-B$ and then an integral fiber power preserves slope coprimality and gives the determinant $e$ with the desired charge $N$.

Apply [the generalized total blowup theorem](general-blowup.md) and subtract the independently proved vertical blowup formula. This gives

$$
0=\widehat I_e=\frac{\Theta_{A_1,1}}{\eta^2}I_{X,0}.
$$

The factor has leading term $2q^{1/6}$ and is formally invertible after that monomial is removed. Hence $I_{X,0}=0$. This completes (2) without transporting a divisible determinant through a degeneration.

## Odd fiber degree by numerical comparison

Take any algebraic determinant of odd fiber degree. Full normalized tensor invariance first reduces it to $cF=1$, since a tensor power of $B$ changes $cF$ by an even integer. Its vertical term is zero, so the horizontal series itself is invariant under these normalized tensor operations.

Wu's formula with (1) gives $c^2\equiv n\pmod2$. On a sectioned nodal comparison surface $X'$ of the same height, choose

$$
b=B'+kF',\qquad k=\frac{c^2+n}{2}.
$$

Then $bF'=1$, $b^2=c^2$, and $bK_{X'}=cK_X=n-2$.

Choose an ample class $H$ on $X$ with $cH$ odd. Such a class exists: start with any ample $A$ and replace it by $A+tF$ for a sufficiently large nonnegative integer $t$ of the required parity. This remains ample because $F$ is nef and changes $cH$ by $t$. Choose an odd-degree ample class on $X'$ similarly. Both moduli problems are slope-coprime at every charge.

For a fixed $N$ and $m\gg0$, compare

$$
(c+2mF,N+m),\qquad
(b+2mF',N+m).
\tag{7}
$$

The two squares are $c^2+4m$, their canonical pairings are $n-2$, their Euler characteristics agree and grow linearly with $m$, and their virtual dimensions are both $4N-c^2-3n$. Every basic class $lF$ pairs with either determinant as $l$. Thus all seven universal inputs and the second Chern index in the proved Mochizuki formula agree. The large-degree hypotheses hold because $FH,F'H'>0$.

Consequently their virtual Euler numbers agree. Tensoring by $-mF$ and $-mF'$ is an actual isomorphism of the chosen stable moduli, so the original fixed-charge invariants agree. The evaluated nodal odd-fiber series is the first line of (3). The phase $i^{c^2}$ is invariant under every rank-two determinant tensor shift because $(c+2L)^2-c^2=4(cL+L^2)$ is divisible by four.

## Complete theorem for integral fibers

Assume now that every fiber is integral. Besides smooth fibers, the possible singular fibers are nodal or cuspidal. The surface is its own smooth Weierstrass model. [Miranda's construction, Introduction and §II](https://www.math.colostate.edu/~miranda/preprints/weierstrassfibrations.pdf), contracts exactly the components disjoint from the section; with integral fibers there is nothing to contract. [Lönne's smooth-Weierstrass parameter construction](https://pmc.ncbi.nlm.nih.gov/articles/PMC8901525/) explicitly realizes this locus as the discriminant complement in the space of Weierstrass coefficients and provides its family of smooth projective surfaces.

Concretely, write

$$
y^2z=x^3+A(t)xz^2+D(t)z^3,
\qquad
(A,D)\in H^0(\mathbb P^1,\mathcal O(4n))
\oplus H^0(\mathbb P^1,\mathcal O(6n)).
\tag{8}
$$

Let $U$ be the nonempty open set where the total Weierstrass surface is smooth and the generic fiber is elliptic. It is an open subset of an irreducible affine space, hence connected. It contains the given surface, and also the dense nodal locus where $4A^3+27D^2$ has simple roots. The universal equation is a smooth projective surface family over $U$, with global section and fiber divisor classes $B,F$. The affine coefficient presentation can be used before taking any moduli quotient, so neither a universal-family obstruction nor monodromy quotient is being suppressed.

Choose an integer $\beta>n$ and set $H=B+\beta F$. This is ample on every fiber of this family. Indeed $H^2=2\beta-n>0$, $HB=\beta-n>0$, and a curve distinct from $B$ has $BC\ge0$. If it is horizontal, then $FC>0$, giving $HC>0$; if vertical, integrality makes it a fiber and $HC=1$. Nakai–Moishezon proves ampleness. Since the line bundle is defined on the universal family and ample on every fiber, it is relatively ample. This verifies the projectivity and polarization hypotheses needed for virtual comparison.

Take any nonalgebraic rank-two flux on the given member. The [comparison without coprimality](twisted-comparison-without-coprimality.md) transports it through this connected smooth projective family to an accessible nodal member and algebraizes it nearby. The accessible point exists by the elliptic example in the supplied [BGJK source, §5.1](../input/arxiv-2308.02288v2/source/main.tex): at a member with no reducible fibers and nonzero $j$-invariant, Cox's infinitesimal description supplies a class with surjective Noether–Lefschetz map. Such members occur in the nodal open set. The initial surface need not satisfy this condition pointwise, so the argument includes the $j\equiv0$ cuspidal case.

The algebraic comparison value is given by (3), with the invariant vertical term absent as proved in the no-coprimality comparison. Fiber degree, square, the section-fiber lattice and all Seiberg–Witten data are parallel transported in this family. Thus every nonalgebraic flux has the same normalized series as its counterpart in the established nodal formula: odd-fiber fluxes have the eta combination, and even-fiber nonalgebraic fluxes vanish. The algebraic sectors already have those same values by (3).

Consequently the entire finite Fourier table is exactly [the completed all-height table](extra-picard-horizontal.md) with $I=0$. Its eta and Gauss identities prove the required S-law and its analytic clauses for every algebraic electric class on this integral-fiber surface. The argument does not require all electric classes to stay algebraic along the path: the algebraic sectors were evaluated directly on the target, while the nonalgebraic fluxes are transported individually. By [blowup transfer](blowup-s-duality.md), the full theorem holds on every finite sequence of point blowups of such a surface, with arbitrary centers.

## Remaining twisted issue

For targets with reducible fibers, the argument evaluates every algebraic sector but does not yet evaluate every nonalgebraic one. It does not assert that a sectioned family with reducible fibers admits a relatively ample class in $\langle B,F\rangle$: every component disjoint from $B$ has zero intersection with that lattice. Therefore the nodal family's coprime PGL deformation argument cannot simply be quoted with its old polarization.

A full PSU extension still needs a valid transport or direct evaluation of nonalgebraic fluxes on these targets. One possible route is a polarized Noether–Lefschetz comparison whose actual base family permits the requisite algebraic lift and whose endpoint remains in an evaluated elliptic family. A statement that the underlying smooth surface deforms to a nodal one is insufficient by itself to supply that relative polarization and virtual invariant comparison.

The remaining distinction is therefore reducible versus integral fibers, not nodal versus cuspidal fibers. The complete algebraic result holds with arbitrary singular fibers, while the full rank-two S-law currently follows here for the integral-fiber family and its point blowups. A target with reducible fibers still needs the extra nonalgebraic comparison.
