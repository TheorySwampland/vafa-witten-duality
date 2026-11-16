# Rank-two S-duality with arbitrary sectioned singular fiber

Date: 2026-11-15. Status: completed rank-two theorem for every sectioned minimal elliptic surface of height at least three, with arbitrary singular fibers, and all its point blowups. The new proof remains awaiting independent review.

## Theorem

Let $X\to\mathbb P^1$ be a relatively minimal smooth projective elliptic surface with a section, $H_1(X,\mathbb Z)=0$, and $\chi(\mathcal O_X)=n\ge3$. Allow arbitrary Kodaira singular fibers. Then the full specified rank-two S-duality statement holds on $X$ and every finite sequence of its point blowups, for every polarization, algebraic electric class and permitted representative.

The new [polarized transport theorem](elliptic-twisted-transport.md) constructs a smooth projective deformation of the given $X$ to a genus-one surface with nodal Jacobian, preserving an ample class but allowing the original section to disappear. The period-transfer and ordinary comparison below do not require a section on the endpoint. An arbitrary initially sectionless genus-one torsor is not included: its own family extension remains separate.

## Completed numerical input

The [ordinary genus-one theorem](genus-one-horizontal.md) evaluates every algebraic rank-two sector on every smooth projective relatively minimal genus-one surface over $\mathbb P^1$ without multiple fibers, with $H_1=0$ and $\chi=n\ge3$. It permits arbitrary singular fibers and does not require a section. Its proof uses a concrete $E_8$ comparison surface, the actual Mochizuki universal inputs, and the generalized odd-exceptional blowup identity.

For an algebraic determinant $c$, its normalized horizontal series is zero when $cF$ is even, and equals

$$
\frac12\left(
\eta(\tau/2)^{-12n}
+i^{c^2}\eta((\tau+1)/2)^{-12n}
\right)
\tag{1}
$$

when $cF$ is odd. The only vertical support is the two residues $0,F$, with the values recorded in [the arbitrary singular-fiber algebraic evaluation](sectioned-singular-fiber.md). Thus every ordinary algebraic endpoint produced by the deformation argument is already evaluated.

## Period input after a polarized smoothing

On the integral-fiber locus, [the genus-one period theorem](genus-one-period.md) identifies the polarized rational variation

$$
F^\perp/\mathbb QF
\cong H^1\bigl(\mathbb P^1,j_*R^1f_*\mathbb Q\bigr)
\tag{2}
$$

with that of the relative Jacobian. Local translations used to form a torsor act trivially on the fiber's first cohomology. On the Jacobian use the orthogonal complement of its flat section-fiber lattice; on the torsor use the orthogonal complement of the flat fiber and preserved ample class $H$. The quotient lifts are identified by

$$
q_H(x)=x-\frac{Hx}{HF}F.
\tag{3}
$$

This is a flat rational polarized Hodge isomorphism, so it commutes with the Gauss–Manin connection. A class with surjective Noether–Lefschetz map on the nodal Jacobian, supplied by Cox's criterion as used in the authoritative PGL–SL source, therefore gives such a class on the polarized torsor family. The [polarized-smoothing construction](elliptic-twisted-transport.md) supplies the required local submersion to the full Jacobian deformation base. It resolves the Weierstrass smoothing simultaneously, glues complete vertical Hamiltonian translation flows parametrized by $H^1(\mathbb P^1,\mathcal O(-n))$, and computes the ample-class obstruction derivative as $\pm(HF)$ times the identity. The holomorphic implicit-function theorem gives a graph preserving $H$ over the Jacobian deformation parameters. The relative exponential sequence supplies an actual line bundle, whose central ampleness gives relative projectivity. Finally the graph of the elliptic fibration and a high-power embedding algebraize the family in a Hilbert scheme, retaining the no-multiple-fiber condition. Formula (2) is used only after reaching the integral-fiber locus, so it does not omit the central reducible-fiber root classes.

## Every nonalgebraic flux

Apply [the comparison without coprimality](twisted-comparison-without-coprimality.md) to any nonalgebraic rank-two flux $w$ on the original surface. It transports the flux through the connected smooth projective family to the accessible nodal-Jacobian member, then algebraizes it nearby. Its complete normalized twisted series equals the ordinary horizontal series at that algebraic endpoint. One endpoint works for the entire series of this flux.

The Seiberg–Witten classes stay in the fiber line and remain algebraic throughout the family. A nonalgebraic initial flux cannot become a vertical-supported residue at the comparison point. Fiber degree and square are topological invariants in the marking. The ordinary formula (1) consequently gives

$$
\boxed{
z_{X,w}=
\begin{cases}
\dfrac12\left(D_0+i^{\xi^2}D_1\right),&wF=1,\\[4pt]
0,&wF=0,
\end{cases}}
\tag{4}
$$

where $\xi$ is any integral lift, $D_0=\eta(\tau/2)^{-12n}$ and $D_1=\eta((\tau+1)/2)^{-12n}$. The lift-independence follows from the square change under $\xi\mapsto\xi+2L$.

Together with the already evaluated algebraic sectors, (4) is the full flux formula previously proved on the nodal sectioned family. No fixed electric determinant is required to remain algebraic along the smoothing: the target's algebraic sectors were evaluated on the target itself, while its nonalgebraic fluxes are transported separately.

## Analytic conclusion

The topological section-fiber lattice on the original $X$ is unimodular, and its orthogonal complement is the same even unimodular lattice used in [the all-height finite Fourier calculation](extra-picard-horizontal.md). The fiber line, canonical class, signature and Euler number are unchanged by the smoothing. Therefore the same finite Gauss identities give exactly the required PSU Fourier transform and S-law, with the prescribed branch of $(2\tau/i)^{-6n}$.

Every sector in (4) and every algebraic sector is a finite eta combination or zero. Its series converges absolutely near the cusp and extends holomorphically to the upper half-plane. These facts give both analytic clauses, before taking the finite Fourier sum.

Finally, [the all-flux blowup theorem](general-blowup.md) and [analytic blowup transfer](blowup-s-duality.md) propagate all three clauses through any finite sequence of point blowups with arbitrary centers. The original special smooth-fiber center was used only in the independent geometric evaluation proving the ordinary formula, and is not a restriction on this propagation.

This proves the stated theorem. Multiple fibers and arbitrary initially sectionless genus-one torsors are not included. For the latter, extension of a general Tate–Shafarevich class through the Jacobian smoothing still needs a component-compatible exponential-image argument; it is not inferred from the period calculation alone.
