# Polarized transport from a reducible elliptic fiber

Date: 2026-11-15. Status: new construction of a smooth projective comparison family for a sectioned elliptic surface with arbitrary singular fibers, awaiting independent review. The section may disappear in this family. The argument does not require an unpolarized virtual deformation theorem.

## Result and precise scope

Let \(f:X\to\mathbb P^1\) be a relatively minimal smooth projective elliptic surface with a section, \(H_1(X,\mathbb Z)=0\), and \(n=\chi(\mathcal O_X)\ge3\). Choose any ample line bundle \(H\) on \(X\), and put \(d=HF>0\).

There is a connected smooth algebraic base carrying a smooth projective family containing \(X\), with a relative genus-one fibration over \(\mathbb P^1\), no multiple fibers, and an actual relative ample line bundle. This family has a member whose Jacobian is nodal and nonisotrivial and at which the Noether–Lefschetz cup-product map is surjective for a suitable class.

Combined with [the comparison without coprimality](twisted-comparison-without-coprimality.md), [the period transfer](genus-one-period.md), and [the ordinary genus-one evaluation](genus-one-horizontal.md), this supplies the missing nonalgebraic rank-two transport for the surfaces in [the singular-fiber theorem](sectioned-singular-fiber.md). In particular, each nonalgebraic flux \(w\) has the same evaluated sector as its transported algebraic representative: the sector vanishes for \(wF=0\), and for \(wF=1\) it is

$$
z_w(\tau)=\frac12\left[
\eta(\tau/2)^{-12n}
+i^{\xi^2}\eta((\tau+1)/2)^{-12n}
\right],
\tag{1}
$$

in the established normalized sector convention, where \(\xi\) is an integral lift of \(w\). The square modulo four and the pairing with \(F\) are preserved in the family.

The construction below starts with a sectioned surface. Its extension to an arbitrary initially sectionless torsor requires an additional exponential-image statement described at the end; that statement is not silently assumed.

## Why the section cannot be kept

A relatively ample class cannot in general be chosen in \(\langle B,F\rangle\) on a reducible-fiber surface. Nor does preserving an arbitrary ample class together with \(B,F\) necessarily permit smoothing the reducible fibers.

For example, suppose there is one \(I_2\) fiber, with component \(C\) disjoint from \(B\), and all other fibers are irreducible. Then \(C^2=-2\) and \(BC=FC=0\). The divisor

$$
H=3B+bF-C,\qquad b>3n,
$$

is ample. Its intersections with \(C,F-C,B\) are \(2,1,b-3n\). If \(D\ne B\) is an irreducible horizontal curve, then \(CD\le FD\), so \(HD\ge(b-1)FD>0\); its square is positive as well.

In a sectioned family preserving \(H\), the class \(C=3B+bF-H\) remains algebraic. Riemann–Roch gives \(\chi(\mathcal O(C))=n-1>0\), so either \(C\) or \(K-C\) is effective. Both have fiber degree zero and square \(-2\). This is impossible on a surface whose fibers are all irreducible, where an effective vertical divisor is a sum of whole fibers. Thus a proof that fixes all three classes would fail on this example.

The construction instead fixes \(F,H\) and allows \(B\) to lose Hodge type.

## Smooth proper Jacobian family

The sectioned surface \(X\) is the minimal resolution of its minimal Weierstrass model. Vary its coefficients in

$$
A\in H^0(\mathbb P^1,\mathcal O(4n)),\qquad
B\in H^0(\mathbb P^1,\mathcal O(6n)).
$$

Near the original pair, retain the minimal Weierstrass locus. Its only surface singularities are rational double points. General nearby coefficients have distinct discriminant zeros, and therefore only nodal fibers and nonconstant \(j\)-invariant.

Resolve this family simultaneously after the finite analytic Weyl base changes at its finitely many rational double points. The precise input is the simultaneous-resolution theorem stated in [Wahl, *Simultaneous resolution of rational singularities*, p. 44](https://www.numdam.org/item/CM_1979__38_1_43_0.pdf): the versal deformation of a rational double point admits simultaneous resolution after its Weyl cover. Pull back those local constructions and glue them with the unchanged smooth complement.

If the resulting base is singular, resolve a component dominating the coefficient base and pull back the simultaneous resolution. Choose a point above the original parameter. This gives a smooth proper analytic family

$$
\mathcal J\longrightarrow S,\qquad
g:\mathcal J\longrightarrow\mathbb P^1\times S,
\tag{2}
$$

with central fiber \(X\), after shrinking \(S\) to a small smooth contractible neighborhood. Each fiber of (2) is the minimal sectioned elliptic surface of the corresponding Weierstrass model. The map to the coefficient base is dominant and is a local isomorphism at general points above the nodal locus. Such points occur arbitrarily close to the chosen central point.

No relative ampleness is claimed for (2). This is exactly where the root obstruction prevents an unjustified projectivity assertion.

## Joint translation family

After shrinking \(S\), the canonical bundle formula in (2) gives

$$
K_{\mathcal J/S}\cong g^*\mathcal O_{\mathbb P^1}(n-2),
\qquad
R^1g_*\mathcal O_{\mathcal J}\cong
\operatorname{pr}_1^*\mathcal O_{\mathbb P^1}(-n).
\tag{3}
$$

A factor pulled back from \(S\) can be trivialized on this small base. One may also read (3) directly from the relative Weierstrass dualizing bundle and crepancy of the simultaneous resolution.

There is a natural sheaf of vertical Hamiltonian vector fields associated with \(\mathcal O(-n)\). Locally on the curve choose a coordinate \(z\) and use (3) to choose a nonvanishing relative two-form \(\omega\) on \(\mathcal J/S\). The equation

$$
\iota_{v_u}\omega=g^*(u\,dz)
\tag{4}
$$

defines the field corresponding to a local section \(u\) of \(\mathcal O(-n)\), with the evident change of local frames. It is vertical because \(\omega^{-1}(dz,dz)=0\). It is holomorphic on the resolved family, including the critical locus.

For a nonreduced Kodaira fiber the entire relative tangent sheaf need not be the pullback of \(\mathcal O(-n)\). Equation (4) only supplies the required natural subsheaf of vertical fields; these fields may vanish along critical components. On a smooth fiber they are the usual translation fields.

Each field is complete along its compact fibers. Local holomorphic flows extend for all finite complex times because their trajectories remain in a compact fiber, and depend holomorphically on the parameters. The fields commute: their coefficients come from the curve, on which every vertical field acts trivially.

Choose a Čech cover of \(\mathbb P^1\) and representatives \(u_{ij,a}\) of a basis of

$$
V=H^1(\mathbb P^1,\mathcal O(-n)),\qquad \dim V=n-1.
$$

Over overlaps glue the local pieces of \(\mathcal J\times V\) by

$$
\exp\left(\sum_{a=1}^{n-1}v_a\,v_{u_{ij,a}}\right).
\tag{5}
$$

The Čech cocycle identity and commutativity make these genuine gluing maps. They construct a joint analytic family

$$
\mathcal X\longrightarrow S\times V,
\qquad
\mathcal X\longrightarrow\mathbb P^1\times S\times V.
\tag{6}
$$

It is smooth and proper over \(S\times V\): these properties hold on the local pieces and descend under the displayed isomorphisms. Its \(v=0\) slice is (2). For fixed \(s\), it is locally isomorphic over the curve to \(\mathcal J_s\), so it has the same Kodaira fiber types and no multiple fibers.

This is the explicit translation-cocycle construction of a tautological Tate–Shafarevich family; compare [Claudon–Höring–Lin, Proposition 3.17 and Construction 3.14](https://msp.org/gt/2019/23-7/gt-v23-n7-p01-s.pdf). The argument (3)–(5) supplies its lift to the smooth simultaneous resolutions, including the reducible and nonreduced Kodaira fibers, rather than assuming that a Weierstrass-model statement already gives that lift.

## The polarization obstruction

Transport \(H\) as an integral cohomology class in a small contractible neighborhood of \((0,0)\) in (6). Let

$$
\sigma_H(s,v)\in H^2(\mathcal X_{s,v},\mathcal O_{\mathcal X_{s,v}})
$$

be its image in the holomorphic Hodge quotient bundle. The zero locus is precisely the locus where \(H\) remains of type \((1,1)\).

The derivative of \(\sigma_H\) in the \(V\)-directions at the central point is, up to the harmless sign of the gluing convention,

$$
\boxed{
D_V\sigma_H=\pm d\cdot\operatorname{id}:
H^1(\mathbb P^1,\mathcal O(-n))
\xrightarrow{\ \sim\ }H^2(X,\mathcal O_X).
}
\tag{7}
$$

Here the identification is the Leray isomorphism. Indeed \(R^1f_*\mathcal O_X=\mathcal O(-n)\), and the base curve has no \(H^2\).

To verify the scalar in (7), consider the homomorphism from the connected translation group to the degree-zero relative Picard group,

$$
a\longmapsto t_a^*H\otimes H^{-1}.
$$

On a smooth elliptic fiber its differential is multiplication by \(\pm d\). Both Lie sheaves are locally free of rank one on \(\mathbb P^1\), so the generic-fiber equality is an equality on the entire curve. Connected translations preserve every component multidegree; reducible fibers introduce no extra infinitesimal term in this identity.

For a first-order translation cocycle \(\varepsilon u_{ij}\), the obstruction to gluing local extensions of \(H\) is therefore the Čech class \(\pm d[u_{ij}]\), viewed by Leray in \(H^2(\mathcal O_X)\). This is also the usual obstruction obtained by cupping its Kodaira–Spencer class with \(c_1(H)\), proving (7).

Since \(d>0\), the holomorphic implicit-function theorem gives, after shrinking, a unique holomorphic graph

$$
v=v(s),\qquad v(0)=0,\qquad \sigma_H(s,v(s))=0.
\tag{8}
$$

Restriction of (6) to (8) is a smooth proper family \(\mathcal X_H\to S\) in which \(F,H\) remain algebraic. Its Jacobian is \(\mathcal J_s\). Thus its general nearby Jacobian is nodal and nonisotrivial. There is no claim that the original section remains algebraic.

## Relative projectivity

Shrink \(S\) to a contractible Stein neighborhood. The flat integral class \(H\) extends to \(H^2(\mathcal X_H,\mathbb Z)\) by the differentiable local trivialization. Its image in \(H^2(\mathcal X_H,\mathcal O_{\mathcal X_H})\) is zero: the Leray spectral sequence and Stein vanishing identify that image with the section \(\sigma_H=0\) of \(R^2\pi_*\mathcal O_{\mathcal X_H}\).

The exponential sequence therefore produces a holomorphic line bundle \(\mathcal H\) on \(\mathcal X_H\) restricting to the prescribed \(H\). Since \(H^1(X,\mathcal O_X)=0\), its central restriction is determined by its first Chern class. Any remaining pullback line from the base can be harmlessly trivialized.

Ampleness of the central restriction is open. After another shrinking, \(\mathcal H\) is relatively ample. A sufficiently high power has vanishing higher cohomology and gives a relative embedding into a fixed projective space. This proves actual relative projectivity; it is not an appeal to projectivity of the individual fibers.

## An algebraic comparison family

Use the graph of the relative genus-one map together with that embedding to obtain

$$
\mathcal X_H\hookrightarrow
\mathbb P^N\times\mathbb P^1\times S.
$$

It gives an analytic classifying map into the algebraic Hilbert scheme of \(\mathbb P^N\times\mathbb P^1\). Take the reduced irreducible Zariski closure \(Z\) of its image.

Restrict \(Z\) to the algebraic open locus on which the universal surface is smooth and its projection to \(\mathbb P^1\) is a flat connected genus-one fibration. We may also require that every curve fiber contain a point where this projection is smooth. This is an open condition: the image of the smooth locus is open in \(\mathbb P^1\times Z\), and the projection of its closed complement to \(Z\) is closed because \(\mathbb P^1\) is proper. It holds on the analytic family, since every nonmultiple Kodaira fiber has a multiplicity-one component. It excludes every multiple fiber.

These surfaces have \(K^2=0\), \(H_1=0\), and \(\chi(\mathcal O)=n\), as on the original smooth family. A genus-one surface with \(K^2=0\) is relatively minimal, since every blowup would lower \(K^2\). Thus the ordinary genus-one endpoint theorem applies on this open locus. The restriction of \(\mathcal O_{\mathbb P^N\times\mathbb P^1}(1,1)\) is an actual relative very ample line bundle, so no extension of the original \(H\) over all of \(Z\) is needed.

The [period-transfer lemma](genus-one-period.md) proves that at a nodal nonisotrivial Jacobian point the analytic family has the Cox cup-product surjectivity property. Its condition is open. The analytic image meets the smooth locus of its Zariski closure: otherwise that closure would be contained in its own proper singular locus. Hence there is such a surjectivity point in the smooth locus of \(Z\).

Resolve \(Z\), retaining the above open surface/fibration conditions. Pulling back the universal family gives a smooth projective family over a connected smooth algebraic base. The original Hilbert point has a preimage by properness of the resolution, so the original surface remains a fiber. The chosen smooth surjectivity point lifts unchanged, and the differential of the analytic classifying map factors through the algebraic Kodaira–Spencer map there. Consequently the algebraic family has the same required surjectivity.

This algebraization step is essential: the invariant comparison is then applied in a genuinely smooth projective algebraic family. No virtual fundamental class for an unpolarized analytic family is invoked.

## Flux and coefficient transport

For a prescribed flux, pass to the finite étale cover of the smooth algebraic base which marks its finite local system \(R^2\pi_*\mu_2\), and take the connected component containing the selected initial marking. It still surjects onto the connected base. The fiber class \(F\) comes from the global map to \(\mathbb P^1\), and the intersection form is parallel, so \(wF\) and \(\xi^2\bmod4\) are unchanged.

The [BGJK source, §4.3 and §5.1](../input/arxiv-2308.02288v2/source/main.tex) supplies étale-local Azumaya extension, the trace-free relative obstruction theory, and algebraization of a flux near a point satisfying the cup-product criterion. The new [blowup comparison without coprimality](twisted-comparison-without-coprimality.md) supplies the missing proper invariant transport along this connected smooth projective family. A nontrivial prime-rank Brauer class is automatically stable at the original fiber; algebraic intermediate fibers are handled by that generalized comparison, rather than assumed stable.

At an algebraic comparison fiber the ordinary genus-one formula applies because the family still has no multiple fibers. Its result depends only on \(n,wF,\xi^2\bmod4\), and agrees with (1) or the even-fiber vanishing. This establishes the needed coefficientwise equalities. The explicit eta expressions then give their convergence and holomorphic continuation. Together with the independently evaluated algebraic sectors, the complete rank-two finite Fourier sum on the original sectioned surface is the same evaluated sum as in the nodal model.

## Initial sectionless torsor

The same proof starts from any torsor which is already known to lie in the exponential image

$$
H^1(\mathbb P^1,\mathcal O(-n))
\longrightarrow H^1(\mathbb P^1,\mathcal J^0)
\longrightarrow H^1(\mathbb P^1,\mathcal J),
$$

where \(\mathcal J\) is the sheaf of sections of its Jacobian and \(\mathcal J^0\) its connected translation subsheaf. One centers the translation parameter at that torsor, and the derivative (7) is unchanged.

For an arbitrary initially sectionless surface with reducible fibers, this exponential-image assertion has not been established here. It cannot be inferred solely from \(H^3(J,\mathbb Z)=0\): the integral Leray differential from the fiber-component part of \(H^0(R^2f_*\mathbb Z)\) can affect \(H^2(R^1f_*\mathbb Z)\). A Brauer–Tate–Shafarevich comparison compatible with the quotient by vertical component classes would settle that additional extension. The theorem proved above needs no such assertion because the initial sectioned torsor is the zero class.
