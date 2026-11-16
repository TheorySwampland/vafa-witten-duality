# Uniform nilpotence at a perverse wall

Date: 2026-11-15. Status: new numerical support bound and a conditional properness reduction, awaiting independent review. The final identification with the desired operational master space remains to be established.

## Setting

Let $p:Y\to X$ be the blowup of a smooth projective surface at $x$, with exceptional curve $C$. Put $V=\operatorname{Tot}K_Y$ and use the contraction $q:V\to Z$ and the relative perverse heart from [the heart note](perverse-higgs-heart.md). Write $H=p^*H_0$ for the pullback of an ample integral divisor. It is big and nef, and $HC=0$.

At the first wall, the common heart has relative generator

$$
P_1=\mathcal O_V\oplus\rho^*\mathcal O_Y(C),
\qquad \rho:V\to Y.
$$

Let $\mathcal A=q_*\mathcal E nd(P_1)$, and let $e_0$ be the idempotent corresponding to $\mathcal O_V$. The wall semigenerator is this idempotent, possibly tensored with a fixed base vector bundle. Its Hilbert polynomial is the Hilbert polynomial of the $e_0$ component on $X$.

The argument below applies to a module wall stability with these two explicit features:

* A rank-zero submodule with nonzero $e_0$ Hilbert polynomial destabilizes a positive-rank object. Rank-zero objects with zero $e_0$ component are allowed exceptional factors.
* For positive-rank submodules, the leading comparison is the ordinary $H$-slope comparison. The exceptional parameter and framing comparisons occur at later orders.

These are the wall prescriptions furnished on the surface by Yoshioka's categorical-wall construction. The main construction must verify that the chosen threefold module and flag stability has exactly these properties. No pushforward of a $K_Y$-Higgs field to a $K_X$-Higgs field is used.

## Coherence and the wall idempotent

First, positive-rank wall-semistable objects of the common threefold heart are actual coherent sheaves on $V$.

Indeed, write $F=H^{-1}(\mathcal E)$ for the negative ordinary cohomology of a perverse object. The canonical triangle gives a perverse subobject $F[1]\subset\mathcal E$. The sheaf $F$ is supported on the exceptional curve. The negative-cohomology torsion class, tested against the two summands of $P_1$, satisfies

$$
q_*F=0,\qquad q_*(F\otimes\rho^*\mathcal O_Y(-C))=0.
$$

If $F\ne0$, let $\ell>0$ be its generic curve multiplicity. There is no nonzero zero-dimensional sheaf in this torsion class. Riemann–Roch on a sheaf with proper one-dimensional support gives

$$
\chi(F)=\chi(F(-C))-\ell<0,
$$

because $\chi(F(-C))=-h^1(F(-C))\le0$ and $\mathcal O_Y(C)|_C=\mathcal O_C(-1)$. Hence $R^1q_*F\ne0$. The perverse subobject $F[1]$ has rank zero and positive $e_0$ Hilbert polynomial, contradicting the wall stability. Therefore $F=0$.

Let $M$ be the corresponding $\mathcal A$-module. Its maximal torsion submodule as an $\mathcal O_X$-module is automatically an $\mathcal A$-submodule: $\mathcal O_X$ acts centrally. Since the idempotent is exact, its $e_0$ component is precisely the torsion in $e_0M$. The first wall-stability property therefore gives

$$
e_0M\text{ is torsion-free on }X.
\tag{1}
$$

The compact support of $\mathcal E$ makes $E=\rho_*\mathcal E$ a coherent Higgs sheaf on $Y$. Since $\rho$ and $Z\to X$ are affine, the $e_0$ component identifies with $Rp_*E$. Membership in the module heart makes it concentrated in degree zero. Consequently,

$$
R^1p_*E=0,\qquad p_*E\text{ is torsion-free}.
\tag{2}
$$

In particular, $E$ has no zero-dimensional subsheaf, and its ordinary torsion is supported on $C$. These conclusions are weaker than ordinary semistability of $p_*E$, which is not asserted or needed.

For the $m,m+1$ wall, perform the same argument after replacing $E$ by $E(-mC)$. Thus (2) applies to that twist. These conditions are consequences of the stated wall prescription, rather than additional assumptions about base coprimality.

## Leading slope of the torsion-free quotient

Let $T\subset E$ be ordinary torsion and let $F=E/T$. The Higgs field preserves $T$, so $F$ is a torsion-free $K_Y$-valued Higgs sheaf.

The second wall-stability property implies that $(F,\phi_F)$ is slope-semistable for the big and nef divisor $H$. To see this, take a $\phi_F$-invariant saturated subsheaf $F'\subset F$ with positive rank. Away from $C$, the perverse heart is the ordinary Higgs category, so $F'$ gives a submodule $N_U\subset M_U$. Extend it by

$$
N=\ker\bigl(M\longrightarrow j_*(M_U/N_U)\bigr),
$$

where $j$ denotes the complement of the contracted point. This is a coherent $\mathcal A$-submodule because $\mathcal A$ is Noetherian and it is a submodule of the coherent module $M$. It has the prescribed restriction away from $C$; any change of first Chern class is exceptional and therefore has zero intersection with $H$.

The module functor does not change this slope comparison. If the relative generator has rank $s$, its ordinary sheaf transform away from $x$ has

$$
\operatorname{rk}=sr,
\qquad
c_1H=s(c_1(F)H)-r(c_1(P_{mathrm{base}})H).
$$

Thus its reduced slope differs from $\mu_H(F)$ by the fixed quantity $-\mu_H(P_{mathrm{base}})$. That quantity cancels between an object and a subobject. Exceptional twists also have zero $H$-degree. A subsheaf $F'$ with $\mu_H(F')>\mu_H(F)$ would therefore produce a destabilizing submodule $N$, a contradiction.

This extension argument is necessary: an ordinary coherent subsheaf need not itself be a subobject of the chosen perverse heart. It also avoids the generally false claim that the Higgs field descends through $p_*$ to the canonical bundle of the base.

## Exceptional torsion bound

Set

$$
D(E):=c_1(E)^2-2r\operatorname{ch}_2(E)
=2r c_2(E)-(r-1)c_1(E)^2,
$$

$$
k=c_1(E)C,\qquad k_m=k+rm.
$$

Twisting by $\mathcal O_Y(-mC)$ preserves $D(E)$. Apply (2) to $E'=E(-mC)$, and let $T'$ and $F'$ be its ordinary torsion and torsion-free quotient. Write $c_1(T')=\ell C$. Since $p_*T'=0$,

$$
\chi(T')=-h^1(T')\le0.
$$

Using $K_YC=-1$ gives

$$
\chi(T')=\operatorname{ch}_2(T')+\frac{\ell}{2},
\qquad
\operatorname{ch}_2(T')\le-\frac{\ell}{2}.
\tag{3}
$$

The discriminant identity is consequently

$$
\begin{aligned}
D(F')
&=D(E)-2\ell k_m-\ell^2+2r\operatorname{ch}_2(T')\\
&\le D(E)-\ell^2-(2k_m+r)\ell.
\end{aligned}
\tag{4}
$$

The Higgs discriminant proof in [the bound note](higgs-bound.md) applies to the big and nef polarization $H$ as well. Its ingredients are the ordinary $H$-Harder–Narasimhan filtration, slope-gap bounds, and Hodge index. Ordinary Bogomolov for big-nef slope-semistable factors follows by perturbing $H$ to an ample divisor: the ample HN factors of a sufficiently small perturbation have the same $H$-slope, and the differences of their normalized first Chern classes lie in $H^\perp$, where the intersection form is negative definite. The usual discriminant identity then gives nonnegativity. The slope-gap proof is unchanged.

It follows that

$$
D(F')\ge-\mathcal C_H,
\qquad
\mathcal C_H=\frac{r^2(r^2-1)}{12}
\frac{\max\{K_YH,0\}^2}{H^2}.
\tag{5}
$$

Combining (4) and (5) yields the numerical bound

$$
\boxed{\ell^2+(2k_m+r)\ell\le D(E)+\mathcal C_H.}
\tag{6}
$$

Thus $\ell$ is bounded at the fixed charge and fixed wall. Explicitly, with $a=2k_m+r$ and $b=D(E)+\mathcal C_H$, any nonempty moduli problem satisfies

$$
\ell\le
\left\lfloor\frac{-a+\sqrt{a^2+4b}}2\right\rfloor.
\tag{7}
$$

For rank two, $\mathcal C_H=(K_YH)^2/H^2$ when $K_YH\ge0$. If the ordinary underlying quotient is slope-semistable, one can use the stronger constant $\mathcal C_H=0$; that stronger assumption is unnecessary for (6).

## Exact bound in the E(3) problem

For the present rank-two problem the constant can be removed. Take $H_0=B+\beta F$ with integral $\beta>3$. Then $K_YH=1$. Every charge obtained from determinant $kC$ by exceptional wall operations has $c_1H=0$.

Let $F$ be a rank-two Higgs-slope-semistable torsion-free quotient at such a charge. If its underlying sheaf were slope-unstable, a saturated rank-one destabilizing subsheaf $L$ would satisfy the integer inequality $c_1(L)H\ge1$. Higgs semistability forces the induced map

$$
L\longrightarrow(F/L)\otimes K_Y
$$

to be nonzero. A nonzero map between rank-one torsion-free sheaves gives an effective divisor class, whose intersection with the nef class $H$ is nonnegative. It would therefore require

$$
2c_1(L)H\le K_YH=1,
$$

a contradiction. Thus the underlying rank-two quotient is ordinary $\mu_H$-semistable. Rank-one factors need no argument. The same applies to positive-rank factors on the wall, whose common leading slope is zero.

Consequently the exact bound here is

$$
\boxed{\ell^2+(2k_m+2)\ell\le D(E),
\qquad \phi^{2+\ell}=0.}
\tag{10}
$$

The ordinary pushforwards are also slope-semistable: the difference between $p_*E(-mC)$ and the pushforward of its torsion-free quotient is zero-dimensional. This supplies ordinary surface slope boundedness for the relevant positive-rank families. Together with the finite exceptional multiplicity bound, it avoids introducing a new unbounded Higgs parameter into the regularity step. The framed/master GIT identification below is still a separate requirement.

## Uniform nilpotence for every relevant torus

Let $t$ denote Higgs scaling and $s$ the auxiliary wall action. For

$$
w=t^\mu s^\nu,\qquad \nu\ne0,
$$

the identity component $T_w$ of $\ker w$ projects nontrivially onto the Higgs torus. Hence the Higgs character restricts nontrivially to $T_w$.

At a $T_w$-fixed moduli point, pass to a finite torus cover if necessary to linearize the underlying object. The induced action on $Y$ is trivial, while $\phi$ shifts its weight decomposition by a nonzero character. A coherent equivariant sheaf on a scheme with trivial torus action has finitely many weight summands. Consequently $\phi$ is nilpotent. This argument establishes nilpotence, but does not yet bound its order.

At the generic point of $Y$, $E$ has rank $r$, so $\phi^r$ vanishes there and its image lies in $T$. At the generic point of $C$, $T$ has length $\ell$ over the transverse discrete valuation ring. A nilpotent endomorphism of a module of length $\ell$ has nilpotency order at most $\ell$: a nonzero image chain decreases length strictly until it reaches zero. Thus $\phi^{r+\ell}$ vanishes generically along $C$ as well. Its remaining image is zero-dimensional, but (2) excludes zero-dimensional subsheaves of $E$. Therefore

$$
\boxed{\phi^{r+\ell}=0.}
\tag{8}
$$

Equations (7)–(8) give a bound independent of $\mu$ and $\nu$. They use the numerical charge, wall index, and polarization only. Pure exceptional factors $S_m^{\oplus j}$ have zero Higgs field by [the mixed-Higgs calculation](perverse-higgs-heart.md).

For a finite decomposition-closed set of charges and a finite set of adjacent walls, take the maximum of these bounds. If a master object is an extension of factors with nilpotence bounds $N_1,\ldots,N_a$, its Higgs field has nilpotence bound at most $N_1+\cdots+N_a$: multiplication by that power acts trivially on every successive quotient and hence on the filtered object. Thus a finite set of allowed master filtrations also has one uniform bound. This last statement requires the master construction to supply those filtrations in the Higgs/module category; it is not a claim that arbitrary extensions of unrelated charges are bounded.

## Closed compact support and the remaining GIT gate

Let $\mathcal I_+$ be the positive-degree ideal of the Rees algebra defining $Z$. Its local generators act on a Higgs module by the fiber coordinate multiplied by the base functions $u,v$. Hence

$$
\phi^N=0\quad\Longrightarrow\quad\mathcal I_+^N M=0.
\tag{9}
$$

Only this implication is needed; no converse under derived Morita equivalence is asserted. The actions are central, so (9) is preserved by the module equivalence.

The quotient

$$
Z_N=\operatorname{Spec}_X
\left(\bigoplus_{n\ge0}K_X^{-n}I_x^n\big/\mathcal I_+^N\right)
$$

is finite over $X$, hence projective. The algebra

$$
\mathcal A_N=\mathcal A/\mathcal I_+^N\mathcal A
$$

is a finite coherent algebra over $\mathcal O_X$. The support condition is a closed algebraic condition, not merely a boundedness statement.

There is then a concrete projective parameter space for the remaining construction. After choosing a common regularity twist, use the ordinary projective Quot scheme of $\mathcal A_N\otimes\mathcal O_X(-n)^{\oplus d}$. Requiring the universal kernel to be preserved by the algebra action is closed. Relative flag schemes and projectivized master line bundles are projective over this parameter space. A GIT construction with the actual module and flag stability can therefore give a projective quotient, provided its semistability agrees with the desired moduli problem on this parameter space.

That last agreement is the remaining gate. The numerical support bound alone does not prove that the prescribed framed or master stack is the full GIT semistable locus, or that all its boundary points remain in the prescribed category. If the GIT identification is established, every $T_w$-fixed locus is contained in the same closed nilpotent parameter space, and is a closed fixed locus of the corresponding projective quotient. Its properness then follows uniformly for all $\nu\ne0$. Properness is insensitive to nilpotent thickening, so establishing the bound on geometric fixed points is enough once the finite-type GIT identification is in place.

Thus this note supplies the numerical nilpotence and compact-support step required by the operational no-poles lemma. It leaves one specific construction to complete: the equivalence between the intended common-heart framed/master stability and the projective finite-algebra GIT problem, with its compatible trace-reduced obstruction theory.
