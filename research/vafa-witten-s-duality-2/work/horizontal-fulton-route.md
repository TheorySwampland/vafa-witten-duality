# Minimal-charge family and Fulton route

Date: 2026-11-15. Status: functorial family identification and a general virtual-cycle reduction; awaiting independent review. This develops the [minimal-charge classification](minimal-charge.md) rather than repeating its pointwise proof. It supplies a new finite intersection problem at rank three and a uniform restriction on the missing Fulton components. No all-coefficient horizontal vanishing theorem is claimed.

Continuation: [the refined framing theorem](framing-genus.md) now evaluates the total minimal-charge horizontal invariant as zero at every prime rank for $n\ge3$, including rank three on $E(3)$. Thus the residual integral below has known zero total value in those cases. The separate upper Fulton cycles are not identified with zero, and their geometric formulas remain useful for higher-charge work.

## Relative family

Let $X=E(n)$, $n\ge2$, have a section, irreducible fibers and no multiple fibers. Write $F$ for its fiber and $K_X=(n-2)F$. Fix a rank $r$ and a fiber-suitable polarization as in the minimal-charge note. That note identifies every semistable sheaf of charge $(r,0,r)$ as

$$
E_Q=\ker\bigl(H^0(Q)\otimes\mathcal O_X\longrightarrow Q\bigr),
\qquad \ell(Q)=r.
\tag{1}
$$

The following argument upgrades that description to flat families, including families over nonreduced bases. It avoids assuming that taking the ordinary double dual commutes with base change.

Put $s=n-2$. The evaluation sequence on $\mathbb P^1$, pulled back to $X$, has the form

$$
0\longrightarrow\mathcal O_X(-F)^{\oplus s}
\longrightarrow H^0(K_X)\otimes\mathcal O_X
\longrightarrow K_X\longrightarrow0.
\tag{2}
$$

For $s=0$ the last map is an isomorphism. Tensoring with any zero-dimensional $Q$ remains exact, because (2) is a sequence of vector bundles. Hence, with $V_D=H^0(QD)$,

$$
0\longrightarrow V_{-F}^{\oplus s}
\longrightarrow H^0(K_X)\otimes V
\longrightarrow V_K\longrightarrow0.
$$

Apply $\operatorname{RHom}(-,\mathcal O_X)$ to (1). Serre duality, $H^1(\mathcal O_X)=0$, and the preceding surjection give

$$
\operatorname{Hom}(E_Q,\mathcal O_X)=V^\vee,\qquad
\operatorname{Ext}^1(E_Q,\mathcal O_X)=0,\qquad
\operatorname{Ext}^2(E_Q,\mathcal O_X)
=(V_{-F}^\vee)^{\oplus s}.
\tag{3}
$$

In particular their dimensions are constant, $r,0,sr$.

Now let $\mathcal E$ be a flat family over a locally noetherian base $T$, with every geometric fiber in this semistable charge. Proper derived cohomology and base change applied to the relative perfect complex $\operatorname{RHom}(\mathcal E,\mathcal O_{X\times T})$ show that

$$
\mathcal U=\mathcal H^0\!\left(
R\pi_*\operatorname{RHom}(\mathcal E,\mathcal O_{X\times T})
\right)
$$

is locally free of rank $r$ and commutes with base change. Its evaluation gives a canonical map

$$
\mathcal E\longrightarrow\pi^*\mathcal U^\vee.
\tag{4}
$$

On each geometric fiber this is the inclusion into the trivial double dual. The fiberwise injectivity criterion for flat families shows that (4) is injective and has a $T$-flat cokernel $\mathcal Q$, of relative length $r$.

The fibers of (1) have $H^0(E_Q)=H^1(E_Q)=0$. Base change and the pushforward of (4) therefore identify $\pi_*\mathcal Q$ canonically with $\mathcal U^\vee$. Consequently (4) recovers (1) over the whole base. Conversely, a finite-flat family $\mathcal Q$ gives a locally free $\pi_*\mathcal Q$; its evaluation is surjective, and its kernel is flat. These constructions are inverse and respect isomorphisms. Thus (1) is an equivalence of moduli functors, not just a classification of closed points.

## Pair stability in families

Let $L$ be sufficiently positive and define

$$
0\longrightarrow M_L\longrightarrow H^0(L)\otimes\mathcal O_X
\longrightarrow L\longrightarrow0,\qquad
G=M_L^\vee,\qquad m=\operatorname{rk}G=h^0(L)-1.
$$

A section of $E_Q\otimes L$ corresponds to a map $G\to Q$. The Joyce–Song condition is exactly that this map be surjective.

To justify the stability equivalence in arbitrary rank, an equal-reduced-polynomial saturated subsheaf $E'\subset E_Q$ is semistable of some charge $(k,0,k)$. By the minimal-charge classification it has the form $E_{Q'}$. The injection extends to a constant injection of trivial double duals. The resulting map $Q'\to Q$ is injective: its kernel would embed into the torsion-free quotient $E_Q/E'$. Thus equal-polynomial subobjects correspond to length-$k$ subsheaves $Q'\subset Q$. Conversely every proper nonzero such subsheaf gives an equal-polynomial kernel. The section factors through this kernel exactly when the induced map $G\to Q$ factors through $Q'$.

Together with the relative-family argument, this gives an isomorphism of schemes and universal data

$$
\boxed{P_{\nu,\mathrm{hor}}\cong\operatorname{Quot}_X^r(G).}
\tag{5}
$$

The determinant is canonically trivial in this presentation, since the quotient is zero-dimensional. The universal scalar conventions agree after the usual pair rigidification.

## General obstruction correction

Write $V=\pi_*Q$, $V_{-F}=\pi_*(Q(-F))$, and

$$
\mathcal A=V\otimes V_{-F}^{\vee},\qquad
\operatorname{rk}\mathcal A=r^2.
$$

The evaluation expansion and (2) give the K-theory identity

$$
[R\operatorname{Hom}(E_Q,E_Q)]
=[R\operatorname{Hom}(Q,Q)]+s[\mathcal A].
$$

Consequently the horizontal and standard point-Quot virtual tangent classes satisfy

$$
\boxed{
T_h=T_{\mathrm{std}}-s\mathcal A+(s+1)\mathcal O.
}
\tag{6}
$$

The standard virtual dimension is $v=rm$, the actual dimension is $v+r$, and

$$
v_h=v-sr^2+s+1.
$$

The sheaf virtual dimension is $d=n-(n-2)r^2$, and $\chi(E_QL)=rm$, so $d+\chi(E_QL)-1=v_h$, as required. The normalized horizontal coefficient at this charge is

$$
h_{r,0,r}
=\frac1{rm}\int_{[P]^{\mathrm{vir}}_h}c_{v_h}(T_h).
\tag{7}
$$

Formula (6) compares K-classes. A numerical virtual-cycle comparison follows from the full Fulton class, as in the completed charge-two proof; no splitting of obstruction theories is assumed.

## Uniform Fulton formula

Set

$$
\Gamma=c(T_{\mathrm{std}})^{-1}\cap c_F(P),\qquad
\mathcal B=\mathcal A^{\oplus s}.
$$

The existence of the standard perfect obstruction theory implies $\Gamma_j=0$ for $j<v$, by the trivial-obstruction argument recorded in [the charge-two calculation](horizontal-collision.md). Also $\Gamma_j=0$ for $j>v+r$ by dimension. Siebert's formula and (6) give

$$
\boxed{
[P]^{\mathrm{vir}}_h
=\sum_{j=0}^{\min(r,s+1)}
c_{sr^2-s-1+j}(\mathcal B)\cap\Gamma_{v+j}.
}
\tag{8}
$$

Chern classes with negative index are interpreted as zero. The upper bound $j\le s+1$ comes from the actual rank $sr^2$ of $\mathcal B$, independently of the length of the quotient.

For $E(3)$, $s=1$, so only three terms occur at every rank:

$$
\boxed{
[P]^{\mathrm{vir}}_h
=c_{r^2-2}(\mathcal A)\Gamma_v
+c_{r^2-1}(\mathcal A)\Gamma_{v+1}
+c_{r^2}(\mathcal A)\Gamma_{v+2}.
}
\tag{9}
$$

For K3, $s=0$, formula (8) instead reduces to $[P]^{\mathrm{vir}}_h=\Gamma_{v+1}$. This is consistent with its different reduced obstruction theory and warns against extrapolating the $E(3)$ vanishing argument to K3.

## The standard term vanishes in higher rank

Choose a smooth canonical divisor, which here is a disjoint union of $s$ smooth elliptic fibers when $s>0$. Stark's canonical-divisor localization identifies $\Gamma_v=[P]_{\mathrm{std}}^{\mathrm{vir}}$ with the corresponding signed curve-Quot class. On this support, $\mathcal O(F)$ is trivial, hence

$$
\mathcal A=\operatorname{End}(V),\qquad
\mathcal B=\operatorname{End}(V)^{\oplus s}.
$$

The splitting principle gives $sr$ zero Chern roots for $\mathcal B$, so

$$
c_k(\mathcal B)=0\qquad(k>sr^2-sr).
$$

The first term of (8) therefore vanishes whenever

$$
s(r-1)>1.
\tag{10}
$$

This includes every $r\ge3$ on $E(3)$ and every $r\ge2$ on $E(n)$ for $n\ge4$. Thus the higher-prime minimal-charge problem on $E(3)$ requires only the two upper terms in (9).

This does not localize those upper terms to the canonical curve. The full Fulton class cannot have such a support statement: already at quotient length one its top component is the fundamental cycle of a projective bundle over $X$, of dimension one above the canonical-curve Quot scheme.

## Controlled upper component

The commuting-matrix description of point-Quot schemes gives a useful uniform cutoff. Outside the locus where the joint centralizer of the two local multiplication matrices has dimension greater than $r$, the scheme is smooth and the standard obstruction bundle is

$$
\mathcal O b_{\mathrm{std}}
=\mathcal Ext^2_\pi(Q,Q),
\qquad \operatorname{rk}\mathcal O b_{\mathrm{std}}=r.
$$

The irregular commuting locus has codimension four: see [Popov, *Irregular and singular loci of commuting varieties*, Theorem 1.6 and Corollary 1.9](https://arxiv.org/abs/0801.3074v2), and the [Quot/commuting-matrix presentation of Jelisiejew–Šivic](https://arxiv.org/abs/2106.13137). Hence the top four dimensional components of $\Gamma$ are determined uniquely by their restrictions to this smooth regular locus:

$$
\Gamma_{v+r-k}
=\overline{c_k(\mathcal O b_{\mathrm{std}})\cap[P_{\mathrm{reg}}]},
\qquad 0\le k\le3.
\tag{11}
$$

The bar denotes the unique Chow extension, justified by the localization sequence and the codimension-four complement. It is not a choice of compactification or a deletion of singular contributions in lower dimensions.

At rank three on $E(3)$, both upper components in (9) fall in this determined range. Thus the exact remaining virtual cycle is

$$
\boxed{
[P]^{\mathrm{vir}}_h
=c_8(\mathcal A)\,
\overline{c_2(\mathcal O b_{\mathrm{std}})[P_{\mathrm{reg}}]}
+c_9(\mathcal A)\,
\overline{c_1(\mathcal O b_{\mathrm{std}})[P_{\mathrm{reg}}]}.
}
\tag{12}
$$

There is no unknown cycle supported on the irregular locus in either term. At rank five, $\Gamma_{v+2}$ is still determined by (11), whereas $\Gamma_{v+1}$ is at codimension four and can receive a genuine irregular-locus contribution. This gives a precise boundary for using only smooth-locus Chern classes.

For length three one can also use the cyclic locus. Its complement has codimension at least four, by the elementary classification of length-three modules. On the cyclic locus, $Q$ is an invertible module over its support scheme $Z$, and

$$
\mathcal O b_{\mathrm{std}}=
\bigl(K_X^{[3]}\bigr)^\vee.
$$

Here the tautological bundle is pulled back along the support map to $\operatorname{Hilb}^3X$. Consequently the second closure in (12) is $\frac12[D]-\kappa[P]$, with $D$ the collision divisor and $\kappa$ the norm class of $K_X$. The first is the unique closure of $c_2(K_X^{[3]})[P_{\mathrm{cyc}}]$. A proper length-three flag calculation can now attack these two specific classes.

## Further support restriction

The canonical pencil on $E(3)$ defines a natural bundle map

$$
H^0(K_X)\otimes\mathcal O_P\longrightarrow
\operatorname{Hom}(V_{-K},V)=\mathcal A
$$

by multiplication on $Q(-K)$. Its rank is never zero because the pencil is basepoint free. Its rank drops from two to one exactly when some nonzero canonical section annihilates $Q$, equivalently when $Q$ is scheme-theoretically supported on a single fiber.

On the complement of this degeneracy locus, $\mathcal A$ has a trivial rank-two subbundle. Thus $c_{r^2-1}(\mathcal A)$ and $c_{r^2}(\mathcal A)$ vanish there. In the Chow-localization sense, both remaining terms of (9) can therefore be represented by cycles on the relative Quot scheme of sheaves supported on one fiber.

This is stronger than a statement about full point collision: it permits several support points on the same elliptic fiber, with nontrivial partial collisions. Their localized multiplicities and the restriction of the upper Fulton classes still require calculation. Pulling back the ordinary high Chern classes to the full-collision locus, where $\mathcal A=\operatorname{End}(V)\otimes K_p$ and $K_p^2=0$, makes them vanish for $r\ge3$, but that pullback vanishing alone does not determine the localized class.

## Remaining step

The family argument proves that the minimal-charge point-Quot model applies scheme-theoretically, and (8) is a valid all-rank comparison template. At rank three on $E(3)$, the standard term vanishes and the two upper terms are explicit smooth-locus tautological classes with unique Chow extensions. The remaining problem is their paired localized integral on single-fiber support, including partial collisions. Completing that integral would extend the charge-two vanishing mechanism to a new prime rank; it would still not prove equality of the horizontal series in all charges.
