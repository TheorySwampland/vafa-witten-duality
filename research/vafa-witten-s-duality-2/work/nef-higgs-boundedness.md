# Higgs boundedness in every rank at a blowup polarization

Date: 2026-11-15. Status: new numerical and boundedness theorem, awaiting independent review. It extends [the rank-two argument](rank-two-nef-boundedness.md). It does not assert an all-rank operational blowup formula.

## Statement

Let $p:Y\to X$ be the blowup of a smooth complex projective surface at one point, with exceptional curve $C$, and let $H=p^*H_0$ for a rational ample divisor $H_0$ on $X$. Fix a rank $r>0$ and Chern classes $c_1,c_2$ on $Y$.

Then torsion-free canonical-valued Higgs pairs

$$
(E,\phi:E\to E\otimes K_Y)
$$

of this charge which are slope-semistable for $H$ form a bounded family, in every rank. The underlying sheaves need not be slope-semistable.

Moreover, saturated invariant subobjects of the same $H$-slope, and their torsion-free quotients, have only finitely many Chern characters and form bounded families. Iterating this assertion gives the corresponding statement for equal-slope filtrations.

The proof uses the established discriminant bound on the blowup at $H$, an elementary attainment argument for the first wall of a fixed stable object, and induction on rank. This order avoids assuming boundedness in order to prove the first wall exists.

## Uniform lower bound including the nef endpoint

For a rank-$s$ sheaf, use

$$
D_s(E)=2s c_2(E)-(s-1)c_1(E)^2.
$$

Choose a rational ample class $A_0$ on $Y$ such that

$$
H_t=(1-t)H+tA_0,\qquad 0\le t\le1,
$$

has positive square throughout; one may take $A_0=H-\eta C$ with $\eta>0$ sufficiently small. It is ample for every $t>0$. Define

$$
M_K=\max_{0\le t\le1}
\frac{\max\{K_YH_t,0\}^2}{H_t^2},
\qquad
C_s=\frac{s^2(s^2-1)}{12}M_K.
\tag{1}
$$

For every rank-$s$ $H_t$-Higgs-slope-semistable torsion-free sheaf, the [ample Higgs bound](higgs-bound.md) gives

$$
D_s(E)\ge-C_s\qquad(t>0).
\tag{2}
$$

At $t=0$, [the reflexive pushforward theorem](big-nef-higgs-bound.md) gives the same inequality. Indeed, after normalizing the exceptional coefficient modulo $s$, the reflexive pushforward $G$ is $K_X$-Higgs-semistable on $X$ and

$$
D_s(E)-D_s(G)=2sL+k(s-k)\ge0,
\qquad 0\le k<s.
$$

The ample bound for $G$, together with $K_YH=K_XH_0$ and $H^2=H_0^2$, proves (2) at the endpoint. Thus the constants depend on the rank and polarization segment, but not on the Chern classes of a factor. No nonnegative discriminant assertion is required.

## Exact two-factor decomposition

Consider a saturated invariant sequence

$$
0\to A\to E\to Q\to0,
\qquad \operatorname{rank}A=a,\quad
\operatorname{rank}Q=b,\quad a+b=r.
$$

Set

$$
\xi=b\,c_1(A)-a\,c_1(Q)
=r\,c_1(A)-a\,c_1(E).
$$

Additivity of the Chern character gives

$$
\boxed{
D_r(E)=\frac ra D_a(A)+\frac rb D_b(Q)
-\frac{\xi^2}{ab}.
}
\tag{3}
$$

Equivalently,

$$
\boxed{
\xi^2=brD_a(A)+arD_b(Q)-abD_r(E).
}
\tag{4}
$$

Suppose the two factors are $H_t$-Higgs-semistable and have the same slope. Then $\xi H_t=0$, and (2) implies

$$
\xi^2\ge-\bigl(brC_a+arC_b+abD_r(E)\bigr).
\tag{5}
$$

The expression in parentheses need not be positive. If it is negative, such an equal-slope decomposition is impossible. Otherwise it gives the required bound on $-\xi^2$.

For a fixed Euclidean norm on $\operatorname{NS}(Y)_\mathbb R$, Hodge index and compactness of the positive-square segment give $c>0$ such that

$$
-\xi^2\ge c\|\xi\|^2
\quad\text{whenever }\xi H_t=0
\text{ for some }t\in[0,1].
\tag{6}
$$

There are finitely many possibilities for $a,b$. Equations (5)–(6) therefore give finitely many integral vectors $\xi$ for equal-slope semistable decompositions of the fixed total class anywhere on the segment. The numerical zero vector is allowed.

## Finitely many complete factor classes

The first Chern classes are determined by

$$
c_1(A)=\frac{\xi+a c_1(E)}r,
\qquad c_1(Q)=c_1(E)-c_1(A).
$$

Only integral possibilities occur; the finite torsion choices in the Néron–Severi group do not change finiteness. For each such choice, put

$$
T=\xi^2+abD_r(E).
$$

Equation (4) and the two lower bounds give explicit upper bounds as well:

$$
-C_a\le D_a(A)\le\frac{T+arC_b}{br},
\qquad
-C_b\le D_b(Q)\le\frac{T+brC_a}{ar}.
\tag{7}
$$

The discriminants are integral, so only finitely many values occur. Finally,

$$
c_2(A)=\frac{D_a(A)+(a-1)c_1(A)^2}{2a}
$$

and the corresponding formula for $Q$ give finitely many second Chern classes. Thus (5) bounds full factor characters, not merely wall hyperplanes.

At $H$, a same-slope invariant saturated subobject of a semistable object and its quotient are themselves Higgs-semistable. The subobject assertion is immediate; a destabilizing invariant subobject of the quotient would lift to a destabilizing invariant subobject of $E$. Consequently (7) applies to every such subobject, not just to one chosen Jordan–Hölder filtration.

## First-wall attainment without boundedness

Fix one $H$-Higgs-stable object $E$. For any invariant saturated subobject $A$ of rank $a<r$, write

$$
h_A=\mu_H(A)-\mu_H(E)<0,
\qquad
u_A=\mu_{A_0}(A)-\mu_{A_0}(E).
$$

Although the family of $E$ is not yet known to be bounded, this single underlying sheaf has an ordinary maximal slope at the fixed ample polarization. Hence

$$
u_A\le M_E:=\mu_{\max,A_0}(E)-\mu_{A_0}(E)<\infty.
$$

If $(1-t)h_A+t u_A$ has a root $\rho\in(0,1/2]$, then

$$
0<u_A\le M_E,
\qquad
-M_E\le h_A=-\frac{\rho}{1-\rho}u_A<0.
\tag{8}
$$

The two polarizations are rational and the ranks are at most $r$. Thus $h_A,u_A$ have a common bounded denominator. The rectangle (8) contains only finitely many possible pairs of slope values, and therefore only finitely many roots for this fixed $E$ before $1/2$.

If stability changes there, its first positive root is consequently attained. At that root $E$ is Higgs-semistable, and an equal-slope saturated $A$ and $E/A$ are Higgs-semistable. Their class therefore belongs to the finite collection in (5)–(7).

Let $\mathcal R$ be the finite set of positive roots of

$$
\xi H_t=0
$$

for the resulting finite vector set, omitting equations which vanish identically on the segment. Choose rational $\epsilon\in(0,1/2)$ below every element of $\mathcal R$. Then every $H$-Higgs-stable object of the fixed charge remains $H_\epsilon$-Higgs-stable. Otherwise its attained first root would be a member of $\mathcal R$ smaller than $\epsilon$.

This is the required uniform persistence. It was not obtained by assuming the fixed-charge stable family was already bounded.

## Persistent equality

A nonzero vector can satisfy $\xi H=\xi A_0=0$, so its equality persists along the whole segment. Such vectors are retained in the finite factor-class calculation. They are omitted only from the list of proper crossing times.

They cannot occur as equal-slope invariant subobjects of an $H$-stable object. For strictly $H$-semistable objects they are genuine equalities, and are treated by the extension part of the induction below. In particular, the proof does not claim that every $H$-semistable object remains semistable at the same nearby ample polarization.

## Ample Higgs boundedness in every rank

For an ample rational polarization $A_0'$, scale to an integral ample polarization and put $k=\max\{K_YA_0',0\}$. For an $A_0'$-Higgs-semistable pair, every adjacent gap in the ordinary sheaf HN slopes is at most $k$. Otherwise the corresponding destabilizing HN prefix has no morphism to the remaining quotient tensored with $K_Y$, so it would be Higgs-invariant.

Repeat each HN slope according to the rank of its factor, obtaining $\nu_1\ge\cdots\ge\nu_r$. The adjacent bound gives $\nu_1-\nu_j\le(j-1)k$, hence

$$
\boxed{
\mu_{\max,A_0'}(E)
\le\mu_{A_0'}(E)+\frac{r-1}{2}\max\{K_YA_0',0\}.
}
\tag{9}
$$

Fixed Chern classes fix the Hilbert polynomial. [Langer, Theorem 4.2, p. 269](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf), then bounds the underlying sheaves. All Higgs fields are parametrized by an affine scheme of finite presentation over a flat bounded family, by [Stacks Project, Proposition 99.3.10](https://stacks.math.columbia.edu/tag/08K6). Thus the ample-polarized Higgs pairs are bounded.

Applying this to $H_\epsilon$ bounds the $H$-stable branch by the preceding persistence argument. The bound permits ordinary instability of the underlying sheaf.

## Rank induction

For rank one, torsion-free sheaves of fixed Chern classes are line bundles in finitely many Picard components tensored with ideals in a fixed Hilbert scheme of points. They are bounded; their Higgs fields are covered by the relative Hom construction.

Assume boundedness at $H$ has been proved for every rank smaller than $r$, at every fixed charge. The stable rank-$r$ branch is bounded by (8)–(9).

For a strictly $H$-Higgs-semistable rank-$r$ object, choose a saturated invariant equal-slope subobject of rank $a$, $0<a<r$. Its quotient is torsion-free of rank $b=r-a$. Both are $H$-Higgs-semistable. Equations (5)–(7) give finitely many possible complete characters for these factors. The induction hypothesis therefore bounds all factor families.

Extensions of bounded sheaf families are bounded: choose a common Castelnuovo–Mumford regularity bound for both factors under one fixed very ample polarization. The cohomology sequence gives the same bound for every extension. Their Hilbert polynomial is fixed, so one finite-type Quot scheme covers all underlying $E$. The relative Hom scheme then covers every Higgs field, including arbitrary off-diagonal fields in these extensions. No locally free relative $\mathcal Ext^1$ sheaf, nor a boundedness theorem for Higgs extension groups, is assumed.

This bounds the strictly semistable branch and completes the induction. Applying the same finite-class calculation to every equal-slope invariant subobject proves the additional boundedness assertion in the statement. Repeating it decreases rank and yields a finite decomposition-closed class set for equal-slope filtrations.

## Endpoint input supplied by the theorem

For a finite set of fixed charges, the theorem bounds all torsion-free $H$-Higgs-semistable objects and their equal-slope invariant subobjects and quotients. Uniform relative Serre generation and vanishing can therefore put all these sheaves into the required sufficiently large perverse heart simultaneously. This is the boundedness input formerly obtained only in rank two.

The exceptional torsion bound also has an all-rank form. Under the common-heart wall conditions of [the nilpotence note](perverse-nilpotence.md), put

$$
k_m=c_1(E)C+rm.
$$

The rank-$r$ nef lower bound and the discriminant calculation give

$$
\ell^2+(2k_m+r)\ell\le D_r(E)+C_r.
\tag{10}
$$

For fixed charge, choose $m$ with $k_m\ge0$ and $1+2k_m+r>D_r(E)+C_r$. Then $\ell=0$. Thus this torsion elimination does not require a nonnegative Higgs discriminant or rank two.

What is proved here is numerical local finiteness, boundedness of the full nef semistable family, boundedness of all equal-slope factors, and the resulting uniform regularity input. To assert an all-rank blowup theorem one must separately identify the actual large-$m$ and zero-exceptional Higgs endpoints, verify the common-heart and master constructions at those ranks, and match the exceptional numerical operator and determinant/refinement normalization. Those assertions are not inferred solely from boundedness.
