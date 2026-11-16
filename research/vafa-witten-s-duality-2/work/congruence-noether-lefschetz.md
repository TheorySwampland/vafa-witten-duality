# Noether–Lefschetz density with a prescribed congruence

Date: 2026-11-15. Status: new deduction from the Khelifa–Urbanik period-intersection theorem, with an explicit congruence approximation argument; awaiting independent review. It extends the available Brauer-trivialization mechanism to further families. It does not assert the criterion for every surface in the research task.

## Result

Let $f:\mathcal X\to B$ be a smooth projective family of surfaces over a smooth connected quasi-projective base. Assume $H_1(X_b,\mathbb Z)=0$ and its degree-two rational local system decomposes orthogonally as

$$
R^2f_*\mathbb Q=A\oplus V,
$$

where $A$ is constant of Hodge type $(1,1)$, contains a polarization, and is nondegenerate. Suppose:

* The algebraic monodromy of $V$ is the full connected orthogonal group $\operatorname{SO}(V)$, and this group is $\mathbb Q$-simple.
* The generic Mumford–Tate domain for $V$ is the full orthogonal domain with its given weight-two Hodge numbers.
* The variable $(1,1)$ part is nonzero, and the dimension of the period image is at least $p=h^{2,0}(X_b)$.

Then, for every integer $m\ge2$, every locally constant class $w\in R^2f_*(\mathbb Z/m)$, and every nonempty sufficiently small analytically simply connected open set $U\subset B$, there is a point $b\in U$ and an integral Hodge class $c\in H^2(X_b,\mathbb Z)$ such that

$$
\boxed{c\bmod m=w_b.}
\tag{1}
$$

In particular, every prescribed finite-order Brauer class becomes trivial arbitrarily nearby. Unlike the elementary submersion proof used in the supplied PGL–SL paper, this conclusion does not require finding a specific $\beta$ for which the infinitesimal Noether–Lefschetz map is surjective.

The new point is the prescribed congruence. Density of unspecified extra Hodge classes would not by itself prove (1).

## Source input

[Khelifa–Urbanik, arXiv:2303.16179v2, Theorem 1.9 and §4.3](https://arxiv.org/html/2303.16179v2) prove density under full simple monodromy and the period-domain dimension inequality. Their proof gives the following useful intermediate statement: for the Hodge subdomain fixing a negative rational vector, an expected-dimensional local intersection with the period image can be found arbitrarily locally. Small real translates still intersect locally. We use that intermediate statement and replace their unrestricted rational approximation by approximation satisfying a congruence.

The subdomain fixing a negative vector has complex codimension $p$. Thus its admissibility condition is precisely the dimension assumption above. The source's general factorwise theorem is not needed here.

The local persistence statement can be formulated without identifying an expected-dimensional intersection with an infinitesimally transverse one. At a suitable point of an expected-dimensional component, cut the period-image branch by generic local equations of the component's dimension. This leaves an isolated proper complex intersection with the translated Hodge subdomain. Its positive local intersection multiplicity persists under a sufficiently small deformation of the translate. Therefore the set of real translates meeting a fixed small neighborhood contains a nonempty real-open set. This is all the approximation argument below requires.

## Rational orthogonal approximation

Let $L$ be a full lattice in the rational quadratic space $A\oplus V$. Embed

$$
G=\operatorname{SO}(V)\hookrightarrow\operatorname{GL}(A\oplus V)
$$

by the identity on $A$. For a positive integer $m$, define

$$
G(\mathbb Q)_{m,1}
=
\left\{g\in G(\mathbb Q):
(g-1)L\otimes\mathbb Z_\ell\subseteq mL\otimes\mathbb Z_\ell
\text{ for every prime }\ell\mid m
\right\}.
$$

Then

$$
\boxed{G(\mathbb Q)_{m,1}\cap G(\mathbb R)^+
\text{ is dense in }G(\mathbb R)^+.}
\tag{2}
$$

Here these matrices need not preserve $L$ integrally; denominators prime to $m$ are allowed. Replacing this set by an integral arithmetic congruence subgroup would make the density statement false.

To prove (2), use the rational Cayley map

$$
C(T)=(1-T)^{-1}(1+T),\qquad
T\in\mathfrak{so}(V),
$$

and extend $T$ by zero on $A$. It parametrizes the open subset of $G$ where $g+1$ is invertible. That subset intersects every nonempty real-open subset of the identity component. Given a desired real matrix in this chart, weak approximation in the rational vector space $\mathfrak{so}(V)$ approximates its inverse Cayley coordinate at the real place and zero at every prime dividing $m$.

Take the latter approximations sufficiently close that $T$ carries $L\otimes\mathbb Z_\ell$ into $mL\otimes\mathbb Z_\ell$. Then $1-T$ is invertible over $\mathbb Z_\ell$, and

$$
C(T)-1=2(1-T)^{-1}T
$$

has the required divisibility. This also works at $\ell=2$. The rational splitting need not be an integral direct sum: its possible denominators are absorbed by choosing a smaller $\ell$-adic neighborhood of zero in the embedded Lie algebra. Real approximation keeps the matrix in the chosen component and open set. This proves (2).

## Producing the required Hodge class

Trivialize the integral local system on $U$ and write $L=H^2(X_{b_0},\mathbb Z)$ for its fixed lattice. Choose an integral lift $\xi$ of $w$. Its rational projection to $V$ need not be negative. Since $V$ has a negative direction, its rational lattice $L\cap V$ contains a class $\eta$ with $\eta^2<0$. Replacing

$$
\xi\longmapsto\xi+mN\eta
$$

for sufficiently large $N$ makes its variable projection $v$ negative and nonzero while preserving the congruence class. Write $\xi=a+v$ with $a\in A$.

Let $D_v$ be the Hodge subdomain on which $v$ is of type $(1,1)$. By the source input there is a nonempty real-open subset $\mathcal O\subset G(\mathbb R)^+$ such that every translate $gD_v$, $g\in\mathcal O$, meets the local period image over $U$.

Choose

$$
g\in\mathcal O\cap G(\mathbb Q)_{m,1}
$$

using (2), and let $b\in U$ be a point of intersection. The class $gv$ is of type $(1,1)$ on $X_b$. The class $a$ is always of type $(1,1)$, and $g$ fixes it, so $g\xi=a+gv$ is a rational Hodge class. Moreover $g\xi$ is integral at every prime dividing $m$ and

$$
g\xi\equiv\xi\pmod{mL\otimes\mathbb Z_\ell}
\quad(\ell\mid m).
$$

Choose a common denominator $D$ of $g\xi$ which is prime to $m$. There is a positive multiple $n$ of $D$ satisfying $n\equiv1\pmod m$. Then

$$
c=ng\xi\in L\cap H^{1,1}(X_b),
\qquad c\equiv\xi\pmod{mL}.
$$

The local congruences imply the final integral congruence prime by prime. Lefschetz $(1,1)$ supplies a line bundle with first Chern class $c$, proving (1). The period point, $g$ and denominator may depend on $w$; no uniform fixed integral representative is asserted.

## Complete-intersection consequence

Consider the universal family of smooth complete-intersection surfaces of bidegree $(a,b)$ in $\mathbb P^4$, with $2\le a\le b$ and $a+b\ge5$. Here $A=\mathbb Q h$, the hyperplane class. Lefschetz gives $H_1(X,\mathbb Z)=0$.

The primitive orthogonal monodromy and local Torelli inputs used in [Mason, arXiv:2410.16974v2, proof of the complete-intersection proposition](https://arxiv.org/html/2410.16974v2) are Beauville's complete-intersection monodromy theorem and Flenner's infinitesimal Torelli theorem. They identify the connected algebraic monodromy with the full primitive special orthogonal group and give the dimension of the period image as the dimension of the family of embedded surfaces minus $24$.

Put $N(t)=\binom{t+4}{4}$. The dimension of the embedded family, after quotient by projective automorphisms, is

$$
d_{a,b}=
\begin{cases}
N(a)+N(b)-N(b-a)-26,&a<b,\\
2N(a)-28,&a=b.
\end{cases}
\tag{3}
$$

For equal degrees, the parameter space is $\operatorname{Gr}(2,N(a))$, of dimension $2N(a)-4$. This is the dimension of surfaces themselves, rather than a choice of a distinguished first generator. For unequal degrees the second equation is taken modulo the first equation times forms of degree $b-a$.

Adjunction and the Koszul resolution give

$$
p_{a,b}=h^{2,0}(X)
=\binom{a+b-1}{4}-\binom{a-1}{4}-\binom{b-1}{4}.
\tag{4}
$$

Therefore every flux on every member of this family becomes algebraic arbitrarily nearby whenever

$$
\boxed{d_{a,b}\ge p_{a,b}.}
\tag{5}
$$

In particular, the criterion holds for

$$
2\le a\le5,\quad b\ge\max(a,3),
\qquad\text{and for }(a,b)=(6,6),(6,7).
\tag{6}
$$

The first range agrees with the geometric family treated by Mason. The last two pairs follow directly from the same monodromy and Torelli inputs and the explicit dimension inequality: their period dimensions and geometric genera are respectively $(392,320)$ and $(509,475)$.

For transparency, the difference in the unequal-degree case is

$$
d_{a,b}-p_{a,b}
=\frac{5a^3-3a^2b^2+15ab^2+25a-144}{6},
$$

and its successive difference as $b$ increases is $-a(a-5)(2b+1)/2$. In the equal-degree case the difference is $-(3a^4-20a^3-25a+150)/6$. These polynomial identities prove the stated range. For instance $(6,8)$ gives difference $-11$, so this method does not assert all complete intersections.

The primitive monodromy and period-dimension facts are properties of the connected universal family. The conclusion applies to every member, because every analytic neighborhood meets its open generic locus before the local argument is applied. A special Picard lattice at the original member does not invalidate the result.

## Further family

The same deduction applies to sufficiently ample smooth divisors in a fixed smooth Fano threefold, and in a fixed Calabi–Yau threefold with discrete automorphism group, provided the resulting surfaces satisfy $H_1(X,\mathbb Z)=0$. The full vanishing-cohomology monodromy and period-dimension hypotheses are proved in [Mason, §3](https://doi.org/10.1007/s10231-025-01621-9). The fixed summand is the restriction of $H^2(Y,\mathbb Q)$; it is algebraic in these cases and nondegenerate by hard Lefschetz. In the Fano case the period dimension eventually exceeds $p_g$; in the Calabi–Yau case it equals $p_g$. The non-strict inequality in the density argument is essential for the latter.

This is a deduction about prescribed congruences from those geometric hypotheses. Mere density of unspecified general Noether–Lefschetz components is not substituted for the congruence proof.

## Enumerative boundary

For a prime-rank flux pairing coprimely with a relative polarization, the new density theorem can replace the infinitesimal assumption in the proof of [van Bree–Gholampour–Jiang–Kool's PGL–SL correspondence](../input/arxiv-2308.02288v2/source/main.tex). The remaining inputs in that proof are deformation invariance and the equality with ordinary sheaf invariants on the Brauer-trivial fiber. Thus one obtains the same full-series comparison for the families above.

Removing coprimality additionally uses the completed generalized total and twisted blowup theorems in this unit. Blow up a relative section and replace $w$ by $w+E$; the polarization $rL\pi^*H-E$ has pairing $1$ modulo $r$. After the nearby Brauer trivialization, the source theorem identifies the twisted series upstairs with the ordinary **horizontal** virtual-Euler series upstairs. For an arbitrary algebraic determinant, dividing back would require a horizontal blowup identity as well. In this specific deformation from an initially genuinely nonalgebraic flux, [the separate comparison theorem](twisted-comparison-without-coprimality.md) proves vertical vanishing by transporting every nonzero Seiberg–Witten basic class back to the original surface. Thus the total ordinary series equals the horizontal series at the comparison determinant, and the total and twisted blowup identities suffice. This vanishing is a special property of the transported flux, not a claim about every coprime algebraic determinant.

No claim here removes the period-dimension or full-monodromy hypothesis for arbitrary deformation types. In particular, this proof does not create variation on a locally constant period family.

## Source pin

The author sources were downloaded verbatim from the arXiv source endpoints on 2026-11-15. No author file was edited.

| Source | Archive SHA-256 | Retained file SHA-256 |
| --- | --- | --- |
| [Khelifa–Urbanik 2303.16179v2](source/ku-2303.16179v2/main.tex) | `4bfea6ebaf656771379a76eb7367b4389ca77eb5d39cd9dd4419021ead6bd220` | `c30fd1167e8700a1490793bae11466fa72fb66418340cb37f866b61989273ffd` |
| [Mason 2410.16974v2](source/mason-2410.16974v2/main.tex) | `306b7b8d13ba2b61012bb1e35c9362af16ec43b9afb7cb53399e605e04c3efb3` | `cf2935a581a7ea01ca93790abcab068ecc9996c4f0f2b21432b97630435e8c76` |

The later published Mason paper is [Annali di Matematica 205 (2026), 739–748](https://doi.org/10.1007/s10231-025-01621-9), published online 2025-10-29. Its theorem numbering differs from the retained arXiv version; the two sources are distinguished above.
