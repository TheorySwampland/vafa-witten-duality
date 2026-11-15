# Vanishing of the charge-two horizontal coefficient

Date: 2026-11-15. **Result: $[q^{-1}]I_0=0$ on the rank-two $E(3)$ example. Awaiting independent review.** This evaluates the first previously undecided generalized semistable horizontal coefficient. It does not evaluate $c_2=4$ or prove the all-coefficient equality $I_0=I_F$.

The calculation uses the established [point-Quot model](horizontal-low-charge.md) and its horizontal virtual tangent class. Siebert's Fulton-class formula supplies the virtual-cycle comparison without requiring a splitting of the two obstruction theories.

## Input and notation

Let $X$ be the very general elliptic surface in the low-charge note, and choose a smooth canonical fiber $C\in|K_X|=|F|$. Then

$$
K_X^2=0,\qquad K_X|_C\simeq\mathcal O_C,\qquad
T_X|_C=2\mathcal O_C\quad\text{in }K^0(C).
$$

For sufficiently positive $L=H^\nu$, let

$$
G=M_L^\vee,\qquad R=\operatorname{rk}G=h^0(L)-1,\qquad
P=\operatorname{Quot}_X^2(G).
$$

Write $V=\pi_*Q$, $V_{-K}=\pi_*(QK_X^{-1})$, and

$$
\mathcal A=V\otimes V_{-K}^{\vee},\qquad
T_h=T_s-\mathcal A+2\mathcal O_P,
$$

where $T_s$ is the standard point-Quot virtual tangent bundle and $T_h$ is the horizontal pair virtual tangent bundle. The actual dimension of $P$ is $d=2R+2$, the standard virtual dimension is $d-2$, and the horizontal virtual dimension is $d-4=2R-2$. Set

$$
\alpha=c_{d-4}(T_h).
$$

The requested normalized coefficient is

$$
[q^{-1}]I_0=\frac1{2R}\int_{[P]^{\rm vir}_h}\alpha.
\tag{1}
$$

## The complete virtual-cycle comparison

[Siebert, Theorem 4.6](https://arxiv.org/abs/math/0509076v1) gives

$$
[P]^{\rm vir}
=\bigl[c(T^{\rm vir})^{-1}\cap c_F(P)\bigr]_{\operatorname{vd}}.
$$

Thus the underlying scheme and virtual tangent $K$-class determine the virtual cycle. The earlier obstruction was the loss of upper components when keeping only the standard virtual cycle, not an intrinsic need to construct a splitting of perfect obstruction theories.

Define

$$
\Gamma_s=c(T_s)^{-1}\cap c_F(P).
$$

There are no components of $\Gamma_s$ below dimension $d-2$. One way to see this is to add a positive-rank trivial obstruction bundle to the standard obstruction theory. Its virtual cycle is zero, whereas its total Chern class is unchanged; Siebert's formula then identifies each lower component with zero.

The [upper Fulton calculation](mutation-obstruction.md) gives

$$
(\Gamma_s)_{d}=[P],\qquad
(\Gamma_s)_{d-1}=\frac12[D]-\kappa[P],\qquad
(\Gamma_s)_{d-2}=[P]^{\rm vir}_s,
$$

where $D$ is the reduced cyclic-collision divisor and $\kappa$ is the norm class of $K_X$, pulled back from $\operatorname{Sym}^2X$. Since $c(T_h)^{-1}=c(\mathcal A)c(T_s)^{-1}$,

$$
\boxed{
[P]^{\rm vir}_h
=c_2(\mathcal A)[P]^{\rm vir}_s
+c_3(\mathcal A)\left(\frac12[D]-\kappa[P]\right)
+c_4(\mathcal A)[P].
}
\tag{2}
$$

[Stark, Theorem 1.1](https://arxiv.org/html/2107.08025v4#S1) identifies the standard cycle, with positive sign at length two:

$$
[P]^{\rm vir}_s=[P_C],\qquad
P_C=\operatorname{Quot}_C^2(G|_C).
\tag{3}
$$

All three terms of (2) will be retained.

## Ordered flag and collision cycle

Let $\mathfrak F$ parametrize successive length-one quotients, equivalently flags

$$
G\twoheadrightarrow Q\twoheadrightarrow Q_1,\qquad
\ell(Q)=2,\quad\ell(Q_1)=1.
$$

Write $Q_1=k_p\otimes\ell_1$ and $\ker(Q\to Q_1)=k_q\otimes\ell_2$. The proper forgetful map $f:\mathfrak F\to P$ has generic degree two. Let

$$
x_i=c_1(\ell_i),\qquad u=x_1-x_2,\qquad
k_1=p^*c_1(K_X),\quad k_2=q^*c_1(K_X).
$$

The collision divisor $E\subset\mathfrak F$, where $p=q$, maps with degree one onto $D$; a cyclic length-two quotient has a unique length-one quotient. The semisimple locus has smaller dimension and does not change either degree.

Although $\mathfrak F$ need not be smooth, its fundamental cycle and Cartier intersections suffice. Its collision divisor is smooth. More explicitly, over $Y=\mathbb P_X(G)$ with first quotient $\ell_1$ and kernel $G_0$, it is

$$
E=\mathbb P_Y(J),\qquad
0\longrightarrow\ell_1\otimes\Omega_X
\longrightarrow J\longrightarrow G_0\longrightarrow0.
\tag{4}
$$

This follows by restricting the first elementary-transform kernel to the diagonal. In local coordinates the full flag scheme is

$$
y\,a-x\,b=0
$$

in the projectivization of $I_\Delta\oplus\mathcal O^{R-1}$. For $R>1$ it can be singular along $x=y=a=b=0$; no smoothness assertion about $\mathfrak F$ is used.

Let $\mathfrak F_C$ be the flag scheme for quotients on the smooth curve $C$, and set $E_C=E|_{p\in C}$. There is an exact cycle identity

$$
\boxed{
k_1k_2[\mathfrak F]=[\mathfrak F_C]+[E_C].
}
\tag{5}
$$

The multiplicities are both one. Indeed, if $C$ is locally cut out by the first coordinate, the equations $p\in C$ and $q\in C$ set the normal difference $x$ to zero. The flag equation becomes $y\,a=0$. The component $a=0$ is the curve-quotient flag, since the normal generator acts trivially; the component $y=0$ is $E_C$. Both are reduced at their generic points. This gives (5) globally by proper Cartier intersection. It also shows

$$
f_*[\mathfrak F]=2[P],\qquad
f_*[\mathfrak F_C]=2[P_C],\qquad
f_*[E]=[D].
\tag{6}
$$

One can alternatively pull these classes to the smooth incidence resolution formed by blowing up the support diagonal and projectivizing the locally free elementary transform; the same identities result.

## Cancellation to a single smooth integral

On $\mathfrak F$ the four Chern roots of $\mathcal A$ are

$$
k_1,\quad k_2,\quad u+k_2,\quad -u+k_1.
$$

Because $k_1^2=k_2^2=0$,

$$
c_3(\mathcal A)=-(k_1+k_2)u^2,\qquad
c_4(\mathcal A)=-k_1k_2u^2.
\tag{7}
$$

On the curve flag, $K_X|_C$ is trivial, so $\mathcal A=\operatorname{End}(V)$ in $K$-theory and $c_2(\mathcal A)=-u^2$. On the collision divisor, $k_1=k_2=k$, so $c_3(\mathcal A)=-2ku^2$.

Apply the projection formula to each term of (2), using (3), (6), and (7). Pullbacks of $\alpha$ are denoted by the same letter. This yields

$$
\begin{aligned}
\int_{[P]^{\rm vir}_h}\alpha
&=-\frac12\int_{\mathfrak F_C}\alpha u^2
+\frac12\int_{\mathfrak F}\alpha\,u^2k_1k_2
-\int_{E_C}\alpha u^2\\
&=-\frac12\int_{E_C}\alpha u^2,
\end{aligned}
\tag{8}
$$

where the last equality is exactly (5). The factor $1/2$ in the last integral is therefore fixed by the generic degrees and the single excess collision component; it is not an assumed obstruction multiplicity.

## Evaluation on the elliptic collision divisor

The remaining integral in (8) is on the smooth $2R$-dimensional iterated projective bundle $E_C$. Let $G_C=G|_C$. On $Y_C=\mathbb P_C(G_C)$, equation (4) gives

$$
[J|_{Y_C}]=[G_C]+[\ell_1],
\qquad c(J)=c(G_C)c(\ell_1),
\tag{9}
$$

since $\Omega_X|_C=2\mathcal O_C$ in $K$-theory.

The universal length-two quotient has a filtration with graded pieces $k_p\ell_1$ and $k_p\ell_2$. Self-intersection along the graph of $p$ gives

$$
[R\operatorname{Hom}(Q,Q)]
=\operatorname{End}(V)\bigl(1-T_X|_C+K_X^{-1}|_C\bigr)=0.
$$

Consequently, on $E_C$,

$$
\boxed{
T_h=G_C^\vee\otimes(\ell_1+\ell_2)
-\ell_1\ell_2^{-1}-\ell_2\ell_1^{-1}.
}
\tag{10}
$$

If $g_1,\ldots,g_R$ are the formal Chern roots of $G_C$, the integral in (8) is therefore

$$
\mathcal J_R(G_C)=
\int_{E_C}
u^2\left[
\frac{\prod_{i=1}^R(1+x_1-g_i)(1+x_2-g_i)}
{(1+u)(1-u)}
\right]_{2R-2}.
\tag{11}
$$

Successive projective-bundle pushforward, using (9), makes (11) a universal homogeneous degree-one expression in the Chern classes on $C$. The tangent and normal bundles of the elliptic fiber have zero first Chern class. Hence

$$
\mathcal J_R(G_C)=a_R\deg(G_C)
$$

for a rational number $a_R$ depending only on the fixed rank $R$. There is no rank-only constant term: after pushforward to a curve the class has codimension one.

Now replace $G_C$ by $G_C\otimes N$, where $N$ is any line bundle on $C$. Projectivization identifies the first projective bundles and sends $\ell_1$ to $\ell_1\otimes N$. The second bundle in (9) and its quotient $\ell_2$ twist by the same $N$. Equivalently, all roots $g_i,x_1,x_2$ shift by $c_1(N)$. Every difference appearing in (11), including $u$, is unchanged. The projective-bundle relations transform compatibly, so

$$
\mathcal J_R(G_C\otimes N)=\mathcal J_R(G_C).
$$

But the degree changes by $R\deg N$. Choosing $\deg N=1$ gives $a_RR=0$, and therefore $a_R=0$. Thus (11), (8), and (1) prove

$$
\boxed{\int_{[P]^{\rm vir}_h}c_{2R-2}(T_h)=0,
\qquad [q^{-1}]I_0=0.}
$$

This argument keeps the source rank fixed throughout; it does not use a formal substitution of $\nu=0$ or polynomiality in a varying rank.

## Surface scope

The charge-two conclusion extends from the very general surface to every $E(3)$ with section, irreducible fibers, no multiple fibers, and $K_X=F$. The only extra point to check is the absence of nonzero small slope-equal divisor classes used in the low-charge classification.

The lattice generated by $B,F$ is unimodular. Thus an integral algebraic class has the unique form

$$
D=aB+bF+t,\qquad t\perp B,F.
$$

The algebraic orthogonal space is negative definite, and $t^2$ is even because the canonical class $F$ is characteristic. The generic-fiber bound only strengthens when adding $t^2\le0$. If $D\cdot H=0$ and $-D^2\le4$, then

$$
D^2=-a^2(\beta-3)+t^2
$$

forces $a=b=0$. A nonzero $t$ would therefore have square $-2$ or $-4$.

Neither possibility exists. Set

$$
S=B+t-\frac{t^2}{2}F.
$$

Then $S^2=-3$, $S\cdot F=1$, and Riemann–Roch gives $\chi(\mathcal O_X(S))=1$. Also $h^2(\mathcal O_X(S))=0$ because $(K_X-S)\cdot F=-1$. Hence $S$ is effective. With irreducible fibers, an effective divisor of fiber degree one is a section plus a nonnegative fiber multiple. Every section has square $-3$; the equality $S^2=-3$ forces that multiple to be zero. Therefore $S$ is a section distinct from $B$, but

$$
B\cdot S=-3-\frac{t^2}{2}<0,
$$

a contradiction. This restores the same low-charge classification without assuming Picard rank two. All subsequent Quot, Fulton and elliptic-curve calculations are unchanged.

## Consequence and remaining scope

The previously proved finite-coefficient result already gives $[q^{-1}]I_F=0$. Hence the $c_2=2$ contribution to $I_0-I_F$ vanishes, including its generalized strictly semistable part.

The charge-four space has additional strata and is not the length-two point-Quot scheme used here. No value for its coefficient follows from this calculation. The all-coefficient equality of the horizontal fiber-line series, and the universal S-duality proposition, remain unresolved.
