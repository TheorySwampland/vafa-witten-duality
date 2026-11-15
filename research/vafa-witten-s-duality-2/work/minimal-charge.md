# Minimal positive charge with trivial determinant

Date: 2026-11-15. Status: new all-rank geometric deduction, awaiting independent review. The minimal-charge moduli is identified below; its horizontal virtual Euler number is not evaluated in general.

Continuation: [the refined framing argument](framing-genus.md) now proves that this horizontal invariant is identically zero, including its refinement, at every prime rank on $E(n)$ for $n\ge3$. Its rank-two $E(3)$ borderline uses the completed collision calculation. The geometric model below remains valid; its prime-rank numerical evaluation is no longer open.

## Result

Let $X=E(n)$, $n\ge2$, be a regular elliptic surface over $\mathbb P^1$ with section, integral fibers, no multiple fibers, and

$$
\chi(\mathcal O_X)=n,\qquad K_X=(n-2)F.
$$

Fix a rank $r>1$, and choose a polarization sufficiently close to the fiber ray for the finitely many Chern characters considered. Then:

* There are no Gieseker-semistable torsion-free sheaves with $c_1=0$ and $0<c_2<r$.
* Every such sheaf with $c_2=r$ has the canonical form

    $$
    E_Q=\ker\bigl(H^0(Q)\otimes\mathcal O_X\longrightarrow Q\bigr),
    \qquad \ell(Q)=r.
    \tag{1}
    $$

* Every length-$r$ zero-dimensional sheaf $Q$ gives a Gieseker-semistable sheaf in (1), and it is strictly semistable.

No primality assumption is needed for these statements. They apply in particular at every prime rank of the research task. The [family and Fulton continuation](horizontal-fulton-route.md) proves the relative and pair-space version; the argument here first establishes the numerical bound and the canonical presentation.

## Polarization input

The needed generic-fiber semistability is an established statement without coprimality: [Hernández Ruipérez–Muñoz Porras, arXiv:math/9809019v3, Lemma 3.11](https://arxiv.org/pdf/math/9809019v3), gives it for a fixed relative-degree-zero Chern character and polarizations $aB+bF$ with fixed $a>0$ and sufficiently large $b$. Its conclusion concerns semistability on the generic fiber; it does not assert fiber stability at degree zero.

For the finite list $c_2=1,\ldots,r$, choose one $b$ large enough for all characters. The double dual has the same generic-fiber restriction. At prime rank, where only the horizontal and vertical branches contribute, the [existing polarization theorem](stability.md) and the independently invariant vertical branch transfer the resulting horizontal coefficients to any polarization in the original problem. The all-rank sheaf classification itself is asserted at the chosen fiber-suitable polarization; this argument does not infer separate polarization invariance of every branch at composite rank.

## Cohomological bound

Let $E$ be Gieseker-semistable of rank $r$, determinant zero and $c_2(E)=N>0$. Since $H^1(\mathcal O_X)=0$, its determinant line bundle is actually trivial. Riemann–Roch gives

$$
\frac{\chi(E)}r=n-\frac Nr<n=\chi(\mathcal O_X).
$$

Any nonzero section would inject $\mathcal O_X$ into the torsion-free sheaf $E$, contradicting Gieseker semistability. Thus $h^0(E)=0$.

Set $G=E^{**}$, $N_G=c_2(G)$, and $\delta=\ell(G/E)=N-N_G$. The sheaf $G$ is locally free and slope-semistable of determinant zero. Its generic-fiber restriction, and that of $G^\vee$, are semistable of degree zero. Such a rank-$r$ vector bundle on an elliptic curve has at most $r$ sections.

Slope semistability gives $H^0(G^\vee(-F))=0$. Restricting to a general smooth fiber therefore shows

$$
h^0(G^\vee)\le r.
\tag{2}
$$

Apply the restriction sequence successively to $G^\vee(jF)$ for $j=1,\ldots,n-2$. Twisting by $F$ is trivial on a smooth fiber, so each step adds at most $r$ sections. Serre duality gives

$$
h^2(G)=h^0(G^\vee((n-2)F))
\le h^0(G^\vee)+(n-2)r.
$$

This also holds for $n=2$, when there is no restriction step. Since $\chi(G)=nr-N_G$,

$$
h^0(G)\ge\chi(G)-h^2(G)
\ge2r-N_G-h^0(G^\vee)
\ge r-N_G.
\tag{3}
$$

On the other hand, $h^0(E)=0$ and $0\to E\to G\to G/E\to0$ give

$$
h^0(G)\le\delta=N-N_G.
\tag{4}
$$

Combining (3) and (4) proves $N\ge r$. This establishes the empty interval $0<N<r$.

## Equality case

If $N=r$, every inequality forcing the bound is an equality, and in particular $h^0(G^\vee)=r$. Restriction embeds these $r$ global sections into the sections of a generic degree-zero semistable fiber bundle. Equality in the elliptic-curve bound forces that fiber bundle to be trivial, with those sections a basis. Their determinant is therefore a nonzero global section of $\det(G^\vee)=\mathcal O_X$. It is a nonzero constant, so the evaluation map is everywhere an isomorphism:

$$
G^\vee\cong\mathcal O_X^{\oplus r},\qquad
G\cong\mathcal O_X^{\oplus r}.
$$

Thus $N_G=0$ and the quotient $Q=G/E$ has length $r$. The injection $H^0(G)\to H^0(Q)$ is now between two $r$-dimensional spaces and is an isomorphism. This proves the intrinsic presentation (1). The same cohomology sequence gives $H^1(E)=0$.

## Converse and strict semistability

For a length-$r$ sheaf $Q$, set $V=H^0(Q)$ and form (1). It is torsion-free, has determinant zero and $c_2=r$, and lies in the slope-polystable trivial bundle $V\otimes\mathcal O_X$.

Only subsheaves of slope zero can threaten Gieseker semistability. After saturating such a rank-$k$ subsheaf in the trivial bundle, its determinant maps into $\bigwedge^kV\otimes\mathcal O_X$. The zero-slope condition forces the resulting effective divisor to be zero. The constant Plücker coordinate then identifies the saturation with $W\otimes\mathcal O_X$ for a fixed $k$-dimensional subspace $W\subset V$.

Let $Q_W$ be its image in $Q$. Since $W\subset H^0(Q)$ injects on global sections, $\ell(Q_W)\ge k$. The saturated intersection with $E_Q$ is the kernel of $W\otimes\mathcal O_X\to Q_W$, so its reduced Euler characteristic is at most $n-1=\chi(E_Q)/r$. Lower-slope subsheaves already satisfy the strict polynomial inequality. Hence $E_Q$ is Gieseker-semistable.

A length-one submodule of $Q$ always exists. Taking its one-dimensional section space gives a rank-one kernel with the same reduced Hilbert polynomial as $E_Q$. Thus every sheaf at this minimal positive charge is strictly semistable.

## Horizontal consequence and general model

The empty interval proves that the horizontal coefficients for $c_1=0$ and $1\le c_2<r$ vanish at every rank. At $c_2=0$, ordinary Bogomolov equality and simple connectedness give $E=\mathcal O_X^{\oplus r}$. Its horizontal pair space is a Grassmannian; the obstruction bundle contains $H^2(\mathcal O_X)\otimes\mathfrak{sl}(\mathcal U)$. The top Chern class of $\mathfrak{sl}(\mathcal U)$ is zero by the splitting principle, because it has $r-1$ zero Chern roots. Thus this leading horizontal coefficient also vanishes.

For $c_2=r$, a sufficiently positive framing line bundle $L$ gives the same point-Quot presentation as at rank two:

$$
P^0_L\cong\operatorname{Quot}_X^r(M_L^\vee),\qquad
0\to M_L\to H^0(L)\otimes\mathcal O_X\to L\to0.
$$

The family-level proof and exact perfect-obstruction-theory K-class are supplied in the [Fulton continuation](horizontal-fulton-route.md). In particular, this scheme identification does not replace its horizontal virtual cycle by the standard point-Quot cycle. The general minimal-charge integral is still open; [the completed rank-two $E(3)$ calculation](horizontal-collision.md) is the case $r=2,n=3$.

On K3 ($n=2$), the known prime-rank formula gives horizontal coefficient $24$ at $c_2=r$. Thus the uniform sheaf presentation does not imply universal vanishing. The canonical and trace corrections to the point-Quot obstruction theory carry essential surface dependence.
