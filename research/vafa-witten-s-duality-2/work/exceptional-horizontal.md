# Odd exceptional determinant and generalized blowup

Date: 2026-11-15. Status: new all-coefficient vanishing on a one-point blowup, awaiting independent review; the generalized blowup identity needed to recover the divisible base series is not proved.

## Result

Let $X$ be a very general sectioned $E(3)$ as in [the endomorphism-cover theorem](endomorphism-cover.md), and blow up a point on a smooth elliptic fiber, away from its zero section $B$. Write

$$
\pi:Y\longrightarrow X,\qquad e=[E],\qquad K_Y=F+e.
$$

The stable horizontal series with odd exceptional determinant vanishes:

$$
\boxed{\widehat I_e=0.}
\tag{1}
$$

Here the determinant is $e$, rather than the pullback of a coprime base determinant. A polarization of the form $H=L\pi^*(B+\beta F)-e$, with $\beta>3$ and $L\gg0$, has $eH=1$, so every coefficient is an ordinary stable-sheaf virtual Euler number. The normalized series is

$$
\widehat I_e(q)=\sum_{N\in\mathbb Z}
e^{\mathrm{vir}}\bigl(M_H^Y(2,e,N)\bigr)q^{N-17/6}.
\tag{2}
$$

The statement also holds for the normalized horizontal invariant at any other polarization, using the established full VW polarization independence and the explicit polarization-independent vertical contribution.

If the horizontal blowup formula extends to the actual generalized base invariant, it would read

$$
\widehat I_e=\mathcal B_{2,1}I_0,
\qquad
\mathcal B_{2,1}(q)=\frac{\sum_{k\in\mathbb Z}q^{(k+1/2)^2}}{\eta(q)^2}
=2q^{1/6}(1+O(q)).
\tag{3}
$$

Thus that extension would imply $I_0=0$ coefficient by coefficient. The current coprime blowup theorem does not establish (3) for $c_1=0$ on the base. The exact source-level obstruction is recorded in [the source note](divisible-blowup-source.md).

## Twisted vanishing survives this blowup

The complete argument of [the twisted smoothness note](twisted-spectral.md) and [the cover note](endomorphism-cover.md) extends to $Y$ for a pulled-back nonzero order-two Brauer class and even geometric fiber degree. The changes in the surface require the following checks.

* The generic elliptic curve over $k=\mathbb C(\mathbb P^1)$ is unchanged. Hence its quadratic splitting fields for a nonzero Brauer class still have positive-genus normalization, by the Ulmer–Tsen torsor argument already proved there.
* The canonical sections satisfy

    $$
    H^0(Y,2K_Y)=s_E^2\pi^*H^0(X,2K_X),
    $$

    where $s_E$ is the canonical exceptional section. This follows from $\pi_*\mathcal O_Y(2E)=\mathcal O_X$. Dividing by the square $s_E^2$ does not change a quadratic function-field extension. Thus a nonzero trace-free map $\mathcal E\to\mathcal E(K_Y)$ would again split the Brauer class over a rational quadratic extension, which is impossible. Every such twisted moduli space remains smooth of its expected dimension.
* For $g=f\circ\pi$, the algebra $g_*\mathcal E nd(\mathcal E)$ is still a torsion-free rank-two algebra on the smooth base, with a quadratic field as generic fiber. The construction of its integral double cover and the finite étale marking torsor is unchanged. It uses flatness over the base and the generic elliptic curve, not irreducibility of every special fiber.
* The strict transform of $B$ is still a section. After normalization of the double cover and resolution of the basechanged surface, it again proves injectivity of pullback from the normalized covering curve's Picard group. Blowing up a point on a smooth elliptic fiber preserves semistability of the fibration; its additional crossing has local equation $xy=t$. Ramified base change introduces only the same resolvable surface singularities used in the cover argument. The section avoids those crossings.

The generalized Jacobian action therefore retains affine stabilizers and positive-dimensional abelian orbit quotients on every marked fiber. The full proper twisted moduli, including torsion-free boundary points, have

$$
e^{\mathrm{vir}}(M)=e(M)=0.
\tag{4}
$$

This extension does not assert a blowup formula for twisted invariants. It applies the previously proved geometric vanishing argument directly to the blown-up surface.

## Determinant comparison

Use the comparison surface from [the zero-fiber note](fiber-zero-twisted.md) with an algebraic class

$$
a_0^2=-8,\qquad a_0B=a_0F=0,
$$

whose reduction modulo two is nonzero. Blow up a point on a smooth elliptic fiber away from $B$, and use the same symbols for pullback classes. The SW basic classes on this surface are

$$
0,\quad F,\quad e,\quad F+e.
$$

Fix $N\in\mathbb Z$. Choose an even integer $m$ sufficiently large, and put

$$
c'=a_0+mF+2B+e,
\qquad
c''=2B+(m-2)F+e,
\qquad
n'=N+m-5.
$$

The two charges have exactly the same numerical data

$$
(c')^2=(c'')^2=4m-21,
\qquad c'K_Y=c''K_Y=1,
$$

$$
\operatorname{vd}=4N-8,
\qquad \chi(\mathcal E)=m-N>0.
\tag{5}
$$

For $H=L(B+\beta F)-e$, their degrees are

$$
c'H=L(m+2\beta-6)+1,
\qquad c''H=L(m+2\beta-8)+1.
$$

Both are odd because $m$ is even. Choose $m$ so that both are greater than $2K_YH=2(L+1)$. The two moduli problems then satisfy the hypotheses of the same Mochizuki formula used in [the earlier determinant comparison](twisted-boundary.md): stability equals semistability, the Euler characteristic is positive, and all basic classes lie on the required side of the strict inequality.

For each SW basic class $b$, the pairings $bc'$ and $bc''$ agree: the difference $a_0+2F$ pairs trivially with both $F$ and $e$. Thus all seven universal numerical inputs

$$
(b^2,bc,c^2,bK_Y,cK_Y,K_Y^2,\chi(\mathcal O_Y))
$$

coincide, as do the common second Chern index and the explicit Euler-characteristic factors. [Göttsche–Kool, Theorem 2.3 and Corollary 3.4](source/gk-1703.07196v4/main.tex) consequently give equality of the two virtual Euler numbers, without evaluating universal series.

Tensoring by $\mathcal O_Y(-B)$ gives

$$
(a_0+mF+e,N-2),
\qquad ((m-2)F+e,N).
$$

Both tensor operations preserve the stable moduli and their obstruction theories because the polarization degrees are coprime to rank. Since $m$ is even and $a_0F=eF=F^2=0$, further tensoring by integral powers of $\mathcal O_Y(F)$ gives

$$
(a_0+e,N-2),\qquad(e,N).
\tag{6}
$$

In a marked sectioned deformation of the blown-up comparison surface, the flux $a_0+e$ has polarization pairing one modulo two. Its Brauer class becomes nonzero on a very general fiber. The original coprime PGL deformation-invariance theorem therefore identifies the first virtual Euler number in (6) with a twisted one covered by (4). The exceptional class and the polarization extend in the family by choosing the blowup center as a local section through points on smooth elliptic fibers and away from $B$. No density or uniform wall argument is needed: $a_0$ leaves the algebraic locus at a very general point, while the fixed odd degree excludes strictly semistable sheaves for every charge.

The determinant $e$ is also coprime throughout this family, so its virtual Euler number transports back to a very general blowup. Equation (4) proves that the second number in (6) is zero. Since $N$ was arbitrary, this proves (1).

## Positive-rank wall correction

There is a precise reason the new generalized blowup extension is plausible, and also a precise limit to what the operational framework already proves.

In the [Kuhn–Liu–Thimm operational VW construction](source/klt-2512.23012v1/VW.tex), the argument in the subsection labelled `sec:VW-proof-end` treats a wall object with two positive-rank summands. Each summand has its own trace complex. Imposing total fixed determinant and total trace zero removes only the diagonal copy, leaving

$$
R\Gamma(\mathcal O_Y)^\vee[-1]
\oplus\kappa R\Gamma(K_Y)^\vee.
\tag{7}
$$

Since $p_g(Y)=2$, the first summand gives genuine weight-zero surjective obstruction cosections. Their lifting lemma makes the corresponding simple wall contribution zero. This applies in particular to the rank-one plus rank-one split responsible for divisible rank-two charge. A weight-zero equivariant cosection remains a surjective cosection of the fixed obstruction theory, so it also kills each relevant Higgs-fixed contribution.

For a perverse-blowup master space, this is a conditional local conclusion: if its obstruction theory is obtained by the same trace reduction and its cosections lift as in that framework, the new positive-rank split terms vanish. Trace splitting itself continues to hold for positive-rank perfect complexes, because the composite of the scalar inclusion and the trace is multiplication by their nonzero rank.

Exceptional rank-zero summands behave differently. For them this scalar composite is zero, so (7) cannot be produced twice and the preceding argument does not remove their wall terms. Those terms must reproduce the local multiplier $\mathcal B_{2,1}$. The published coprime blowup algorithm evaluates precisely such exceptional terms.

The source investigation gives a useful stronger fact about that local operator. In §4 of [Kuhn–Leigh–Tanaka](source/klt-2205.12953v2/04equivariant_results.tex), the proposition labelled `prop: Gamma's are constant` proves that the universal coefficients $\Omega_n$ are independent of all Chern-root variables of the sheaf at the blown-up point. This is a formal identity in the universal coefficient ring, not merely a numerical equality after integration on a coprime moduli space. Consequently, an extension which produces exactly the same exceptional operator would need no new local coefficient or descendant calculation.

What remains is an operational identity that combines these facts on a generalized base moduli problem. The existing proof assumes the pushforward to the base is stable; with a divisible base charge it can instead have positive-rank automorphisms and positive-rank semistable subobjects. This boundary actually occurs: the stable bundle $\ker(\mathcal O_Y^2\to i_*\mathcal O_E(1))$ has determinant $-e$ and pushforward $I_x\oplus I_x$, as proved in [the source note](divisible-blowup-source.md). One must construct the corresponding framed or perverse master space and compare its trace-reduced obstruction theory with the generalized horizontal pair operation

$$
h_\alpha=\frac{e^{\mathrm{vir}}(P_\nu^0)}{\chi(\alpha(\nu))}.
$$

The latter is the full operation from [the pair comparison note](horizontal-comparison.md), not merely a top-Chern pairing with a homogeneous Joyce class. After the positive-rank split terms are killed, one must identify the surviving exceptional operator with the published one, including the framing normalization. Its scalar evaluation is then already known. The current theorems do not supply the operational identification automatically.

Thus the new concrete result is all-coefficient stable odd-exceptional vanishing. The remaining theorem is narrowly specified: extend the exceptional-wall blowup operation to the generalized horizontal pair invariant, with trace-compatible control of the additional positive-rank fixed loci. No generalized base vanishing is claimed here.
