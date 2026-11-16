# Cubic obstruction line and virtual Euler vanishing

Date: 2026-11-15. Status: new rank-three virtual Euler vanishing theorem, awaiting independent review. The proof combines the determinant-line identity, formal Picard invariance of the Milnor function, and the intrinsic normal-bundle identity proved in [the corank-one note](corank-one-virtual-euler.md).

## Result

Let $X$ be a very general sectioned nodal $E(3)$ and let $\alpha\in\operatorname{Br}(X)[3]$ be nonzero. For every numerical class of rank-three $\alpha$-twisted torsion-free sheaves of geometric fiber degree divisible by three, its proper fixed-determinant moduli space satisfies

$$
\boxed{e^{\mathrm{vir}}(M)=e(M)=0.}
$$

Thus every genuinely nonalgebraic rank-three flux of fiber degree zero on this surface has identically zero geometric sector series. The proof includes non-locally-free sheaves and the locus with a one-dimensional obstruction; it does not assume the whole moduli space is smooth.

## Setting

Use the rank-three genuinely twisted zero-fiber moduli $M$ on a very general nodal $E(3)$ from [the higher-prime cover note](higher-prime-cover.md). Its virtual dimension is $d$, and that note proves

$$
e(M)=0,
\qquad \dim\operatorname{Ext}^2(E,E)_0\le1.
$$

Let $S\subset M_{\mathrm{red}}$ be the closed locus where the obstruction dimension is one. On $S$ the spaces

$$
\mathcal H_E=\operatorname{Hom}(E,E(F))_0,
\qquad \mathcal L_E=\operatorname{Ext}^2(E,E)_0
$$

form dual line bundles $\mathcal H=\mathcal L^\vee$, by cohomology and base change and Serre duality. The notation $\mathcal L$ denotes the obstruction line restricted to the reduced obstruction locus; it is not asserted to extend as a line bundle over all of $M$.

Every nonzero $\phi\in\mathcal H_E$ has irreducible characteristic polynomial

$$
z^3+q_2z+q_3,
\qquad q_i\in H^0(\mathbb P^1,\mathcal O(i)),
$$

and its spectral curve is a smooth elliptic curve. In particular $q_3$ is never identically zero, since otherwise the polynomial would have the factor $z$.

## Determinant controls the obstruction line

The cubic determinant is a nowhere-zero homomorphism of bundles

$$
\mathcal H^{\otimes3}\longrightarrow
H^0(\mathbb P^1,\mathcal O(3))\otimes\mathcal O_S.
$$

It defines a morphism

$$
\delta:S\longrightarrow
\mathbb P H^0(\mathbb P^1,\mathcal O(3))\cong\mathbb P^3
$$

with

$$
\boxed{\mathcal H^{\otimes3}=\delta^*\mathcal O(-1),
\qquad \mathcal L^{\otimes3}=\delta^*\mathcal O(1).}
\tag{1}
$$

Thus, in rational cohomology,

$$
c_1(\mathcal L)=\frac13\delta^*h,
\qquad h=c_1(\mathcal O_{\mathbb P^3}(1)).
\tag{2}
$$

The morphism is proper because $S$ is closed in the proper moduli space. Unlike the full characteristic-polynomial map, (1) needs neither a weighted-projective target nor a choice of spectral generator.

## Local Milnor function from the nonzero Higgs cone

A minimal local derived chart at a point of $S$ is the derived zero locus of one holomorphic function $\kappa$ on a smooth space $U$ of dimension $d+1$. The fixed-determinant Higgs obstruction cone is locally the critical locus of

$$
W(x,t)=t\kappa(x).
\tag{3}
$$

At $t\ne0$, multiplication by the holomorphic unit $t$ does not change the local hypersurface Milnor fiber, after adding the smooth $t$ direction. Define

$$
\mu(x)=(-1)^d\bigl(\chi(\operatorname{MF}_{\kappa,x})-1\bigr).
$$

[Behrend's critical-locus formula, equation (4)](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p06-p.pdf), applied to (3), gives

$$
\boxed{\nu_{N}(E,\phi)=-\mu(E)\qquad(\phi\ne0).}
\tag{4}
$$

Here $N$ is the actual trace-free Higgs obstruction cone, and $\nu_N$ is its intrinsic Behrend function. Its scaling action makes the right side independent of the nonzero scalar multiplying $\phi$. Thus (4) gives a global constructible function on $S$ even if no single hypersurface chart exists globally. Nilpotent structure on $N$ is retained through its Behrend function.

## The established hypersurface identity

For a nowhere-dense hypersurface $M=Z(\kappa)$ in a smooth variety, cut out by a section of a line bundle $L$, [Parusiński–Pragacz, Theorem 0.2](https://www.impan.pl/~pragacz/download/charfin.pdf), gives

$$
c^{\mathrm{vir}}(M)-c_{\mathrm{SM}}(M)
=(-1)^d i_*\left(c(L|_S)^{-1}\cap c_{\mathrm{SM}}(\mu)\right).
\tag{5}
$$

In this setting $c^{\mathrm{vir}}(M)=c(T_M^{\mathrm{vir}})\cap[M]^{\mathrm{vir}}$ is the Fulton–Johnson class, $i:S\hookrightarrow M$, and $L|_S$ is the obstruction line. The formula uses the full Milnor function and CSM class, so it does not sum virtual Euler numbers of individual strata.

The intrinsic formula for the present moduli space is

$$
\boxed{
c(T_M^{\mathrm{vir}})\cap[M]^{\mathrm{vir}}-c_{\mathrm{SM}}(M)
=(-1)^d i_*\left(c(\mathcal L)^{-1}\cap c_{\mathrm{SM}}(\mu)\right).
}
\tag{6}
$$

The [corank-one note](corank-one-virtual-euler.md) proves (6) globally using Schürmann's localized Verdier–Riemann–Roch identity on the normal bundle of a global regular embedding. In the local presentation $(u_1,\ldots,u_{c-1},\kappa)$, its generalized vanishing function is zero on the rank-$(c-1)$ kernel of the normal-bundle map to $\mathcal L$, and equals $\chi(\operatorname{MF}_\kappa)-1$ off that kernel. Smooth Verdier–Riemann–Roch and the zero-section pullback then give precisely $c(\mathcal L)^{-1}c_{\mathrm{SM}}(\chi(\operatorname{MF}_\kappa)-1)$. The identity is obtained in the homology of $M$, not only after pushforward into an ambient variety. The excess case is treated separately below.

## Excess component

The case $\kappa\equiv0$ is compatible with the same formula. On such a chart, $M=U$ is smooth of dimension $d+1$, with obstruction line $L$, and

$$
[M]^{\mathrm{vir}}=c_1(L)\cap[M],
\qquad T_M^{\mathrm{vir}}=T_M-L.
$$

Therefore

$$
c(T_M^{\mathrm{vir}})\cap[M]^{\mathrm{vir}}-c_{\mathrm{SM}}(M)
=-c(L)^{-1}\cap c_{\mathrm{SM}}(M).
\tag{7}
$$

The nearby fiber of the zero function is empty, giving $\mu=(-1)^{d+1}$, so (7) is exactly (6). Equivalently the local Higgs cone is smooth of dimension $d+2$ and (4) has the same value.

Moreover, when the obstruction dimension is everywhere at most one, an actual-dimension-$d+1$ point has $\kappa\equiv0$ in its minimal chart, hence a smooth neighborhood of that dimension. The excess locus is consequently open as well as closed. Its components do not attach to the pure expected-dimension locally complete intersection part through another rank-one chart. This reduces the globalization issue to the pure locally-hypersurface part and separate smooth excess components.

In fact those smooth excess components already have zero virtual Euler number. Let $X_0$ be their union and write $l=c_1(\mathcal L)$. The connected Picard action preserves each connected component. The normalized determinant-fiber construction below, with the constant function rather than a Milnor weight, gives $\delta_*\mathbf1_{X_0}=0$. MacPherson naturality and (2) therefore imply

$$
\begin{aligned}
e^{\mathrm{vir}}(X_0)
&=\int_{X_0}\frac{l}{1+l}\cap c_{\mathrm{SM}}(X_0)\\
&=\int_{\mathbb P^3}\frac{h/3}{1+h/3}
\cap c_{\mathrm{SM}}(\delta_*\mathbf1_{X_0})=0.
\end{aligned}
$$

This is an actual virtual calculation on an open-and-closed component. It uses neither a conjectural derived quotient nor additivity of virtual Euler characteristic over arbitrary strata. Only the pure expected-dimension locally complete intersection part needs the remaining Milnor-class argument.

## Cancellation of the entire correction

Formula (6) is supplied by the corank-one note. The following section proves that the function $\mu$ is constant along the Picard orbits in each marked canonical spectral fiber. Consequently

$$
\delta_*\mu=0.
\tag{8}
$$

To verify (8), cover the determinant target by finitely many disjoint coordinate charts. On a fixed determinant fiber, normalize one nonzero coordinate of $q_3$ to one. This is a finite étale $\mu_3$-torsor of spectral markings. Map the marked fiber to the actual remaining coefficients $(q_2,q_3)$. Each such coefficient fiber has the $\operatorname{Pic}^0(C)$ action constructed in the endomorphism-cover proof. Here $C$ is smooth elliptic, and the stabilizer is trivial by the rank-one-module and lifted-section argument. Every orbit has Euler characteristic zero. Constancy of $\mu$ along these orbits gives zero weighted Euler characteristic; the finite étale marking torsor descends it, and integration over the remaining coefficients proves (8).

Now proper functoriality of CSM classes, the projection formula, and (2) give

$$
\begin{aligned}
\int_S c(\mathcal L)^{-1}\cap c_{\mathrm{SM}}(\mu)
&=\int_{\mathbb P^3}(1+h/3)^{-1}
\cap c_{\mathrm{SM}}(\delta_*\mu)\\
&=0.
\end{aligned}
\tag{9}
$$

Taking degrees in (6) proves

$$
e^{\mathrm{vir}}(M)=e(M)=0.
\tag{10}
$$

The determinant-line identity is what makes cancellation of a constructible function sufficient even in the presence of the Chern factor $c(\mathcal L)^{-1}$.

## Formal Picard invariance

The Picard invariance used in (8) can be proved pointwise on formal deformation functors. Let $C$ be a smooth canonical spectral cubic and $A\in\operatorname{Pic}^0(C)$. Regard $C$ as a Cartier divisor in the ruled spectral surface $\operatorname{Tot}(\mathcal O_{\mathbb P^1}(1))$. For its successive infinitesimal thickenings, the obstruction to extending an invertible sheaf lies in

$$
H^2(C,I_C^j/I_C^{j+1})=0.
$$

Thus $A$ extends, successively and compatibly, to an invertible sheaf $\widehat A$ on the formal completion along $C$. Pull it back to the formal completion along $Y=X\times_{\mathbb P^1}C$ in $\operatorname{Tot}(K_X)$.

Every Artin deformation $\mathcal F_R$ of the Higgs spectral sheaf $\mathcal F$ is supported on such a formal neighborhood. Indeed, $I_Y\mathcal F_R\subset\mathfrak m_R\mathcal F_R$, so $I_Y^N\mathcal F_R=0$ once $\mathfrak m_R^N=0$. Tensoring with $\widehat A$, and inversely with $\widehat A^{-1}$, therefore gives inverse equivalences of the full Artin deformation functors of $\mathcal F$ and $\mathcal F\otimes g^*A$. These functors allow the support to move infinitesimally; they are not restricted to sheaves remaining on the fixed spectral surface.

The equivalences preserve the trace-free and fixed-determinant conditions. For the first assertion, around any base point choose an affine neighborhood $U\subset\mathbb P^1$ such that $A$ is trivial on its finite preimage $C_U$. Such neighborhoods exist by choosing a rational trivialization of $A$ with divisor avoiding the finite fiber. The higher formal extensions are also trivial on $C_U$, because $H^1$ of a coherent sheaf on this affine curve vanishes. Thus the underlying Higgs deformation is locally unchanged over $X_U$, and its characteristic polynomial, including the trace, is unchanged. Determinants agree on the original sheaves because the twist is algebraically trivial; they have no nontrivial infinitesimal variation since $H^1(X,\mathcal O_X)=0$.

After scalar rigidification, the two completed local rings of the actual trace-free Higgs moduli are therefore isomorphic. [The Stacks Project, Lemma 37.39.2](https://stacks.math.columbia.edu/tag/0CAT), gives common étale neighborhoods for finite-type complex schemes with isomorphic completed local rings. [Behrend, Proposition 1.5(i)](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p06-p.pdf), then gives equal Behrend-function values. By (4), the function $\mu$ is constant along the Picard orbit.

This proves the needed weighted orbit invariance. No globally coherent choice of formal extensions for every element of the Picard group is required: each individual element supplies a formal equivalence, which suffices to compare the intrinsic constructible-function values.

## Scope and completed bridge

The proof now controls both open-and-closed pieces of the moduli space: smooth excess components vanish by (7) and the determinant pushforward; the pure expected-dimension locally complete intersection part vanishes by the intrinsic identity (6), formal Picard transport, and (9). This completes (10).

An ambient-pushforward Cayley comparison would not by itself suffice: its pushforward can have a kernel, and passing to an affine Jouanolou space can lose the zero-cycle information. The localized regular-embedding argument avoids this problem. The discarded ambient-only route is recorded here to prevent it from being substituted for the intrinsic proof.

The conclusion is a rank-three theorem for genuinely twisted zero-fiber sectors on the specified very general $E(3)$. The ordinary generalized fiber-line horizontal invariants and the higher-prime canonical spectral covers remain separate problems. No conclusion about every surface and every prime rank is inferred from this special-case virtual vanishing.
