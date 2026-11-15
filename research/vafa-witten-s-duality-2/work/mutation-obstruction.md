# Obstruction mutation and upper Fulton class

Date: 2026-11-15. Status: an exact obstruction-space sequence and a determined upper Fulton component; awaiting independent review. This supplements the [charge-two model](horizontal-low-charge.md). It does not identify a global splitting of perfect obstruction theories.

## Canonical-pencil mutation

Write $W=H^0(K_X)$, $V=H^0(Q)$, and $E=\ker(V\otimes\mathcal O_X\to Q)$ for a length-two sheaf $Q$ on the specified $E(3)$. For a line bundle $D$, put $V_D=H^0(Q\otimes D)$. The canonical pencil gives

$$
0\longrightarrow K_X^{-1}
\longrightarrow W\otimes\mathcal O_X
\longrightarrow K_X\longrightarrow0.
$$

Hence $W\otimes V\to V_K$ is surjective with kernel $V_{-K}$.

There is a functorial exact sequence

$$
\boxed{
0\longrightarrow V^\vee\otimes V_{-K}
\longrightarrow\operatorname{Hom}(E,E\otimes K_X)
\longrightarrow\operatorname{Hom}(Q,Q\otimes K_X)
\longrightarrow0.
}
\tag{1}
$$

For the middle map, extend a morphism to double duals, obtaining a map $V\otimes\mathcal O_X\to V\otimes K_X$, and descend it to the quotient $Q$. Conversely, a map $g:Q\to QK_X$ induces $V\to V_K$. Lift this linear map through $W\otimes V\to V_K$ to obtain a matrix of canonical sections $V\mathcal O_X\to VK_X$. Its composite with $V\mathcal O_X\to QK_X$ agrees with $g$ after evaluation, so its restriction carries $E$ into $EK_X$. The freedom in a lift is precisely $\operatorname{Hom}(V,V_{-K})$. This proves (1).

Serre duality gives the exact obstruction-space sequence

$$
0\longrightarrow\operatorname{Ext}^2(Q,Q)
\longrightarrow\operatorname{Ext}^2(E,E)
\longrightarrow V\otimes V_{-K}^\vee
\longrightarrow0.
\tag{2}
$$

Thus the rank-four excess in the earlier K-class comparison is already visible as an actual quotient of obstruction spaces. Constructing compatible maps of the full obstruction theories requires more than this pointwise sequence; no such global splitting is assumed below.

The trace reduction is encoded by a square, rather than by simply deleting a constant summand from the excess bundle. Under (1), scalar multiplication gives

$$
W\longrightarrow\operatorname{Hom}(E,EK_X)
\longrightarrow\operatorname{Hom}(Q,QK_X),
$$

whose composite is canonical-section multiplication on $Q$. Its rank can drop when $Q$ is supported scheme-theoretically on a fiber. Consequently one cannot assume that the constant trace factor lies in the kernel of the map in (1).

At the semisimple point $Q=k_p^{\oplus2}$, trace-free Serre duality and the dual canonical pencil give the particularly simple exact sequence

$$
\boxed{
0\longrightarrow\mathfrak{sl}(V)\otimes K_p^{-1}
\longrightarrow\mathfrak{sl}(V)\otimes W^\vee
\longrightarrow\mathfrak{sl}(V)\otimes K_p
\longrightarrow0.
}
\tag{3}
$$

The first term is the usual traceless point-commutator obstruction, since $\bigwedge^2T_pX=K_p^{-1}$. The last term is the proposed rank-three excess. The inverse-canonical factor in the first term is essential. Equation (3) explains why a local canonical-form trivialization can produce a commutator block plus an excess block, while a global direct-sum splitting need not exist.

## Singular locus of the pair scheme

Let $\mathcal A$ be a rank-$m$ bundle on a smooth surface, and put $P=\operatorname{Quot}_X^2(\mathcal A)$. In the application $\mathcal A=M_L^\vee$ and $m=h^0(L)-1$. Its actual dimension is $2m+2$, while its standard virtual dimension is $v=2m$.

Locally, after choosing coordinates on the surface and a trivialization of $\mathcal A$, a quotient is a pair of commuting $2\times2$ matrices together with a generating framing. Near $Q=k_p^{\oplus2}$ choose two framing columns giving a basis and quotient by $\mathrm{GL}_2$. This leaves a smooth factor of dimension $2m-2$ and the cone

$$
C=\{(A_0,B_0)\in\mathfrak{sl}_2^2:[A_0,B_0]=0\}.
$$

Under $\mathfrak{sl}_2\simeq\mathbb C^3$, the commutator identifies with the cross product. Thus $C$ is the rank-at-most-one locus of a $2\times3$ matrix. It has dimension four and its singular locus is its vertex. This gives

$$
\operatorname{Sing}(P)=\{Q=k_p^{\oplus2}\},
\qquad
\operatorname{codim}_P\operatorname{Sing}(P)=4.
\tag{4}
$$

Every point in the complement has cyclic length-two support, including the disjoint-support case. The commuting-matrix chart is the standard local presentation of point-Quot schemes; see also [Jelisiejew–Šivic, *Components and singularities of Quot schemes and varieties of commuting matrices*](https://arxiv.org/abs/2106.13137).

## Determined upper Fulton component

Let $c_F(P)$ be Fulton's canonical class, and define

$$
\Gamma_{\mathrm{std}}
=c(T_{\mathrm{std}}^{\mathrm{vir}})^{-1}\cap c_F(P).
$$

On the smooth open set $P^\circ=P\setminus\operatorname{Sing}(P)$, the standard obstruction sheaf is a rank-two bundle. Since framing has no higher cohomology on a zero-dimensional quotient, it is

$$
\operatorname{Ob}_{\mathrm{std}}
=\mathcal Ext^2_\pi(Q,Q)
\cong
\bigl(\pi_*(\mathcal O_Z\otimes K_X)\bigr)^\vee.
\tag{5}
$$

Here $Z$ is the length-two support scheme. A cyclic $Q$ is an invertible $\mathcal O_Z$-module, so its endomorphism algebra is canonically $\mathcal O_Z$. This removes any dependence on the choice of such an invertible module in (5). The standard point-Quot obstruction theory and its Serre-dual description are also used in [Stark, *Cosection localization and the Quot scheme*](https://arxiv.org/html/2107.08025).

Since $P^\circ$ is smooth,

$$
\Gamma_{\mathrm{std}}\big|_{P^\circ}
=c(\operatorname{Ob}_{\mathrm{std}})\cap[P^\circ].
$$

Let $\kappa$ be the first Chern class of the norm line $K_X^{(2)}$, pulled back from $\operatorname{Sym}^2X$. Let $\mathcal D$ be the closure in $P$ of the divisor of cyclic quotients with nonreduced support. On $P^\circ$ there is a support morphism to $\operatorname{Hilb}^2X$, and

$$
c_1\bigl(\pi_*\mathcal O_Z\bigr)=-\delta,
\qquad
\delta=\frac12[\mathcal D].
$$

The determinant identity for finite-flat pushforward gives

$$
c_1\bigl(\pi_*(\mathcal O_Z\otimes K_X)\bigr)=\kappa-\delta.
$$

Therefore the first upper component is

$$
\boxed{
(\Gamma_{\mathrm{std}})_{v+1}
=\frac12[\mathcal D]-\kappa\cap[P]
\quad\text{in }A_{2m+1}(P)_{\mathbb Q}.
}
\tag{6}
$$

The formula extends uniquely from $P^\circ$ because (4) implies $A_{2m+1}(\operatorname{Sing}(P))=0$. The Chow localization sequence then identifies $A_{2m+1}(P)$ with $A_{2m+1}(P^\circ)$. Thus no correction supported on the semisimple singular locus can occur in this degree. The notation $\frac12[\mathcal D]$ is a rational divisor cycle; a globally chosen square-root line bundle on all of $P$ is unnecessary.

The top component is $(\Gamma_{\mathrm{std}})_{v+2}=[P]$. Accordingly, the two components above the standard virtual dimension are now explicitly determined. These are precisely the extra pieces required when the rank-two horizontal obstruction correction multiplies the full Fulton class. The standard virtual class alone retains only $(\Gamma_{\mathrm{std}})_v$.

This bypasses the need to split the full mutation obstruction complex for the numerical comparison, provided the computation uses the complete Fulton-class formula. It does not justify multiplying the standard virtual class by an excess Chern class and discarding the upper components.
