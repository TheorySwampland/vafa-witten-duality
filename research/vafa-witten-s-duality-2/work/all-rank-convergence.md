# Finite-part convergence at every fixed rank

Date: 2026-11-15. Status: general-rank block derivation and completed cusp-convergence argument, awaiting independent review. The result concerns the arithmetic-framing connected finite part. It asserts neither uniformity in the rank nor modular continuation.

## Theorem

Fix an integer \(r\ge2\), use adjoint mass one and arithmetic framing \(a_i=i\), and put \(u=s^{-1}\), \(\delta=\beta+1\). Then

\[
R_r(q)=-\frac12\operatorname{CT}_{u=\infty}
\left.\partial_\delta^2
\log Z_r(q;u^{-1},(-1+\delta)u^{-1})\right|_{\delta=0}
\tag{1}
\]

has a positive convergence radius in \(q\). There are constants \(C_r,A_r>0\) such that

\[
|[q^n]R_r(q)|\le C_r A_r^n.
\tag{2}
\]

Consequently the finite-part universal functions

\[
\overline B_r(q)=P(q^r)e^{R_r(q)},\qquad
J_r(q)=P(q^r)^{-1}e^{-R_r(q)}
\tag{3}
\]

are holomorphic near zero, with constant term one. Primality is not needed for this local analytic assertion. The normalization (3) is the all-rank identity of [the toric free-energy note](toric-free-energy.md).

The proof below derives the generic block products for arbitrary sizes. It then applies the previously proved Heisenberg pushforward and ordered-chain bound to those products. No rank-three formula is extrapolated without its general block cancellation.

## General cross-color rectangle

For a scalar Ext polynomial \(N(t)\), one cross-color pair of difference \(d>0\) contributes

\[
\Pi_d(N)=
\frac{N((d-1)u)N((d+1)u-\delta)}
{N(du)N(du-\delta)}.
\]

For two consecutive blocks of sizes \(a,b>0\), \(a+b=r\), define their full cross factor

\[
\mathscr C_{ab}(N)
=\prod_{i=0}^{a-1}\prod_{j=a}^{r-1}\Pi_{j-i}(N).
\]

Telescoping first in \(j\), then in \(i\), proves

\[
\boxed{
\mathscr C_{ab}(N)
=\frac{\prod_{j=0}^{a-1}N(ju)}{\prod_{j=b}^{r-1}N(ju)}
\frac{\prod_{j=b+1}^{r}N(ju-\delta)}{\prod_{j=1}^{a}N(ju-\delta)}.
}
\tag{4}
\]

After coincident factors cancel, its only mass-zero factor is \(N(0)\), with exponent one. At the self-dual point,

\[
\mathscr C_{ab}(N)|_{\delta=0}
=\frac{N(0)N(ru)}{N(au)N(bu)}.
\tag{5}
\]

The equal-partition block of size \(k\) is, at generic shape,

\[
G_{k,\lambda}
=D_\lambda(-ku)
\prod_{j=1}^{k-1}\frac{D_\lambda(-ju)}{D_\lambda(ju)},
\qquad
D_\lambda(t)=\frac{N_{\lambda\lambda}^{(\delta)}(t)}
{N_{\lambda\lambda}^{(\delta)}(0)}.
\tag{6}
\]

This is the all-rank color factorization already proved in [the diagonal kernel](diagonal-kernel.md). In particular \(G_{k,\lambda}(0)=D_\lambda(ku)\). Equations (4) and (6) give the complete two-block weight

\[
W_{\lambda^a\mu^b}
=G_{a,\lambda}G_{b,\mu}\mathscr C_{ab}(N_{\mu\lambda}).
\tag{7}
\]

## Exact regular dressing for arbitrary skew size

Let \(\lambda\subseteq\mu\), and write the anisotropic contents of \(\mu\setminus\lambda\) as \(c_1,\ldots,c_S\). Put \(\alpha=1-\delta\) and

\[
I_\delta(t)=\frac{(t-\alpha)(t+1)}{t(t+\delta)},\qquad
a_z(t)=-Y_\lambda^{(\delta)}(z-\delta-t).
\]

The all-size Ext-character identities of [the shuffle transition](shuffle-transition.md) are independent of rank:

\[
A(t):=\frac{N_{\mu\lambda}(t)}{N_{\lambda\lambda}(t)}
=\prod_{i=1}^{S}a_{c_i}(t),
\]

\[
\frac{N_{\mu\mu}(t)}{N_{\lambda\lambda}(t)}
=(-1)^S A(t)A(-\delta-t)
\prod_{i,j=1}^{S}I_\delta(t+c_i-c_j).
\tag{8}
\]

Define the scalar product functional \(\mathscr C_{ab}^*(A)=\mathscr C_{ab}(A)/A(0)\), so every mass in \(\mathscr C_{ab}^*\) is nonzero. The physical regular matrix is

\[
H^{ab}_{\lambda\mu}
=\frac{N_{\mu\mu}(0)}{N_{\mu\lambda}(0)}W_{\lambda^a\mu^b}.
\]

Set

\[
\begin{aligned}
h_{ab,\lambda}(z)={}&
-a_z(-bu)a_z(bu-\delta)\,
\mathscr C_{ab}^*(a_z)\\
&\times\prod_{j=1}^{b-1}
\frac{a_z(-ju)a_z(ju-\delta)}
{a_z(ju)a_z(-ju-\delta)},
\qquad
\mathscr R_{ab,\lambda}^{(\delta)}(z)
=\frac{h_{ab,\lambda}(z)}{Y_\lambda^{(\delta)}(z)}.
\end{aligned}
\tag{9}
\]

These are scalar profile products; no entrywise Ext quotient is treated as an operator inverse. The mass-zero factor in (4) has canceled before (9) is formed. Define also

\[
k_b(\delta,u)=I_\delta(-bu)
\prod_{j=1}^{b-1}\frac{I_\delta(-ju)}{I_\delta(ju)},
\]

\[
P_b(\delta,d;u)
=I_\delta(-bu+d)I_\delta(-bu-d)
\prod_{j=1}^{b-1}
\frac{I_\delta(-ju+d)I_\delta(-ju-d)}
{I_\delta(ju+d)I_\delta(ju-d)}.
\tag{10}
\]

Substitution of (8) into (7) and (6) gives the exact factorization

\[
\boxed{
\frac{H^{ab}_{\lambda\mu}}{G_{r,\lambda}}
=k_b^S\prod_{i=1}^{S}h_{ab,\lambda}(c_i)
\prod_{i<j}P_b(\delta,c_i-c_j;u).
}
\tag{11}
\]

For clarity, the cancellation before applying (8) is

\[
\frac{H^{ab}_{\lambda\mu}}{G_{r,\lambda}}
=R(-bu)\prod_{j=1}^{b-1}\frac{R(-ju)}{R(ju)}\,
\mathscr C_{ab}^*(A),
\qquad R(t)=\frac{N_{\mu\mu}(t)}{N_{\lambda\lambda}(t)}.
\]

At \(\delta=0\), all internal reflections cancel and (9) reduces to the four-profile ratio

\[
\mathscr R_{ab,\lambda}^{(0)}(z)
=\frac{Y_\lambda(z+bu)Y_\lambda(z-ru)}
{Y_\lambda(z)Y_\lambda(z-au)}.
\tag{12}
\]

Thus the more numerous generic-shape factors do not introduce extra unshifted singularities.

## All-size ordered current

Neguţ's Heisenberg pushforward, with the full normalization proved in the shuffle note, now gives

\[
\boxed{
\begin{aligned}
\frac1{G_{r,\lambda}}
\sum_{\mu\supseteq\lambda,\,|\mu|-|\lambda|=S}
H^{ab}_{\lambda\mu}\left(\frac{p_S}{S}\right)_{\mu\lambda}
={}&\frac{k_b^S}{S}\oint_{\rm ord}
\frac{\prod_{i=1}^{S}\mathscr R_{ab,\lambda}^{(\delta)}(z_i)}
{\prod_{i=1}^{S-1}(z_i-z_{i+1}+\delta)}\\
&\times\prod_{i<j}\frac{P_b(\delta,z_i-z_j;u)}{I_\delta(z_i-z_j)}
\prod_i\frac{dz_i}{2\pi i}.
\end{aligned}
}
\tag{13}
\]

The ordering is descending in the endpoint radii. It includes all generic Jack skew shapes and their activated contacts. The Heisenberg generator and its \(1/S\) factor are independent of the color-block sizes.

At fixed background degree and fixed \(S\), the original ordered contours deform to separated circles \(z_i=u\zeta_i\) that enclose every bounded geometric/contact shift and exclude the finite nonzero masses \(j\in\{1,\ldots,r\}\). On those contours,

\[
k_b^S=1+O(u^{-2}),\qquad
\frac{P_b(\delta,u(\zeta_i-\zeta_j);u)}
{I_\delta(u(\zeta_i-\zeta_j))}=1+O(u^{-2}).
\tag{14}
\]

Their first shape derivatives also have no \(u^{-1}\) term. The \(S\) differentials and \(S-1\) chain factors leave overall order \(u\), for every \(S\). Hence the direct finite part needs only the first profile jet and one differentiated chain edge.

## Complete first profile jet

The general-rank base measure is the rank-one Ext vertex of mass \(-ru\). After transport to the fixed Hall space it is

\[
\exp\left(\frac{ru-\delta}{\sqrt\alpha}C\right)
\exp\left(-\frac{ru}{\sqrt\alpha}A\right).
\]

Its coherent scaled Lax symbol is

\[
\sigma_r(w)=-r\sum_{n>0}\frac{w^{-n}-Q^nw^n}{1-Q^n},
\qquad Q=q^r,
\]

with shape correction \(-\delta u^{-1}(D+\eta_Q)\), where
\(\eta_Q(w)=\sum_{n>0}Q^nw^n/(1-Q^n)\). This calculation is identical as an operator identity for arbitrary mass \(r\); its only rank dependence is the displayed coherent symbol.

Define

\[
\ell_r(\kappa)=\operatorname{CT}_w\log(\kappa-\sigma_r(w)),
\quad \mathcal Y_r=e^{\ell_r},
\quad f_\kappa=\log(\kappa-\sigma_r),
\]

\[
A_\kappa=e^{-\Pi_{\ge0}f_\kappa},\qquad
B_\kappa=e^{-\Pi_{<0}f_\kappa},
\]

\[
\mathcal J_r(\kappa)
=\sum_{n>0}n(A_\kappa)_n(B_\kappa)_{-n}
+\operatorname{CT}_w\frac{\eta_Q(w)}{\kappa-\sigma_r(w)}.
\tag{15}
\]

The Wiener–Hopf proof and geometric Fourier bound of [the Lax response](lax-profile-response.md) apply to (15) on any fixed compact spectral set away from zero, after making \(|Q|\) sufficiently small depending on \(r\). Centered thermal contractions begin at \(u^{-2}\), so no additional quantum term enters this first \(u^{-1}\) jet.

The leading symbol of (12) is

\[
\mathcal R_{ab}^{\rm NS}(\zeta;Q)
=\frac{\mathcal Y_r(\zeta+b)\mathcal Y_r(\zeta-r)}
{\mathcal Y_r(\zeta)\mathcal Y_r(\zeta-a)}.
\]

Differentiating the finite product (9), including every explicit \(-\delta\) argument, gives

\[
\boxed{
\begin{aligned}
\Xi_{ab}^{(r)}(\zeta)={}&
\mathcal J_r(\zeta+b)+\mathcal J_r(\zeta-r)
-\mathcal J_r(\zeta)-\mathcal J_r(\zeta-a)\\
&+\sum_{j=a}^{r-1}\ell_r'(\zeta-j)
-\sum_{j=1}^{b}\ell_r'(\zeta+j).
\end{aligned}
}
\tag{16}
\]

For example, before cancellation the argument derivative in (9) is

\[
-\ell_r'(\zeta+b)
+\sum_{j=1}^{b-1}\bigl[\ell_r'(\zeta-j)-\ell_r'(\zeta+j)\bigr]
-\sum_{j=1}^{a-1}\ell_r'(\zeta-j)
+\sum_{j=b}^{r-1}\ell_r'(\zeta-j),
\]

which is exactly the second line of (16). This verifies the general mass-reflection allocation rather than assuming the rank-three insertion unchanged.

The reflection factor of \(G_r\) has derivative \(-2u\sum_{j=1}^{r-1}S_j\). Combining it with the normalization first gives the connected hook/profile insertion. Let

\[
\mathcal D_<^{ab,\rm NS}(\zeta)
=\sum_{j=1}^{r-1}\mathcal D_j^{ab}(-\zeta),\qquad
\chi_{ab}^{(r)}=\Xi_{ab}^{(r)}-2\mathcal D_<^{ab,\rm NS}.
\tag{17}
\]

Here \(\mathcal D_j^{ab}\) is the explicit thermal covariance of [the shifted-current calculation](shift-current-response.md), with NO mass \(r\), shifts \((-b,r,0,a)\), and the all-rank hook symbol \(G_j\) of the diagonal response. It is a finite sum of the same uniformly holomorphic contour kernels. The leading covariance is \(O(u^{-2})\); multiplying it by the deterministic pair correction in (14) gives no Laurent constant. This is why the pair factors may be omitted only after the connected normalization.

## Complete same-edge bound

Put \(f_{ab}=\log(1-x\mathcal R_{ab}^{\rm NS})\). The [uniform ordered-chain theorem](chain-response.md) sums (13) after its justified first-jet extraction, giving

\[
\mathfrak R_{ab}^{\rm reg}(x,Q)
=-\operatorname{Res}\chi_{ab}^{(r)}f_{ab}
-\frac12\operatorname{Res}\operatorname{Res}
\frac{f_{ab}(\zeta_1)f_{ab}(\zeta_2)}{(\zeta_1-\zeta_2)^2}.
\tag{18}
\]

The pure-creation second derivative is rank independent. At the self-dual point, (5) gives the following cocycle for \(a+b=r\):

\[
\frac{(H_0)_{\lambda\nu}(H_0)_{\mu\mu}}
{(H_0)_{\lambda\mu}(H_0)_{\mu\nu}}
=\frac{\Gamma(ru)}{\Gamma(au)\Gamma(bu)}.
\]

Indeed, \((H_0)_{\lambda\mu}=D_\lambda(au)D_\mu(bu)(V_r)_{\mu\lambda}/[(V_a)_{\mu\lambda}(V_b)_{\mu\lambda}]\). The diagonal block factors and the fixed-point norm factors cancel in the displayed ratio, leaving exactly the three Ext cocycles. Replacing the second ribbon profile by the original background then gives the contact-inclusive common-background interaction

\[
\frac{\Gamma(0)}{\Gamma(-bu)\Gamma(bu)},\qquad
\Gamma(t)=\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)}.
\]

Thus the complete same-edge response is

\[
\boxed{
\begin{aligned}
\mathfrak R_{ab}(x,Q)
={}&-\operatorname{Res}\chi_{ab}^{(r)}f_{ab}\\
&-\frac12\operatorname{Res}_{\zeta_1}\operatorname{Res}_{\zeta_2}
\left[\mathcal C_{ab,ab}^{\rm NS}
+\frac2{\Delta^2}-\frac1{(\Delta-b)^2}-\frac1{(\Delta+b)^2}\right]
f_{ab}(\zeta_1)f_{ab}(\zeta_2),\quad \Delta=\zeta_1-\zeta_2.
\end{aligned}
}
\tag{19}
\]

The double contours retain their original ordering. The covariance \(\mathcal C\) is the evaluated NO mass-\(r\) kernel. All terms proportional to an undifferentiated first current have zero Laurent constant by its self-dual odd parity, in either the physical or Hall gauge.

For fixed \(r\), the finite set of profiles and jets in (16)–(19) is holomorphic on fixed endpoint annuli for sufficiently small \(Q\). Choose \(|x|\) so \(|x\mathcal R|<1\) uniformly. The Hardy resummation gives a common bidisk and a bound \(C A^S B^N\), uniformly in the external size \(S\) and background degree \(N\). There are only \(r-1\) choices of \((a,b)\), so their disks can be intersected without losing positivity.

## Two distinct edges

Let \(a,b,c>0\), \(a+b+c=r\), and consider \(\lambda^a\mu^b\nu^c\), with both skew changes ribbons. The cross rectangle between the first and last blocks has gap \(b\), and its generic product is

\[
\mathscr C_{a,c}^{[b]}(N)
=\frac{\prod_{j=b}^{a+b-1}N(ju)}{\prod_{j=b+c}^{r-1}N(ju)}
\frac{\prod_{j=b+c+1}^{r}N(ju-\delta)}{\prod_{j=b+1}^{a+b}N(ju-\delta)}.
\tag{20}
\]

Applying it to the exact two-ribbon Ext cocycle gives, on the self-dual slice,

\[
\mathscr C_{a,c}^{[b]}(\Gamma)
=\frac{\Gamma(bu)\Gamma(ru)}
{\Gamma((a+b)u)\Gamma((b+c)u)}.
\]

After replacing the second profile by the original background, the complete interaction reduces to

\[
\boxed{
I_{a,b,c}=\frac{\Gamma(0)\Gamma(bu)}
{\Gamma(-cu)\Gamma((b+c)u)}.
}
\tag{21}
\]

In centered scaled variables it is \(1+LMu^{-2}H_{b,c}+O(u^{-4})\), where

\[
H_{b,c}(\Delta)
=\frac1{\Delta^2}+\frac1{(\Delta+b)^2}
-\frac1{(\Delta-c)^2}-\frac1{(\Delta+b+c)^2}.
\tag{22}
\]

The [general cross-edge calculation](all-rank-cross-edge.md) derives these cancellations and the contact prescription explicitly. Including the mixed connected subtraction, its response is

\[
\boxed{
\mathfrak R_{a,b,c}^{\rm cross}(q)
=-\operatorname{Res}_{\zeta_1}\operatorname{Res}_{\zeta_2}
\bigl(\mathcal C_{12}^{(r)}+H_{b,c}(\zeta_2-\zeta_1)\bigr)
\log(1-q^{b+c}\mathcal R_{a,b+c})
\log(1-q^c\mathcal R_{a+b,c}).
}
\tag{23}
\]

This uses the original profile convention for both ratios and the original ascending cross-edge contours. Every nonzero shifted pole in (22) is bounded away from zero, since \(b,c\) are positive integers. The evaluated covariance and the logarithms therefore converge normally for small \(q\). There are finitely many such triples at fixed \(r\).

## Exhaustive connected assembly

The all-rank [Maya-defect reduction](self-dual-defect.md) shows that only equal partitions, one changed color edge, or two changed color edges contribute to the second shape derivative. The one-edge operator formula includes the distance-two and disconnected skew configurations; the distinct-edge term includes both ribbon changes and all their consecutive contacts.

The complete connected equal-partition response is already

\[
R_{r,0}=-2\operatorname{CT}_{u=\infty}
u^2\operatorname{Cov}_{ru,Q}(S_<,S_<+S_r),
\quad S_<=\sum_{j=1}^{r-1}S_j.
\]

Its all-rank hook-symbol expression is a finite thermal double contour and is holomorphic for small \(Q\), by the same bound as in the diagonal response. Hence

\[
\boxed{
R_r(q)=R_{r,0}(q)
+\sum_{a=1}^{r-1}\mathfrak R_{a,r-a}(q^{r-a},q^r)
+\sum_{\substack{a,b,c>0\\a+b+c=r}}
\mathfrak R_{a,b,c}^{\rm cross}(q).
}
\tag{24}
\]

The second sum runs over each ordered pair of changed color edges exactly once. To check connected allocation, expand \(Z_r/Z_{D0}\) to order \(\delta^2\). Each one-edge logarithm supplies its own square subtraction; each distinct-edge term supplies the mixed subtraction \(F_eF_{e'}\); the equal-partition logarithm supplies its self-subtraction. No other defect pattern is possible at this order.

All sums in (24) are finite for fixed \(r\). Equations (19), (23), and the equal-partition contour are holomorphic on a common positive disk after \(Q=q^r\) and the indicated external substitutions. This proves (1), and Cauchy's estimate gives (2). Exponentiation proves (3).

## Scope

The proof establishes ordinary cusp convergence of the arithmetic-framing finite-part function at every fixed rank. Its constants may depend on \(r\), and it does not give uniform convergence of the full equivariant partition function near the nonequivariant point. No theta evaluation, global meromorphic continuation, general-prime modular identity, or horizontal/twisted comparison is inferred from this local bound.
