# Same-edge transfer kernel

Date: 2026-11-15. Status: new exact kernel and contact calculation, awaiting independent review. This note does not claim completion of the same-edge second response.

## Result

For a nested pair \(\lambda\subset\mu\) differing by two Maya transfers, the two anisotropy-zero slopes have an elementary endpoint interpretation. Their product equals the number of positive matchings between the removed and added particles. This yields an exact expression for the direct two-transfer second derivative as a sum over ordered ribbon paths with four distinct endpoints.

The corresponding common-background interaction is

\[
I_{\mathrm{direct}}(d;u)=
\frac{\Gamma_{L,M}(0;d)^2}
{\Gamma_{L,M}(-bu;d)\Gamma_{L,M}(bu;d)}.
\tag{1}
\]

Created-particle and filled-hole contacts must be excluded for this direct distance-two sector. They have nonzero Laurent constants in general. In particular, a contour-order argument that replaces their sum by a vanishing total derivative is invalid.

The related operator-square kernel has one power of \(\Gamma(0)\), rather than two. Its simple contacts agree exactly with the two successive creation-current moves, including final shapes of Maya distance one. This supports the combined operator calculation, while distinguishing it from the direct distance-two shape sector.

## Zero slope

Let \(P=M(\lambda)\setminus M(\mu)\) be the removed Maya positions and \(Q=M(\mu)\setminus M(\lambda)\) the added positions. For \(q\in Q\), the relative-hook zero is the box whose row \(i\) satisfies \(q=\mu_i-i\), and whose column \(j\) satisfies \(q=j-1-\lambda'_j\). Its anisotropy slope, after removing the common factor \(s\), is

\[
\kappa(q)=A+1=i-\lambda'_j
=1+\#\{q'\in Q:q'>q\}-\#\{p\in P:p>q\}.
\tag{2}
\]

Indeed, the row index is one plus the number of occupied positions of \(\mu\) above \(q\), while \(\lambda'_j\) counts the occupied positions of \(\lambda\) above that hole. This proves (2) directly from the two boundaries.

Now suppose \(|P|=|Q|=2\), and order them as \(p_1>p_2\) and \(q_1>q_2\). Containment implies \(q_1>p_1\) and \(q_2>p_2\). Hence

\[
\kappa(q_1)=1,\qquad
\kappa(q_2)=
\begin{cases}
2,&q_2>p_1,\\
1,&q_2<p_1.
\end{cases}
\tag{3}
\]

The product \(\kappa=\kappa(q_1)\kappa(q_2)\) is exactly the number of bijections \(P\to Q\) in which both particles move to a larger position. Each such matching can be performed in either order: the four endpoints are distinct, so the second source and target remain available. Every positive move adds a ribbon. Therefore there are exactly \(2\kappa\) ordered ribbon paths from \(\lambda\) to \(\mu\) with these final endpoints.

## Ext form

Take \(a\) copies of \(\lambda\), then \(b\) copies of \(\mu\), with \(a+b=r\). Use the Ext polynomials and normalized one-ribbon kernels \(K_{ab}\) of [the ribbon trace](ribbon-trace.md). Since \(N_{\mu\lambda}(t)\) has a zero of order two at zero, the direct second shape derivative is

\[
\ddot W_{\lambda^a\mu^b}
=\kappa\,D_\lambda(au)D_\mu(bu)
\frac{N''_{\mu\lambda}(0)N_{\mu\lambda}(ru)}
{N_{\mu\lambda}(au)N_{\mu\lambda}(bu)}.
\tag{4}
\]

Only the two zero factors are differentiated. The remaining factors may be specialized to the self-dual slice; the extra factor \(\kappa\) accounts for their generally unequal anisotropic slopes.

Choose one ordered ribbon decomposition \(\lambda\to\nu\to\mu\), with moves \(p\to p+L\) and \(q\to q+M\), and set \(d=p-q\). The background-independent Ext cocycle from [the double-ribbon note](double-ribbon-kernel.md) is

\[
\Gamma_{L,M}(t;d)
=\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)},
\]

\[
N_{\mu\lambda}(t)
=\Gamma_{L,M}(t;d)
\frac{N_{\nu\lambda}(t)N_{\mu\nu}(t)}{N_{\nu\nu}(t)}.
\]

For four distinct endpoints, \(\Gamma(0;d)\) is finite and nonzero. Comparing the second-order zero gives

\[
N''_{\mu\lambda}(0)
=2\Gamma(0;d)
\frac{N'_{\nu\lambda}(0)N'_{\mu\nu}(0)}{N_{\nu\nu}(0)}.
\]

Substitution into (4) yields

\[
\boxed{
\frac{\ddot W_{\lambda^a\mu^b}}{D_\lambda(ru)}
=2\kappa\,
K_{ab}(\lambda,\nu;u)K_{ab}(\nu,\mu;u)
\frac{\Gamma(0)\Gamma(ru)}{\Gamma(au)\Gamma(bu)}.
}
\tag{5}
\]

The expression following \(2\kappa\) is the same for each allowed ordered decomposition, because all of them equal the left side divided by \(2\kappa\). Summing it over the \(2\kappa\) decompositions therefore recovers the direct second derivative exactly. There is no further factor of two in that ordered-path sum.

## Common-background contour

Put \(P_{L,\lambda}(z)=\prod_{j=0}^{L-1}Y_\lambda(z-j)\),

\[
g_{L,\lambda}^{a,b}(z;u)=
\frac{P_{L,\lambda}(z-bu)P_{L,\lambda}(z+ru)}
{P_{L,\lambda}(z)P_{L,\lambda}(z+au)},
\qquad
c_L^{a,b}(u)=\frac{1-L^2/(b^2u^2)}{L^2}.
\]

After the first endpoint residue at \(z_1=-p\), the profile update gives

\[
\frac{g_{M,\nu}^{a,b}(z_2;u)}{g_{M,\lambda}^{a,b}(z_2;u)}
=\frac{\Gamma(0;d)\Gamma(au;d)}
{\Gamma(-bu;d)\Gamma(ru;d)},
\qquad d=z_2-z_1.
\]

Combining this with (5) proves (1). Thus the fixed-length direct distance-two sum is the iterated residue of

\[
c_L^{a,b}c_M^{a,b}
g_{L,\lambda}^{a,b}(z_1;u)g_{M,\lambda}^{a,b}(z_2;u)
I_{\mathrm{direct}}(z_2-z_1;u),
\tag{6}
\]

over legal original-background moves with four distinct endpoints. Its degree is \(r|\lambda|+b(L+M)\).

An equivalent operational prescription is to take the usual nested large endpoint contours, then subtract the created contacts at

\[
z_2=z_1-L,\qquad z_2=z_1+M,
\tag{7}
\]

after taking the first endpoint residues. These contacts have final Maya distance one. The zero factors at \(d=0\) and \(d=M-L\) remove the forbidden reuse of a removed source or an occupied target. The order of the operations in (7) matters.

## Nonvanishing contact constant

It is tempting to center the variables, expand

\[
I_{\mathrm{direct}}
=1+\frac{LM}{u^2}
\left(\frac2{\delta^2}-\frac1{(\delta-b)^2}-\frac1{(\delta+b)^2}\right)
+O(u^{-4}),
\]

and treat the contact contribution as an integral of \(\mathcal R^L\partial\mathcal R^M\), which is a total derivative. That expression is a contour-order difference, not the sum of the contacts created after the first endpoint residue. It cannot replace the subtraction (7).

Here is an exact minimal diagnostic. Set \(r=3,a=2,b=1\), \(\lambda=\varnothing\), and \(L=M=1\). No partition of size two has Maya distance two from the vacuum, so the direct distance-two sum is zero. Nevertheless the unrestricted nested contour (6) equals

\[
\boxed{
\frac{18u^2(2u^6-10u^4-4u^2+3)}
{(u^2-1)(4u^2-1)^2}
=\frac94u^2-\frac{63}{8}+O(u^{-2}).
}
\tag{8}
\]

Every contribution in (8) is a created contact, so their Laurent constant is nonzero. To obtain (8), take the first residue at \(z_1=1\), put \(d=z_2-1\), and sum the two second residues at \(d=\pm1\) of

\[
\left(1-u^{-2}\right)^2\left(-\frac{3u}{2}\right)
\frac{(d-u)(d+3u)}{d(d+2u)}
\frac{\Gamma(0;d)^2}{\Gamma(-u;d)\Gamma(u;d)},
\qquad
\Gamma(t;d)=\frac{(d+t)^2}{(d+t)^2-1}.
\]

The rational simplification and Laurent expansion were obtained by exact arithmetic with `uv run --with sympy python`. This is a test of the newly proposed contact replacement, not a repeat of the earlier moving-pole calculations.

For clarity, even the nested integral of the centered term \(\delta^{-2}\) is not generally zero: the outer contour encloses both the contact divisor and the original profile pole. In this example its value against \(\mathcal R(\zeta_1)\mathcal R(\zeta_2)\) is \(9/16\), where \(\mathcal R(\zeta)=(\zeta-1)(\zeta+3)/(\zeta(\zeta+2))\). Retaining only the derivative residue at the contact discards the other pole.

## Operator-square contact

The pure-creation operator-square contribution in the combined Jack/Ext calculation is a different object. Dividing its two-step matrix element by two one-ribbon kernels gives the cocycle \(\Gamma(ru)/(\Gamma(au)\Gamma(bu))\), with no extra \(\Gamma(0)\). Its common-background interaction is therefore

\[
\boxed{
I_{C^2}(d;u)=\frac{\Gamma(0;d)}{\Gamma(-bu;d)\Gamma(bu;d)}.
}
\tag{9}
\]

Its simple contacts are required: two creation-current steps can have a final shape of Maya distance one.

Their coefficients can be identified for every final ribbon. Let the final move be \(p\to p+S\), and let \(n_k\) be the original occupation of \(p+k\), \(1\le k<S\). If that position is empty, the unique path through it moves the same particle twice. If it is occupied, the unique path first moves that particle to \(p+S\), then fills the newly vacated position from \(p\). The simple contact contributions relative to the final one-ribbon kernel \(K_S\) are respectively

\[
-\frac{S}{k(S-k)}K_S,
\qquad
+\frac{S}{k(S-k)}K_S.
\]

Thus their sum is

\[
\boxed{
K_S\,S\sum_{k=1}^{S-1}\frac{2n_k-1}{k(S-k)}.
}
\tag{10}
\]

To check the factors directly, \(\Gamma(0;d)\) has residues \(\mp LM/(L+M)\) at \(d=-L,M\), and

\[
\left.\frac{c_Lc_M}{\Gamma(-bu;d)\Gamma(bu;d)}\right|_{d=-L\text{ or }M}
=\frac{(L+M)^2}{L^2M^2}c_{L+M}.
\]

The profile products concatenate to \(g_{L+M}\). These identities give (10). The two ribbon heights add to the final height when the intermediate position is empty, and to one less when it is occupied. With the first-response convention \(K=-\overline H C\), this is exactly the signed two-step creation-current coefficient.

In the minimal vacuum case above, the two contacts of (9) give

\[
\boxed{
-2K_{\varnothing,(2)}+2K_{\varnothing,(1,1)}
=\frac{9u^2(u^2-4)}{4u^2-1}
=\frac94u^2-\frac{135}{16}+O(u^{-2}).
}
\tag{11}
\]

This agrees with the unrestricted \(I_{C^2}\) nested contour and is expected to be nonzero. It is not a counterexample to the operator-square identity.

The valid slope, matching and cocycle identities remain available for the remaining same-edge calculation. The combined operator method must also include the first derivative of its dressing, normalization, and Jack-basis connection described in [the Jack note](jack-connection.md). Neither (9) nor (11) alone evaluates that complete response. The completed equal-partition and distinct-edge results are unaffected by the contact issue isolated here.
