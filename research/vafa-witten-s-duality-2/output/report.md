# Progress on the corrected Vafa–Witten proposition

Research date: 2026-11-15. **Status: unresolved; exploration remains active. All new deductions await independent review.**

The research proceeds under the corrected normalization in [the authoritative input](../input/23-vafa-witten-s-duality.md). The previous quartic-K3 counterexample is inapplicable. On the specified elliptic surfaces, every flux of nonzero fiber degree is evaluated at every prime rank. At rank two and every height $n\ge3$, the new genus and endomorphism-cover arguments prove that all even-fiber nontrivial Brauer invariants vanish on very general $E(n)$. An explicit comparison family then gives $I_F=0$ and vanishing of every odd-charge $I_0$ coefficient on all sectioned nodal $E(n)$. A refined polynomial argument also proves minimal-positive-charge horizontal vanishing at every prime rank. The even-charge zero-flux horizontal series remains; on $E(3)$ its first unknown coefficient is $c_2=4$. The general proposition is unresolved.

## All-prime elliptic projection

Let $X=E(n)$, $n\ge3$, have section $B$, fiber $F$, and only irreducible nodal singular fibers. Choose $H=rB+\beta F$ with $\beta>rn$ and $\gcd(\beta,r)=1$. With $\zeta=e^{2\pi i/r}$, define

$$
\mathcal U_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}\mathsf{VW}^{SU(r)}_{X,B+\ell F},
\qquad
\mathcal P_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}\mathsf{VW}^{PSU(r)}_{X,B+\ell F}.
$$

For every $m=1,\ldots,r-1$, the [all-coprime derivation](../work/elliptic-coprime-degree.md) evaluates both projections as eta functions, proves absolute convergence and holomorphic continuation, and gives

$$
\mathcal U_m(-1/\tau)=(-1)^{(r-1)n}
\left(\frac{r\tau}{i}\right)^{-6n}\mathcal P_m(\tau).
$$

Yoshioka's complete Hodge-polynomial comparison and generic-fiber stability identify the virtual Euler counts with Hilbert-scheme Euler numbers at every coprime fiber degree. The supplied PGL–SL theorem transfers this evaluation to nonalgebraic fluxes. Character projection selects a nonzero degree, and a lattice Gauss sum evaluates its aggregate. This extends the [earlier degree-one proof](../work/elliptic-projection.md). Finite Fourier inversion establishes the same analytic S-relation for every difference between electric sectors $B+\ell F$. Their common average is still missing; convergence of a difference does not imply convergence of its individual terms.

## Geometric progress

The [stability derivation](../work/stability.md) combines the additional Kuhn–Liu–Thimm wall-crossing theorem with Jiang–Kool's formulas to obtain the full corrected proposition on projective K3 surfaces for every polarization and every prime rank. Equality with the known formulas holds coefficientwise, including wall and strictly semistable charges. Their finite discriminant-function expressions establish convergence, continuation and the S-transformation.

The same note derives algebraic representative invariance from fixed-polarization slope/Gieseker comparison. Tensoring by a line bundle of class $\gamma$ shifts

$$
(c,n)\longmapsto
\left(c+r\gamma,\ n+(r-1)c\gamma+\frac{r(r-1)}2\gamma^2\right),
$$

and preserves the virtual dimension, its parity, and every normalization factor. This removes representative choice as a separate obstruction, subject to the quoted semistable wall-crossing construction.

A concrete auxiliary issue in that source prompted the [sharp Higgs bound](../work/higgs-bound.md). For a rank-$r$ slope-semistable canonical-valued Higgs pair,

$$
\frac{c_2(E)}r-\frac{r-1}{2r^2}c_1(E)^2
\geq-\frac{r^2-1}{24}\frac{(K_X\cdot H)^2}{H^2}.
$$

The proof uses the slope gaps of the underlying sheaf's HN filtration. The nilpotent chain $\bigoplus_{j=0}^{r-1}K_X^{\otimes j}$ attains equality when $K_X$ is ample and $H=K_X$. Thus nonnegative discriminant is not a valid general bound for these pairs. The replacement proves finite polar support and finiteness of an enlarged numerical wall set. This is a local repair of the identified argument, not a refutation or a complete review of the wall-crossing theorem.

## Explicit family beyond K3

The [elliptic-surface derivation](../work/explicit-formula.md) evaluates the complete SU function at every prime rank on elliptic surfaces $E(n)$ with section $B$, fiber $F$, and determinants $B+\ell F$, using Kuhn's fiber-degeneration theorem. The note states the surface and polarization hypotheses precisely. It gives finite eta-function expressions, hence absolute convergence and holomorphic continuation for those SU functions.

It also evaluates the vertical contribution for every determinant on $E(n)$, including generalized zero-flux classes. For $n>2$, write $rU_c=I_c+V_c$. If $c\equiv kF\pmod r$, the result is

$$
V_c(\tau)=\frac{(-1)^{(r-1)n}}{r^3}
\left(r\mathbf1_{k=0}-1\right)\eta(r\tau)^{-12n};
$$

otherwise $V_c=0$. All unknown higher-rank vertical universal functions disappear because the relevant basic classes have zero pairwise intersection. The proved vertical blowup identity extends this evaluation to blowups of these surfaces.

The [odd-fiber twisted evaluation](../work/elliptic-twisted.md) now proves the entire rank-two $E(3)$ odd-fiber aggregate $-i2^{16}\eta((\tau+1)/2)^{-36}$. Separately, the [nearby-section translation argument](../work/elliptic-monodromy.md) proves $z_{w+F}=z_w$ for nonalgebraic fluxes of fiber degree zero at every prime rank on these $E(n)$. Their full contribution cancels whenever the electric fiber degree is nonzero. This argument uses finite-coefficient deformation comparison, an actual fiberwise translation, and the quoted polarization theorem; it does not assume arbitrary lattice isometries preserve counts.

On a very general $E(3)$ with $\operatorname{NS}(X)=\langle B,F\rangle$, the complete electric-$B$ identity therefore reduces to the single generalized horizontal equality $I_0=I_F$. Indeed the geometric PSU series is

$$
\mathsf{VW}^{PSU(2)}_{X,B}
=-\frac14\eta(2\tau)^{-36}
-i2^{16}\eta((\tau+1)/2)^{-36}+I_0-I_F.
$$

The [point-collision calculation](../work/horizontal-collision.md) proves $[q^{-1}]I_0=0$, the strictly semistable $c_2=2$ coefficient, in addition to the known charge-zero vanishing. The [determinant comparison](../work/twisted-boundary.md) proves equality of $I_0$ and $I_F$ at every odd second Chern class, without evaluating the universal functions. The complete twisted vanishing theorem below now gives $I_F=0$, so every odd-charge $I_0$ coefficient vanishes. The first remaining coefficient is $c_2=4$, at exponent $q^1$.

The charge-two proof uses the explicit point-Quot scheme, Siebert's formula for the full Fulton class, and an exact ordered-flag cycle identity. The terms reduce to a projective-bundle integral over the canonical elliptic fiber. Homogeneity and invariance under tensoring the source bundle force that integral to vanish. This avoids the previously proposed global splitting of obstruction theories and extends the result to all the stated sectioned $E(3)$ surfaces with irreducible fibers, without a Picard-rank-two restriction. The [incidence derivation](../work/collision-incidence.md) gives the same cycle calculation on a smooth support-diagonal resolution.

The [horizontal-average reduction](../work/horizontal-average.md) generalizes this condition. On a very general $E(n)$ at prime rank, rationality and the prime cyclotomic polynomial give

$$
\sum_{b=0}^{r-1}\zeta^b I_{bF}=0
\quad\Longleftrightarrow\quad
I_0=I_F=\cdots=I_{(r-1)F}.
$$

Together with the evaluated sectors and translation cancellation, this equality is equivalent to all individual electric identities of nonzero fiber degree on this surface. The common horizontal value need not be evaluated, because it cancels in those PSU sums. Zero-fiber-degree electric identities are still outside this reduction.

The [surface-class comparison](../work/horizontal-comparison.md) identifies the normalized horizontal coefficient as $e^{\mathrm{vir}}(P_\nu^0)/\chi_\nu$. Its expansion contains Joyce's homogeneous surface-class Euler pairing plus explicit higher-relative-Chern terms. Their general semistable vanishing is not proved; the charge-two result computes their total contribution in that example without assuming termwise vanishing.

The [charge-four classification](../work/horizontal-charge-four.md) gives exactly three double-dual types: the trivial bundle with a length-four point defect, a charge-two Serre bundle with a length-two defect, and a slope-stable charge-four bundle. It provides proper Quot/GIT models and an explicit affine-line extension stratum. The entire [slope-stable bundle locus](../work/charge-four-bundle.md) is smooth of dimension seven and has ordinary Euler characteristic zero. The [generic attachment](../work/charge-four-gluing.md) has the exact formal equation $(tu,tv)$. The deeper [same-fiber attachment](../work/charge-four-same-fiber.md), with four distinct points on one smooth fiber, has equation $(\sigma u,\sigma va,\sigma vb)$ and contains all three components. Both Segre and virtual-cycle combinations are calculated. Coincident points, nodal support and the global integral remain; open Euler additivity cannot replace that operation.

The [ordinary obstruction theorem](../work/ordinary-obstruction.md) extends unobstructedness to every slope-stable rank-two zero-determinant sheaf at every charge on this very general surface. Thus the remaining obstruction is on the slope-strict locus. Its double dual is either trivial or a Serre extension with its unique section, and the note gives the exact all-charge Gieseker condition on the image of that section in the point defect. This is a geometric restriction on the remaining correction, not a virtual Euler decomposition.

At every rank $r>1$ on $E(n)$, $n\ge2$, the [minimal-charge theorem](../work/minimal-charge.md) proves that no semistable trivial-determinant sheaf has $0<c_2<r$, and that all sheaves at $c_2=r$ are evaluation kernels of length-$r$ point sheaves. The [family continuation](../work/horizontal-fulton-route.md) upgrades this to a functorial point-Quot presentation, including nonreduced bases. The [pencil-incidence formula](../work/pencil-incidence.md) gives its precise localized-Euler operation and explicit regular collision factors. A separate refined argument now evaluates the total minimal-charge integral as zero at every prime rank for $n\ge3$; the former rank-three numerical target is complete.

The [refined framing theorem](../work/framing-genus.md) proves a more general cutoff. For a fixed prime-rank charge with surface virtual dimension $d$, let $g$ be the gcd of all sufficiently large framing dimensions. The common normalized refined horizontal invariant has denominator dividing the quantum integer $[g]$, and an integral palindromic numerator of degree at most $d+g-1$. Therefore it vanishes when $d<1-g$. On $E(n)$, $n\ge3$, determinant zero and second Chern class $N$, an explicit ample polarization gives $g=\gcd(r,N)$, so

$$
2rN-(r^2-1)n<1-\gcd(r,N)
\quad\Longrightarrow\quad H_{r,0,N}(y)=0.
$$

This is a statement about the entire generalized horizontal invariant, including the higher-relative-Chern correction. It uses refined framing independence for both total and vertical contributions and polynomiality of the virtual genus on the proper pair space. Together with the charge-two borderline calculation, it proves $H_{r,0,r}(y)=0$ for every prime $r$ and $n\ge3$. At rank two, $E(3)$ and $N=4$, the same argument leaves an integral palindromic polynomial of degree eight with five free coefficients, so it does not establish the missing vanishing by a large-framing limit.

## Zero-fiber electric sector

The [twisted-sector reduction](../work/fiber-zero-twisted.md) identifies all nonalgebraic zero-fiber sectors with two geometric series $Z_0,Z_1$. The new [endomorphism-cover theorem](../work/endomorphism-cover.md) proves

$$
Z_0=Z_1=0
$$

at every charge on a very general $E(3)$. This is a complete virtual-Euler vanishing argument, rather than a calculation on a smooth open locus.

The [twisted obstruction argument](../work/twisted-spectral.md) uses the nontrivial order-two Brauer class to exclude rank-one twisted subobjects. Every rank-two object is therefore stable. A nonzero trace-free canonical-valued endomorphism would split the Brauer class over a rational quadratic extension of the elliptic base; Ulmer's theorem and a torsor descent argument exclude that extension. Thus the entire proper moduli space is smooth, including non-locally-free sheaves, and its virtual Euler number is its ordinary Euler number.

In even fiber degree, the generic endomorphism algebra is a quadratic field whose smooth projective curve has positive genus. Its integral order defines a canonical finite double cover of the base for each sheaf. The [family construction](../work/spectral-family.md) gives an algebraic support map on finitely many strata at each fixed charge. A fixed-cover fiber has a finite étale marking double cover, on which the generalized Jacobian acts by tensoring the associated rank-one module. Stabilizers lie in the affine kernel of the map to the normalization's positive-dimensional Jacobian. Every orbit therefore has Euler characteristic zero. Constructible Euler integration and descent through the marking torsor prove the claimed vanishing on the complete moduli space. This module construction retains boundary objects without a Fourier–Mukai sheaf assumption.

The [determinant comparison](../work/twisted-boundary.md) proves $Z_0=I_F$ at every coefficient. Its key step twists representatives so that their squares, canonical pairings and all Mochizuki numerical inputs agree, while the required positivity holds. A second comparison gives $I_0=I_F$ at every odd charge. Consequently the new theorem yields

$$
I_F=0,\qquad [q^{N-3}]I_0=0\quad(N\text{ odd}).
$$

The earlier exact toric localization calculation, including the cancellation $42174-42174=0$ at virtual dimension nine, is retained with reproducible code and source provenance. The new theorem subsumes those finite twisted support bounds. The zero twisted series have all required analytic properties; convergence of the remaining $I_0$ is not established.

For a very general surface, put $J=I_0+I_F$, $M_0=2^{32}+2^{16}-2$, and $M_1=2^{32}-2^{16}$. Once $I_0=I_F$, the remaining zero-electric transformation is the single coupled relation

$$
J(-1/\tau)=2^{-16}\tau^{-18}
\bigl(J+M_0Z_0+M_1Z_1\bigr)(\tau).
$$

The [scalar modular reformulation](../work/elliptic-modular-remainder.md) expresses this as weight-$-18$ modularity for $\Gamma_0(2)$ together with two translation projections. The new geometric identity makes $J=2Z_0$ under the target. Writing $G=J|_{-18}S$, the even projection gives $G+G|T=(2^{16}+1)J$. Therefore the full-level trace $J+J|S+J|ST$ equals $(2^{16}+2)J$. The trace is invariant under the full modular group, so $J$ is too; substituting back forces $J=0$ and then $Z_1=0$.

Consequently the complete target on this very general $E(3)$ is equivalent to

$$
I_0=I_F=Z_0=Z_1=0.
$$

This deduction allows meromorphic poles and does not assume negative-weight holomorphy. The earlier nonzero meromorphic test functions violate $Z_0=I_F$ and are excluded by geometry. With the new theorem, three of the four series already vanish. The full target on this surface is therefore equivalent to the single remaining statement $I_0=0$. Its only possible terms are even second Chern classes, and the completed charges zero and two give the form $I_0=qA(q^2)$.

## Extension to every elliptic height

The new [low-genus theorem](../work/low-genus-bisection.md) proves that every irreducible bisection on a very general sectioned $E(n)$, $n\ge3$, has geometric genus at least $n-2$. This is a deduction from Ulmer's explicit global differential forms, not a statement attributed to his published rational-curve theorem. If a genus-$g<n-2$ family dominated the surface moduli, those forms would produce $n-2$ independent holomorphic one-forms on each normalized curve unless all their pullbacks vanished. Vanishing puts the family in Ulmer's distribution. The fixed image in the $(j,k)$ plane is then forced to be a rational graph, and its Weierstrass equation has odd branching at all $6n$ zeros of the coefficient $B$, a contradiction. The published source and precise excerpts are retained locally.

A trace-free canonical-valued endomorphism of a nontrivial rank-two twisted sheaf would split its Brauer class over a quadratic base cover of genus at most $n-3$. The new bisection bound and the torsor descent argument exclude that splitting. Thus all these twisted moduli are unobstructed. In even fiber degree their endomorphism-cover normalization has genus at least $n-2$, so the complete Picard-action proof applies and their virtual Euler numbers vanish at every charge.

The [all-height comparison](../work/all-height-horizontal.md) transports that zero to ordinary horizontal invariants. It uses the explicit family

$$
y^2=x^3+(2+t^{2j}R(t))x+(t^{2j}-R(t)),
\qquad
P=(t^{-2j},t^{-3j}+t^j),
$$

where $j=4k-n\in\{0,\ldots,7\}$ and $k$ is odd. The [family construction](../work/section-comparison-family.md) proves generic nodality and that $a=P-B-(n+j)F$ has square $-8k$ and nonzero mod-two class. Two exact Mochizuki comparisons give

$$
\boxed{I_F=0,\qquad [q^{N-n}]I_0=0\quad(N\text{ odd})}
$$

on every sectioned nodal $E(n)$, including surfaces of larger Picard rank. The zero-flux comparison uses odd Euler characteristic and identical universal inputs on the target surface itself, so it does not assume a coprime deformation theorem for zero flux. Even zero-flux charges remain outside this argument.

The [all-height sector table](../work/all-height-remainder.md) evaluates all four SU and PSU functions in terms of this single remaining $I_0$. In particular, on a very general $E(n)$,

$$
U_F=-\frac{(-1)^n}{16}\eta(2\tau)^{-12n},\qquad
F_F^{\mathrm{PSU}}=I_0-2^{12n-4}\eta(\tau/2)^{-12n}.
$$

The eta transformation already matches the displayed terms, so the electric-$F$ S-identity alone forces $I_0=0$. Conversely, this vanishing makes every SU and PSU function a finite holomorphic eta combination, with absolute convergence and the required S-transformations. Thus the full rank-two target on every very general $E(n)$, $n\ge3$, is equivalent to the remaining even-charge zero-flux horizontal vanishing.

## Generalized blowup route

The [odd-exceptional theorem](../work/exceptional-horizontal.md) proves the stable horizontal series $\widehat I_e$ is zero at every charge after blowing up a point on a smooth fiber away from the section. It extends the twisted cover argument to the blowup and matches its twisted and ordinary determinants through Mochizuki's numerical inputs.

A generalized horizontal blowup identity would give

$$
0=\widehat I_e=\frac{\Theta_{A_1,1}}{\eta^2}I_0,
\qquad \frac{\Theta_{A_1,1}}{\eta^2}=2q^{1/6}(1+O(q)),
$$

and hence $I_0=0$. The [source investigation](../work/divisible-blowup-source.md) identifies the precise missing extension: the published virtual blowup proof assumes a coprime base determinant, while a stable odd-exceptional bundle can push forward to $I_x\oplus I_x$. Its universal exceptional coefficients are already formally independent of all point-descendant variables. What remains is a trace-compatible framed or perverse wall identity for the actual generalized horizontal pair invariant. Killing the extra positive-rank split terms and identifying the same exceptional operator would complete this route; that operational construction is not yet proved.

The [operational continuation](../work/operational-blowup-wall.md) now constructs the relevant threefold perverse heart and bounds the nilpotent support of torus-fixed wall objects. The [mixed extension calculation](../work/exceptional-extension-operator.md) compares the actual deformation complexes: two positive-rank factors retain a genuine trace cosection, while positive-plus-exceptional factors give a reduced/unreduced module bracket. KLT's numerical rigidity then determines the individual exceptional action. This is not an identification of virtual VW numbers with Behrend-weighted Euler numbers.

On the geometric side, [both adjacent completion functors](../work/finite-algebra-git.md) are projective in families, and the [pushout construction](../work/pushout-wall.md) proves projectivity for a single coarse-wall Joyce–Song pair. It avoids the failed base-change assumption for coinduction. The remaining gate is full flag/master stability: its Hilbert–Mumford conditions still need to be matched to the actual KLT auxiliary conditions before the wall sequence can be assembled. A direct flag-forgetting shortcut is false. No generalized blowup formula or even-charge $I_0$ vanishing is claimed from these components alone.

## Analytic progress

The [rank-three convergence theorem](../work/rank-three-convergence.md) now proves that the complete connected finite part $R_3(q)$, the universal series $\overline B_3(q)=P(q^3)e^{R_3(q)}$, and its inverse $J$ are holomorphic near $q=0$. Their coefficients have exponential bounds. This improves the earlier factorial estimate for this specific missing rank-three datum; it does not assert convergence of every general equivariant product or global modular continuation.

The [new analytic estimate](../work/convergence.md) improves the earlier failure of a fixed-contour limit argument. Shrinking the contour with the coefficient number gives

$$
|f_n(0)|\leq C^n n!
$$

for fixed compact toric products used to extract vertical universal functions. Thus their Borel transforms have positive radius of convergence. The original series need not converge from this estimate alone.

The [exact moving-pole calculation](../work/column-residue.md) gives, for the rank-two auxiliary $\mathbb P^2$ product,

$$
\left|\operatorname{Res}_{s=-1/(n+i)}\frac{f_n(s)}s\right|
\sim\frac{\sqrt{\cosh\pi}}\pi\,16^n.
$$

This rules out a subexponential estimate for the sum of absolute residue magnitudes. It remains compatible with the exponential estimate sufficient for some positive cusp-convergence radius. A separate family of square-partition summands grows faster than exponentially on shrinking contours, so a successful argument must use cancellation or a different representation.

The [new rank-two cancellation formula](../work/rank-two-cancellation.md) proves that the signed sum over all poles is nevertheless subexponential in this solved model. Writing $P(q)=\prod_{m\ge1}(1-q^m)$, the compact specialized series is $P(q)^{36}P(q^4)^{18}/P(q^2)^{57}$, and the other poles cancel the $16^n$ column residue up to subexponential error.

The [all-rank recursion](../work/residue-recursion.md) isolates the remaining analytic issue: collision groups and lower-degree coefficients at shifted Coulomb data. It bounds pole order independently of degree and the number of possible poles by $O(n\log n)$ for fixed rank and chart set. Exact rank-three computations show that a double pole survives even in [the local blowup ratio](../work/blowup-collision.md); the individual quotient does not eliminate this obstruction.

The [finite-product estimate](../work/grouped-residue-bound.md) now bounds the elementary rectangle residue factors and fixed-order regularized derivatives exponentially in rectangle area. Their shifted centers lie in [finite permutation orbits](../work/weyl-residue-orbit.md), with bounded active-chain length. Uniform estimates on the remaining regular coefficient jets or on the complete shifted chart product are still missing. A [rational countermodel](../work/interpolation-bound.md) proves that pole geometry and generic convergence alone cannot supply the required specialization bound; it is not a counterexample involving geometric invariants.

A different route now isolates the missing universal datum explicitly. The [toric finite-part derivation](../work/toric-free-energy.md) evaluates the self-dual local series and proves

$$
R_r(q)=-\frac12\operatorname{CT}_{s=0}
\left.\partial_b^2\log Z_r(q;s,bs;1)\right|_{b=-1},
\qquad
\log\overline B_r=R_r+\log\prod_{k\ge1}(1-q^{rk}).
$$

The [self-dual defect calculation](../work/self-dual-defect.md) restricts that derivative to nested partition chains with at most two Maya particle-hole transfers. The uninserted partition sum is known exactly. The connected inserted sum has now been evaluated by convergent contours at rank three; the analogous general-rank analytic problem remains.

The [ribbon trace](../work/ribbon-trace.md) gives exact all-size insertion kernels, and the [ribbon moment identity](../work/ribbon-bound.md) cancels their high polynomial growth. The new [classical-profile calculation](../work/classical-profile.md) evaluates the full bulk one-point trace by theta functions, derives a classical profile factorization, and computes its first connected correction. It then sums the complete one-transfer first response over every background partition and every ribbon length. Both needed Laurent coefficients, $u$ and $u^{-1}$, are explicit contour expressions involving logarithms and a dilogarithm, with positive cusp-convergence radius.

This includes the proper rational contribution previously missing from the bare-sector argument. The [profile Ward calculation](../work/profile-ward.md) establishes fixed-mass convergence and pole cancellation. The [two-edge calculation](../work/two-edge-response.md) evaluates the complete connected rank-three sector with one ribbon on each distinct edge, including all contacts. The [diagonal calculation](../work/diagonal-response.md) evaluates the complete equal-partition connected sector and the full first-response subtraction. The [same-edge block calculation](../work/same-edge-response.md) also evaluates the contact-inclusive double-creation contribution with positive convergence radius.

The [linear-current calculation](../work/linear-current-response.md) evaluates every linear Heisenberg term of the physical Ext-ratio variation, with all background, ribbon and contact sums included and a positive convergence radius. Its diagonal terms exhaust the first-response normalization. The remaining quartic trace has a new [exact contact assembly](../work/quartic-assembly.md): the complete one-transfer outer contact cancels the mass-independent internal term before finite-part extraction, including the required Dirac-sea correction.

The [one-box Lax theorem](../work/one-box-lax-response.md) and [two-box continuation](../work/two-box-lax-response.md) establish the intrinsic generic-shape profile calculus. The final [shuffle-current identity](../work/shuffle-transition.md) then handles every external size at once, using the sourced Heisenberg action and its full creation-vertex normalization. Generic skew configurations and their basis-variation contacts are retained. The [uniform chain theorem](../work/chain-response.md) sums the ordered Cauchy integrations to a logarithm and a double-log Cauchy integral before taking bounds. It gives a common bidisk in the independent background and external variables, with coefficients bounded by $CA^SB^N$.

Combining that regular response with the already evaluated double-creation, equal-partition and distinct-edge sectors exhausts the original connected derivative. Hence

$$
|[q^m]R_3(q)|\le CA^m
$$

for suitable constants. Exponentiation gives the stated convergence of $\overline B_3$ and $J$. The simple outer-contour proposal remains false; the completed formula includes the background term it omitted. The rank-three quadratic identity and global continuation/S-transformation remain unproved.

## Modular reduction

The [modular constraint note](../work/modular-constraint.md) combines the exact T phases already fixed by the exponent lattice with the restricted algebraic-electric Fourier transform. It refines the older coset aggregates into sums over joint intersection and quadratic-phase shells. This makes the required twisted comparison more precise without assuming an individual-sector S-transformation absent from the stated proposition.

## Remaining target

The full proposition still requires each individual electric sector on every specified surface and prime rank, actual cusp convergence, global meromorphic continuation, and its exact S-identity. On rank-two very general sectioned $E(n)$, the only unevaluated sector is the generalized even-charge zero-flux horizontal one. At $n=3$ its next coefficient is $c_2=4$; the generalized blowup wall identity offers an all-charge route. Rank-three cusp convergence of the missing local datum is complete; the next analytic target is its quadratic identity and global continuation. No general resolution or counterexample is claimed.

The [research-state record](../work/README.md) lists the durable derivations and continuation targets. The unit remains active, with no claimed general resolution.
