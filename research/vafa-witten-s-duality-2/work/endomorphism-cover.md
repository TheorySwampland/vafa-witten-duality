# Euler vanishing from the endomorphism cover

Date: 2026-11-15. Status: new global vanishing argument, awaiting independent review. The proof concerns genuinely twisted rank-two sheaves of even fiber degree. It uses the entire proper sheaf moduli space, including non-locally-free sheaves. It does not identify the generalized ordinary zero-flux horizontal invariant with an ordinary Euler characteristic.

## Result

Let $f:X\to\mathbb P^1$ be a very general sectioned $E(3)$ with integral nodal fibers and zero section $B$. Let $\alpha\in\operatorname{Br}(X)[2]$ be nonzero. Fix a numerical class of rank-two $\alpha$-twisted torsion-free sheaves of even degree on a geometric generic fiber, and let $M$ be its proper moduli space with the fixed-determinant convention of the research task. Then

$$
\boxed{e(M)=0.}
\tag{1}
$$

Together with the obstruction vanishing in [the twisted spectral note](twisted-spectral.md), this gives

$$
e^{\mathrm{vir}}(M)=e(M)=0,
\qquad
\boxed{Z_0=Z_1=0.}
\tag{2}
$$

The proof constructs an algebraic map to a space of finite double covers of the base. Each fiber has a finite étale double cover carrying a generalized Jacobian action. Its orbits have Euler characteristic zero. This avoids assuming that a Fourier–Mukai transform is a sheaf at every boundary point.

## Generic algebra

Put $k=\mathbb C(\mathbb P^1)$ and write $X_\eta$ for the generic elliptic curve. The [twisted spectral note](twisted-spectral.md) proves the following facts, which are the input here:

* The restriction of $\alpha$ to $X_\eta$ is nonzero, so no rank-one $\alpha$-twisted torsion-free sheaf exists there.
* The generic-fiber restriction $E_\eta$ is geometrically semistable. Otherwise its unique maximal destabilizing line would descend and trivialize that Brauer class.
* At even fiber degree, the algebra

    $$
    D_E=\operatorname{End}_{X_\eta}(E_\eta)
    $$

    is a quadratic field extension of $k$.

* If $\widetilde C_E$ is the smooth projective curve with function field $D_E$, then $g(\widetilde C_E)\ge1$.

For the third statement, every nonzero endomorphism of $E_\eta$ is invertible: an endomorphism of generic rank one would give a forbidden twisted line. Its determinant is a nonzero global function on the proper curve, hence an element of $k^*$. Thus $D_E$ is a division algebra. Its center is a finite extension of $k$, whose Brauer group vanishes by Tsen, so $D_E$ is a field. Over $\overline k$, the rank-two semistable degree-zero classification allows endomorphism algebras $\overline k\times\overline k$, $M_2(\overline k)$, or the dual numbers; only the first is the scalar extension of a field in characteristic zero. Twisting by a line of suitable degree reduces the even-degree case to degree zero.

The last statement uses the eigenline over $D_E$ to split the generic Brauer class. Ulmer's theorem excludes such splitting over a rational extension, by the torsor argument in the companion note. In particular this is a statement about the actual endomorphism field, not an assumed spectral compactification.

## The finite cover at every sheaf

Define

$$
\mathcal A_E=f_*\mathcal E nd_X(E).
$$

This is a coherent $\mathcal O_{\mathbb P^1}$-algebra with generic fiber $D_E$. It is torsion-free: a section annihilated by a nonzero base function would be a torsion section of $\mathcal E nd(E)$. Therefore it is locally free of rank two. Commutators vanish on the generic fiber and hence everywhere, so this pushforward algebra is commutative.

The ordinary endomorphism sheaf on $X$ is not asserted to be commutative. Commutativity is used only for the algebra of endomorphisms over the whole elliptic fibers, namely $f_*\mathcal E nd(E)$.

The rank-two trace and the unit split the algebra as

$$
\mathcal A_E=\mathcal O_{\mathbb P^1}\oplus\mathcal L_E,
\qquad \mathcal L_E\cong\mathcal O_{\mathbb P^1}(-d_E).
\tag{3}
$$

The trace here agrees generically with the field trace of $D_E/k$. Cayley–Hamilton makes the square of a trace-free element scalar, so the algebra structure is determined by a nonzero section

$$
q_E\in H^0(\mathbb P^1,\mathcal O(2d_E)),
$$

up to multiplication by a nonzero square. It is not a square in $k$, because $D_E$ is a field. The corresponding finite flat integral curve is

$$
C_E=\operatorname{Spec}_{\mathbb P^1}\mathcal A_E.
\tag{4}
$$

It may be singular and nonnormal. Its normalization is $\widetilde C_E$, and its arithmetic genus is $d_E-1$. Thus $d_E\ge2$.

The adjunction map $f^*\mathcal A_E\to\mathcal E nd(E)$ makes $E$ into a module over $f^*\mathcal A_E$. Equivalently, for the finite morphism

$$
p_E:Y_E=X\times_{\mathbb P^1}C_E\longrightarrow X,
$$

there is an $\alpha$-twisted sheaf $\mathcal F_E$ on $Y_E$ such that $p_{E*}\mathcal F_E=E$. Its generic rank over $Y_E$ is one. This module presentation exists for every torsion-free $E$ and needs no WIT or local-freeness assumption.

As a byproduct, (3) already gives another form of the obstruction calculation:

$$
\operatorname{Hom}_X(E,E(K_X))_0
=H^0(\mathbb P^1,\mathcal L_E(1))
=H^0(\mathbb P^1,\mathcal O(1-d_E))=0.
\tag{5}
$$

## Algebraic support map

At a fixed numerical class the sheaves are bounded. The integers $d_E$ take only finitely many values, as established in detail in [the family note](spectral-family.md). Here is the needed argument. Stratify $M_{\mathrm{red}}$ into smooth locally closed subspaces $S$. The derived endomorphism complex of an étale universal family descends, and its pushforward

$$
\mathcal K=R(f\times\operatorname{id}_S)_*R\mathcal Hom(\mathcal E,\mathcal E)
$$

is a bounded coherent complex on $\mathbb P^1\times S$ with derived base change. Generic flatness for its finitely many cohomology sheaves gives a dense open subspace $U\subset S$ where $\mathcal H^0(\mathcal K)$ commutes with base change and has fiber $f_*\mathcal E nd(E)$. Flatness over $U$ and the rank-two vector-bundle fibers make it a vector bundle. Its trace-free line bundle has constant degree $-d_E$ on each connected component of $U$. Induction on the lower-dimensional closed complement gives finitely many such strata, hence finitely many $d_E$.

This argument is used only to bound $d_E$ for the one fixed numerical class. The group-invariant strata used below are the coarser minimal-degree strata $M_d$, rather than the auxiliary flattening strata. No uniform bound across all second Chern classes is required.

There is also an intrinsic way to construct the support map without choosing those algebra trivializations in families. Equation (3) gives

$$
d_E=\min\{j\ge0:\operatorname{Hom}_X(E,E(jF))_0\ne0\},
\qquad
\dim\operatorname{Hom}_X(E,E(d_EF))_0=1.
\tag{6}
$$

Upper semicontinuity therefore gives a finite stratification by locally closed reduced subspaces $M_d$ with $d_E=d$. On $M_d$, relative cohomology and base change gives a line bundle $\mathcal H_d$ whose fiber is the last Hom space in (6). The scalar automorphisms of a stable sheaf act trivially on endomorphisms, so this line bundle descends from an étale universal gerbe to the coarse moduli space.

A nonzero $\phi\in\mathcal H_{d,E}$ satisfies

$$
\phi^2=q\operatorname{id}_E,
\qquad q=\tfrac12\operatorname{tr}(\phi^2)=-\det\phi\in H^0(\mathbb P^1,\mathcal O(2d)),
$$

with $q\ne0$. Rescaling $\phi$ rescales $q$ by its square. Taking its projective class gives an algebraic morphism

$$
h_d:M_d\longrightarrow\mathbb P H^0(\mathbb P^1,\mathcal O(2d)),
\qquad E\longmapsto[q].
\tag{7}
$$

Nilpotent structure on the moduli strata has no effect on the Euler argument. For the line-bundle assertion, the relative global derived Hom complex on $M_d$ has no negative fiber cohomology and has constant dimension one in degree zero. The degree-zero cohomology is therefore locally free and commutes with base change. One need not impose flatness of every higher cohomology sheaf on these group-invariant strata. The construction via (6) gives (7) directly on each $M_d$.

Fix a point $[q]$ of the image and choose an actual nonzero representative $q$. Let

$$
\widehat M_{d,q}=\{(E,\phi):E\in h_d^{-1}([q]),\ \phi^2=q\operatorname{id}_E\}.
$$

This is a finite étale $\mu_2$-torsor over $h_d^{-1}([q])$. Indeed, the condition is a nonzero quadratic equation in the one-dimensional line $\mathcal H_{d,E}$. The two markings $\phi,-\phi$ are distinct even in the moduli problem: every automorphism of $E$ is scalar and therefore cannot conjugate $\phi$ to $-\phi$. Consequently

$$
e_c(\widehat M_{d,q})=2e_c(h_d^{-1}([q])).
\tag{8}
$$

This étale-torsor argument is essential. Euler characteristic of a general finite quotient need not equal the Euler characteristic upstairs divided by its order.

## Picard action on the complete marked fiber

Let

$$
C=C_q=\operatorname{Spec}\bigl(\mathcal O\oplus\mathcal O(-d)\bigr),
\qquad \xi^2=q,
\qquad G=\operatorname{Pic}^0(C).
$$

A marked point $(E,\phi)$ is exactly the associated twisted module $\mathcal F$ on $Y=X\times_{\mathbb P^1}C$, with the displayed algebra generator acting as $\phi$. For $L\in G$, define

$$
\mathcal F\longmapsto\mathcal F\otimes g^*L,
\qquad g:Y\to C,
\tag{9}
$$

and push forward to $X$. A Poincaré bundle rigidified at a smooth point of $C$ makes (9) an algebraic group action on the marked moduli fiber.

Here are the points ensuring that the action stays in this fiber, including its boundary:

* The pushforward remains torsion-free. An invertible sheaf on $C$ is trivial over a neighborhood of each finite fiber of $C\to\mathbb P^1$, so locally over the base the new pushforward is isomorphic to $E$.
* Tensoring by $\operatorname{Pic}^0(C)$ preserves the numerical Chern character. Since $\operatorname{Pic}^0(X)=0$, it also preserves the fixed determinant line bundle.
* Rank-two torsion-free sheaves for this nontrivial order-two Brauer class are automatically stable: a proper positive-rank destabilizing subsheaf would have rank one, which would trivialize the Brauer class over the function field of $X$.
* The endomorphism algebra (3) is unchanged. Over any open set of the base, an endomorphism of the pushed-forward sheaf commutes with the algebra action on the generic elliptic fiber, because that endomorphism algebra is the field $D_E$. The commutator then vanishes everywhere by torsion-freeness. Thus the **pushforward** endomorphism algebra is computed by $\mathcal A$-linear endomorphisms of $\mathcal F$. Tensoring by $g^*L$ cancels in those endomorphisms. In particular, $d$ and the minimality condition (6) are preserved.

No decomposition of the original sheaf into a spectral line bundle plus separate point or vertical corrections has been used. Such corrections are retained in the single module $\mathcal F$.

## Stabilizer and orbit Euler number

Write $\nu:\widetilde C\to C$ for the normalization. Its genus is positive. The generalized Jacobian fits into

$$
1\longrightarrow G_{\mathrm{aff}}\longrightarrow G
\xrightarrow{\nu^*}\operatorname{Jac}(\widetilde C)
\longrightarrow1,
\tag{10}
$$

where $G_{\mathrm{aff}}$ is a connected affine algebraic group. One obtains (10) from the normalization sequence of unit sheaves: the quotient $\nu_*\mathcal O_{\widetilde C}^*/\mathcal O_C^*$ is supported at finitely many singular points, and its connected group of sections is a quotient of unit groups of finite-dimensional algebras. Its higher cohomology vanishes, giving surjectivity on the degree-zero Picard groups.

Let $H\subset G$ stabilize a marked sheaf. An isomorphism of marked sheaves is algebra-linear, so it gives

$$
\mathcal F\otimes g^*L\cong\mathcal F
\qquad(L\in H).
$$

Pass to $X\times_{\mathbb P^1}\widetilde C$, resolve its finitely many surface singularities, and take the torsion-free pullback followed by the reflexive hull of $\mathcal F$. It is a rank-one twisted line bundle $\mathcal P$ on the resulting smooth surface $\widetilde Y$. The displayed isomorphism implies

$$
\mathcal P\otimes\widetilde g^*\nu^*L\cong\mathcal P,
\qquad\widetilde g^*\nu^*L\cong\mathcal O_{\widetilde Y}.
$$

The section $B$ avoids every nodal fiber singularity, so its base change gives a section $\widetilde C\to\widetilde Y$. Pulling back along that section yields $\nu^*L\cong\mathcal O_{\widetilde C}$. Therefore

$$
\boxed{H\subset G_{\mathrm{aff}}.}
\tag{11}
$$

Since $G$ is commutative, the orbit $G/H$ maps onto $\operatorname{Jac}(\widetilde C)$ with fiber $G_{\mathrm{aff}}/H$. As complex Lie groups this is a locally trivial fibration. Its compactly supported Euler characteristic is

$$
e_c(G/H)=e_c(G_{\mathrm{aff}}/H)\,e(\operatorname{Jac}(\widetilde C))=0.
\tag{12}
$$

The stabilizer need not be finite. Containment in the affine kernel is the sufficient and correctly proved statement.

## Global Euler integration

An algebraic group action on a finite-type complex variety admits a finite invariant stratification with geometric orbit quotients. Apply Rosenlicht's generic quotient theorem and induction on the dimension of the complement; [Bell–Ghioca–Reichstein, Theorem 1.1 and §7](https://arxiv.org/pdf/1408.4744), states the theorem for arbitrary algebraic groups and supplies a proof. Every orbit of the action (9) has Euler characteristic zero by (12). Constructible Euler integration along those quotients gives

$$
e_c(\widehat M_{d,q})=0.
$$

Equation (8) now gives $e_c(h_d^{-1}([q]))=0$. Integrating along (7), and summing over the finitely many $d$, proves

$$
e_c(M)=\sum_d e_c(M_d)=0.
$$

Properness gives $e_c(M)=e(M)$. By (5), every point is unobstructed for the fixed-determinant surface obstruction theory, so $M$ is smooth of the expected dimension and the virtual Euler number equals its ordinary Euler number. This proves (1)–(2).

## Ordinary irreducible spectral open

The same argument also gives a precise ordinary-sheaf result. Fix $c_1=mF$, $c_2=N$ and a polarization suitable for this charge, in the sense that its slope sign agrees with the fiber sign for all potentially destabilizing rank-one classes. Let $U$ be the locus of stable ordinary sheaves whose generic-fiber spectral support is an irreducible reduced bisection. This is the generic-fiber stable case over $k$, also called Case I in [Yamada, Fact 2.11 and Lemma 2.12](https://arxiv.org/pdf/1908.05027); it is an open condition.

Its generic endomorphism algebra is the quadratic field of that bisection. Ulmer's theorem gives positive genus of its normalization. Consequently the construction (3)–(7) applies and shows

$$
\operatorname{Ext}^2_X(E,E)_0=0\quad(E\in U).
\tag{13}
$$

The Picard action on a marked fiber also preserves ordinary stability at the chosen suitable polarization. Indeed it preserves the generic quadratic field and the geometric generic-fiber semistability. A saturated rank-one subsheaf of any resulting $E$ has first Chern class $D$ with $D\cdot F<0$: equality would give a line over $k$ in the irreducible generic-fiber bundle. The Chern-class relation for its rank-one quotient gives

$$
c_2(E)=\ell(Z)+\ell(W)+D(mF-D),
\qquad (2D-mF)^2\ge-4N.
$$

Suitability therefore makes $(2D-mF)\cdot H<0$, proving slope stability. The support-map fibers are preserved by the same generalized Jacobian action. The stabilizer proof still uses the rank-one module on the normalized base change and the section, with no Brauer-specific step. Equations (8)–(12) therefore yield

$$
\boxed{U\text{ is smooth of the expected dimension},\qquad e_c(U)=0.}
\tag{14}
$$

This includes point defects and bad-fiber behavior within the irreducible spectral open; no global Fourier–Mukai WIT condition is needed. It strengthens the earlier positive-genus Jacobian suggestion to an actual ordinary Euler calculation on the entire open locus. It does not replace that open's contribution to the virtual Euler number of a larger proper moduli space by $e_c(U)$. The repeated-section boundary still requires its full obstruction theory and scheme-theoretic attachment.

## Horizontal consequence and remaining limit

The all-coefficient comparison in [the determinant note](twisted-boundary.md) gives $Z_0=I_F$. Therefore the present result implies

$$
I_F=0,
\qquad [q^{N-3}]I_0=0\quad\text{for every odd }N.
\tag{15}
$$

The last conclusion uses the already proved odd-charge comparison, not an extension of the Picard action to ordinary semistable sheaves. The generalized zero-flux horizontal coefficients at even $N$ remain separate. At those charges, ordinary sheaves can have repeated generic spectral support and strictly semistable factors; their generic endomorphism algebra is not a quadratic field, and their horizontal invariant need not be an ordinary Euler number. The known $N=0,2$ vanishing and the unresolved $N=4$ Fulton calculation retain their stated scope.

Thus the rank-two S-duality target on the very general $E(3)$ is reduced to the all-even-charge zero-flux horizontal vanishing. No resolution for every surface or every prime rank is claimed.
