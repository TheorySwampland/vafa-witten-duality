# Multiple-fiber Seiberg–Witten polynomial

Date: 2026-11-15. Status: exact vertical evaluation from primary Seiberg–Witten and vertical-VW formulas, awaiting independent review. Horizontal and nonalgebraic twisted sectors are not evaluated here.

## Geometric convention

Let $X$ be a smooth projective minimal simply connected elliptic surface over $\mathbb P^1$, of holomorphic Euler characteristic $n\ge3$, with two multiple fibers of coprime multiplicities $p,q$. A multiplicity equal to one allows the corresponding ordinary-fiber case. Write $F$ for a general fiber and $F_p,F_q$ for the reduced multiple fibers. Then

$$
F=pF_p=qF_q,
\qquad
f=\frac{F}{pq},
\qquad F_p=qf,\quad F_q=pf.
\tag{1}
$$

The class $f$ is integral and primitive. The canonical class is

$$
\boxed{K_X=(npq-p-q)f.}
\tag{2}
$$

The primitive statement, rather than only the rational canonical-bundle formula, is supplied by [Brussee, Corollary 38 and its proof](source/brussee-alg-geom-9503004v2/README.md). That proof writes the canonical class as $((p_g+1)pq-p-q)/\gcd(p,q)$ times the primitive fiber-ray generator. Here $p_g=n-1$ and $\gcd(p,q)=1$.

These statements concern the primitive cohomology class. A holomorphic section does not exist when $pq>1$, since it would have intersection one with the divisible generic-fiber class $F$. No Picard-rank or minimal-multisection assumption is made below.

## Divisor-form polynomial

Use the divisor convention for Seiberg–Witten invariants in the vertical VW formula, so that $\operatorname{SW}(0)=1$. [Friedman–Morgan, Proposition 4.4](source/friedman-morgan-alg-geom-9509007v1/README.md), or [Brussee, Proposition 39](source/brussee-alg-geom-9503004v2/README.md), gives

$$
\operatorname{SW}\bigl(dF+aF_p+bF_q\bigr)
=(-1)^d\binom{n-2}{d},
\quad 0\le a<p,\quad0\le b<q.
\tag{3}
$$

Only $0\le d\le n-2$ contributes. Equivalently, the complete divisor-class generating polynomial is

$$
\begin{aligned}
S_{n;p,q}(z)
&:=\sum_{j\in\mathbb Z}\operatorname{SW}(jf)z^j\\
&=(1-z^{pq})^{n-2}
\left(\sum_{a=0}^{p-1}z^{aq}\right)
\left(\sum_{b=0}^{q-1}z^{bp}\right)\\
&=\boxed{\frac{(1-z^{pq})^n}{(1-z^p)(1-z^q)}}.
\end{aligned}
\tag{4}
$$

The last expression is interpreted as the polynomial on the preceding line, including at roots where numerator and denominator vanish. All basic divisor classes lie on the fiber ray; this is part of the elliptic-surface calculation. Their pairwise intersections and $K_X^2$ are zero.

Formula (4) includes possible zero coefficients inside its support interval. It is not valid to replace it by the assertion that every integer multiple between $0$ and $K_X$ is basic. Its degree is $npq-p-q$, its constant term is one, and its top coefficient is $(-1)^{n-2}=(-1)^n$, agreeing with the canonical-class sign.

The divisor convention can also be read directly in [Kool, *Stable pair invariants of surfaces and Seiberg–Witten invariants*, Corollary 1.2 and Proposition B.2](https://arxiv.org/html/1303.5340v3): the Poincaré divisor invariant equals the SW invariant, and Proposition B.2 sums (3) over multiple-fiber decompositions.

## Rank-two vertical function

Write $2U_c=I_c+V_c$ as in [the explicit-formula note](explicit-formula.md). The proved vertical formula reduces to

$$
V_c=(-1)^n2^{-n}\eta(2\tau)^{-12n}
\sum_{j\in\mathbb Z}\mathbf1_{c\equiv jf\ (2)}\operatorname{SW}(jf).
\tag{5}
$$

Since $f$ is primitive, it is nonzero modulo two. For $c\equiv kf\pmod2$, the remaining sum is

$$
\frac{S_{n;p,q}(1)+(-1)^kS_{n;p,q}(-1)}2.
$$

The polynomial form in (4) gives $S_{n;p,q}(1)=0$ for $n\ge3$. If $p,q$ are odd, each geometric sum at $-1$ is one, so $S_{n;p,q}(-1)=2^{n-2}$. If $pq$ is even, the factor $(1-z^{pq})^{n-2}$ vanishes at $-1$, so $S_{n;p,q}(-1)=0$.

Therefore

$$
\boxed{
V_c(\tau)=
\begin{cases}
\displaystyle\frac{(-1)^{n+k}}8\eta(2\tau)^{-12n},
&p,q\text{ odd},\quad c\equiv kf\pmod2,\\[3pt]
0,&p,q\text{ odd},\quad c\bmod2\notin\langle f\rangle,\\[3pt]
0,&pq\text{ even},\quad\text{every }c.
\end{cases}}
\tag{6}
$$

In particular, an even multiple-fiber multiplicity makes the complete rank-two vertical series vanish for every determinant. This cancellation concerns the virtual contribution and does not assert that the corresponding fixed loci are empty.

## Every prime rank

The same finite Fourier argument evaluates the vertical branch at every prime $r$. Let $\zeta=e^{2\pi i/r}$. The coefficient for $c\equiv kf\pmod r$ is

$$
P_{n;p,q;r}(k)=\frac1r\sum_{a=0}^{r-1}\zeta^{-ak}
\prod_{i=1}^{r-1}S_{n;p,q}(\zeta^{ai}).
$$

If $r\nmid pq$, multiplication by $p,q,pq$ permutes the nonzero residue classes, so for $a\ne0$

$$
\prod_{i=1}^{r-1}S_{n;p,q}(\zeta^{ai})
=\frac{r^n}{r^2}=r^{n-2}.
$$

The $a=0$ term vanishes. If $r\mid pq$, the polynomial expression in (4) instead gives $S_{n;p,q}(\zeta^a)=0$ for every $a$, so every coefficient vanishes. Using the normalization $A_r=(-1)^{r-1}r^{-1}\eta(r\tau)^{-12}$, this proves

$$
\boxed{
V_c(\tau)=
\begin{cases}
\displaystyle\frac{(-1)^{(r-1)n}}{r^3}
\bigl(r\mathbf1_{k=0}-1\bigr)\eta(r\tau)^{-12n},
&r\nmid pq,\quad c\equiv kf\pmod r,\\[3pt]
0,&r\nmid pq,\quad c\bmod r\notin\langle f\rangle,\\[3pt]
0,&r\mid pq,\quad\text{every }c.
\end{cases}}
\tag{7}
$$

This is an actual analytic function on the upper half-plane: the eta product converges there and has no zero. It is only the vertical component of the SU invariant.

## Multisection distinction

Let

$$
\delta=\gcd\{D f:D\in\operatorname{NS}(X)\}>0,
\qquad \lambda=pq\,\delta.
$$

Then $\lambda$ is the positive generator of the algebraic fiber degrees $DF$. It is also the smallest degree of an irreducible multisection. Indeed, choose a divisor class $D$ with $DF=\lambda$. Since $K_XF=F^2=0$,

$$
\chi(\mathcal O_X(D+tF))=\chi(\mathcal O_X(D))+t\lambda,
$$

and $h^2(\mathcal O_X(D+tF))=0$ because $K_X-D-tF$ has negative fiber degree. For large $t$, the class has an effective representative. Each of its horizontal components has degree a positive multiple of $\lambda$, so there is exactly one such component, with degree $\lambda$ and multiplicity one; the rest is vertical.

Primitivity of $f$ in the full unimodular cohomology lattice does not establish $\delta=1$ in the Néron–Severi lattice. Thus a fiber-coprime sheaf theorem must use the actual multisection degree $\lambda$, rather than replacing it by $pq$ without an additional geometric argument. In rank two, odd $p,q$ are necessary but are not, from the topological data alone, sufficient to verify the coprimality of the multisection degree. No claim about the possible values of $\delta$ is needed for (6) or (7).

The vertical calculation requires neither a section, nodal singular fibers, nor a minimal multisection of degree $pq$. A theorem evaluating the horizontal or twisted sectors on these multiple-fiber surfaces is still a separate input.
