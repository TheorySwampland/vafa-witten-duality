# Twisted aggregate route

Research date: 2026-11-15. Status: archived exploratory byproduct. Owner has selected the literal statement, disproved by the [K3 counterexample](k3-flux.md), as this unit's scope; that result awaits independent review. This note develops the Fourier projection in [obstruction.md](obstruction.md) and is retained for a possible future unit on the corrected theory, with no active continuation here. Its main new deduction is a finite-coefficient PGL–SL comparison without the coprimality hypothesis, under the same local Noether–Lefschetz hypothesis as the source. A full argument is given below; the deduction remains subject to specialist review. It is not a proof of S-duality or of convergence.

## Polarization criterion

Put $L=H^2(X,\mathbb Z)$, $V=L/rL$, $A=\operatorname{NS}(X)/r\operatorname{NS}(X)\subset V$, $b=b_2(X)$, and $\rho=\operatorname{rk}\operatorname{NS}(X)$. Let $R=A\cap A^\perp$ and $\delta=\dim_{\mathbb F_r}R$.

For a flux $w\in V$, an ample integral divisor $H'$ with $wH'\neq0\pmod r$ exists if and only if $w\notin A^\perp$.

Indeed, necessity is immediate. Conversely, choose $D\in\operatorname{NS}(X)$ with $wD\neq0$, and fix an ample integral $H_0$. Then $H'=D+rnH_0$ is ample for $n\gg0$ and $wH'=wD$. If a very ample divisor is required, take a sufficiently large multiple prime to $r$.

The exact counts are:

| Flux class | Count |
| --- | --- |
| All nontrivial-Brauer fluxes $V\setminus A$ | $r^b-r^\rho$ |
| Nontrivial-Brauer fluxes admitting a coprime polarization | $r^b-r^{b-\rho}-r^\rho+r^\delta$ |
| Nontrivial-Brauer fluxes admitting no coprime polarization | $r^{b-\rho}-r^\delta$ |

The last set is exactly $A^\perp\setminus A$. It can be empty if $A^\perp\subset A$; it is usually large. Nondegeneracy of $V$ does not imply nondegeneracy of $A$.

This criterion is purely numerical. Changing $H$ on a fixed surface does not automatically give an applicable deformation family: a new divisor $D$ need not remain algebraic in the original family. Restricting to its Hodge locus can remove the variation needed for the Noether–Lefschetz hypothesis. Polarization independence does not repair that geometric issue by itself.

## Aggregate count

The target Fourier transform sees the cosets in $W=V/A^\perp$. Each has $r^{b-\rho}$ elements. A coset contains algebraic fluxes if and only if it lies in the image of $A\to W$, and then it contains exactly $r^\delta$ such fluxes. There are $r^{\rho-\delta}$ cosets of this kind.

Every nonzero coset consists entirely of fluxes admitting some coprime polarization. All fluxes that fail every coprimality test belong to the single zero coset $A^\perp$. Thus the numerical coprimality hole in the target's aggregates is a single common function

$$
U(\tau)=\sum_{w\in A^\perp\setminus A}z_w(\tau).
$$

Its contribution to $F_c(\tau)=\sum_w\zeta_r^{c\cdot w}z_w(\tau)$ is the same for every $c\in A$. Differences $F_c-F_{c'}$ cancel $U$. This does not evaluate the remaining terms or prove their transformation law, but isolates precisely the part inaccessible to polarization changes.

For $\operatorname{NS}(X)=\mathbb Z h$ with $h^2=d>0$, one has $\rho=1$ and

$$
\delta=\begin{cases}0,&r\nmid d,\\1,&r\mid d.\end{cases}
$$

If $r\nmid d$, every one of the $r$ Fourier cosets contains one algebraic flux, and the zero coset contains $r^{b-1}-1$ nontrivial-Brauer fluxes. If $r\mid d$, all $r$ algebraic fluxes lie in the zero coset; every nonzero coset is entirely twisted, and the zero coset contains $r^{b-1}-r$ twisted fluxes. In rank-one Néron–Severi, changing polarization cannot enlarge the accessible set beyond the original primitive ample generator's test.

## Source boundary

The supplied [van Bree–Gholampour–Jiang–Kool source](../input/arxiv-2308.02288v2/source/main.tex) contains three different ingredients:

* §4.1 constructs relative perfect obstruction theories and compatible virtual cycles; the refined Gysin identity is labeled `eqn:Gysinpull`.
* §4.3 uses $\gcd(r,wH)=1$ to make every fiber's stable moduli proper, and then proves deformation invariance.
* §5.1's proposition labeled `thm:deform-w-trivial-new` makes the Brauer class trivial nearby under a Noether–Lefschetz submersion condition. This Hodge-theoretic proposition has no coprimality hypothesis.

There is a second use of coprimality in Proposition `prop:untwist`: an equivalence of sheaf categories at a trivial-Brauer fiber produces $E$-twisted Gieseker stability, which need not be ordinary Gieseker stability. Merely proving “stable equals semistable” for the twisted Gieseker moduli does not remove this second use. The slope lemma below addresses it.

Relative moduli foundations can also be found in Dirk van Bree, *Virasoro constraints and moduli of twisted sheaves* (2024), [repository record](https://dspace.library.uu.nl/handle/1874/462613), [DOI](https://doi.org/10.33540/2399), [PDF](https://research-portal.uu.nl/ws/files/248498196/proefschrift%20dirk%20van%20bree%20-%20675ffa6f798e3.pdf): Theorem 3.2.11, printed p.106, provides relative projective semistable moduli and the open stable locus; Theorem 3.2.52, p.116, provides the fixed-determinant version; Theorem 3.2.83 and Proposition 3.2.85, pp.124–125, provide the relative obstruction theory and virtual class on surfaces.

## Local slope lemma

Consider a smooth polarized family $f:\mathcal X\to B$ near $0$, with $H_1(\mathcal X_b,\mathbb Z)=0$, a flat flux $\widetilde w\in H^0(B,R^2f_*\mu_r)$, and a family of degree-$r$ Brauer–Severi varieties representing it. Suppose $r$ is prime and $o(w_0)\neq0$. Work in a small simply connected analytic neighborhood, so $L$ and the polarization class $H$ are identified across fibers. Fix a finite set of normalized Chern characters

$$
v_j=(r,0,-d_j),\qquad d_j\in\mathbb Q.
$$

**Claim.** After shrinking the analytic neighborhood, every slope-semistable twisted sheaf with any one of these characters is slope-stable on every fiber.

For the proof it suffices to fix $d_0$ and write $\Delta=2rd_0$ for the discriminant. Choose an integral lift $\xi\in L$ of $w_0$, transported topologically. A hypothetical strictly slope-semistable rank-$r$ object has a saturated slope-semistable subobject of rank $k$, $1\leq k\leq r-1$, with slope-semistable quotient of rank $l=r-k$. Let their normalized first Chern classes be $a$ and $-a$.

Proposition `prop:integrality` in the supplied source applies to every rank, and gives

$$
a=\ell-\frac{k}{r}\xi,\qquad \ell\in L.
$$

The class $a$ is real of type $(1,1)$ on the fiber because the untwisted normalized Chern character is constructed from algebraic bundles. Equal slope gives $aH=0$. A direct expansion of discriminants gives

$$
\Delta(E)=\frac r k\Delta(F)+\frac r l\Delta(Q)-\frac{r^2}{kl}a^2.
$$

Bogomolov's inequality for $F$ and $Q$ therefore implies

$$
0\leq-a^2\leq\frac{kl}{r^2}\Delta(E).
$$

One need not assume a new twisted Bogomolov theorem here: existence of a lower-rank twisted sheaf forces the fiber's Brauer class to be trivial, since its order divides both $r$ and $k$. At such a fiber Morita equivalence preserves slopes up to a common shift and preserves discriminants, so the ordinary Bogomolov inequality applies. Equivalently, the twisted inequality is available in Lieblich, *Moduli of twisted sheaves*, Proposition 3.2.3.13, with its characteristic-zero correction equal to zero.

Let

$$
N_b=H^{1,1}(\mathcal X_b,\mathbb R)\cap H^\perp\subset L_\mathbb R.
$$

The Hodge index theorem makes $N_b$ negative definite. These real subspaces vary continuously. On a sufficiently small neighborhood with compact closure, there is a uniform constant $\varepsilon>0$ such that

$$
-a^2\geq\varepsilon\lVert a\rVert^2\qquad(a\in N_b),
$$

for any fixed Euclidean norm on $L_\mathbb R$. Thus the discriminant bound permits only finitely many vectors in each affine lattice $L-k\xi/r$, uniformly over the neighborhood.

None of these vectors is of type $(1,1)$ at $0$. If one were, then the integral class $ra$ would be algebraic, while

$$
ra\equiv-k w_0\pmod{rL}.
$$

Kummer theory would imply $k\,o(w_0)=0$, contradicting $\operatorname{ord}(o(w_0))=r$ and $1\leq k<r$. Each possible vector's Hodge locus is closed and misses $0$. Shrinking once more avoids all the finitely many loci. This excludes the hypothetical equal-slope subobject. Intersect the neighborhoods for the finitely many $v_j$ to prove the claim. If a discriminant is negative, the displayed inequality already excludes any hypothetical strictly semistable split.

## Finite-coefficient comparison

Assume in addition that Brauer-trivial fibers for $\widetilde w$ occur arbitrarily close to $0$. The Noether–Lefschetz proposition of §5.1 supplies this if its cup-product/Kodaira–Spencer map is surjective at $0$. It also supplies it when points satisfying that condition are analytically dense nearby, by first moving to such a point within any prescribed neighborhood.

For any finite set of normalized characters $v_j=(r,0,-d_j)$, there is a single nearby fiber $X_b$ and an algebraic lift $c\in H^2(X_b,\mathbb Z)$ of $w_b$ for which the corresponding twisted virtual Euler numbers on $X_0$ equal ordinary stable-sheaf virtual Euler numbers on $X_b$:

$$
e^{\mathrm{vir}}\!\left(M_{Y_0}^{H_0}(r,0,d_j)\right)
=e^{\mathrm{vir}}\!\left(M_{X_b}^{H_b}(r,c,n_j)\right),
\qquad
n_j=d_j+\frac{r-1}{2r}c^2.
$$

The right-hand moduli have slope-semistability equal to slope-stability, and $n_j$ is integral for admissible twisted characters. The virtual dimensions agree:

$$
2rn_j-(r-1)c^2-(r^2-1)\chi(\mathcal O_{X_b})
=2rd_j-(r^2-1)\chi(\mathcal O_{X_0}).
$$

Here and throughout, inadmissible Chern characters contribute zero and can be omitted from the finite list.

The argument is as follows.

1. Use de Jong's extension result from the source to obtain a relative Brauer–Severi variety after an étale base change. The normalized characters $(r,0,-d_j)$ extend without choosing an algebraic family of $B$-fields.
2. For each character, relative semistable moduli are projective. The complement of the stable locus has closed image in the base. That image misses $0$, where prime-rank nontrivial-Brauer stability is automatic. Remove these images for the finite list to obtain an algebraic open neighborhood where all the chosen stable moduli are proper.
3. Intersect with the analytic neighborhood from the local slope lemma. Choose a Brauer-trivial fiber $b$ inside this intersection by the Noether–Lefschetz hypothesis.
4. Relative virtual-cycle compatibility makes the chosen virtual Euler numbers constant between $0$ and $b$. At $b$, category equivalence gives $E$-twisted ordinary sheaves. Both twisted and ordinary Gieseker semistability now coincide with slope-stability for the chosen characters, so the extra twisted constant term in the reduced Hilbert polynomial has no effect. This is the missing justification for removing coprimality from the untwisting step.
5. Morita equivalence identifies the trace-free deformation complexes, hence the virtual tangent classes and virtual cycles, exactly as in the source's proof of Proposition `prop:untwist`. Applying the algebraic $B$-field $c/r$ gives the displayed Chern-class conversion.

For determinant bookkeeping in step 2, the Azumaya-module model has $\operatorname{ch}_{\mathcal A}(M)=\operatorname{ch}(M)/\sqrt{\operatorname{ch}(\mathcal A)}$ and $c_1(\mathcal A)=0$. Fixing normalized $c_1=0$ fixes the underlying determinant to the trivial line bundle because $H_1(X_b,\mathbb Z)=0$. Thus the fixed-character locus lies in the proper fixed-determinant relative moduli.

This deduction removes the numerical coprimality restriction for any prescribed finite truncation of a nontrivial-Brauer series. The comparison fiber and algebraic lift may depend on the truncation. No claim is made that one fiber works for the whole infinite series, or that all fluxes can be made algebraic on a common fiber; the latter is impossible when $p_g>0$.

## Archived future-unit application

The source's §5.1 example states that good Noether–Lefschetz points are dense in the family of smooth degree-$d$ surfaces in $\mathbb P^3$ for $d\geq4$. Consequently the finite-coefficient comparison applies to every nontrivial-Brauer flux of every such smooth surface, including $w\in A^\perp$, for all prime ranks. This gives an unconditional geometric reduction to ordinary stable-sheaf virtual Euler numbers on nearby surfaces. It does not give their closed values.

For these families, the previously isolated zero-coset aggregate $U$ is therefore not an intrinsic coprimality obstruction to coefficientwise universality. If a horizontal universal formula is proved for ordinary stable-sheaf moduli and depends only on deformation-invariant topological/Seiberg–Witten data and the appropriate residue of $c$, the comparison transfers that formula coefficient by coefficient to every nontrivial-Brauer sector. Since the flux set is finite, it then transfers to all the target's aggregates. This is a conditional transfer statement about a separately supplied universal formula, not a proof of that formula.

For a possible future unit on the corrected proposition, the remaining obstacles are concrete:

* General allowed surfaces need not lie in a family with the required Noether–Lefschetz density or submersion property. Polarization independence alone supplies no such family.
* The ordinary stable-sheaf values or universal functions still need to be determined. A geometric comparison to an unknown value is not an evaluation.
* The trivial-Brauer zero-flux sector still contains unavoidable semistable objects; the nontrivial-Brauer starting-point argument cannot be applied to it.
* Finite-coefficient comparison supplies neither a common infinite-series comparison fiber nor growth estimates. Analytic convergence and the S-transformation remain separate requirements.

The recent $p_g>0$ polarization-independence theorem is useful for choosing convenient ordinary polarizations once the relevant invariant theory is identified. The finite-wall argument above does not use it as a substitute for either deformation invariance or the stability comparison.
