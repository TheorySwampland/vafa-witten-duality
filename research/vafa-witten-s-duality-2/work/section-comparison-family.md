# An integral-fiber comparison surface for every $E(n)$

Date: 2026-11-15. Status: complete construction and proof, awaiting independent review. This supplies the algebraic class needed for the all-$n$ determinant comparison. Its nondivisibility proof uses Riemann–Roch and does not require a Mordell–Weil lattice theorem.

## Construction

Fix $n\ge3$. Let $k$ be the smallest positive odd integer with $k\ge n/4$, and put

$$
j=4k-n,\qquad d=4n-2j.
$$

Then

$$
0\le j\le7,\qquad j\le2n,\qquad j<3n,\qquad k<n,\qquad d\ge6.
\tag{1}
$$

For $n=3,4$, the pairs $(k,j)$ are $(1,1),(1,0)$. For $n\ge5$, the bounds follow from $j\le7<2n$; in particular $d\ge4n-14\ge6$. The strict inequality $j<3n$ is equivalent to $k<n$.

Let $R(t)$ be a general polynomial of degree exactly $d$, and set

$$
f(t)=2+t^{2j}R(t),\qquad
g(t)=t^{2j}-R(t).
\tag{2}
$$

Consider the Weierstrass equation

$$
y^2=x^3+f(t)x+g(t).
\tag{3}
$$

Its standard compactification with Weierstrass line bundle $\mathcal O_{\mathbb P^1}(n)$ is a smooth sectioned $E(n)$, all of whose singular fibers are integral nodal curves. A proof of this assertion, including the genericity statement, follows below.

The rational point

$$
P(t)=\left(t^{-2j},\,t^{-3j}+t^j\right)
\tag{4}
$$

is a section. When $j=0$, formula (4) means the constant point $(1,2)$. Direct substitution gives

$$
y^2-x^3=2t^{-2j}+t^{2j}
=f(t)t^{-2j}+g(t).
$$

If $B$ is the zero section and $F$ is the fiber class, then

$$
P\cdot B=j.
\tag{5}
$$

Consequently the integral algebraic class

$$
a=P-B-(n+j)F
\tag{6}
$$

satisfies

$$
\boxed{
a\cdot B=a\cdot F=0,\qquad
a^2=-2(n+j)=-8k,\qquad
a\bmod2\ne0.
}
\tag{7}
$$

Here $k$ is odd, as needed in both determinant comparisons.

## Generic nodality

It is enough to prove that the discriminant polynomial

$$
\Delta_R(t)=4f(t)^3+27g(t)^2
\tag{8}
$$

has $12n$ distinct finite zeros. The harmless factor $-16$ in the usual discriminant convention is omitted.

Introduce independent variables $s,r$ and write

$$
D(s,r)=4(2+sr)^3+27(s-r)^2.
$$

Thus $\Delta_R(t)=D(t^{2j},R(t))$. Put $U=2+sr$ and $V=s-r$. Then

$$
D_r=12sU^2-54V.
$$

At a simultaneous solution of $D=D_r=0$, one has

$$
V=\frac29sU^2,\qquad
0=4U^3\left(1+\frac{s^2U}{3}\right).
$$

The case $s=0$ gives no solution. The case $U=0$ gives $V=0$, hence

$$
s^2=-2,\qquad r=s.
$$

In the remaining case $U=-3/s^2$, substitution gives

$$
(s^2+1)^2=0,\qquad r=-s.
$$

Therefore the complete list is

$$
D=D_r=0
\quad\Longleftrightarrow\quad
\begin{cases}
s^2=-2,\ r=s,\\
\text{or}\\
s^2=-1,\ r=-s.
\end{cases}
\tag{9}
$$

For $j=0$, one has $s=1$, so neither alternative occurs. For $j>0$, the exceptional $t$ form a finite set. Impose the open conditions that $R(t)$ avoid the corresponding value in (9) at each of those finitely many points. These conditions are simultaneously nonempty: each forbids one affine hyperplane in the coefficient space.

On this open coefficient set, every zero of $\Delta_R$ satisfies $D_r\ne0$. At a fixed $t$, the two jets $R(t)$ and $R'(t)$ vary independently because $d\ge1$. The equations

$$
\Delta_R(t)=0,\qquad
\frac{d}{dt}\Delta_R(t)=0
$$

are independent in these jets: their Jacobian is triangular with nonzero diagonal entries $D_r,D_r$. Thus the incidence of a multiple zero has codimension two in the product of the coefficient space with $\mathbb A^1_t$. Its image has dimension at most one less than the coefficient space. Removing its closure leaves a nonempty open set on which all finite zeros are simple.

If $\rho\ne0$ is the leading coefficient of $R$, then $f$ has degree $4n$ with leading coefficient $\rho$, while

$$
\deg g\le\max(2j,4n-2j)<6n.
$$

Hence $\Delta_R$ has degree $12n$ with leading coefficient $4\rho^3$. In the coordinate $u=1/t$ at infinity, the Weierstrass coefficients satisfy

$$
f_\infty(u)=u^{4n}f(1/u),\quad f_\infty(0)=\rho,
\qquad
g_\infty(u)=u^{6n}g(1/u),\quad g_\infty(0)=0.
$$

The fiber at infinity has nonzero discriminant $4\rho^3$. Every singular finite fiber has discriminant order one, and is therefore a nodal irreducible cubic; the total Weierstrass surface is smooth there. The section excludes multiple fibers. The displayed line bundle has degree $n$, giving $\chi(\mathcal O_X)=n$ and $K_X=(n-2)F$.

## Section intersection

For $j>0$, the only finite pole of the coordinates in (4) is at $t=0$. The standard local parameter at the zero section is

$$
z=-\frac xy
=-\frac{t^j}{1+t^{4j}},
$$

which has order exactly $j$. This proves the finite contribution $P\cdot B=j$. At every other finite point the section has finite coordinates, so it does not meet $B$.

At infinity, in the minimal coordinates,

$$
x_\infty=u^{2n+2j},\qquad
y_\infty=u^{3n+3j}+u^{3n-j}.
$$

All exponents are positive by (1). Thus $P$ meets the smooth fiber at infinity at $(0,0)$, while $B$ is the point at infinity of that cubic. There is no further intersection. The same conclusion holds for $j=0$, where $x_\infty=u^{2n}$ and $y_\infty=2u^{3n}$. This proves (5).

The section self-intersections are $P^2=B^2=-n$, and $PF=BF=1$. Applying these to (6) proves the orthogonality and norm identities in (7).

## Nonzero reduction modulo two

Suppose for contradiction that $a=2v$ in integral cohomology. Since $a$ is of type $(1,1)$, so is the integral class $v$. The integral Lefschetz $(1,1)$ theorem therefore represents $v$ by a line bundle. From (7),

$$
vB=vF=0,\qquad v^2=-2k,\qquad vK_X=0.
$$

Every effective divisor of fiber degree zero is vertical. Since all fibers are integral, its numerical class is a nonnegative multiple of $F$.

In particular, $v$ cannot be effective: otherwise $v=\ell F$ numerically, and $vB=0$ would give $\ell=0$, contrary to $v^2<0$. Likewise $K_X-v$ cannot be effective: it too has fiber degree zero, and its being a multiple of $F$ would force $v$ to be a multiple of $F$, again impossible. Thus

$$
h^0(\mathcal O_X(v))=h^2(\mathcal O_X(v))=0.
$$

Riemann–Roch, however, gives

$$
\chi(\mathcal O_X(v))
=n+\frac12v(v-K_X)
=n-k>0.
$$

This contradicts $\chi=-h^1\le0$. Therefore $a\bmod2\ne0$.

The Gram matrix of $\langle B,F\rangle$ has determinant $-1$. Its integral orthogonal complement consequently splits off in $H^2(X,\mathbb Z)$. More directly, if $a\bmod2$ lay in the span of $B,F\bmod2$, pairing first with $F$ and then with $B$ would force both coefficients to be zero. Hence the nonzero class $a\bmod2$ lies outside the algebraic fiber-section plane modulo two. After transport to a very general member with $\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF$, it defines a nontrivial Brauer class.

For comparison with the usual height language, the absence of reducible fibers makes the section height $-a^2=2(n+j)=8k<8n$, by [Shioda, *On the Mordell–Weil lattices*, Theorem 8.6](https://rikkyo.repo.nii.ac.jp/record/10027/files/AA00610867_39-02_05.pdf). This is consistent with the elementary proof above, but is not used to establish nondivisibility.
