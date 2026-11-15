# Universal-pencil incidence for the minimal horizontal charge

Date: 2026-11-15. Status: an exact localized-Euler packaging and a regular-locus collision formula; awaiting independent review. The resulting integral has not been evaluated. This continues [the minimal-charge Fulton route](horizontal-fulton-route.md), without replacing its horizontal obstruction theory by the standard Quot theory.

Continuation: [the refined framing argument](framing-genus.md) proves that the total integral is zero at every prime rank in the stated minimal-charge problem. The formulas below describe its geometric localization; they do not assert that every localized term separately vanishes. Its former rank-three numerical target is complete.

## Global localized integral

Work on $X=E(3)$ and at charge $(r,0,r)$, with $r\ge3$. Put

$$
P=\operatorname{Quot}_X^r(G),\quad
m=\operatorname{rk}G,\quad
v=rm,\quad N=r^2,\quad
v_h=v-N+2,
$$

and retain

$$
\mathcal A=V\otimes V_{-K}^\vee,\qquad
\Gamma=c(T_{\mathrm{std}})^{-1}c_F(P),\qquad
\alpha=c_{v_h}(T_h).
$$

The standard term in the three-term comparison vanishes. Therefore

$$
e_h^{\mathrm{vir}}(P)
=\int_P\alpha\cap
\left(c_{N-1}(\mathcal A)\Gamma_{v+1}
+c_N(\mathcal A)\Gamma_{v+2}\right).
\tag{1}
$$

Let $\mathbb P^1_{\mathrm{pen}}=\mathbb P(H^0(K_X))$ parametrize canonical sections up to scale, with $h=c_1(\mathcal O_{\mathrm{pen}}(1))$. On

$$
B=P\times\mathbb P^1_{\mathrm{pen}}
$$

the universal canonical section acts on the universal quotient and defines

$$
\sigma\in H^0\bigl(B,\mathcal A\boxtimes\mathcal O_{\mathrm{pen}}(1)\bigr).
$$

Its zero scheme is precisely

$$
Z=\left\{(Q,[\theta]):\theta Q=0\right\}.
\tag{2}
$$

Thus $Z$ is the relative length-$r$ Quot scheme of the universal canonical fiber, including quotients on singular fibers. This is a scheme-theoretic zero condition, not merely a condition on the set-theoretic support of $Q$.

Define the homogeneous cycle

$$
\Lambda=\Gamma_{v+1}\times[\mathbb P^1_{\mathrm{pen}}]
+h\cap\bigl(\Gamma_{v+2}\times[\mathbb P^1_{\mathrm{pen}}]\bigr)
\in A_{v+2}(B).
$$

Since $h^2=0$,

$$
c_N(\mathcal A\boxtimes\mathcal O(1))
=c_N(\mathcal A)+h\,c_{N-1}(\mathcal A).
$$

Projection along the pencil now packages (1) as

$$
\boxed{
e_h^{\mathrm{vir}}(P)
=\int_Z
c_N(\mathcal A\boxtimes\mathcal O(1),\sigma)
\cap\bigl(\alpha\,\Lambda\bigr).
}
\tag{3}
$$

Here $c_N(-,\sigma)$ is the localized top Chern operation, whose pushforward is ordinary cap product with $c_N(-)$. Formula (3) is valid without regularity of the section or smoothness of $P$ or $Z$. It gives a specified localized class on the single-fiber incidence, strengthening the earlier statement that the residual cycle merely has a representative with that support.

The coefficient of $h\Gamma_{v+2}$ in $\Lambda$ is one. Replacing $\Lambda$ by the Fulton class of the product without adjusting this coefficient would introduce the factor $c(T_{\mathbb P^1})=1+2h$ and change the answer.

## Universal normal line

The universal canonical divisor is a graph over the elliptic base, hence is isomorphic to $X$. Its normal line in $X\times\mathbb P^1_{\mathrm{pen}}$ is

$$
\left(K_X\boxtimes\mathcal O_{\mathrm{pen}}(1)\right)\big|_{\mathcal C}
\cong\mathcal O_{\mathbb P^1}(2)
$$

pulled back from the base. In particular, the relevant line is not globally trivial, even though each individual smooth fiber has trivial normal bundle.

On the incidence (2),

$$
\mathcal A\boxtimes\mathcal O_{\mathrm{pen}}(1)
=\operatorname{End}(V)\otimes\mathcal O_{\mathbb P^1}(2).
\tag{4}
$$

This factor of two determines the excess calculation below.

## Regular incidence

Restrict to smooth elliptic fibers and to the regular locus where the joint centralizer of the point-sheaf representation has dimension $r$. On a cyclic quotient let

$$
\mathcal C_Q=\pi_*\operatorname{End}(Q),\qquad
\mathcal E_Q=\operatorname{End}(V)/\mathcal C_Q.
$$

Their ranks are $r$ and $N-r$. The incidence is a regular embedding of codimension $r$ in the smooth ambient locus. The derivative of $\sigma$ identifies its normal bundle with

$$
\mathcal C_Q\otimes\mathcal O_{\mathbb P^1}(2)
\subset
\operatorname{End}(V)\otimes\mathcal O_{\mathbb P^1}(2).
$$

Thus the excess bundle is $\mathcal E_Q\otimes\mathcal O(2)$.

The standard surface-Quot obstruction bundle restricts to

$$
\operatorname{Ob}_{\mathrm{std}}
=\mathcal C_Q^\vee\otimes\mathcal O_{\mathbb P^1}(-1),
$$

by surface Serre duality and $K_X=F$. Hence on this regular open set the localized class in (3), before multiplying by $\alpha$, is

$$
c_{N-r}\bigl(\mathcal E_Q\otimes\mathcal O(2)\bigr)
\left[
c_{r-1}\bigl(\mathcal C_Q^\vee\otimes\mathcal O(-1)\bigr)
+h\,c_{r-2}\bigl(\mathcal C_Q^\vee\otimes\mathcal O(-1)\bigr)
\right]\cap[Z].
\tag{5}
$$

The rank-$r$ Chern-shift formula and $h^2=0$ simplify the bracket to

$$
\boxed{
c_{r-1}(\mathcal C_Q^\vee)-h\,c_{r-2}(\mathcal C_Q^\vee).
}
\tag{6}
$$

For example, the first shifted term contributes $-2h\,c_{r-2}(\mathcal C_Q^\vee)$, and the second contributes $+h\,c_{r-2}(\mathcal C_Q^\vee)$.

Equation (5) is an equality on this regular incidence open set. It is not yet an equality of its naive extension with the global localized class (3): nonregular quotients and singular elliptic fibers remain.

## Collision forest formula

The bracket (6) has a useful exact expression on the ordered-support space of the smooth curve family. Write the ordered points as $p_1,\ldots,p_r$, let $\Delta_{ij}$ be their relative coincidence divisor, and let $D=p_1+\cdots+p_r$ be the universal effective divisor. On cyclic quotients, $\mathcal C_Q=\pi_*\mathcal O_D$.

The successive divisor exact sequences give a filtration of $\pi_*\mathcal O_D$ with line quotients

$$
\mathcal O,\quad
\mathcal O(-\Delta_{12}),\quad
\mathcal O(-\Delta_{13}-\Delta_{23}),\quad\ldots,\quad
\mathcal O\!\left(-\sum_{j<r}\Delta_{jr}\right).
$$

Thus the formal Chern roots of its dual are

$$
0,\quad b_2=\Delta_{12},\quad
b_3=\Delta_{13}+\Delta_{23},\quad\ldots,\quad
b_r=\sum_{j<r}\Delta_{jr}.
$$

More generally, for $0\le k\le r-1$,

$$
\boxed{
c_k(\mathcal C_Q^\vee)
=\sum_{\substack{\mathcal P\text{ partition of }\{1,\ldots,r\}\\
|\mathcal P|=r-k}}
\left(\prod_{A\in\mathcal P}(|A|-1)!\right)[\Delta_{\mathcal P}].
}
\tag{7}
$$

Here $\Delta_{\mathcal P}$ requires equal support coordinates within each block, with no condition between distinct blocks. To prove (7), expand the elementary symmetric polynomial in $b_2,\ldots,b_r$. Each selected summand chooses an edge from a larger vertex to a smaller one. These graphs are increasing forests. A component on a fixed block $A$ has $(|A|-1)!$ such trees, and its transverse diagonal intersection is the block diagonal. No repeated-edge or cycle intersection is involved, so no self-intersection correction is required.

In particular,

$$
c_{r-1}(\mathcal C_Q^\vee)=(r-1)![\Delta_{1\cdots r}],
$$

and $c_{r-2}(\mathcal C_Q^\vee)$ is a sum over two-block partitions. For rank three, (6) becomes the concrete relation

$$
\boxed{
2[\Delta_{123}]
-h\bigl([\Delta_{12}]+[\Delta_{13}]+[\Delta_{23}]\bigr).
}
\tag{8}
$$

Thus the regular part of the universal-pencil calculation reduces to a full-collision term and three two-cluster terms, with fixed coefficients. This is a sharper target than an arbitrary tautological integral over the entire relative Quot scheme.

## Limit of the regular formula

A tempting further shortcut would treat $\mathcal E_Q$ as a globally symplectic bundle and discard its odd Chern classes. This is invalid on the full support space. Locally a single coordinate on the elliptic curve gives a Kirillov form on the conjugacy-orbit directions, but coordinate choices on disjoint support neighborhoods can differ by different constants. These forms need not glue across moving support configurations.

Indeed,

$$
c_1(\mathcal E_Q)=-c_1(\mathcal C_Q)
$$

can be a nonzero collision-divisor class. This already excludes the asserted global symplectic argument. A common additive coordinate suffices on an individual punctual locus, but its existence there does not justify deleting localized collision terms globally.

The unresolved extension is concrete:

* The regular formula must be compared with the localized normal cone at nonregular curve modules, such as $k_p^{\oplus2}\oplus k_q$ in length three.
* The universal pencil includes nodal fibers; their contributions are not removed by deriving (5) over the smooth-fiber open set.
* A proper flag construction must preserve the multiplicities in (7) and the localized excess operation in (3). Pulling back high Chern classes and observing that they vanish on some strata does not determine this operation.

Formula (3) is the global relation. Formulas (5)–(8) describe its regular part and identify the missing collision contribution. Completing that comparison would be a genuine extension of the completed rank-two flag calculation; no all-rank vanishing follows yet.
