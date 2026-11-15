# Stability and algebraic representative

Research date: 2026-11-15. Status: deductions from the cited wall-crossing theorem; awaiting independent review. The general S-duality proposition remains unresolved.

## Source

Kuhn–Liu–Thimm, *Wall-crossing for invariants of equivariant 3CY categories*, [arXiv:2512.23012v1](https://arxiv.org/abs/2512.23012v1), supplies an additional theorem beyond the authoritative input bibliography. Sections 1.4.12–15 construct the fixed-determinant, trace-free semistable VW invariants and assert polarization independence when $p_g>0$. The statements include slope stability. Section 7.2.3 passes between slope and Gieseker stability, and §§7.2.9–10 remove the nontrivial wall terms using the remaining genuine cosection. These statements also apply in cohomology by §5.1; their pairs prescription is the one used in the target. Since $H_1(X,\mathbb Z)=0$ implies $h^1(\mathcal O_X)=0$, the refinement caveat involving $h^1$ is absent here.

The relevant author source is retained under [source/klt-2512.23012v1](source/klt-2512.23012v1/). This is a source pin, not an independent verification of that paper. A specific issue with its nonnegative-discriminant argument is recorded below.

The source was downloaded from `https://arxiv.org/src/2512.23012v1` on 2026-11-15. The archive SHA-256 is `a04505273acf3d235393b90acdace0d41b3362b6179dc0f2fc7c7b6c897b60e3`. Only three relevant `.tex` files were retained:

| File | SHA-256 |
| --- | --- |
| [introduction.tex](source/klt-2512.23012v1/introduction.tex) | `51afc60b2cac5c6a9854b8fb8982e238a05a2cea322e0a47f17a2508fc5bd23a` |
| [VW.tex](source/klt-2512.23012v1/VW.tex) | `05852ad27d59cd66feb670c2c3c7f9f2540444c2594e10bf7d3ef62973164d6e` |
| [paper.tex](source/klt-2512.23012v1/paper.tex) | `7348188b7fe8419df82fa92af61a76ece5d396c9e73b37e02369ddc4bd72c809` |

The abstract page records a single submission on 2025-12-28. The HTML shows an author date of 2026-08-24, but `paper.tex` uses `\date{\today}` at line 212. This explains the differing displayed dates as a rendering artifact; it does not establish an additional source revision.

## Tensor argument

Write $\operatorname{VW}^{\mathrm{G},H}(r,c,n)$ and $\operatorname{VW}^{\mu,H}(r,c,n)$ for the cohomological Gieseker and slope versions. The fixed-$H$ slope/Gieseker comparison in the cited theorem gives

$$
\operatorname{VW}^{\mathrm{G},H}(r,c,n)
=\operatorname{VW}^{\mu,H}(r,c,n).
$$

Let $L$ be a line bundle with $c_1(L)=\gamma$. Tensoring the Higgs pair by $L$ maps the charge to

$$
c'=c+r\gamma,
\qquad
n'=n+(r-1)c\gamma+\frac{r(r-1)}2\gamma^2.
$$

The map is an equivalence of the slope-semistable stacks: every invariant subsheaf is carried to an invariant subsheaf, and every slope increases by the same $\gamma\cdot H$. Tensoring preserves the trace of the Higgs field and transforms the determinant by $L^r$. The deformation complexes agree because

$$
R\mathcal Hom(E\otimes L,E\otimes L)_0
\cong R\mathcal Hom(E,E)_0,
$$

compatibly with the Higgs differential, equivariant action and trace reduction. In the cohomological theory there is no extra square-root orientation choice. The canonical operational construction, or equivalently its framing-independent pair construction, therefore gives

$$
\operatorname{VW}^{\mu,H}(r,c',n')
=\operatorname{VW}^{\mu,H}(r,c,n).
$$

This argument uses intrinsic semistable invariants; it does not claim that tensoring preserves the original Gieseker moduli spaces or their chosen section framings. Applying the slope/Gieseker equality on both sides yields the equality for the invariants in the target.

The normalization is exactly preserved:

$$
\begin{aligned}
2rn'-(r-1)(c+r\gamma)^2
&=2rn+2r(r-1)c\gamma+r^2(r-1)\gamma^2\\
&\quad -(r-1)c^2-2r(r-1)c\gamma-r^2(r-1)\gamma^2\\
&=2rn-(r-1)c^2.
\end{aligned}
$$

Consequently $\operatorname{vd}(c',n')=\operatorname{vd}(c,n)$, including parity. The integer shift $n\mapsto n'$ is a bijection of $\mathbb Z$, so the $1/r$, $q^a$, sign and exponent in the SU series all agree. Thus the cited comparison implies

$$
\mathsf{VW}^{SU(r)}_{X,c+r\gamma}(q)
=\mathsf{VW}^{SU(r)}_{X,c}(q).
$$

The tensor argument does not require $r$ prime or any coprimality with $H$. Its needed geometric input is the slope/Gieseker comparison for the semistable virtual invariant.

If two algebraic representatives $\xi,\xi'$ have the same reduction modulo $r$, then $\xi'-\xi=r\gamma$ for an integral $\gamma$. Because the left side has type $(1,1)$, so does $\gamma$. The integral Lefschetz $(1,1)$ theorem supplies the line bundle $L$. Therefore the algebraic sector and PSU sum are independent of all representative choices, as a consequence of this comparison. This removes the representative quantifier from the remaining modularity problem; it supplies no relation between the untwisted and non-algebraic enumerative values.

## K3 consequence

For a projective K3 surface, the revised proposition holds for every polarization, every algebraic representative and every prime rank, as a consequence of the quoted wall-crossing and Jiang–Kool theorems.

Fix an arbitrary polarization $H$, charge $(r,c,n)$ and a polarization $H_n$ generic for that charge. Polarization independence gives equality of the corresponding generalized invariants, including strictly semistable charges. One may choose $H_n$ separately for each coefficient. This suffices to identify the entire formal series with Jiang–Kool's closed formula, because equality of formal series is coefficientwise; no common generic polarization for infinitely many charges is required.

Using $\Delta(\tau)=\eta(\tau)^{24}$ and $\delta_{c,0}=1$ precisely when $c\in rH^2(X,\mathbb Z)$, their formula is

$$
\mathsf{VW}^{SU(r)}_{X,c}(\tau)
=\frac{\delta_{c,0}}{r^3}\Delta(r\tau)^{-1}
+\frac1{r^2}\sum_{j=0}^{r-1}
e^{-\pi i j c^2/r}\Delta\!\left(\frac{\tau+j}{r}\right)^{-1}.
$$

The algebraic sectors are $r$ times this expression. For non-algebraic $w$, Jiang–Kool already prove, for every polarization,

$$
\mathsf{VW}_{X,w}(\tau)
=\frac1r\sum_{j=0}^{r-1}
e^{-\pi i j\xi^2/r}\Delta\!\left(\frac{\tau+j}{r}\right)^{-1},
$$

where $\xi$ is any integral lift. The even K3 lattice makes the phase lift-independent. See the [local Jiang–Kool source](../input/arxiv-2006.10368v2/source/main.tex), equation `SUK3` and the following proposition, lines 850–880.

The Euler product for $\Delta^{-1}$ converges absolutely for $\operatorname{Im}\tau>0$, and $\Delta$ has no zeros there. The finite formulas therefore prove both analytic clauses for arbitrary $H$. The PSU function is a finite sum of these holomorphic functions. Their transformation is the one proved in Jiang–Kool, Theorem 1.5, with $e(X)=24$ and sign $(-1)^{(r-1)\chi(\mathcal O_X)}=1$. Hence every clause extends from the generic-polarization result, without a new analytic interchange of limits.

## Specific proof issue outside K3

The [retained KLT source](source/klt-2512.23012v1/VW.tex), lines 484–488, invokes nonnegative discriminant for slope-semistable $K_X$-valued Higgs pairs in proving its finite-wall lemma. That auxiliary assertion fails in the general-type case. This observation concerns a step in the proof, not the statement of polarization independence itself.

For example, take a smooth quintic $X\subset\mathbb P^3$, with $K_X=H$ and $K_X^2=5$. Put

$$
E=\mathcal O_X\oplus K_X,
\qquad
\phi|_{\mathcal O_X}=0,
\qquad
\phi|_{K_X}:K_X\xrightarrow{\mathrm{id}}\mathcal O_X\otimes K_X.
$$

At the generic point the nilpotent Jordan block has a unique invariant line, its kernel. Any invariant rank-one subsheaf of $E$ thus lies in $\mathcal O_X$: its projection to $K_X$ is generically zero and hence zero. Its slope is at most $0$, strictly below $\mu_H(E)=K_XH/2$. The pair is slope-stable and trace-free. However $c_1(E)=K_X$, $c_2(E)=0$, so in the normalization used by KLT,

$$
\Delta(E)=\frac1{2}\left(c_2(E)-\frac{c_1(E)^2}{4}\right)
=-\frac{K_X^2}{8}=-\frac58<0.
$$

Ordinary $\Omega_X^1$-valued Higgs Bogomolov inequalities cannot be applied unchanged to $K_X$-valued pairs. The [corrected discriminant derivation](higgs-bound.md) proves the sharp lower bound $\Delta\geq-(r^2-1)(K_X\cdot H)^2/(24H^2)$ and finiteness of an enlarged numerical wall set. It also bounds the underlying sheaf's maximum slope, supplying the appropriate fixed-polarization boundedness input. The fixed-$H$ slope/Gieseker comparison needed for tensoring does not require a path between different polarizations. These replacements address the identified issue locally; they are not an independent review of the rest of the wall-crossing theorem.

For K3, $K_X\cong\mathcal O_X$. Every endomorphism preserves the underlying sheaf's Harder–Narasimhan filtration, so Higgs slope semistability forces ordinary slope semistability of the underlying sheaf. The ordinary Bogomolov inequality is then valid. The explicit issue above therefore does not undermine the K3 corollary.

## Remaining scope

The strongest new concrete specialization is all-polarization K3 S-duality. General representative invariance follows from the fixed-$H$ slope/Gieseker comparison, with its source dependence recorded explicitly. The general theorem is still missing enumerative and analytic control of the full untwisted and twisted partition functions on other surfaces. Neither changing a wall polarization nor changing an algebraic lift supplies a demonstrated counterexample.
