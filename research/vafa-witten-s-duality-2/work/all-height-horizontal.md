# Fiber determinant and odd-charge vanishing on $E(n)$

Date: 2026-11-15. Status: new all-height comparison with complete arithmetic and an explicit comparison family, awaiting independent review. The remaining ordinary divisible even-charge series is not evaluated here.

## Result

Let $X=E(n)$, $n\ge3$, be a sectioned elliptic surface with only integral nodal singular fibers, zero section $B$, and fiber $F$. Thus

$$
B^2=-n,\quad BF=1,\quad F^2=0,\quad
K_X=(n-2)F,\quad\chi(\mathcal O_X)=n.
$$

Use the normalized rank-two horizontal series $I_0,I_F$ from the research task, where the coefficient of charge $N$ and fiber-line determinant has exponent $N-n$. Then

$$
\boxed{
I_F=0,\qquad
[q^{N-n}]I_0=0\quad\text{for every odd }N.
}
\tag{1}
$$

The conclusion applies throughout this sectioned nodal family, with the polarization and representative conventions supplied by [the existing full VW invariance result](stability.md). It does not require the target surface itself to be very general.

The new input is [the low-genus bisection theorem](low-genus-bisection.md), which proves complete twisted rank-two vanishing in every nontrivial Brauer sector of even geometric fiber degree on very general $E(n)$. The comparisons below transport one such zero to ordinary algebraic moduli, then use the proved Mochizuki formula. They do not use a conjectural closed universal series.

## A nontrivial comparison class at every height

Choose the smallest odd integer $k$ with $k\ge n/4$, and put

$$
j=4k-n.
$$

Then

$$
0\le j\le7,\qquad j\le2n,\qquad j<3n,\qquad k<n.
\tag{2}
$$

For $n\ge8$, the two bounds involving $n$ follow from $j\le7$; for $3\le n\le7$, the pairs $(n,j)$ are $(3,1),(4,0),(5,7),(6,6),(7,5)$. In particular $D=4n-2j\ge6$.

Take a general polynomial $R(t)$ of degree $D$ and the Weierstrass model

$$
y^2=x^3+f(t)x+g(t),
\qquad
f=2+t^{2j}R,\quad g=t^{2j}-R.
\tag{3}
$$

It has the section

$$
P=\left(t^{-2j},\,t^{-3j}+t^j\right);
\tag{4}
$$

at $j=0$ this is the constant section $(1,2)$. The point equation follows from

$$
y(P)^2-x(P)^3=2t^{-2j}+t^{2j}=f(t)x(P)+g(t).
$$

The [family proof](section-comparison-family.md) establishes that a general $R$ gives exactly $12n$ nodal fibers and a smooth fiber at infinity. It also proves $PB=j$. Define

$$
a=P-B-(n+j)F.
$$

Then

$$
aB=aF=0,\qquad a^2=-2(n+j)=-8k.
\tag{5}
$$

For completeness, there is a direct proof that $a\notin2H^2(X,\mathbb Z)$. If $a=2v$, the integral Lefschetz $(1,1)$ theorem makes $v$ a divisor class. Equations (5) give

$$
vB=vF=0,\qquad v^2=-2k,\qquad
\chi(\mathcal O_X(v))=n-k>0.
$$

An effective divisor of fiber degree zero is a sum of integral fibers and hence has class a nonnegative multiple of $F$. Thus neither $v$ nor $K_X-v$ is effective: either would force $v$ to be a multiple of $F$, and then $vB=0$ would give $v=0$, contradicting $v^2<0$. Serre duality gives $h^0(v)=h^2(v)=0$, contradicting positive Euler characteristic.

The lattice $\langle B,F\rangle$ is unimodular. Its orthogonal complement $T$ therefore splits integrally from $H^2(X,\mathbb Z)$, and (5) gives a nonzero residue $\bar a\in T/2T$. On a very general member of the sectioned family, where $\operatorname{NS}(X)=\langle B,F\rangle$, this residue has nontrivial Brauer image.

## Transported zero

Choose

$$
H=B+\beta F,\qquad \beta>n.
$$

This is ample throughout the sectioned integral-fiber family. For every odd integer $m$,

$$
(a+mF)H=m
$$

is odd. The coprime PGL deformation-invariance theorem from [van Bree–Gholampour–Jiang–Kool, §4.3](../input/arxiv-2308.02288v2/source/main.tex) transports the normalized invariant for this algebraic determinant to the nontrivial Brauer class on a very general member. Its fiber degree is even, so the twisted vanishing theorem applies.

On the comparison surface the flux $\bar a+F$ lies outside $\langle F\rangle$, and its vertical contribution is zero by [the elliptic vertical formula](explicit-formula.md). Therefore

$$
\boxed{
e^{\mathrm{vir}}M_X^H(2,a+mF,L)=0
\quad\text{for every integer }L,\ \text{every odd }m.
}
\tag{6}
$$

The sectioned Weierstrass family with simple discriminant is connected and contains (3), so this is actual deformation transport. Odd polarization degree ensures stable equals semistable at the algebraic specialization. No monodromy transitivity assertion is needed.

## Fiber determinant at every charge

Fix an arbitrary integer $N$ and choose $m$ odd and sufficiently large. On the comparison surface set

$$
c'=a+mF+2B,\qquad
c''=2B+(m-2k)F,\qquad
C_2=N+m-n-2k.
\tag{7}
$$

The two determinants have identical numerical data:

$$
\begin{aligned}
(c')^2=(c'')^2&=4m-4n-8k,\\
c'K_X=c''K_X&=2(n-2),\\
\operatorname{vd}(2,c',C_2)
=\operatorname{vd}(2,c'',C_2)&=4N-3n,\\
\chi(2,c',C_2)
=\chi(2,c'',C_2)&=m+2-2k-N.
\end{aligned}
\tag{8}
$$

Their degrees against $H$ are $m+2(\beta-n)$ and $m-2k+2(\beta-n)$, both odd. Taking $m$ sufficiently large makes the last line of (8) positive and both degrees larger than $2K_XH=2(n-2)$. Consequently stable equals semistable and every hypothesis of [Göttsche–Kool, Theorem 2.3 and Corollary 3.4](source/gk-1703.07196v4/main.tex) holds. In particular, the strict slope inequality implies the reduced Hilbert-polynomial inequality; universal-sheaf existence is dispensable by their following remark.

The SW classes are $\ell F$, $0\le\ell\le n-2$, with

$$
\operatorname{SW}(\ell F)=(-1)^\ell\binom{n-2}{\ell}.
$$

For each fixed $\ell$, the seven universal inputs for (7) agree exactly:

$$
\left(
(\ell F)^2,\ell F\cdot c,c^2,\ell F\cdot K_X,cK_X,K_X^2,n
\right)
=
\left(
0,2\ell,4m-4n-8k,0,2(n-2),0,n
\right).
\tag{9}
$$

The second Chern index and all explicit Euler-characteristic exponents agree as well. The proved formula therefore gives equality of the two virtual Euler numbers.

Tensoring by $\mathcal O(-B)$ takes the numerical classes to

$$
(a+mF,N-2k),\qquad ((m-2k)F,N).
\tag{10}
$$

Because both polarization degrees are odd, tensoring preserves the relevant slope-stable, hence Gieseker-stable, moduli spaces and their obstruction theories. The first virtual Euler number is zero by (6). Since $m-2k$ is odd, the second is the fiber-determinant coefficient. Both normalized exponents equal

$$
(N-2k)-\frac{-8k}{4}-n=N-n.
$$

This proves $I_F=0$ on the comparison surface. It also proves the same coefficient on any other sectioned nodal $E(n)$: the fiber-line determinant in (7) has the same SW list and universal input there, and remains slope-coprime to $B+\beta F$. The existing polarization and representative invariance then gives the task's chosen conventions.

## Odd zero-flux charge

Now assume $N$ is odd. Choose $m$ odd and sufficiently large and put

$$
c'=a+mF+4B,\qquad
c''=4B+(m-k)F,\qquad
C_2=N+2m-4n-2k.
\tag{11}
$$

The common data are

$$
\begin{aligned}
c^2&=8m-16n-8k,\\
cK_X&=4(n-2),\\
\operatorname{vd}&=4N-3n,\\
\chi&=2m-4n+4-2k-N.
\end{aligned}
\tag{12}
$$

The first determinant has odd polarization degree. The second has even polarization degree because $m$ and $k$ are odd, but its Euler characteristic in (12) is odd. A strictly Gieseker-semistable rank-two sheaf would have a rank-one Jordan–Hölder factor with Euler characteristic $\chi/2$, an impossibility. Thus both moduli problems have stable equals semistable.

Again take $m$ large enough that $\chi>0$ and $cH>2K_XH$. The universal inputs agree for every SW class; this time they are

$$
\left(
0,4\ell,8m-16n-8k,0,4(n-2),0,n
\right).
\tag{13}
$$

Mochizuki's formula identifies the virtual Euler numbers. Tensoring the first moduli problem by $\mathcal O(-2B)$ is valid by its odd polarization degree and takes it to $(a+mF,N-2k)$, whose invariant is zero by (6).

For the second problem, a formal tensor change by $\mathcal O(-2B)$ takes its class to

$$
((m-k)F,N).
$$

This has zero mod-two flux. Literal Gieseker stability under the tensor operation is not assumed. Instead apply the already established invariance of the normalized full VW invariant under changing its algebraic representative.

The zero-flux vertical series is

$$
V_0(\tau)
=\frac{(-1)^n}{8}\eta(2\tau)^{-12n}
=\frac{(-1)^n}{8}q^{-n}
\prod_{\nu\ge1}(1-q^{2\nu})^{-12n}.
\tag{14}
$$

Its coefficient at $q^{N-n}$ is zero when $N$ is odd. The same holds before the representative change. Thus the full VW comparison at this coefficient is exactly the horizontal comparison, proving the second assertion of (1).

The argument applies to any target surface in the sectioned nodal family: use its determinant $c''$ in (11), whose stable-equals-semistable property follows from odd $\chi$, and compare it through the identical universal inputs (13). This avoids requiring a slope-coprime PGL deformation theorem for zero flux.

## Remaining ordinary term

On a very general member, the all-height twisted theorem, (1), and the existing odd-fiber formulas now evaluate every rank-two flux except the divisible even-charge zero-flux horizontal coefficients. The two specific algebraic conclusions in (1) apply throughout the larger sectioned nodal family. With the normalization here,

$$
I_0=q^{-n}\sum_{N\ {\rm even}}h_Nq^N.
$$

The refined framing result already kills the minimal positive charge $N=2$. Neither the explicit comparison family nor an ample tensor shift removes divisibility at later even charges, so no generalized horizontal vanishing is inferred for those terms.
