# Divisible charge in the blowup formula

Date: 2026-11-15. Status: source-level obstruction and a new explicit boundary example, awaiting independent review. No generalized virtual blowup theorem is asserted here.

## Result

The published virtual blowup theorem does not presently recover the generalized rank-two horizontal series with $c_1=0$ and even $c_2$ from the stable odd-exceptional-determinant series. The missing case is geometrically real: an odd-determinant stable bundle on the blowup can push forward to $I_p\oplus I_p$. Consequently, replacing the base stable moduli space by its semistable analogue introduces positive-rank splitting strata which are absent from the published exceptional-wall formula.

This note isolates that extension problem. The companion argument for vanishing of the stable odd-exceptional-determinant series is separate; it does not by itself identify the base generalized invariant.

## Primary theorem

[Kuhn–Leigh–Tanaka, arXiv:2205.12953v2](https://arxiv.org/abs/2205.12953v2), Situation A and its Main Theorem, assumes

$$
\gcd(r,c_1H)=1
$$

on the original surface. Its virtual Euler specialization has the familiar theta-over-eta multiplier. The proof first constructs universal blowup operators from exceptional wall crossing and then determines them using framed sheaves. It does not state a generalized semistable invariant on the base. The relevant author source is retained in [the source directory](source/klt-2205.12953v2/README.md).

The underlying [Kuhn–Tanaka, arXiv:2107.08155v1](https://arxiv.org/abs/2107.08155v1), §3 and §4.1, uses the same coprimality hypothesis. Its perverse stability condition requires $p_*E$ to be stable; its intermediate $0,1$ condition still requires this. The morphism lemma then excludes positive-rank proper images and makes every additional polystable summand a sum of copies of $\mathcal O_C(-1)$. This is what yields exceptional rank-zero wall terms. Relevant source locations are the labels `assumpcoprime`, `def01stable3`, `lemmapsofsstable`, and `subsec:fix` in [the retained source](source/kt-2107.08155v1/main.tex).

The more recent [Jiang–Li–Zhao, arXiv:2511.18959v2, Theorem 1.1](https://arxiv.org/html/2511.18959v2) also explicitly assumes $\gcd(r,c_1H)=1$. Its affine Lie algebra action on blowup moduli therefore does not supply the missing divisible-charge theorem either. It concerns ordinary cohomology theories and does not identify the generalized virtual Euler invariant in question.

No primary theorem covering the required divisible cohomological horizontal invariant was found in this focused search. This is a statement about the sources checked, not a claim that no such theorem exists.

## Universal coefficient identity

There is a useful positive result inside KLT. Its weak structure theorem constructs formal series

$$
\Omega_n\in\mathbb Q(y)[[\epsilon_1,\epsilon_2,\nu_1,\ldots,\nu_r]],
\qquad
\nu_i=c_i(R\operatorname{Hom}_{\pi}(\mathcal O_x,\mathcal E)).
$$

The proposition labeled `prop: Gamma's are constant` in [§4](source/klt-2205.12953v2/04equivariant_results.tex) proves independence of every $\nu_i$. This is a formal-series identity, not merely an equality after integration on a chosen coprime surface. Uniqueness is tested on framed charge-zero moduli, which is a point with independent framing characters.

Consequently, if an operational extension produces the same exceptional-wall operator and kills the extra positive-rank split terms, no new point-descendant evaluation is needed: the established universal coefficients are already scalar. The framed theorem determines these coefficients; it does not establish the missing operational wall identity.

## Explicit stable bundle over a strictly semistable pushforward

Let $X$ be any smooth connected projective surface, let $p:\widehat X\to X$ be the blowup of a point $x$, and let $C\cong\mathbb P^1$ be its exceptional curve. Write $i:C\hookrightarrow\widehat X$. Choose a basis of $H^0(C,\mathcal O_C(1))$ and use its evaluation map to define

$$
0\longrightarrow V\longrightarrow\mathcal O_{\widehat X}^{\oplus2}
\longrightarrow i_*\mathcal O_C(1)\longrightarrow0.
\tag{1}
$$

The evaluation map is surjective. Its kernel is locally free because it is an elementary transform of a vector bundle along a Cartier divisor with locally free quotient on that divisor. Grothendieck–Riemann–Roch, or the standard divisor-sheaf calculation, gives

$$
\operatorname{ch}(i_*\mathcal O_C(1))
=\left(0,C,\frac32\right),
\qquad
c_1(V)=-C,
\qquad c_2(V)=1.
\tag{2}
$$

Pushing (1) to $X$, the map

$$
\mathcal O_X^{\oplus2}\longrightarrow
H^0(C,\mathcal O_C(1))\otimes\mathcal O_x
$$

is evaluation at $x$ followed by an isomorphism of its two-dimensional fibers. Since $H^1(C,\mathcal O_C(1))=0$, the exact sequence proves

$$
\boxed{p_*V\cong I_x\oplus I_x,
\qquad R^1p_*V=0.}
\tag{3}
$$

In particular the pushforward has $(r,c_1,c_2)=(2,0,2)$ and is strictly Gieseker semistable for every polarization.

Nevertheless, $V$ is slope stable for

$$
\widehat H_\epsilon=p^*H-\epsilon C,
\qquad 0<\epsilon\ll1.
\tag{4}
$$

Here is a complete slope argument. A rank-one torsion-free subsheaf of $V$ has double dual a line bundle $L$. Its composition into $\mathcal O_{\widehat X}^{\oplus2}$ extends across the finite singular locus of the rank-one sheaf, so at least one nonzero section of $L^{-1}$ exists. Thus $L\cong\mathcal O(-D)$ for an effective divisor $D$.

If $D=0$, the map would produce a nonzero element of $H^0(V)$. This space is zero because the global-section map in (1) is an isomorphism. Hence $D\ne0$.

If $D=aC$ with $a\ge1$, then

$$
\mu_{\widehat H_\epsilon}(L)=-a\epsilon
< -\frac\epsilon2=\mu_{\widehat H_\epsilon}(V).
$$

Otherwise write $D=aC+D'$ with $D'$ effective, nonzero, and without an exceptional component. Choose $\epsilon_0>0$ such that $p^*H-\epsilon_0C$ is ample. Since $D'C\ge0$, for $0<\epsilon<\epsilon_0/2$ one has

$$
D'\widehat H_\epsilon
\ge\frac12D'p^*H\ge\frac12.
$$

Taking also $\epsilon<1$ gives $D\widehat H_\epsilon>\epsilon/2$, again establishing the strict slope inequality. This proves (4).

The determinant $-C$ has odd degree against $Np^*H-C$. Thus this example lies on the stable side of the intended odd-exceptional comparison, while its pushforward belongs to a divisible base stratum. The example proves that base strict semistability cannot be excluded using odd exceptional determinant alone. It does not show that the corresponding virtual correction is nonzero; on $E(3)$ its virtual dimension is negative.

## The required extra wall term

The source formula compares $m$-stable moduli by sums whose fixed object has the form

$$
E_0\oplus\mathcal O_C(-m-1)^{\oplus j},
\tag{5}
$$

with $E_0$ still of full rank. The local exceptional contributions (5) are responsible for the universal theta multiplier. To include (3), an enlarged framed or operational construction must also admit fixed objects whose pushforward splits as

$$
A\oplus B,
\qquad \operatorname{rk}A=\operatorname{rk}B=1,
\tag{6}
$$

possibly together with exceptional summands. At zero determinant and even charge, the equal reduced-Hilbert-polynomial case includes $A=I_Z$, $B=I_W$ with equal lengths. These are exactly the terms that cannot be obtained by merely retaining the published rank-zero residues and declaring the base moduli generalized.

There is a concrete way to formulate the remaining work: construct the generalized $m$-wall identity with both (5) and (6), prove its compatibility with the pair/operational definition of the horizontal invariant, and then compute or annihilate every contribution of type (6). A vanishing argument using the additional diagonal $H^2(\mathcal O_X)$ in a fixed obstruction complex would be relevant, but it must survive the actual framing and trace reductions. The source theorem does not perform this reduction for a divisible base class.

In particular, the genus-zero exceptional contribution cannot be discarded together with positive-rank split contributions: doing so would erase the nontrivial blowup multiplier already present in the coprime theorem. Separating these two types is necessary for any proposed extension.
