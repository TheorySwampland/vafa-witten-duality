# Spectral degeneration in fiber degree zero

Date: 2026-11-15. Status: exploratory deductions, awaiting independent review. This note identifies a useful geometric restriction and a concrete obstruction to discarding the nonreduced spectral locus. It does not calculate the generalized horizontal series $I_0-I_F$.

## Reduced spectral support

[Douglas Ulmer, *Rational curves on elliptic surfaces*, Theorem 1.2](https://arxiv.org/abs/1407.7845), published in J. Algebraic Geometry 26 (2017), proves that a very general elliptic surface with section and $\chi(\mathcal O_X)\ge3$ has no rational multisections other than its zero section. An [author-hosted published PDF](https://math.arizona.edu/~ulmer/research/papers/2017a.pdf) is available.

Apply this to a very general $E(3)$, with section $B$ and fiber $F$. Every reduced irreducible spectral bisection therefore has normalization of positive genus. Its compactified Jacobian has a positive-genus Jacobian action, suggesting Euler cancellation on this part of the spectral description.

Two steps remain before this can be used for the desired invariant. First, the quantity being counted is a virtual Euler number, so ordinary Euler vanishing of a compactified Jacobian does not itself prove virtual-Euler vanishing. One needs an action or a relative description compatible with the perfect obstruction theory and its virtual top Chern class. Second, the spectral support can have repeated section component $2B$ together with vertical components. Ulmer's theorem leaves that locus untouched.

The latter issue is genuine: stable locally free sheaves with repeated generic spectral support exist, as shown below.

## Stable Serre example

Let $f:X\to\mathbb P^1$ be a very general $E(3)$ with only irreducible nodal singular fibers. Use

$$
\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF,\qquad
B^2=-3,\quad B\cdot F=1,\quad F^2=0,\quad K_X=F.
$$

Choose five reduced points $Z=\{z_1,\ldots,z_5\}$ on five distinct smooth fibers. There exists a rank-two locally free sheaf $E$ fitting into

$$
0\longrightarrow\mathcal O_X(-F)
\longrightarrow E
\longrightarrow I_Z(F)
\longrightarrow0.
\tag{1}
$$

Its Chern classes are $c_1(E)=0$ and $c_2(E)=5$.

The surface form of the Hartshorne–Serre criterion used here is the following standard statement: for a smooth projective surface, a zero-dimensional local complete intersection $Z$, and a line bundle $L$, an extension

$$
0\longrightarrow\mathcal O_X\longrightarrow E'
\longrightarrow I_Z\otimes L\longrightarrow0
$$

with $E'$ locally free exists if and only if $Z$ satisfies the Cayley–Bacharach property for $K_X\otimes L$. This is, for example, the Serre correspondence in Huybrechts–Lehn, *The geometry of moduli spaces of sheaves*, Theorem 5.1.1; [Arrondo's construction](https://arxiv.org/abs/math/0610015) gives a related elementary treatment.

Here $L=\mathcal O_X(2F)$ and $K_X\otimes L=\mathcal O_X(3F)$. Since $f_*\mathcal O_X=\mathcal O_{\mathbb P^1}$,

$$
H^0(X,\mathcal O_X(3F))=H^0(\mathbb P^1,\mathcal O_{\mathbb P^1}(3)).
$$

A section vanishing at four of the five points vanishes on four distinct fiber values. A degree-three polynomial with those four zeros is zero. Thus the Cayley–Bacharach condition holds. Twisting the resulting $E'$ by $\mathcal O_X(-F)$ gives (1).

The same existence argument can be read directly from local-to-global Ext. The obstruction to prescribed nonzero local extension classes at the five points is dual to evaluation of $H^0(\mathcal O_X(3F))$ on $Z$. Evaluation at any four points is an isomorphism onto $\mathbb C^4$, so the one-dimensional kernel of the dual map $\mathbb C^5\to H^0(\mathcal O_X(3F))^*$ has every coordinate nonzero. Choosing such local classes gives a locally free extension.

### Stability

Set

$$
H=2B+\beta F,\qquad \beta>8\text{ odd}.
$$

This is an allowed polarization of the type used in the [elliptic target](elliptic-target.md). It is ample by the Nakai–Moishezon criterion: $H^2=4\beta-12>0$, $H\cdot B=\beta-6>0$, and every other irreducible curve has positive intersection, since $B$ is effective, $F$ is nef, and there are no reducible fibers.

It suffices to consider saturated rank-one subsheaves of $E$. Such a subsheaf of a locally free sheaf on a smooth surface is a line bundle; write it as $\mathcal O_X(D)$, with $D=aB+bF$.

On a general smooth fiber, (1) restricts to an extension of $\mathcal O$ by $\mathcal O$. It is therefore semistable of degree zero. Hence

$$
a=D\cdot F\le0.
$$

Consider the composite $\mathcal O_X(D)\to E\to I_Z(F)$.

* If this composite is zero, then $\mathcal O_X(D)$ maps nontrivially to $\mathcal O_X(-F)$. Thus $-F-D$ is effective, and $D\cdot H\le-F\cdot H=-2<0$.
* If the composite is nonzero, then $F-D$ is effective. The divisor $N=B+3F$ is nef: $N\cdot B=0$, while $N$ has nonnegative intersection with every other irreducible curve. Consequently

$$
0\le N\cdot(F-D)=1-b,
$$

so $b\le1$. If $a\le-1$, then

$$
D\cdot H=a(\beta-6)+2b\le-(\beta-6)+2<0.
$$

The remaining possibility for a destabilizing line is $a=0$ and $b\ge0$. But a nonzero composite would then give a section of

$$
I_Z((1-b)F).
$$

For $b\ge2$ this line bundle has no section. For $b=0$ or $b=1$, a base polynomial of degree at most one cannot vanish at the five distinct fiber values. Thus no such section exists.

Every saturated line has negative $H$-slope. Since $\mu_H(E)=0$, the sheaf $E$ is $\mu_H$-stable and hence Gieseker-stable.

### Generic spectral type

On every sufficiently general fiber, the Jordan–Hölder factors of $E$ are $\mathcal O,\mathcal O$. Its generic spectral cycle is therefore the doubled zero point, or equivalently twice the zero section over the generic point of the base. Any global spectral compactification has repeated horizontal support $2B$; it may include vertical contributions accounting for special fibers.

The argument does not decide whether the generic fiber extension is split or is the indecomposable Atiyah extension. Neither alternative changes the repeated generic spectral cycle. No claim that the connecting morphism below is nonzero is needed.

## Why the line-extension exclusion is insufficient

For an extension of two actual line bundles

$$
0\to\mathcal O_X(aF)\to E\to\mathcal O_X(bF)\to0,
$$

the generic-fiber extension class comes from

$$
H^0\!\left(\mathbb P^1,R^1f_*\mathcal O_X((a-b)F)\right)
=H^0(\mathbb P^1,\mathcal O_{\mathbb P^1}(a-b-3)).
$$

Thus a nonzero generic class requires $a-b\ge3$, in which case the displayed subline destabilizes $E$. This excludes stable nonsplit generic extensions only under the hypothesis that both global factors are line bundles.

That hypothesis fails in (1). Its extension space contains the additional classes arising from

$$
\operatorname{Ext}^2_X(\mathcal O_Z(2F),\mathcal O_X).
$$

In the example, the local-to-global sequence has a one-dimensional $H^1(\mathcal O_X(-2F))$ contribution and the one-dimensional kernel of the five-point evaluation map described above. Moreover,

$$
f_*I_Z(F)=\mathcal O_{\mathbb P^1}(-4),
\qquad
R^1f_*\mathcal O_X(-F)=\mathcal O_{\mathbb P^1}(-4).
$$

The boundary map between these sheaves is therefore allowed to be a scalar. The degree argument for extensions of line bundles cannot eliminate these extra classes. The stable example proves that the full repeated-support locus is nonempty, without making any assertion about that scalar.

## Limit of the current route

This construction does not contradict numerical horizontal vanishing: a nonempty moduli space may have zero virtual Euler number. It shows that a proof must establish cancellation or virtual vanishing on a nonempty degeneration locus, rather than infer its absence from generic-fiber semistability.

The spectral route now has a more specific target: control the virtual contribution of repeated horizontal support $2B$ with vertical and punctual defects, and justify vanishing on positive-genus spectral support. The generalized zero-flux contribution adds strictly semistable strata as a further requirement.

The superficially relevant paper [Bruzzo–Peragine, *Moduli of rank 2 Higgs sheaves on elliptic surfaces*](https://arxiv.org/abs/2110.03383) studies $\Omega_X$-valued Higgs fields. Its field-vanishing statements do not directly supply the $K_X$-valued Vafa–Witten vanishing needed here.
