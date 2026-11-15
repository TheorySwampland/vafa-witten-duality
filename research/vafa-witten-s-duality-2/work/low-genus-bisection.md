# Low-genus bisection and twisted vanishing on $E(n)$

Date: 2026-11-15. Status: new deduction with a complete argument, awaiting independent review. Ulmer's published theorem concerns rational curves. The stronger bisection bound below is proved here from his explicit differential forms; it is not attributed to his theorem.

## Result

Let $n\ge3$. A very general sectioned elliptic surface

$$
f:X\longrightarrow\mathbb P^1,\qquad \chi(\mathcal O_X)=n
$$

has no irreducible bisection of geometric genus $g\le n-3$. Equivalently, writing $A/\mathbb C(t)$ for its generic elliptic curve,

$$
\boxed{
A(L)=\{0\}
\quad\text{for every quadratic extension }L/\mathbb C(t)
\text{ whose smooth projective curve has genus }\le n-3.
}
\tag{1}
$$

The equivalence also uses the absence of nonzero rational sections on this very general locus. In particular, every nontrivial rank-two Brauer sector on $X$ is unobstructed, and its complete proper moduli space in even geometric fiber degree has zero virtual Euler number. These consequences are proved below.

The primary source is Douglas Ulmer, [*Rational curves on elliptic surfaces*, J. Algebraic Geometry 26 (2017), 357–377](https://dlulmer.github.io/research/papers/2017a.pdf), especially Proposition 4.4 and §5. The [published PDF](source/ulmer-2017-rational-curve.pdf) and [selected source excerpt with provenance](source/ulmer-2017-genus-excerpt.txt) are pinned locally. The published version corrects a branch-intersection sentence in arXiv:1407.7845v3. The argument here uses the published formula and its odd-order branching argument; [the source note](low-genus-source.md) records the relevant distinctions.

## Differential-form extension

Suppose, towards a contradiction, that bisections of a fixed genus $g\le n-3$ occur on very general surfaces. Relative stable-map spaces, or simultaneous normalization of an appropriate relative curve space after shrinking, give a smooth base $B$ and a diagram

$$
\mathcal C\xrightarrow{i}\mathcal X
\xrightarrow{\Phi}B,\qquad
h=\Phi i:\mathcal C\longrightarrow B.
$$

Here $h$ is a smooth proper family of connected genus-$g$ curves, each $i_b$ is birational onto a bisection, and $B$ is étale and dominant over an open part of the moduli space of sectioned $E(n)$ surfaces. We obtain this situation by taking a generically finite slice of a dominating component. Put $N=\dim B=10n-2$. Countably many numerical classes and components suffice, so excluding domination proves a very general statement.

Use Ulmer's open locus where the discriminant and the auxiliary polynomial $\Gamma$ have simple roots. For a chosen base point $b$, his construction gives tangent directions $v_i$, indexed by the $N$ roots $\lambda_i$ of $\Gamma$, and regular $(N+1)$-forms

$$
\Omega_{i,p},\qquad p\in\mathbb C[t],\quad \deg p\le n-3.
$$

They are regular over the entire surface fiber, including the zero section and the fiber over infinity. In local base coordinates whose tangent vectors at $b$ are $v_i$, their expressions along that fiber are

$$
\Omega_{i,p}
=
ds_1\wedge\cdots\widehat{ds_i}\cdots\wedge ds_N
\wedge
p(t)\frac{
(t-\lambda_i)\,dt\wedge dx
+(\alpha_i-\beta_i t)\,ds_i\wedge dx
+2n\beta_i x\,ds_i\wedge dt
}{2y}.
\tag{2}
$$

This is exactly the multiplicative dependence on $p$ established in Ulmer's Proposition 4.4, pp. 368–369. No trivialization of the family $\mathcal C/B$ is needed.

Indeed,

$$
K_{\mathcal C}
\cong h^*K_B\otimes\omega_{\mathcal C/B}.
$$

Trivialize $K_B$ near $b$, pull back (2), and restrict the resulting relative differential to $C_b$. Let $\eta_i\in H^0(C_b,\omega_{C_b})$ be the differential obtained for $p=1$. For every allowed polynomial $p$, the resulting holomorphic differential is

$$
p(t)\eta_i.
\tag{3}
$$

If $\eta_i\ne0$, the $n-2$ differentials

$$
\eta_i,t\eta_i,\ldots,t^{n-3}\eta_i
$$

are linearly independent over $\mathbb C$: a linear relation, divided by the nonzero meromorphic differential $\eta_i$, would make a nonzero polynomial vanish at the nonconstant function $t:C_b\to\mathbb P^1$. This contradicts $h^0(C_b,\omega_{C_b})=g<n-2$. Thus every $\eta_i$ is zero.

The same argument applies at every base point after shrinking. Therefore all the forms (2) pull back to zero on $\mathcal C$. Ulmer's Proposition 4.7 then gives

$$
\mathcal D_{i(c)}\subset di(T_{\mathcal C,c})
\tag{4}
$$

on a dense open set, where $\mathcal D$ is his rank-$N$ distribution on $\mathcal X$. Proposition 5.1 identifies its first integrals as

$$
j=\frac{6912A^3}{4A^3+27B^2},
\qquad k=\frac{xA}{B}.
\tag{5}
$$

Consequently, the rational map $(j,k)\circ i$ has image a fixed irreducible curve

$$
Z\subset\mathbb P^1_j\times\mathbb P^1_k.
\tag{6}
$$

Its image is not a point because $j$ is nonconstant on a bisection.

## The fixed image is a graph

Choose a very general fiber in the dominating family. Ulmer's Theorem 1.1, or the usual very general Mordell–Weil vanishing, gives $A(\mathbb C(t))=\{0\}$. The generic point $P$ of its bisection lies over a quadratic extension $L/\mathbb C(t)$. If $\sigma$ is its nontrivial automorphism, then

$$
P+\sigma P\in A(\mathbb C(t)),
\qquad \sigma P=-P.
$$

Hence $x(P)\in\mathbb C(t)$. The map from the bisection to $Z$ factors through $\mathbb P^1_t$, so $Z$ is rational.

Let $\delta$ be the degree of its normalization $Z^\nu\cong\mathbb P^1\to\mathbb P^1_j$. On every very general member of the family, the rational $j$-map factors as

$$
\mathbb P^1_t\longrightarrow Z^\nu
\longrightarrow\mathbb P^1_j.
\tag{7}
$$

Every branch value of the fixed second map is therefore a branch value of every such $j$-map. Ulmer's §5, using Cox–Donagi, gives the relevant branch behavior: a generic $j$-map has degree $12n$, ramification index three over $0$, index two over $1728$, and $10n-2$ further simple branch values which fill an open subset of their symmetric power as the surface varies.

Thus the fixed map $Z^\nu\to\mathbb P^1_j$ can branch only over $0$ and $1728$. If $\delta>1$, a connected cover of $\mathbb P^1$ by $\mathbb P^1$ branched over at most these two points is totally ramified of degree $\delta$ over both. One can see this directly from Riemann–Hurwitz: the ramification contribution over each value is at most $\delta-1$, and their sum must be $2\delta-2$. The multiplicativity of ramification indices in (7) would then imply

$$
\delta\mid3,\qquad \delta\mid2,
$$

which is impossible. Hence $\delta=1$. In the finite $k$ chart, the fixed curve (6) is the graph

$$
k=R(j)
\tag{8}
$$

of a rational function $R\in\mathbb C(j)$. The graph cannot be $k=\infty$, since that is the zero section rather than a bisection.

## Forced branch count

On a generic surface in this family, equations (5) and (8) give

$$
x=\frac BA R(j).
$$

Substituting into the Weierstrass equation yields

$$
y^2=B\,H(j),\qquad
H(j)=\frac{6912-4j}{27j}R(j)^3+R(j)+1.
\tag{9}
$$

The rational function $H$ is not identically zero. Otherwise $R$ would give a rational right inverse to the degree-three map

$$
\mathbb P^1_k\longrightarrow\mathbb P^1_j,\qquad
j=\frac{6912k^3}{4k^3-27k-27},
$$

contradicting multiplicativity of degrees. This also excludes a generic two-torsion bisection.

At every zero $t_0$ of the generic polynomial $B$, the polynomial $A$ is nonzero and

$$
\operatorname{ord}_{t_0}(B)=1,\qquad
\operatorname{ord}_{t_0}(j-1728)=2.
$$

Therefore, whether $H$ has a zero or a pole at $1728$,

$$
\operatorname{ord}_{t_0}\bigl(BH(j)\bigr)
=1+2\operatorname{ord}_{1728}(H)
$$

is odd. All $6n$ zeros of $B$ are branch points of the normalized quadratic cover in (9). Riemann–Hurwitz gives

$$
g(C_b)\ge\frac{6n-2}{2}=3n-1,
$$

contradicting $g\le n-3$.

This completes the proof of (1). The proof uses the explicit differential forms to force a fixed image before counting branches. It does not assume independence of Weierstrass coefficient equations or expected Severi dimensions.

## Twisted consequence

Let $X$ be in the very general locus just constructed, with integral nodal fibers, and let $0\ne\alpha\in\operatorname{Br}(X)[2]$. Set $k=\mathbb C(t)$ and let $A=X_\eta$. The restriction $\alpha_\eta\in\operatorname{Br}(A)$ is nonzero.

Exactly as in [the $E(3)$ torsor argument](twisted-spectral.md), the natural isomorphism

$$
\operatorname{Br}(A)\cong H^1(k,A)
$$

identifies $\alpha_\eta$ with a nontrivial $A$-torsor. If a quadratic extension $L/k$ of genus at most $n-3$ split $\alpha_\eta$, a torsor point $P$ over $L$ would satisfy $\sigma P-P\in A(L)=\{0\}$. It would descend to $k$, a contradiction. Thus no such extension splits $\alpha_\eta$.

For any rank-two $\alpha$-twisted torsion-free sheaf $E$, a trace-free Higgs field satisfies

$$
\phi^2=q\,\operatorname{id},
\qquad
q\in H^0(K_X^2)
=H^0(\mathbb P^1,\mathcal O(2n-4)).
$$

The nilpotent and square cases would give a forbidden rank-one twisted eigensheaf. In the nonsquare case, the normalized quadratic cover $\sqrt q$ has at most $2n-4$ branch points and genus at most $n-3$, while an eigenline would split $\alpha_\eta$ there. This is also impossible. Therefore

$$
\boxed{
\operatorname{Hom}(E,E(K_X))_0
=\operatorname{Ext}^2(E,E)_0=0.
}
\tag{10}
$$

Minimal twisted rank gives automatic stability. Hence every complete proper fixed-determinant moduli space of these sheaves is smooth, including its torsion-free boundary, with its usual tangent obstruction theory.

At even geometric fiber degree, the [generic endomorphism-field argument](twisted-spectral.md) applies unchanged: $\operatorname{End}_{A}(E_\eta)$ is a quadratic splitting field. Its normalized curve therefore has genus at least $n-2\ge1$. The intrinsic order has the form

$$
f_*\mathcal E nd(E)
=\mathcal O\oplus\mathcal O(-d_E),
\qquad d_E\ge n-1.
$$

The inequality follows either from its normalization genus or from (10) and $K_X=(n-2)F$. The [endomorphism-cover Picard action](endomorphism-cover.md), with [its family construction](spectral-family.md), uses positive normalization genus and the finite-order module structure, rather than $K_X=F$. It consequently applies here to the entire proper moduli space $M$. Its finite étale marked fibers have generalized-Jacobian orbits of Euler number zero. Thus

$$
\boxed{
e^{\mathrm{vir}}(M)=e(M)=0
\quad
\text{for every charge in every nontrivial Brauer sector
of even geometric fiber degree on very general }E(n),\ n\ge3.
}
\tag{11}
$$

Odd geometric fiber degree is not included in (11); its known nonzero formulas are compatible with the smoothness statement (10). The ordinary divisible zero-Brauer horizontal sector is also outside (11).

## Discarded parameter count

A raw polynomial count in an identity of the form

$$
a^3+Aac^4+Bc^6=db^2
$$

suggests the correct lower bound but does not establish equation independence at arbitrary pole degree. Moreover, an anti-invariant point may have an odd-order pole of $x$ at a branch point: in a local parameter $u$ with $t=u^2$, the formal parameter at the zero section may be odd in $u$, giving $x\sim t^{-1}$. A complete polynomial model must allow a denominator of the form $c^2d_0$ with $d_0$ supported on the branch divisor. The differential-form proof avoids both difficulties.
