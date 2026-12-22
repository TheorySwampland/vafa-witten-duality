# Odd exceptional vanishing at every elliptic height

Date: 2026-11-15. Status: complete geometric comparison, awaiting independent review. This note establishes the odd-exceptional vanishing input independently of any operational wall identity.

## Result and normalization

Let $X=E(n)$, $n\ge3$, be any sectioned elliptic surface whose singular fibers are integral nodal curves. Blow up a point on a smooth fiber away from the zero section:

$$
\pi:Y\longrightarrow X,\qquad e=[E].
$$

Write $B,F$ also for their pullbacks. Then

$$
e^2=-1,\qquad eB=eF=0,\qquad
K_Y=(n-2)F+e,\qquad
\chi(\mathcal O_Y)=n,\qquad e(Y)=12n+1.
$$

Choose $\beta>n$ and an integer $L\gg0$ so that

$$
H=L\pi^*(B+\beta F)-e
$$

is ample. Since $eH=1$, every ordinary semistable sheaf with determinant $e$ is stable. Its normalized horizontal series is

$$
\widehat I_e(q)
=
\sum_{N\in\mathbb Z}
e^{\mathrm{vir}}\!\left(M_H^Y(2,e,N)\right)
q^{\,N-n+1/6}.
\tag{1}
$$

The exponent is the specified vacuum normalization:

$$
N-\frac{e^2}{4}-\frac{e(Y)}{12}
=N-n+\frac16.
$$

The geometric result is

$$
\boxed{\widehat I_e=0}
\tag{2}
$$

for every such $X$ and blowup center, including surfaces with extra Picard classes. The normalized horizontal contribution at every other polarization and every algebraic representative of $e\bmod2$ is also zero, by full VW invariance with the explicit invariant vertical term subtracted.

In particular, the complete SU function in this odd exceptional sector is already evaluated:

$$
\mathsf{VW}^{SU(2)}_{Y,e}
=
\frac{(-1)^n}{16}\,
\mathcal B_{2,1}(\tau)\,
\eta(2\tau)^{-12n},
\qquad
\mathcal B_{2,1}(\tau)
=
\frac{\sum_{j\in\mathbb Z}q^{(j+1/2)^2}}{\eta(\tau)^2}.
\tag{3}
$$

This uses only the proved vertical blowup relation. It does not use a horizontal blowup identity for the divisible base determinant.

## Direct twisted vanishing on a very general blowup

First take a very general nodal $E(n)$ and a nonzero order-two Brauer class $\alpha$ on it. Its pullback to $Y$ is nonzero, because the function field is unchanged and the Brauer group injects into its function-field Brauer group.

The [low-genus bisection theorem](low-genus-bisection.md) says that the generic elliptic curve has no nonzero points over quadratic base extensions of genus at most $n-3$. Its torsor argument therefore excludes splitting $\alpha_\eta$ over any such extension. Blowing up does not change that generic elliptic curve or its Brauer restriction.

For every integer $m\ge0$,

$$
\pi_*\mathcal O_Y(mE)=\mathcal O_X.
$$

For example, this follows inductively from

$$
0\longrightarrow\mathcal O_Y((m-1)E)
\longrightarrow\mathcal O_Y(mE)
\longrightarrow\mathcal O_E(-m)
\longrightarrow0.
$$

Thus, if $s_E$ is the exceptional section,

$$
H^0(Y,2K_Y)
=
s_E^2\pi^*H^0(X,2K_X).
\tag{4}
$$

For a trace-free map $\phi:\mathcal E\to\mathcal E(K_Y)$, Cayley–Hamilton gives $\phi^2=q\,\mathrm{id}$. The nilpotent and square alternatives produce a forbidden rank-one twisted subobject. In the nonsquare case, divide $q$ by the square $s_E^2$. The resulting quadratic extension is defined by a section of $\mathcal O_{\mathbb P^1}(2n-4)$, so its normalization has genus at most $n-3$. An eigenline would split $\alpha_\eta$ there, contradicting the preceding paragraph. Hence

$$
\operatorname{Hom}_Y(\mathcal E,\mathcal E(K_Y))_0
=
\operatorname{Ext}^2_Y(\mathcal E,\mathcal E)_0=0.
\tag{5}
$$

At even geometric fiber degree, the generic endomorphism algebra is a quadratic splitting field, exactly as in [the endomorphism-cover proof](endomorphism-cover.md). Its normalized cover has genus at least $n-2\ge1$, and the integral trace-free order has degree at most $-(n-1)$.

The full Picard-action argument survives the blowup, including every torsion-free boundary point:

* The morphism $g=f\pi:Y\to\mathbb P^1$ is flat. Its fibers are Cartier curves on the smooth surface. The fiber through the center becomes the strict transform of a smooth elliptic fiber plus $E$, both of multiplicity one, meeting with local equation $xy=t$.
* The algebra $g_*\mathcal E nd(\mathcal E)$ is torsion-free of rank two on the base and has the same quadratic generic field. Its integral double cover, bounded family of orders, support map, and finite étale marking torsor are constructed as before.
* After normalizing the quadratic cover, base change at a crossing has equation $xy=u^r$, with $r=1$ or $2$. Its possible $A_1$ singularity is resolved. The strict transform of $B$ avoids every crossing and lifts to a section of this resolution.
* A stabilizing degree-zero line bundle on the covering curve pulls back trivially after taking the rank-one reflexive hull on the resolved base change. The lifted section therefore makes its pullback to the normalized curve trivial. Stabilizers lie in the affine kernel of the generalized Jacobian's map to the positive-dimensional Jacobian of the normalization.

Every marked orbit consequently has Euler characteristic zero. Constructible Euler integration, the finite étale marking cover, and properness give

$$
\boxed{
e^{\mathrm{vir}}(M)=e(M)=0
}
\tag{6}
$$

for every numerical class in every such nontrivial pulled-back rank-two Brauer sector of even geometric fiber degree on $Y$. Equation (5) justifies the virtual-to-ordinary Euler identification on the entire proper moduli space. No operational wall construction or twisted blowup formula enters this argument.

## Comparison surface and charges

Use [the explicit all-height section family](section-comparison-family.md). It supplies a nodal $E(n)$ with an algebraic class $a$ satisfying

$$
aB=aF=0,\qquad a^2=-8k,\qquad a\bmod2\ne0,
\tag{7}
$$

where $k$ is the smallest odd integer with $k\ge n/4$. Blow up a point on a smooth fiber away from $B$ and continue to write $a,B,F$ for pullbacks. The class $\bar a$ lies outside the mod-two span of $B,F,e$.

Fix a desired second Chern number $N$. Choose an even integer $m$ sufficiently large and consider

$$
c'=a+mF+2B+e,\qquad
c''=2B+(m-2k)F+e,\qquad
C_2=N+m-n-2k.
\tag{8}
$$

The first class is on the comparison blowup. The second may be placed directly on the blowup of any target nodal $E(n)$. Both problems have

$$
\begin{aligned}
C=(c')^2=(c'')^2&=4m-4n-8k-1,\\
c'K=c''K&=2(n-2)-1,\\
\chi(\mathcal E)&=m+2-2k-N,\\
\operatorname{vd}&=4N-3n+1.
\end{aligned}
\tag{9}
$$

Choose ample polarizations of the displayed form $L(B+\beta F)-e$ on the two surfaces; the integers $L$ may be chosen separately. Their determinant degrees are

$$
L(m+2\beta-2n)+1,\qquad
L(m-2k+2\beta-2n)+1.
$$

Both are odd because $m$ is even. For $m$ sufficiently large, $\chi>0$ and both determinant degrees exceed

$$
2KH=2\bigl(L(n-2)+1\bigr).
$$

Thus stable equals semistable and all hypotheses of [Göttsche–Kool, Theorem 2.3 and Corollary 3.4](source/gk-1703.07196v4/README.md) hold.

The SW classes of either blowup are

$$
b_{\ell,\epsilon}=\ell F+\epsilon e,
\qquad
0\le\ell\le n-2,\quad \epsilon\in\{0,1\},
$$

with coefficients $(-1)^\ell\binom{n-2}{\ell}$ in the convention used there. For each corresponding class, the seven universal inputs on both sides of (8) are exactly

$$
\boxed{
\bigl(
b^2,bc,c^2,bK,cK,K^2,\chi(\mathcal O)
\bigr)
=
\bigl(
-\epsilon,\,
2\ell-\epsilon,\,
C,\,
-\epsilon,\,
2n-5,\,
-1,\,
n
\bigr).
}
\tag{10}
$$

The second Chern index and the explicit Euler-characteristic factors also agree. The proved universal formula therefore identifies the two virtual Euler numbers coefficient by coefficient.

## Untwisting and transport

Tensoring both classes in (8) by $\mathcal O(-B)$ gives

$$
(a+mF+e,N-2k),\qquad
((m-2k)F+e,N).
$$

Since $m$ is even, further tensoring by integral powers of $\mathcal O(F)$ gives

$$
(a+e,N-2k),\qquad(e,N).
\tag{11}
$$

All these operations preserve the stable moduli and obstruction theories: their polarization degrees remain odd. The common normalized exponent is

$$
(N-2k)-\frac{-8k-1}{4}-n-\frac1{12}
=N-n+\frac16.
$$

For the first class in (11), use a marked sectioned deformation of the comparison surface and a varying blowup center on a smooth fiber away from $B$. The exceptional class and an ample polarization extend locally. The flux $a+e$ has odd polarization degree throughout, and on a very general base member its Brauer image is the nonzero class coming from $a$. The original coprime PGL deformation-invariance theorem identifies its virtual Euler invariant with a twisted one covered by (6). Its algebraic vertical term is zero: by the proved vertical blowup relation it is $\mathcal B_{2,1}V_a$, and $V_a=0$ since $\bar a\notin\langle F\rangle$.

Thus the first number in (11) is zero. The universal equality (10) proves that the second is zero on the arbitrary target blowup. Since $N$ was arbitrary, this proves (2). There is no appeal to generalized deformation invariance for the target determinant or for the divisible base class.

## Separation from the operational input

The argument establishes the stable odd-exceptional vanishing input on every sectioned nodal $E(n)$ and supplies its exact normalization. It is logically independent of a wall formula.

If the operational horizontal blowup identity in the assembled theorem is available, its application here is

$$
\widehat I_e=\mathcal B_{2,1}I_{X,0},
\qquad
\mathcal B_{2,1}=2q^{1/6}(1+O(q)).
$$

The nonzero leading term then converts (2) into $I_{X,0}=0$ coefficient by coefficient. That implication uses the operational identity as a separate input. The present note neither assumes that identity in proving (2) nor establishes it.
