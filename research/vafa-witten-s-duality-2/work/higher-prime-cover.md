# Prime-rank endomorphism cover and the cubic obstruction

Date: 2026-11-15. Status: new all-prime generic-field and ordinary-Euler deductions, with a sharp rank-three obstruction reduction; awaiting independent review. The [cubic Milnor continuation](cubic-milnor.md) now evaluates the rank-three $E(3)$ virtual correction and proves its vanishing.

## Result

Let $f:X\to\mathbb P^1$ be a very general sectioned $E(n)$ with integral nodal fibers, $n\ge3$, and let $r$ be prime. Let $0\ne\alpha\in\operatorname{Br}(X)[r]$, and fix a numerical class of rank-$r$ $\alpha$-twisted torsion-free sheaves whose geometric fiber degree is divisible by $r$. Write $M$ for the corresponding proper fixed-determinant moduli space.

For every such sheaf $E$, the algebra of endomorphisms of its restriction to the generic elliptic fiber is a field $L_E$ of degree $r$ over $k=\mathbb C(t)$. Its smooth projective curve has positive genus. The complete moduli space satisfies

$$
\boxed{[L_E:k]=r,\qquad g(C_E^\nu)\ge1,\qquad e(M)=0.}
\tag{1}
$$

The Euler statement includes non-locally-free sheaves. It is an ordinary Euler statement; for higher rank there can still be trace-free obstructions.

At rank three on $E(3)$, that remaining obstruction has a precise form:

$$
\boxed{\dim\operatorname{Ext}^2_X(E,E)_0\le1.}
\tag{2}
$$

If it is nonzero, the canonical endomorphism cover is a smooth elliptic degree-three cover of $\mathbb P^1$ and

$$
f_*\mathcal E nd(E)
\cong\mathcal O\oplus\mathcal O(-1)\oplus\mathcal O(-2).
\tag{3}
$$

Thus the obstruction left by the rank-two argument is not a reducible Higgs spectral curve or an unspecified bad compactification. It is a smooth elliptic cubic cover, with a one-dimensional trace-free obstruction space.

## Generic degree-$r$ field

The class $\alpha$ remains nonzero on the generic elliptic curve $A=X_\eta$ and on the function field of $X$, by injectivity of the Brauer group of a regular integral scheme into its function-field Brauer group. Existence of a rank-$r$ twisted sheaf and the period $r$ imply index $r$. Therefore every nonzero twisted sheaf over the generic point has rank divisible by $r$.

This proves two useful assertions immediately. First, rank-$r$ torsion-free twisted sheaves are stable for every polarization: a destabilizing subsheaf of smaller positive rank cannot exist. Second, the geometric Harder–Narasimhan filtration on $A_{\overline k}$ cannot have a proper first term. Such a term is unique, so it would descend as a twisted subobject of rank strictly between zero and $r$. Hence $E_\eta$ is geometrically semistable.

Put $D=\operatorname{End}_A(E_\eta)$. Every nonzero endomorphism has full generic rank; its determinant is a nonzero constant on the proper curve, and Cayley–Hamilton gives an inverse. Thus $D$ is a finite-dimensional division algebra over $k$. Its center is a finite extension of $k$, which is a complex curve function field. Tsen's theorem makes the Brauer group of the center zero, so $D$ is a commutative field.

Normalize the geometric degree to zero by an ordinary line-bundle twist on $A_{\overline k}$. This does not change endomorphisms and need not descend to $k$. [Atiyah's degree-zero classification, Theorem 5 and its corollaries](https://math.berkeley.edu/~nadler/atiyah.classification.pdf), writes the normalized bundle as a sum of indecomposable bundles $F_a\otimes L$. If $a>1$, the quotient and subline of $F_a$ give a nonzero nilpotent endomorphism. If the same line occurs more than once as a summand of rank one, its multiplicity gives a noncommutative matrix algebra. Both possibilities contradict the reduced commutative algebra

$$
D\otimes_k\overline k
=\operatorname{End}_{A_{\overline k}}(E_{\overline\eta}).
$$

The geometric bundle is consequently a sum of $r$ pairwise distinct lines. Its endomorphism algebra is $\overline k^{,r}$, proving that $D=L_E$ has degree $r$.

The field action supplies an eigenline after base change to $L_E$. Thus $L_E$ splits the generic Brauer class. The [prime-cover lemma](torsor-prime-cover.md) proves that a degree-$r$ splitting field of this class cannot be rational, even when it is not Galois. Therefore its normalized curve has genus at least one.

## The non-Galois point

For rank two, a quadratic extension is Galois, and the original torsor argument used that fact. It is not valid to repeat that argument directly for a non-Galois cubic extension: its Galois closure can have positive genus even if the cubic cover is rational.

The replacement in [the prime-cover note](torsor-prime-cover.md) is stronger. If an $A$-torsor has a rational degree-$r$ multisection $D$, the map $P\mapsto\mathcal O(rP-D)$ sends it to a rational multisection of the Jacobian. Ulmer forces this image to be the zero section. The nonzero differences of the $r$ conjugate points are then $r$-torsion. They form a nonempty Galois-invariant set of at most $r(r-1)$ points. Full $\mathrm{SL}_2(\mathbb F_r)$ monodromy on $A[r]$ would force all $r^2-1$ nonzero torsion points to occur, a contradiction. This proves precisely the positive-genus assertion needed in (1), without assuming the degree-$r$ cover is Galois.

## Integral order and ordinary Euler vanishing

The coherent algebra

$$
\mathcal A_E=f_*\mathcal E nd(E)
$$

is torsion-free of rank $r$ on the base, hence locally free. It is commutative because its generic algebra is the field $L_E$. Trace splits

$$
\mathcal A_E=\mathcal O\oplus\mathcal A_{E,0},
\qquad
\mathcal A_{E,0}=\bigoplus_{i=1}^{r-1}\mathcal O(-a_i),
\qquad a_i\ge1.
\tag{4}
$$

The last inequality follows from stability, which gives no global trace-free endomorphism. This concerns the pushforward algebra, not commutativity of the endomorphism sheaf on $X$.

At a fixed numerical class, the family argument of [the spectral-family note](spectral-family.md) gives finitely many possible splitting types in (4). Choose one integer $k_0$ larger than all their $a_i$. Group the moduli into the finite locally closed strata $M_s$ where $s=\sum a_i$ is fixed. On each such stratum,

$$
\mathcal V_s\big|_E=\operatorname{Hom}_X(E,E(k_0F))_0
$$

is a vector bundle of constant positive rank

$$
m_s=(r-1)(k_0+1)-s.
\tag{5}
$$

The cohomology-and-base-change argument is the same as before: its degree-zero cohomology has constant dimension and no negative fiber cohomology. The technical flattening strata establish boundedness; the strata $M_s$ used for the action are determined by the intrinsic algebra and are preserved by tensoring below.

Every nonzero $\phi\in\mathcal V_{s,E}$ is primitive in $L_E/k$: after trivializing $\mathcal O(k_0)$ rationally, it is a nonscalar trace-free element of a prime-degree extension. Hence its characteristic polynomial is irreducible of degree $r$. It defines an integral monogenic cover

$$
C_\phi=\operatorname{Spec}_{\mathbb P^1}
\left(\bigoplus_{j=0}^{r-1}\mathcal O(-jk_0)\right),
\qquad
z^r+q_2z^{r-2}+\cdots+q_r=0,
\tag{6}
$$

where $q_j\in H^0(\mathcal O(jk_0))$. Its normalization has function field $L_E$ and positive genus.

The projective bundle $\mathbb P(\mathcal V_s)\to M_s$ has Euler fiber $m_s$. To avoid losing this information by passing to a punctured vector bundle, use the following finite marking construction. Choose coordinates on the coefficient spaces of the $q_j$, and partition $\mathbb P(\mathcal V_s)$ into the finitely many locally closed charts where a specified coordinate is the first nonzero characteristic coefficient. If this coordinate belongs to $q_j$, normalize it to one. Since rescaling $\phi$ rescales that coordinate by its $j$th power, the normalized-generator space is a finite étale $\mu_j$-torsor over the chart. The action is free: scalar automorphisms of $E$ cannot identify $\phi$ with $\zeta\phi$ for $\zeta\ne1$.

Map this marked space to its actual characteristic-polynomial coefficients. In a fixed coefficient fiber, $(E,\phi)$ is a rank-one twisted module $\mathcal F$ on $Y=X\times_{\mathbb P^1}C_\phi$. The group $\operatorname{Pic}^0(C_\phi)$ acts by tensoring $\mathcal F$ with a line pulled back from $C_\phi$. Exactly as in [the endomorphism-cover proof](endomorphism-cover.md):

* The resulting pushforward remains torsion-free and has the same numerical class and fixed determinant.
* Stability remains automatic at the minimal Brauer rank $r$.
* The pushforward endomorphism algebra $\mathcal A_E$ is unchanged, since endomorphisms over the generic elliptic fiber commute with the field action. Thus the action preserves $M_s$ and the projective-generator chart.
* If a line bundle stabilizes a marked module, pull to the normalized base cover, resolve the surface base change, and cancel the rank-one reflexive hull. The lifted section shows that the line becomes trivial on the normalization. Its stabilizer is therefore contained in the affine kernel of

    $$
    \operatorname{Pic}^0(C_\phi)\longrightarrow\operatorname{Jac}(C_\phi^\nu).
    $$

Every orbit has Euler characteristic zero because the surviving Jacobian has positive dimension. Rosenlicht stratification and constructible Euler integration give zero Euler characteristic for each marked coefficient fiber, hence for the marked chart. Its finite étale degree-$j$ torsor descends this zero to the projective chart. Finally,

$$
0=e_c\bigl(\mathbb P(\mathcal V_s)\bigr)
=m_s e_c(M_s),
\qquad m_s>0.
$$

Summing the finite strata proves $e_c(M)=0$, and properness gives the ordinary Euler statement in (1). The construction works directly with modules and retains all point and vertical defects.

## Canonical Higgs polynomial at prime rank

Put $s=n-2$, so $K_X=f^*\mathcal O(s)$. Suppose

$$
0\ne\phi\in\operatorname{Hom}(E,E(K_X))_0.
$$

On the generic fiber, $\phi$ is a nonscalar element of $L_E$. Since $[L_E:k]=r$ is prime, $k(\phi)=L_E$. Its characteristic polynomial is therefore irreducible. This proves that neither a proper factorization nor a repeated characteristic factor is possible. In particular, a nilpotent trace-free field is impossible. These exclusions use the division/field argument, not a genericity assumption on the coefficients of $\phi$.

The canonical spectral algebra is

$$
\mathcal B_\phi=\bigoplus_{j=0}^{r-1}\mathcal O(-js),
$$

with the monic characteristic-polynomial multiplication. Its integral projective spectral curve has arithmetic genus

$$
\boxed{p_a(C_\phi)=1-r+\frac{r(r-1)}2(n-2).}
\tag{7}
$$

Indeed its Euler characteristic is $\sum_{j=0}^{r-1}(1-js)$. The order generated by $\phi$ embeds in the canonical endomorphism order, which embeds in the normalization:

$$
\mathcal B_\phi\subset\mathcal A_E\subset
\nu_*\mathcal O_{C_\phi^\nu}.
\tag{8}
$$

The second inclusion holds because a finite algebra order in a field is integral over $\mathcal O_{\mathbb P^1}$. The first is injective because its generic minimal polynomial has degree $r$. Thus

$$
1\le g(C_\phi^\nu)\le p_a(C_\phi).
\tag{9}
$$

For rank two on $E(3)$ the right side is zero, recovering the proved obstruction vanishing. For rank three on $E(3)$ it is one, giving the sharper conclusion below. For larger $r$ or $n$, (9) alone does not exclude canonical Higgs fields.

## The rank-three elliptic obstruction

Take $r=n=3$. The characteristic equation is

$$
z^3+q_2(t)z+q_3(t)=0,
\qquad q_i\in H^0(\mathcal O(i)).
\tag{10}
$$

It is integral, and (7) gives arithmetic genus one. Its normalization has genus at least one by the prime-cover lemma. The difference of arithmetic and geometric genera is the length of the normalization quotient, so that quotient is zero. Thus $C_\phi$ is a smooth elliptic curve. Equation (8) now forces equality throughout, proving (3).

Projection formula then calculates the entire obstruction space:

$$
\operatorname{Hom}(E,E(K_X))_0
=H^0(\mathcal O\oplus\mathcal O(-1))\cong\mathbb C.
\tag{11}
$$

If there is no nonzero $\phi$, this space is zero. Serre duality proves (2). In particular, at an obstructed point the canonical spectral generator is unique up to scale, and its cover is the actual endomorphism cover, not a smaller singular order in that cover.

The local fixed-determinant sheaf deformation space therefore has at most one Kuranishi equation. If the virtual dimension is $d$, its completed ring has a presentation

$$
\widehat{\mathcal O}_{M,E}
\cong\mathbb C[[x_1,\ldots,x_{d+1}]]/(\kappa),
$$

where $\kappa$ may be zero and may have higher-order terms. This is not a quadratic-formality statement and does not exclude an excess-obstruction component.

## Remaining virtual step

The ordinary Euler cancellation (1) is valid even at these obstructed points. On its own it does not imply $e^{\mathrm{vir}}(M)=0$: the latter includes the virtual tangent class and virtual cycle of the whole moduli space.

The [cubic Milnor continuation](cubic-milnor.md) resolves this issue for rank three on $E(3)$. Formal extension of a Picard line bundle preserves the complete nonzero Higgs deformation germ and hence its intrinsic Behrend function. A localized normal-bundle Milnor identity expresses the virtual correction through that function and the obstruction line, whose cube is pulled back from the cubic determinant parameter space. Weighted Picard orbit cancellation then proves $e^{\mathrm{vir}}(M)=0$. This uses a global characteristic-class identity rather than ordinary Euler additivity.

No theorem excluding all genus-one trisections is needed. Ulmer's published theorem excludes rational multisections; its dimension heuristic for higher genus is not an established substitute. The cubic genus-one case is handled virtually in the continuation. At larger prime rank, or larger $n$, the arithmetic-genus bound (7) permits more complicated covers and higher-dimensional obstruction spaces; their virtual correction remains outside these results.
