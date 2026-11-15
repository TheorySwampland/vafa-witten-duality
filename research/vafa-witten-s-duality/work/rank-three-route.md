# Rank-three geometric route

Date: 2026-11-15. Status: archived exploratory byproduct; the decisive new identity below has not been proved. Owner has selected the literal statement, disproved by the [K3 counterexample](k3-flux.md), as this unit's scope; that result awaits independent review. This extends [the universal-function note](universal-formula.md) and is retained for a possible future unit on the corrected theory, with no active continuation here. The research entry was reread in full on resumption.

## Result

The missing rank-three datum can be isolated as one explicit local framed-sheaf partition-function ratio. Its value is fixed by geometry, without assuming S-duality. Evaluating a specified quadratic expression in that ratio would determine the complete rank-three vertical partition function on every allowed surface.

The usual framing symmetries and Serre-duality manipulation do not supply the missing identity. The existing blow-up theorem determines a sum of two exceptional-flux contributions, whereas their product remains undetermined. This distinction identifies a possible future-unit target for a strengthened blow-up or descendant identity.

## Local ratio

Let

\[
\mathcal Z(q;x,z,y)
=\left.\sum_{n\ge0}q^n\widehat\chi_{-y}
\big(M_{\mathbb P^2}(3,n)\big)\right|_{t_1=x,\ t_2=z,\ (e_0,e_1,e_2)=(1,y^{-1},y^{-2})}.
\]

This is the rank-three adjoint Nekrasov series defined geometrically in [Arbesfeld–Kool–Laarakker](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), lines 450–460. Define, coefficientwise in $q$,

\[
J(q,y)=
\left.
\frac{\mathcal Z(q;x,z/x,y)\,
\mathcal Z(q;x/z,z,y)}
{\mathcal Z(q;x,z,y)}
\right|_{x=z=1}.
\tag{1}
\]

The individual local series generally have poles at $x=z=1$. Formula (1) means take their formal quotient first and then specialize. Its coefficientwise specialization exists for the following geometric reason.

For a projective toric surface $S$, take $a_1=a_2=0$ and all $L_i$ trivial in Proposition 1.3 of the same source (lines 486–496). Their normalization gives

\[
\left.\prod_{\alpha\in S^T}
\mathcal Z(q;(w_\alpha)_1,(w_\alpha)_2,y)
\right|_{T=1}
=\overline A^{\chi(\mathcal O_S)}\overline B^{K_S^2}.
\tag{2}
\]

The powers of $q$ and the factor $\Upsilon_{S,0}$ cancel using the source definitions at lines 780–823. Blow up a torus-fixed point with chart weights $(x,z)$. The two replacement charts have weights $(x,z/x)$ and $(x/z,z)$. Since the blow-up preserves $\chi$ and lowers $K^2$ by one, dividing (2) for the blow-up by (2) for $S$ yields

\[
J(q,y)=\overline B(q,y)^{-1}.
\tag{3}
\]

The other charts cancel before specialization, and the compact toric products on both sides have well-defined specializations. This proves the existence required in (1). The argument uses toric surfaces to extract universal integrals; it does not assert the target S-duality statement for surfaces with $p_g=0$.

For comparison, using $S=\mathbb P^2$ directly gives a three-chart product $P_2=\overline A\overline B^9$; $S=\mathbb P^1\times\mathbb P^1$ gives $P_{11}=\overline A\overline B^8$. Thus $\overline B=P_2/P_{11}$. The local ratio (1) is the shorter equivalent computation.

The cohomological quantity is

\[
J(q):=\left.J(q,y)\right|_{y=1},\qquad
u=q^{-1/8}J(q).
\tag{4}
\]

The order of specialization matters: $x,z\to1$ is performed first, and $y\to1$ afterward. Setting $y=1$ in the individual local series first causes the prescribed framing weights to collide and does not compute (4).

## Required identity

Retain

\[
s=\frac{\Theta_{A_2,0}}{\eta^3},\qquad
w=\frac{\Theta_{A_2,1}}{\eta^3},\qquad
u+v=s.
\]

The rank-three conjecture of Göttsche–Kool, as recorded in [Göttsche–Kool–Laarakker, arXiv:2108.13413v2, §3.2](https://arxiv.org/abs/2108.13413v2), can be expressed as

\[
p:=uv=\frac{w^3}{4s}.
\tag{5}
\]

To translate normalizations, that paper uses $C_0=sB$ and $t=\Theta_{A_2,0}/\Theta_{A_2,1}=s/w$. Its roots satisfy $X^2-4t^2X+4t=0$, while $X_-=w/u$ and $X_+=w/v$. Their product is therefore $C_{12}=w^2/(uv)$, giving (5). This is a reformulation of a conjectural formula, not additional evidence for it.

Define ordinary power series

\[
S=q^{1/8}s,\qquad W=q^{-5/24}w.
\]

They have leading terms $S=1+9q+\cdots$ and $W=3+12q+\cdots$. Combining (4) and (5), the exact geometric evaluation that would close the rank-three vertical gap is

\[
\boxed{
J(q)^2-S(q)J(q)+\frac{qW(q)^3}{4S(q)}=0,
\qquad J(0)=1.
}
\tag{6}
\]

Equivalently, the ratio (1), with the prescribed final cohomological limit, should equal

\[
J(q)=\frac12\left(S(q)+\sqrt{S(q)^2-\frac{qW(q)^3}{S(q)}}\right),
\tag{7}
\]

where the square root is the formal branch with constant term one. Equation (6), rather than a global branch choice in (7), is the better target for a geometric proof.

The author source of arXiv:2108.13413v2 was downloaded to a temporary file for the normalization translation; the relevant formulas are under labels `conjver:rk3` and `def:C0Cij`. No source claim beyond that conjectural formula is being promoted to a theorem.

## Sum versus product

In the localized blow-up formula, (1) is the contribution with zero framing-color exceptional degrees. At total exceptional degree zero, the other surviving rank-three contribution in the VW specialization has color degrees $(1,0,-1)$. Its consecutive differences are $(1,1)$, corresponding to the subset $\{1,2\}$ in the universal relation. This is the explicit subset/degree correspondence in the supplied wall-crossing source, lines 1264–1280.

The known theorem therefore gives the normalized sum

\[
J+(S-J)=S.
\]

The required extra identity is the product

\[
J(S-J)=\frac{qW^3}{4S}.
\tag{8}
\]

This makes clear why the ordinary blow-up formula does not already prove (6). Repeating it at further blow-up points only introduces more copies of the same summed relation. A new insertion would need to distinguish the two exceptional-color configurations and have an independently computable pushforward or generating function.

[Kuhn–Leigh–Tanaka, Theorem 1.4](https://arxiv.org/html/2205.12953v2) controls the full equivariant $\chi_y$-genus blow-up factor. Its framing-independence argument applies to the full flux sum. It does not establish framing independence of the individual zero-color-flux ratio (1). Applying the full factorization theorem to that one summand would discard precisely the information sought here.

The older [Nakajima–Yoshioka blow-up analysis](https://arxiv.org/html/0911.1773v3), Introduction and §2.2, provides strong recursion for specific integrands and determinant-line twists. It does not state the required evaluation (6) for the specialized adjoint $\chi_y$ series. Importing a uniqueness statement from the pure-gauge or Todd-class problem would require a new argument that its hypotheses and vanishing range survive this change of integrand.

## Symmetry attempt

The framing-specialization obstruction was explored separately by the `extra_identity` subagent using the supplied wall-crossing source, especially lines 1025–1045 and 1233–1254.

At $e_i=L_i y^{-i}$, a framing permutation $\sigma$, optional inversion $\varepsilon\in\{1,-1\}$, and common framing rescaling preserve the required $y$-weight pattern only if

\[
\varepsilon\sigma(i)=i+c\quad (i=0,1,2)
\]

for one constant $c$. The only possibilities are identity and reversal combined with inversion. Reversal gives $a_1\leftrightarrow a_2$, hence exactly the already-used relation $C_{11}=C_{22}$.

Other permutations introduce refinement characters into the proposed new geometric line bundles, $L_i'=L_{\sigma(i)}y^{i-\sigma(i)}$, and leave the specialization covered by the same universal functions. Serre duality at source lines 1164–1168 rewrites the obstruction complex in proving the framed comparison; it is not another equation for $B$ or $C_{12}$. Refinement inversion can enforce symmetry in $y,y^{-1}$, but symmetric arbitrary series still survive at $y=1$.

Thus none of these operations proves (8). A hypothetical equality $u=v$ is additionally excluded by their distinct leading powers. Exchanging the two algebraic branches is different from a fixed-parameter equality of them.

## Full vertical consequence

The root agent supplied the following useful simplification. It shows that the scalar product $p$ suffices for the entire vertical theory, even if individual algebraic branches fail to be globally meromorphic.

For a pair of SW basic classes $(a_1,a_2)$ define

\[
d=a_1a_2,\qquad
e=(K-a_1)(K-a_2),\qquad
f=(a_1-a_2)^2.
\]

SW simple type gives $a_i^2=a_iK$. Consequently the universal monomial becomes

\[
B^{K^2}C^{a_1^2+a_2^2}D^{a_1a_2}
=u^{-e}v^{-d}w^{-f}.
\tag{9}
\]

Pair $(a_1,a_2)$ with $(K-a_2,K-a_1)$. Their determinant residues coincide, since

\[
(K-a_2)+2(K-a_1)\equiv a_1+2a_2\pmod3.
\]

The standard complementary-basic-class relation in this convention is $\operatorname{SW}(K-a)=(-1)^\chi\operatorname{SW}(a)$. Applying it twice leaves the SW product unchanged. The pairing interchanges $d,e$ and fixes $f$. Thus, in each determinant sector, the finite SW sum is a symmetric Laurent polynomial in $u,v$, with Laurent-polynomial coefficients in $w$.

Every such expression is rational in $s=u+v$ and $p=uv$. For example,

\[
u^{-e}v^{-d}+u^{-d}v^{-e}
=p^{-\min(d,e)}\big(u^{-|d-e|}+v^{-|d-e|}\big)
\]

when $d,e\ge0$, and the general integer-exponent case follows by multiplying by a power of $p$. Newton recurrence expresses the remaining symmetric powers in $s,p$. No choice of analytic branch is needed in the full answer.

Therefore a proof of (8) implies convergence near the cusp and meromorphic continuation for all rank-three vertical sectors: substitute the explicit meromorphic functions $s,w,p=w^3/(4s)$ and the known $\mathcal A_3^\chi$. Possible zeros of denominators yield poles, which the target permits. This still leaves the horizontal and twisted-sector comparison required by full S-duality.

## Archived future-unit route

A focused calculation for a possible future unit is a geometric Ward identity or exceptional-divisor insertion that determines the product in (8), or a direct evaluation of the specialized local ratio (1). The ratio is already defined by all-order localization, so merely recomputing finitely many coefficients would not answer this question.

A possible analytic reorganization is to study the degree-two term of the logarithm of the local Nekrasov series in the two equivariant parameters. Under the usual regularity expansion, compact toric summation cancels the degree-minus-two and degree-minus-one terms; the surviving gravitational term controls $\log\overline B$. This suggests a genus-one/contact-term calculation, rather than only identifying the Seiberg–Witten prepotential. The required regularity and closed evaluation at the arithmetic-progression framing must still be established in this specialization; this is a route, not a claimed theorem.
