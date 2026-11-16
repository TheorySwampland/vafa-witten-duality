# Rank-three fiber-line vanishing and elliptic S-duality

Date: 2026-11-15. Status: new proof assembled from the cubic twisted vanishing theorem, proved higher-rank Mochizuki universality, and the all-flux blowup theorem; awaiting independent review.

## Result

On a very general sectioned nodal $E(3)$,

$$
\boxed{I_0=I_F=I_{2F}=0}
\tag{1}
$$

at rank three. Together with [the cubic twisted theorem](cubic-milnor.md), this proves the full corrected rank-three SU/PSU proposition on this surface, for every polarization, electric class, and representative. The [all-flux blowup transfer](blowup-s-duality.md) extends this result to every point blowup of these surfaces.

This argument uses no conjectural closed horizontal universal formula.

## The higher-rank source is a theorem

[Göttsche–Kool–Laarakker, Theorem A.4](https://arxiv.org/html/2108.13413v2#A1) is a proved Mochizuki residue universality statement at every rank. Its coefficients depend on the pairings of the ordered basic classes, the determinant, $K$, and $\chi(\mathcal O)$. At rank three it applies when stable equals semistable,

$$
\chi(E)>\chi(\mathcal O_X),
\qquad cH>3KH,
$$

and the ordered slope inequalities in the theorem are strict. The theorem's proof and its explicit coefficient expression appear in Appendix A, equations (27)–(29). The rank-three specialization is also given in [Göttsche–Kool, Theorem 2.2 and Proposition 2.6](https://arxiv.org/html/1808.03245v3#S2.SS2).

The eleven auxiliary series and the iterated residue need not be evaluated for a numerical comparison: matching all their numerical exponents, explicit factors, SW coefficients, and the extraction index matches the invariants. The stack-to-coarse factor is the same rank-three factor on both sides.

## An explicit norm-minus-eighteen class

On the sectioned comparison surface use

$$
y^2=x^3+(2+t^{12})x+t^{12}-1.
\tag{2}
$$

Put $s=t^{12}$. Its discriminant, up to the conventional nonzero scalar, is

$$
D(s)=4s^3+51s^2-6s+59.
$$

This cubic is squarefree: modulo five, subtracting $2sD'$ from $D$, and then subtracting $D'$, leaves $-s$, while $D'(0)=4$. Its roots are nonzero since $D(0)=59$. Therefore (2) has 36 nodal fibers; its leading coefficient at infinity is nonzero, so that fiber is smooth.

The section

$$
P=(t^{-12},t^{-18}+t^6)
$$

meets the zero section $B$ six times, by the parameter $-x/y=-t^6/(1+t^{24})$, and has no further intersection at infinity. Set

$$
a=P-B-9F.
$$

Then

$$
aB=aF=0,\qquad a^2=-18.
\tag{3}
$$

Also $a\bmod3\ne0$. If $a=3v$, then $v$ is algebraic, $vB=vF=0$, and $v^2=-2$. Riemann–Roch gives $\chi(\mathcal O(v))=2$. Neither $v$ nor $K-v$ can be effective: every fiber-degree-zero effective divisor is a sum of integral fibers, contrary to $vB=0$ and $v^2<0$. This contradiction proves the assertion. Since $\langle B,F\rangle$ is unimodular, the reduction of $a$ lies outside its mod-three span.

## Odd exceptional comparison

Blow up a smooth-fiber point away from $B$, with exceptional class $e$, so $K_Y=F+e$. Fix $N\in\mathbb Z$, and choose $m\gg0$ in any prescribed residue class modulo three. Compare

$$
c'=a+mF+3B+e,\qquad
c''=3B+(m-3)F+e,\qquad
C_2=N+2m-15.
\tag{4}
$$

The common data are

$$
(c')^2=(c'')^2=6m-46,\quad
c'K_Y=c''K_Y=2,\quad
\chi(E)=m-N,\quad
\operatorname{vd}=6N-22.
\tag{5}
$$

If this virtual dimension is negative, both stable virtual Euler numbers vanish by dimension. Only the nonnegative-dimensional coefficients need the Mochizuki comparison below.

Choose $H=3L(B+\beta F)-e$ ample, with $\beta>3$ and $L\gg0$. Both determinant degrees are one modulo three, so stable equals semistable. Take $m>N+3$ and sufficiently large that both determinant degrees exceed $3K_YH$.

The basic classes are $0,F,e,F+e$. Their degrees are at most $K_YH$. For any two ordered basic classes $\beta_1,\beta_2$, the rank-three slope conditions are

$$
3\beta_1H<cH,\qquad
(\beta_1+2\beta_2)H<cH,
$$

so every such pair is included strictly. Thus every hypothesis of Theorem A.4 holds without its conjectural stronger variant.

The difference $c'-c''=a+3F$ pairs trivially with every basic class and with $K_Y$. The determinant squares agree. For $\beta_3=c-\beta_1-\beta_2$, all pairings $\beta_i\beta_j$, $\beta_iK_Y$, and the explicit Euler-characteristic factors are consequently identical on the two sides. The second Chern index and virtual dimension also agree. The proved rank-three residue formula gives equality of the two virtual Euler numbers.

Tensoring by $\mathcal O(-B)$ gives

$$
(a+mF+e,N-6),\qquad ((m-3)F+e,N).
\tag{6}
$$

These are actual isomorphisms of stable moduli and obstruction theories because the polarization degrees stay coprime to three.

The first flux deforms, in a sectioned nodal family of blowups, to a nontrivial Brauer flux above a very general $E(3)$. Its polarization degree remains one modulo three. The base flux has fiber degree zero, so [the cubic twisted theorem](cubic-milnor.md) gives zero. The proved [all-flux blowup theorem](general-blowup.md), including its twisted version, gives zero for its exceptional-flux-one series upstairs. At the algebraic comparison endpoint the vertical term is zero, since the base residue lies outside the fiber line. Coprime PGL deformation invariance therefore makes the first virtual Euler number in (6) zero.

For each $b=0,1,2$, choose $m\equiv b\pmod3$. A further fiber tensor takes the second class in (6) to $(bF+e,N)$ without changing $N$. Hence

$$
\boxed{\widehat I_{bF+e}=0,\qquad b=0,1,2.}
\tag{7}
$$

The normalized exponent here is

$$
N-\frac{2(-1)}6-\frac{3\cdot37}{24}
=N-\frac{103}{24}.
$$

The first class in (6), with square $-19$ and second Chern number $N-6$, has exactly the same exponent.

Subtracting the vertical identity from the generalized total blowup formula gives

$$
0=\widehat I_{bF+e}
=\frac{\Theta_{A_2,1}}{\eta^3}I_{bF}.
$$

The multiplier starts with $3q^{5/24}$ and is invertible after removing this monomial. This proves (1), including every divisible zero-flux charge.

## Complete functions and S-law

Set

$$
\zeta=e^{2\pi i/3},\qquad
D_j=\eta((\tau+j)/3)^{-36}\quad(j=0,1,2),
\qquad E=\eta(3\tau)^{-36}.
$$

The cubic twisted theorem kills every nonalgebraic zero-fiber flux. Equation (1) kills all ordinary fiber-line horizontal functions. The known vertical terms sum to zero. The [finite Fourier calculation](rank-three-elliptic.md) therefore becomes the following exact complete table.

For $b=0,1,2$,

$$
\boxed{
U_{bF}=\frac{3\delta_{b,0}-1}{81}E,
\qquad
P_{bF}=3^{32}(3\delta_{b,0}-1)D_0.
}
\tag{8}
$$

For every algebraic $c$ with $cF\ne0\bmod3$,

$$
\boxed{
U_c=\frac19\left(D_0-\zeta^{c^2}D_1+\zeta^{2c^2}D_2\right),
}
\tag{9}
$$

$$
\boxed{
P_c=\frac E9+
3^{16}\left(-\zeta^{-c^2}D_1+\zeta^{-2c^2}D_2\right).
}
\tag{10}
$$

There are exactly nine algebraic fluxes on the very general surface, so (8)–(10) cover every electric class modulo three.

Put $W=(3\tau/i)^{-18}$. The eta transformations are

$$
D_0(-1/\tau)=WE,\qquad E(-1/\tau)=3^{36}WD_0,
$$

$$
D_1(-1/\tau)=-3^{18}WD_2,\qquad
D_2(-1/\tau)=-3^{18}WD_1.
$$

They give directly

$$
U_c(-1/\tau)=W P_c(\tau)
$$

for every class in (8)–(10), with the rank-three sign $(-1)^{2\chi}=1$. Every expression is a finite eta combination with absolutely convergent cusp series and holomorphic continuation throughout $\mathbb H$.

Polarization and representative invariance give the full quantifiers in the specified target. The all-flux blowup transfer then gives the same three clauses on arbitrary point blowups of this very general $E(3)$. Higher elliptic heights and other minimal surfaces are not asserted here.
