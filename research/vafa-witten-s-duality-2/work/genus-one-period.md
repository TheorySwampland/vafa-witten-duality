# Period transfer from a Jacobian to a polarized torsor

Date: 2026-11-15. Status: new rational-VHS and Noether–Lefschetz transfer lemma, awaiting independent review. The polarized torsor-family construction is supplied separately. No section on the torsor is assumed.

## Statement

Let $\mathcal J\to\mathbb P^1\times S$ be a smooth family of relatively minimal Jacobian elliptic surfaces of height $n\ge3$, with section class $B$ and fiber class $F$. Work on an open set where every singular fiber is integral and the $j$-invariant is not identically zero. Let $\mathcal X\to\mathbb P^1\times S$ be a family of torsors obtained by gluing the same local fibrations by translations. Assume $\mathcal X\to S$ is smooth and projective, has no multiple fibers, and carries a flat ample line-bundle class $H$ of fiber degree $d=HF>0$.

Then the rational variations of Hodge structure

$$
\boxed{
\langle B,F\rangle^\perp\subset R^2(\mathcal J/S)_*\mathbb Q
\ \cong\
\langle H,F\rangle^\perp\subset R^2(\mathcal X/S)_*\mathbb Q
}
\tag{1}
$$

are isometric and compatible with their Gauss–Manin connections. Consequently a class giving a surjective Noether–Lefschetz map in the Jacobian family gives one in the polarized torsor family, provided its map to the Jacobian deformation base is locally submersive.

In particular, if a polarized torsor family is locally the graph of a holomorphic torsor parameter over a full Jacobian deformation base, the Noether–Lefschetz criterion established by Cox and used in the supplied PGL–SL paper applies at every eligible Jacobian point of that graph. The torsor need not have a section or an integral fiber-degree-one divisor.

## The quotient variation

Put $U\subset\mathbb P^1$ for the locus of smooth elliptic fibers, and let $j:U\hookrightarrow\mathbb P^1$. A torsor and its Jacobian have canonically isomorphic weight-one variations

$$
R^1 f_{X,*}\mathbb Q|_U\cong R^1 f_{J,*}\mathbb Q|_U=:\mathbb L.
\tag{2}
$$

Indeed local identifications differ by fiber translations, which act trivially on degree-one cohomology and preserve the Hodge filtration and intersection form. This holds relatively over $S$.

With integral fibers and no multiple fibers, the two outer pieces of the Leray filtration on $H^2$ are the base class $\mathbb QF$ and the fiber-degree quotient. Its middle piece therefore gives

$$
\boxed{
F^\perp/\mathbb QF\cong H^1(\mathbb P^1,j_*\mathbb L).
}
\tag{3}
$$

The pairing on the left is well-defined because the radical of $F^\perp$ is $\mathbb QF$. The right side carries the weight-two parabolic Hodge structure induced by the elliptic weight-one variation. Compatibility of this Hodge structure and pairing with surface cohomology, including variation in an external family, is established in [Doran–Kostiuk, §§2.3–2.4, Proposition 1](https://arxiv.org/pdf/1911.00402), using Zucker's theorems. The same Leray construction works without a section; rational coefficients and a positive-degree multisection split the two outer pieces.

Thus (2) identifies the quotients (3) as rational polarized variations. No integral isometry is claimed. Integral indices can differ for a torsor of nontrivial period.

The integral-fiber hypothesis is deliberate. At a reducible fiber, extra algebraic component classes occur, and the full quotient $F^\perp/\mathbb QF$ is larger than the parabolic part. The application uses (3) only on the nearby integral-fiber open set, after smoothing the original reducible fibers. It does not discard the original root lattice at the central point.

## Orthogonal lifting

On the Jacobian, the Gram matrix of $B,F$ is

$$
\begin{pmatrix}-n&1\\1&0\end{pmatrix}.
$$

On the torsor, the Gram matrix of $H,F$ is

$$
\begin{pmatrix}H^2&d\\d&0\end{pmatrix},
$$

which is nondegenerate since $d>0$. Consequently projection to the quotient in (3) restricts to isometries

$$
\langle B,F\rangle^\perp\xrightarrow{\sim}F^\perp/\mathbb QF,
\qquad
\langle H,F\rangle^\perp\xrightarrow{\sim}F^\perp/\mathbb QF.
$$

The classes defining these orthogonal complements are flat and always of type $(1,1)$. Thus both splittings are morphisms of variations of Hodge structure, proving (1).

In a local topological marking that identifies the common quotient, the unique $H$-orthogonal lift of $x\in\langle B,F\rangle^\perp$ is explicitly

$$
\boxed{q_H(x)=x-\frac{Hx}{d}F.}
\tag{4}
$$

One checks $q_H(x)F=q_H(x)H=0$ and $q_H(x)q_H(y)=xy$, since $xF=yF=F^2=0$. Formula (4) explains why denominators are allowed and why retaining an ample $H$ does not require retaining $B$. Its description in a marking is secondary; the intrinsic quotient construction proves flatness.

The holomorphic two-form subspace is in either orthogonal complement, so

$$
H^{2,0}(X_s)=q_H\bigl(H^{2,0}(J_s)\bigr).
\tag{5}
$$

This is a statement about period variation, not a substitution of an arbitrary lattice isometry into an enumerative count.

## Transferring the Noether–Lefschetz map

Fix $s\in S$ and suppose $\beta\in H^{1,1}(J_s)$ gives a surjective map

$$
T_{S,s}\longrightarrow H^{0,2}(J_s),\qquad
v\longmapsto\overline\nabla_v\beta.
\tag{6}
$$

Subtract its projection to the flat algebraic plane $\langle B,F\rangle$:

$$
\beta_0=\beta-(\beta F)B-(\beta B+n\beta F)F.
$$

Then $\beta_0\in\langle B,F\rangle^\perp\cap H^{1,1}(J_s)$, and its map (6) is unchanged because the subtracted classes have zero infinitesimal Hodge variation. Put

$$
\beta_X=q_H(\beta_0)\in H^{1,1}(X_s).
$$

By the VHS isomorphism (1), its infinitesimal map fits in the commutative square

$$
\begin{array}{ccc}
T_{S,s}&\xrightarrow{\overline\nabla\beta_0}&H^{0,2}(J_s)\\
\Vert&&\downarrow\scriptstyle q_H\\
T_{S,s}&\xrightarrow{\overline\nabla\beta_X}&H^{0,2}(X_s).
\end{array}
$$

The right vertical map is an isomorphism, so the bottom map is surjective. If the torsor family is pulled back from a Jacobian deformation base, local submersivity supplies the required surjectivity on tangent spaces before applying this square.

The [supplied van Bree–Gholampour–Jiang–Kool source](../input/arxiv-2308.02288v2/source/main.tex), §5.1 immediately before Proposition `thm:deform-w-trivial-new`, invokes Cox's Proposition 1.18 to obtain a class as in (6) for regular Jacobian elliptic surfaces with no reducible fibers and $j$-invariant not identically zero. Therefore a torsor graph over that deformation base satisfies the same criterion.

## Consequence for the remaining twisted sector

The [coprimality-free comparison](twisted-comparison-without-coprimality.md) applies as soon as the required smooth projective torsor family has been constructed. Starting with a nonalgebraic prime-rank flux on its central fiber, one may first move to a nearby point with integral nonisotrivial Jacobian fibers and then algebraize the flux by the transferred criterion. The one-blowup construction keeps the source PGL–SL moduli slope-coprime for the entire transport.

The algebraic endpoint is a genus-one fibration with the same primitive fiber class and no multiple fibers; it need not be Jacobian. Its canonical class is still $(n-2)F$. The completed [genus-one horizontal evaluation](genus-one-horizontal.md) supplies the required rank-two values on precisely this section-free class. Thus the numerical endpoint does not require a section-preserving polarized smoothing.

The present note proves the period transfer, not the existence of the polarized torsor graph. That construction must supply an actual family, an ample line bundle and a locally submersive map to the full Jacobian deformation base. A topological deformation or a bare rational Hodge isometry does not supply these conditions by itself.
