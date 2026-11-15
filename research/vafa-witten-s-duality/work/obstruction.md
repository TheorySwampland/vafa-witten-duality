# Obstruction analysis

Research date: 2026-11-15. Status: archived exploratory byproduct, not a proof of the S-duality identity. Owner has selected the literal statement, disproved by the [K3 counterexample](k3-flux.md), as this unit's scope; that result awaits independent review. The reusable lattice and stability reductions below may inform a future unit on the corrected normalization and are not active work here.

## Polarization

A primary source beyond the supplied reference list is Kuhn–Liu–Thimm, *Wall-crossing for invariants of equivariant 3CY categories*, [arXiv:2512.23012](https://arxiv.org/abs/2512.23012). The [HTML labeled v1](https://arxiv.org/html/2512.23012v1#S1.SS4.SSS14) gives the following relevant results in §1.4.14–15:

* If $h^2(\mathcal O_X)>0$, operational and numerical refined semistable VW invariants are independent of polarization, including polarizations on walls.
* The numerical invariants agree with the pairs prescription used in Liu's semistable theory. The results also cover slope stability.
* The proof in §7.2.9–10 makes wall contributions vanish using the remaining $h^2(\mathcal O_X)$ genuine cosections after fixing total determinant and Higgs trace.

The web HTML displayed “arXiv:2512.23012v1 … 28 Dec 2025” and an author-date line “August 24, 2026” simultaneously. No version reconciliation was attempted; preserve this caveat when pinning a local copy. The mathematical statements above were read directly, not inferred from search snippets. Their cohomological specialization applies to the target's $p_g>0$ invariants; no correction modulo a refinement parameter is needed when $h^1=0$.

For nontrivial Brauer class and prime rank, polarization independence follows already from automatic stability; see [van Bree–Gholampour–Jiang–Kool, introduction and Remark on automatic stability](../input/arxiv-2308.02288v2/source/main.tex) and [Jiang–Kool, Theorem labeled `conethm`](../input/arxiv-2006.10368v2/source/main.tex). Therefore both the SU series and every sector entering the PSU sum are independent of $H$, under the cited constructions. This removes polarization choice as a potential counterexample mechanism within the target's hypotheses. It does not establish modularity.

## Lattice

Let $L=H^2(X,\mathbb Z)$, $b=b_2(X)$, and $\rho=\operatorname{rk}\operatorname{NS}(X)$. The following deductions use only the surface hypotheses and standard integral duality, not a conjectural partition-function formula.

Since $H_1(X,\mathbb Z)=0$, the universal coefficient theorem identifies $H^2(X,\mathbb Z)$ with $\operatorname{Hom}(H_2(X,\mathbb Z),\mathbb Z)$, so $L$ is free. Integral Poincaré duality then shows that the intersection pairing on $L$ is unimodular and that $H^3(X,\mathbb Z)=0$. The coefficient exact sequence gives

$$
V:=H^2(X,\mu_r)\cong L/rL\cong\mathbb F_r^b.
$$

In particular, there is no unaccounted torsion factor in the flux sum, every flux has an integral lift, and the pairing $V\times V\to\mathbb F_r$ is nondegenerate even at $r=2$.

The integral $(1,1)$ lattice $\operatorname{NS}(X)\subset L$ is primitive: if $r\lambda$ is of Hodge type $(1,1)$ for integral $\lambda$, then $\lambda$ has the same type. Also $H_1=0$ implies $H^1(\mathcal O_X)=0$, so the exponential sequence identifies the Picard group with this lattice. Thus Kummer theory yields

$$
0\longrightarrow A:=\operatorname{Pic}(X)/r\operatorname{Pic}(X)
\longrightarrow V\longrightarrow\operatorname{Br}(X)[r]\longrightarrow0,
\qquad \dim A=\rho.
$$

Consequently there are $r^\rho$ trivial-Brauer fluxes and $r^b-r^\rho$ nontrivial-Brauer fluxes. Hodge decomposition gives $\rho\leq h^{1,1}=b-2p_g$, hence

$$
\dim_{\mathbb F_r}\operatorname{Br}(X)[r]=b-\rho\geq2p_g>0.
$$

Every surface allowed by the question therefore has nontrivial Brauer fluxes. Even a surface of maximal Picard rank cannot remove the twisted contribution.

## Prime rank

For $\alpha\in\operatorname{Br}(X)[r]\setminus\{0\}$, primality of $r$ gives $\operatorname{ord}(\alpha)=r$. The generic fiber of any nonzero $\alpha$-twisted torsion-free sheaf has rank divisible by the index, which equals $r$ here by period–index. A rank-$r$ sheaf thus has no proper positive-rank saturated twisted subsheaf. Stability is automatic, and strictly semistable twisted objects cannot occur in this sector. This explains precisely where the prime-rank hypothesis is useful.

The zero-flux sector has the opposite behavior: $(\mathcal O_X^{\oplus r},0)$ is strictly Gieseker semistable for every polarization. More generally, $(I_Z^{\oplus r},0)$ has the same property for any zero-dimensional subscheme $Z$. Thus changing $H$ cannot turn the entire PSU sum into a stable-only problem. For a nonzero algebraic flux one can choose a generic polarization separately for each fixed charge; polarization independence then makes coefficientwise computations legitimate. The divisible zero-flux charges still require generalized invariants.

## Fourier projection

There is a useful limitation on what the specified proposition actually determines. It imposes the Fourier relation only for algebraic electric classes $c\in A$, rather than all $c\in V$.

Write $z_w(\tau)$ for the sector functions and

$$
F_c(\tau)=\sum_{w\in V}\zeta_r^{\langle c,w\rangle}z_w(\tau),
\qquad c\in A.
$$

Let $A^\perp\subset V$ be the annihilator of $A$ for the perfect pairing. The pairing induces a perfect duality $A\times(V/A^\perp)\to\mathbb F_r$, regardless of whether the restriction of the pairing to $A$ is degenerate. For a coset $\bar v\in V/A^\perp$, define

$$
C_{\bar v}(\tau):=\sum_{u\in A^\perp}z_{v+u}(\tau).
$$

Then finite Fourier inversion gives the exact identity

$$
C_{\bar v}(\tau)=r^{-\rho}\sum_{c\in A}
\zeta_r^{-\langle c,v\rangle}F_c(\tau).
$$

Proof: substituting $F_c$, the coefficient of $z_w$ becomes $r^{-\rho}\sum_{c\in A}\zeta_r^{\langle c,w-v\rangle}$, which is $1$ exactly when $w-v\in A^\perp$, and is $0$ otherwise.

Thus, if the target identity holds and $s=(-1)^{(r-1)\chi(\mathcal O_X)}$, its equivalent statement about the twisted sectors is

$$
C_{\bar v}(\tau)
=s\,r^{-\rho}\left(\frac{r\tau}{i}\right)^{e(X)/2}
\sum_{c\in A}\zeta_r^{-\langle c,v\rangle}
\mathsf{VW}^{SU(r)}_{X,c}(-1/\tau),
$$

with the branch prescribed in the problem. This controls exactly $r^\rho$ coset sums. The Fourier map $\mathbb C^V\to\mathbb C^A$ has kernel dimension $r^b-r^\rho$: a collection $h_w$ is invisible precisely when its sum on each coset of $A^\perp$ is zero.

Consequently the proposition alone does not imply an individual-sector S-transformation for every nonalgebraic flux. An argument applying S twice and inverting a full $r^b\times r^b$ Fourier matrix needs stronger hypotheses than the stated algebraic-$c_1$ identity. This is a limitation of that proposed proof method, not a counterexample.

Do not identify $V/A^\perp$ with $A$ using the restricted intersection matrix: the latter can be singular modulo $r$. For example, if $\operatorname{NS}(X)=\mathbb Z h$ with $h^2=4$ and $r=2$, then $A\subset A^\perp$ even though $V$ is nondegenerate. Nor is $A^\perp$ the set of nontrivial-Brauer fluxes; trivial Brauer is determined by membership in $A$.

## Archived future-unit route

No counterexample arose from torsion, the use of wall polarizations, or unavoidable semistability. For a possible future unit on the standard modular normalization, a useful direction is to control the $r^\rho$ aggregate twisted series above, rather than insist on proving full vector-valued modularity first. This still requires enumerative input and analytic control absent from the elementary Fourier argument. The literal proposition is settled in this unit by the separate K3 normalization counterexample, awaiting independent review.
