# The three-component collision on one fiber

Date: 2026-11-15. Status: exact formal local equations and a Segre-class formula for a deeper charge-four attachment; awaiting independent review. This treats four distinct support points on one smooth fiber. It does not evaluate the full horizontal coefficient or cover coincident points.

The surface, polarization and charge are those in [the charge-four note](horizontal-charge-four.md). The [generic attachment calculation](charge-four-local-cone.md) supplies the local-to-global deformation boundary and the punctual/Serre families. This note retains the additional rank-drop parameters instead of excluding the second pair of fiber coincidences.

Here $M$ denotes the local deformation space of the simple sheaf, before taking a coarse S-equivalence quotient. The sheaf at a repeated-kernel point is simple but strictly Gieseker-semistable. A stable Joyce–Song pair supplies the required moduli scheme and adds smooth section parameters to this local deformation space.

## Punctual chart

Let

$$
E_0=\ker\left(V\otimes\mathcal O_X\longrightarrow
\bigoplus_{i=1}^4 k_{p_i}\otimes\ell_i\right),\qquad \dim V=2,
$$

where the four points are distinct on a smooth fiber. Choose the quotient kernel lines so that three are distinct. On an ordered neighborhood, normalize the kernel coordinates at $p_1,p_3,p_4$ to $0,1,\infty$, and write the fourth coordinate, at $p_2$, as $v$.

The punctual parameter space $\mathcal A$ is smooth of dimension nine. Its coordinates consist of four fiber-direction coordinates, one common base coordinate, three relative base coordinates, and $v$. Subtracting the first base coordinate, write the four base values as

$$
0,\quad u,\quad a,\quad b.
$$

The five coordinates consisting of the four fiber directions and the common base value will be denoted collectively by $z$.

Use

$$
N(\lambda)=
\begin{pmatrix}
-\lambda&1\\
-\lambda^2&\lambda
\end{pmatrix},
\qquad
N_\infty=
\begin{pmatrix}0&0\\-1&0\end{pmatrix}.
$$

Then

$$
N(v)=(1-v)N(0)+vN(1)+v(v-1)N_\infty.
\tag{1}
$$

The dual of the local-to-global boundary for smoothing the four point singularities has rows

$$
N(\lambda_i)\otimes(1,t_i).
\tag{2}
$$

The first, third and fourth rows are independent throughout this chart. At the same-fiber point all four rows span a three-dimensional subspace of the six-dimensional trace-free global obstruction space. Thus $E_0$ is simple,

$$
\operatorname{ext}^2(E_0,E_0)_0=3,\qquad
\operatorname{ext}^1(E_0,E_0)=10.
$$

The punctual family is consequently a smooth divisor in a minimal ten-dimensional Kuranishi ambient space.

## The exact first normal derivative

Let $\sigma$ be the remaining local smoothing parameter after eliminating the three smoothing variables paired with the independent rows in (2). The first normal derivative of the residual Kuranishi map along $\mathcal A$ is

$$
\boxed{
\sigma\left((1-v)u,\quad v(u-a),\quad v(v-1)(u-b)\right).
}
\tag{3}
$$

This is the Schur complement of the boundary matrix (2), not just its value at the origin. Equation (1) subtracts the first, third and fourth rows from the second, leaving exactly the three base-coordinate differences in (3).

The deformation-theoretic reason that this matrix is the first normal derivative is the quotient-kernel deformation triangle

$$
R\operatorname{Hom}(E,V\mathcal O_X)
\longrightarrow R\operatorname{Hom}(E,Q)
\longrightarrow R\operatorname{Hom}(E,E)[1],
\tag{4}
$$

with the source automorphisms divided out. Equivalently, the local-to-global Ext sequence glues four local point-smoothing classes through their boundary in $H^2(\operatorname{End}_0(V)\otimes\mathcal O_X)$. Linearizing in those smoothing classes, while allowing the punctual parameters to vary, gives precisely (2). On a Čech representative, changing the punctual data changes this gluing boundary; no term quadratic in the smoothing variables survives modulo their square. Cancelling the three invertible boundary entries gives (3).

In particular, after choosing a minimal ambient coordinate $\sigma$ that vanishes on the actual punctual family, all three Kuranishi equations have the form

$$
F_i=\sigma g_i,
$$

and $g_i\bmod\sigma$ are the three entries in parentheses in (3), up to invertible changes of equation basis. This formulation leaves higher powers of $\sigma$ unrestricted until the following geometric arguments remove them.

## Four distinct kernel lines

First assume $v\notin\{0,1,\infty\}$. The three linear forms

$$
(1-v)u,\qquad v(u-a),\qquad v(v-1)(u-b)
$$

are independent in $u,a,b$. Therefore the Jacobian of $(g_1,g_2,g_3)$ with respect to these three variables is invertible. The formal implicit-function theorem replaces $u,a,b$ by $g_1,g_2,g_3$, keeping $\sigma$ and the six other smooth parameters.

Hence the **complete** local equation is

$$
\boxed{
\widehat{\mathcal O}_{M,E_0}
\simeq
\mathbb C[[z_1,\ldots,z_6,\sigma,u,a,b]]
/(\sigma u,\sigma a,\sigma b).
}
\tag{5}
$$

There is a nine-dimensional punctual component $\sigma=0$ and a smooth seven-dimensional residual component $u=a=b=0$, meeting in dimension six. The latter is the bundle branch by the complete charge-four classification: the kernel-line configuration stays away from the equality needed for a Serre filtration, while $\sigma\ne0$ leaves the punctual type.

No smooth bundle family had to be assumed in advance. It follows from factoring the equations by the actual punctual divisor and applying the invertible residual Jacobian. This also avoids any general formality assertion for the self-Ext algebra.

## A repeated kernel line and all three components

Now take $v=0$ at the central point, so the two points of $Z=\{p_1,p_2\}$ have the same kernel line. The other two kernel lines remain distinct. The points of $W=\{p_3,p_4\}$ are still disjoint from $Z$, although their base values now coincide with its base value.

The actual Serre family remains smooth of dimension eight here. The extension sequence

$$
0\longrightarrow H^0(\mathcal O_W)/\mathbb C
\longrightarrow\operatorname{Ext}^1(I_Z,I_W)
\longrightarrow\operatorname{Ext}^1(I_Z,\mathcal O_X)
\longrightarrow0
$$

is unchanged by this additional fiber coincidence; only disjoint support and the fiber condition on $Z$ enter. Its Serre smoothing direction is nonzero and transverse to the punctual family.

Straighten the punctual and Serre families simultaneously, preserving the original coordinates on $\sigma=0$:

$$
\mathcal A=\{\sigma=0\},\qquad
\mathcal B_S=\{u=v=0\}.
$$

Because $F_i=\sigma g_i$ vanish on $\mathcal B_S$ and $\sigma$ is a nonzero divisor there, each $g_i$ belongs to $(u,v)$. The first equation has a unit coefficient of $u$, so replace $u$ by $g_1$. Modulo this new $u$, write

$$
g_2=v h_2,\qquad g_3=v h_3.
$$

On $\sigma=0$, formula (3) implies

$$
h_2=-a,\qquad h_3=-(v-1)b
$$

after the harmless invertible changes just made. Their Jacobian in $a,b$ is invertible at the central point. Replacing $a,b$ by $h_2,h_3$ therefore gives the exact completed ring

$$
\boxed{
\widehat{\mathcal O}_{M,E_0}
\simeq
\mathbb C[[z_1,\ldots,z_5,\sigma,u,v,a,b]]
/(\sigma u,\sigma va,\sigma vb).
}
\tag{6}
$$

This is not obtained by discarding higher terms. Divisibility by $\sigma$ follows from the actual punctual family, divisibility by $v$ after eliminating $u$ follows from the actual Serre family, and the remaining higher terms are removed by an invertible formal coordinate change.

The ideal is reduced:

$$
(\sigma u,\sigma va,\sigma vb)
=(\sigma)\cap(u,v)\cap(u,a,b).
$$

Its components have dimensions

$$
\begin{array}{c|c|c}
\text{component}&\text{equation}&\text{dimension}\\ \hline
\text{punctual}&\sigma=0&9\\
\text{Serre}&u=v=0&8\\
\text{bundle}&u=a=b=0&7.
\end{array}
$$

A large-twist Joyce–Song section adds the usual smooth framing factor to these local equations.

## Segre class of the three-component model

The local normal model admits a closed Segre formula. Let the coordinate sections $\sigma,u,v,a,b$ have line classes $D,U,V,A,B$ on a smooth ambient space $\mathcal M$. Put

$$
R_S=Z(u,v),\qquad R_B=Z(u,a,b),\qquad
Z=Z(\sigma u,\sigma va,\sigma vb).
$$

Assume the indicated coordinate divisors meet transversely in the region where this bundle model is used. Then

$$
\boxed{
\begin{aligned}
s(Z,\mathcal M)
={}&\frac{D}{1+D}\cap[\mathcal M]\\
&+\frac{[R_S]}{(1+D)(1+D+U)(1+D+V)}\\
&+\frac{[R_B]}{(1+D+U)(1+D+V)
(1+D+V+A)(1+D+V+B)}.
\end{aligned}}
\tag{7}
$$

Here is a derivation keeping the multiplicities. Inside the smooth divisor $u=0$, the residual ideal is $v(a,b)$. Apply the common-factor blowup formula from [the earlier gluing note](charge-four-gluing.md) there, and divide by $1+U$ to pass to the ambient space. Finally multiply the residual ideal by $\sigma$. For an ideal with Segre class $s$, multiplication by a Cartier equation of class $D$ changes the class by

$$
s\longmapsto
\frac{D}{1+D}\cap[\mathcal M]
+\frac1{1+D}\bigl(s\otimes\mathcal O(D)\bigr),
$$

where a codimension-$j$ term is divided by $(1+D)^j$. Applying this operation to the two residual terms gives (7). The factor counts differ because $R_S$ has codimension two and $R_B$ codimension three.

The obstruction bundle has three equation roots

$$
D+U,\qquad D+V+A,\qquad D+V+B.
$$

Multiplying (7) by its total Chern class and taking codimension three gives the exact localized virtual-cycle expression

$$
\boxed{
[Z]^{\rm vir}
=c_2\!\left(
L_{\sigma u}\oplus L_{\sigma va}\oplus L_{\sigma vb}
-L_\sigma
\right)\cap[Z(\sigma)]
+(V+A+B)\cap[R_S]
+[R_B].
}
\tag{8}
$$

This is an uncombined expression; intersections shared by the components can be transferred between its terms using refined intersection. For example, when $a,b$ are units, the bundle component disappears and the $D[R_S]$ overlap rearranges (8) into the previously obtained two-component excess formula. When $v$ is a unit, (8) reduces directly to the common-factor formula for the punctual divisor and regular codimension-three bundle component.

Formula (8) is a virtual-cycle identity for the normal bundle model, not ordinary Euler addition of the three components. Its Euler integral still requires the actual global line classes and compactification.

## Remaining boundary

This calculation includes the previously omitted coincidence of all four fiber values while keeping the support points distinct. It identifies both the punctual–bundle attachment and the triple punctual–Serre–bundle attachment, with their scheme multiplicities.

The remaining charge-four integration must still include coincident support points, nodal support, and degeneration of the three source-kernel lines used for normalization. The local line classes in (7)–(8) must also be glued over the global incidence model. No value for $[q]I_0$ is inferred from the existence of the residual smooth bundle branch or from its ordinary Euler characteristic.
