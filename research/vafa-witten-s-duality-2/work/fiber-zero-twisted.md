# Fiber-zero twisted sector on E(3)

Date: 2026-11-15. Status: new geometric reduction and exact low-degree vanishing; awaiting independent review. The full vanishing of these twisted series is not proved.

On a sectioned $E(3)$ with integral fibers, every nonalgebraic rank-two flux of fiber degree zero is represented by one of two geometric series, according to its quadratic residue. Explicit comparison surfaces and Mochizuki's theorem then give three new vanishing coefficients. This addresses the previously unevaluated twisted part of the zero-fiber electric identity.

## Result and convention

Let $X=E(3)$ have section $B$, fiber $F$, only irreducible nodal singular fibers, and no multiple fibers. Write

$$
L=H^2(X,\mathbb Z)=\langle B,F\rangle\mathbin\perp T,
\qquad B^2=-3,\quad BF=1,\quad F^2=0.
$$

The complement $T$ is even unimodular of signature $(4,28)$. Every flux of fiber degree zero has the unique form

$$
w=dF+t\quad(d\in\mathbb F_2,\ t\in T/2T),
\qquad Q_T(t)=t^2/2\pmod2.
$$

Nontrivial Brauer class implies $t\neq0$. There are two fixed formal geometric series $Z_0,Z_1$, independent of $X,w$, such that

$$
\boxed{z_w=Z_{Q_T(t)}\qquad(w\text{ nonalgebraic},\ wF=0).}
\tag{1}
$$

Their proved lower bounds are

$$
\boxed{Z_0=O(q),\qquad Z_1=O(q^{3/2}).}
\tag{2}
$$

Here the $O$ notation refers only to formal exponent support. It asserts neither convergence nor a coefficient-growth bound. More explicitly, the virtual Euler numbers vanish at virtual dimensions $3$ for $Q_T=0$, and $1,5$ for $Q_T=1$. All negative virtual dimensions contribute zero as usual. The first not-evaluated virtual dimensions are respectively $7$ and $9$.

## Coprime transport after a fiber shift

The [translation result](elliptic-monodromy.md) gives $z_{w+F}=z_w$ for a nonalgebraic flux with $wF=0$. It is therefore enough to use $w=F+t$, for which $wB=1\pmod2$.

In a family retaining the marked section and the fiber, choose

$$
H=B+\beta F,\qquad\beta>3.
$$

This is ample on every surface with integral fibers, and $wH=1\pmod2$ throughout the family. The original coprime deformation-invariance theorem in [van Bree–Gholampour–Jiang–Kool, §4.3](../input/arxiv-2308.02288v2/source/main.tex) now applies to the complete PGL virtual-Euler series, including fibers where the Brauer class becomes trivial. At such a fiber its ordinary untwisting is stable because the polarization degree is odd.

This uses coprimality with the ample polarization, not coprimality of rank and fiber degree. The latter is zero here, so the separate Yoshioka Hilbert-scheme theorem cannot be applied.

## Actual monodromy orbit

[Lönne, *Monodromy groups of regular elliptic surfaces*, Proposition 1](https://arxiv.org/pdf/math/0006231) constructs a projective family with marked section and fiber whose monodromy contains reflection in every class of square $-2$ in the even unimodular corank-two Milnor lattice. This lattice is $T$: its vanishing cycles are orthogonal to $B,F$, and both lattices are unimodular of the same rank. The marked-section deformation connectedness used on page 9 transports this subgroup to any sectioned $E(3)$.

For the present comparison one works inside the connected parameter space of smooth Weierstrass models with integral fibers. The explicit surfaces below belong to this space. Monodromy loops omit the singular surface fibers of the degeneration, so a degeneration realizing a reflection does not require evaluating a moduli invariant on a singular surface.

The reduction of this genuine monodromy group is transitive on each nonzero $Q_T$-shell of $T/2T$. Here is an elementary lattice argument, avoiding an assumption about the full orthogonal group.

Write $T=U\perp M$ with a hyperbolic pair $e,f$ in $U$.

* Every class $v\in T/2T$ with $Q_T(v)=1$ lifts to a root of square $-2$. If one hyperbolic coordinate is odd, lift it to $1$, lift the $M$ component to $m$, and choose the other coordinate to be $-1-m^2/2$. The quadratic congruence gives its required parity. If both hyperbolic coordinates vanish, choose $m\in M$ pairing oddly with $v$, reflect in $e+(-1-m^2/2)f+m$, and apply the preceding construction to the resulting class with an odd hyperbolic coordinate; reflecting back gives the desired root lift.
* Root reflections therefore induce every finite orthogonal transvection $x\mapsto x+(xv)v$ with $Q_T(v)=1$.
* For nonzero $x,y$ of equal quadratic value, if $xy=1$, transvection by $x+y$ sends $x$ to $y$. If $xy=0$ and $x\neq y$, choose $z$ with $xz=yz=1$ and $Q_T(z)=Q_T(x)$. Such a $z$ exists: the two linear conditions define an affine subspace with direction dimension $30$, and the quadratic form cannot be constant there, since that would make its direction totally isotropic for a nondegenerate alternating form whose maximal isotropic dimension is $16$. Two transvections then connect $x$ to $y$.

Thus the coprime transport of the preceding section identifies the complete series for $F+t$ whenever $t\neq0$ and $Q_T(t)$ agrees. Together with the fiber shift, this proves the two-series reduction (1) once one geometric representative of each shell is chosen.

## Explicit comparison surface

Use an affine coordinate $u$ on $\mathbb P^1$ and the Weierstrass equation $y^2=x^3+A(u)x+C(u)$, with zero section $B$.

| Quadratic shell | $A(u)$ | $C(u)$ | Additional section $P$ | $B\cdot P$ |
| --- | --- | --- | --- | --- |
| $1$ | $u^{12}+u+1$ | $1$ | $(0,1)$ | $0$ |
| $0$ | $u^{12}+u^3+u^2$ | $1+u^6-u^{10}-u$ | $(u^{-2},(1+u^6)u^{-3})$ | $1$ |

Both have Weierstrass line bundle $\mathcal O_{\mathbb P^1}(3)$. The degree of $4A^3+27C^2$ is $36$, its leading coefficient is $4$, and its gcd with its derivative is $1$. Therefore the fiber at infinity is smooth and the 36 finite singular fibers are nodal and irreducible. The total minimal surface is smooth, has $\chi(\mathcal O)=3$, and is an allowed $E(3)$.

These polynomial identities are reproduced by [section-model.py](section-model.py), using

```
uv run --with sympy python research/vafa-witten-s-duality-2/work/section-model.py
```

The check gives point-equation residual zero and discriminant gcd one for both surfaces. This exact calculation verifies the surface construction; it is not a numerical VW-invariant computation.

The first section is affine at every finite point and remains affine after $x_\infty=u^{-6}x$, $y_\infty=u^{-9}y$, so it is disjoint from $B$. The second has its only pole at $u=0$; there the elliptic formal parameter is $-x/y=-u/(1+u^6)$, with a simple zero, so it meets $B$ once. At infinity it again has finite Weierstrass coordinates and does not meet $B$.

Define on each surface

$$
a=P-B-(3+B\cdot P)F.
$$

Then $aB=aF=0$ and

$$
a^2=-6-2B\cdot P.
$$

Thus the two examples supply $a_1^2=-6$ and $a_0^2=-8$. Their residues are nonzero in $T/2T$. This is immediate for $a_1$. If $a_0=2v$, primitivity of the integral $(1,1)$ lattice makes $v$ algebraic with $vB=vF=0$ and $v^2=-2$. Riemann–Roch gives $\chi(\mathcal O(v))=2$, while neither $v$ nor $K_X-v$ can be effective: a fiber-degree-zero effective divisor is a sum of irreducible fibers and has square zero. This contradiction excludes divisibility by two.

## Vanishing coefficient

On the comparison surface choose the algebraic determinant

$$
c=a_\epsilon+mF,\qquad m>2\text{ odd},
$$

representing $F+a_\epsilon$. With $H=B+\beta F$ one has $cH=m$ and $KH=1$. Hence rank and polarization degree are coprime, and $cH>2KH$.

Apply the proved Mochizuki expression used in [the horizontal note](elliptic-horizontal.md). Its Seiberg–Witten classes are $0,F$ with coefficients $1,-1$. Since $cF=0$, the seven universal numerical inputs, the explicit Euler-characteristic exponents, and the explicit powers of the second-Chern variable agree for the two SW classes. They cancel exactly. The remaining numerical hypothesis is $\chi(E)>0$.

Writing $N=c_2(E)$ gives the following ranges:

| Shell | $c^2$ | $\chi(E)$ | $\operatorname{vd}$ | Positive-dimension vanishing |
| --- | --- | --- | --- | --- |
| $1$ | $-6$ | $3-N$ | $4N-3$ | $N=1,2$, hence $\operatorname{vd}=1,5$ |
| $0$ | $-8$ | $2-N$ | $4N-1$ | $N=1$, hence $\operatorname{vd}=3$ |

At these determinants the vertical contribution vanishes because their flux lies outside $\langle F\rangle$. Their normalized virtual-Euler series are therefore also the complete algebraic flux sectors. Coprime PGL deformation invariance and the monodromy orbit argument transfer the vanishing to every initially nonalgebraic flux of the same shell.

With the vacuum factor $q^{-3/4}$, the two series can be written

$$
Z_1=\sum_N e^{\rm vir}(M(a_1+mF,N))q^{N-3/2},
\qquad
Z_0=\sum_N e^{\rm vir}(M(a_0+mF,N))q^{N-1}.
$$

The table and negative-virtual-dimension vanishing give (2). At the next coefficients, $\chi(E)=0$; the argument does not extend past that boundary. Twisting by an ample divisor changes the universal inputs, so it does not preserve the identical-summand proof.

## Zero-electric reduction

Now specialize to a very general $X$ with $\operatorname{NS}(X)=\langle B,F\rangle$. The even-unimodular Gauss sum on $T/2T$ is $2^{16}$. Therefore the numbers of nonalgebraic fiber-degree-zero fluxes in the two shells are

$$
M_0=2^{32}+2^{16}-2,\qquad M_1=2^{32}-2^{16}.
$$

The factor two records the coefficient of $F$; the subtraction removes the two algebraic fluxes $0,F$. The complete twisted fiber-degree-zero aggregate is

$$
\boxed{\sum_{\substack{w\notin A\\wF=0}}z_w=M_0Z_0+M_1Z_1.}
\tag{3}
$$

Let $J=I_0+I_F$ and $D_0=\eta(\tau/2)^{-36}$. The [evaluated nonzero-degree sectors](elliptic-coprime-degree.md) give $\sum_{wF=1}z_w=2^{32}D_0$. The known vertical terms obey $V_0+V_F=0$. Hence the zero-fiber electric functions reduce formally to

$$
\boxed{
F^{\rm PSU}_0=J+2^{32}D_0+M_0Z_0+M_1Z_1,
\qquad
F^{\rm PSU}_F=J-2^{32}D_0+M_0Z_0+M_1Z_1.
}
\tag{4}
$$

This determines their difference and confines their new common twisted contribution to two geometric series whose leading terms vanish as above. Their individual analytic continuations remain unproved.

If the target S-identities hold, adding their $c=0,F$ instances requires, after continuation,

$$
J(-1/\tau)=-4\left(\frac{2\tau}{i}\right)^{-18}
\bigl(J(\tau)+M_0Z_0(\tau)+M_1Z_1(\tau)\bigr).
$$

This is a remaining target, not a proven identity. In particular, proving the stronger horizontal vanishing $J=0$ would make this target require both $Z_0=0$ and $Z_1=0$, since their integer and half-integer exponent supports are disjoint. The coprime-fiber Hilbert-scheme theorem provides no such vanishing at fiber degree zero.
