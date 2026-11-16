# Rank-two algebraic formula without a section

Date: 2026-11-15. Status: new numerical comparison theorem, awaiting independent review. This evaluates ordinary algebraic sectors on genus-one fibrations; nonalgebraic PSU transport remains a separate input.

## Result

Let $f:X\to\mathbb P^1$ be a relatively minimal smooth projective genus-one fibration with no multiple fibers, $H_1(X,\mathbb Z)=0$, and $n=\chi(\mathcal O_X)\ge3$. A section is not required, and singular fibers may be reducible or additive. Write $F$ for the fiber class. The canonical bundle formula gives

$$
K_X=(n-2)F,\qquad K_X^2=0,\qquad e(X)=12n.
$$

For every algebraic determinant $c$ and every polarization,

$$
\boxed{
I_{X,c}=
\begin{cases}
\frac12\left(\eta(\tau/2)^{-12n}
+i^{c^2}\eta((\tau+1)/2)^{-12n}\right),&cF\text{ odd},\\
0,&cF\text{ even}.
\end{cases}
}
\tag{1}
$$

The normalized complete SU function is

$$
\boxed{
\mathsf{VW}^{SU(2)}_{X,c}
=
\frac{\mathbf1_{cF\ {\rm odd}}}{4}
\left(\eta(\tau/2)^{-12n}
+i^{c^2}\eta((\tau+1)/2)^{-12n}\right)
+\frac{(-1)^n}{16}
\left(\delta_{c,0}-\delta_{c,F}\right)
\eta(2\tau)^{-12n}.
}
\tag{2}
$$

The indicators in the vertical term are congruences in $H^2(X,\mathbb Z)/2$. Writing their difference also covers the case that the fiber has zero mod-two reduction; no primitivity assertion is needed for this proof. Every algebraic function in (2) converges absolutely on $\mathbb H$ and is holomorphic there.

## Common Seiberg–Witten data

Choose $n-2$ distinct smooth fibers. Their union is a reduced canonical divisor with disjoint components. The proved SW lemma used in [the arbitrary-singular-fiber comparison](sectioned-singular-fiber.md) therefore applies without a section:

$$
\operatorname{SW}(\ell F)=(-1)^\ell\binom{n-2}{\ell},
\qquad 0\le\ell\le n-2.
\tag{3}
$$

There are no other basic classes. Each component has trivial normal bundle. The rank-two vertical formula specializes to

$$
V_c=\frac{(-1)^n}{8}
\left(\delta_{c,0}-\delta_{c,F}\right)
\eta(2\tau)^{-12n}.
\tag{4}
$$

If $\bar F=0$, the binomial sum is $(1-1)^{n-2}=0$ and the displayed difference is also zero. Thus (4) does not use a hidden section or primitive-fiber hypothesis.

## A comparison surface representing every even negative norm

Set $m=6n-5$ and consider the sectioned Weierstrass surface

$$
y^2=x^3+t^4x+t^5(t^m+1).
\tag{5}
$$

Its minimal resolution $X'$ has a type $II^*$ fiber at zero: the vanishing orders of the two coefficients and discriminant are $(4,5,10)$. At infinity the minimal coefficients are $u^{4n-4}$ and $1+u^m$, so the fiber is smooth.

The remaining discriminant factor is

$$
4t^2+27(t^m+1)^2
=
27(t^m+1+\alpha t)(t^m+1-\alpha t),
\qquad \alpha^2=-4/27.
$$

The two factors have disjoint roots. A repeated root of either would give

$$
1=|\alpha|(1-1/m)(|\alpha|/m)^{1/(m-1)}<1,
$$

an impossibility. Thus the remaining $12n-10$ singular fibers are nodal.

The $II^*$ components disjoint from the zero section span $E_8(-1)$ orthogonally to the section $B'$ and fiber $F'$. These standard Weierstrass and fiber-lattice facts are in [Schütt–Shioda, §§4.5, 6.4–6.5](https://arxiv.org/html/0907.0298). Their Theorems 6.2 and 6.12 also give torsion-free $\operatorname{NS}(X')$ and $\operatorname{Pic}^0(X')=0$, hence $H_1(X',\mathbb Z)=0$ by the exponential sequence and universal coefficients.

For every integer $M\ge0$, this algebraic lattice contains a class $a$ with

$$
aB'=aF'=0,\qquad a^2=-2M.
\tag{6}
$$

Indeed, write $M=r_1^2+\cdots+r_4^2$ by the four-square theorem. The vector $(r_1,r_1,\ldots,r_4,r_4)$ lies in $D_8\subset E_8$ and has norm $2M$.

Unlike a bounded-height section construction, (6) has no restriction on $M$. The already established formula for sectioned surfaces with arbitrary singular fibers evaluates every algebraic sector on $X'$.

## Matching arbitrary fiber degree and square

First tensor the target determinant by a sufficiently large power of an ample line bundle so that

$$
d=cF>0.
$$

Normalized tensor invariance, with the invariant vertical term subtracted, makes this harmless. Write $x=c^2$. Wu's identity gives $x\equiv nd\pmod2$, so $x+nd^2$ is even.

Choose $M\ge0$ satisfying

$$
M\equiv-\frac{x+nd^2}{2}\pmod d,
$$

choose $a$ as in (6), and set

$$
l=\frac{x+nd^2+2M}{2d},
\qquad
b=dB'+lF'+a.
$$

Then $l$ is integral and

$$
\boxed{bF'=d,\qquad b^2=x.}
\tag{7}
$$

Consequently $bK_{X'}=cK_X=(n-2)d$. No algebraic degree-one class on $X$ has been used.

## Coprime blowup comparison

Blow up a point on each surface, with exceptional classes $e,e'$. For arbitrary ample integral classes $A,A'$, choose

$$
\widehat H=2L\pi^*A-e,\qquad
\widehat H'=2L'\pi'^*A'-e'
$$

ample. The determinants $\pi^*c+e$ and $\pi'^*b+e'$ have odd polarization degree.

For each fixed second Chern number $N$, tensor both determinants by the same large fiber power:

$$
\widehat c_j=\pi^*c+e+2jF,\qquad
\widehat b_j=\pi'^*b+e'+2jF',
\qquad C_2=N+jd.
$$

Both squares are $x-1+4jd$, their canonical pairings are $(n-2)d-1$, and their virtual dimensions are $4N-x-3n+1$. Their common sheaf Euler characteristic is

$$
2n+\frac{x-(n-2)d}{2}-N+jd.
$$

Because $d>0$, this is positive for $j\gg0$. The determinant degrees grow because an ample class pairs positively with the fiber. Thus all positivity and strict-slope hypotheses of the proved Mochizuki formula hold, with all SW classes included. Odd polarization degree gives stable equals semistable.

The corresponding basic classes upstairs are $\ell F+\epsilon e$ and $\ell F'+\epsilon e'$. Their seven universal inputs coincide:

$$
\left(
-\epsilon,\ \ell d-\epsilon,\ x-1+4jd,\
-\epsilon,\ (n-2)d-1,\ -1,\ n
\right).
$$

The second Chern indices and SW coefficients agree as well. The virtual Euler numbers are therefore equal. Tensoring back by the fiber powers is an actual isomorphism of the chosen stable moduli. As $N$ was arbitrary, this proves

$$
\widehat I_{X,c+e}=\widehat I_{X',b+e'}.
$$

The exact normalized exponents on both sides are $N-x/4-n+1/6$.

Subtract the proved vertical blowup relation from [the generalized total blowup theorem](general-blowup.md). This yields

$$
\mathcal B_{2,1}I_{X,c}
=
\mathcal B_{2,1}I_{X',b},
\qquad
\mathcal B_{2,1}=\frac{\Theta_{A_1,1}}{\eta^2}.
$$

Its leading term is nonzero, so formal division gives $I_{X,c}=I_{X',b}$. Formula (7) and the evaluated sectioned-surface answer give (1). Undoing the initial ample tensor shift preserves $cF\bmod2$, $c^2\bmod4$, and every normalized exponent. Full polarization invariance then establishes the stated scope. Adding (4) and dividing by two proves (2).

## Boundary of the conclusion

This proof uses a comparison between numerical inputs of two actual stable moduli problems, rather than a deformation from the target to the comparison surface. It supplies the ordinary algebraic endpoint needed in a Noether–Lefschetz family that drops the section.

The nonalgebraic fluxes of the sectionless target are not evaluated here. A valid polarized deformation/Noether–Lefschetz transport, or a direct twisted argument, is still needed for its complete PSU sum. Multiple fibers change the canonical and SW inputs and are also outside this note.
