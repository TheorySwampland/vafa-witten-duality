# Blowup invariance of the Noether–Lefschetz criterion

Date: 2026-11-15. Status: new deformation-theoretic deduction, awaiting independent review. This identifies a precise limit of the blowup route to the PGL–SL comparison; it is not a counterexample to Vafa–Witten duality.

## Statement

Let $\pi:Y\to X$ be the blowup of a smooth complex projective surface at a point, with exceptional curve $E$. Under the natural identifications

$$
H^2(Y,\mathcal O_Y)=H^2(X,\mathcal O_X),\qquad
H^{1,1}(Y)=\pi^*H^{1,1}(X)\oplus\mathbb C[E],
$$

the infinitesimal Noether–Lefschetz map for $\beta_Y=\pi^*\beta_X+t[E]$ factors as

$$
\boxed{
H^1(Y,T_Y)\xrightarrow{\rho}H^1(X,T_X)
\xrightarrow{\beta_X\cup-}H^2(X,\mathcal O_X),
}
\tag{1}
$$

where the second arrow includes contraction and $\rho$ is surjective. The coefficient $t$ has no effect. Consequently

$$
\max_{\beta_Y\in H^{1,1}(Y)}\operatorname{rank}(\beta_Y\cup-)
=\max_{\beta_X\in H^{1,1}(X)}\operatorname{rank}(\beta_X\cup-).
\tag{2}
$$

The same statement holds for a specified deformation family and its family of point blowups: point-motion directions contribute zero to the period derivative. More strongly, every sufficiently small deformation of $Y$ is obtained from a deformation of $X$ together with a moving point. Thus allowing arbitrary deformations of the blowup cannot create a Noether–Lefschetz direction absent from the corresponding base deformation.

These statements iterate through any finite sequence of point blowups, including infinitely near points.

## Tangent sequence

The differential of $\pi$ gives an exact sequence

$$
0\longrightarrow T_Y\longrightarrow\pi^*T_X
\longrightarrow i_*\mathcal O_E(1)\longrightarrow0.
\tag{3}
$$

This can be checked on a blowup chart $x=u$, $y=uv$: the differential matrix is

$$
\begin{pmatrix}1&0\\v&u\end{pmatrix},
$$

so its cokernel is a line on $u=0$. On $E=\mathbb P(T_{X,p})$ the quotient is the tautological quotient of $T_{X,p}\otimes\mathcal O_E$, hence $\mathcal O_E(1)$.

Since $R\pi_*\mathcal O_Y=\mathcal O_X$ and $H^1(E,\mathcal O_E(1))=0$, the cohomology sequence is

$$
H^0(X,T_X)\longrightarrow T_{X,p}
\longrightarrow H^1(Y,T_Y)
\xrightarrow{\rho}H^1(X,T_X)\longrightarrow0.
\tag{4}
$$

The middle kernel consists of motion of the blown-up point, modulo motion induced by infinitesimal automorphisms of $X$. In particular, an increase in the dimension of the deformation space caused by blowups does not imply an increase in period variation.

## All small deformations

The exceptional curve has normal bundle $N_{E/Y}=\mathcal O_{\mathbb P^1}(-1)$, with both $H^0(N_{E/Y})=0$ and $H^1(N_{E/Y})=0$. Its embedded deformation is therefore unique and unobstructed relative to deformations of the ambient surface. It persists as a relative $(-1)$-curve after shrinking the deformation base. Relative contraction recovers a smooth family of surfaces and a section; the original family is its blowup.

The analytic relative-contraction assertion is the conclusion of [Fujiki–Nakano, *Supplement to “On the Inverse of Monoidal Transformation”*, §3, pp. 643–644](https://www.jstage.jst.go.jp/article/kyotoms1969/7/3/7_3_637/_pdf/-char/ja). Their theorem applies to a small deformation of an exceptional projective-space bundle with normal degree minus one. An equivalent completeness formulation is recorded in [Déserti–Grivaux, Proposition 5.3](https://jgrivaux.perso.math.cnrs.fr/articles/automorphisms.pdf). This is a theorem for the blown-up deformation, not an assumption that an arbitrarily selected family already carries the exceptional divisor globally.

For a projective family, the contracted fibers are projective. Locally one can also descend a relative ample class: if $A$ is relatively ample on the blowup family and $a=A\cdot E$, then $A+aE$ has degree zero on the exceptional fiber and descends; its descent is ample on the base fiber, and remains so after shrinking. Thus the period comparison is compatible with the smooth projective families needed in the PGL–SL theorem.

For an iterated blowup, contract the last exceptional curve first and repeat. This avoids assuming that every total transform in an infinitely near configuration stays an irreducible $(-1)$-curve.

## Period factorization

On a simply connected small deformation base, the integral cohomology local system splits orthogonally as

$$
R^2f_{Y*}\mathbb Z\cong R^2f_{X*}\mathbb Z\oplus\mathbb Z[E].
\tag{5}
$$

The second summand is flat and of Hodge type $(1,1)$ everywhere, since it is the class of the relative exceptional divisor. The Hodge filtration on the first summand is the pullback of the base surface's filtration. The Gauss–Manin derivative of $\pi^*\beta_X+t[E]$, projected to $H^{0,2}$, is therefore exactly the derivative of $\beta_X$ in the contracted family. This proves (1), both for actual smooth families and for first-order deformations, and (4) proves (2).

In particular, the surjectivity assumption in [van Bree–Gholampour–Jiang–Kool, §5.1, equation `eq:local-criterion`](../input/arxiv-2308.02288v2/source/main.tex) is preserved by point blowups. Exceptional classes cannot be used as new choices of $\beta$ to repair failure of that assumption; their entire contribution to the map is zero.

## The flux obstruction also descends

For each fiber,

$$
\operatorname{NS}(Y)=\pi^*\operatorname{NS}(X)\oplus\mathbb Z[E],
\qquad
H^2(Y,\mathbb Z)=\pi^*H^2(X,\mathbb Z)\oplus\mathbb Z[E].
$$

Hence, for any $r>1$, $w\in H^2(X,\mathbb Z/r)$ and $k\in\mathbb Z/r$,

$$
\boxed{\pi^*w+k[E]\text{ is algebraic on }Y
\quad\Longleftrightarrow\quad w\text{ is algebraic on }X.}
\tag{6}
$$

This equivalence holds along the small families in the preceding section, with the compatible local-system marking. Arbitrarily large integral representatives upstairs do not change it: every lift is $\pi^*(\xi+r\gamma)+(k+rj)E$, whose $(0,2)$ component is the same as that of $\xi+r\gamma$ downstairs.

If the weight-two Hodge structure of $X$ is locally constant in its deformation component, a nonalgebraic flux stays nonalgebraic throughout every such small family, on $X$ and on every iterated blowup. This applies in particular when the base surface is locally rigid. The note does not assert a particular rigid example satisfying all of the task's integral-homology hypotheses; the obstruction theorem itself needs no such example.

## Consequence for the research route

The exceptional determinant trick still solves the numerical coprimality condition. With $\widehat H=rL\pi^*H-E$ and exceptional flux one,

$$
(\pi^*w+E)\widehat H\equiv1\pmod r.
$$

However, this does not supply the independent Noether–Lefschetz submersion used to make the Brauer class vanish. Blowup can make a flux polarization-coprime while leaving its entire obstruction to algebraic deformation unchanged. A universal removal of that hypothesis must therefore use additional variation already present in the minimal surface, a comparison not requiring Brauer-trivial specialization, or a different geometric construction. It cannot follow solely from adding exceptional classes or moving their centers.
