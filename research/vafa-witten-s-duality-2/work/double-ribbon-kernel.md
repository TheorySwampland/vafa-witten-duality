# Double-ribbon kernel and contact contour

Date: 2026-11-15. Status: new exact kernel reduction, awaiting independent review. This note treats the rank-three second derivative with one Maya transfer on each color edge.

## Result

The complete rank-three two-edge contribution has an exact iterated profile-contour representation over one NO background. It includes sequential moves that reuse the newly created particle or fill the newly vacated position. The interaction factor is an elementary rational function independent of the background partition.

Let \(\lambda\to\mu\) move the occupied Maya position \(p\) to \(p+L\), and let \(\mu\to\nu\) move \(q\) to \(q+M\), with \(L,M>0\). Put \(d=p-q\) and

\[
\Gamma_{L,M}(t;d)
=\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)}.
\tag{1}
\]

Using the normalized single-ribbon kernels \(K_{a,b}\) of [the ribbon note](ribbon-trace.md), the exact localization term obeys

\[
\boxed{
\frac{\ddot W_{\lambda,\mu,\nu}}{D_\lambda(3u)}
=2K_{1,2}(\lambda,\mu;u)K_{2,1}(\mu,\nu;u)
\frac{\Gamma(u;d)\Gamma(3u;d)}{\Gamma(2u;d)^2}.
}
\tag{2}
\]

The dot denotes the shape derivative at \(\beta=-1\), as in that note. Formula (2) is valid also for moves sharing an endpoint; its displayed factors at nonzero multiples of generic \(u\) are finite.

## Ext cocycle

The generalized-hook polynomial satisfies the background-independent identity

\[
\boxed{
\frac{N_{\nu\lambda}(t)N_{\mu\mu}(t)}
{N_{\mu\lambda}(t)N_{\nu\mu}(t)}
=\Gamma_{L,M}(t;d).
}
\tag{3}
\]

To prove it, use the finite-Maya formula for changing the first argument of \(N\) by the second move \(q\to q+M\). Its dependence on the occupied positions \(y\) of the second argument is the product

\[
\prod_y\frac{t-q+y}{t-q-M+y};
\]

the remaining factor depends only on the changed first argument. Replacing the second argument \(\lambda\) by \(\mu\) removes \(y=p\) and inserts \(y=p+L\). Taking the ratio therefore gives

\[
\frac{N_{\nu\mu}/N_{\mu\mu}}{N_{\nu\lambda}/N_{\mu\lambda}}
=\frac{(t+d+L)(t+d-M)}{(t+d+L-M)(t+d)},
\]

which proves (3). This derivation does not require the two moves to have four distinct endpoints.

The direct rank-three two-edge formula from [equation (10) of the ribbon trace](ribbon-trace.md) is

\[
\begin{aligned}
\ddot W_{\lambda,\mu,\nu}
={}&2D_\lambda(u)D_\mu(u)D_\nu(u)\\
&\times\frac{N'_{\mu\lambda}(0)N_{\mu\lambda}(2u)}{N_{\mu\lambda}(u)^2}
\frac{N'_{\nu\mu}(0)N_{\nu\mu}(2u)}{N_{\nu\mu}(u)^2}\\
&\times\frac{N_{\nu\lambda}(u)N_{\nu\lambda}(3u)}{N_{\nu\lambda}(2u)^2}.
\end{aligned}
\]

Divide this by the product of the two single-ribbon kernels. The diagonal factors combine to \(N_{\mu\mu}(u)N_{\mu\mu}(3u)/N_{\mu\mu}(2u)^2\); the remaining factors combine to (3) at \(u,2u,3u\). This proves (2).

## Profile update

Set

\[
P_{L,\lambda}(z)=\prod_{j=0}^{L-1}Y_\lambda(z-j),
\]

and define the two single-ribbon integrands

\[
g_{L,\lambda}^{a,b}(z;u)
=\frac{P_{L,\lambda}(z-bu)P_{L,\lambda}(z+3u)}
{P_{L,\lambda}(z)P_{L,\lambda}(z+au)},
\qquad a+b=3.
\tag{4}
\]

The prefactor of its residue sum is

\[
c_L^{a,b}(u)=\frac{1-L^2/(b^2u^2)}{L^2}.
\]

For the first move \(p\to p+L\), the occupation-product expression for \(Y\) gives

\[
\frac{Y_\mu(z)}{Y_\lambda(z)}
=\frac{(z+p+L)(z+p-1)}{(z+p+L-1)(z+p)}.
\]

Multiplying over \(M\) successive profile arguments telescopes to

\[
\frac{P_{M,\mu}(z)}{P_{M,\lambda}(z)}
=\frac{(z+p+L)(z+p-M)}{(z+p+L-M)(z+p)}.
\tag{5}
\]

After taking the first residue at \(z_1=-p\), put \(d=z_2-z_1\). Equation (5) says

\[
\frac{P_{M,\mu}(z_2+t)}{P_{M,\lambda}(z_2+t)}
=\Gamma_{L,M}(t;d)^{-1}.
\]

Hence the update of the second single-ribbon integrand is

\[
\frac{g_{M,\mu}^{2,1}(z_2;u)}{g_{M,\lambda}^{2,1}(z_2;u)}
=\frac{\Gamma(0;d)\Gamma(2u;d)}
{\Gamma(-u;d)\Gamma(3u;d)}.
\]

Combining this with (2) leaves the interaction

\[
\boxed{
I_{L,M}(d;u)=
\frac{\Gamma(0;d)\Gamma(u;d)}
{\Gamma(-u;d)\Gamma(2u;d)}.
}
\tag{6}
\]

## Exact iterated integral

For a fixed background and ribbon lengths, summing (2) over every legal ordered pair of moves gives

\[
\boxed{
\begin{aligned}
\mathcal T_{L,M}(\lambda;u)
={}&2c_L^{1,2}(u)c_M^{2,1}(u)\\
&\times\frac1{(2\pi i)^2}
\oint_{C_1}dz_1\oint_{C_2}dz_2\,
g_{L,\lambda}^{1,2}(z_1;u)
g_{M,\lambda}^{2,1}(z_2;u)
I_{L,M}(z_2-z_1;u).
\end{aligned}
}
\tag{7}
\]

Here \(C_2\) surrounds \(C_1\). A precise coefficientwise prescription is to choose fixed \(0<\rho_1<\rho_2\) with \(\rho_1+\rho_2<1/2\), take circles of radii \(\rho_i|u|\), and take \(|u|\) sufficiently large compared with the fixed partition sizes and \(L,M\). Small fixed translations of the circle centers used for the centered convention below do not change the prescription.

First regard \(z_2\) as lying on \(C_2\) and take the \(z_1\)-residues. The contact poles \(z_1=z_2-M\) and \(z_1=z_2+L\) lie outside \(C_1\), as do every nonzero-\(u\)-shifted interaction pole. Thus the only enclosed poles are the simple zeros of \(P_{L,\lambda}\), namely the legal first moves. After a first residue, the profile update turns the second factor exactly into \(g_{M,\mu}^{2,1}\), multiplied by the nonzero-shift cocycle in (2). Its shifted poles are outside \(C_2\). The remaining enclosed poles are precisely the legal second moves in \(\mu\). This proves (7).

At each fixed total instanton degree, the two contours can be chosen simultaneously for all backgrounds and lengths occurring in that coefficient. The total degree of the chain is

\[
|\lambda|+|\mu|+|\nu|=3|\lambda|+2L+M.
\]

Thus the normalized generating contribution uses the NO background parameter \(Q=q^3\) and the additional factor \(q^{2L+M}\).

## Contact term

The factor \(\Gamma(0;d)\) in (6) implements the changes in which second moves are legal. It must remain inside the contour integrand rather than be evaluated separately at a singular move.

| Position relation | Effect after the first move | Factor in \(\Gamma(0;d)\) |
| --- | --- | --- |
| \(q=p\) | The old particle was removed; this second move is forbidden | Zero at \(d=0\) |
| \(q+M=p+L\) | Its target is newly occupied; this second move is forbidden | Zero at \(d=M-L\) |
| \(q=p+L\) | The newly created particle can move again | Pole at \(d=-L\) |
| \(q+M=p\) | The newly vacated position can be filled | Pole at \(d=M\) |

The two poles correspond to \(z_2=z_1-L\) and \(z_2=z_1+M\), both inside the outer contour. If a zero and pole coincide with other profile factors, the exact rational identity (5) performs the cancellation before residues are taken. No isolated factor \(\Gamma(0)\) is assigned a finite value at a contact. This prescription also covers repeated movement of the same particle and all resulting one-transfer final shapes.

More explicitly, let \(n_q\in\{0,1\}\) be the Maya occupancy. The exponent of \(P_{M,\lambda}\) at \(z=-q\) is \(n_q-n_{q+M}\). The first move changes that exponent by

\[
-\delta_{q,p}+\delta_{q,p+L}
+\delta_{q,p-M}-\delta_{q,p+L-M}.
\]

This is precisely the divisor of (5). Therefore each created contact contributes if and only if the updated occupancy makes it legal; an illegal contact cancels against an existing profile pole. This argument covers coincident positions without a genericity assumption. For example, when \(L=M\), the two negative changes at \(q=p\) coincide, changing the old exponent \(+1\) to \(-1\), so the forbidden move creates a zero of the integrand rather than a spurious residue.

## Centered interaction

Use the centered substitutions

\[
z_1=\frac{L+1}{2}+u\zeta_1,
\qquad
z_2=\frac{M+1}{2}+u\zeta_2,
\qquad \delta=\zeta_2-\zeta_1.
\]

Then the cocycle is exactly

\[
\Gamma(cu;d)=
\frac{u^2(c+\delta)^2-(L-M)^2/4}
{u^2(c+\delta)^2-(L+M)^2/4}.
\tag{8}
\]

Consequently

\[
\boxed{
I_{L,M}(d;u)
=1+\frac{LM}{u^2}\,\mathcal H(\delta)+O(u^{-4}),
}
\tag{9}
\]

\[
\mathcal H(\delta)
=\frac1{\delta^2}+\frac1{(\delta+1)^2}
-\frac1{(\delta-1)^2}-\frac1{(\delta+2)^2}.
\tag{10}
\]

The nested contours keep \(\delta\) away from zero on their boundaries and from every nonzero shift in (10), so the expansion is uniform at fixed lengths. The diagonal contact remains encoded in the ordered contour integral of \(\delta^{-2}\); it must not be discarded because the two spectral variables are distinct on the contours.

Equations (7)–(10) reduce this whole two-edge sector to two profile insertions over one background, plus a universal contact interaction. The [two-edge response](two-edge-response.md) uses this input and the evaluated profile cumulants from [the classical-profile note](classical-profile.md) to sum the complete connected contribution and prove its positive convergence radius. The one-edge two-transfer sector and the other shape-derivative terms are different contributions.
