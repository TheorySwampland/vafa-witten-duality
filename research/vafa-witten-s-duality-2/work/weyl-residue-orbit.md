# Finite orbit of residue centers

Date: 2026-11-15. Status: new combinatorial reduction from the established residue transformation; awaiting independent review. No uniform coefficient bound is proved here.

## Result

At a fixed collision of Coulomb pole hyperplanes, iterating the partial Weyl transformation does not generate an unrestricted family of new center points. The centers lie in a finite permutation orbit. Active residue steps increase an inversion count and lower an explicit quadratic potential, so a chain has at most \(\binom r2\) steps for rank \(r\).

For the full VW mass resonance

\[
1=m\epsilon_1+n\epsilon_2,\qquad m,n>0,
\]

the centers are

\[
a_j^{\sigma}=jm\epsilon_1+\sigma(j)n\epsilon_2,
\qquad j=0,\ldots,r-1,\quad \sigma\in S_r.
\tag{1}
\]

The unique terminal permutation is the reversal. Its center lies outside every actual Coulomb pole hyperplane. The total instanton-degree decrement along a chain from the original framing to this terminal center is

\[
mn\binom{r+1}{3}.
\tag{2}
\]

This is a finite structure for organizing collision residues. It does not make the full recursion a finite evaluation problem: regular remainders and their jets at intermediate centers are still needed, and their bounds must be uniform as the resonance integers grow.

## Source transformation

[Sysoeva–Bykov, arXiv:2209.14949v2, §3.1](https://arxiv.org/html/2209.14949v2#S3.SS1), equations (3.1) and (3.2), sends a pole with selected coordinates

\[
a_u=\alpha+M_u\epsilon_1+N_u\epsilon_2,
\qquad
a_v=\alpha+M_v\epsilon_1+N_v\epsilon_2
\]

to the point obtained by exchanging \(N_u,N_v\). If

\[
(M_u-M_v)(N_u-N_v)>0,
\]

the residue contains a factor \(q^{(M_u-M_v)(N_u-N_v)}\). We use this transformation and its actual-pole criterion as established input. The residue theorem is initially stated at an isolated hyperplane; collisions require the grouping prescription in [the recursion note](residue-recursion.md).

The statements below concern center points under this transformation. They do not replace that grouping prescription with an unsupported termwise substitution at a multiple intersection.

## Full mass resonance

At the original VW framing \(a_j=j\), the resonance equation gives \(a_j=jm\epsilon_1+jn\epsilon_2\). Fix the first-coordinate assignment \(jm\) and exchange only second coordinates. This proves closure in (1), with at most \(r!\) centers.

For \(u<v\), a pair is active precisely when \(\sigma(u)<\sigma(v)\): its two integer coordinate differences have the same sign. Swapping these values changes the permutation to \(\sigma'\). Define

\[
C(\sigma)=\sum_{j=0}^{r-1}j\sigma(j).
\]

Then

\[
C(\sigma)-C(\sigma')
=(v-u)(\sigma(v)-\sigma(u))>0,
\tag{3}
\]

and the instanton-degree decrement of this step is exactly \(mn\) times (3). The ordinary inversion number increases by

\[
1+2\#\{u<j<v:\sigma(u)<\sigma(j)<\sigma(v)\},
\]

so every directed chain has length at most \(\binom r2\). A permutation with no active pair must be strictly decreasing, hence is the reversal \(w_0(j)=r-1-j\).

For the reversal, every nonzero difference has one positive and one negative lattice coordinate. Thus the actual-pole criterion shows that the full local coefficient is regular there, even though some individual localization terms can still have apparent poles.

Summing (3) along any chain telescopes. In particular,

\[
C(\mathrm{id})-C(w_0)
=\sum_jj^2-\sum_jj(r-1-j)
=\binom{r+1}{3},
\]

proving (2). More generally, the degree already consumed on reaching \(\sigma\) is \(mn(C(\mathrm{id})-C(\sigma))\), independent of the chosen path.

The same quantity is the varying part of the classical quadratic expression:

\[
\frac{\sum_j(a_j^{\sigma})^2}{2\epsilon_1\epsilon_2}
=\text{a term independent of }\sigma+mnC(\sigma).
\]

This connects the elementary sorting argument to the classical-factor transformation accompanying the source residue formula.

## Rank-three example

For \(r=3\), all six centers have the following invariants. A permutation is written as its ordered list of images of \(0,1,2\).

| Permutation | \(C(\sigma)\) | Inversion count | Degree consumed from the original center |
| --- | --- | --- | --- |
| \(012\) | 5 | 0 | 0 |
| \(021\) | 4 | 1 | \(mn\) |
| \(102\) | 4 | 1 | \(mn\) |
| \(120\) | 2 | 2 | \(3mn\) |
| \(201\) | 2 | 2 | \(3mn\) |
| \(210\) | 1 | 3 | \(4mn\) |

The direct exchange of colors zero and two goes from \(012\) to \(210\) with cost \(4mn\); adjacent exchanges provide longer paths with the same total cost. The existing low-degree collision calculation need not be repeated to obtain this structure.

## General VW pole

Suppose a selected color difference gives a resonance

\[
d=M\epsilon_1+N\epsilon_2,\qquad 1\le d\le r-1,\quad M,N>0.
\]

Set

\[
g=\gcd(d,M,N),\qquad h=d/g,\qquad m=M/g,\qquad n=N/g.
\]

Then \(h=m\epsilon_1+n\epsilon_2\), and \(h\) is the least positive integer in the lattice \(\mathbb Z\epsilon_1+\mathbb Z\epsilon_2\). Indeed, uniqueness of real coordinates in the nonreal basis implies that an integer \(k\) lies in that lattice exactly when \(d\mid kM\) and \(d\mid kN\), equivalently \(h\mid k\).

Consequently the color indices split into blocks according to their residue modulo \(h\). A block is indexed as \(b,b+h,\ldots,b+(s_b-1)h\), with center coordinates

\[
a_{b,t}^{\sigma_b}
=b+tm\epsilon_1+\sigma_b(t)n\epsilon_2,
\qquad \sigma_b\in S_{s_b}.
\tag{4}
\]

A partial Weyl exchange stays inside a block. Shifts by lattice elements cannot change the lattice coset, so no new cross-block pole can appear during the iteration. The orbit therefore has at most

\[
\prod_bs_b!\le r!
\]

centers. The previous sorting proof applies independently in each block. Every chain has at most \(\sum_b\binom{s_b}{2}\) steps, and the maximum total decrement is

\[
mn\sum_b\binom{s_b+1}{3}.
\]

At the blockwise reverse center, within-block differences have mixed-sign coordinates and cross-block differences are not lattice vectors; hence that center has no actual Coulomb pole.

## General lattice center

The finite-orbit observation is not restricted to arithmetic progressions. In one lattice-coset block, write

\[
a_j=\alpha+M_j\epsilon_1+N_j\epsilon_2.
\]

Sort the \(M_j\) and hold that order fixed. Partial Weyl transformations permute the multiset of \(N_j\), leaving both coordinate multisets invariant. The potential \(\sum_jM_jN_j\) decreases by the positive rectangle cost at every active step. For distinct coordinates the inversion argument again bounds the chain length by \(\binom{s}{2}\); repeated coordinates can only remove active pairs. A terminal assignment reverses the ordering of the two coordinate multisets and has no actual same-sign pole.

This is the appropriate closure statement for the center points that arise after one or more residue operations.

## Remaining analytic data

A generic perturbation separates the hyperplanes and makes the isolated residue formula applicable. Sending that perturbation to zero returns the finite set of centers above. The tangent directions and Taylor coefficients of the perturbed arguments still vary; the orbit theorem alone does not determine them.

Moreover, residues determine polar parts, not the holomorphic remainder of a meromorphic germ. On an iterated collision, poles in an explicit prefactor can multiply regular Taylor coefficients of the next partition function. Those coefficients can enter the final simple residue. Thus one cannot obtain all collision residues merely by following paths to the reverse center and multiplying residue factors. A valid implementation must retain the needed regular-remainder jets at intermediate centers as well.

The earlier uniform pole-order bound means that, at fixed rank and chart set, only finitely many jet orders can affect a grouped residue. This is a useful finite organization, but it is not a uniform bound on the jets as the resonance integers grow.

For example, at a full resonance with \(\epsilon_1=\alpha/(m\alpha+n\beta)\) and \(\epsilon_2=\beta/(m\alpha+n\beta)\), the reverse center is separated from the allowed same-sign pole hyperplanes by a distance of order

\[
\frac{\min(m,n)}{m+n},
\]

with constants depending on the fixed nonreal basis. A numerator zero may remove an allowed hyperplane in a particular coefficient; the displayed distance concerns the structural pole set. This separation shrinks along skinny rectangles, such as \(n=1,m\to\infty\). Consequently a fixed-parameter convergence theorem cannot provide uniform constants merely because the orbit contains at most \(r!\) centers.

The remaining concrete target is a majorant for the finite family of regular-remainder jets, with its parameter dependence controlled by the rectangle cost. Such a bound, together with exponential bounds on the finite residue products and the existing \(O(k\log k)\) pole count at instanton degree \(k\), could supply the desired exponential coefficient estimate. No such majorant has been established here.
