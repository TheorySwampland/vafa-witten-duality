# Hurwitz determinant comparison

This note evaluates two source-defined tau functions of the rank-three root curve. It does **not** identify the complete physical response with either tau function. The calculation supplies an exact normalization against which the connected Ward identity can be compared. The new specializations below await independent review; no coefficient test is used.

## Curve

Use the convention of [the profile Ward equation](profile-ward-equation.md):

\[
Q=q^3,\qquad P(q)=\prod_{n\ge1}(1-q^n),\qquad
t=\theta_Q(q)=\frac{P(q)}{P(Q)},\qquad
A=\frac{a(q)t}{P(Q)^2}.
\]

Here $a(q)=\Theta_{A_2,0}(q)$. The degree-three map

\[
F(z)=z\left(\frac{\theta_Q(qz)}{\theta_Q(z)}\right)^3
\]

on $E_Q=\mathbb C^*/Q^{\mathbb Z}$ has divisor $3P-3O$, where $P=[q^2]$ and $O=[1]$. Set $Y=-F$. The Tate presentation and its discriminant identity are

\[
Y^2+AXY+qY=X^3,\qquad A^3=t^{12}+27q.
\tag{1}
\]

The remaining critical points $R_+,R_-$ have simple ramification. Their values obey

\[
(Y_\pm+q)^2=\frac{4A^3}{27}Y_\pm,
\qquad Y_+Y_-=q^2,
\qquad Y_+(0)=\frac4{27}.
\tag{2}
\]

Thus the ramification indices are $(3,3,2,2)$, and

\[
(dY)=2P+R_++R_--4O.
\tag{3}
\]

All formulas below are local on the punctured $q$-disk with fixed homology marking, cuts and fractional-power branches. The notation $\doteq$ means equality up to a nonzero **$q$-independent** constant.

## Applicable Hurwitz formula

Kokotov–Korotkin's first Hurwitz paper allows arbitrary finite ramification indices. Its equations (2.22), (2.35) and Theorem 5 give

\[
\partial_{\lambda_m}\log\tau_B
=-\frac{\partial_{x_m}^{r_m-2}S_B(0)}{6r_m(r_m-2)!},
\qquad x_m=(\pi-\lambda_m)^{1/r_m},
\tag{4}
\]

and, in genus one with simple poles of $\pi$,

\[
\tau_B\doteq\eta(\Omega)^2
\frac{\prod_jh_j^{1/6}}{\prod_m f_m^{(r_m-1)/12}}.
\tag{5}
\]

Here $f_m=(\omega/dx_m)(D_m)$ and $h_j=(\omega/d(1/\pi))(C_j)$ for the $A$-normalized holomorphic differential $\omega$. In particular, an index-three point contributes $-S_B'(0)/18$, not the simple-branch coefficient. The normalization uses the $A$-normalized Bergman kernel. Replacing it by the Wirtinger connection changes the genus-one answer by the eta factor. [Primary source, equations (2.22), (2.35), (3.33)–(3.34)](https://arxiv.org/html/math-ph/0202034v2).

The invariant form of (4) is

\[
\partial_{\lambda_m}\log\tau_B
=-\frac16\operatorname{Res}_{D_m}\frac{S_B-S_\pi}{d\pi}.
\tag{6}
\]

Indeed $S_\pi=\{\pi,x_m\}dx_m^2=(1-r_m^2)dx_m^2/(2x_m^2)$, and the residue selects the coefficient of $x_m^{r_m-2}$ in $S_B(x_m)$.

The triple pole of $Y$ can be handled without a collision limit: choose a fixed regular value $c$ and use $\pi=1/(Y-c)$. Its three poles are simple and its finite ramification indices remain $(3,3,2,2)$, so (5) applies directly. This avoids extending a simple-ramification theorem by assertion.

For comparison, the prime-form formulation uses the signed divisor $(d\pi)=\sum d_iD_i$:

\[
\tau_B=\mathcal F^{2/3}\prod_{i<j}E(D_i,D_j)^{d_id_j/6}.
\tag{7}
\]

The prime forms are evaluated in the distinguished local coordinates, with the prescribed Abel lifts. For (3), its prime-form factor is

\[
\frac{E(P,R_+)^{1/3}E(P,R_-)^{1/3}E(R_+,R_-)^{1/6}}
{E(P,O)^{4/3}E(R_+,O)^{2/3}E(R_-,O)^{2/3}}.
\]

The genus-one local-coefficient form is $\eta(\Omega)^2\prod_i(\omega/dx_i)(D_i)^{-d_i/12}$. The arbitrary-stratum extension is discussed in §2.4. The signed divisor convention is essential at the pole. [Primary source, equations (1.7), (2.59), (2.65), and §2.4](https://arxiv.org/html/math-ph/0310008v2).

## Exact Hurwitz evaluation

Write the normalized holomorphic differential as

\[
\omega=C\frac{dX}{2Y+AX+q}=dw.
\]

The possibly $q$-dependent normalization $C$ cancels from the answer. The local expansions at $P,O$ give

\[
Y\sim C_Pw^3,\quad C_P=\frac{q^2}{C^3};
\qquad
Y\sim C_Ow^{-3},\quad C_O=-C^3.
\tag{8}
\]

At a nontrivial critical point,

\[
3X^2=AY,\qquad X=-\frac{3(Y+q)}{2A},\qquad
2Y+AX+q=\frac{Y-q}{2}.
\]

Differentiating (1) with respect to $w$ therefore gives

\[
Y''(R_\pm)=-\frac9{2AC^2}(Y_\pm^2-q^2).
\]

Equation (2) implies

\[
(Y_+-Y_-)^2=\frac{16A^3(A^3-27q)}{729},
\qquad
Y''(R_+)Y''(R_-)=-\frac{4q^2A(A^3-27q)}{9C^4}.
\tag{9}
\]

In the distinguished coordinates $Y^{1/3}$ at $P$, $Y^{-1/3}$ at $O$, and $(Y-Y_\pm)^{1/2}$ at $R_\pm$, the local-coefficient expression becomes

\[
\tau_B(Y)\doteq\eta(3\tau)^2
C_O^{1/9}C_P^{1/18}
\left(\frac{Y''(R_+)Y''(R_-)}4\right)^{1/24},
\qquad q=e^{2\pi i\tau}.
\]

Substitution cancels $C$ exactly and proves

\[
\boxed{\tau_B(F)\doteq
\eta(3\tau)^2q^{7/36}[A(A^3-27q)]^{1/24}
=q^{4/9}a(q)^{1/24}P(q)^{13/24}P(q^3)^{17/12}.}
\tag{10}
\]

Here $F=-Y$ changes only a constant phase. The projection normalization matters: replacing $Y$ by $h(q)Y$ multiplies this convention of $\tau_B$ by $h(q)^{1/4}$.

A direct check of the theorem's pole hypothesis is available. Put $D_c=(c-Y_+)(c-Y_-)$. At the three poles of $\pi=1/(Y-c)$ the $X$-coordinates solve $X^3-AcX-c(c+q)=0$. Since

\[
\prod_{X_j}(3X_j^2-Ac)=27c^2D_c,
\]

their local coefficients have product $C^3/(27c^2D_c)$. The cubic coefficients at $P,O$ are respectively $-q^2/(c^2C^3)$ and $-1/C^3$, while $\pi''(R_\pm)=-Y''(R_\pm)/(Y_\pm-c)^2$. Formula (5) consequently gives

\[
\tau_B(\pi)\doteq
\eta(3\tau)^2q^{7/36}[A(A^3-27q)]^{1/24}
c^{-4/9}D_c^{-1/4}.
\tag{11}
\]

The last two factors are exactly the change of the distinguished-coordinate normalization under this fixed Möbius transformation. Thus (10) does not rely on treating a triple pole as a simple pole.

## Logarithmic differential determinant

There is a second applicable object:

\[
\nu=d\log F,\qquad (\nu)=R_++R_--P-O,
\qquad\operatorname{Res}_{P,O}\nu=(3,-3).
\tag{12}
\]

Its absolute periods lie in $2\pi i\mathbb Z$ and are locally constant. Kalla–Korotkin define the fixed-residue third-kind tau function through

\[
Q_\nu=\frac{S_B-S_\nu}{6\nu},\qquad
d\log\tau_3=-\frac1{2\pi i}\sum_i
\left(\int_{s_i^*}Q_\nu\right)d\left(\int_{s_i}\nu\right).
\tag{13}
\]

With relative path $R_+\to R_-$ and positively oriented dual circle around $R_-$, its restriction here is

\[
\boxed{d\log\tau_3
=-\operatorname{Res}_{R_-}Q_\nu\,
d\log\frac{F(R_-)}{F(R_+)}.}
\tag{14}
\]

The base-zero ambiguity vanishes because $1/3-1/3=0$. The distinguished pole coordinates are $(F/F(R_+))^{1/3}$ at $P$ and $(F/F(R_+))^{-1/3}$ at $O$; at a zero they are square roots of a local primitive of $\nu$. [Primary source, equations (2.29), (5.4)–(5.9)](https://arxiv.org/html/1307.0481v2#S5.SS1).

For explicit comparison with a stress tensor, put $\nu=U(w)dw$ in an additive coordinate. Direct Schwarzian expansion at a simple zero $R$ gives

\[
\operatorname{Res}_R Q_\nu
=\frac1{6U'(R)}\left[
S_B(R)+\frac14\left(\frac{U''(R)^2}{U'(R)^2}-\frac{U'''(R)}{U'(R)}\right)
\right].
\tag{15}
\]

Thus the proposed determinant Ward identity can be tested by a finite local-jet expression, without identifying kernels only through their diagonal singularity.

Hillairet–Kalvin–Kokotov prove an actual relative Laplacian determinant theorem for $|\nu|^2$: simple poles with real residues, imaginary periods and simple zeros satisfy

\[
\det(\Delta,\Delta^\circ)
=C_0\operatorname{Im}(3\tau)|\tau_3|^2.
\tag{16}
\]

The reference consists of cylindrical ends of the fixed circumferences. Their genus-one formula is

\[
\tau_3^{12}
=\theta_1'(0\mid3\tau)^8
\frac{\omega(P)\omega(O)}{\omega(R_+)\omega(R_-)},
\tag{17}
\]

where each coefficient is evaluated in the preceding distinguished coordinate. These hypotheses hold for (12) away from critical collision. [Primary source, equation (4.4) and Corollary 1, equation (4.18)](https://arxiv.org/html/1312.0167v1#S4).

The pole coefficients in (17) have product $(C_O/C_P)^{1/3}$; dependence on $F(R_+)$ cancels between the opposite residues. The zero coefficients give $[Y''(R_+)Y''(R_-)/(4Y_+Y_-)]^{1/24}$ after taking the twelfth root. Hence (8)–(9) prove

\[
\boxed{\tau_3\doteq
\eta(3\tau)^2q^{-1/18}[A(A^3-27q)]^{1/24}
=q^{-1/4}\tau_B(F).}
\tag{18}
\]

This is a rigorous scalar determinant associated with the root curve. It is not yet the holomorphic determinant or response occurring in the VW calculation.

## Physical matching condition

Both (10) and (18) are symmetric in $R_+,R_-$. The proposed rank-three answer in [the profile Ward equation](profile-ward-equation.md) selects the large critical value; in that note's convention it requires $e^{-2R_3}=27Y_+/(4At^8)$. Exchanging the critical points changes this expression nontrivially. A bare tau function therefore cannot supply the target by itself. A marked insertion, local-coordinate factor or an additional determinant must account for the selected branch, and its coefficient must come from the complete physical expression.

The exact remaining criterion is a variational identity. For the complete expression in [the connected determinant](connected-determinant.md), one must derive

\[
dR_3=\gamma\,d\log\tau_3+d\log\mathcal M
\]

or its Hurwitz counterpart, with **derived** exponent $\gamma$ and explicitly derived marked factor $\mathcal M$. Formula (14), or (6) after the fixed Möbius transformation, supplies the source-defined right-hand variation. The calculation must retain the regular Bergman term, coherent/profile response, reflection term, diagonal subtraction and contact term. A common double pole or the curve equation alone does not determine these terms. Once the complete variation is matched, a single cusp normalization fixes the constant; this is not a coefficient-fitting argument.

Two shortcuts do not establish this identity. First, the Frobenius $G$-function formula in Kokotov–Korotkin §3 assumes simple finite critical points and a specified primary differential. Our index-three points remain after the Möbius transformation. Second, their two-matrix genus-one formula needs a specified spectral partner and its local derivatives; the projection $F$ alone does not provide them. [Primary source, §3.1–3.2](https://arxiv.org/html/math-ph/0310008v2#S3).

The source-backed outcome is therefore (10), (14)–(18), including exact projection and eta normalization. The marked physical determinant identity remains to be proved.
