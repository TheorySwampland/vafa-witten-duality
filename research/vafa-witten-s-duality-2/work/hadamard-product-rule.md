# Hadamard connection product rule

Date: 2026-11-15. Status: exact all-size reduction and a termwise obstruction, awaiting independent review. The full connection trace identity remains unproved.

## Result

The internal Hadamard connection and the outer basis-conversion term can be grouped by the same zero-energy Maya move. Their combined coefficient is the explicit scalar product-rule defect in (6). It uses only finite Maya products and the already-known quartic connection coefficient.

This reduction does not turn the Hadamard inverse into an operator inverse. It also shows that the mass balance \(3=2+1\) does not annihilate the combined defect separately for each move: the infinite ribbon family in the last section gives a nonzero rational residue. Any proposed equality with the unrestricted positive double contour therefore needs cancellation across moves, contacts or the normalized trace.

## Move notation

Work in the orthonormal Hall normalization of [the regular variation](regular-variation.md). For a partition \(\sigma\), put

\[
F_\sigma(z)=\frac{\prod_{y\in S_K(\sigma)}(z-y)}{\Gamma(z+K+1)},
\qquad S_K(\sigma)=\{\sigma_i-i:1\le i\le K\}.
\]

The expression is independent of sufficiently large \(K\). A legal zero-energy pair move removes \(P=\{p_1,p_2\}\) and inserts \(Q'=\{q_1,q_2\}\), with

\[
p_1+p_2=q_1+q_2.
\]

Let \(\sigma'\) be the resulting partition, \(\varepsilon\) the canonical fermion sign, and

\[
\gamma_\sigma(P,Q')=\varepsilon\frac{H_\sigma}{H_{\sigma'}}.
\]

This is the finite Cauchy selector in [the quartic note](quartic-commutator.md), equations (6)–(8). Write \(\omega(P,Q')\) for the coefficient of the canonical fermion monomial in \(\Omega\), so the actual matrix element is \(\Omega_{\sigma'\sigma}=\omega\varepsilon\).

For any background \(\tau\), define

\[
B_t=\prod_{i=1}^2\frac{F_\sigma(p_i+t)}{F_\sigma(q_i+t)},
\qquad
R_t=\prod_{i=1}^2\frac{F_\tau(p_i+t)}{F_\tau(q_i+t)}.
\tag{1}
\]

Define also the elementary interaction

\[
\mathcal S(t)=
\prod_{i,j=1}^2
\frac{(t-q_i+p_j)(t-p_i+q_j)}
{(t-q_i+q_j)(t-p_i+p_j)}.
\tag{2}
\]

All formulas below are initially evaluated at generic \(u\), then interpreted as rational identities.

## Bridge ratios

The finite generalized-hook product gives

\[
\frac{N_{\tau\sigma'}(t)}{N_{\tau\sigma}(t)}=R_t,
\qquad
\frac{N_{\sigma'\tau}(t)}{N_{\sigma\tau}(t)}=R_{-t}.
\]

There is no degree sign because the move has zero energy. In the Hall basis, the additional hook normalization gives

\[
\frac{(V_j)_{\tau\sigma'}}{(V_j)_{\tau\sigma}}
=\frac{H_\sigma}{H_{\sigma'}}R_{ju},
\qquad
\frac{(V_j)_{\sigma'\tau}}{(V_j)_{\sigma\tau}}
=\frac{H_\sigma}{H_{\sigma'}}R_{-ju}.
\tag{3}
\]

Multiplication by the connection matrix element replaces the hook ratio and fermion sign by \(\omega\gamma_\sigma\).

Changing both arguments of the diagonal Ext polynomial gives

\[
\frac{D_{\sigma'}(t)}{D_\sigma(t)}
=\left(\frac{H_\sigma}{H_{\sigma'}}\right)^2
B_tB_{-t}\mathcal S(t).
\tag{4}
\]

These identities follow directly by replacing the two selected rows or columns in the finite-Maya product; they do not use a composition inverse of \(V_j\).

## Diagonal simplification

The diagonal factors in the fused matrix are

\[
g_1=(V_{-1})_{\sigma\sigma},
\qquad
g_2=\frac{(V_{-2})_{\sigma\sigma}(V_{-1})_{\sigma\sigma}}
{(V_1)_{\sigma\sigma}}.
\]

For the connection part alone, their logarithmic variations simplify to those of \(D_1\) and \(D_2\), respectively. Indeed, \(V_{-j}=V_j^{\mathsf T}\) and \(\Omega^{\mathsf T}=-\Omega\), so

\[
([V_{-j},\Omega])_{\sigma\sigma}
=([V_j,\Omega])_{\sigma\sigma}.
\]

The \(j=\pm1\) connection terms in \(g_2\) cancel exactly. Thus the contribution of the move \(\sigma\to\sigma'\) to the logarithmic connection variation of \(g_a(\sigma)\) is

\[
\omega\gamma_\sigma(B_{au}+B_{-au}).
\tag{5}
\]

This statement concerns only the commutator pieces. The explicit physical mass and shape derivatives in \(P_{j,c}\) are different terms.

## Combined scalar defect

Write

\[
H_{\lambda\mu}=g_a(\lambda)g_b(\mu)
\frac{(V_3)_{\mu\lambda}}
{(V_2)_{\mu\lambda}(V_1)_{\mu\lambda}},
\qquad a+b=3.
\]

Let \(H_\Omega\) denote the connection part of the genuine fixed-basis derivative, namely the internal Hadamard commutator variation minus \([H,\Omega]\). Group all terms involving a fixed move from the input background \(\lambda\), and use (1) with \(\sigma=\lambda,\tau=\mu\). The exact scalar coefficient is

\[
\boxed{
\mathcal D_a^+(P,Q';\lambda,\mu)
=B_{au}+B_{-au}+R_{3u}-R_{2u}-R_u
-B_{au}B_{-au}\mathcal S(au)
\frac{R_{3u}}{R_{2u}R_u}.
}
\tag{6}
\]

The contribution to \((H_\Omega)_{\lambda\mu}/H_{\lambda\mu}\) is \(\omega\gamma_\lambda\mathcal D_a^+\). In detail:

* Equation (5) gives the first two terms.
* Equation (3) gives the three cross-vertex terms.
* Equations (3)–(4) give the final term from the corresponding entry of \(-[H,\Omega]\).

For a move from \(\mu\), use \(\sigma=\mu,\tau=\lambda\), replace \(a\) by \(b\), and replace every \(R_{ju}\) by \(R_{-ju}\). Call the resulting expression \(\mathcal D_b^-\). Then the entire connection is

\[
\boxed{
\frac{(H_\Omega)_{\lambda\mu}}{H_{\lambda\mu}}
=\sum_{\lambda\to\lambda'}\omega\gamma_\lambda\mathcal D_a^+
+\sum_{\mu\to\mu'}\omega\gamma_\mu\mathcal D_b^-.
}
\tag{7}
\]

Every move in these sums has zero energy. At fixed partition sizes the sums are finite. Formula (7) is an all-size discrete product rule for the specific Hadamard ratio, with its failure to be an ordinary derivation displayed explicitly.

If \(\mu/\lambda\) is the ribbon \(p_0\to p_0+L\), then

\[
\frac{F_\mu(z)}{F_\lambda(z)}=\frac{z-p_0-L}{z-p_0},
\]

so every bridge factor becomes

\[
R_t=B_t\prod_{i=1}^2
\frac{(p_i+t-p_0-L)(q_i+t-p_0)}
{(p_i+t-p_0)(q_i+t-p_0-L)}.
\tag{8}
\]

Thus after the creation-current insertion, no unspecified Ext matrix ratio remains in (7).

There is a useful pairing for moves whose four endpoints avoid the ribbon endpoints and are legal in both backgrounds. Write the product multiplying \(B_t\) in (8) as \(J_t\). The finite Cauchy selector gives

\[
\gamma_\mu(P,Q')=\frac{\gamma_\lambda(P,Q')}{J_0},
\qquad B_t^{\mu}=B_t^{\lambda}J_t.
\tag{8a}
\]

To see the first identity, replace \(F_\lambda\) by \(F_\mu=F_\lambda(z-p_0-L)/(z-p_0)\) in the selector determinant. Each target column acquires the value of this ratio at its target, and each source row its inverse at the source. The resulting product is \(J_0^{-1}\). The fermionic sign is already included by the determinant.

Thus the two directional sums in (7), on this common set of moves, can be grouped with the same prefactor \(\omega\gamma_\lambda\). The scalar expression becomes \(\mathcal D_a^+(B,BJ)+J_0^{-1}\mathcal D_b^-(BJ,B)\). Moves involving the ribbon endpoints require the selector's contact extension instead. This is a precise separation of common-background moves from endpoint changes; no vanishing of the common part is asserted.

## Termwise obstruction

The scalar braces in (6) do not vanish solely because the masses satisfy \(3=2+1\). There is an explicit infinite family showing this.

Take

\[
\lambda=(6,3,3),\qquad
P=\{1,0\},\qquad Q'=\{2,-1\}.
\]

The zero-energy move is legal and gives \(\lambda'=(6,4,2)\). For any \(L>0\), let \(\mu=(6+L,3,3)\), obtained by moving the highest Maya particle \(5\) to \(5+L\).

At \(u=2/3\), \(R_{3u}\) has a simple pole: its numerator samples the holes \(3,2\), while its denominator samples \(4,1\), of which exactly \(1\) is occupied. Every other factor in (6), except the displayed occurrence of \(R_{3u}\), is regular and nonzero there. Therefore the residue is

\[
\operatorname{Res}R_{3u}\left(
1-\frac{B_{au}B_{-au}\mathcal S(au)}{R_{2u}R_u}
\right)_{u=2/3}.
\tag{9}
\]

The ribbon-dependent factor in (8) is

\[
J_L(t)=\frac{(t-3)(t-6)}{(t-4)(t-5)}
\frac{(L+4-t)(L+5-t)}{(L+3-t)(L+6-t)},
\qquad R_t=B_tJ_L(t).
\]

The product \(J_L(2/3)J_L(4/3)\) is a nonconstant rational function of \(L\), with distinct numerator and denominator roots. The remaining factors in the parenthesis in (9) are independent of \(L\). That parenthesis therefore cannot vanish for every positive integer \(L\); in fact it is nonzero for all but finitely many such \(L\). The pole residue is consequently nonzero for infinitely many ribbon lengths.

This is an obstruction to a *termwise* mass-balance cancellation, not a counterexample to the proposed equality after summing moves, taking the NO trace and extracting the Laurent constant. Those later operations can cancel nonzero rational residues. Formula (7) specifies the complete residual sum that such a proof must control, including its initial-state occupancy restrictions.
