# Virtual Euler correction with at most one obstruction

Date: 2026-11-15. Status: new intrinsic correction formula and its rank-three spectral application, awaiting independent review. The proof uses the whole virtual class and does not use additivity of virtual Euler numbers over arbitrary strata.

## Result

Let $M$ be a proper moduli space with its quasi-smooth deformation theory, of virtual dimension $d$, and suppose

$$
\dim\operatorname{Ob}_{M,x}\le1
\quad\text{for every closed point }x.
\tag{1}
$$

Its excess-dimensional part is a smooth open-and-closed union. Its complement is a pure $d$-dimensional local complete intersection, and its prescribed obstruction theory is the intrinsic cotangent theory.

On the local-complete-intersection part, write $D$ for the reduced obstruction locus and $L=\operatorname{Ob}_M|_D$, a line bundle. Let $\lambda(x)=\chi(F_{\kappa,x})-1$ be the local Milnor-fiber function for a minimal hypersurface equation. Then the intrinsic identity in the Chow group of $M$ is

$$
\boxed{
c(T_M^{\mathrm{vir}})\cap[M]^{\mathrm{vir}}
-c_{\mathrm{SM}}(1_M)
=i_{D*}\left(c(L)^{-1}\cap c_{\mathrm{SM}}(\lambda)\right).
}
\tag{2}
$$

The essential point is that (2) is intrinsic in $A_*(M)$, rather than an equality only after pushforward to a smooth ambient space. It follows below from Schürmann's specialization formula on the normal bundle.

For the nontrivial order-three Brauer sectors of fiber degree zero modulo three on a very general $E(3)$, the [cubic spectral construction](higher-prime-cover.md) supplies (1), the obstruction line, and a determinant morphism $h:D\to\mathbb P^3$ with $L^3=h^*\mathcal O(1)$. Formal spectral tensoring makes $\lambda$ invariant on elliptic Picard orbits. This gives $h_*\lambda=0$, so (2) kills the virtual correction. The excess part vanishes separately by the same determinant map and ordinary CSM functoriality. Together with the proved ordinary Euler vanishing, this yields

$$
\boxed{e^{\mathrm{vir}}(M)=0.}
\tag{3}
$$

All torsion-free boundary points are included. The complete marking and formal tensor construction are also recorded in [the cubic Milnor note](cubic-milnor.md).

## Separation of the excess component

At a point of a quasi-smooth moduli space, cancel regular directions in a local deformation presentation. Condition (1) leaves either a smooth chart of dimension $d$, or one Kuranishi equation $\kappa$ in a smooth chart of dimension $d+1$.

If a $(d+1)$-dimensional component passes through that point, $\kappa$ vanishes identically in the regular local ambient ring. The whole neighborhood is then smooth of dimension $d+1$. The same holds at every point in the closure of such a component. Consequently the excess union $M_{\mathrm{ex}}$ is smooth and both open and closed. Its complement $M_{\mathrm{lci}}$ is pure of dimension $d$.

On $M_{\mathrm{lci}}$, a nonzero minimal equation in a regular local ring is a nonzerodivisor. Its derived zero locus is the classical hypersurface with its intrinsic cotangent complex. The same is true on unobstructed smooth charts. Thus the given obstruction morphism is an isomorphism with $\mathbb L_{M_{\mathrm{lci}}}$ étale locally and globally. In particular,

$$
[M_{\mathrm{lci}}]^{\mathrm{vir}}=[M_{\mathrm{lci}}],
$$

including scheme-theoretic multiplicities. This identifies the actual obstruction theory needed for the intrinsic Milnor formula. Decomposition into these open-and-closed pieces is legitimate for virtual integration.

## Intrinsic specialization formula

Embed the pure local complete intersection $M$ into a smooth projective variety $V$. Its embedding is regular, with normal bundle $N=N_{M/V}$ of rank $c$. Let $0_N:M\to N$ be the zero section, and let $\Phi_i(1_V)$ be the generalized vanishing-cycle function for deformation to the normal cone.

[Schürmann, Theorem 0.1, equation (15), and localized equations (28)–(29)](https://arxiv.org/abs/math/0202175v1) give

$$
c(T_M^{\mathrm{vir}})\cap[M]-c_{\mathrm{SM}}(1_M)
=c(N)^{-1}\cap0_N^!c_{\mathrm{SM}}\bigl(\Phi_i(1_V)\bigr)
\quad\text{in }A_*(M).
\tag{4}
$$

The result also holds in Borel–Moore homology. It uses the global normal bundle, so a global equation cutting out $M$ is unnecessary. The fixed primary version is retained as [the source PDF](source/schurmann-math-0202175v1.pdf).

The following is the corank-one reduction of (4). The cotangent sequence gives a surjection

$$
N|_D\twoheadrightarrow L,\qquad K=\ker(N|_D\to L).
\tag{5}
$$

Here $K$ is locally free of rank $c-1$. On the reduced obstruction support, a coherent sheaf with one-dimensional fibers everywhere is a line bundle: a local generator has a kernel ideal with full vanishing set, hence zero on the reduced base. Thus (5) is a surjection of vector bundles even if $D$ is singular.

Near a singular point, regular coordinates put the embedding in the form

$$
(u_1,\ldots,u_{c-1},\kappa(z))=0.
$$

Deformation to the normal cone then has equations

$$
u_j=t v_j,\qquad \kappa(z)=t w.
\tag{6}
$$

The regular coordinates contribute affine normal directions. Specialization is the hypersurface specialization in the remaining normal coordinate $w$: its vanishing-cycle function is zero when $w=0$ and equals $\chi(F_\kappa)-1$ when $w\ne0$. These are the source's vertex and hypersurface-normalization properties. In particular, it vanishes on the entire kernel $K$, including its nonzero vectors.

Consequently $\Phi_i(1_V)$ is globally the pullback of $\lambda$ to $N|_D\setminus K$, extended by zero elsewhere in $N$. The quotient line (5) makes this description coordinate-independent.

## Cancellation of the normal directions

Let $\pi_L:L\to D$ and $z_L:D\to L$ be projection and zero section. Smooth Verdier–Riemann–Roch and constructible-function additivity give

$$
c_{\mathrm{SM}}\bigl(\pi_L^*\lambda\,1_{L\setminus D}\bigr)
=c(\pi_L^*L)\cap\pi_L^*c_{\mathrm{SM}}(\lambda)
-z_{L*}c_{\mathrm{SM}}(\lambda).
$$

Applying $z_L^!$ gives $c(L)c_{\mathrm{SM}}(\lambda)$ from the first term and $c_1(L)c_{\mathrm{SM}}(\lambda)$ from the second. Since $c(L)=1+c_1(L)$,

$$
z_L^!c_{\mathrm{SM}}\bigl(\pi_L^*\lambda\,1_{L\setminus D}\bigr)
=c_{\mathrm{SM}}(\lambda).
\tag{7}
$$

The smooth vector-bundle map $N|_D\to L$, of relative bundle $K$, contributes $c(K)$. Refined base change for zero sections therefore gives

$$
0_N^!c_{\mathrm{SM}}\bigl(\Phi_i(1_V)\bigr)
=i_{D*}\bigl(c(K)\cap c_{\mathrm{SM}}(\lambda)\bigr).
$$

Now $c(N|_D)=c(K)c(L)$. Substitution into (4) proves (2). No injectivity of ambient Chow pushforward is assumed.

## Smooth excess formula

On a smooth excess component $Z$, put $n=\dim Z=d+1$ and $L=\operatorname{Ob}_Z$. The actual obstruction theory has

$$
T_Z^{\mathrm{vir}}=T_Z-L,\qquad
[Z]^{\mathrm{vir}}=c_1(L)\cap[Z].
$$

Writing $\ell=c_1(L)$ gives

$$
c(T_Z^{\mathrm{vir}})\cap[Z]^{\mathrm{vir}}
=\frac{\ell}{1+\ell}\cap c_{\mathrm{SM}}(1_Z).
\tag{8}
$$

The obstruction line is essential. An elliptic curve with an artificial zero-differential obstruction line of positive degree has nonzero virtual degree despite its free translation action. The spectral determinant relation below supplies the line information missing from that example.

## Spectral determinant and formal Picard transport

For the rank-three moduli in (3), let

$$
\mathcal H|_E=\operatorname{Hom}_X(E,EK_X)_0,\qquad
L=\mathcal H^\vee
$$

on the reduced obstruction locus. The [higher-prime cover theorem](higher-prime-cover.md) proves that $\mathcal H$ is a line and every nonzero element has irreducible polynomial

$$
z^3+q_2z+q_3,\qquad
q_i\in H^0(\mathbb P^1,\mathcal O(i)),
$$

with smooth elliptic spectral curve. Therefore $q_3$ is not identically zero. Its cubic dependence on the generator gives

$$
h:D\to\mathbb P H^0(\mathcal O(3))=\mathbb P^3,\qquad
\mathcal H^3=h^*\mathcal O(-1),\qquad L^3=h^*\mathcal O(1).
\tag{9}
$$

This also holds on every excess component.

The Milnor function in (2) is invariant under spectral Picard tensoring. Near an obstructed point the nonzero dual-obstruction cone is locally the critical scheme of $t\kappa$, with $t\ne0$. Its intrinsic Behrend function satisfies

$$
\lambda=(-1)^{d+1}\nu_{\operatorname{Crit}(t\kappa)}.
\tag{10}
$$

A degree-zero line bundle on the smooth spectral curve extends successively to its formal neighborhood in $\operatorname{Tot}\mathcal O(1)$: the obstruction lies in degree-two coherent cohomology of the curve, which vanishes. Pulling that formal line to the spectral surface and tensoring identifies the formal deformation functors of the two marked Higgs sheaves. Every Artin deformation is supported in a finite thickening of that surface, so this applies to all deformations, including point and vertical defects.

Locally over the base the formal line is trivial, so the characteristic polynomial is preserved. The fixed determinant remains fixed since $H^1(\mathcal O_X)=0$. Thus the completed local rings of the marked trace-free Higgs spaces are isomorphic. [Stacks Project, Lemma 37.39.2](https://stacks.math.columbia.edu/tag/0CAT) gives common étale neighborhoods, and Behrend's étale invariance identifies the Behrend functions. Equation (10) proves invariance of $\lambda$. Individual formal tensor equivalences suffice; no coherent Picard action on the entire unmarked derived sheaf moduli space is asserted.

## Proper pushforward kills the correction

Fix a fiber of $h$. Choose an actual cubic coefficient representing its projective point. Normalizing that coefficient gives a finite étale $\mu_3$-torsor of canonical generators. Map it to the remaining actual coefficient $q_2$. Each fixed pair $(q_2,q_3)$ has a smooth elliptic spectral curve, whose $\operatorname{Pic}^0$ acts on the complete marked fiber by tensoring its rank-one spectral modules.

Pulling to the normalized spectral surface and using its section makes the stabilizers trivial. Thus all orbits have Euler characteristic zero. The function $\lambda$ is constant on these orbits by (10). Weighted constructible Euler integration, followed by finite étale descent, gives

$$
h_*\lambda=0.
\tag{11}
$$

On an excess component $Z$, the same argument with the constant function gives $h_*1_Z=0$. The connected Picard group preserves each open-and-closed component, so this assertion holds for $Z$ separately.

MacPherson naturality and (9) now give, in rational Chow groups,

$$
h_*\left(c(L)^{-1}\cap c_{\mathrm{SM}}(\lambda)\right)
=\left(1+\frac{H_{\mathbb P^3}}3\right)^{-1}
\cap c_{\mathrm{SM}}(h_*\lambda)=0.
\tag{12}
$$

Thus the degree-zero correction in (2) vanishes. Formula (8) also pushes to zero on an excess component, using $\ell=h^*H_{\mathbb P^3}/3$ and $h_*1_Z=0$. Hence $e^{\mathrm{vir}}(Z)=0$.

Ordinary Euler vanishing on the complete moduli space is proved in [the higher-prime cover note](higher-prime-cover.md). The same orbit argument gives $e(Z)=0$ on each excess component. Therefore $e(M_{\mathrm{lci}})=0$, and (2), (8) and (12) prove (3). Virtual integration is decomposed only along open-and-closed components. Constructible stratification is used solely for ordinary weighted Euler pushforward.

## Scope and source pin

The conclusion holds at every fixed charge of rank-three twisted torsion-free sheaves on a very general sectioned nodal $E(3)$, with nonzero order-three Brauer class and geometric fiber degree divisible by three. Minimal Brauer rank supplies automatic stability and a proper stable moduli space. All torsion-free boundary points are included. Rank-three ordinary divisible sheaf moduli and higher-prime obstruction loci of rank greater than one are outside this conclusion.

The intrinsic normal-bundle input is Jörg Schürmann, *A generalized Verdier-type Riemann–Roch theorem for Chern–Schwartz–MacPherson classes*, arXiv:math/0202175v1, Theorem 0.1 and equations (15), (28)–(29). Its vertex and hypersurface properties supply the specialization values in (6). The source PDF was downloaded unchanged from [the versioned arXiv PDF](https://arxiv.org/pdf/math/0202175v1) on 2026-11-15. The normal-bundle cancellation (5)–(7) is the present derivation and avoids the ambient-only Cayley formula.


The [retained PDF](source/schurmann-math-0202175v1.pdf) has SHA-256 `6271e50e70b0071f88027443246f1f86cd2e776f0e4b9e68715e16ae8bce1a84`.
