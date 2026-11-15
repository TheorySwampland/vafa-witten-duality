# Exponential bound for the residue factor

Date: 2026-11-15. Status: new analytic reduction, awaiting independent review. A bound for the complete grouped residue remains unproved.

## Result

The explicit finite-product factor in the adjoint Nekrasov residue theorem has an exponential bound in the rectangle area, uniformly in the rectangle's aspect ratio. The statement survives removal of its finitely many collision poles and any fixed number of derivatives in a generic perturbation parameter.

This separates two issues in the [residue recursion](residue-recursion.md): the explicit finite product can be controlled exponentially, while the regular coefficient jets of the shifted partition functions remain uncontrolled uniformly as the resonance integers grow. The [finite Weyl-orbit reduction](weyl-residue-orbit.md) limits the number of required centers and derivative orders at each fixed collision. It does not evaluate those jets.

The [interpolation countermodel](interpolation-bound.md) also shows that the known pole geometry and generic analytic bounds cannot substitute for the missing geometric estimate. Even their conjunction permits divergent specialization.

## Lattice product lemma

Fix a nonreal \(b\), a positive integer \(D\), and positive constants bounding coordinate shifts. Let a rectangular grid have side lengths \(M,N\ge1\), and consider affine factors

\[
u+i+b(v+j),\qquad 0\le i<M,\quad0\le j<N,
\]

where \(u,v\in D^{-1}\mathbb Z\). Omit any zero factor. Let \(z\in\{0,1\}\) count the omitted factor. There is a constant \(C\), independent of \(M,N,u,v\), such that

\[
\prod_{\substack{0\le i<M,\ 0\le j<N\\u+i+b(v+j)\ne0}}
|u+i+b(v+j)|
\ge C^{-MN}(M+N)^{MN-z}.
\tag{1}
\]

The shifts need not be bounded for this lower bound; the coordinate-bound assumption is used only for numerator upper bounds below.

To prove (1), use real-linear invertibility of \((x,y)\mapsto x+by\) to bound its modulus below by a fixed multiple of \(\max(|x|,|y|)\). Suppose \(M\ge N\). Among the horizontal coordinates \(u+i\), remove one having smallest absolute value. The product of the remaining \(M-1\) distances is at least \(C_0^{-M}M^{M-1}\): ordered integer or fixed-denominator rational distances grow at least linearly, and the factorial estimate gives this bound uniformly in the shift.

Apply that estimate in each of the \(N\) rows. In the removed column, use the vertical coordinates \(v+j\). If a vertical coordinate vanishes but the full factor does not, use the horizontal coordinate, whose modulus is then at least \(1/D\). If the full factor vanishes, omit it. The resulting product is at least \(C_0^{-N}N^{N-z}\), after enlarging \(C_0\): replacing one exceptional coordinate by \(1/D\) loses at most one factor of \(N\), which is absorbed since \(N\le2^N\). Thus the total is at least

\[
C_1^{-MN}M^{MN-N}N^{N-z}.
\]

The loss relative to \(M^{MN-z}\) is \((N/M)^{N-z}\), bounded below by \(e^{-M}\) because \(N\log(M/N)\le M\). Since \(M\le MN\) and \(M+N\le2M\), absorb this loss into \(C^{-MN}\). The case \(N\ge M\) is symmetric.

For numerator shifts with \(|u|\le C_2M\), \(|v|\le C_2N\), every factor is at most \(C_3(M+N)\). Therefore a ratio of a fixed number of such rectangular products, with equal numerator and denominator degrees apart from a fixed integer \(a\), obeys

\[
|\text{ratio}|
\le C_4^{MN}(M+N)^{a+z},
\tag{2}
\]

after removing \(z\) zero denominator factors. Fixed multiples of the side lengths, and a fixed number of grids, only change the constants.

## Application to the residue prefactor

Use [Sysoeva–Bykov, equations (3.3) and (3.5)](https://arxiv.org/html/2209.14949v2#S3.SS1), in the conventions specified in the [recursion note](residue-recursion.md). Their ratio consists of one rectangle with sides \(2M,2N\), together with a fixed number of rectangles with sides \(M,N\), one pair for each additional color. At a VW resonance, normalize equivariant weights by a common scalar \(s\). Every factor then lies on a fixed-denominator affine lattice, with shifts bounded by fixed-rank multiples of \(M,N\). The same statement holds at the finite partial-Weyl centers.

The denominator bound (1) and the numerator upper bound prove (2) for this normalized finite product. In the central rectangle the excluded origin is already removed by the theorem. In each additional affine grid there is at most one zero, so the number of collision factors is bounded by a constant depending only on the rank. The unnormalized residue factor has one additional power of \(s\), as expected from its dimension as a residue in a Coulomb variable.

For an allowed nonzero pole, \(|s|(M+N)\) is bounded above and below by fixed positive constants, up to the finitely many color differences. Hence the additional powers of \(s\), or the factor converting the Coulomb residue to an \(s\)-residue, introduce only fixed powers of \(M+N\). Such factors can be absorbed in \(C^{MN}\).

Thus, away from collisions, the elementary prefactor is bounded by

\[
|\mathcal C_{uv;M,N}/d|\le C^{MN}.
\tag{3}
\]

This estimate applies to the actual finite-product factor, not the full residue, which includes shifted partition functions.

## Collision derivative

Perturb Coulomb parameters in a fixed generic direction, and use the dimensionless perturbation coordinate \(\tau=\delta/s\). Genericity can be chosen with constants depending only on the fixed rank. Every normalized denominator becomes an affine lattice factor plus a fixed linear function of \(\tau\).

Each nonzero affine lattice factor has modulus bounded below by a positive constant depending only on the lattice and its fixed denominator. A fixed sufficiently small circle \(|\tau|=\varepsilon\) therefore changes its modulus by at most a factor of two. Remove the \(z\) denominator factors vanishing at \(\tau=0\). Their product is a nonzero constant times \(\tau^z\), with \(z\) bounded in terms of rank. The remaining finite product is holomorphic in the fixed \(\tau\)-disk and obeys the exponential bound there.

Cauchy's derivative estimate then gives, for every fixed \(J\),

\[
\left|\partial_\tau^j
\left(\tau^z\mathcal C_{uv;M,N}(\tau)/d\right)\big|_{\tau=0}\right|
\le C_J^{MN},\qquad 0\le j\le J.
\tag{4}
\]

Changing back to physical Coulomb derivatives introduces \(|s|^{-j}\), another fixed power of \(M+N\), again absorbable into \(C_J^{MN}\). This proves the claimed uniform control of the regularized elementary residue factors.

## Remaining estimate

At a fixed collision, the partial-Weyl centers lie in a finite orbit, and active residue chains have bounded length. Extracting the grouped residue requires finite-order jets of the holomorphic remainders of partition-function coefficients at these centers. A sufficient new input would be a bound of the form

\[
\left|\text{required regular jet of }[q^k]Z
\text{ at a resonance center of rectangle area }MN\right|
\le C^{k+MN},
\tag{5}
\]

uniformly over the finite center types and all positive \(M,N\). Derivative orders may be bounded in terms of rank and the number of charts; no increase with \(k\) is needed for the compact product.

Combining (4), (5), bounded chain length and the polynomial number of possible pole locations would give an exponential bound for the signed grouped-residue sum. Indeed, only \(MN\le n\) can contribute to degree \(n\); finite convolutions of lower-degree coefficients cost only another exponential constant, and \(O(n\log n)\) possible poles can be absorbed into \(C'^n\). Equation (1) of the recursion note would then imply positive cusp-convergence radius for the compact toric product.

We have not proved (5), and it is a strong sufficient condition rather than an established viable estimate. Individual local blocks can retain large small-equivariant-parameter free energies which cancel only in the compact chart product. The [free-energy reduction](toric-free-energy.md) makes this issue explicit. A practical estimate may therefore have to retain the entire shifted compact product, or its connected logarithm, before taking absolute values; bounding each local jet separately may lose the needed cancellation.

The regular remainders at intermediate orbit centers matter, not only the final center outside the actual pole cones. Their nearest genuine pole can approach them at distance comparable to \(\min(M,N)/(M+N)\). Consequently a generic fixed-parameter convergence theorem does not provide the required uniform jet bound.

The new estimate removes the explicit rectangular prefactors as a source of superexponential loss. The remaining difficulty is the size of the grouped geometric coefficients evaluated near the degenerate Coulomb configurations.
