# Ordinary obstruction on the repeated spectral locus

Date: 2026-11-15. Status: new all-charge obstruction restriction, awaiting independent review. This identifies the locus where the remaining ordinary zero-flux horizontal obstruction theory can differ from a smooth moduli problem. It does not compute the generalized horizontal invariant by ordinary Euler stratification.

## Result

Let $f:X\to\mathbb P^1$ be a very general sectioned $E(3)$ with integral nodal fibers, and choose a polarization sufficiently close to the fiber ray for a fixed charge. Every slope-stable rank-two torsion-free sheaf $E$ with $c_1(E)=0$ satisfies

$$
\boxed{\operatorname{Hom}_X(E,E(K_X))_0=0,
\qquad \operatorname{Ext}^2_X(E,E)_0=0.}
\tag{1}
$$

This holds at every second Chern class, including sheaves with repeated generic spectral support. The ordinary slope-stable moduli locus is consequently smooth of dimension $4c_2-9$.

The proof uses [Ulmer's Theorem 1.1](https://arxiv.org/pdf/1407.7845): if $A/\mathbb C(t)$ is the generic elliptic curve, then $A(L)=0$ for every finite extension $L/\mathbb C(t)$ that is a rational function field. It also uses $K_X=F$ and generic-fiber semistability for the chosen polarization, as in [the minimal-charge note](minimal-charge.md).

## Reduction to a bundle

Set $G=E^{**}$. It is locally free and slope-stable: a destabilizing subsheaf of $G$ would intersect $E$ in a subsheaf with the same rank and first Chern class. A map $E\to E(F)$ extends uniquely to a map $G\to G(F)$ by taking double duals. It therefore suffices to prove (1) for $G$.

Suppose $\phi:G\to G(F)$ is nonzero and trace-free. Cayley–Hamilton gives

$$
\phi^2=q\operatorname{id}_G,
\qquad q=-\det\phi\in H^0(X,\mathcal O(2F))
=H^0(\mathbb P^1,\mathcal O(2)).
\tag{2}
$$

There are three cases. All three are incompatible with slope stability and determinant zero.

## Nilpotent case

If $q=0$, let $L=\ker\phi$ be the saturated rank-one kernel in $G$. It is a line bundle. Its generic-fiber degree is zero because the generic fiber of $G$ is semistable of degree zero and $\phi$ is a nonzero nilpotent endomorphism there.

Ulmer's theorem includes $A(\mathbb C(t))=0$. Thus the restriction of $L$ to the generic elliptic fiber is trivial. A line bundle that is trivial on the generic fiber is represented by a vertical divisor; since every fiber is integral and there are no multiple fibers, it follows that $L=\mathcal O(aF)$ for some integer $a$.

Slope stability gives $a<0$. The quotient has the form $I_W(-aF)$, and nilpotence induces a nonzero map

$$
I_W(-aF)\longrightarrow\mathcal O((a+1)F).
$$

Since $\mathcal Hom(I_W,\mathcal O_X)=\mathcal O_X$, such a map requires

$$
H^0(\mathcal O((2a+1)F))\ne0,
\qquad 2a+1\ge0,
$$

contradicting the negative integer $a$.

## Square determinant

Suppose $q=\sigma^2\ne0$ for $\sigma\in H^0(\mathcal O(F))$. Let $L_+$ and $L_-$ be the saturated eigenline bundles of $\phi$ in $G$. Their generic-fiber degree is zero. The same vertical-divisor argument gives

$$
L_+=\mathcal O(aF),\qquad L_-=\mathcal O(bF),\qquad a,b\le-1.
$$

Off the single integral fiber $C=Z(\sigma)$, the projectors $(\sigma\pm\phi)/(2\sigma)$ are regular, so $L_+\oplus L_-=G$ there. At the generic point of $C$, work over its discrete valuation ring. Choose a primitive $+$ eigenvector as the first basis vector. Since $\sigma$ has valuation one, the matrix has the form

$$
\begin{pmatrix}\sigma&u\\0&-\sigma\end{pmatrix}.
$$

A primitive $-$ eigenvector is proportional to $(-u,2\sigma)$. The determinant of the two primitive eigenvectors has valuation either zero or one. Therefore

$$
c_1(L_+)+c_1(L_-)=-\epsilon F,
\qquad \epsilon\in\{0,1\}.
$$

This says $a+b\ge-1$, contradicting $a+b\le-2$. The local calculation controls the divisorial index; point defects do not alter this first-Chern-class argument.

## Nonsquare determinant

If $q$ is not a square in $\mathbb C(t)$, its two zeros are simple. The equation $z^2=q$ defines a smooth connected double cover

$$
\pi:C\longrightarrow\mathbb P^1,
\qquad C\cong\mathbb P^1.
$$

Set $Y=X\times_{\mathbb P^1}C$, with maps $p:Y\to X$ and $g:Y\to C$. The surface $Y$ is integral and normal. At a branch point over a nodal fiber the local equation is $xy=s^2$, an ordinary double point; over the other points the normality is immediate. Every fiber of $g$ remains an integral Cartier divisor.

Equation (2) makes $G$ a module over the finite-flat algebra of $Y\to X$. It corresponds to a rank-one torsion-free sheaf $\mathcal F$ on $Y$. Its generic-fiber restriction is a degree-zero eigenline after the rational field extension $\mathbb C(C)/\mathbb C(t)$. Ulmer's theorem forces that line to be trivial.

Let $\mathcal M=\mathcal F^{**}$ on the normal surface $Y$. A rational trivialization on the generic elliptic fiber represents $\mathcal M$ by a vertical Weil divisor. Each vertical prime divisor is a whole integral fiber of $g$, hence Cartier. Thus

$$
\mathcal M=g^*\mathcal O_C(k)
$$

for an integer $k$. The quotient $\mathcal M/\mathcal F$ is zero-dimensional. Finite pushforward gives an inclusion

$$
G\longrightarrow p_*\mathcal M=f^*\pi_*\mathcal O_C(k)
$$

with zero-dimensional quotient. Both sides are locally free of rank two; an inclusion of vector bundles that is an isomorphism off finitely many points has determinant with no divisorial zero, so it is an isomorphism everywhere. Hence

$$
G=f^*\pi_*\mathcal O_C(k).
\tag{3}
$$

On $\mathbb P^1$, the rank-two bundle $\pi_*\mathcal O_C(k)$ has degree $k-1$. The determinant condition forces $k=1$. Moreover

$$
H^0\bigl(\pi_*\mathcal O_C(1)(-1)\bigr)
=H^0(C,\mathcal O_C(-1))=0,
$$

so its degree-zero splitting is $\mathcal O^{\oplus2}$. Equation (3) makes $G$ trivial, contradicting slope stability. More generally, the splitting of every vector bundle on $\mathbb P^1$ would already rule out slope stability of (3).

This completes all cases of (2), proving (1).

## Explicit nilpotent order in generic Atiyah type

There is a more precise description of the remaining obstruction when the generic fiber is the nonsplit Atiyah extension of $\mathcal O$ by itself. Its unique generic kernel gives a saturated filtration of a torsion-free $E$,

$$
0\longrightarrow I_Z(aF)\longrightarrow E
\longrightarrow I_W(-aF)\longrightarrow0.
\tag{4}
$$

Every trace-free generic endomorphism is nilpotent with this same kernel. Hence every global trace-free endomorphism with a fiber twist factors through (4). Define the ideal on the base

$$
\mathcal J_{Z,W}=f_*\mathcal Hom(I_W,I_Z)
=\{h\in\mathcal O_{\mathbb P^1}:hI_W\subset I_Z\}.
$$

It is $\mathcal O(-D_{Z,W})$ for an effective divisor $D_{Z,W}$ on the base. Write $\delta=\deg D_{Z,W}$. The trace-free endomorphism order and obstruction space are exactly

$$
f_*\mathcal E nd(E)_0=\mathcal O(2a-\delta),
\qquad
\operatorname{Hom}(E,E(F))_0=H^0(\mathcal O(2a+1-\delta)).
\tag{5}
$$

If $E$ is Gieseker-stable, its only ordinary global endomorphisms are scalars, so $\delta-2a\ge1$. Slope semistability gives $a\le0$. It follows that an obstructed Gieseker-stable sheaf of this generic Atiyah type must satisfy

$$
a=0,\qquad \delta=1,
\qquad \dim\operatorname{Ext}^2(E,E)_0=1.
\tag{6}
$$

Thus its unique trace-free canonical endomorphism is characterized by one fiber equation $\sigma$ satisfying $\sigma I_W\subset I_Z$. This identifies an all-charge incidence condition on two Hilbert schemes. It does not assert that the corresponding Kuranishi equation is quadratic; the higher-order caveat from [Yamada's analysis](https://arxiv.org/pdf/1908.05027) still applies.

## Complete slope-strict double-dual parameterization

For arbitrary positive charge $N$, let $E$ be Gieseker-semistable and suppose $G=E^{**}$ is slope-strictly-semistable. Put $m=c_2(G)$ and $\delta=N-m$. Every slope-equal line in $G$ is $\mathcal O_X$, by fiber suitability and the vertical-divisor argument above. Hence:

* If $m=0$, then $G=\mathcal O_X^{\oplus2}$. This is the point-Quot type. The kernel of $\mathbb C^2\mathcal O_X\twoheadrightarrow Q$ with $\ell(Q)=N$ is semistable exactly when every constant line generates a subsheaf of $Q$ of length at least $N/2$.
* If $m>0$, then

    $$
    0\longrightarrow\mathcal O_X\longrightarrow G
    \longrightarrow I_Z\longrightarrow0,
    \qquad \ell(Z)=m.
    \tag{7}
    $$

    The locally free sheaf $G$ is represented by a locally free Serre extension, so $Z$ is a local complete intersection satisfying Cayley–Bacharach for $|F|$. Also $h^0(G)=1$, making the displayed subline unique.

In the second case, let $\mathcal O_W\subset Q=G/E$ be the image of this distinguished section, and put $w=\ell(W)$. Every slope-equal rank-one subsheaf of $E$ is contained in

$$
E\cap\mathcal O_X=I_W.
$$

Comparing reduced Euler characteristics gives the exact criterion

$$
\boxed{
E\text{ is Gieseker-semistable}\iff w\ge N/2;
\qquad E\text{ is Gieseker-stable}\iff w>N/2.
}
\tag{8}
$$

There are no other potentially destabilizing slopes, since $G$ is slope-semistable and the polarization is suitable. In particular,

$$
m\le\lfloor N/2\rfloor.
\tag{9}
$$

For even $N=2k$, strictly Gieseker-semistable objects of this nontrivial-double-dual type have $w=k$ and an exact sequence

$$
0\longrightarrow I_W\longrightarrow E\longrightarrow I_T\longrightarrow0,
\qquad \ell(W)=\ell(T)=k.
\tag{10}
$$

Here $Z\subset T$: the extra quotient $Q/\mathcal O_W$ is precisely the defect of the map $E\to I_Z$. A Joyce–Song section must avoid the unique equal-polynomial subobject $I_W$ in this case. When $w>k$, the underlying sheaf is already stable.

Equations (7)–(10) generalize the charge-four double-dual alternative to all charges. They give a finite collection of relative Quot spaces over the projectivized Serre-extension loci in $X^{[m]}$, with $m\le\lfloor N/2\rfloor$. Their locally free Serre condition is an open condition on the projective extension space. Its boundary changes the double dual, so these parameter spaces are not disjoint proper components of the full pair moduli space and their virtual integrals cannot simply be added.

## Uniform obstruction bound on the stable locus

There is also a charge-independent numerical bound. For every ordinary Gieseker-stable zero-flux sheaf, the vector bundle $f_*\mathcal E nd(E)_0$ has no global sections. Its generic rank is one in generic Atiyah type and three in generic split type. Every summand in its splitting on $\mathbb P^1$ therefore has degree at most $-1$. Twisting by $F$ gives

$$
\dim\operatorname{Ext}^2(E,E)_0
=h^0\bigl(f_*\mathcal E nd(E)_0(1)\bigr)
\le3.
\tag{11}
$$

The irreducible spectral case contributes zero by [the endomorphism-cover note](endomorphism-cover.md); generic Atiyah type has the sharper bound one from (5). Thus at any charge the obstruction space of a stable zero-flux sheaf has dimension at most three. This bounds the number of local Kuranishi equations but does not imply formality or bound their orders.

## Consequence for the remaining virtual problem

The [endomorphism-cover argument](endomorphism-cover.md) has evaluated the genuinely twisted sectors and the ordinary irreducible spectral open. The present result adds all-charge unobstructedness on the ordinary slope-stable locus, including repeated spectrum. Therefore every nonzero trace-free obstruction in the ordinary zero-flux stable-sheaf problem lies on the slope-strictly-semistable locus.

This statement does not discard that locus. At even charge it also contains strictly Gieseker-semistable objects, and the proper Joyce–Song pair compactification has the nontrivial attachment already visible at charge four in the local model $(tu,tv)$ of [the Fulton gluing note](charge-four-gluing.md). A global calculation must retain this attachment and the higher-relative-Chern correction in [the horizontal comparison](horizontal-comparison.md).

The new reduction is therefore precise: the remaining obstruction and generalized pair correction are concentrated on the moduli of slope-equal rank-one factors and their extensions. Formula (5) supplies the full nilpotent order on the generic Atiyah part of that locus. The generic split case has a rank-four endomorphism order and remains a separate contribution. No ordinary Euler additivity is substituted for the horizontal virtual integral.
