# Evaluation of the charge-two collision integral

Date: 2026-11-15. Status: complete intersection-theoretic deduction from the Fulton-class comparison stated below; awaiting independent review. The calculation gives zero for the corrected horizontal pair Euler integral on $E(3)$, hence for $[q^{-1}]I_0$. It uses a proper flag cover and does not assume an identification with the standard Quot obstruction theory.

## Cycle input

Let $G=M_{H^\nu}^{\vee}$ have rank $R$, let $P=\operatorname{Quot}_X^2(G)$, and put $d=\dim P=2R+2$. Denote the cyclic collision divisor by $C_{\rm col}$, its closure including the semisimple stratum, and set

$$
\mathcal F=V\otimes V_{-K}^{\vee},\qquad
\kappa=c_1(V_K)-c_1(V),\qquad
A=c_{d-4}(T_{\rm hor}).
$$

The Fulton-class comparison in [the main collision calculation](horizontal-collision.md) gives

$$
[P]_{\rm hor}^{\rm vir}
=c_2(\mathcal F)[P]_{\rm std}^{\rm vir}
+c_3(\mathcal F)\left(\frac12[C_{\rm col}]-\kappa[P]\right)
+c_4(\mathcal F)[P].
\tag{1}
$$

The calculation below proves that the pairing of (1) with $A$ is zero. Its inputs about the two obstruction theories are exactly (1) and the already established $K$-class $T_{\rm hor}=T_{\rm std}-\mathcal F+H^0(K)^\vee$.

For a smooth canonical fiber $C_0$, [Stark, Theorem 1.1](https://arxiv.org/html/2107.08025) gives

$$
[P]_{\rm std}^{\rm vir}
=\iota_*[\operatorname{Quot}_{C_0}^2(G|_{C_0})].
\tag{2}
$$

The sign in that theorem is positive for length two.

## Proper flag cover

Let

$$
b:\mathcal B=\operatorname{Bl}_{\Delta}(X\times X)\longrightarrow X\times X
$$

be the blowup, and let $D$ be its exceptional divisor. Over $\mathcal B$, first choose a one-dimensional quotient

$$
p_1^*G\twoheadrightarrow\ell_1
$$

by forming $Z=\mathbb P(p_1^*G)$. The same notation $D$ denotes its pullback to $Z$. On $D$, the two maps $p_1,p_2$ agree. Define the locally free elementary transform

$$
0\longrightarrow G'\longrightarrow p_2^*G
\longrightarrow i_*\ell_1\longrightarrow0,
\qquad i:D\hookrightarrow Z.
\tag{3}
$$

The last term is supported on a Cartier divisor, so $G'$ is locally free of rank $R$. Locally it is the torsion-free pullback of $I_\Delta\oplus\mathcal O^{R-1}$, namely $\mathcal O(-D)\oplus\mathcal O^{R-1}$.

Set $Y=\mathbb P(G')$, with tautological quotient $\ell_2$. The two successive length-one quotients define a morphism

$$
\pi:Y\longrightarrow P.
$$

Indeed, the second quotient of $G'$ gives a quotient of the first kernel at the second point; taking its kernel produces a flat length-two quotient of $G$. All constructions are projective. Thus $\pi$ is proper and generically has degree two, corresponding to the two orders of distinct support points.

Write $D_Y$ for the exceptional divisor pulled back to $Y$. Over a cyclic length-two quotient there is a unique length-one submodule and a unique tangent direction of its support. Hence $D_Y\to C_{\rm col}$ is generically one-to-one, and

$$
\pi_*[Y]=2[P],\qquad
\pi_*[D_Y]=[C_{\rm col}].
\tag{4}
$$

The larger fibers over $k_p^{\oplus2}$ do not alter these cycle identities. Flag Quot schemes as projectivizations of the universal kernel are described in [Stark, §2.1 and Remark 3.3](https://arxiv.org/html/2107.03991v3); the blowup above makes that kernel locally free.

The universal length-two quotient on $Y$ has a filtration with graded pieces $k_{p_1}\otimes\ell_1$ and $k_{p_2}\otimes\ell_2$. Therefore, in $K$-theory,

$$
V=\ell_1+\ell_2,\qquad
V_{-K}=\ell_1K_1^{-1}+\ell_2K_2^{-1}.
$$

Put

$$
k_i=c_1(K_i),\qquad e=[D_Y],\qquad
\delta=c_1(\ell_1)-c_1(\ell_2).
$$

Since $K_X=f^*\mathcal O_{\mathbb P^1}(1)$, $k_1^2=k_2^2=0$ in the Chow ring. The four Chern roots of $\mathcal F$ are

$$
k_1,\quad k_2,\quad \delta+k_2,\quad-\delta+k_1.
$$

Consequently

$$
c_3(\mathcal F)=-(k_1+k_2)\delta^2,\qquad
c_4(\mathcal F)=-k_1k_2\delta^2,\qquad
\kappa=k_1+k_2.
\tag{5}
$$

These are exact identities after pullback to $Y$.

## Cancellation of the standard term

Combining (1), (4), and (5), the two terms integrated over $P$ and its collision divisor give

$$
\frac12\int_Y A\delta^2
\bigl(k_1k_2-e(k_1+k_2)\bigr).
\tag{6}
$$

The standard term (2) contributes the remaining integral. Let $\widetilde{C_0\times C_0}\subset\mathcal B$ be the strict transform. Restricting the projective-bundle tower $Y$ to this surface gives the usual flag Quot scheme of length two on $C_0$, because the elementary transform (3) becomes the first kernel on the curve. Its forgetful map has degree two.

On a quotient supported on $C_0$, $K_X|_{C_0}$ is trivial, so $\mathcal F=\operatorname{End}(V)$ and $c_2(\mathcal F)=-\delta^2$. The standard term is thus

$$
-\frac12\int_{Y|_{\widetilde{C_0\times C_0}}}A\delta^2.
\tag{7}
$$

In $\mathcal B$, the pullback intersection of the two canonical fibers consists of their strict transform and the exceptional component over their diagonal:

$$
[\widetilde{C_0\times C_0}]=k_1k_2-e k_1.
\tag{8}
$$

Locally, if $x$ is a base coordinate vanishing on $C_0$, the pullback ideal $(x_1,x_2)$ becomes $(x_1,v a)$ on a blowup chart. Its two components are $(x_1,a)$ and $(x_1,v)$, both with multiplicity one. This proves the coefficient of the exceptional term in (8).

Also $e k_1=e k_2$, because $p_1=p_2$ on the exceptional divisor. Adding (6) and (7) therefore leaves exactly

$$
\boxed{\quad
e^{\rm vir}_{\rm hor}(P)
=-\frac12\int_{Y|_{D_{C_0}}}A\delta^2,
\qquad
D_{C_0}=\mathbb P(T_X|_{C_0}).
\quad}
\tag{9}
$$

All factors of two in this formula come from (4); the collision divisor itself has degree one over its image.

## Vanishing of the residual projective integral

The space in (9) is a tower of projective bundles over the elliptic curve $C_0$:

$$
D_{C_0}=\mathbb P(T_X|_{C_0}),\qquad
\mathbb P(G|_{C_0}),\qquad
\mathbb P(G'|_{D_{C_0}}).
$$

The final bundle has $K$-class

$$
[G'|_{D_{C_0}}]
=[G|_{C_0}]-[\ell_1]
+[\ell_1\otimes\mathcal O(-D)|_{D_{C_0}}].
\tag{10}
$$

The pullback of $A\delta^2$ is a universal polynomial in the tautological classes of this tower and the Chern classes of $G|_{C_0}$, $T_X|_{C_0}$ and $K_X|_{C_0}$. One can make this explicit. Let $z=\mathcal O(D)|_{D_{C_0}}$ and $s=\ell_2\ell_1^{-1}$ denote line bundles in $K$-theory. The derived pullback of the diagonal in $X\times X$ contributes $2-z-z^{-1}$ after restriction to $D_{C_0}$. The two self-intersection terms contribute $4-2T_X|_{C_0}$. Hence the virtual tangent class on the tower is

$$
T_{\rm hor}
=G^\vee(\ell_1+\ell_2)+2T_X|_{C_0}-4
+(s+s^{-1})(z+z^{-1}-3).
\tag{10a}
$$

The normal sequence of a smooth elliptic fiber has both end terms trivial, so $[T_X|_{C_0}]=2$ in $K$-theory. Formula (10a) therefore involves only $G$, the two quotient lines and the directional tautological line. No obstruction-theory comparison on the tower is needed to pull back this Chern class.

Projective-bundle pushforward therefore makes (9) a linear combination, with coefficients depending only on $R$, of

$$
\deg(G|_{C_0}),\qquad
\deg(T_X|_{C_0}),\qquad
\deg(K_X|_{C_0}).
\tag{11}
$$

There is no additional degree-one characteristic number on a curve. The last two degrees are zero.

The coefficient of the first degree is zero as well. Tensor $G|_{C_0}$ by an arbitrary line bundle $N$. The projective-bundle tower is unchanged up to its canonical isomorphism; $\ell_1,\ell_2$ both tensor by $N$. Therefore $\delta$ is unchanged. Every occurrence of $G^\vee\otimes\ell_i$ is unchanged, as are the endomorphism terms of $V$. The pulled-back virtual tangent class, and hence $A\delta^2$, are unchanged. The integral is thus invariant under

$$
\deg G\longmapsto\deg G+R\deg N.
$$

Since its dependence in (11) is linear and $R>0$, the coefficient of $\deg G$ must vanish. This proves that the residual integral in (9) is zero:

$$
e^{\rm vir}_{\rm hor}(P)=0,\qquad
\boxed{[q^{-1}]I_0=0.}
\tag{12}
$$

The second equality uses the already derived normalization $[q^{-1}]I_0=e^{\rm vir}_{\rm hor}(P)/(2h^0(H^\nu)-2)$.

## Scope

This calculation evaluates the first previously unresolved semistable coefficient using the cycle identity (1). It does not evaluate $c_2=4$ or establish all-coefficient equality $I_0=I_F$. It also shows why replacing the horizontal cycle by the standard Quot cycle would lose necessary terms: (6) and (7) cancel only after retaining both the collision term and the top-dimensional correction.
