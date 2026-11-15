# Odd fiber-degree twisted sector on E(3)

Date: 2026-11-15. Status: deduction from the quoted PGL–SL and elliptic degeneration theorems; awaiting independent review. This evaluates half of the flux sectors of the fixed rank-two elliptic example and reduces its remaining duality identity to a vanishing assertion.

## Result

Use the surface and polarization of [the elliptic target](elliptic-target.md): $X=E(3)$, section $B$, fiber $F$, only irreducible nodal fibers, and

$$
H=2B+\beta F,\qquad \beta>6\text{ odd}.
$$

Put $D_0=\eta(\tau/2)^{-36}$ and $D_1=\eta((\tau+1)/2)^{-36}$. For every flux $w\in H^2(X,\mu_2)$ with $wF=1$, including non-algebraic fluxes, the normalized sector is

$$
\boxed{z_w(\tau)=\frac12\bigl(D_0+i^{\xi^2}D_1\bigr),}
\tag{1}
$$

where $\xi$ is any integral lift. The phase is lift-independent because $(\xi+2\gamma)^2-\xi^2$ is divisible by four. The characteristic-class congruence $\xi^2\equiv\xi K_X=\xi F\pmod2$ makes $\xi^2$ odd here. The formula proves absolute convergence and holomorphy on $\mathbb H$ for these individual sectors.

Their complete weighted aggregate is

$$
\boxed{\sum_{wF=1}(-1)^{Bw}z_w(\tau)=-i\,2^{16}D_1.}
\tag{2}
$$

This is the entire right side of the horizontal/twisted target in the earlier note. Thus that target reduces to

$$
\boxed{
\sum_{\substack{a\in A\\aF=0}}(-1)^{Ba}I_a
+\sum_{\substack{w\notin A\\wF=0}}(-1)^{Bw}z_w=0,
}
\tag{3}
$$

where $A=\operatorname{NS}(X)/2$ and $I_a$ is the normalized generalized horizontal contribution. Equation (3) remains unproved.

## Noether–Lefschetz input

The necessary elliptic Noether–Lefschetz hypothesis is already explicitly supplied by [van Bree–Gholampour–Jiang–Kool, §5.1](../input/arxiv-2308.02288v2/source/main.tex), lines 1322–1324. For relatively minimal regular elliptic surfaces with a section, $p_g\ge2$, no reducible fibers and $j$ not identically zero, their example asserts the existence of a class $\beta_0\in H^{1,1}(X)$ for which

$$
T_{\mathcal B,0}\xrightarrow{\mathrm{KS}}
H^1(X,T_X)\xrightarrow{\cup\beta_0}
H^2(X,\mathcal O_X)
$$

is surjective. They refer to Cox, *The Noether–Lefschetz locus of regular elliptic surfaces with section and $p_g\ge2$*, Proposition 1.18, [DOI 10.2307/2374717](https://doi.org/10.2307/2374717). The class $\beta_0$ need not be algebraic or related to $w$.

Work in a local smooth family of elliptic surfaces with the section and fiber classes fixed. The irreducible nodal-fiber condition is open, so the family may be restricted to retain it. Its section supplies the relative class $H$ above. Since $wF=1$,

$$
wH=2wB+\beta wF=1\pmod2.
$$

Therefore the original coprime PGL–SL theorem applies directly: Theorem 1.2, or the theorem at lines 1370–1385, gives a nearby fiber $X_b$ and algebraic lift $c$ of the transported flux such that the complete twisted virtual-Euler series on $X$ agrees with the ordinary stable-sheaf series of determinant $c$ on $X_b$. The moduli remain proper for every second Chern class because of coprimality. This is a comparison of whole formal series; the finite-truncation extension from the old unit is unnecessary here.

The source's displayed comparison omits the vacuum factor on both sides. Multiplying the comparison by the common $q^{-3/4}$ produces exactly the normalized sector needed in the present task. The topological invariants and the square of an integral lift modulo four are preserved in the family.

## Degree-one determinant

The comparison gives an algebraic $c$ with $d=cF$ odd. Replace it by

$$
c'=c+2mB,\qquad m=(1-d)/2.
$$

Then $c'F=1$ and $c'\equiv c\pmod2$. Because $cH$ is odd, rank-two Gieseker semistability coincides with slope stability for every charge. Tensoring by $\mathcal O(mB)$ is therefore a genuine isomorphism of the relevant stable moduli spaces, preserving their trace-free obstruction theories and discriminants. No semistable wall-crossing theorem is needed for this step.

Every degree-one line bundle on an elliptic surface with section and irreducible fibers has first Chern class

$$
c'=S+kF
$$

for some section $S$ and integer $k$. To see this, restrict the line bundle to the generic elliptic curve over $\mathbb C(\mathbb P^1)$. Riemann–Roch gives a one-dimensional space of sections for a degree-one line bundle, hence an effective rational divisor of degree one, which is a rational point. Its closure extends to a section by properness. The difference between the original divisor and this section restricts trivially to the generic fiber and is represented by a vertical divisor. With no multiple or reducible fibers, every vertical divisor is linearly equivalent to an integral multiple of $F$.

Thus $S$ is a minimal multisection, of degree one. Adjunction gives $S^2=-3$. Moreover $FH=2$, so $SH$ is odd because $(S+kF)H$ is odd. Both determinants $S$ and $S+F$ satisfy the coprime condition for the same $H$, for every second Chern class. After tensoring by a power of $\mathcal O(F)$, it suffices to consider $k=0,1$.

Apply [Kuhn's published Theorem 1.4](source/kuhn-2025-theorem-1-4.html) to this section $S$. Its Euler specialization, as derived in [the explicit-formula note](explicit-formula.md), gives

$$
e^{\mathrm{vir}}\bigl(M_H(2,c',n)\bigr)=h_N,
\qquad
N=\frac{4n-(c')^2-9}{2},
$$

where $h_N=0$ for $N<0$ and

$$
\sum_{N\ge0}h_Nt^N=\prod_{m\ge1}(1-t^m)^{-36}.
$$

For completeness, the theorem gives the sum over the determinants $S,S+F$, with exponent equal to virtual dimension. Their half-dimension residues modulo two are distinct, so coefficient extraction determines each determinant separately. The same applies to every $S+kF$ by tensoring with $\mathcal O(F)$.

## Sector calculation

For a non-algebraic starting flux the comparison and preceding evaluation imply

$$
z_w(q)=q^{-3/4}\sum_{\substack{N\ge0\\N\equiv\kappa\ (2)}}h_Nq^{N/2},
\qquad
\kappa=\frac{-\xi^2-9}{2}\pmod2.
$$

For algebraic $w$ the same calculation applies directly. Its vertical part vanishes because all basic classes are in the fiber line while $wF=1$. At rank two there is no additional fixed-locus partition, so this is the complete flux sector in either case.

The root-of-unity filter gives

$$
z_w=\frac12\left[D_0-i(-1)^\kappa D_1\right].
$$

Indeed $D_1=i q^{-3/4}\sum_N(-1)^Nh_Nq^{N/2}$ with the analytic eta convention. For odd $\xi^2$, $-i(-1)^{(-\xi^2-9)/2}=i^{\xi^2}$, proving (1). The expression has the corrected vacuum normalization throughout.

The construction works for each of the finitely many odd-fiber fluxes individually. Different fluxes may require different comparison fibers and different sections. Their evaluated answer depends only on $\xi^2\pmod4$ and the fixed topological data, so this variation of comparison fiber does not affect the common aggregate.

## Aggregate calculation

Let $L=H^2(X,\mathbb Z)$. It is unimodular of signature $(5,29)$. The span of $B,F$ has Gram matrix

$$
\begin{pmatrix}-3&1\\1&0\end{pmatrix}
$$

of determinant $-1$, so

$$
L=\langle B,F\rangle\oplus T
$$

integrally and orthogonally. The complement $T$ has rank $32$ and signature $(4,28)$. It is even because $F=K_X$ is characteristic and $tF=0$ for $t\in T$. It is also unimodular.

Every odd-fiber flux has a unique expression

$$
w=B+bF+t,\qquad b\in\mathbb F_2,\quad t\in T/2T.
$$

For compatible lifts,

$$
(-1)^{Bw}=-(-1)^b,
\qquad
i^{w^2}=i(-1)^b(-1)^{t^2/2}.
$$

Summing the $D_0$ term over $b$ cancels it. The $D_1$ term is

$$
\sum_{wF=1}(-1)^{Bw}z_w
=-iD_1\sum_{t\in T/2T}(-1)^{t^2/2}.
$$

Apply the Milgram formula to the even lattice $T(2)$, meaning $T$ with its form multiplied by two. Its discriminant group is $(\tfrac12T)/T\cong T/2T$, with quadratic value $t^2/4$ on $t/2$, and signature $4-28=-24$. Thus

$$
\sum_{t\in T/2T}(-1)^{t^2/2}
=\sqrt{2^{32}}\exp\!\left(\frac{2\pi i(-24)}8\right)=2^{16}.
$$

This is the standard Milgram signature formula; see Milnor–Husemoller, *Symmetric Bilinear Forms*, Appendix 4, or the derivation in [Taylor, *Gauss Sums in Algebra and Topology*](https://arxiv.org/abs/2208.06319). Substitution proves (2), including its sign.

## Remaining mechanism

The known vertical sum is $-\tfrac14\eta(2\tau)^{-36}$ and is entirely in even fiber degree. Combining it with (2), the fixed electric-$B$ conjecture is equivalent to (3). This has removed all odd-fiber twisted counts from the unresolved part.

The involution $w\mapsto w+F$ preserves even fiber degree, preserves Brauer class, preserves $w^2\pmod4$ there, and reverses the Fourier weight $(-1)^{Bw}$. Therefore sector equality under this involution, for the horizontal contribution in algebraic sectors and the twisted series otherwise, would prove (3) by pairwise cancellation. Such equality is a separate enumerative statement. Tensoring by an ordinary line bundle changes the determinant by twice its class and does not implement this shift by $F$.

The Noether–Lefschetz theorem by itself also does not finish this step: even fiber-degree determinants remain even after tensoring and cannot be converted into a degree-one minimal multisection on these surfaces. A fiber Hecke correspondence, suitable relative Fourier–Mukai transform, or a direct aggregate vanishing argument is needed. This is the precise remaining obstacle for the electric-$B$ example, rather than an uncomputed full flux sum.

Subsequent continuation: the [section-translation argument](elliptic-monodromy.md) proves the required equality for all nonalgebraic even-fiber sectors, leaving $I_0=I_F$ on a very general Picard-rank-two surface. The [all-prime projection](elliptic-projection.md) generalizes (4) to every prime on $E(n)$ and proves an exact S-identity for an electric linear combination without assuming that remaining horizontal equality.
