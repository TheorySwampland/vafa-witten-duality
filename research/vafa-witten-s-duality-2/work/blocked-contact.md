# Blocked endpoint contact

Date: 2026-11-15. Status: new exact all-size correction, awaiting independent review. This is one part of the outer commutator contact assembly.

## Result

The unrestricted nested contour with interaction

\[
\frac{\Gamma(0)^2-\Gamma(0)}{2\Gamma(bu)\Gamma(-bu)}
\]

has contacts whose fused source and target are both occupied or both unoccupied. They do not describe a legal final ribbon. Their total at fixed combined length \(S\) is

\[
\boxed{
\mathcal B_{\lambda,S}(u)
=\frac{c_S(u)}2\sum_{p\in\mathbb Z}
B_{\lambda,S}(p)\,g_{S,\lambda}^{a,b}(-p;u),
\qquad c_S(u)=\frac{1-S^2/(b^2u^2)}{S^2},
}
\tag{1}
\]

where \(n_j=\mathbf1_{j\in M(\lambda)}\) and

\[
\begin{aligned}
B_{\lambda,S}(p)
={}&n_pn_{p+S}\sum_{k=1}^{S-1}(1-n_{p+k})\\
&+(1-n_p)(1-n_{p+S})\sum_{k=1}^{S-1}n_{p+k}.
\end{aligned}
\tag{2}
\]

The sum is finite on every finite-energy partition. The profile ratio \(g_S\) is regular at each point with a nonzero coefficient in (2), for generic \(u\). Formula (1) includes the factor \(1/2\) of the outer commutator kernel.

These contacts are absent for the interaction with only one power of \(\Gamma(0)\). They must be included in the correction from the unrestricted nested contour to the genuine four-distinct endpoint sum.

## Local calculation

Write \(S=L+M\). At a created-source contact \(d=z_2-z_1=-L\),

\[
\Gamma(0;d)=-\frac{LM}{S(d+L)}+O(1).
\]

Suppose \(p\) and \(p+S\) are occupied, while \(p+L\) is empty. The first move \(p\to p+L\) is legal, but the proposed second move is blocked by the occupied final target. Put

\[
x=z_1+p,\qquad y=z_2+p+L.
\]

Near this contact, the two profile factors have the forms

\[
g_L(z_1)=\frac{\alpha}{x}+O(1),
\qquad
g_M(z_2)=\beta y+O(y^2).
\]

The first is a legal-source pole. The second is a zero because its putative source is empty and target occupied. With the nested prescription \(|x|<|y|\),

\[
\operatorname{Res}_{y=0}\operatorname{Res}_{x=0}
\frac{y}{x(y-x)^2}=1,
\qquad
\operatorname{Res}_{y=0}\operatorname{Res}_{x=0}
\frac{y}{x(y-x)}=0.
\]

Thus only the double-pole part contributes. The profile concatenation identity gives

\[
\alpha\beta=g_S(-p).
\]

The universal prefactor identity at either contact is

\[
\left.\frac{c_Lc_M}{\Gamma(bu;d)\Gamma(-bu;d)}\right|_{d=-L\text{ or }M}
=\frac{S^2}{L^2M^2}c_S.
\]

Multiplying it by half the square of the residue \(LM/S\) yields exactly \(c_Sg_S(-p)/2\). This proves the first term in (2), after summing over the empty intermediate positions.

The second case is the filled-hole contact \(d=M\). If \(p,p+S\) are both empty and \(p+k\) is occupied, the first legal move is \(p+k\to p+S\), followed formally by the blocked move from the empty source \(p\) into the newly vacated intermediate position. The same local pole-times-zero calculation gives \(c_Sg_S(-p)/2\). Summing over occupied intermediate positions gives the second term in (2).

For legal fused endpoints \((n_p,n_{p+S})=(1,0)\), both factors instead describe an actual final ribbon and belong to the separate legal-contact calculation. For \((0,1)\), neither first contact move is legal. Equations (1)–(2) therefore exhaust the blocked fused-endpoint cases.

## Quadratic density form

The apparently cubic occupation expression simplifies exactly:

\[
\boxed{
B_{\lambda,S}(p)
=\sum_{k=1}^{S-1}
\left[n_pn_{p+S}+n_{p+k}-n_pn_{p+k}-n_{p+S}n_{p+k}\right].
}
\tag{3}
\]

There is no three-density term. Equivalently,

\[
B_{\lambda,S}(p)=\frac12\sum_{k=1}^{S-1}
\left[(n_p-n_{p+k})^2+(n_{p+k}-n_{p+S})^2-(n_p-n_{p+S})^2\right].
\tag{4}
\]

This is a finite two-density insertion against a rational profile value. It may be combined with the legal-contact interval-occupation term in the complete outer trace; it cannot be discarded as an illegal fermion matrix element, because it arose from the meromorphic continuation of the unrestricted contour.

## Nonzero finite part

The correction does not disappear merely by taking a Laurent constant. For \(\lambda=(1)\), \(S=2\), \((a,b,r)=(2,1,3)\),

\[
P_{2,\lambda}(z)=z(z-3).
\]

Only \(p=-2\) and \(p=-1\) contribute to (2), once each. Direct substitution in (1) gives

\[
\mathcal B_{(1),2}(u)
=-\frac{(u^2-4)(18u^4-31u^2+4)}{16u^2(4u^2-1)}
=-\frac9{32}u^2+\frac{197}{128}-\frac{827}{512u^2}+O(u^{-4}).
\]

This exact rational simplification was obtained with `uv run --with sympy python` as a test of the newly proposed blocked-contact cancellation. The unweighted Laurent constant is \(197/128\). Multiplication by the NO weight \(D_{(1)}(3u)=1-9u^2\) gives constant \(8231/512\). Since the vacuum has no blocked contacts, this is also the first such normalized contribution, at physical degree \(q^5\) for this block.

The statement in the earlier [same-edge note](same-edge-kernel.md) that every created contact has a legal final Maya-distance-one shape must therefore be restricted. Its operational instruction to subtract all created contacts remains valid. The one-power creation-square kernel correctly kills these blocked cases; the two-power kernel does not.
