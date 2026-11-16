# Dispersive determinant

Date: 2026-11-15. Status: exact determinant reformulation of the complete regular response, awaiting independent review. This preserves the coherent, reflection and explicit argument-shift terms. It does not evaluate the full rank-three quadratic identity.

## Result

The complete insertion \(\chi_{ab}\) in [the rank-three convergence theorem](rank-three-convergence.md) is a spectral logarithmic derivative of an explicitly modified strong Szegő determinant, multiplied by the required classical-profile shift factor. A second completion of the quadratic form gives a single normalized scalar Toeplitz determinant for the whole regular block, including its Cauchy contact. These identities concern the full insertion, rather than its intrinsic dispersion component alone.

There are two different contour variables below: the auxiliary Lax variable \(w\), and the physical endpoint variable \(\zeta\). Every Toeplitz operator is defined on a chosen admissible circle, rescaled to the unit circle. This qualification is essential: the raw Lax symbol is given on \(1<|w|<|Q|^{-1}\), and its unrescaled coefficients do not define the required bounded symbol on \(|w|=1\).

## Szegő differential

For a zero-winding, nonvanishing analytic symbol \(F=e^f\) on an annulus, define

\[
S_w(f)=\sum_{n>0}n f_n f_{-n},\qquad
B_w(f,g)=\sum_{n>0}n(f_n g_{-n}+g_n f_{-n}).
\tag{1}
\]

Thus \(S(f+g)=S(f)+B(f,g)+S(g)\). If \(T_\rho\) is the Toeplitz operator of the symbol restricted to \(|w|=\rho\), the scalar strong Szegő identity is

\[
E_w(F):=\det\bigl(T_\rho(F)T_\rho(F^{-1})\bigr)
=\exp S_w(f).
\tag{2}
\]

Analyticity on an annulus is stronger than the hypotheses in [Basor–Widom, equations (1) and (4)](https://arxiv.org/html/math/9909010). The operator product in (2) differs from the identity by a trace-class operator. Rescaling multiplies \(f_n\) by \(\rho^n\), so the expression on the right is unchanged within one annulus of the chosen logarithm. Additive constants in \(f\) also have no effect.

Use the intrinsic symbol of [the one-box Lax response](one-box-lax-response.md):

\[
\sigma_Q(w)=-3\sum_{n>0}\frac{w^{-n}-Q^n w^n}{1-Q^n},\qquad
\eta_Q(w)=\sum_{n>0}\frac{Q^n w^n}{1-Q^n},
\]

\[
F_\kappa=\kappa-\sigma_Q,\quad f_\kappa=\log F_\kappa,
\quad \ell(\kappa)=\operatorname{CT}_w f_\kappa,
\quad \mathcal Y(\kappa)=e^{\ell(\kappa)}.
\tag{3}
\]

Choose the auxiliary annulus and \(|Q|\) so that \(|\sigma_Q|<|\kappa|\) uniformly on the compact spectral contours under consideration. The logarithm means \(\log\kappa+\log(1-\sigma_Q/\kappa)\); only its nonconstant modes enter (2).

The intrinsic dispersive term in the first profile jet is

\[
\mathcal J_{\mathrm{disp}}(\kappa)
=-\operatorname{CT}_w\frac{D_w\Pi_{>0}f_\kappa}{F_\kappa}
=-\frac12\partial_\kappa\log E_w(F_\kappa),
\qquad D_w=w\partial_w.
\tag{4}
\]

Here the first equality is the Wiener–Hopf formula in [the Lax-profile response](lax-profile-response.md), with the negative dispersion used in the intrinsic convention. To prove the second equality directly, differentiate (1). Its two terms agree because

\[
\operatorname{CT}_w\frac{D_w f_\kappa}{F_\kappa}
=-\operatorname{CT}_w D_w(F_\kappa^{-1})=0.
\]

Their common value is \(\operatorname{CT}(D\Pi_{>0}f_\kappa)/F_\kappa\). This proves the sign and factor \(1/2\) in (4), without an asymptotic approximation.

## Complete insertion

The coherent term has the primitive

\[
M_\kappa=\operatorname{CT}_w\eta_Q(w)f_\kappa(w),\qquad
\mathcal J(\kappa)=\partial_\kappa\left[-\frac12S_w(f_\kappa)+M_\kappa\right].
\tag{5}
\]

To keep the reflection sign explicit, temporarily use the small-annulus convention

\[
T(z)=3D_z\log\theta_Q(z),\quad
K_Q(v/z)=\sum_{n>0}\frac{n}{1-Q^n}\left[(v/z)^n+Q^n(z/v)^n\right],
\]

\[
G_j(z)=-\operatorname{CT}_v\log\left(1-\frac{T(z)+T(v)}j\right),
\quad G_\Sigma=G_1+G_2.
\tag{6}
\]

These are the functions in [the diagonal response](diagonal-response.md). Define

\[
H_\kappa=\operatorname{CT}_{z,v}
K_Q(v/z)G_\Sigma(z)\log(\kappa-T(v)).
\tag{7}
\]

For \(a+b=3\), let

\[
(\kappa_1,\kappa_2,\kappa_3,\kappa_4)
=(\zeta+b,\zeta-3,\zeta,\zeta-a),\qquad
(\varepsilon_1,\varepsilon_2,\varepsilon_3,\varepsilon_4)=(1,1,-1,-1).
\tag{8}
\]

The reflected covariance in the physical insertion satisfies

\[
\mathcal D_<^{\mathrm{NS}}(\zeta)
=-\sum_i\varepsilon_i\partial_{\kappa_i}H_{\kappa_i}.
\tag{9}
\]

Indeed, substituting \(\xi=-\zeta\) in [the shifted-current covariance](shift-current-response.md), equation (4), changes every old spectral argument to \(-\kappa_i\). Its denominator is \(-\kappa_i+T(v)\), giving exactly the minus sign in (9). Since \(\chi=\Xi-2\mathcal D_<^{\mathrm{NS}}\), the primitive added to each profile is \(+2H_\kappa\).

All three terms in this primitive can be combined into one Szegő energy. Write

\[
\widetilde G(w)=G_\Sigma(1/w).
\]

Equivalently, using (3),

\[
\widetilde G(w)=\log 2-\ell(1-\sigma_Q(w))-\ell(2-\sigma_Q(w)),
\]

with the branches fixed by the small-symbol expansion. Define a spectral-parameter-independent function \(g\), with \(g_0=0\), by

\[
g_n=\frac{Q^n}{n(1-Q^n)}+
\frac{2Q^n\widetilde G_n}{1-Q^n},\qquad
g_{-n}=\frac{2\widetilde G_{-n}}{1-Q^n},\qquad n>0.
\tag{10}
\]

The original thermal kernel, after \(z,v\) are inverted, gives

\[
H_\kappa=\sum_{n>0}\frac{n}{1-Q^n}
\left(\widetilde G_{-n}(f_\kappa)_n
+Q^n\widetilde G_n(f_\kappa)_{-n}\right).
\]

Together with \(M_\kappa=\sum_{n>0}Q^n(f_\kappa)_{-n}/(1-Q^n)\), this proves

\[
M_\kappa+2H_\kappa=B_w(f_\kappa,g),
\]

\[
-\frac12S_w(f_\kappa)+M_\kappa+2H_\kappa
=-\frac12S_w(f_\kappa-2g)+2S_w(g).
\tag{11}
\]

Set

\[
\widehat F_\kappa=(\kappa-\sigma_Q)e^{-2g},\qquad
\widehat E(\kappa)=E_w(\widehat F_\kappa).
\tag{12}
\]

The last constant in (11) cancels in the signed four-profile combination. Retaining both explicit argument-shift terms in the one-box formula gives the exact primitive

\[
\boxed{
\begin{aligned}
W_{ab}(\zeta;Q)={}&
\left[
\frac{\widehat E(\zeta+b)\widehat E(\zeta-3)}
{\widehat E(\zeta)\widehat E(\zeta-a)}
\right]^{-1/2}
\frac{\mathcal Y(\zeta-a)}{\mathcal Y(\zeta+b)}\\
&\times
\left[\frac{\mathcal Y(\zeta-2)}{\mathcal Y(\zeta+1)}\right]^{\mathbf 1_{b=2}},
\qquad
\chi_{ab}(\zeta;Q)=\partial_\zeta\log W_{ab}(\zeta;Q).
\end{aligned}
}
\tag{13}
\]

The square root means the exponential of the signed Szegő energies, so no additional branch choice is introduced. The factor in the second line is the explicit \(b=2\) mass-reflection argument shift. It is separate from, and retained alongside, the connected reflection covariance encoded in \(g\).

The thermal multipliers in (10) preserve analyticity on a slightly smaller auxiliary annulus for \(|Q|\) small. Thus (12)–(13) are normally convergent identities on the fixed contours already used for the convergence theorem. At \(Q=0\), \(g\) need not vanish: it has only negative modes. Both \(f_\kappa-2g\) and \(f_\kappa\) then have no positive modes, so their Szegő energies vanish. This distinguishes a vanishing determinant correction from a false assertion that the background symbol itself is zero.

## Endpoint determinant

Keep \(x,Q\) independent and put

\[
R_{ab}(\zeta)=
\frac{\mathcal Y(\zeta+b)\mathcal Y(\zeta-3)}
{\mathcal Y(\zeta)\mathcal Y(\zeta-a)},\qquad
f_{ab}=\log(1-xR_{ab}),\qquad h_{ab}=\log W_{ab}.
\]

Take Laurent projections on the fixed endpoint annulus and define

\[
k_{ab}=(\Pi_{>0}^{\zeta}-\Pi_{<0}^{\zeta})h_{ab},\qquad
\Phi_{ab,x}(\zeta)=(1-xR_{ab}(\zeta))e^{2k_{ab}(\zeta)}.
\tag{14}
\]

The primitive \(h_{ab}\) is single-valued there: the determinants are defined by their energy logarithms, and the explicit \(\mathcal Y\) factors have nonzero spectral shifts. Additive constants in \(h_{ab}\) are immaterial. Direct Laurent multiplication gives

\[
\operatorname{Res}_\zeta f_{ab}\partial_\zeta h_{ab}
=B_\zeta(f_{ab},k_{ab}).
\tag{15}
\]

The descending Cauchy contact in [the chain response](chain-response.md) is \(-S_\zeta(f_{ab})/2\). Therefore the entire regular block has the determinant evaluation

\[
\boxed{
\mathfrak R_{ab}^{\mathrm{reg}}(x,Q)
=-\frac12\log
\frac{E_\zeta(\Phi_{ab,x})}{E_\zeta(\Phi_{ab,0})}.
}
\tag{16}
\]

Indeed,

\[
S_\zeta(f_{ab}+2k_{ab})-S_\zeta(2k_{ab})
=S_\zeta(f_{ab})+2B_\zeta(f_{ab},k_{ab}).
\]

This proves (16) directly from (13) and the complete regular formula, including its contact term. Its logarithm is normalized to zero at \(x=0\). For sufficiently small \(|x|,|Q|\), every symbol in (16) is analytic, nonzero and has winding zero. The result is an actual Fredholm determinant of a product of Toeplitz operators; it is not an entrywise inverse of an Ext matrix.

## Explicit intrinsic kernel

The unmodified intrinsic determinant in (4) also has a concrete discrete integrable kernel. This can be useful before applying the background modification (10). Let

\[
r_\kappa(w)=F_\kappa(w)^{-1},\qquad
C_\kappa(t)=\sum_{m\ge1}(r_\kappa)_{-m}t^m
=\operatorname{CT}_w\frac{tw}{1-tw}\,r_\kappa(w),\qquad x_j=Q^j.
\tag{17}
\]

Choose the auxiliary circle so that \(|t|\rho<1\). On \(\ell^2(\mathbb N_{>0})\) define

\[
\mathsf K_\kappa(j,k)
=3\sqrt{x_jx_k}\,
\frac{C_\kappa(x_j)-C_\kappa(x_k)}{x_j-x_k},
\quad
\mathsf K_\kappa(j,j)=3x_j C'_\kappa(x_j).
\tag{18}
\]

Then

\[
E_w(F_\kappa)=\det(I+\mathsf K_\kappa).
\tag{19}
\]

Here any coherent square-root choice is allowed; the determinant is holomorphic in \(Q\), as is also clear from (2). To derive (19), use

\[
T_\rho(F_\kappa)T_\rho(r_\kappa)
=I-H_\rho(F_\kappa)H_\rho(\widetilde r_\kappa),
\]

where a Hankel matrix has entries \(H_\rho(F)_{ij}=F_{i+j+1}\rho^{i+j+1}\). The positive symbol coefficients are

\[
(F_\kappa)_m=-3\sum_{j\ge1}Q^{jm}\quad(m>0).
\]

Consequently \(H_\rho(F_\kappa)=-AA^{\mathsf T}\), with

\[
A_{ij}=\sqrt{3\rho x_j}(\rho x_j)^i,\qquad i\ge0,\ j\ge1.
\]

Sylvester's determinant identity converts the product into
\(\det(I+A^{\mathsf T}H_\rho(\widetilde r_\kappa)A)\).
Since \(H_\rho(\widetilde r_\kappa)_{ij}=(r_\kappa)_{-i-j-1}\rho^{-i-j-1}\), all powers of \(\rho\) cancel in this matrix. Summing the geometric convolution gives exactly (18). For \(|Q|\rho<1\), \(A\) is Hilbert–Schmidt; the other Hankel factor is bounded, so the resulting kernel is trace class. Formula (18) also has the rank-two displacement relation

\[
(x_j-x_k)\mathsf K_\kappa(j,k)
=3\sqrt{x_jx_k}\bigl(C_\kappa(x_j)-C_\kappa(x_k)\bigr).
\tag{20}
\]

Thus the intrinsic dispersion has an explicit discrete Loewner-kernel determinant, not just an unspecified operator trace. Equations (18)–(20) do not by themselves evaluate the modified determinant (12) or the endpoint determinant (16).

## Spectral-shift cocycle

The theta quasi-periodicity gives

\[
\sigma_Q(Qw)=\sigma_Q(w)+3,\qquad
F_\kappa(Qw)=F_{\kappa-3}(w).
\tag{21}
\]

This is additive spectral monodromy. At fixed \(\kappa\), the symbol is not a meromorphic function on the multiplicative elliptic curve, nor a scalar section with constant multiplicative monodromy. In particular, a finite ordinary prime-form product cannot be substituted for \(F_\kappa\) solely from theta quasi-periodicity: such a product has multiplicative monodromy, whereas \(F_\kappa\) is translated by a nonzero constant.

The zero crossing can nevertheless be treated exactly for the intrinsic symbol. Suppose \(\kappa\) and \(\kappa+3\) belong to compact sets avoiding zero. Choose the same admissible circle \(\rho>1\) and then \(|Q|\) sufficiently small for both spectral parameters. The annulus

\[
\rho<|w|<\rho/|Q|
\]

contains the single pole \(\beta=Q^{-1}\) of \(F_\kappa\), with residue \(3\beta\). Both boundary windings are zero: the outer one is the winding of \(F_{\kappa+3}\) on the original circle. The argument principle therefore gives exactly one zero \(\alpha=\alpha(\kappa,Q)\) in the annulus, counted with multiplicity. In particular, this zero is simple.

Write

\[
\nu_\kappa(w)=
\exp\left(\sum_{n>0}(f_\kappa)_{-n}w^{-n}\right),\qquad
\mathscr S(\kappa)=\frac{E_w(F_{\kappa+3})}{E_w(F_\kappa)}.
\]

Then the exact contour-crossing cocycle is

\[
\boxed{
\mathscr S(\kappa)
=-\frac{3\beta}{(\alpha-\beta)^2F'_\kappa(\alpha)}
\left[\frac{\nu_\kappa(\alpha)}{\nu_\kappa(\beta)}\right]^2.
}
\tag{22}
\]

For a proof remove the crossed zero and pole:

\[
G(w)=F_\kappa(w)\frac{w-\beta}{w-\alpha}.
\]

This function has an analytic logarithm across the enlarged annulus. Factor its nonconstant positive and negative modes as \(G_+\) and \(G_-\). The logarithm of \((w-\alpha)/(w-\beta)\) has only positive modes on the inner circle and only negative modes on the outer circle. Subtracting the two Szegő energies gives

\[
\frac{E_{\mathrm{outer}}(F_\kappa)}{E_{\mathrm{inner}}(F_\kappa)}
=\frac{G_+(\beta)G_-(\alpha)}{G_+(\alpha)G_-(\beta)}
=\frac{G(\beta)}{G(\alpha)}
\left[\frac{G_-(\alpha)}{G_-(\beta)}\right]^2.
\]

On the inner circle the removed rational factor has no negative modes, so \(G_-=\nu_\kappa\). Further,

\[
\frac{G(\beta)}{G(\alpha)}
=-\frac{\operatorname{Res}_{w=\beta}F_\kappa(w)}
{(\alpha-\beta)^2F'_\kappa(\alpha)}.
\]

Finally (21) identifies the outer energy with \(E_w(F_{\kappa+3})\), proving (22). This argument uses a Fourier-factorization identity, not an unproved invariance of the Wiener–Hopf splitting under contour dilation.

Since \(a+b=3\), the unmodified four-shift determinant combination reduces to just two cocycles:

\[
\frac{E_w(F_{\zeta+b})E_w(F_{\zeta-3})}
{E_w(F_\zeta)E_w(F_{\zeta-a})}
=\frac{\mathscr S(\zeta-a)}{\mathscr S(\zeta-3)}.
\tag{23}
\]

Equation (22) is a genuine spectral-shift evaluation, but still involves an exterior Wiener–Hopf factor. It does not discard that factor or identify it with a finite prime-form product.

## Modified shift

The intrinsic cocycle (22) cannot simply be substituted for the modified determinant in (13). In particular, the coherent part of (10) is

\[
g_\eta(w)=\sum_{n>0}\frac{Q^n w^n}{n(1-Q^n)}
=-\log(Qw;Q)_\infty.
\]

Thus \(e^{-2g_\eta}=(Qw;Q)_\infty^2\) has a double zero at \(\beta=Q^{-1}\). It changes the crossed pole of the intrinsic symbol into a zero of the modified symbol. Write \(g=g_\eta+2g_G\). The positive Fourier coefficients of \(g_G\) carry the factor \(Q^n\), while its negative part extends to the exterior of the original circle. Hence \(g_G\) is analytic across the enlarged annulus after the original contours and \(|Q|\) are fixed sufficiently small. The modified symbol has precisely the two simple zeros \(\alpha,\beta\), and a winding change of two.

This index correction also has an exact formula. Set

\[
\omega_Q(w)=2\log(1-w^{-1})
-4(\Pi_{>0}-\Pi_{<0})\widetilde G(w),\qquad
\Omega_Q=e^{\omega_Q}.
\tag{24}
\]

The logarithm in (24) is its negative-power expansion, valid on the original circle \(\rho>1\). Directly from the thermal multipliers in (10),

\[
g_G(Q^{-1}w)-g_G(w)
=(\Pi_{>0}-\Pi_{<0})\widetilde G(w).
\]

The product identity \((w;Q)_\infty=(1-w)(Qw;Q)_\infty\) therefore proves

\[
w^{-2}\widehat F_\kappa(Q^{-1}w)
=\widehat F_{\kappa+3}(w)\Omega_Q(w).
\tag{25}
\]

Every symbol on the right has winding zero on the original circle. The factor \(w^{-2}\) on the left removes exactly the two crossed zeros. Let

\[
\widehat\nu_\kappa(w)
=\exp\Pi_{<0}(f_\kappa-2g)(w),
\]

and define the two-zero crossing factor

\[
\mathscr L(\kappa)=
-\frac{\mathcal Y(\kappa)^2(\alpha-\beta)^2}
{\alpha^2\beta^2\widehat F'_\kappa(\alpha)\widehat F'_\kappa(\beta)}
\left[\widehat\nu_\kappa(\alpha)\widehat\nu_\kappa(\beta)\right]^2.
\]

Then the complete modified determinant has the corrected spectral-shift cocycle

\[
\boxed{
\frac{\widehat E(\kappa+3)}{\widehat E(\kappa)}
=\mathscr L(\kappa)
\exp\left[-S_w(\omega_Q)
-B_w(f_{\kappa+3}-2g,\omega_Q)\right].
}
\tag{26}
\]

To derive the crossing factor, remove the two zeros using

\[
V_\kappa(w)=
\frac{\widehat F_\kappa(w)}{(1-w/\alpha)(1-w/\beta)}.
\]

Its logarithm is analytic across the enlarged annulus; its geometric mean on the inner circle is \(\mathcal Y(\kappa)\), because both removed factors have zero logarithmic constant there. Its negative Wiener–Hopf factor is \(\widehat\nu_\kappa\). On the inner circle the removed polynomial has only nonnegative logarithmic modes; on the outer circle its quotient by \(w^2\) has only nonpositive ones. The same energy subtraction as in (22), now for two zeros, gives

\[
\frac{E_{\mathrm{outer}}(w^{-2}\widehat F_\kappa)}
{E_{\mathrm{inner}}(\widehat F_\kappa)}
=\frac{\mathcal Y(\kappa)^2
\widehat\nu_\kappa(\alpha)^2\widehat\nu_\kappa(\beta)^2}
{V_\kappa(\alpha)V_\kappa(\beta)}
=\mathscr L(\kappa).
\]

The last equality follows by evaluating the two removable quotients:

\[
V_\kappa(\alpha)=\frac{\alpha\beta}{\alpha-\beta}\widehat F'_\kappa(\alpha),\qquad
V_\kappa(\beta)=-\frac{\alpha\beta}{\alpha-\beta}\widehat F'_\kappa(\beta).
\]

Finally use (25) and the polarization identity (1). Constant factors from rescaling \(w\) do not affect the energy. This proves (26) with both the winding correction and the reflection dressing included.

For the physical four-shift combination, the common energy of \(\omega_Q\) and the common \(g\) terms cancel. The result is

\[
\boxed{
\frac{\widehat E(\zeta+b)\widehat E(\zeta-3)}
{\widehat E(\zeta)\widehat E(\zeta-a)}
=\frac{\mathscr L(\zeta-a)}{\mathscr L(\zeta-3)}
\exp\left[-B_w(f_{\zeta+b}-f_\zeta,\omega_Q)\right].
}
\tag{27}
\]

This is an exact reduction of the determinant ratio in (13) to two simple crossed roots, their exterior factors, and one explicit Fourier pairing. The displayed root expressions are initially for \(Q\ne0\); their combined values extend to \(Q=0\) through the determinant identities.

## Remaining evaluation

The remaining exact task is consequently concrete: evaluate the normalized endpoint determinant (16), using the corrected root/exterior-factor expression (27), at \((x,Q)=(q^b,q^3)\), and combine it with the already separate diagonal and double-creation/cross sectors. The present cocycle identifies the crossed divisor and its exact correction, but does not evaluate the exterior factors or the final endpoint determinant at torsion. The determinant reduction and the convergence theorem alone do not imply the proposed rank-three quadratic.
