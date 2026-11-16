# Marked cycle response

Date: 2026-11-15. Status: exact local cycle integrals, affine energy cocycle and one-cap reduction, awaiting independent review. The remaining scalar equality is a single marked global period. The rank-three quadratic has not yet been proved.

## Cycle and notation

Use intrinsic coordinates and the branch conventions of [the profile Ward equation](profile-ward-equation.md). Put

\[
z_j(\kappa)=z_*(\kappa+j),\quad
X_b(\kappa)=q^b\frac{z_b(\kappa)}{z_0(\kappa)},\quad
f_b=\log(1-X_b),\quad b=1,2,
\]

\[
Z_3=Q\frac{z_3}{z_0},\qquad
H=(1-Z_3)z_1z_2,\qquad Q=q^3.
\tag{1}
\]

All logarithms use one common continuation from the physical cusp contours. Write \(\ell=\log(-1)\) for its continued odd multiple of \(\pi i\); this constant is retained in the affine formulas.

Across the central inverse-profile cut, \(z_0\) exchanges with \(Qz_3\), while \(z_1,z_2\) remain on their original branches. For \(a=3-b\), the complete logarithm and complete one-body insertion satisfy

\[
\boxed{
f_b^-(\kappa)=f_a^+(\kappa+b)-\log X_a^+(\kappa+b)+\ell,
\qquad
\Xi_b^-(\kappa)+\Xi_a^+(\kappa+b)
=-\partial_\kappa\log H(\kappa).
}
\tag{2}
\]

The second identity includes the coherent jet and every explicit argument shift. Its root-pair proof is given in [the marked linear cocycle](marked-linear-cocycle.md). In particular the factor \(1-Z_3\) is the profile-index contribution; replacing \(H\) by \(z_1z_2\) loses it.

## Evaluated neck integral

Choose a neck scale satisfying

\[
|q|^{3/2}\ll\eta\ll|q|,
\]

and let \(\Sigma\) be the two-root inverse-profile annulus over \(|\kappa|<\eta\), with its two oriented boundary lifts. Denote the two ramification points of \(T\) on this annulus by \(e_+,e_-\). They are distinct from the critical points of the three-torsion map \(F\).

On \(\Sigma\), \(f_2\) is single-valued and holomorphic. The first logarithm has the affine form

\[
f_1=-\log z+\text{single-valued holomorphic function},
\]

and hence period \(-2\pi i\). The physical differential has

\[
\operatorname{Res}_{e_\pm}\Xi_b\,d\kappa=-\frac12.
\tag{3}
\]

Let a slit run from the inner boundary root \(B=Qz_*(\kappa_*+3)\) to the outer boundary root \(A=z_*(\kappa_*)\). Its exact primitive is \(\log M_{\kappa_*}\), where

\[
\boxed{
\log M_\kappa=
\frac12\log\frac{\mathcal R^-_\kappa}{\mathcal R^+_\kappa}
+\frac12\log\frac{\theta_Q(B)}{\theta_Q(A)},
\quad
\mathcal R_\kappa=
\prod_{p\le0,\ t\ge1}\left(1-\frac{u_t}{u_p}\right),
\quad u_j=Q^jz_*(\kappa+3j).
}
\tag{4}
\]

Every factor is continued along that slit. The product is the coherent zero-pair product; no unknown \(Q\)-dependent additive constant is introduced. At a ramification endpoint \(M^2\to-1\), which fixes the half-logarithm through the same \(\ell\).

The actual two-boundary integrals are

\[
\boxed{
\begin{aligned}
\frac1{2\pi i}\int_{\partial\Sigma}\Xi_2 f_2\,d\kappa
&=-\frac12\bigl[f_2(e_+)+f_2(e_-)\bigr],\\
\frac1{2\pi i}\int_{\partial\Sigma}\Xi_1 f_1\,d\kappa
&=-\frac12\bigl[f_1(e_+)+f_1(e_-)\bigr]-\log M_{\kappa_*}.
\end{aligned}
}
\tag{5}
\]

This is a residue and slit evaluation of a genuine cycle. The affine term in the second line is required by the period of \(f_1\).

Equivalently, on the larger two-sheet annulus the evaluated boundary formula is

\[
\boxed{
I_b(\Gamma_+)+I_b(\Gamma_-)
=h_b(r_b)-h_b(P_b)
-\frac12\bigl[f_b(e_+)+f_b(e_-)\bigr].
}
\tag{6}
\]

Here \(h_b\) is the explicit primitive \(\partial_\kappa h_b=\Xi_b\), \(P_b\) is the physical logarithmic zero on that two-sheet annulus, and the slit \(P_b\to r_b\) ends on the deck boundary. Formula (6) and the neck/slit allocation (5) are alternative decompositions of the same boundary, not additional terms.

## Unique outer cap

On the neck circle, \(X_1\) has large modulus and \(1-X_1\) has winding \(-1\). On the original fixed outer endpoint circle, \(1-X_1\) has winding zero. There are no intervening poles. Therefore there is exactly one external zero \(\kappa_c\) in the annulus between these contours. It corresponds to the marked large critical branch of the Tate map. In contrast, \(X_2=O(q^2/\eta)\) stays small throughout that annulus, so there is no external second-branch zero.

Let \(\gamma\) run from the neck base \(\kappa_*\) to \(\kappa_c\), with
\(f_{\rm upper}-f_{\rm lower}=2\pi i\). A positive cap has its upper bank oriented from \(\kappa_c\) to \(\kappa_*\). Consequently its exact one-body contribution is

\[
\boxed{
I_1(\rho)-I_1(\eta)
=h_1(\kappa_*)-h_1(\kappa_c).
}
\tag{7}
\]

The physical response contains \(-I_1\), so its linear cap correction has the opposite sign. This orientation also fixes the cap current in the quadratic energy.

For example, define the positively parametrized root-path current

\[
\langle\mathcal J_\gamma,A\rangle
=\int_{\kappa_*}^{\kappa_c}
\left[r_{\kappa+1}A(z_{\kappa+1})-r_\kappa A(z_\kappa)\right]d\kappa,
\quad r_\kappa=\partial_\kappa\log z_\kappa.
\]

The actual cap changes the source by \(-\mathcal J_\gamma\). Its elliptic-kernel potential is already evaluated:

\[
\boxed{
\mathcal B^{\rm ell}(\mathcal J_\gamma,\delta_w)
=D_w\log
\left[
\frac{\theta_Q(w/z_{\kappa_c+1})}
{\theta_Q(w/z_{\kappa_c})}
\frac{\theta_Q(w/z_{\kappa_*})}
{\theta_Q(w/z_{\kappa_*+1})}
\right].
}
\tag{8}
\]

This follows by integrating
\(r_\kappa K_Q(w/z_\kappa)=\partial_\kappa D_w\log\theta_Q(w/z_\kappa)\).
For two separated cap copies, the self-pair is consequently a finite signed sum of endpoint prime-form logarithms. Its coincident limit must retain the inherited radial-order and diagonal-contact prescription; an isolated sharp-cut self-pair cannot be assigned an arbitrary subtraction.

## Evaluated affine energy cocycle

The integrated covariance Ward identity gives the scalar kernel

\[
\mathcal P(\kappa,\lambda)
=\frac{3P(Q)^2z_\kappa\theta_Q(z_\lambda/z_\kappa)}
{(\lambda-\kappa)\theta_Q(z_\kappa)\theta_Q(z_\lambda)}.
\]

Its central bank continuation is explicit:

\[
\mathcal P(\kappa^-,\lambda^+)
=\mathcal P(\kappa+3,\lambda)
\,z_\lambda\frac{\lambda-\kappa-3}{\lambda-\kappa},
\]

\[
\boxed{
\mathcal P(\kappa^-,\lambda^-)
=\mathcal P(\kappa+3,\lambda+3)\,
Qz_{\kappa+3}z_{\lambda+3}.
}
\tag{9}
\]

The first identity keeps the ordinary Cauchy-ratio contact. Once the already established contact cancellation is performed, contracting the finite period-shift matrix against closed dipole charges gives the exact energy change

\[
\boxed{
\Delta E_{\rm period}
=-\frac12N^2\log Q-N\mathcal M,
}
\tag{10}
\]

where, for the physical two-edge charges,

\[
N=N_1+N_2,\qquad
N_b=\frac1{2\pi i}\int df_b,
\]

\[
\mathcal M=\frac1{2\pi i}\int
\left[
df_1\log\frac{z_3}{z_1}
+df_2\log\frac{z_3}{z_2}
\right].
\tag{11}
\]

Endpoint delta charges are included when a zero cut is opened. Thus (10) is zero on the original zero-index closed physical cycles, but gives a nonzero marked-divisor term on the individual cap and neck pieces. It cannot be discarded in an intermediate deformation.

The background also has a fixed affine jump. Let

\[
\mathcal V(z)=G_\Sigma(z)+2\log\theta_Q(z)-\log z.
\]

Then, with \(g_{i3}=\log(q^{3-i}z_3/z_i)\),

\[
\boxed{
\mathcal V(Qz_3)-\mathcal V(z_3)
=-g_{13}-g_{23}+2\ell.
}
\tag{12}
\]

Indeed the hook part changes by \(\log(z_1z_2)\), while theta quasi-periodicity supplies
\(2\ell-2\log z_3-\log Q\). This identifies the affine current as a genuine jump of the full background/vacuum potential, with its constants fixed. Full proofs and the finite matrix version of (9) are in [the marked energy cocycle](marked-energy-cocycle.md).

## The single remaining global mode

The local evaluations determine a precise combination of the two physical one-body cycles. Write

\[
I_b^0=\operatorname{Res}_{C_0}\Xi_b f_b,\qquad
\mathcal P_a^{\rm lin}
=\operatorname{Res}_{C_0}f_a\,\partial_\kappa\log\mathcal P_a,
\]

where \(\mathcal P_a\) is the reflected one-body factor of [the connected determinant](connected-determinant.md), equation (13). Put
\(g=\log X_a(\kappa+b)\), \(h=\log H(\kappa)\), and define the fully specified affine term

\[
\mathcal A_b=
\operatorname{Res}_{C_0}
\left[
\Xi_a(\kappa+b)(g-\ell)
-h'f_a(\kappa+b)+h'(g-\ell)
\right].
\tag{13}
\]

The local gluing and reflection give

\[
\boxed{
I_b^-=-I_a^0+\mathcal P_a^{\rm lin}+\mathcal A_b,
\qquad a=3-b.
}
\tag{14}
\]

Therefore the evaluated paired boundary in (6) equals

\[
I_b^0-I_a^0+\mathcal P_a^{\rm lin}+\mathcal A_b.
\tag{15}
\]

The matrix multiplying \((I_1^0,I_2^0)\) is \(I-\mathrm{swap}\). It fixes the antisymmetric combination and has the one-dimensional kernel generated by \((1,1)\). Thus local bank and reflected-cycle equations alone do not determine the physical common period \(I_1^0+I_2^0\). Its normalization must be obtained by the marked cap and the affine quadratic/background change, with (7), (10), and (12) used together.

For a precise differential target, define the already evaluated elliptic part

\[
\mathscr Q(q)=\mathcal E_{\rm bg}(q^3)
-\frac12\mathcal B_{q^3}^{\rm ell}
(\mathcal J+2G_\Sigma,\mathcal J+2G_\Sigma).
\]

The exact complete response is
\(R_3=-(I_1^0+I_2^0)+\mathscr Q\). The remaining common-period identity is consequently

\[
\boxed{
D_q(I_1^0+I_2^0)
=D_q\mathscr Q
-D_q\left[
\frac13\log(1+r(q))+\frac23\log(1-r(q))
\right],
}
\tag{16}
\]

where \(r=q/y_{\rm large}\) uses the marked unscaled Tate branch in the profile Ward note. The cusp value \(R_3(0)=0\) fixes the integration constant if (16) is proved.

The local cycle integrals, slit factor, unique outer zero and finite affine energy changes above are evaluated. What remains is the literal global marked-period equality (16), or the equivalent assembly of their cap and endpoint terms. A symmetric bare Hurwitz tau-function, unmarked cycle average, or removal of the continued \(\log(-1)\) terms does not supply that equality.
