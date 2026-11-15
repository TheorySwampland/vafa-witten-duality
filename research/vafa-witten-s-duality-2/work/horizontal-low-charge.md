# A point-Quot model for the first semistable coefficient

Date: 2026-11-15. Status: geometric and deformation-class reduction, awaiting independent review. The charge-two coefficient has now been proved zero in [the collision calculation](horizontal-collision.md); $c_2=4$ remains unresolved. This note preserves the point-Quot identification, virtual tangent class, and intermediate routes that led to that calculation.

Work on a very general $E(3)$ with $\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF$, $B^2=-3$, $BF=1$, $K_X=F$, and $H=2B+\beta F$ for odd $\beta>8$. The tensor and polarization comparisons already recorded in [stability.md](stability.md) permit coefficientwise use of this polarization.

[The detailed stratum model](charge-two-stratum.md) records the charge-two classification, pair-fiber dimensions and collision geometry separately.

## Low-charge stability bound

Let $E$ have rank two, $c_1(E)=0$, $c_2(E)=N\le4$, and be slope-semistable. A saturated rank-one subsheaf has first Chern class $D=aB+bF$. Its rank-one quotient gives

$$
N=n_1+n_2-D^2,\qquad n_1,n_2\ge0,
$$

so $D^2\ge-N$. If $a>0$, then

$$
b\ge\frac{3a^2-N}{2a},\qquad
D\cdot H=a(\beta-6)+2b
\ge a(\beta-3)-\frac Na>0.
$$

A generic-fiber destabilizing line would have $a>0$ and extend to such a saturated subsheaf. Hence the restriction to the generic elliptic fiber is semistable of degree zero.

Also, if $D\cdot H=0$, then

$$
D^2=-a^2(\beta-3).
$$

For $a\ne0$ this contradicts $D^2\ge-N$. Thus any slope-equal rank-one factor has $D=0$. These conclusions hold directly at the specified fixed polarization; no unquantified fiber-limit polarization is needed.

For a slope-stable locally free $E$, $H^0(E)=0$ and $E^\vee\simeq E$. Restriction to a general smooth fiber $C\in|F|$ gives

$$
0\longrightarrow E\longrightarrow E(F)\longrightarrow E|_C\longrightarrow0.
$$

Degree-zero semistability on $C$ implies $h^0(E|_C)\le2$. Consequently

$$
h^2(E)=h^0(E(F))\le2.
$$

But $\chi(E)=6-N$. There is therefore no slope-stable locally free $E$ with $N\le3$.

## Classification at second Chern class two

Let $E$ be Gieseker-semistable with $(r,c_1,c_2)=(2,0,2)$. The double dual $E^{**}$ is slope-semistable and has $c_2(E^{**})\le2$. The preceding bound excludes slope stability. Since slope-equal factors have zero first Chern class, a saturated line gives

$$
0\longrightarrow\mathcal O_X\longrightarrow E^{**}
\longrightarrow I_Z\longrightarrow0.
$$

If $\ell(Z)=1$, the surface Hartshorne–Serre criterion would require that point to be a base point of $|K_X|$, whereas the canonical pencil $|F|$ is base-point free. If $\ell(Z)=2$, there is no point defect between $E$ and $E^{**}$; the displayed $\mathcal O_X$ then Gieseker-destabilizes $E$, since $\chi(\mathcal O_X)=3>\chi(E)/2=2$. Finally, $\ell(Z)=0$ splits because $H^1(\mathcal O_X)=0$. Thus

$$
E^{**}\simeq\mathcal O_X^{\oplus2}.
$$

Write $Q=E^{**}/E$, a length-two zero-dimensional sheaf. Semistability excludes a nonzero global section of $E$, so the map $\mathbb C^2\to H^0(Q)$ is injective and hence an isomorphism. We obtain the intrinsic description

$$
\boxed{\quad E=\ker\bigl(H^0(Q)\otimes\mathcal O_X\longrightarrow Q\bigr),
\qquad \ell(Q)=2.\quad}
$$

Conversely, this kernel is Gieseker-semistable. Any rank-one subsheaf of nonnegative slope must have zero first Chern class. Its constant line maps to a subsheaf of $Q$ of length at least one, giving reduced Euler characteristic at most $2=\chi(E)/2$. Thus the sheaf stack in this charge is equivalent to the stack of all length-two zero-dimensional sheaves, with the corresponding scalar convention.

In particular, the list of strata includes $k_p\oplus k_q$ for $p\ne q$, cyclic length-two structure sheaves $\mathcal O_Z$, and $k_p^{\oplus2}$. Restricting to polystable sheaves would omit the cyclic selfextension stratum.

## The pair scheme is an ordinary point-Quot scheme

Choose $L=H^\nu$ sufficiently positive, and put

$$
W_L=H^0(X,L),\qquad
0\longrightarrow M_L\longrightarrow W_L\otimes\mathcal O_X
\longrightarrow L\longrightarrow0.
$$

Write $V=H^0(Q)$, of dimension two. A section $s\in H^0(E\otimes L)$ is an element of $V\otimes W_L$ whose composition to $H^0(Q\otimes L)$ is zero. Equivalently, it determines a map

$$
W_L^\vee\otimes\mathcal O_X\longrightarrow Q
$$

annihilating the subbundle $L^{-1}$. Dualizing the evaluation sequence therefore factors the map through $M_L^\vee$.

The Joyce–Song stability condition is exactly surjectivity of

$$
M_L^\vee\longrightarrow Q.
$$

Indeed, failure of surjectivity means that the generated subsheaf of $Q$ has length at most one; the corresponding rank-one kernel in $E$ has the same reduced Hilbert polynomial and contains the section. Conversely such a destabilizing subpair forces the generated subsheaf to be proper. A one-dimensional vector-space image may generate a cyclic length-two sheaf as an $\mathcal O_X$-module; the quotient condition correctly allows this.

Thus the horizontal pair scheme is

$$
\boxed{\quad P_{\nu,\mathrm{hor}}\simeq
\operatorname{Quot}^{\,2}_X(M_L^\vee).\quad}
$$

This is an identification of schemes and universal data. It does not identify their usual perfect obstruction theories.

## Exact virtual tangent class

The fixed/moving decomposition of the Tanaka–Thomas pair obstruction theory is obtained from [their equation (6.2) and the following fixed-part calculation](https://arxiv.org/html/1702.08488v4#S6). In the horizontal component its fixed tangent class is

$$
T_P^{\rm hor}=T_E^{\rm vir}+R\Gamma(E\otimes L)-1,\qquad
T_E^{\rm vir}=-R\operatorname{Hom}(E,E)_0.
$$

Symmetry makes the moving class $-\mathfrak t(T_P^{\rm hor})^\vee$. Therefore its localized cohomological contribution is $(-1)^{\operatorname{vd}(P)}e^{\rm vir}_{\rm hor}(P)$. Including both signs and the pair normalization in the problem, the normalized horizontal coefficient is

$$
[q^{-1}]I_0
=\frac{e^{\rm vir}_{\rm hor}(P)}{\chi(E\otimes L)}.
$$

Here $e^{\rm vir}_{\rm hor}$ must use the horizontal obstruction theory.

The evaluation presentation of $E$ gives a useful exact identity in relative $K$-theory. Let $V_D=\pi_*(Q\otimes D)$ for a line bundle $D$, and let $W_K=H^0(K_X)$. Expanding $[E]=[V\otimes\mathcal O]-[Q]$ and applying Serre duality yields

$$
[R\operatorname{Hom}(E,E)]
=[R\operatorname{Hom}(Q,Q)]
+[W_K^\vee\otimes\operatorname{End}(V)]
-[V\otimes V_K^\vee].
$$

Since $K=F$ is a pencil,

$$
0\longrightarrow K^{-1}\longrightarrow W_K\otimes\mathcal O_X
\longrightarrow K\longrightarrow0.
$$

Tensoring by $Q$, pushing forward, and dualizing reduces the preceding expression to

$$
\boxed{\quad
[R\operatorname{Hom}(E,E)]
=[R\operatorname{Hom}(Q,Q)]+[V\otimes V_{-K}^\vee].
\quad}
$$

Let $T_{\rm Quot}^{\rm std}$ denote the usual point-Quot virtual tangent bundle. Because

$$
T_{\rm Quot}^{\rm std}
=R\operatorname{Hom}(M_L^\vee,Q)-R\operatorname{Hom}(Q,Q)
=R\Gamma(E\otimes L)-R\operatorname{Hom}(Q,Q),
$$

the required comparison is

$$
\boxed{\quad
T_P^{\rm hor}
=T_{\rm Quot}^{\rm std}
-V\otimes V_{-K}^\vee+W_K^\vee.
\quad}
\tag{1}
$$

For $m=h^0(L)=\chi(L)$, $\chi(E\otimes L)=2m-2$. Standard point-Quot virtual dimension is $2m-2$, whereas the horizontal pair virtual dimension is $2m-4$. The rank-two difference in (1) matches exactly.

## What remains to integrate

The scheme description exposes a possible effective calculation. [Stark, Theorems 1.1 and 1.3](https://arxiv.org/html/2107.08025) localize the **standard** point-Quot virtual class to the Quot scheme on a smooth canonical curve and describe its tautological integrals. Here that curve is elliptic. However (1) contains an additional virtual rank-two obstruction term. Equality of $K$-classes is insufficient to replace the horizontal cycle by a Chern-class multiple of the standard cycle.

In particular, multiplication by canonical sections gives the natural map

$$
W_K\longrightarrow V\otimes V_{-K}^\vee,
$$

which can lose rank when $Q$ is supported scheme-theoretically on a fiber. Even after identifying the constant two-dimensional spaces $W_K$ and $W_K^\vee$, a rank-two quotient vector bundle therefore cannot simply be assumed everywhere. A compatible comparison of obstruction complexes, or a localized excess-intersection calculation at this rank-drop locus, is required.

There is a simple vanishing on the ordered open locus $Q=k_p\oplus k_q$, $p\ne q$: the diagonal trace-free summand of the pair obstruction bundle contains the constant space $H^2(\mathcal O_X)$, so its virtual class vanishes there. This restricts the calculation to the collision locus. It does not evaluate that locus.

At $Q=k_p^{\oplus2}$ the obstruction space is $\mathfrak{sl}(V)\otimes H^2(\mathcal O_X)$. Cyclic length-two sheaves instead have a tautological nilpotent endomorphism line; its Chern classes need not vanish. Thus the leading negative virtual dimension $\operatorname{vd}(E)=-1$ does not by itself make the pair integral zero: $\operatorname{vd}(P)=2m-4$ is positive, and the higher relative Chern terms have to be controlled.

One local simplification worth testing is the $2\times2$ identity

$$
C=[A,B]\quad\Longrightarrow\quad AC+CA=(\operatorname{tr}A)C.
$$

For canonical coordinates with the two forms proportional to $1$ and the base coordinate, this suggests dependent commutator equations and an excess adjoint obstruction. The actual cyclic deformation potential and its changes of coordinates have not been identified here, so the identity is a computational lead, not an asserted obstruction-theory comparison.

More explicitly, writing the traceless parts of $A,B$ as vectors in $\mathfrak{sl}_2\simeq\mathbb C^3$, their commutator vanishes precisely when the resulting $2\times3$ matrix has rank at most one. This determinantal cone has dimension four in an ambient space of dimension six, and admits standard incidence resolutions. It supplies a small local model for the singularity at $Q=k_p^{\oplus2}$.

If an actual obstruction-theory comparison produces an excess summand $\mathfrak{sl}(V)\otimes K_p$ on a suitable collision resolution, its top Chern class would be

$$
c_3\bigl(\mathfrak{sl}(V)\otimes K_p\bigr)
=c_1(K_p)\bigl(c_1(K_p)^2-(v_1-v_2)^2\bigr)
=-c_1(K_p)(v_1-v_2)^2,
$$

where $v_1,v_2$ are the Chern roots of $V$ and $K_X^2=0$. This is presently conditional on the excess comparison. A further possible approach is to prove that its collision integral is a polynomial in the framing parameter, with all terms divisible by $K_X^2$ or $K_X\cdot c_1(L)$. Framing independence would then give $e_{\rm hor}^{\rm vir}(P)=(2\chi(L)-2)a$ for a constant $a$. Formal specialization to $\nu=0$ would force $4a=0$. Both the claimed divisibility and polynomiality across the varying rank of $M_{H^\nu}$ need proof; neither follows just from (1).

## Constraint at second Chern class four

The elementary bound above also narrows the next coefficient. If $E$ is slope-stable, locally free, and $c_2(E)=4$, then

$$
\chi(E)=2,\qquad h^0(E)=0,\qquad h^2(E)=h^0(E(F))\le2.
$$

Therefore $h^1(E)=0$ and $h^0(E(F))=2$. Its injection into $H^0(E|_C)$ for a general fiber forces $E|_C\simeq\mathcal O_C^{\oplus2}$. By splitting vector bundles on $\mathbb P^1$,

$$
f_*E\simeq\mathcal O_{\mathbb P^1}(-1)^{\oplus2}.
$$

Thus even the first possible slope-stable locally free sheaves have repeated generic spectral support $2B$. If a torsion-free $E$ has a slope-stable double dual, the double dual must already have $c_2=4$, so no point defect remains. Otherwise its slope Jordan–Hölder factors have zero first Chern class and again give repeated generic spectral cycle. In particular the whole low-charge problem lies in the repeated-section geometry; a positive-genus spectral argument cannot dispose of it.

The charge-four coefficient is not computed by the charge-two Quot model. Its additional locally free and vertical-modification strata require separate treatment.

## Completed charge-two continuation

The [collision calculation](horizontal-collision.md) evaluates this integral as zero using Siebert's formula and the full Fulton class. It retains two upper Fulton components beyond the standard virtual cycle, then uses an exact flag-cycle identity and a genus-one projective-bundle integral. Thus a global splitting of obstruction theories and the speculative varying-rank polynomial argument above are unnecessary. The proof also removes the Picard-rank-two restriction on the charge-two conclusion. The next unevaluated coefficient is $c_2=4$.
