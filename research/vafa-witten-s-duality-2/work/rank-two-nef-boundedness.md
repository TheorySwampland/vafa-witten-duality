# Rank-two Higgs boundedness at a big-nef polarization

Date: 2026-11-15. Status: new proof, awaiting independent review. This removes the $K_YH=1$ restriction from the large-$m$ endpoint in [the Higgs endpoint note](blowup-higgs-endpoint.md).

## Statement

Let $Y$ be a smooth complex projective surface, let $L$ be a fixed line bundle, and let $H$ be a rational big and nef divisor. Fix rank two and Chern classes $c_1,c_2$. Then the torsion-free $L$-valued Higgs sheaves

$$
(E,\phi:E\to E\otimes L)
$$

which are slope-semistable for $H$ form a bounded family. The underlying sheaves need not be slope-semistable.

Moreover, the saturated invariant rank-one subobjects of equal $H$-slope, together with their torsion-free quotients, form bounded families and have only finitely many numerical classes. These are exactly the additional boundedness inputs needed for uniform relative Serre generation and the large-$m$ stability comparison.

Here boundedness means containment in a family over a scheme of finite type, not properness of the Higgs moduli space. The statement imposes no sign condition on the discriminant

$$
D=4c_2-c_1^2.
$$

## Exact rank-one discriminant identity

Let $A\subset E$ be any saturated rank-one subsheaf, so $Q=E/A$ is torsion-free of rank one. Write

$$
A=M_A\otimes I_{Z_A},\qquad
Q=M_Q\otimes I_{Z_Q},\qquad
n_A=|Z_A|,\quad n_Q=|Z_Q|,
$$

and put

$$
\delta=2c_1(A)-c_1(E)=c_1(A)-c_1(Q).
$$

Chern-character additivity gives

$$
\boxed{D=4(n_A+n_Q)-\delta^2.}
\tag{1}
$$

In particular $\delta^2\ge-D$. No semistability of $A,Q,E$, and no Higgs condition, is required for (1). This rank-two identity is stronger for the present purpose than a general Higgs Bogomolov estimate.

Saturation preserves Higgs invariance: the induced map from the saturation to its torsion-free quotient tensored with $L$ vanishes at the generic point and hence vanishes everywhere. Thus saturated rank-one tests suffice.

## Finite crossing set near H

Choose a rational linear segment $H_t$, $0\le t\le t_0$, with $H_0=H$, $H_t$ ample for $t>0$, and $H_t^2>0$ throughout. For a blowup and $H=p^*H_0'$, the segment can be $H_t=H-tC$ for sufficiently small $t_0$.

Fix a Euclidean norm on $\operatorname{NS}(Y)_\mathbb R$. Hodge index and compactness give $c>0$ such that

$$
-\delta^2\ge c\|\delta\|^2
\quad\text{whenever}\quad
\delta H_t=0
\text{ for some }t\in[0,t_0].
\tag{2}
$$

Indeed, each $H_t^\perp$ is negative definite because $H_t^2>0$, and the union of its intersections with the unit sphere is compact. Combining (1) and (2) bounds the norm of every nonzero possible slope-wall vector by $D/c$. Hence only finitely many lattice vectors can occur. If $D<0$, there are none. The zero numerical vector is treated separately.

Choose $\epsilon>0$ below every positive **proper crossing time** of this finite collection and avoid those crossing times at $\epsilon$. A vector can be perpendicular to the entire segment; such persistent equalities are allowed and must not be described as walls which have been avoided. They have $\delta H=0$ and do not cause any sign change from a nonzero limiting slope.

For every saturated rank-one subobject of every torsion-free sheaf of the fixed charge, the following uniform implications hold:

$$
\delta H<0\ \Longrightarrow\ \delta H_\epsilon<0,
\qquad
\delta H>0\ \Longrightarrow\ \delta H_\epsilon>0.
\tag{3}
$$

Otherwise the linear function $\delta H_t$ would have a proper zero in $(0,\epsilon]$, contradicting the choice of $\epsilon$. The estimate applies to every possible subobject, so no prior boundedness assumption enters this step.

It follows that an $H$-Higgs-slope-stable object remains slope-stable for the fixed ample rational polarization $H_\epsilon$. Conversely, $H_\epsilon$-Higgs-slope-semistability implies $H$-Higgs-slope-semistability. Objects with equal $H$-slope factors may become unstable at $H_\epsilon$; they are bounded separately below.

## Ample boundedness

Scale $H_\epsilon$ to an integral ample polarization $A_0$. If $(E,\phi)$ is slope-semistable for $A_0$ and its underlying sheaf is unstable, let $A\subset E$ be its saturated ordinary maximal-slope rank-one subsheaf. It cannot be invariant. Thus

$$
A\longrightarrow(E/A)\otimes L
$$

is nonzero. Comparing divisorial first Chern classes gives

$$
\mu_{\max,A_0}(E)-\mu_{A_0}(E)
\le\frac{L A_0}{2}.
$$

Including the ordinary semistable case yields the uniform bound

$$
\boxed{
\mu_{\max,A_0}(E)
\le\mu_{A_0}(E)+\frac{\max\{L A_0,0\}}2.
}
\tag{4}
$$

The Hilbert polynomial is fixed by the Chern classes. [Langer, *Semistable sheaves in positive characteristic*, Theorem 4.2, p. 269](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf), proves boundedness for pure sheaves with a fixed Hilbert polynomial and bounded maximal slope. It therefore applies to (4), in characteristic zero as well. This bounds the underlying sheaves of the $H$-Higgs-stable part by (3).

The argument uses only the elementary slope gap for an $L$-valued morphism and the ordinary sheaf boundedness theorem. It does not apply a cotangent-valued Higgs Bogomolov theorem to a different twisting bundle.

## Equal-slope extension family

If $(E,\phi)$ is strictly $H$-Higgs-slope-semistable, choose a saturated invariant rank-one subobject $A$ of equal slope. Then $\delta H=0$. Equations (1)–(2), now with $t=0$, give finitely many possible $\delta$, including $\delta=0$, and

$$
n_A+n_Q=\frac{D+\delta^2}{4}\ge0.
\tag{5}
$$

Thus both lengths are bounded. The first Chern classes of $A,Q$ are determined by $c_1(E)$ and $\delta$, up to the finite torsion choices in the Néron–Severi group. Their line bundles vary in finitely many Picard components, each of finite type, and their ideals vary in finitely many Hilbert schemes of points. Consequently $A$ and $Q$ lie in bounded sheaf families. If $D<0$, (5) is impossible since $\delta^2\le0$, so this strictly semistable case is empty.

Extensions of two bounded families are bounded without any assumption that a relative $\mathcal Ext^1$ sheaf is a vector bundle. Choose one Castelnuovo–Mumford regularity bound for the two families under a fixed very ample polarization. The cohomology sequence of

$$
0\to A\to E\to Q\to0
$$

gives the same regularity for every extension. Its Hilbert polynomial is fixed, so all $E$ occur in one finite-type Quot parameter space.

The identical calculation applies to every equal-$H$-slope invariant saturated subobject of any semistable $E$, not merely to one chosen Jordan–Hölder filtration. It therefore gives the finite set and bounded subobject/quotient families asserted in the statement.

Combining this extension family with the stable part proves boundedness of all underlying sheaves in the theorem.

## All Higgs fields and family parameters

Let $\mathcal E$ be a flat bounded parameter family over a finite-type scheme $T$. The relative Hom functor

$$
\operatorname{Hom}_{Y\times T/T}(\mathcal E,\mathcal E\otimes L)
$$

is affine and of finite presentation over $T$: the target is flat and finitely presented with proper support. This is [Stacks Project, Proposition 99.3.10, tag 08K6](https://stacks.math.columbia.edu/tag/08K6). It parametrizes all fields, including off-diagonal fields on the extension family. Hence no new boundedness assumption for Higgs extension groups is necessary.

Requiring a given subobject to be invariant is the equation that its composite into the quotient tensored with $L$ vanishes. Trace and prescribed nilpotence are likewise equations in the appropriate Hom parameter spaces. These conditions therefore do not enlarge the finite-type parameter space. This completes the boundedness proof for pairs rather than only for their underlying sheaves.

## All-height elliptic endpoint

Let $X=E(n)$, $n\ge3$, with integral fibers, and let $Y=\operatorname{Bl}_xX$. Choose

$$
H_0=B+\beta F,\qquad
\beta>n,\qquad
2\beta-n>(n-2)^2,
\qquad H=p^*H_0.
\tag{6}
$$

The [big-nef Higgs bound](big-nef-higgs-bound.md) gives $D(Q)\ge0$ for every rank-two torsion-free $K_Y$-Higgs-slope-semistable quotient $Q$ for this $H$. Thus the exceptional torsion argument at a perverse wall gives exactly the same inequality as in height three:

$$
\ell^2+\bigl(2(c_1(E)C+2m)+2\bigr)\ell\le D(E).
\tag{7}
$$

At fixed charge, it forces $\ell=0$ for $m$ sufficiently large. The theorem above then bounds the resulting $H$-Higgs-semistable torsion-free family, and (5) bounds all equal-slope invariant saturated subobjects and quotients. Uniform relative Serre generation and vanishing therefore apply to precisely the families used in the endpoint proof.

In its image-and-saturation argument, both the image $I$ and saturation $J$ of a perverse Higgs subobject are invariant. Consequently **Higgs** slope semistability already implies $\mu_H(J)\le\mu_H(E)$. Ordinary underlying slope semistability was unnecessary there. The two numerical comparisons remain $b-m(aC)$ and the lexicographic pair $(-\epsilon(aC),b)$, with a finite set of possible $(a,b)$. Persistent equalities along the polarization ray are exactly the case $aC=0$, where the constant term $b$ supplies the comparison.

The large-$m$ Higgs endpoint theorem therefore extends to every $E(n)$ with $n\ge3$ under (6). The zero-exceptional endpoint proof was already independent of $n$, and odd exceptional determinant still gives slope coprimality for $LH-C$. This extends the endpoint input, not by itself every other ingredient of the total wall construction.
