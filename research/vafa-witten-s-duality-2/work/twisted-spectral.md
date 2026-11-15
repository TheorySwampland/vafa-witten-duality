# Twisted smoothness and the quadratic endomorphism cover

Date: 2026-11-15. Status: new deductions with complete arguments, awaiting independent review. This note proves obstruction vanishing for every nontrivial rank-two Brauer sector on a very general $E(3)$, and constructs a positive-genus quadratic endomorphism cover in even geometric fiber degree. It does not infer Euler vanishing from smoothness alone.

## Result

Let $f:X\to\mathbb P^1$ be a very general sectioned $E(3)$ with integral fibers, let $F$ denote its fiber class, and write $K_X=F$. Choose $X$ in the very general locus of Ulmer's theorem. Let $0\ne\alpha\in\operatorname{Br}(X)[2]$, and let $E$ be an $\alpha$-twisted torsion-free sheaf of rank two. Then

$$
\boxed{\operatorname{Hom}_X(E,E\otimes K_X)_0=0,
\qquad \operatorname{Ext}^2_X(E,E)_0=0.}
\tag{1}
$$

Consequently, every fixed-determinant moduli space of these sheaves is smooth of the expected dimension, and its virtual Euler number equals its ordinary Euler characteristic. This applies to every charge, including non-locally-free points of the compactification. No restriction on fiber degree is needed for (1).

If the geometric fiber degree is even, set $k=\mathbb C(\mathbb P^1)$ and $A=X_\eta$. There is a quadratic field extension $L_E/k$ such that

$$
\boxed{\operatorname{End}_{A}(E_\eta)=L_E,
\qquad g(C_E^\nu)\ge1,}
\tag{2}
$$

where $C_E^\nu$ is the smooth projective curve with function field $L_E$. The corresponding integral order on the base has the form

$$
f_*\mathcal E nd(E)
=\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-d),
\qquad d\ge2,
\tag{3}
$$

with multiplication determined by a nonsquare section of $\mathcal O_{\mathbb P^1}(2d)$. Its relative spectrum is an integral double cover of arithmetic genus $d-1$. At $d=2$ this cover is a smooth elliptic curve.

For a flux with $wF=0$, untwist only on the geometric generic fiber $A_{\overline k}$, where the Brauer class vanishes. The resulting rank-two bundle has even degree $2m$; tensoring by a line bundle of degree $-m$ normalizes its degree to zero. This line bundle need not descend to $k$, and no trivialization of the nonzero class $\alpha_\eta$ on $A$ is asserted. This is the even-degree sector used in [the two-shell reduction](fiber-zero-twisted.md). Untwisting and tensoring do not change the geometric endomorphism algebra, so the normalization suffices for Atiyah's classification below.

## Rational quadratic extensions cannot split the Brauer class

Ulmer proves that a very general sectioned elliptic surface of height at least three has no rational multisection other than the zero section. In function-field language, its generic elliptic curve satisfies

$$
A(L)=\{0\}
\quad\text{for every finite extension }L/k
\text{ with }L\cong\mathbb C(u).
\tag{4}
$$

The exact primary reference is [Ulmer, *Rational curves on elliptic surfaces*, Theorem 1.2](https://arxiv.org/abs/1407.7845), J. Algebraic Geometry 26 (2017), 357–377.

The restriction $\alpha_\eta\in\operatorname{Br}(A)$ is nonzero: otherwise its image in $\operatorname{Br}(\mathbb C(X))$ would vanish, contradicting injectivity of the Brauer group of a smooth integral variety into that of its function field.

Tsen's theorem gives $\operatorname{Br}(k)=0$, and the same holds for every finite extension of $k$. See [the Stacks Project, Theorem 59.67.10 and Lemma 59.67.11](https://stacks.math.columbia.edu/tag/0A2M). The section of $A$ and the Leray spectral sequence give the natural isomorphism

$$
\Theta_k:\operatorname{Br}(A)/\operatorname{Br}(k)
\xrightarrow{\sim}H^1(k,A).
\tag{5}
$$

[Ramachandran–Rosenberg, *Derived categories of curves of genus one and torsors over abelian varieties*, Theorem 1 and its proof in §1](https://arxiv.org/html/2212.14497v2), states (5), including its naturality. Let $T_\alpha$ be the nontrivial $A$-torsor corresponding to $\alpha_\eta$.

Suppose $L/k$ is quadratic, $L\cong\mathbb C(u)$, and $\alpha_\eta$ vanishes on $A_L$. Naturality of (5) says that $T_\alpha(L)$ is nonempty. Choose $P\in T_\alpha(L)$ and let $\sigma$ generate $\operatorname{Gal}(L/k)$. The difference $\sigma(P)-P$ is a point of $A(L)$. Equation (4) makes this difference zero. Thus $P$ is Galois-invariant and descends to a $k$-point of $T_\alpha$, a contradiction. We have proved

$$
\boxed{\alpha_\eta|_{A_L}\ne0
\quad\text{for every rational quadratic extension }L/k.}
\tag{6}
$$

In particular, every quadratic extension which does split $\alpha_\eta$ is the function field of a curve of positive genus. Equivalently, a genus-one torsor representing $\alpha_\eta$ has no rational bisection. This deduction uses an actual torsor and its Galois difference; it does not assume that a rational curve on a torsor is already a rational curve on its Jacobian.

## Obstruction vanishing

A rank-one twisted torsion-free sheaf on a smooth integral scheme trivializes its Brauer class: on the generic point it is a twisted line, and injectivity into the function-field Brauer group finishes the argument. Hence neither $X$ nor $A$ admits a rank-one $\alpha$-twisted torsion-free sheaf.

Let

$$
\phi:E\longrightarrow E\otimes K_X
$$

be trace-free. Determinants can be taken on the locally free locus and extended across its finite complement. Cayley–Hamilton gives

$$
\phi^2=q\,\operatorname{id}_E,
\qquad q=-\det(\phi)\in H^0(X,K_X^{\otimes2}).
\tag{7}
$$

Since $K_X=f^*\mathcal O_{\mathbb P^1}(1)$ and $f_*\mathcal O_X=\mathcal O_{\mathbb P^1}$,

$$
H^0(X,K_X^{\otimes2})
=H^0(\mathbb P^1,\mathcal O_{\mathbb P^1}(2)).
\tag{8}
$$

Choose a rational trivialization of $\mathcal O_{\mathbb P^1}(1)$, so that $q$ becomes an element of $k$. If $\phi$ is nonzero, its restriction to the generic fiber is nonzero: a morphism into a torsion-free sheaf cannot be supported on finitely many fibers.

* If $q=0$, the nonzero nilpotent map $\phi_\eta$ has a rank-one twisted image on $A$, which is impossible.
* If $q$ is a nonzero square in $k$, the two eigenvalues lie in $k$. The trace-free, nonzero map has a rank-one twisted eigensheaf, again impossible.
* If $q$ is nonsquare, let $L=k(\sqrt q)$. Its two eigensheaves on $A_L$ have rank one, so $\alpha_\eta|_{A_L}=0$.

The last alternative contradicts (6). Indeed, (8) makes the normalized double cover $y^2=q$ a rational curve: a nonsquare section of $\mathcal O(2)$ has a branch divisor of degree two, and Riemann–Hurwitz gives genus zero. Zeros of even order do not contribute to the branch divisor. Thus every alternative for a nonzero $\phi$ is excluded, proving the first equality in (1).

Twisted Serre duality identifies the dual of $\operatorname{Ext}^2(E,E)_0$ with $\operatorname{Hom}(E,E\otimes K_X)_0$. This proves the second equality.

The nontrivial Brauer class and minimal rank also imply automatic stability for every polarization: a proper subsheaf of smaller positive rank would have rank one. Hence the fixed-determinant moduli problem has no strictly semistable sheaves. Its trace-free obstruction space vanishes at every point, while trace-free infinitesimal automorphisms vanish by stability. The standard perfect obstruction theory is therefore its ordinary smooth tangent theory. In particular,

$$
[M]^{\mathrm{vir}}=[M],\qquad
T_M^{\mathrm{vir}}=T_M,\qquad
e^{\mathrm{vir}}(M)=e(M).
\tag{9}
$$

These statements concern the complete proper moduli space, rather than only its bundle open. They permit ordinary constructible Euler integration in a subsequent spectral argument. Smoothness alone does not imply that the last quantity is zero.

## Generic endomorphism field

Now suppose the geometric fiber degree is even. The twisted vector bundle $E_\eta$ is geometrically semistable. Otherwise the first term of its geometric Harder–Narasimhan filtration is a rank-one subbundle. Uniqueness descends this term, with the twisted descent data of $E_\eta$, to a rank-one $\alpha_\eta$-twisted sheaf on $A$, which is impossible. This descent concerns the Harder–Narasimhan subobject; it does not require the geometric degree-normalizing line bundle to descend.

Set

$$
D=\operatorname{End}_{A}(E_\eta).
$$

This finite-dimensional $k$-algebra is a division algebra. A nonzero endomorphism with determinant zero would have rank-one twisted image. If its determinant is nonzero, it is an element of $H^0(A,\mathcal O_A)=k^*$, and Cayley–Hamilton supplies an inverse.

Let $L$ be the center of $D$. It is a finite extension of $k$, so Tsen gives $\operatorname{Br}(L)=0$. Consequently the central division algebra $D$ is just $L$: it is a commutative field. Since the characteristic is zero,

$$
D\otimes_k\overline k
$$

is a reduced commutative algebra. Proper flat base change identifies it with $\operatorname{End}(E_{\overline\eta})$.

Untwist $E_{\overline\eta}$ and tensor by a line bundle of minus half its degree. Atiyah's degree-zero classification leaves three possibilities for this normalized geometric bundle:

$$
L_1\oplus L_2\quad(L_1\not\cong L_2),
\qquad L_1\oplus L_1,
\qquad L_1\otimes F_2,
\tag{10}
$$

where $F_2$ is the nonsplit extension of $\mathcal O_A$ by itself. See [Atiyah, *Vector bundles over an elliptic curve*, Theorem 5](https://math.berkeley.edu/~nadler/atiyah.classification.pdf), pp. 432–433. The last two cases have endomorphism algebras $M_2(\overline k)$ and $\overline k[\varepsilon]/(\varepsilon^2)$ respectively, so they are excluded. The remaining algebra is $\overline k\times\overline k$, proving

$$
D=L_E,\qquad [L_E:k]=2.
\tag{11}
$$

The two eigensummands over $L_E$ are rank-one twisted sheaves. Thus $L_E$ splits $\alpha_\eta$. By (6), its smooth projective curve has positive genus. This proves (2). It also excludes repeated generic spectral support in the nontrivial Brauer sector, whereas such support genuinely occurs in the untwisted stable example in [the earlier spectral note](elliptic-spectral.md).

## Integral endomorphism order

The coherent sheaf

$$
\mathcal A_E=f_*\mathcal E nd(E)
$$

is torsion-free of rank two on $\mathbb P^1$, hence locally free. Its generic algebra is the field (11). Trace gives a splitting

$$
\mathcal A_E=\mathcal O_{\mathbb P^1}\oplus\mathcal A_{E,0},
\qquad \mathcal A_{E,0}\cong\mathcal O_{\mathbb P^1}(-d).
\tag{12}
$$

Global stability gives $H^0(\mathcal A_{E,0})=0$, so $d\ge1$. Projection formula and (1) strengthen this to

$$
0=H^0(\mathcal A_{E,0}(1))
=H^0(\mathcal O_{\mathbb P^1}(1-d)),
\qquad d\ge2.
\tag{13}
$$

The algebra is commutative because its generic algebra is a field and its underlying sheaf is torsion-free. Cayley–Hamilton makes multiplication of two trace-free elements scalar. Thus (12) is the quadratic algebra defined by a section

$$
q_E\in H^0(\mathbb P^1,\mathcal O_{\mathbb P^1}(2d)),
\qquad z^2=q_E,
\tag{14}
$$

which is nonsquare in $k$. Its relative spectrum is an integral finite flat double cover $C_E\to\mathbb P^1$. Since

$$
\chi(\mathcal O_{C_E})
=\chi(\mathcal O_{\mathbb P^1})+
\chi(\mathcal O_{\mathbb P^1}(-d))=2-d,
$$

its arithmetic genus is $d-1$. Its normalization has genus at least one by (2). For $d=2$, arithmetic and geometric genus both equal one, so $C_E$ is smooth; equivalently $q_E$ has four simple zeros.

This order is defined directly from $E$, including its torsion-free boundary points. It supplies a concrete double-cover parameter for a Picard-action proof of ordinary Euler vanishing, without requiring a relative Fourier–Mukai description of the compactification. Establishing the action and its stabilizer on the corresponding constructible strata is a separate step.
