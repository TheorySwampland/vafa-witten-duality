# Fiber-degree-zero horizontal contribution

Date: 2026-11-15. Status: exact finite-coefficient vanishing and a remaining all-coefficient identity; awaiting independent review. The target is the normalized horizontal difference $I_0-I_F$ on the rank-two $E(3)$ example in [the elliptic target](elliptic-target.md). No full vanishing theorem is claimed here.

Continuation: [the point-collision calculation](horizontal-collision.md) proves the $c_2=2$ zero-flux coefficient vanishes. The newer [determinant comparison](twisted-boundary.md) proves $I_0=I_F$ at every odd second Chern class and identifies $Z_0=I_F$ at every coefficient. The finite vanishing argument below remains valid. The current support bounds are $I_0=O(q)$ and $I_F=O(q^3)$, and the $c_2=4$ coefficient of $I_0$, at exponent $q^1$, is the first remaining comparison.

Further continuation: [the endomorphism-cover theorem](endomorphism-cover.md) proves $Z_0=Z_1=0$ and hence $I_F=0$ and every odd-charge $I_0$ coefficient zero. Only even zero-flux horizontal charges remain. The finite-range and failed ample-twist arguments below document the earlier route; they do not limit the new all-coefficient conclusion for $I_F$.

## Exact cancellation within the Mochizuki range

Use $K=F$, $\chi(\mathcal O_X)=3$, $F^2=0$, and the only Seiberg–Witten basic classes $0,F$, with values $1,-1$. For determinant $c=mF$ and second Chern class $N$,

$$
\operatorname{vd}=4N-9,\qquad
\chi(E)=6-N.
$$

[Göttsche–Kool, Theorem 2.3, Proposition 3.3 and Corollary 3.4](https://arxiv.org/html/1703.07196v4#S3) express the virtual Euler invariant by a sum of two Seiberg–Witten terms. The universal Hilbert-scheme series has seven numerical inputs

$$
(a^2,\ a\cdot c,\ c^2,\ a\cdot K,\ c\cdot K,\ K^2,\ \chi(\mathcal O_X)).
$$

For either $a=0$ or $a=F$ and every $c=mF$, these are exactly

$$
(0,0,0,0,0,0,3).
$$

The additional explicit terms also agree: $a(c-a)=0$ and $\chi(c-2a)=\chi(2a-c)=3$. Thus the two summands are identical apart from their opposite SW factors. Their cancellation uses the proved universal structure and does not assume a conjectural closed form for any universal function.

Choose $m>2$. Then $c\cdot H>2K\cdot H$ and both basic classes occur with strict slope inequality in Mochizuki's sum. Its remaining numerical hypothesis is

$$
\chi(E)>0\quad\Longleftrightarrow\quad N<6.
$$

For the flux $F$, take odd $m\ge3$ and an auxiliary ample polarization $H'$ with $F\cdot H'$ odd, for example $H'=B+\beta'F$ with integer $\beta'>3$. Then $c\cdot H'$ is odd, so stable and semistable sheaves coincide for all $N$. The cancellation applies for $N<6$. The tensor and polarization comparisons already recorded in [the stability note](stability.md), followed by subtraction of the independently invariant vertical branch, transfer the horizontal answer to determinant $F$ and the fixed polarization of the elliptic target.

Consequently

$$
[q^{N-3}]I_F=0\qquad(N<6).
$$

The negative-$N$ range is also empty by the ordinary sheaf Bogomolov inequality. For zero flux, choose even $m\ge4$. When $N$ is odd, $\chi(E)=6-N$ is odd; a rank-one factor cannot have the same reduced Hilbert polynomial as $E$. Thus the same stable-moduli argument proves

$$
[q^{N-3}]I_0=0\qquad(N<6,\ N\text{ odd}).
$$

In particular, the nonnegative stable zero-flux cases covered are $N=1,3,5$. The cases $N=2,4$ remain generalized semistable cases and are not covered by this identification. [Göttsche–Kool, Remark 2.5](https://arxiv.org/html/1703.07196v4#S2) gives a semistable extension for Mochizuki's oriented reduced Bradlow-pair invariants, but identifying the necessary insertion and obstruction theory with the generalized **horizontal** VW term requires an additional argument. The full VW one-term pairs formula alone does not supply that identification.

## Zero second Chern class

There is a direct calculation for the remaining leading coefficient. On a simply connected surface, a slope-semistable rank-two sheaf with $c_1=c_2=0$ has double dual with trivial projectively flat factors and no point defect; $H^1(\mathcal O_X)=0$ eliminates extensions, leaving $\mathcal O_X^{\oplus2}$.

[Tanaka–Thomas, §6.3, immediately after equation (6.30)](https://arxiv.org/html/1702.08488v4#S6.SS3) explicitly show that the horizontal Joyce–Song component associated with $(\mathcal O_X^{\oplus2},0)$ contributes zero because of its remaining holomorphic-two-form obstruction. Their local horizontal calculation uses $p_g>0$ and $h^{0,1}=0$; it does not require ampleness of $K_X$. Therefore

$$
[q^{-3}]I_0=0.
$$

The corresponding total VW invariant can still be nonzero, because it contains the vertical component. This is why total multiple-cover numbers cannot be inserted as horizontal corrections without computing the fixed-locus decomposition.

## Why an ample twist does not finish the cancellation

Tensoring by a large ample line bundle does remove $\chi(E)>0$ as a numerical obstruction to applying Mochizuki's theorem. It also changes the universal inputs, so the identical-summand argument above no longer applies.

This can be stated exactly. Set

$$
c=mF+2kH,\qquad
C=c^2,\qquad v=c\cdot F=2k(H\cdot F)>0.
$$

Write $A_i=A_i(s,1,q/(2s))$ for the universal series in Göttsche–Kool, and use $q$ temporarily as the second-Chern-class variable in their equation (17). The $a=0$ summand before its SW sign and common Mochizuki prefactor is

$$
W(C,v)=
A_3^{C}A_5^{v}A_7^3(2s)^3
\left(\frac{2s}{1+2s}\right)^{3+(C-v)/2}
\left(\frac{-2s}{1-2s}\right)^{3+(C+v)/2}.
$$

The ratio of the $a=F$ summand to this one is

$$
R(s,q)^v,\qquad
R(s,q)=q\,A_2(s,1,q/(2s))
\left(\frac{1-4s^2}{4s^2}\right)^2.
$$

To see this, $a\cdot c$ changes from $0$ to $v$, the explicit power of $q$ changes by $v$, and both Euler-characteristic exponents decrease by $2v$. Therefore the signed SW sum becomes

$$
W(C,v)\bigl(1-R(s,q)^v\bigr).
$$

Although $v$ is even, $R^v$ is not identically one: $R$ begins in degree one in $q$. What is needed is vanishing of the specified coefficient after the $s^0$ extraction and the shift of $c_2$ produced by tensoring. That is a genuine identity among universal series and residues. Parity of $c\cdot F$ by itself is not a proof.

Tensoring only by powers of $F$ avoids these new universal inputs but leaves $\chi(E)=6-N$ unchanged, so it cannot extend the established range beyond $N<6$. The conjectured strong form in Göttsche–Kool removes other hypotheses, not this positivity hypothesis.

## Spectral route and its concrete boundary

[The spectral note](elliptic-spectral.md) gives a different possible mechanism. Ulmer proves that a very general $E(3)$ has no rational multisection other than the zero section. Hence reduced irreducible spectral bisections have positive normalization genus. This supports an argument using Jacobians, but neither a fiberwise topological Euler calculation nor a positive-genus observation establishes vanishing of the virtual Euler invariant.

The degenerate spectral support cannot be discarded. The spectral note constructs slope-stable locally free sheaves

$$
0\longrightarrow\mathcal O_X(-F)\longrightarrow E
\longrightarrow I_Z(F)\longrightarrow0
$$

with $c_1(E)=0$, $c_2(E)=5$, where $Z$ consists of five points on distinct smooth fibers. Their generic spectral support is the repeated zero section $2B$. They are stable for $H=2B+\beta F$ with odd $\beta>8$ on a very general surface. Their total horizontal invariant vanishes by the exact coefficient calculation above, but the geometry is nonempty.

Thus a complete spectral proof must both transport the obstruction theory through the Fourier–Mukai description and account for the nonreduced support, including point defects and strictly semistable limits. A simple argument about extensions of two line bundles is insufficient: ideal-sheaf factors contribute additional extension classes.

## Remaining target

The calculations above prove specific coefficients of $I_0-I_F$ vanish and isolate two concrete routes to the full identity. The first is a coefficient-extraction identity for $W(C,v)(1-R^v)$, together with the generalized horizontal comparison. The second is a virtual spectral-Jacobian argument with an explicit treatment of the repeated-section locus. Neither route presently proves $I_0=I_F$ or the stronger expected $I_0=I_F=0$ for every coefficient.

## Structural comparison route

There is also a weaker structural target than evaluating every horizontal invariant. It suffices to show that normalized rank-two horizontal invariants at a fixed virtual dimension depend on the determinant only through its pairings modulo two with the canonical class and Seiberg–Witten basic classes. On $E(3)$, determinants $0$ and $F$ have identical such pairings and identical squares, hence identical virtual dimensions for every $N$. This would prove $I_0=I_F$ without proving either series is zero.

A relevant primary announcement is [Joyce's January 2023 slides, Theorem 3.1, pages 13–14](https://people.maths.ox.ac.uk/joyce/ADK60.pdf). It states this restricted determinant dependence for universal fixed-determinant homology classes after a formal fractional-line-bundle normalization. Page 4 identifies the underlying longer manuscript as unfinished work. The [author's publication list](https://people.maths.ox.ac.uk/joyce/publ.html), inspected on 2026-11-15, provides the general wall-crossing paper but no full manuscript for that structure theorem. Accordingly, the announcement is a route to investigate, not an established missing input in this report.

The needed insertion is compatible with the formal normalization: replacing a universal Chern character $\operatorname{ch}(\mathcal E)$ by $e^{\lambda}\operatorname{ch}(\mathcal E)$ leaves $\operatorname{ch}(\mathcal E^\vee)\operatorname{ch}(\mathcal E)$ unchanged. Grothendieck–Riemann–Roch therefore leaves the trace-free virtual tangent Chern character, and its virtual Euler insertion, unchanged. If the announced homology-class comparison applies and its generalized Euler pairing agrees with the horizontal VW prescription, pairing with this insertion gives the desired equality coefficientwise.

Two precise inputs remain: a proof of the required restricted determinant-dependence statement, and the identification of the generalized surface-class pairing with the horizontal Joyce–Song contribution when strictly semistable objects occur. The full Higgs wall-crossing theorem alone does not establish this latter fixed-locus identification. This route avoids evaluating the unknown universal functions, but does not presently close the residual identity.
