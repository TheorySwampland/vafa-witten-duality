# A generic charge-four attachment cone

Date: 2026-11-15. Status: exact filtered-extension master space and a generic formal local equation for the simple-sheaf moduli; awaiting independent review. This identifies a genuine attachment of the punctual and Serre components. It does not cover coincident support, two fiber-contained factors, or the whole charge-four virtual integral.

## Choice of point

Let $A=I_Z$, $B=I_W$, where $Z=\{p_1,p_2\}$ consists of two distinct points on one smooth fiber, and $W=\{p_3,p_4\}$ has distinct fiber values, disjoint from $Z$. All points lie on the smooth locus of the elliptic fibration. Write $\mathcal H=H^0(K_X)$.

Canonical evaluation has rank one on $Z$ and rank two on $W$. The ideal sequences and Serre duality give

$$
\operatorname{Ext}^1(A,B)=\mathbb Cx_0\oplus\mathbb Cx_1,\qquad
\operatorname{Ext}^1(B,A)=\mathbb Cy,
$$

where $x_0$ lies in the kernel of the map to $\operatorname{Ext}^1(A,\mathcal O_X)$, and $x_1$ maps to a nonzero Serre extension. The reverse extension $y$ is the restriction of $H^1(A)$ along $B\hookrightarrow\mathcal O_X$. More explicitly,

$$
\operatorname{Ext}^2(A,B)\simeq H^0(AK_X)^\vee\simeq\mathbb C,\qquad
\operatorname{Ext}^2(B,A)=0,
$$

while both cross Hom spaces vanish and both Euler pairings equal $-1$. The diagonal tangent spaces each have dimension four. The trace-free diagonal obstruction is the two-dimensional space $H^2(\mathcal O_X)$.

## Exact filtered master space

Vary $(Z,W)$ in a smooth ordered-support neighborhood $\mathcal B$ of dimension eight, retaining disjoint support and invertible canonical evaluation on $W$. Let $u=0$ be the smooth divisor where the two points of $Z$ have the same fiber value.

Locally the degree-one/two relative extension complex has the exact normal form

$$
R\mathcal Hom_\pi(I_Z,I_W)_{\ge1}
\simeq
\left[\mathcal O_{\mathcal B}^{\oplus2}
\xrightarrow{(0,u)}
\mathcal O_{\mathcal B}\right],
\tag{1}
$$

in degrees one and two. Indeed, apply $R\mathcal Hom(I_Z,-)$ to the ideal sequence of $W$. The scalar map to $H^0(\mathcal O_W)$ is an injection with line cokernel. The remaining degree-one/two complex is controlled by the dual canonical evaluation on $Z$. Its $2\times2$ matrix has a simple determinant zero along $u=0$; cancel its invertible block to obtain $\mathcal O\xrightarrow{u}\mathcal O$. The line cokernel from $W$ supplies the other degree-one summand.

Thus nonzero filtered extension classes modulo scalar are represented by the actual hypersurface

$$
\boxed{\mathcal Y=\{u x_1=0\}\subset
\mathcal B\times\mathbb P^1_{[x_0:x_1]}.}
\tag{2}
$$

Near $x_0\ne0$, writing $z=x_1/x_0$, its two smooth components are the punctual branch $z=0$ and the Serre branch $u=0$. They meet with multiplicity one. This conclusion classifies filtered extensions directly and does not require formality of the self-Ext algebra.

If $\mathcal M$ denotes the smooth ambient projective-bundle chart, its Fulton class is consequently

$$
c_F(\mathcal Y)
=\frac{c(T_{\mathcal M})}{1+D_u+D_z}
\cap\bigl([D_u]+[D_z]\bigr).
\tag{3}
$$

The common normal denominator is essential. It is different from adding the two individual Fulton classes, just as virtual integration is different from ordinary Euler stratification.

## Nonzero Yoneda product

Let $\pi(x)$ be the image of $x\in\operatorname{Ext}^1(A,B)$ in $\operatorname{Ext}^1(A,\mathcal O_X)$. Since $y$ factors through $\mathcal O_X$, the product $y\circ x$ factors through $\pi(x)$. Therefore $y\circ x_0=0$.

The product with $x_1$ is nonzero. Trivialize the canonical fibers at the two points of $Z$ so that a section nonvanishing on their common fiber has value one at both. Then

$$
H^1(A)=H^0(\mathcal O_Z)/\mathbb C
$$

has generator represented by $(1,0)$, whereas

$$
\operatorname{Ext}^1(A,\mathcal O_X)
=\ker\bigl(H^0(K_X|_Z)^\vee\to\mathcal H^\vee\bigr)
$$

has generator $(1,-1)$. The trace of their Yoneda product pairs with $\theta\in\mathcal H$ as

$$
(1,-1)\bigl(\theta|_Z\cdot(1,0)\bigr)=\theta(p_1).
$$

Thus $yx_1$ takes values in the nonzero evaluation line $K_{p_1}^{-1}\subset H^2(\mathcal O_X)$. Combined with the moving extension differential in (1), the quadratic obstruction map at the polystable point has the form

$$
(ux_1,\ yx_1,\ 0).
\tag{4}
$$

This quadratic expression alone would not identify the full local ring. The next step uses actual smooth component families to control higher terms.

## Generic nonsplit boundary point

Choose the nonzero punctual extension $E_0$ corresponding to $x_0\ne0,x_1=0$. Its double dual is $\mathcal O_X^2$. In the four-point quotient presentation, the two points of $Z$ have the same kernel line, while the two points of $W$ have two further distinct kernel lines. In particular $E_0$ is simple.

The punctual family $\mathcal A$ is smooth of dimension nine: eight support parameters and four quotient-line parameters, modulo the free three-dimensional source $\operatorname{PGL}_2$. The Serre family $\mathcal B_S$ is smooth of dimension eight. Their common family $\mathcal S$ has dimension seven, specified within $\mathcal A$ by equality of the two $Z$ fiber values and equality of their quotient kernel lines.

Both families have injective Kodaira–Spencer maps. In the punctual presentation the only ambiguity is the source automorphism, already divided out. For the Serre presentation the filtration is infinitesimally unique because $\operatorname{Hom}(I_W,I_Z)=0$. Changing the Serre extension parameter smooths the two singularities at $Z$, so its tangent direction is not contained in the punctual tangent space.

The ambient tangent space has dimension ten. A trace-free map $E_0\to E_0K_X$ extends to a matrix of canonical sections of the trivial double dual. Preservation of the quotient kernel at a point with fiber coordinate $t$ and kernel coordinate $\lambda$ imposes one linear condition. Its dual row is

$$
w(t,\lambda)=N(\lambda)\otimes(1,t),\qquad
N(\lambda)=
\begin{pmatrix}
-\lambda&1\\
-\lambda^2&\lambda
\end{pmatrix}.
\tag{5}
$$

The two $Z$ rows coincide and the two $W$ rows are independent of them. The four rows thus have rank three inside a six-dimensional space. This gives $\operatorname{ext}^2(E_0,E_0)_0=3$ and, by Riemann–Roch, $\operatorname{ext}^1(E_0,E_0)_0=10$.

## Independent mixed obstructions

Put the common $Z$ coordinates at $t=\lambda=0$, and write the $W$ coordinates as $(a,c)$ and $(b,d)$, with $a\ne b$ and $c,d\ne0$. The normal local-smoothing vector at $Z$ is $(1,-1,0,0)$ in the kernel of the dual local-to-global boundary map.

Let $u$ vary the difference of the two fiber values and let $v$ vary the difference of their kernel lines. Differentiating the boundary map gives

$$
N(0)\otimes(0,1),\qquad N'(0)\otimes(1,0)
\tag{6}
$$

in its obstruction cokernel. These classes are independent modulo the span of $w(0,0),w(a,c),w(b,d)$. Indeed, the lower-left matrix component of a putative relation gives

$$
\gamma_3c^2+\gamma_4d^2=0,\qquad
\gamma_3ac^2+\gamma_4bd^2=0.
$$

Thus $\gamma_3=\gamma_4=0$, and the two vectors in (6) are independent modulo $w(0,0)$.

The deformation principle here is the local-to-global boundary condition: a first-order local smoothing vector $\sigma$ must lie in $\ker\rho^\vee$. If the underlying punctual sheaf varies, the mixed lifting obstruction is the class of $(\delta\rho^\vee)\sigma$ in $\operatorname{coker}\rho^\vee$. Formula (5) computes the boundary by Serre duality, and (6) computes its variation. Therefore the two independent primary obstructions are $tu$ and $tv$, where $t$ is the normal Serre smoothing parameter.

## All-orders local equation

The smooth families $\mathcal A,\mathcal B_S$ have tangent dimensions $9,8$, with seven-dimensional intersection, and span the ten-dimensional Kuranishi ambient space. They may therefore be straightened simultaneously:

$$
\mathcal A=\{t=0\},\qquad
\mathcal B_S=\{u=v=0\}.
$$

Let $I$ be the ideal of the actual completed deformation space. Because both actual families lie in it,

$$
I\subset(t)\cap(u,v)=(tu,tv).
$$

Two Kuranishi components have independent initial quadratic terms $tu,tv$. Since these components already belong to $(tu,tv)$, their coefficient matrix relative to those two generators has invertible constant term. It is invertible over the complete local ring. The two components therefore generate $(tu,tv)$, proving

$$
\boxed{
\widehat{\mathcal O}_{\mathcal M,E_0}
\simeq
\mathbb C[[s_1,\ldots,s_7,t,u,v]]/(tu,tv).
}
\tag{7}
$$

This uses actual component families and the primary obstruction; it does not assume the absence of higher Massey products. A sufficiently positive Joyce–Song section adds a smooth factor near a stable pair over $E_0$.

## Generic obstruction line

There is a useful distinction between the polystable point and the nonsplit point just used. At the nonsplit point, normalize the three distinct source kernel lines to $0,1,\infty$. Their nilpotent matrices form a basis of $\mathfrak{sl}_2$. If $s,a,b$ are the three corresponding fiber values, the obstruction cokernel splits along the ordered generic intersection as

$$
K_s\oplus K_a\oplus K_b.
$$

On the open set $a,b\ne s$, the determinant pairings of canonical evaluation vectors trivialize $K_sK_a$ and $K_sK_b$. Thus this is $K_s\oplus K_s^{-1}\oplus K_s^{-1}$.

The normal Serre direction has line $K_s^{-1}$; the fiber-separation direction has line $K_s^2=T_{\mathbb P^1,s}$; and the kernel-separation direction is trivial after the source normalization. Hence the two effective equation lines $tu,tv$ are $K_s,K_s^{-1}$, and the redundant obstruction line is $K_s^{-1}$. At the polystable point, a different decomposition of the obstruction occurs, so its unused quadratic diagonal direction should not be substituted for this nonsplit excess line.

These identifications are established on the ordered generic intersection. Their extension across deeper incidence strata is part of the remaining global calculation.

## Fulton consequence

The germ (7) is a reduced union of a smooth divisor and a smooth codimension-two subspace meeting transversely. Its ideal is the product $(t)(u,v)$. The blowup used for its Segre class is therefore the blowup of $(u,v)$, with the pullback of the divisor $t=0$ added to the exceptional divisor.

For a bundle model, let $D$ be the divisor class of $t=0$, and let $B,C$ be the normal line classes of $Z=\{u=v=0\}$ in the smooth ambient space $\mathcal M$. The resulting Segre identity is

$$
s(\mathcal A\cup Z,\mathcal M)
=
\frac{D}{1+D}\cap[\mathcal M]
+
\frac{1}{(1+D)(1+D+B)(1+D+C)}\cap[Z].
\tag{8}
$$

Multiplication by $c(T_{\mathcal M})$ gives the Fulton class. In particular the localized two-equation virtual class has the explicit excess form

$$
[\mathcal A\cup Z]^{\rm vir}_{(tu,tv)}
=(D+B+C)\cap[\mathcal A]+[Z]
\tag{9}
$$

in dimension $\dim\mathcal M-2$. Its ambient pushforward is $(D+B)(D+C)\cap[\mathcal M]$, as required. The actual local three-obstruction presentation also has its redundant obstruction line, whose Chern class must be retained.

Equations (8)–(9) supply a genuine local Fulton combination with fixed multiplicities. They are not ordinary Euler addition. To use them globally, the normal and excess classes must be tracked through the compactification.

## Remaining scope

The new exact inputs are the filtered equation $ux_1=0$, the nonzero Yoneda product, and the generic unfiltered formal equation $(tu,tv)$. They describe the punctual–Serre attachment and identify the local excess term.

The full charge-four coefficient still requires the loci of coincident support and of two fiber-contained factors, where the bundle family can attach. No global charge-four vanishing or virtual-integral additivity is claimed.
