# Rank-two closure on a sectioned nodal elliptic surface

Date: 2026-11-15. Status: new assembled special-case proof, awaiting independent review. The universal proposition for every specified surface and prime rank remains unresolved.

## Result

Let $X=E(n)$, $n\ge3$, be a sectioned elliptic surface whose singular fibers are all integral nodal curves. No assumption on the Picard rank is imposed. The entire generalized zero-flux horizontal series vanishes:

$$
\boxed{I_0=0.}
\tag{1}
$$

Together with [the extra-Picard horizontal comparison and full flux synthesis](extra-picard-horizontal.md), this gives

$$
\boxed{I_{X,c}=0\quad\text{for every algebraic }c\text{ with }cF\equiv0\pmod2.}
\tag{2}
$$

Every nonalgebraic even-fiber flux also has zero twisted series. The remaining odd-fiber fluxes are the previously evaluated eta combinations. Consequently the full rank-two S-duality statement holds on every such $X$, for every algebraic electric class, polarization and algebraic representative, including all three analytic clauses in the specified target. The exact finite Fourier identities are those in [the all-height reduction](all-height-remainder.md), with its four-class table extended to arbitrary Picard rank by [the extra-Picard synthesis](extra-picard-horizontal.md).

This theorem concerns the sectioned nodal elliptic family and rank two. It does not settle the proposition's universal quantifiers over surfaces and prime ranks.

The new input proving (1) is the total generalized blowup identity with divisible base determinant:

$$
\boxed{
\widehat Z_C=
\frac{\Theta_{A_1,1}}{\eta^2}\,Z_0,
\qquad
Z_0=I_0+V_0.
}
\tag{3}
$$

Here $Y\to X$ blows up a point on a smooth elliptic fiber away from the zero section, $C$ is exceptional, and $\widehat Z_C=\widehat I_C+\widehat V_C$ is the ordinary total flux sector upstairs. The identity is first proved coefficientwise in the operational cohomological theory. It does not identify total VW integration with a Behrend-weighted Euler characteristic.

## Actual wall construction

The common-heart construction is supplied by the following proved components in this unit.

* [The perverse Higgs note](perverse-higgs-heart.md) realizes the exceptional walls in an actual equivariant threefold perverse heart. Its mixed Higgs vanishing identifies the exceptional split object, including divisible positive charges.
* [The trace note](trace-framed-flop.md) gives the mixed determinant fiber and the actual symmetric trace reduction. A mixed positive/exceptional locus retains the positive reduced obstruction theory and the ordinary exceptional theory. A locus with two positive-rank factors has an additional genuine $H^2(\mathcal O_X)$ obstruction factor and vanishes.
* [The pushout theorem](pushout-wall.md) proves projectivity for a coarse-wall Joyce–Song pair. Both adjacent completion presentations are projective in families by [the finite algebra note](finite-algebra-git.md).
* [The coarse frame line](coarse-frame-line.md), the exact saturation identity and [the full-flag master construction](full-flag-master.md) identify the actual KLT auxiliary stability with an ample GIT linearization. They also identify its extra master node and its framing-independence master. The uniform support bound supplies every mixed-torus properness condition required in KLT's pole-cancellation argument.
* [The mixed extension operator](exceptional-extension-operator.md) identifies the actual wall operation before applying KLT's numerical rigidity theorem. The calculation is not inferred solely from equality of deformation $K$-classes.

Thus the supplied operational wall-crossing theorem applies to this exceptional wall construction. Positive-rank splitting terms vanish, and the surviving terms consist of one positive factor and exceptional factors only.

## The finite coefficient word

Let

$$
S_m=\mathcal O_C(-m-1),\qquad
\operatorname{ch}(S_m)=(0,C,-m-1/2).
$$

For fixed base determinant zero on this $E(n)$, let $v_m(k,s)$ denote the signed total operational number in chamber $m$ with rank two, first Chern class $kC$ and second Chern character $s$. Use the additive generating variable

$$
\mathcal F_m(x,q)=\sum_{k,s}v_m(k,s)x^kq^{-s-k/2}.
$$

The actual mixed bracket has $\chi(E,jS_m)=2j$. The exceptional spherical numbers are $1/j^2$, determined by the proper exceptional pair Grassmannians inside the same operational theory. With the task's $(-1)^{\operatorname{vd}}$ convention, the adjacent operator is

$$
\mathcal F_{m+1}(x,q)=(1+xq^m)^2\mathcal F_m(x,q).
\tag{4}
$$

All signs, charge shifts and the exceptional pair normalization are derived in [the wall-word note](adjacent-wall-word.md). In particular, this step does not assume a Grassmann-bundle formula over a general positive Higgs moduli space.

Tensoring by $\mathcal O_Y(C)$ gives

$$
\mathcal F_1(x,q)=x^2\mathcal F_0(qx,q).
$$

Chamber-zero perverse purity forces $k\le0$. Write $\mathcal F_0=\sum_{a\ge0}g_a(q)x^{-a}$. The first wall and the tensor identity imply

$$
g_a(q)=\frac{q^a}{1-q^a}
\left(2g_{a-1}(q)+g_{a-2}(q)\right),
\qquad g_{-1}=0.
$$

Its unique formal solution is

$$
\mathcal F_0(x,q)=g_0(q)
\prod_{j\ge1}(1+x^{-1}q^j)^2.
$$

Hence the finite wall word is

$$
\mathcal F_m(x,q)=g_0(q)
\prod_{j=0}^{m-1}(1+xq^j)^2
\prod_{j\ge1}(1+x^{-1}q^j)^2.
\tag{5}
$$

The minimum $q$-degree at negative exceptional degree $-a$ grows quadratically in $a$. Thus each coefficient uses only finitely many factors and finitely many exceptional degrees. This is an actual coefficientwise wall construction; no analytic interchange involving an unevaluated series is required.

## Both ordinary Higgs endpoints

[The Higgs endpoint theorem](blowup-higgs-endpoint.md) identifies the constant exceptional coefficient $g_0$ with the total generalized base invariant, including divisible charges. At exceptional degree zero, the perverse counit has no exceptional kernel and gives $E=Lp^*F=p^*F$. Its exceptional torsion is retained. The identities

$$
Rp_*\mathcal O_Y=Rp_*\mathcal O_Y(C)=\mathcal O_X
$$

identify the actual Higgs deformation cones, determinant/trace reductions and pair structures with those on the base. The invariant-subobject argument proves stability compatibility.

For each fixed coefficient, the same endpoint theorem identifies sufficiently large $m$ with ordinary Higgs stability upstairs. Choose

$$
H=p^*(B+\beta F),\qquad \beta>n,\qquad 2\beta-n>(n-2)^2.
$$

The [big-nef Higgs discriminant bound](big-nef-higgs-bound.md) gives $\Delta\ge0$ for the torsion-free quotient of every wall object, and the exceptional torsion inequality then forces the large-$m$ object to be torsion-free. [Rank-two big-nef Higgs boundedness](rank-two-nef-boundedness.md) gives boundedness of the full Higgs family and a finite bounded set of saturated equal-slope invariant factors. Uniform relative Serre vanishing therefore reduces the perverse and ordinary tests to the same finite set of invariant subobjects. The explicit large-$m$ polynomial comparison gives the ordinary endpoint. This argument uses Higgs semistability throughout and does not require ordinary slope semistability of the underlying sheaf. For odd exceptional determinant, slope coprimality removes the auxiliary rational twist.

The ordinary framing is compared using the projective pair master. At large $m$ one may use $\widehat H=LH-C$ and source

$$
\mathcal O_Y(-m\widehat H)
=\mathcal O_Y(mC)\otimes p^*\mathcal O_X(-mLH_0),
$$

which is one of the two generator types. Thus no framing-change assumption is left between the perverse number in (5) and the ordinary total invariant.

## Exact normalized multiplier

At the ordinary endpoint, (5) becomes the coefficientwise product

$$
\Psi_2(x,q)=
\prod_{j\ge0}(1+xq^j)^2
\prod_{j\ge1}(1+x^{-1}q^j)^2.
$$

Jacobi's product identity gives

$$
[x^k]\Psi_2
=q^{k^2/4-k/2}
\frac{\Theta_{A_1,k}}{\overline\eta(q)^2}.
$$

Converting $-s-k/2$ to the normalized discriminant exponent contributes $q^{k/2-k^2/4}$, canceling the displayed prefactor. The vacuum changes by $q^{-1/12}$ under a rank-two blowup. Since $\eta(q)^2=q^{1/12}\overline\eta(q)^2$, the remaining multiplier is exactly $\Theta_{A_1,k}/\eta^2$. This proves (3) at $k=1$.

The existing nonzero coprime elliptic sector and the proved horizontal KLT/vertical AKL blowup formulas independently calibrate the same multiplier. They are a normalization check after the actual universal word, not a substitute for the divisible wall construction.

## Vanishing on the base

The [all-height odd exceptional determinant theorem](all-height-exceptional.md), valid on every sectioned nodal $E(n)$, already proves

$$
\widehat I_C=0
$$

at every charge, with normalized exponents $N-n+1/6$ upstairs and $N-n$ for $I_0$ on the base. Its proof uses a nontrivial twisted comparison and Mochizuki universality, independently of the operational blowup identity. Independently, the proved vertical formula gives

$$
\widehat V_C=\mathcal B_{2,1}V_0,
\qquad
\mathcal B_{2,1}=\frac{\Theta_{A_1,1}}{\eta^2}.
$$

Subtract this vertical identity from (3). The result is

$$
0=\widehat I_C=\mathcal B_{2,1}I_0.
$$

Finally,

$$
\mathcal B_{2,1}=2q^{1/6}(1+O(q))
$$

is invertible after its leading monomial is removed. Therefore $I_0=0$ as a formal series, proving (1).

All remaining sectors are now evaluated by finite eta expressions or by geometric vanishing. The explicit synthesis is valid for every algebraic electric class, including classes outside the section-fiber lattice. Those eta expressions converge near the cusp, extend holomorphically to the upper half-plane, and obey the required finite Fourier S-transformation by the all-height eta and Gauss identities. Equation (1) supplies the sole missing generalized horizontal term. Thus the stated rank-two target holds for the entire sectioned nodal family $E(n)$, $n\ge3$, with the polarization and representative conventions proved in [the stability note](stability.md). The result remains awaiting independent review.
