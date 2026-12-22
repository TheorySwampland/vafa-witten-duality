# 23. Vafa–Witten S-duality on specified surfaces at all prime ranks

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/hep-th-open-problems-significance-2026-09-28.md#problem-23) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/evaluation-criteria-v2-2026-09-28.md) · [A-grade review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/records/a-grade-review-2026-09-29.md) · [Revision and review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/records/23-vafa-witten-s-duality-review-2026-11-15.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/records/full-current-significance-review-2026-10-08.md#problem-23).

Stable problem ID: 23. Reviewed 2026-09-29; revised 2026-11-15. **Well-posedness: Pass for the specified revised version. Precision: A. Open status: Supported open.**

The question is whether the Vafa–Witten partition functions for the gauge groups SU(r) and PSU(r) on a complex projective surface are exchanged by \(\tau\mapsto-1/\tau\). Both are generating series of virtual counts. The SU(r) series counts Higgs pairs. The PSU(r) series is a finite Fourier transform, over the 't Hooft fluxes, of counts of Higgs pairs and of twisted sheaves. The series must converge, continue meromorphically to the upper half-plane and satisfy an exact transformation law with a fixed weight factor.

## Specified proposition

The proposition is the prime-rank S-duality conjecture of [Jiang–Kool, 2006.10368v2, Conjecture 1.2](https://arxiv.org/abs/2006.10368v2). It is recalled as [van Bree–Gholampour–Jiang–Kool, 2308.02288v2, Conjecture 5.7](https://arxiv.org/html/2308.02288v2#S5.SS2), where the display of the non-algebraic sectors omits the factor \(q^{a}\) defined below. Every series and its normalization are defined below. The existence of the moduli spaces and of their obstruction theories is quoted from the sources named at each definition.

### Setting

Let \(X\) be a smooth complex projective surface with \(H_1(X,\mathbb Z)=0\) and \(p_g(X)=h^0(K_X)>0\), let \(H\) be an ample line bundle on \(X\), and let \(r\) be a prime number. The group \(H^2(X,\mathbb Z)\) is torsion-free. Its intersection pairing is written \(a\cdot b\), with \(a^2=a\cdot a\), and \(H^4(X,\mathbb Z)\) is identified with \(\mathbb Z\). A class in \(H^2(X,\mathbb Z)\) is **algebraic** if it is the first Chern class of a line bundle; the line bundle is then unique up to isomorphism. Write \(\chi(\mathcal O_X)\) for the holomorphic Euler characteristic, \(K_X^2\) for the self-intersection of the canonical class and \(e(X)\) for the topological Euler characteristic.

For \(c\in H^2(X,\mathbb Z)\) and \(n\in\mathbb Z\) set

\[
\operatorname{vd}(c,n)=2rn-(r-1)c^2-(r^2-1)\chi(\mathcal O_X),
\qquad
a=-\frac{\chi(\mathcal O_X)}{2r}+\frac{rK_X^2}{24}.
\]

By Noether's formula \(12\chi(\mathcal O_X)=K_X^2+e(X)\),

\[
a+\frac{\operatorname{vd}(c,n)}{2r}=n-\frac{(r-1)c^2}{2r}-\frac{r\,e(X)}{24}.
\]

A **series** is a formal sum \(\sum_\lambda b_\lambda q^\lambda\) with complex coefficients, where \(\lambda\) runs over \(-\tfrac{r\,e(X)}{24}+\tfrac1{2r}\mathbb Z\). Every generating function below is a series. For \(\tau\) in the upper half-plane \(\mathbb H=\{\operatorname{Im}\tau>0\}\), the symbol \(q^\lambda\) denotes \(e^{2\pi i\lambda\tau}\).

### SU(r) partition function

A **Higgs pair** \((E,\phi)\) consists of a torsion-free coherent sheaf \(E\) on \(X\) and a homomorphism \(\phi\colon E\to E\otimes K_X\). For a nonzero torsion-free sheaf \(F\), the reduced Hilbert polynomial is \(p_F(m)=\chi(F\otimes H^m)/\operatorname{rk}F\); polynomials are compared by their values at large \(m\). A subsheaf \(F\subset E\) is \(\phi\)-invariant if \(\phi(F)\subset F\otimes K_X\). The pair is **semistable** if \(p_F\leq p_E\) for every \(\phi\)-invariant subsheaf \(0\neq F\subsetneq E\), and **stable** if the inequality is always strict.

Fix an algebraic class \(c\) and \(n\in\mathbb Z\). For an integer \(\nu\), let \(P_\nu(c,n)\) be the moduli space of triples \((E,\phi,s)\) such that

- \((E,\phi)\) is a semistable Higgs pair with \(\operatorname{rk}E=r\), \(c_1(E)=c\), \(c_2(E)=n\) and \(\operatorname{tr}\phi=0\);
- \(s\) is a nonzero section of \(E\otimes H^\nu\), and \(p_F<p_E\) for every \(\phi\)-invariant subsheaf \(0\neq F\subsetneq E\) with \(s\in H^0(F\otimes H^\nu)\).

For \(\nu\) large enough, depending on \((c,n)\), this is a quasi-projective scheme. It carries the symmetric perfect obstruction theory of [Tanaka–Thomas, 1702.08488](https://arxiv.org/abs/1702.08488), in which the determinant of \(E\) and the trace of \(\phi\) are fixed. The group \(\mathbb C^*\) acts by scaling \(\phi\), and its fixed locus is projective. Let \(\chi_\nu=\int_X(r,\,c,\,\tfrac12c^2-n)\,e^{\nu H}\operatorname{td}_X\) be the Euler characteristic of \(E\otimes H^\nu\). The **Vafa–Witten invariant** is

\[
\operatorname{VW}(c,n)=\frac{(-1)^{\chi_\nu-1}}{\chi_\nu}\int_{[P_\nu(c,n)^{\mathbb C^*}]^{\rm vir}}\frac1{e(N^{\rm vir})}\in\mathbb Q,
\]

where \(N^{\rm vir}\) is the virtual normal bundle of the fixed locus and \(e\) is the equivariant Euler class. Since \(p_g(X)>0\), the right-hand side is the same for all large \(\nu\), for every polarization ([Liu, 2309.03673v3, Section 1.4](https://arxiv.org/html/2309.03673v3); the remark in its Section 4.6 gives the cohomological form used here). If every semistable Higgs pair with invariants \((r,c,n)\) and \(\operatorname{tr}\phi=0\) is stable, then \(\operatorname{VW}(c,n)\) equals the localized integral \(\int1/e(N^{\rm vir})\) over the fixed locus of the moduli space of these pairs, with its Tanaka–Thomas obstruction theory ([Jiang–Kool, Section 3.2](https://arxiv.org/abs/2006.10368v2)).

The **SU(r) partition function** is

\[
\mathsf{VW}^{SU(r)}_{X,c}(q)
=\frac1r\,q^{a}\sum_{n\in\mathbb Z}(-1)^{\operatorname{vd}(c,n)}\,\operatorname{VW}(c,n)\,q^{\operatorname{vd}(c,n)/2r}.
\]

It depends on \(H\), which the notation suppresses.

### Flux sector

Identify \(\mu_r\) with \(\mathbb Z/r\mathbb Z\) by \(e^{2\pi i/r}\mapsto1\). Reduction modulo \(r\) is then an isomorphism \(H^2(X,\mathbb Z)/rH^2(X,\mathbb Z)\cong H^2(X,\mu_r)\). An element \(w\) of this group is a **flux**, and a **representative** of \(w\) is a class \(\xi\in H^2(X,\mathbb Z)\) that reduces to \(w\). The flux is **algebraic** if it has an algebraic representative. Equivalently, its image \(o(w)\) in the Brauer group \(H^2(X,\mathbb G_m)\) is zero.

**Algebraic flux.** Choose an algebraic representative \(\xi_w\) of \(w\) and set

\[
\mathsf{VW}_{X,w}(q)=r\,\mathsf{VW}^{SU(r)}_{X,\xi_w}(q).
\]

**Non-algebraic flux.** A Brauer–Severi variety of degree \(r\) over \(X\) is a morphism \(\pi\colon Y\to X\) that becomes isomorphic to the projection \(\mathbb P^{r-1}\times U\to U\) over each member \(U\) of some étale cover of \(X\). The connecting map of \(1\to\mu_r\to\mathrm{SL}_r\to\mathrm{PGL}_r\to1\) sends its class in \(H^1(X,\mathrm{PGL}_r)\) to a flux \(w(Y)\), normalized so that \(w(\operatorname{Proj}\operatorname{Sym}E^\vee)=c_1(E)\bmod r\) for a locally free sheaf \(E\) of rank \(r\). Every flux is \(w(Y)\) for some \(Y\), by the period–index theorem of de Jong in the form given by Lieblich. Fix \(Y\) with \(w(Y)=w\) and a representative \(\xi\) of \(w\).

Up to a scalar there is a unique non-split extension \(0\to\mathcal O_Y\to G\to T_{Y/X}\to0\), and \(G\) is locally free of rank \(r\). A **\(Y\)-sheaf** is a coherent sheaf \(F\) on \(Y\) for which the natural map \(\pi^*\pi_*(F\otimes G^\vee)\to F\otimes G^\vee\) is an isomorphism. Its twisted Chern character is

\[
\operatorname{ch}^\xi_G(F)
=e^{\xi/r}\,\frac{\operatorname{ch}\bigl(R\pi_*(F\otimes G^\vee)\bigr)}{\sqrt{\operatorname{ch}\bigl(R\pi_*(G\otimes G^\vee)\bigr)}}
\in H^*(X,\mathbb Q),
\]

where the square root has degree-zero part \(r\). For \(n\in\mathbb Z\), let \(M_n\) be the moduli space of torsion-free \(Y\)-sheaves \(F\) of rank \(r\) with \(\operatorname{ch}^\xi_G(F)=(r,\,\xi,\,\tfrac12\xi^2-n)\). Because \(r\) is prime and \(w\) is not algebraic, the rank of every \(Y\)-sheaf is divisible by \(r\). Every torsion-free \(Y\)-sheaf of rank \(r\) is therefore stable for every polarization, and \(M_n\) is a projective scheme. It has a perfect obstruction theory with virtual tangent complex \(T^{\rm vir}_{M_n}=R\mathcal Hom_{\rho}(\mathcal F,\mathcal F)_0[1]\), where \(\rho\colon Y\times M_n\to M_n\) is the projection and the subscript denotes the trace-free part. A universal sheaf \(\mathcal F\) exists étale locally on \(M_n\), and the complex is defined globally. The virtual dimension is \(\operatorname{vd}(\xi,n)\). Set

\[
e^{\rm vir}(M_n)=\int_{[M_n]^{\rm vir}}c_{\operatorname{vd}(\xi,n)}\bigl(T^{\rm vir}_{M_n}\bigr),
\qquad
\mathsf{VW}_{X,w}(q)=q^{a}\sum_{n\in\mathbb Z}e^{\rm vir}(M_n)\,q^{\operatorname{vd}(\xi,n)/2r}.
\]

This series does not depend on \(Y\), on \(\xi\) or on \(H\) ([Jiang–Kool, Theorem 2.10 and Proposition 3.1](https://arxiv.org/abs/2006.10368v2)).

### PSU(r) partition function

For an algebraic class \(c\), the **PSU(r) partition function** is the finite sum

\[
\mathsf{VW}^{PSU(r)}_{X,c}(q)
=\sum_{w\in H^2(X,\mu_r)}e^{2\pi i\,(c\cdot w)/r}\,\mathsf{VW}_{X,w}(q),
\]

where \(c\cdot w\in\mathbb Z/r\mathbb Z\) is the reduction of \(c\cdot\xi\) for any representative \(\xi\) of \(w\). Through its algebraic fluxes it depends on \(H\) and on the chosen representatives \(\xi_w\).

### Conjecture

Let \((X,H)\) and \(r\) be as in the setting, let \(c_1\in H^2(X,\mathbb Z)\) be algebraic, and let \(\xi_w\) be any choice of algebraic representatives of the algebraic fluxes. Then the following hold.

**(1) Convergence.** There is \(T>0\) such that the series \(\mathsf{VW}^{SU(r)}_{X,c_1}(q)\) and \(\mathsf{VW}^{PSU(r)}_{X,c_1}(q)\) converge absolutely for \(\operatorname{Im}\tau>T\).

**(2) Continuation.** Their sums extend to meromorphic functions \(\mathsf{VW}^{SU(r)}_{X,c_1}(\tau)\) and \(\mathsf{VW}^{PSU(r)}_{X,c_1}(\tau)\) on \(\mathbb H\).

**(3) Transformation.** As meromorphic functions on \(\mathbb H\),

\[
\boxed{
\mathsf{VW}^{SU(r)}_{X,c_1}(-1/\tau)
=(-1)^{(r-1)\chi(\mathcal O_X)}
\left(\frac{r\tau}{i}\right)^{-e(X)/2}
\mathsf{VW}^{PSU(r)}_{X,c_1}(\tau).
}
\]

The power is \(\exp\bigl(-\tfrac12e(X)\operatorname{Log}(r\tau/i)\bigr)\), where \(\operatorname{Log}\) is the holomorphic logarithm on the right half-plane that is real on the positive real axis. The number \(r\tau/i\) lies in that half-plane for every \(\tau\in\mathbb H\).

The statement is made for every polarization, every prime, every algebraic \(c_1\) and every choice of the representatives \(\xi_w\). No coprimality between \(r\), \(c_1\) and \(H\) is assumed, and \(H\) need not be generic. All three clauses are conclusions. The transformation is an identity between the continued functions; a formal substitution of \(-1/\tau\) into a series does not define either side.

**Precision A.** The surface class, prime rank, polarization, invariants of semistable classes, normalization of every series, flux sum, analytic domain and branch of the weight factor are fixed. Convergence, meromorphic continuation and the transformation are conclusions to prove.

**Scope: original conjecture / subproblem.** The proposition is the mathematical form of Vafa–Witten strong–weak duality for the protected partition functions at prime rank, as formulated by Jiang–Kool. Non-prime ranks, surfaces with \(p_g=0\) or \(H_1\neq0\), and refined invariants are excluded.

## Existing baseline and remaining advance

Reviewed 2026-10-08. For K3 surfaces, prime rank and generic polarizations the proposition is a theorem: [Jiang–Kool, Theorems 1.4 and 1.5](https://arxiv.org/abs/2006.10368v2) evaluate every flux sector through the discriminant modular form and verify the transformation with the normalization above. Their polarization may be chosen generic for each second Chern class separately, and their equation (17) misprints the factor \(r^{-12}\) as \(r^{-11}\). [Jiang–Tseng](https://arxiv.org/abs/2003.09562) prove an all-rank K3 statement in a gerbe formulation. The February 2026 vertical formulas determine rank two and give higher-rank relations, but explicitly leave universal functions undetermined; they do not establish the full partition-function identity on every specified surface. The August 2026 refined modular-anomaly and wall-value results concern Hirzebruch surfaces, whose \(p_g=0\) lies outside this target. [Arbesfeld–Kool–Laarakker, Theorem 1.6, Corollary 1.7 and subsequent discussion](https://arxiv.org/html/2602.07898v1), [Alexandrov–Chattopadhyaya, §§2–5](https://arxiv.org/html/2608.25007v1)

For ranks 2, 3 and 5 the transformation has been checked on conjectural closed formulas for the universal functions. The 2025 source distinguishes these conditional checks from a proof of the general identity. Under a coprimality condition and a Noether–Lefschetz hypothesis, its main theorem identifies the twisted-sheaf count of a non-algebraic flux with an untwisted count on a nearby surface; it does not evaluate either. [van Bree–Gholampour–Jiang–Kool, Theorem 1.2 and Section 5.2](https://arxiv.org/html/2308.02288v2#S5.SS2)

The remaining assertion is the general one: all flux sectors, including the semistable ones, the analytic continuation and the exact strong–weak transformation on every specified surface.

## Current significance

**Pure theoretical physics: Tier 2, upper.** Establishes an exact strong–weak transformation of protected nonperturbative partition functions over the allowed backgrounds and prime ranks. K3 and vertical-sector results already provide significant tests; the remaining general background and flux-sector relation still supplies substantial controlled duality content. This assessment does not include full Montonen–Olive duality or a new mechanism for unprotected dynamics.

**Mathematics: Tier 2, upper.** Gives a general modular relation between independently defined untwisted Higgs and twisted-sheaf series, including semistable sectors and analytic content. The remaining correspondence covers surfaces beyond K3 and cannot be reduced to the established vertical formulas. Its importance is assessed within enumerative geometry, without importing the entire S-duality or geometric-Langlands programs.

**Cross-field contribution.** A rigorous modularity relation connecting protected field-theory duality with enumerative invariants in algebraic geometry.

**Limits.** Does not establish full Montonen–Olive duality. Theorems for rank-two vertical contributions or K3 do not cover this entire scope.

**Plausible range and confidence.** Physics: Tier 2 lower–Tier 2 upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium. These assess affirmative completion of the present proposition. The reviewed refutation of the earlier statement of this entry is not assigned these ratings.

## Well-posedness and open-status check

The invariants are defined for every class and every polarization. Jiang–Kool state the pair formula for polarizations that are generic in the sense of Tanaka–Thomas. Since \(p_g(X)>0\), Liu's theorem gives the same one-term formula for every polarization and makes \(\operatorname{VW}(c,n)\) independent of the auxiliary twist \(\nu\). The caveat in that theorem concerns surfaces with \(H^1(\mathcal O_X)\neq0\), which the hypothesis \(H_1(X,\mathbb Z)=0\) excludes. In a non-algebraic sector, prime rank excludes twisted subsheaves of lower rank, so no stability condition and no polarization enters. The zero flux always has strictly semistable pairs, for example \((\mathcal O_X^{\oplus r},0)\), so the generalized invariants cannot be avoided. The PSU(r) function is the finite Fourier sum above, not a gauge-theory path integral.

One choice enters the algebraic sectors, the representative \(\xi_w\). Independence of this choice is [Jiang–Kool, Conjecture 1.1](https://arxiv.org/abs/2006.10368v2). It follows from tensoring by a line bundle when \(\gcd(r,\xi_w\cdot H)=1\), and Jiang–Kool describe it as open in general. The conjecture is asserted for every choice, so no choice is left to the solver. A disproof needs one surface, polarization, prime, class \(c_1\) and choice of representatives for which a clause fails.

The normalization is part of the statement. It consists of four factors: \(1/r\) in the SU(r) series, and \(q^{a}\) in the SU(r) series, in the algebraic sectors and in the non-algebraic sectors. On a quartic K3 surface at rank two, each of the fifteen ways of omitting some of them contradicts the K3 theorem. The earlier statement of this entry took its normalization from the display in Section 5.2 of the 2025 source, which omits \(q^{a}\) in the non-algebraic sectors. That statement and its reviewed refutation are retained in the [dated record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/records/23-vafa-witten-s-duality-review-2026-11-15.md).

Neither coprimality nor a generic polarization is imported from neighboring theorems. The deformation-comparison theorem of the 2025 source assumes coprimality; its Conjecture 5.7 does not. Adding the condition would change the problem, and it would not remove the semistable zero flux from the PSU(r) sum.

The analytic clauses have substantive content. Convergence near the cusp, continuation to \(\mathbb H\), the fractional powers of \(q\) and the branch of the half-integral weight factor are stated explicitly, so the proposition is not formal modular symbolism.

**Supported open.** The sources state the proposition as a conjecture and prove it only for K3 surfaces. The check of 2026-09-29 used the searches “Vafa-Witten S-duality 2026 proof prime” and “Vafa-Witten S-duality 2025 general surfaces,” followed by inspection of the original conjecture, the semistable-definition revision and [2602.07898v1, §1.4](https://arxiv.org/html/2602.07898v1). The latter proves the rank-two vertical contribution and says its higher-rank relations do not determine all universal functions. K3 theorems, blowup formulas and an affine-vertex-algebra result concern narrower targets. No general proof, claimed general resolution or counterexample to the proposition with the normalization above was located. On 2026-11-15 arXiv listed 2308.02288v2 and 2006.10368v2 as the latest versions, both marked as published versions. The November 15 review was not a new literature search, and search coverage cannot certify the absence of an unindexed development.

The definitions follow Jiang–Kool: the SU(r) series and the algebraic sectors are the displays of their introduction, the pair invariants are Section 3.2, the twisted Chern character is Definition 2.3 with Proposition 2.4, the moduli space and its obstruction theory are Proposition 2.7 and Theorem 2.10, the non-algebraic series is equation (14), and the conjecture is Conjecture 1.2. The Brauer–Severi variety, the \(Y\)-sheaf condition and the normalization of \(w(Y)\) are worded as in Sections 2.1 and 2.2 of the 2025 source. The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f/research/records/full-current-significance-review-2026-10-08.md#problem-23). This entry supplies no basis for promoting the conclusion to full Montonen–Olive duality.
