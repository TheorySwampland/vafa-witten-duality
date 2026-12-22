# General Higgs endpoint on a blowup

Date: 2026-11-15. Status: new all-rank endpoint theorem, awaiting independent review. It uses the established canonical-Higgs discriminant and boundedness results and the actual perverse module stability. The global all-rank master construction and exceptional-operator assembly are separate inputs; this note does not assert S-duality or the complete blowup formula.

## Endpoint theorem

Let $p:Y\to X$ be the blowup of a smooth complex projective surface at one point, with exceptional curve $C$. Let $H_0$ be an integral ample divisor and set $H=p^*H_0$. The requested application has $p_g(X)>0$ and $H^1(\mathcal O_X)=0$. The stability comparisons below do not use these cohomological assumptions; they ensure the intended reduced VW application has the established trace-cosection and framing comparison.

Fix any finite collection of positive-rank Chern characters, in arbitrary ranks. There are an even integer $L\gg0$ and a perversity bound $m_0$ with the following properties. Put

$$
\widehat H=LH-C,
\qquad
G_L=(\mathcal O_Y\oplus\mathcal O_Y(-C))
\otimes p^*\mathcal O_X(LH_0/2),
\qquad G_{L,m}=G_L(mC).
\tag{1}
$$

Use the threefold perverse heart on $\operatorname{Tot}K_Y$ defined by the corresponding relative generator, and the $G_{L,m}$-Hilbert polynomial with respect to $H$. Semistability is tested on actual invariant subobjects in this heart.

* For every $m\ge m_0$, its positive-rank semistable locus of each fixed character is exactly the ordinary $\widehat H$-Gieseker-semistable canonical-Higgs locus on $Y$. Stable loci and equal-polynomial filtrations also agree. No coprimality assumption is needed.
* In chamber zero at a character $p^*v$ with zero exceptional first Chern class, the Higgs moduli problem is equivalent to ordinary $H_0$-Gieseker-semistable canonical-Higgs sheaves of character $v$ on $X$, via $Lp^*=p^*$ on torsion-free sheaves.
* These identifications hold in families and preserve the determinant/trace deformation cones. The ordinary Joyce–Song line framing occurs explicitly among the generator types at each endpoint.

The polynomial convention is

$$
P_{L,m}(E;n)=\chi_Y(G_{L,m}^\vee\otimes E(nH)).
\tag{2}
$$

Its rank-normalized comparisons are independent of the common factor $\operatorname{rank}G_{L,m}=2$. Compact Higgs sheaves are represented by their underlying sheaf $E$ on $Y$. Rank-zero perverse subobjects have positive generator Hilbert polynomial and are excluded by purity at positive rank.

## A small ample chamber in every rank

The [all-rank nef boundedness theorem](nef-higgs-boundedness.md) provides a finite set of possible equal-slope semistable two-factor decompositions along a compact positive-square segment

$$
H_t=H-tC,\qquad 0\le t\le\eta,
\qquad A_0=H-\eta C\text{ ample}.
$$

Choose a small rational $\epsilon\in(0,\eta)$ below all positive proper crossing values for these classes. Vectors perpendicular to the whole segment are retained as persistent equalities. Choose even $L$ with $1/L<\epsilon$ and $\widehat H$ ample. All choices can be made simultaneously for the specified finite charge set.

Two consequences of this choice are needed, including one stronger than stable-object persistence.

First, if $E$ is $H_{1/L}$-Higgs-slope-semistable, then it is $H$-Higgs-slope-semistable. Suppose otherwise. The set of parameters where this fixed $E$ is semistable is an intersection of closed intervals, hence is a closed interval. A subobject destabilizing at $H$ shows that its entry parameter $t_*$ is positive.

This entry is an actual wall. To verify attainment without a boundedness assumption, the ordinary maximal slopes of the fixed $E$ at both ends of the segment are finite. At the ample end this is ordinary HN theory. At $H$, embed $E$ in $\mathcal O_Y(dA_0)^{\oplus N}$ using its double dual; nefness gives $\mu_H(A)\le dA_0H$ for every subsheaf. For a proper crossing in any compact interior parameter interval, the two rational slope differences at the ends therefore lie in a bounded rectangle: if one is positive, the crossing equation bounds the negative one. Their denominators are bounded by the ranks and the fixed rational polarizations. Only finitely many proper crossing times occur there for this $E$.

Consequently the positive entry $t_*$ is attained by an equal-slope invariant saturated subobject. At $t_*$, it and its torsion-free quotient are semistable, so this is one of the uniform finite walls, a contradiction.

Second, an $H$-Higgs-semistable $E$ remains slope-semistable at $H_{1/L}$ exactly when every equal-$H$-slope invariant saturated subobject $J$ has

$$
aC\ge0,
\qquad
a=\frac{c_1(J)}{\operatorname{rank}J}-\frac{c_1(E)}r.
\tag{3}
$$

A failure of (3) destabilizes immediately. If (3) holds, all zero initial slope differences have nonpositive directional derivative. Subobjects with negative initial difference have only finitely many possible first roots near zero for this fixed $E$, by the bounded rational-pair argument in the nef boundedness note. Thus $E$ is semistable on some initial interval. If it subsequently loses semistability before $1/L$, its first positive boundary is an attained actual wall, again excluded by the choice of $L$.

At $H_{1/L}$, an equal-slope subobject of a semistable $E$ must satisfy

$$
aH=0,\qquad aC=0.
\tag{4}
$$

Otherwise the equality at $1/L$ would be a proper wall of its semistable two-factor decomposition. Thus (4) describes precisely the persistent slope equalities which still need a Gieseker comparison.

## Large perversity removes ordinary torsion

For a fixed rank-$r$ charge, put

$$
D_r(E)=2r c_2(E)-(r-1)c_1(E)^2,
\qquad k_m=c_1(E)C+rm.
$$

The perverse purity condition first makes a positive-rank semistable object an ordinary coherent Higgs sheaf: its negative ordinary cohomology, shifted by one, would otherwise be a positive-polynomial rank-zero perverse subobject. The corner torsion test gives

$$
R^1p_*E(-mC)=0,
\qquad p_*E(-mC)\text{ torsion-free}.
$$

Ordinary torsion is therefore supported on $C$, and its quotient is torsion-free. This quotient is $H$-Higgs-slope-semistable. Indeed, an invariant saturated generic subspace violating the $H$ slope condition extends to a submodule in the perverse module category by taking the kernel of the quotient off $C$. Its first Chern class changes only by an exceptional class, of zero $H$-degree. It would contradict the leading coefficient of (2). This argument uses invariant subspaces and does not assert ordinary slope semistability.

Let $\ell$ be the exceptional torsion multiplicity. The discriminant calculation and the uniform nef Higgs bound $D_r\ge-C_r$ give

$$
\ell^2+(2k_m+r)\ell\le D_r(E)+C_r.
\tag{5}
$$

The proof and constants are in [the all-rank boundedness note](nef-higgs-boundedness.md). Choose $m$ so that $k_m\ge0$ and

$$
1+2k_m+r>D_r(E)+C_r.
$$

Then $\ell=0$. Every large-$m$ semistable object is an ordinary torsion-free $H$-Higgs-slope-semistable sheaf. Negative discriminants cause no problem; only the fixed lower bound is used.

## Uniform invariant subobject comparison

The all-rank nef theorem bounds the resulting underlying sheaves, together with every saturated invariant equal-$H$-slope subobject $J$ and quotient $E/J$. It also gives finitely many complete Chern characters for those factors.

Uniform relative Serre generation and vanishing for the relatively ample $\mathcal O_Y(-C)$ put every such $E,J,E/J$, after twisting by $-mC$, in the coherent perverse heart for all sufficiently large $m$. Their exact sheaf sequences are then exact in the threefold perverse heart and remain Higgs compatible.

For completeness, arbitrary perverse invariant subobjects give no additional destabilizers. Let $A\subset E$ be one, let $I$ be its ordinary sheaf image in $E$, and let $J$ be the saturation of $I$. Ordinary cohomology of the perverse quotient gives

$$
0\to K\to A\to I\to0.
$$

The coherent part of the perverse torsion pair is quotient-closed, so $I$ belongs to it. Rotation gives the perverse exact sequence

$$
0\to A\to I\to K[1]\to0.
\tag{6}
$$

Both $I$ and $J$ are Higgs invariant. For $J$, the induced map to the torsion-free $(E/J)K_Y$ vanishes generically and therefore vanishes everywhere. If $A$ could destabilize, leading slope and Higgs semistability force $J$ to have the same $H$-slope as $E$, so $J$ is among the bounded families just placed in the heart. Since $J/I$ is a quotient of its coherent part, there is also a perverse exact sequence

$$
0\to I\to J\to J/I\to0.
\tag{7}
$$

After rank normalization, (6)–(7) imply

$$
P_{L,m}(A)\le P_{L,m}(I)\le P_{L,m}(J).
\tag{8}
$$

These are inequalities of polynomials for sufficiently large argument. A nonzero quotient makes the corresponding inequality strict. Full-rank proper subobjects cannot destabilize, because their perverse quotient has a positive lower-dimensional Hilbert polynomial.

The comparison is in the actual Higgs heart. For its lifted generator $P_V=\rho^*P_Y$, affine pushforward from the contraction target identifies the underlying complex of $Rq_*R\mathcal Hom(P_V,\mathcal E)$ with $Rp_*R\mathcal Hom(P_Y,\rho_*\mathcal E)$. This forgetful functor is exact and faithful. Hence the coherent/perverse image construction and concentration statements used above retain the Higgs action.

No exactness of tensoring by $K_Y$ on a surface perverse heart is assumed. It is the invariant image and saturation, followed by uniform heart membership, that provide the valid tests.

## Exact lexicographic comparison

Write

$$
\gamma_L=\frac{c_1(G_L)}2=\frac{LH-C}{2},
\qquad
b_L=\frac{\chi(G_L^\vee J)}{2\operatorname{rank}J}
-\frac{\chi(G_L^\vee E)}{2r}.
$$

For an equal-$H$-slope saturated invariant $J$, the constant difference in the reduced polynomial (2) is

$$
b_L-m(aC).
\tag{9}
$$

There are finitely many possible $(a,b_L)$. Choose

$$
m>\max_{aC\ne0}\left|\frac{b_L}{aC}\right|.
$$

Then (9) has the sign of the lexicographic pair

$$
(-aC,b_L).
\tag{10}
$$

Thus large-$m$ semistability is equivalent to (3), followed by $b_L\le0$ whenever $aC=0$. By the small-chamber result, (3) is exactly ordinary $\widehat H$ Higgs slope semistability. Its equal-slope tests are (4), on which $b_L$ is the ordinary normalized Euler-characteristic difference. Hence (10) is precisely ordinary Higgs Gieseker semistability.

This proves stability as well as semistability. If equality occurs in (8) for a proper subobject, the positive generator polynomial forces both extra quotients in (6)–(7) to vanish. Equal-polynomial perverse subobjects are therefore the actual saturated invariant sheaf subobjects used at the ordinary endpoint. The equal-polynomial filtrations and S-equivalence relations agree.

There is no circular choice of $L$ and $m$. On equal-$H$-slope classes,

$$
b_L=b_0-\frac L2(aH)=b_0.
$$

Choose even $L$ for the ample chamber first, then enlarge $m$ for the numerical bound, relative regularity and the ordinary pair framing.

## Untwisting without coprimality

The generator in (1) also makes the absence of a coprimality requirement transparent. On a surface,

$$
\frac{\operatorname{ch}(G_L^\vee)}2
=e^{-\widehat H/2}\left(1+\frac{C^2}{8}\right).
$$

Consequently its Hilbert polynomial at the ample endpoint satisfies the exact Riemann–Roch identity

$$
\frac{\chi(G_L^\vee E(n\widehat H))}{2}
=\chi\bigl(E((n-\tfrac12)\widehat H)\bigr)
-\frac r8.
\tag{11}
$$

The fractional twist denotes evaluation of the Riemann–Roch polynomial, not a chosen square root of a line bundle. After division by rank, the last term is common to all objects, and translation $n\mapsto n-1/2$ preserves polynomial order. Thus the generator-twisted Gieseker comparison is ordinary Gieseker comparison for every rank and determinant. This does not use slope coprimality, and includes strictly semistable endpoint classes.

## Zero exceptional degree in every rank

The chamber-zero perverse counit for a coherent object with torsion-free pushforward $F$ is

$$
0\to\mathcal O_C(-1)^{\oplus k}\to p^*F\to E\to0.
$$

At $c_1(E)C=0$, the first Chern class forces $k=0$. Moreover $Lp^*F=p^*F$ for every torsion-free sheaf $F$ on the smooth surface: a length-one locally free resolution pulls back to a complex whose first differential is generically injective and has locally free source, hence remains injective. Its cokernel may have exceptional torsion; that torsion is retained.

The two identities

$$
Rp_*\mathcal O_Y=Rp_*\mathcal O_Y(C)=\mathcal O_X
$$

give, for all perfect $F,F'$,

$$
R\operatorname{Hom}_Y(Lp^*F,Lp^*F')
\cong R\operatorname{Hom}_X(F,F'),
\tag{12}
$$

$$
R\operatorname{Hom}_Y(Lp^*F,Lp^*F'K_Y)
\cong R\operatorname{Hom}_X(F,F'K_X).
\tag{13}
$$

Thus every Higgs field on $p^*F$ is uniquely the pullback of a Higgs field on $F$, multiplied by the canonical section of $\mathcal O_Y(C)$. This statement is restricted to the zero-exceptional pullback endpoint; arbitrary intermediate perverse Higgs fields need not descend to $p_*E$.

The chamber-zero generator gives

$$
Rp_*(G_L^\vee\otimes p^*F)
=F(-LH_0/2)^{\oplus2},
\qquad
P_{L,0}(p^*F;n)=2P_{H_0}(F;n-L/2).
\tag{14}
$$

Saturated invariant subsheaves $F'\subset F$ with torsion-free quotient pull back to exact perverse Higgs sequences. Conversely, both generator vertices in (14) are the same torsion-free sheaf. Saturating a perverse Higgs submodule at its generic subspace produces the two vertices of $p^*F'$, where $F'\subset F$ is saturated and Higgs invariant. The saturation increases the reduced generator polynomial. Rank-zero submodules are absent because the two vertices are torsion-free. Hence (14) identifies ordinary base Gieseker stability, semistability and equal-polynomial filtrations in every rank. This is the Higgs-compatible version of [Yoshioka, Proposition 2.9](source/yoshioka-1411.4955v2/README.md).

## Family and obstruction theory

The preceding identifications hold over nonreduced parameter schemes. Derived pullback of a flat torsion-free family has fibers concentrated in degree zero and is therefore a flat sheaf family. Endpoint perverse pushforward commutes with base change; the counit is an isomorphism on every fiber and hence in the family. The same fiberwise concentration argument identifies the large-$m$ perverse families with ordinary flat sheaf families on the bounded endpoint locus.

At zero exceptional degree, (12)–(13) commute with composition and with the universal Higgs fields. They therefore identify the actual spectral deformation triangles

$$
R\operatorname{Hom}_{\operatorname{Tot}K}(\mathcal E,\mathcal E)
\to R\operatorname{Hom}(E,E)
\xrightarrow{[\phi,-]}
\kappa^{-1}R\operatorname{Hom}(E,EK)
\to[1].
\tag{15}
$$

These are universal functorial complex maps and identify the Atiyah obstruction morphisms. They preserve scalar multiplication, determinant and trace, using $R\Gamma(\mathcal O_Y)=R\Gamma(\mathcal O_X)$ and $R\Gamma(K_Y)=R\Gamma(K_X)$. Hence fixed determinant, trace-free symmetric reduction and scalar rigidification agree in every rank.

At large $m$, the two stability conditions define the same open moduli problem inside the compact Higgs object stack on $\operatorname{Tot}K_Y$. Thus their universal object and determinant/trace obstruction theory are literally the same on this endpoint. No comparison of surface virtual tangent $K$-classes is substituted for this statement.

## Ordinary framing at both endpoints

At chamber zero, the first generator source at twist $nH$ is

$$
p^*\mathcal O_X((L/2-n)H_0).
$$

It is the ordinary base Joyce–Song source with parameter $n-L/2$. Equation (14) identifies the full generator framing with two copies of the ordinary base section functor.

At perversity $m$, choose the pullback framing twist

$$
n=Lm+L/2.
$$

The two line-source types of $G_{L,m}(-nH)$ become

$$
\boxed{
\mathcal O_Y(-m\widehat H),\qquad
\mathcal O_Y(-m\widehat H-C).
}
\tag{16}
$$

The first is the ordinary $\widehat H$ Joyce–Song source. Since the endpoint family is bounded, both section functors are exact for $m\gg0$, as is their sum. The framing-independence master comparing the generator with the first line uses these two source types with the first repeated. This is the concrete source-sum construction of [the full-flag/master note](full-flag-master.md), rather than an appeal to an arbitrary unverified framing.

The symmetrized pair obstruction theories are induced from the same reduced object theory by these framing maps. Thus the ordinary endpoint pair invariant is the one supplied by the actual framing-independence theorem, with its prescribed framing normalization. At the zero-exceptional endpoint the corresponding comparison is to the ordinary base pair invariant. This supplies the rank-independent endpoint POT/framing input to the operational wall word; it is separate from proving every global master hypothesis at the intervening walls.

## Scope

The endpoint theorem now covers arbitrary rank and fixed Chern classes on a one-point blowup of any smooth projective surface in the stated VW setting. It uses only Higgs-invariant images, saturations and factor bounds; ordinary slope semistability of the underlying sheaf is nowhere substituted. The base twist in (1) changes neither the perverse heart nor the exceptional simple's local data, so it is compatible with the existing adjacent exceptional wall normalization.

The remaining all-rank blowup assembly must still cite the actual common-heart and master construction and the exceptional numerical operator in their proved scopes. Endpoint identification alone is not the full blowup or S-duality theorem.
