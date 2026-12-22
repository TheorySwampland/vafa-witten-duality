# Extra Picard class and horizontal vanishing

Date: 2026-11-15. Status: new comparison theorem and complete flux synthesis for every sectioned nodal $E(n)$, awaiting independent review. No Picard-rank-two hypothesis is used.

## Result

Let $X=E(n)$, $n\ge3$, be a sectioned elliptic surface whose singular fibers are all integral nodal curves. Let $c$ be any algebraic class satisfying

$$
cF\equiv0\pmod2,\qquad c\bmod2\ne0.
$$

Then its entire normalized rank-two horizontal series vanishes:

$$
\boxed{I_c=0.}
\tag{1}
$$

This holds for every polarization and algebraic representative, using the [established invariance](stability.md) of the normalized full VW series and the [explicit invariant vertical branch](explicit-formula.md). Together with the existing twisted and coprime-fiber results, it extends the [four-class synthesis](all-height-remainder.md) to surfaces with additional Picard classes. The only unevaluated flux function remains the divisible zero-flux horizontal series $I_{X,0}$.

Here nonzero reduction modulo two is the relevant condition. The integral class $c$ itself need not be primitive.

## A uniform ordinary-sheaf chamber

Fix a charge $(2,c,N)$ and put

$$
\Delta=4N-c^2.
$$

If $\Delta<0$, the ordinary Gieseker-semistable sheaf moduli are empty by Bogomolov, so their horizontal contribution is zero. Assume $\Delta\ge0$.

Suppose an ordinary rank-two sheaf is slope-semistable but not slope-stable for an ample $H$. A saturated rank-one factor and its quotient have the form

$$
I_{Z_1}(D),\qquad I_{Z_2}(c-D).
$$

Their equal slopes imply $\zeta H=0$, where $\zeta=2D-c$. The Chern-class identity gives

$$
N=D(c-D)+\ell(Z_1)+\ell(Z_2),
$$

and hence

$$
\zeta^2=-\Delta+4\bigl(\ell(Z_1)+\ell(Z_2)\bigr)\ge-\Delta.
\tag{2}
$$

The assumption $c\bmod2\ne0$ excludes $\zeta=0$. Hodge index therefore gives $\zeta^2<0$.

Take a compact neighborhood $K$ of $H_0=B+\beta F$, $\beta>n$, entirely inside the real ample cone. Fix a Euclidean norm on $\operatorname{NS}(X)_\mathbb R$. Compactness and Hodge index give a uniform $\epsilon>0$ such that

$$
-v^2\ge\epsilon\|v\|^2
\quad\text{whenever }H\in K,\ vH=0.
$$

Every wall meeting $K$ consequently has a lattice normal satisfying $\|\zeta\|^2\le\Delta/\epsilon$. There are finitely many such normals. Choose a rational ample class in $K$ outside their proper hyperplanes and multiply it by a positive integer to obtain an integral ample $H$.

At this $H$, every slope-semistable sheaf of the fixed charge is slope-stable. The usual implications between slope and Gieseker stability now identify the entire slope-semistable, Gieseker-semistable, and Gieseker-stable moduli.

This choice is uniform under every tensor operation. For a line bundle with class $L$,

$$
(c,N)\longmapsto(c+2L,N+cL+L^2)
$$

preserves $\Delta$, and $D\mapsto D+L$ preserves the wall normal $\zeta=2D-c$. Thus the same $H$ works for all the tensor shifts used below. Choose $H$ first and take the large twist afterwards. This lemma concerns ordinary sheaves; it asserts nothing about the walls of arbitrary Higgs pairs.

## Comparison surface with the required quadratic residue

Using tensor invariance and subtracting the invariant vertical term, reduce to

$$
cF=0.
$$

Indeed, tensoring by $\mathcal O(-(cF/2)B)$ achieves this without changing $c\bmod2$. Relabel the appropriately shifted second Chern class as $N$, and put $l=cB$. Wu's identity with $K_X=(n-2)F$ shows that $c^2$ is even.

Choose the unique $j\in\{0,1,2,3\}$ satisfying

$$
-2(n+j)\equiv c^2-4+4l\pmod8.
\tag{3}
$$

Use the comparison family

$$
y^2=x^3+\bigl(2+t^{2j}R(t)\bigr)x+t^{2j}-R(t),
\qquad \deg R=4n-2j,
\tag{4}
$$

with section $P=(t^{-2j},t^{-3j}+t^j)$, interpreted as $(1,2)$ when $j=0$. The [section-family proof](section-comparison-family.md) applies unchanged: its geometric argument requires only $\deg R\ge1$ and $j<3n$, both of which hold here. For general $R$, all $12n$ singular fibers are nodal and the fiber at infinity is smooth.

Write $B',F'$ for the section and fiber on this comparison surface $X'$, and set

$$
a=P-B'-(n+j)F'.
$$

Then

$$
aB'=aF'=0,\qquad a^2=-2(n+j).
\tag{5}
$$

Also $a\bmod2\ne0$. If $a=2v$, the integral Lefschetz $(1,1)$ theorem makes $v$ algebraic. Since $vF'=vB'=0$ and $v^2<0$, neither $v$ nor $K_{X'}-v$ is effective: an effective fiber-degree-zero divisor is a sum of integral fibers. But Riemann–Roch gives

$$
\chi(\mathcal O_{X'}(v))
=n+\frac{a^2}{8}
=\frac{3n-j}{4}>0,
$$

contradicting $h^0(v)=h^2(v)=0$. Under the hypothetical divisibility this Euler characteristic must be integral; its positivity alone gives the contradiction.

Because $\langle B',F'\rangle$ is unimodular, $a\bmod2$ lies outside its mod-two span. For every odd $m$, the determinant $a+mF'$ pairs oddly with $H'=B'+\beta F'$. Coprime PGL deformation transports it to a nontrivial Brauer sector on a very general $E(n)$. The [low-genus twisted theorem](low-genus-bisection.md) and the vanishing of the vertical branch outside $\langle F'\rangle$ give

$$
e^{\rm vir}M_{X'}^{H'}(2,a+mF',L)=0
\quad\text{for every integer }L.
\tag{6}
$$

This is the same transport used in [the fiber-determinant comparison](all-height-horizontal.md), now with the residue (3).

## Exact Mochizuki match

Fix the generic polarization $H$ on $X$ from the chamber argument. For an integer $k\gg0$, define on the target and comparison surfaces respectively

$$
c''=c+2B+2kF,\qquad
c'=a+mF'+2B',
$$

where

$$
m=l+2k+\frac{c^2-a^2}{4}.
\tag{7}
$$

Congruence (3) implies $(c^2-a^2)/4\in\mathbb Z$ and

$$
l+\frac{c^2-a^2}{4}\equiv1\pmod2.
$$

Thus $m$ is odd. Give both moduli problems the second Chern class

$$
C_2=N+l-n+2k.
$$

Their common data are

$$
\begin{aligned}
C=(c')^2=(c'')^2&=c^2+4l+8k-4n,\\
c'K_{X'}=c''K_X&=2(n-2),\\
\operatorname{vd}&=4N-c^2-3n,\\
\chi&=\frac{c^2}{2}+l+2k+2-N.
\end{aligned}
\tag{8}
$$

The target moduli has stable equal to semistable by the uniform chamber lemma, since $c''$ is the tensor shift by $B+kF$. The comparison moduli has odd polarization degree

$$
c'H'=m+2(\beta-n).
$$

Taking $k$ sufficiently large makes the common $\chi$ positive and gives

$$
c''H>2K_XH,\qquad c'H'>2K_{X'}H'.
$$

Thus all hypotheses of [Göttsche–Kool's proved Mochizuki formula, Theorem 2.3 and Corollary 3.4](source/gk-1703.07196v4/README.md) hold on both surfaces. Their SW classes are $\ell F$ and $\ell F'$, $0\le\ell\le n-2$, with the same coefficients $(-1)^\ell\binom{n-2}{\ell}$. For each $\ell$, the seven universal inputs on both sides are

$$
(0,2\ell,C,0,2(n-2),0,n).
$$

The second Chern index and explicit Euler-characteristic factors also agree. Hence the two virtual Euler numbers coincide.

Tensoring the comparison problem by $\mathcal O(-B')$ takes it to

$$
\left(a+mF',\,N-\frac{c^2-a^2}{4}\right),
$$

whose invariant is zero by (6). Tensoring the target by $\mathcal O(-B-kF)$ takes it back to $(c,N)$. Both tensor operations are actual isomorphisms of the chosen ordinary stable moduli and their obstruction theories: comparison slope coprimality and the target uniform chamber lemma supply precisely this fact. The common normalized exponent is

$$
N-\frac{c^2}{4}-n.
$$

Thus the horizontal coefficient of $(c,N)$ is zero at the chosen $H$. Full VW polarization and representative invariance, with the explicit vertical branch subtracted, gives the same statement at every requested polarization and lift. Since $N$ was arbitrary, this proves (1).

## Twisted sector on a special member

The nonalgebraic even-fiber vanishing also extends from very general surfaces to every surface in the present nodal family.

Write a nonalgebraic even-fiber flux as $w=dF+t$ in the splitting $\langle B,F\rangle\perp T$. If necessary replace it by $w+F$ so that $d=1$. The already proved [fiber-shift identity](elliptic-monodromy.md) gives equality of the two normalized series, including on surfaces with additional Picard classes. The shifted flux pairs oddly with $B+\beta F$, so the original coprime PGL deformation theorem transports it to a very general member. Its nonzero $T/2T$ component makes its Brauer class nontrivial there, and the low-genus theorem gives zero. Consequently

$$
z_w=0
\quad\text{for every nonalgebraic }w\text{ with }wF=0
\tag{9}
$$

on every sectioned nodal $E(n)$.

Combined with (1), this says that every even-fiber flux outside $\langle F\rangle$ has zero complete sector, whether algebraic or nonalgebraic. The only vertical fluxes are $0,F$.

## Fourier formula with extra electric class

Use the notation

$$
I=I_{X,0},\quad s=(-1)^n,\quad \rho=(-i)^n,\quad M=2^{6n-2},
$$

$$
D_0=\eta(\tau/2)^{-12n},\qquad
D_1=\eta((\tau+1)/2)^{-12n},\qquad
D_2=\eta(2\tau)^{-12n}.
$$

For an algebraic electric residue, write uniquely

$$
c=aB+bF+u,\qquad
a,b\in\mathbb F_2,\quad u\in T/2T,
\qquad q_T(u)=u^2/2\pmod2.
$$

The complete formulas are

$$
\boxed{
\begin{array}{ll}
a=0,\ u=0:
&
U_c=\dfrac{\delta_{b,0}}2 I
+\dfrac{s(-1)^b}{16}D_2,
\qquad
P_c=I+(-1)^bM^2D_0;
\\[6pt]
a=0,\ u\ne0:
&
U_c=0,\qquad P_c=I;
\\[6pt]
a=1:
&
U_c=\dfrac14\left(D_0+\rho(-1)^{b+q_T(u)}D_1\right),
\\
&
P_c=I+\dfrac{s}{4}D_2
+i^n(-1)^{b+q_T(u)}MD_1.
\end{array}
}
\tag{10}
$$

Here $U_c$ and $P_c$ have the SU and PSU normalizations of the task. The formulas for $0,F$ are unchanged.

To derive the new Fourier terms, an odd-fiber flux $w=B+dF+t$ has

$$
z_w=\frac12\left(D_0+\rho(-1)^{d+q_T(t)}D_1\right),
$$

and its electric weight is

$$
(-1)^{cw}=s^a(-1)^{b+ad+ut}.
$$

For $a=0$, summing over $d$ kills the $D_1$ term; the remaining linear character sum over $t$ is zero unless $u=0$. For $a=1$, summing over $d$ kills $D_0$, and completing the square gives

$$
\sum_{t\in T/2T}(-1)^{q_T(t)+ut}
=(-1)^{q_T(u)}M.
$$

The even-fiber flux contribution is always $I+s(1-(-1)^a)D_2/8$. These identities prove (10).

Thus extra Picard classes introduce no further unknown series. The eta transformations in [the remaining-function note](all-height-remainder.md) show that $I_{X,0}=0$ suffices for every algebraic electric S-identity and both analytic clauses on this $X$. Conversely, its electric-$F$ target already forces $I_{X,0}=0$. Hence the necessary-and-sufficient reduction now holds for every sectioned nodal $E(n)$, without a very general hypothesis on the target surface.

The residual function may still depend on $X$; no deformation invariance or vanishing of its divisible even-charge coefficients is claimed here.
