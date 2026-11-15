# Charge-two horizontal pair as a point Quot scheme

Date: 2026-11-15. Status: geometric and K-theoretic reduction; awaiting independent review. This note concerns $X=E(3)$, rank two, $c_1=0$, $c_2=2$. It identifies the horizontal Joyce–Song moduli scheme and eliminates its distinct-support contribution. The subsequent [collision calculation](horizontal-collision.md) evaluates the entire horizontal coefficient as zero.

## Choice of polarization

Work on a very general elliptic surface with $\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF$, $K_X=F$, and the intersection numbers of [the elliptic target](elliptic-target.md). Choose $H=2B+\beta F$, with $\beta>6$ odd, as in that target.

For the charges $c_2\le2$, generic-fiber semistability follows directly from a discriminant calculation, so no fiber-coprimality theorem is needed. If a slope-semistable rank-two sheaf of determinant zero had a destabilizing line on the generic fiber, its saturation on $X$ would have determinant $D=aB+bF$ with $a>0$ and $D\cdot H\le0$. Therefore $b\le-a(\beta-6)/2$ and

$$
D^2=-3a^2+2ab\le-a^2(\beta-3).
$$

The corresponding rank-one extension has $c_2=\ell_1+\ell_2-D^2\ge\beta-3>2$, a contradiction. Thus its restriction to the generic fiber is semistable.

For these small charges, a rank-one factor of equal $H$-slope must have first Chern class zero. Indeed, if $D=aB+bF$ and $D\cdot H=0$, oddness of $\beta$ implies $a=2t$, $b=-(\beta-6)t$, and hence

$$
D^2=-4(\beta-3)t^2.
$$

An equal-slope rank-one splitting with determinant zero has

$$
c_2=\ell_1+\ell_2-D^2\ge-D^2.
$$

For $c_2\le2$ and $\beta>6$, this forces $t=0$.

## Classification of the sheaf

Let $E$ be Gieseker-semistable with $(r,c_1,c_2)=(2,0,2)$, and write $E^{**}$ for its double dual.

First, a $\mu_H$-stable locally free sheaf $G$ with determinant zero and $c_2(G)\le2$ cannot occur. Stability gives $H^0(G)=0$ and $G^\vee\cong G$. Generic-fiber semistability and degree zero give

$$
h^0(G(F))\le h^0(G|_{F_{\mathrm{gen}}})\le2,
$$

using the restriction sequence and triviality of $\mathcal O(F)$ on a smooth fiber. Serre duality instead gives

$$
h^0(G(F))=h^2(G)\ge\chi(G)=6-c_2(G)\ge4,
$$

a contradiction.

Thus $E^{**}$ is strictly slope-semistable. A saturated equal-slope rank-one subsheaf is a line bundle of class zero by the numerical argument above, giving

$$
0\longrightarrow\mathcal O_X\longrightarrow E^{**}
\longrightarrow I_Z\longrightarrow0,
\qquad \ell(Z)=c_2(E^{**})\in\{0,1,2\}.
$$

The possibilities are restricted as follows.

* If $\ell(Z)=2$, then $E=E^{**}$, and its subobject $\mathcal O_X$ Gieseker-destabilizes it: $\chi(\mathcal O_X)=3>\chi(E)/2=2$.
* If $\ell(Z)=1$, a locally free extension would require the point to satisfy Cayley–Bacharach for $|K_X|$. This is impossible because $K_X=F$ is basepoint-free.
* If $\ell(Z)=0$, the extension splits because $H^1(\mathcal O_X)=0$.

Consequently

$$
E^{**}\cong\mathcal O_X^{\oplus2},\qquad
0\longrightarrow E\longrightarrow\mathcal O_X^{\oplus2}
\longrightarrow Q\longrightarrow0,\qquad \ell(Q)=2.
$$

Moreover $H^0(E)=0$, since any nonzero section would give a destabilizing copy of $\mathcal O_X$. Taking global sections identifies the two-dimensional framing space with $V=H^0(Q)$. Thus, intrinsically,

$$
E=\ker\bigl(H^0(Q)\otimes\mathcal O_X\longrightarrow Q\bigr).
\tag{1}
$$

Conversely every length-two sheaf $Q$ gives a semistable kernel (1). Any constant line $W\subset H^0(Q)$ has image of length at least one in $Q$, so the corresponding rank-one kernel has Euler characteristic at most two. A length-one submodule of $Q$ supplies a line for which equality holds. Hence every sheaf in this charge is strictly semistable.

The intermediate assertion that a slope-semistable locally free $E^{**}$ must split is false without the above case distinction. Locally free extensions of $\mathcal O_X$ by $I_Z$ can exist when $\ell(Z)=2$; it is Gieseker semistability of $E$ that excludes them here.

## Exact Quot presentation

Choose $L=H^\nu$ for $\nu$ sufficiently large, and put

$$
N=h^0(L),\qquad
0\longrightarrow M_L\longrightarrow H^0(L)\otimes\mathcal O_X
\longrightarrow L\longrightarrow0.
$$

The horizontal Joyce–Song pair scheme is

$$
\boxed{P^{\mathrm{hor}}_\nu\cong\operatorname{Quot}_X(M_L^\vee,2).}
\tag{2}
$$

Here the right side parametrizes zero-dimensional quotient sheaves of length two. To derive (2), write a section $s\in H^0(E\otimes L)$ using (1) as a linear map $H^0(L)^\vee\to V$. Composing with $V\otimes\mathcal O_X\to Q$ gives a morphism $H^0(L)^\vee\otimes\mathcal O_X\to Q$. The condition $s\in H^0(E\otimes L)$ says precisely that its restriction to $L^{-1}$ is zero. It therefore factors through $M_L^\vee$.

This induced map is surjective exactly when the Joyce–Song stability condition holds. A nonzero proper image has length one; its vector-space span in $V$ determines a rank-one subsheaf of $E$ with the same reduced Hilbert polynomial, containing $s$. Conversely, such an equal-polynomial subsheaf makes the image have length one. A one-dimensional coefficient span that generates a cyclic length-two quotient is allowed, consistently with Joyce–Song stability. These constructions commute with flat families and scalar equivalences.

## Fixed obstruction complex

Formula (2) is an identification of schemes; the fixed Vafa–Witten obstruction theory is not automatically the standard point-Quot obstruction theory.

Let $\rho:X\times P_\nu^{\mathrm{hor}}\to P_\nu^{\mathrm{hor}}$ be the projection and define the tautological rank-two bundles

$$
V=\rho_*Q,\qquad V_{\pm K}=\rho_*(Q\otimes K_X^{\pm1}),\qquad
S=\rho_*(E\otimes L).
$$

The fixed pair deformation complex gives the virtual tangent K-class

$$
T_{\mathrm{hor}}^{\mathrm{vir}}
=-R\rho_*R\mathcal Hom(E,E)_0+S-\mathcal O.
\tag{3}
$$

The subtraction of $\mathcal O$ accounts for projectivization of the framing. The trace-free surface deformation complex, including automorphisms at a semistable sheaf, is retained in (3); it must not be replaced by its stable-locus truncation. This is the surface-pair fixed part of the construction in [Tanaka–Thomas, §6](https://arxiv.org/html/1702.08488v4#S6).

Expanding $[E]=[V\otimes\mathcal O_X]-[Q]$ and applying Serre duality gives

$$
R\rho_*R\mathcal Hom(E,E)
=2V^\vee V-VV_K^\vee+R\rho_*R\mathcal Hom(Q,Q),
$$

because $\chi(\mathcal O_X)=3$. The standard Quot tangent class is

$$
T_{\mathrm{Quot}}^{\mathrm{vir}}
=S-R\rho_*R\mathcal Hom(Q,Q).
$$

Pulling back the Euler sequence on $\mathbb P^1$ and tensoring with $Q$ gives $[V_K]+[V_{-K}]=2[V]$. Substituting in (3) yields

$$
\boxed{
T_{\mathrm{hor}}^{\mathrm{vir}}
=T_{\mathrm{Quot}}^{\mathrm{vir}}
-V V_{-K}^\vee+H^0(K_X)^\vee\otimes\mathcal O.}
\tag{4}
$$

The rank check is useful: standard Quot virtual dimension is $2(N-1)$, while (4) has rank $2N-4=\operatorname{vd}(E)+\chi(E\otimes L)-1$. Therefore the original sheaf virtual dimension $-1$ does not by itself force this pair virtual class to vanish.

Equation (4) is an exact K-class calculation. The standard virtual cycle alone does not recover the required virtual cycle by a single Chern-class multiplication. The subsequent [Fulton-class argument](horizontal-collision.md) supplies a different complete route: the common underlying scheme and virtual tangent K-class determine the virtual cycle once the full Fulton class, including its upper components, is retained.

## Distinct support vanishes

For distinct points $p,q$,

$$
\operatorname{Ext}^1(I_p,I_q)=0.
$$

Indeed $\operatorname{Hom}(I_p,I_q)=0$, Riemann–Roch gives $\chi(I_p,I_q)=1$, and

$$
\operatorname{Ext}^2(I_p,I_q)
\cong H^0(I_pK_X)^\vee
$$

has dimension one because the canonical pencil is basepoint-free. Thus the sheaf is $I_p\oplus I_q$ on this open stratum. The pair scheme is a product of projective bundles over the ordered configuration space, modulo the free order-two permutation:

$$
\mathbb P(H^0(I_pL))\times\mathbb P(H^0(I_qL)).
$$

It is smooth of dimension $2N$. Its fixed obstruction bundle has rank four and contains the diagonal trace-free summand

$$
H^2(\mathcal O_X)\otimes\mathcal O,
$$

of rank two on the ordered cover. Its top Chern class is therefore zero. The virtual class vanishes on this open locus; descent follows by the finite étale degree-two cover and rational coefficients.

Consequently the charge-two horizontal virtual contribution is supported on the collision locus where $Q$ is concentrated at a single point. This is stronger than saying merely that the stable-sheaf contribution vanishes.

## Collision geometry

The remaining sheaf types are explicit.

* A nonsplit self-extension of $I_p$ is determined by a point of $\mathbb P(\operatorname{Ext}^1(I_p,I_p))=\mathbb P(T_pX)$. Its quotient $Q$ is a cyclic length-two sheaf. The pair fiber is an affine bundle of rank $N-2$ over $\mathbb P^{N-2}$: the nonzero quotient section gives the projective point, and the unipotent automorphism removes one direction from the subobject section. This stratum has dimension $2N-1$.
* At $E=I_p^{\oplus2}$, the pair fiber is $\operatorname{Gr}(2,H^0(I_pL))$, of dimension $2N-6$. Including $p$ gives dimension $2N-4$.

These dimensions do not permit deleting the collision strata. Near $I_p^{\oplus2}$ the trace-free sheaf deformation directions include $\mathfrak{sl}(V)\otimes T_pX$, while the trace-free obstruction includes $\mathfrak{sl}(V)\otimes H^2(\mathcal O_X)$. A local commutator description may organize the excess obstruction, but a global cone calculation is still needed to evaluate the virtual contribution through the cyclic/semisimple boundary.

The concrete next calculation is therefore a length-two point-Quot integral with the fixed obstruction theory (3), or a comparison theorem implementing (4) as an excess-intersection formula. The ordinary point-Quot invariant alone is insufficient because of its missing $-VV_{-K}^\vee+H^0(K)^\vee$ correction.
