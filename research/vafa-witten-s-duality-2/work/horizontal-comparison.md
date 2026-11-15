# Horizontal invariant and generalized surface class

Date: 2026-11-15. Status: exact pair-level reduction and explicit comparison defect; awaiting independent review. The semistable identification with a single virtual-Euler insertion on Joyce's surface invariant has not been established. The determinant-dependence announcement in [the horizontal note](elliptic-horizontal.md) remains an announcement, not an input theorem.

## Pair-level result

Let $X$ satisfy the task's hypotheses, fix a rank-$r$ charge $\alpha=(r,c,\frac12c^2-n)$, and write

$$
d=\operatorname{vd}(c,n),\qquad \lambda=\chi(E\otimes H^\nu)
$$

for sufficiently large $\nu$. Let $P_\nu^0$ be the locus of Joyce–Song Higgs pairs with zero Higgs field. It is the proper moduli scheme of stable surface Joyce–Song pairs $(E,s)$ with fixed determinant. It carries the reduced surface-pair perfect obstruction theory. Write $T_{P_\nu^0}^{\mathrm{vir}}$ for its virtual tangent class.

Let $h_\alpha$ be the normalized horizontal coefficient: the coefficient of $q^{a+d/(2r)}$ in $I_c$, in the convention $rU_c=I_c+V_c$. Then

$$
\boxed{
h_\alpha=\frac1{\lambda}
\int_{[P_\nu^0]^{\mathrm{vir}}}
c_{d+\lambda-1}\!\left(T_{P_\nu^0}^{\mathrm{vir}}\right)
=\frac{e^{\mathrm{vir}}(P_\nu^0)}{\lambda}.
}
\tag{1}
$$

This formula includes strictly semistable underlying sheaves. It converts the horizontal problem into a virtual Euler problem on a proper surface-pair scheme; it does not replace that scheme by the coarse moduli of semistable sheaves.

The fixed/moving decomposition that proves (1) is supplied by Liu's symmetrized-pullback description. See [the local Liu source](../input/arxiv-2309.03673v3/source/VW-invars.tex), the shifted-cotangent example at lines 519–577 and the comparison with the Tanaka–Thomas pair obstruction theory at lines 1025–1070. At zero Higgs field, the fixed part is precisely the surface-pair tangent complex, while the moving part is its negative dual with the nontrivial scaling character:

$$
N^{\mathrm{vir}}=-\mathfrak t\otimes
\left(T_{P_\nu^0}^{\mathrm{vir}}\right)^\vee.
$$

Its virtual rank is the negative of $D=d+\lambda-1$. Thus localization gives $(-1)^D e^{\mathrm{vir}}(P_\nu^0)$. Multiplying by the defining pair factor $(-1)^{\lambda-1}/\lambda$ and the flux-sector factor $(-1)^d$ cancels the signs, proving (1). Changing whether the Higgs character is denoted $\mathfrak t$ or $\mathfrak t^{-1}$ does not change this nonequivariant numerical formula.

## What Joyce's theorem gives

Let $\mathfrak M_\alpha^{\mathrm{ss,pl}}$ be the scalar-rigidified surface-sheaf stack. Under $h^1(\mathcal O_X)=0$, fixing the connected component fixes the determinant. Its reduced virtual tangent class is

$$
\mathcal T_\alpha=-R\pi_*R\mathcal Hom(\mathcal E,\mathcal E)_0
$$

in K-theory, of rank $d$. This class descends through scalar rigidification even when a universal sheaf exists only on the unrigidified stack.

The forgetful map $p:P_\nu^0\to\mathfrak M_\alpha^{\mathrm{ss,pl}}$ is smooth. Its relative tangent bundle $\mathcal R_\nu$ is a genuine vector bundle of rank $\lambda-1$, obtained from the framing bundle modulo the chosen section. The compatible reduced obstruction theories give

$$
T_{P_\nu^0}^{\mathrm{vir}}=p^*\mathcal T_\alpha+\mathcal R_\nu.
\tag{2}
$$

[Joyce, arXiv:2111.04694v1, Theorem 1.20](https://arxiv.org/html/2111.04694v1#S1.SS4) defines the canonical reduced homology class $J_\alpha$ and proves

$$
\boxed{
J_\alpha=\frac1\lambda p_*
\left([P_\nu^0]^{\mathrm{vir}}\cap
c_{\lambda-1}(\mathcal R_\nu)\right)
\in H_{2d}(\mathfrak M_\alpha^{\mathrm{ss,pl}},\mathbb Q).
}
\tag{3}
$$

Here the pushforward is the Betti-homology operation in Joyce's construction. The map to the semistable stack need not be a projective bundle when strictly semistable sheaves occur.

The [retained author-source excerpt](source/joyce-2111.04694v1/theorem-1-20.tex) is from lines 1025–1052 of the source retrieved on 2026-11-15. The compressed source at the versioned arXiv endpoint has SHA-256
$\mathtt{e29de04471e0d6978cafcdb714e34fefa4b362a66e107b328ea3fc0a7319c79f}$.
The uncompressed full source has SHA-256
$\mathtt{eb7ee9506ea6dbb4f1274951ff43bce9a8ddf373992d8148c2f2afe035fae3d7}$.

## Exact comparison defect

Combining (1) and (2) gives

$$
\begin{aligned}
h_\alpha
&=\frac1\lambda
\sum_{j=0}^{\lambda-1}
\int_{[P_\nu^0]^{\mathrm{vir}}}
p^*c_{d+j}(\mathcal T_\alpha)\,
c_{\lambda-1-j}(\mathcal R_\nu)\\
&=\langle c_d(\mathcal T_\alpha),J_\alpha\rangle
+\sum_{j=1}^{\lambda-1}
\left\langle c_{d+j}(\mathcal T_\alpha),
J_{\alpha,\nu}^{(j)}\right\rangle,
\end{aligned}
\tag{4}
$$

where negative-index Chern classes are zero, and

$$
J_{\alpha,\nu}^{(j)}
=\frac1\lambda p_*
\left([P_\nu^0]^{\mathrm{vir}}\cap
c_{\lambda-1-j}(\mathcal R_\nu)\right)
\in H_{2(d+j)}(\mathfrak M_\alpha^{\mathrm{ss,pl}},\mathbb Q).
\tag{5}
$$

The $j=0$ term is exactly the known Joyce invariant. The higher terms are an explicit possible defect, rather than an unspecified mismatch of obstruction theories. Equivalently, the correct pair operation retains the total relative Chern class before pairing with the total virtual tangent Chern class; keeping only the top relative Chern class extracts only its homogeneous Joyce component.

If stable equals semistable, $p$ is a projective bundle with fiber $\mathbb P^{\lambda-1}$. The projective-bundle pushforward annihilates $c_{\lambda-1-j}(\mathcal R_\nu)$ for $j>0$, and (4) reduces to

$$
h_\alpha=e^{\mathrm{vir}}(M_\alpha)
=\langle c_d(\mathcal T_\alpha),J_\alpha\rangle.
$$

For strictly semistable sheaves, that projective-bundle argument is unavailable. On a polystable object, stable framings constitute a proper open subset of the projective space of all sections before accounting for its larger automorphism group. Neither the equality of K-theory classes in (2), the shifted-cotangent description, nor Joyce's equation (3) alone kills the terms $j>0$ in (4).

In particular, virtual rank $d$ is not a reason for $c_{d+j}(\mathcal T_\alpha)$ to vanish: virtual bundles can have Chern classes above their rank, and an Artin stack can have cohomology in arbitrarily high degrees. Framing independence of the total numerical invariant also does not, by itself, imply termwise vanishing of these correction pairings.

## Negative virtual dimension

If $d<0$, the ordinary Betti homology group in (3) is zero, so $J_\alpha=0$. This proves vanishing of the proposed single-class Euler pairing. It does not yet prove vanishing of the horizontal VW coefficient. Formula (4) leaves the possible terms with

$$
j\ge -d,\qquad j\le\lambda-1.
$$

Thus the rank-two $E(3)$ charge $(c,n)=(0,2)$, with $d=-1$, is a particularly useful test: all of its horizontal contribution would come from the higher-relative-Chern part if it were nonzero. A direct geometric vanishing calculation for that charge would be new evidence, but it would not alone prove the vanishing of the correction for every charge.

That direct calculation has now been completed in [the charge-two collision note](horizontal-collision.md), proving the horizontal coefficient is zero. It uses the full Fulton class of the point-Quot scheme and does not assume the higher terms in (4) vanish individually. The general comparison problem above therefore remains.

No counterexample to the single-class comparison has been produced here. The conclusion is the precise gap in the proposed proof, not a claim that the comparison is false.

## Divisible K3 test

There is an independent normalization test that any proposed operation must pass. On K3, take rank two, $c=0$, $n=2$, so the Mukai vector is twice a primitive isotropic vector and $d=2$. The known total flux coefficient is $30$, while its vertical coefficient is $6$. Consequently its horizontal coefficient is

$$
h_{(2,0,2)}=24.
$$

Indeed, with the present normalization,

$$
2U_0=\frac14\Delta(2\tau)^{-1}
+\frac12\left[\Delta(\tau/2)^{-1}
+\Delta((\tau+1)/2)^{-1}\right].
$$

The $q^0$ coefficient of the first term is $6$ and of the second is $24$. The first term is the known vertical contribution. This calculation uses the Jiang–Kool K3 formula and the independently established vertical formula, not a conjectural surface-class identification.

In particular, substituting the total motivic/multiple-cover value $30$ for a generalized horizontal Euler number gives the wrong quantity. The candidate surface comparison must yield $24$. This test distinguishes the horizontal operation from total local-K3 sheaf counting; it does not settle the higher-term issue in (4) on general surfaces.

## Other available comparison theorem

Karpov–Moreira's [*Non-abelian virtual localization*](https://arxiv.org/abs/2512.22360v2), Theorem 8.8, compares their K-theoretic epsilon class to Joyce's homogeneous homology class via Riemann–Roch. Its relevant relative identity is

$$
\operatorname{ch}\Lambda_{-1}(\mathcal R^\vee)\,
\operatorname{td}(\mathcal R)
=c_{\mathrm{top}}(\mathcal R).
$$

This supplies the same top-relative-Chern operation as (3). Their §1.3 excludes the reduced obstruction theories required here and uses the non-equivariant framework. It therefore supplies neither the missing reduced comparison nor a theorem annihilating the $j>0$ terms of (4). The older author-hosted PDF and the April 2026 version should not be conflated.

There is also a concrete reason that formal K-theoretic factorization does not close the gap. Although

$$
\Lambda_{-y}\left((T_{P_\nu^0}^{\mathrm{vir}})^\vee\right)
=p^*\Lambda_{-y}(\mathcal T_\alpha^\vee)\,
\Lambda_{-y}(\mathcal R_\nu^\vee)
$$

is a valid rational identity in the genus parameter, $\Lambda_{-1}(\mathcal T_\alpha^\vee)$ need not exist before integration when $\mathcal T_\alpha$ is virtual. Factors vanishing as $y\to1$ from the relative term can multiply poles from the base term. Specializing the relative factor first retains only its top-Chern operation and can lose those terms. A regularity theorem is needed before interchanging that specialization with the full pair operation; formula (4) displays its cohomological content.

## Next exact target

To use the announced determinant-dependence statement for the actual horizontal VW invariant, one needs one of the following additional results:

* Prove that the sum of correction pairings in (4) vanishes for every relevant charge.
* Prove an equality of the correction sums for determinants $0$ and $F$ on $E(3)$; individual vanishing is stronger than needed.
* Extend determinant dependence to the full pair operation (1), or to the family of higher classes (5), with the appropriate framing normalization.

The shifted-cotangent geometry has reduced the issue to these concrete surface-pair operations. It has not supplied a valid shortcut from the homogeneous Joyce class to the full horizontal coefficient, and the underlying announced structure theorem still requires a proof independently of this bridge.
