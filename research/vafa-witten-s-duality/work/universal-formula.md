# Universal-function route

Date: 2026-11-15. Status: archived exploratory byproduct from the supplied references, without independent review. Owner has selected the literal statement, disproved by the [K3 counterexample](k3-flux.md), as this unit's scope; that result awaits independent review. This note concerns the corrected normalized Vafa–Witten theory and is retained for a possible future unit, with no active continuation here.

## Result

The proven symmetry and blow-up identities do not determine the rank-three vertical contribution, even as a formal series. Their rank-three solution has one arbitrary formal function. This freedom affects an actual permitted surface and determinant: a very general quintic surface with rank three and first Chern class zero. It cannot be removed by computing finitely many coefficients, and the identities alone cannot imply cusp convergence.

There is also a useful positive consequence: on that same quintic, the rank-three vertical contributions for first Chern classes congruent to the hyperplane class or twice the hyperplane class are determined by the proven identities. This is a statement about the vertical contribution, not the full S-duality identity.

## Source

* [Arbesfeld–Kool–Laarakker, supplied v1 source](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), lines 369–384: partition-function normalization, horizontal/vertical decomposition in prime rank, and semistable definition.
* The same source, lines 420–437: vertical universality and the known function $A$; lines 428–429 explicitly retain validity for strictly semistable objects.
* The same source, lines 564–601: Theorem 1.6, rank-two determination, and the stated higher-rank deficiency.
* The same source, lines 804–834: normalization of the universal functions and their determination by sufficient toric evaluations.
* [van Bree–Gholampour–Jiang–Kool, supplied v2 source](../input/arxiv-2308.02288v2/source/main.tex), lines 1369–1391: the deformation comparison requires coprimality and a surjective Noether–Lefschetz variation map; lines 1398–1436: horizontal universality remains conjectural and the displayed S-duality checks assume closed universal formulas.
* The same source, lines 192 and 1506: minimal general-type surfaces have basic classes $0,K$ with invariants $1,(-1)^\chi$ in the convention used here.

A targeted search on 2026-11-15 returned [the authors’ arXiv record for the 2026 wall-crossing paper](https://arxiv.org/abs/2602.07898), whose abstract also identifies the rank-two result as the vertical formula. No newer general solution was identified by that search; this is not evidence that none exists.

## Proven reduction

Write $\chi=\chi(\mathcal O_X)$ and let $Z^{(1^r)}$ denote the vertical branch in the convention of Arbesfeld–Kool–Laarakker. Its contribution to their SU partition function has the additional factor $1/r$ because $b_1=0$.

Their theorem gives

\[
\frac{Z^{(1^r)}}{(y^{1/2}-y^{-1/2})^\chi}
=A^\chi B^{K^2}
\sum_{a_1,\ldots,a_{r-1}}
\delta_{c_1,\sum_i ia_i}
\prod_i\operatorname{SW}(a_i)
\prod_{i\le j}C_{ij}^{a_i a_j}.
\]

Here $\delta$ means equality modulo $rH^2(X,\mathbb Z)$. Define

\[
C_I=B\prod_{i\le j\in I}C_{ij},\qquad
F_\ell=\frac{\Theta_{A_{r-1}^{\vee},\ell}}{\eta^r}.
\]

The proven relations are

\[
C_{ij}=C_{r-j,r-i},\qquad
\sum_{I\subset\{1,\ldots,r-1\}}
e^{2\pi i\ell\sum_{i\in I}i/r}C_I^{-1}=F_\ell.
\]

The known function is

\[
A=\frac{(-1)^{r-1}}
{\phi_{-2,1}(q^r,y^r)^{1/2}\Delta(q^r)^{1/2}}.
\]

In the cohomological specialization,

\[
\mathcal A_r:=\lim_{y\to1}(y^{1/2}-y^{-1/2})A
=\frac{(-1)^{r-1}}{r\eta(r\tau)^{12}}.
\]

The limit follows directly from $y^{r/2}-y^{-r/2}\sim r(y^{1/2}-y^{-1/2})$ and the infinite-product definition of $\phi_{-2,1}$.

## Rank-three freedom

Set $r=3$, $C=C_{11}=C_{22}$, and $D=C_{12}$. Introduce

\[
u=B^{-1},\qquad w=(BC)^{-1},\qquad v=(BC^2D)^{-1}.
\]

The four subsets give $(u,w,w,v)$. Since $1+\zeta_3+\zeta_3^2=0$,

\[
F_0=u+2w+v,\qquad F_1=F_2=u-w+v.
\]

Consequently

\[
w=\frac{F_0-F_1}{3},\qquad
u+v=s:=\frac{F_0+2F_1}{3}.
\]

Conversely, choose any admissible formal $u$, set $v=s-u$, and define

\[
B=\frac1u,\qquad C=\frac u w,\qquad
D=\frac{w^2}{u(s-u)}.
\]

These expressions satisfy every rank-three symmetry and blow-up relation. This is an explicit free-function parametrization, rather than only a count of equations.

For the remainder of this section take $y=1$. The source normalization is

\[
B=q^{1/8}(1+O(q)),\quad
C=\frac13q^{-1/3}(1+O(q)),\quad
D=\frac43q^{-1/3}(1+O(q)).
\]

Thus

\[
u=q^{-1/8}(1+O(q)),\quad
w=3q^{5/24}(1+O(q)),\quad
v=\frac{27}{4}q^{7/8}(1+O(q)).
\]

The $A_2^{\vee}/A_2$ coset decomposition gives

\[
s=\frac{\Theta_{A_2,0}}{\eta^3},\qquad
w=\frac{\Theta_{A_2,1}}{\eta^3}.
\]

For example, $s=q^{-1/8}(1+9q+O(q^2))$, so the required leading term of $v$ forces

\[
u=q^{-1/8}\left(1+\frac94q+O(q^2)\right).
\]

All coefficients starting at $q^2$ in this last parenthesis remain free under these relations alone. An explicit family is

\[
u=q^{-1/8}\left(1+\frac94q+q^2h(q)\right),
\qquad h(q)\in\mathbb Q[[q]].
\]

Every such choice produces universal-function candidates with the prescribed leading normalization. Taking $h(q)=\sum_{n\ge0}n!q^n$ gives zero radius of convergence for the normalized $u$. The resulting normalized $B$ cannot be convergent, since its analytic inverse would then make the normalized $u$ convergent. The geometric universal functions are not asserted to equal this divergent example; the example proves only that these functional identities and normalizations cannot establish convergence.

Likewise, starting the change at arbitrarily high degree preserves any prescribed finite coefficient check. More localization coefficients are useful evidence but do not eliminate the logical freedom.

## Quintic detection

Take a very general smooth quintic $X\subset\mathbb P^3$ with hyperplane class $H$. It has

\[
H_1(X,\mathbb Z)=0,\quad
\operatorname{Pic}(X)=\mathbb ZH,\quad
K=H,\quad K^2=5,\quad \chi=5.
\]

The first equality follows from the Lefschetz hyperplane theorem, the Picard statement from Noether–Lefschetz, and the numerical identities from adjunction and the hypersurface exact sequence. The Picard and Hodge calculations are also recorded in [Mestrano–Simpson, §5](https://math.univ-cotedazur.fr/u/carlos/preprints/ObstructedBundles.pdf). The source basic-class theorem gives $\operatorname{SW}(0)=1$ and $\operatorname{SW}(K)=-1$; alternatively, in the Picard-rank-one situation $a^2=aK$ already restricts $a$ to $0,K$.

For rank three, the four tuples are $(0,0),(K,0),(0,K),(K,K)$, with determinant residues $0,K,2K,0$ respectively. Substitution into vertical universality gives the following cohomological branch:

\[
Z_{X,0}^{(1^3)}=\mathcal A_3^5(u^{-5}+v^{-5}),
\]

\[
Z_{X,H}^{(1^3)}=Z_{X,2H}^{(1^3)}=-\mathcal A_3^5w^{-5}.
\]

The zero-determinant expression depends on the free function: a first-order change $u\mapsto u+\varepsilon h$, $v\mapsto v-\varepsilon h$ changes its parenthesis by

\[
5\varepsilon h\,(v^{-6}-u^{-6})+O(\varepsilon^2),
\]

which is nonzero because $u$ and $v$ have different leading powers. Thus the rank-three deficiency affects a genuine sector of the target, including its generalized semistable prescription.

By contrast, the two nonzero determinant residues are already determined as

\[
Z_{X,H}^{(1^3)}=Z_{X,2H}^{(1^3)}
=-\left(\frac1{3\eta(3\tau)^{12}}\right)^5
\left(\frac{\eta(\tau)^3}{\Theta_{A_2,1}(\tau)}\right)^5.
\]

This expression converges near the cusp and is meromorphic on the upper half-plane because eta has no zero there and theta is holomorphic. It gives only the vertical branch; dividing by three gives its contribution to the source’s SU partition function. No claim about the unknown horizontal branch follows.

## Rank growth and blind seed

For odd $r=2m+1$, the reversal symmetry leaves $m(m+1)$ independent $C_{ij}$, in addition to $B$. There are at most $m+1$ distinct blow-up equations, indexed by $\ell=0,\ldots,m$. The nominal deficiency is therefore $m^2=(r-1)^2/4$, reproducing the paper’s deficits one and four in ranks three and five. This is a parameter count, not a proof of formal smoothness or independence for every rank; rank three above has an actual parametrization.

K3 surfaces have $K=0$ and only the zero basic class, so their vertical formula sees $A$ alone. Blow-up identities determine the appropriate finite sums of $C_I^{-1}$ introduced by exceptional divisors; they do not separate the rank-three $u$ and $v$. Consequently, adding the known K3 result and repeated use of the already-proven blow-up relation cannot by itself determine the missing rank-three series on a minimal general-type surface.

## Archived future-unit route

The most specific additional input in rank three would be a closed evaluation, or a new independent functional equation, for $u=B^{-1}$ (equivalently $uv$). The toric/framed-sheaf formula gives a geometric definition and an algorithm for its coefficients, but the relations extracted so far leave it free. A useful new identity must see information beyond the existing stable/co-stable symmetry and blow-up sum.

Even determining every vertical function would not prove the corrected proposition in a future unit. The horizontal virtual-Euler formula, its extension through semistability, the treatment of twisted sectors beyond the coprime deformation-comparison theorem, and the analytic S-transformation would still require proof. These are distinct gaps and should not be hidden by a successful rank-two vertical calculation or by formal substitution of $-1/\tau$ into a series.
