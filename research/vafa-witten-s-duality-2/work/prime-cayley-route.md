# A projective obstruction-cone route at every prime

Date: 2026-11-15. Status: a conditional extension of the completed rank-three proof, awaiting independent review. The geometric cancellation below is established; the general intrinsic characteristic-class identity (4) is not asserted proved. This note does not replace the completed corank-one argument.

## Geometric input

Let $M$ be a fixed-determinant moduli space of rank-$r$ sheaves for a nonzero Brauer class of prime period $r$ on a very general nodal $E(n)$, $n\ge3$, with geometric fiber degree divisible by $r$. Put $s=n-2$ and $d=\operatorname{vd}(M)$. The [higher-prime cover proof](higher-prime-cover.md) gives

$$
e(M)=0,
\qquad \operatorname{End}(E_\eta)=L_E,
\qquad [L_E:\mathbb C(t)]=r,
\qquad g(C_E^\nu)\ge1.
$$

Let $N$ be the trace-free Higgs obstruction cone, with zero section $M$, and let

$$
P=\mathbb P(\operatorname{Ob}_M)=(N\setminus M)/\mathbb C^*.
$$

The projectivization convention parametrizes lines of Higgs fields, so $\mathcal O_P(-1)$ is the universal Higgs line. The morphism $\pi:P\to M$ is proper even when obstruction dimensions jump.

Every nonzero trace-free canonical Higgs field $\phi$ is a nonscalar element of the prime-degree field $L_E$, so it generates that field. Its characteristic polynomial is irreducible. The associated canonical spectral curve in $\operatorname{Tot}(\mathcal O_{\mathbb P^1}(s))$ is integral and has normalization of positive genus. The curve need not be smooth when $r$ or $n$ is larger than in the completed cubic case.

## Determinant and Behrend transport

The field norm of a nonzero element is nonzero. Consequently $\det\phi$ never vanishes identically as a section of $\mathcal O(rs)$. Its homogeneous degree $r$ gives a morphism

$$
\delta:P\longrightarrow\mathbb P H^0(\mathbb P^1,\mathcal O(rs))
$$

and the tautological identity

$$
\boxed{\mathcal O_P(r)=\delta^*\mathcal O(1).}
\tag{1}
$$

The intrinsic Behrend function $\nu_N$ is constant along scalar orbits, so it defines a constructible function on $P$. Set

$$
\rho=-\nu_N|_{N\setminus M}/\mathbb C^*.
$$

The formal Picard argument of [the cubic Milnor note](cubic-milnor.md) applies also to an integral singular spectral curve $C$. Indeed, the obstruction to extending a line bundle through any Cartier thickening lies in $H^2(C,\mathcal F)$ for a coherent sheaf $\mathcal F$, which is zero for a projective curve. Every Artin deformation of the corresponding Higgs sheaf is supported in the formal neighborhood of its original spectral surface. Tensoring by a formal extension gives an equivalence of those full deformation functors. On affine curve neighborhoods it is formally trivial, so trace and characteristic polynomial are preserved. The fixed determinant cannot vary infinitesimally because $H^1(X,\mathcal O_X)=0$.

Isomorphic completed local rings yield common étale neighborhoods by [Stacks, Lemma 37.39.2](https://stacks.math.columbia.edu/tag/0CAT), hence the same Behrend-function value. Therefore $\rho$ is invariant under the generalized Picard action in each marked spectral fiber, including singular spectral curves and non-locally-free Higgs sheaves.

The stabilizer remains contained in the affine kernel of $\operatorname{Pic}^0(C)\to\operatorname{Jac}(C^\nu)$, by the rank-one reflexive hull on a resolved surface base change and the lifted section. The surviving positive-dimensional Jacobian makes every orbit have Euler characteristic zero.

Normalize one nonzero determinant coordinate to one. This is a finite étale $\mu_r$-torsor of actual Higgs generators over the corresponding projective chart. Fiber further over the full characteristic-polynomial coefficients. Weighted Euler integration on the Picard orbits and descent through this finite étale torsor give

$$
\boxed{\delta_*\rho=0.}
\tag{2}
$$

It follows from proper CSM functoriality and (1) that

$$
\boxed{
\int_P c(\mathcal O_P(1))^{-1}\cap c_{\mathrm{SM}}(\rho)=0.
}
\tag{3}
$$

This is an unconditional cancellation of the indicated projective obstruction-cone characteristic number. It is not yet an identification with the surface virtual Euler correction.

## Precise missing identity

The identity that would finish the all-prime twisted zero-fiber problem is

$$
\boxed{
c(T_M^{\mathrm{vir}})\cap[M]^{\mathrm{vir}}-c_{\mathrm{SM}}(M)
=(-1)^d\pi_*
\left(c(\mathcal O_P(1))^{-1}\cap c_{\mathrm{SM}}(\rho)\right).
}
\tag{4}
$$

If (4) holds intrinsically for the actual derived surface-sheaf moduli, then (3) and $e(M)=0$ immediately give $e^{\mathrm{vir}}(M)=0$ in every prime rank under the stated elliptic hypotheses.

For a global zero scheme of a section of a vector bundle, Cayley hypersurface formulas produce an expression of this form after pushforward to the smooth ambient space. Relevant primary sources are [Aluffi, *The Chern–Schwartz–MacPherson class of an embeddable scheme*, Theorem 2.5 and Corollary 3.6](https://arxiv.org/pdf/1805.11116), and [Callejas-Bedregal–Caraballo–Morgado–Seade, *The Cayley–Bedregal reduction for Milnor and Hirzebruch–Milnor classes*, Theorems 2.2–2.3](https://arxiv.org/pdf/2611.13267). The latter includes nonregular global zero schemes. These statements do not by themselves supply (4) on an arbitrary derived moduli space: the ambient pushforward may have a kernel, and a globally compatible zero-section presentation has not been provided.

The completed [corank-one identity](corank-one-virtual-euler.md) is an intrinsic special case. Its proof uses the global normal bundle and a localized regular-embedding Verdier–Riemann–Roch formula; the normal-direction vanishing function has only the zero/nonzero distinction in one quotient line. When the obstruction rank is larger or jumps, that normal-direction function has additional directional information. A global projective Radon/Cayley transform relating it to $\rho$ would be a concrete route to (4).

## Consistency calculation

For a smooth scheme $M$ with an excess obstruction bundle $F$ of arbitrary rank $b$, the left side of (4) is

$$
c(TM)\left(\frac{c_b(F)}{c(F)}-1\right)\cap[M].
$$

Here $N=\operatorname{Tot}(F^\vee)$, $P=\mathbb P(F)$, and $\rho=(-1)^{\dim M+b+1}$ is constant. The projective-bundle identity

$$
\pi_*\left(
\frac{c(T_P)}{c(\mathcal O_P(1))}\cap[P]
\right)
=c(TM)\left(1-\frac{c_b(F)}{c(F)}\right)\cap[M]
$$

then verifies (4) in this model, including its sign. Together with the proved corank-one result and the global-zero-scheme Cayley formula, this is evidence for the proposed intrinsic identity. It is not a proof in the remaining derived setting.

The continuation target is exactly (4). Repeating the already established field, genus, Picard-stabilizer or ordinary Euler arguments is unnecessary.
