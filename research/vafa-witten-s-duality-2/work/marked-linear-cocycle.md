# Marked linear cocycle

Date: 2026-11-15. Status: exact local cycle and cap evaluation, awaiting independent review. This evaluates the one-body welding correction with its affine logarithm retained. It does not identify the remaining full marked cycle with the proposed critical-coordinate answer.

## Insertion and continuation

Use the intrinsic convention of [the profile Ward equation](profile-ward-equation.md):

\[
T(z)=3D_z\log\theta_Q(z),\quad Q=q^3,\quad
T(z_\kappa)=\kappa,\quad
z_\kappa\longrightarrow\frac{\kappa}{\kappa-3}.
\]

For \(b=1,2\), write \(a=3-b\) and

\[
\mathsf X_b(\kappa)=q^b\frac{z_{\kappa+b}}{z_\kappa},\qquad
f_b=\log(1-\mathsf X_b),\qquad
\Xi_b=\mathcal B(\kappa+b)-\mathcal B(\kappa)
-\sum_{j=1}^{b}r_{\kappa+j},\quad r_\kappa=\partial_\kappa\log z_\kappa.
\tag{1}
\]

Here \(\mathcal B=\mathcal J(\kappa)-\mathcal J(\kappa-3)\) includes the coherent mean correction; the explicit last sum includes every physical argument shift. The connected hook correction has already been allocated to the quadratic energy in [the connected determinant](connected-determinant.md), so it must not be inserted into \(\Xi_b\) again.

For the central inverse-profile cut put

\[
u_j=Q^jz_{\kappa+3j},\qquad A=u_0,\qquad B=u_1,
\qquad t=B/A,\qquad
H(\kappa)=(1-t)z_{\kappa+1}z_{\kappa+2}.
\tag{2}
\]

The two boundary branches exchange \(A\) and \(B\). All other \(u_j\), and the shifted roots \(z_{\kappa+1},z_{\kappa+2}\), remain fixed. The superscripts \(+,-\) below denote the continuations related by that exchange, rather than an unlabelled geometric choice of bank.

## Local one-body welding

The root-pair formula for the coherent jet is

\[
\mathcal J(\kappa)
=\sum_{p\le0,\,s\ge1}
\frac{u_s/u_p}{1-u_s/u_p}\,\partial_\kappa\log u_p.
\]

The shift by three changes the splitting index. Comparing the exchanged split at \(\kappa\) with the original split at \(\kappa+3\) cancels every remote pair and gives

\[
\mathcal B^-(\kappa)
=\mathcal B^+(\kappa+3)
\partial_\kappa\log(1-t)-r_{\kappa+3}.
\]

Substitution in (1) proves the local continuation law

\[
\boxed{
\Xi_b^-(\kappa)+\Xi_a^+(\kappa+b)
=-\partial_\kappa\log H(\kappa),\qquad a=3-b.
}
\tag{3}
\]

The sum of the argument derivatives is essential: it leaves exactly \(-r_{\kappa+1}-r_{\kappa+2}\), independently of \(b\). The corresponding physical logarithms satisfy

\[
\boxed{
f_b^-(\kappa)
=f_a^+(\kappa+b)-\log\mathsf X_a^+(\kappa+b)+\ell,
\qquad \ell=\log(-1).
}
\tag{4}
\]

The value of \(\ell\) is fixed by common continuation from the prescribed physical branch; it is not replaced by zero. Formulas (3)–(4) are the actual local welding of both factors in the one-body density.

For example, let \(f=f_a^+(\kappa+b)\), \(g=\log\mathsf X_a^+(\kappa+b)\), \(h=\log H\), and choose \(dW=\Xi_a^+(\kappa+b)d\kappa\) on a cut domain. The exact residual density on the identified seam is

\[
\begin{aligned}
f_b^-\Xi_b^-d\kappa+f\,dW
&=(g-\ell)d(W+h)-f\,dh\\
&=d\bigl((g-\ell)(W+h)-fh\bigr)
-W\,dg-\frac{h}{1-e^g}\,dg.
\end{aligned}
\tag{5}
\]

At a simple physical zero \(\mathsf X_a=1\), the last term has residue \(+\log H\). The exact differential in (5) retains the seam endpoints and the common \(\ell\); deleting it before the cycles are joined would change their normalization.

## Coherent primitive and slit factor

The affine period in (4) has an explicit primitive. In the small-annulus Fourier convention write

\[
\log(\kappa-T(z))=f_0(\kappa)+
\sum_{n>0}\bigl(f_n(\kappa)z^n+f_{-n}(\kappa)z^{-n}\bigr).
\]

Define

\[
\mathcal A(\kappa)=
-\frac12\sum_{n>0}n f_n(\kappa)f_{-n}(\kappa)
+\sum_{n>0}\frac{Q^n}{1-Q^n}f_n(\kappa),
\qquad
\mathcal D(\kappa)=\mathcal A(\kappa)-\mathcal A(\kappa-3).
\]

The exact dispersive differential in [the determinant note](dispersive-determinant.md) says \(\mathcal A'=\mathcal J\), and therefore

\[
\boxed{
h_b(\kappa)=\mathcal D(\kappa+b)-\mathcal D(\kappa)
-\sum_{j=1}^{b}\log z_{\kappa+j},\qquad h_b'=\Xi_b.
}
\tag{6}
\]

This is a normalized coherent primitive, not an unspecified antiderivative. Every logarithm is continued from the same spectral base domain.

For the exchanged root split introduce the normally convergent zero-only product

\[
\mathcal R_\kappa=
\prod_{p\le0,\,s\ge1}(1-u_s/u_p),\qquad
Z_\kappa=\frac{\mathcal R_\kappa^-}{\mathcal R_\kappa^+},
\]

\[
\boxed{
\log M_\kappa=
\frac12\log Z_\kappa+
\frac12\log\frac{\theta_Q(B)}{\theta_Q(A)}.
}
\tag{7}
\]

The logarithms in (7) are continued along the specified sheet-exchange path. There is no extra nome-dependent additive constant. In fact, the Fourier root product gives directly

\[
\mathcal A^-(\kappa)-\mathcal A^+(\kappa)=\log M_\kappa.
\tag{8}
\]

To check (8) algebraically, put

\[
p_n=(1-Q^n)^{-1},\quad p'_n=Q^n(1-Q^n)^{-1},\quad
a_n=\sum_{p\le0}u_p^{-n},\quad b_n=\sum_{s\ge1}u_s^n.
\]

The Ward factorization is \(nf_n=p_n-a_n\), \(nf_{-n}=p'_n-b_n\). Thus

\[
\mathcal A=\frac12\sum_{n>0}
\frac{p_np'_n+p_nb_n-a_np'_n-a_nb_n}{n}.
\]

Under \(A\leftrightarrow B\), the last term changes by \(\tfrac12\log Z_\kappa\); the other varying terms change by \(\tfrac12\log(\theta_Q(B)/\theta_Q(A))\). This proves (8), including its integration constant. The corresponding expression at \(\kappa-3\) is unchanged, because both exchanged roots occur on its same side of the splitting.

For an explicit exterior-product version, define

\[
U_0(z)=\prod_{p\le-1}(1-z/u_p),\qquad
V_0(z)=\prod_{s\ge2}(1-u_s/z).
\]

Then

\[
Z_\kappa=-\frac AB\frac{V_0(B)}{V_0(A)}\frac{U_0(A)}{U_0(B)},
\]

\[
\boxed{
M_\kappa^2=
\frac AB\frac{r_A}{r_B}
\left[\frac{\theta_Q(B)}{\theta_Q(A)}\right]^2
\left[\frac{U_0(A)}{U_0(B)}\right]^2,
\quad r_A=\partial_\kappa\log A,\quad r_B=\partial_\kappa\log B.
}
\tag{9}
\]

The second equality follows by evaluating the two-root factorization of \(\kappa-T(z)\) at \(A\) and \(B\). In particular \(M_\kappa^2\to-1\) at a simple profile ramification point. The half-value of the continued \(\log(-1)\) is therefore part of the normalization, even though the ratio in (9) has a finite limit.

Let \(\gamma\) run from the inner boundary point \(B(\kappa_*)\) to the outer point \(A(\kappa_*)\) through the inverse-profile annulus, avoiding its ramification points. Continue (6) along that path. Since the shifted quantities in (6) are analytic through the central cut, (8) gives the exact open-period evaluation

\[
\boxed{
\int_\gamma\Xi_b\,d\kappa
=h_b^+(\kappa_*)-h_b^-(\kappa_*)
=\mathcal D^-(\kappa_*)-\mathcal D^+(\kappa_*)
=\log M_{\kappa_*},\qquad b=1,2.
}
\tag{10}
\]

The logarithm in (10) is fixed by this path, not by taking an independent principal square root in (9).

## Actual neck cycle

For nonzero sufficiently small \(q\), choose a neck radius satisfying

\[
|q|^{3/2}\ll\eta\ll|q|.
\]

The component \(\Sigma_\eta\) of \(T^{-1}(|\kappa|<\eta)\) between the two small inverse roots is an annulus. It is a double cover of the spectral disk, ramified at the two simple profile critical values \(e_\pm\) near \(\pm6i\sqrt Q\). It has an outer root boundary and an inner root boundary. Give both the orientation induced as boundary components of \(\Sigma_\eta\). Each projects to a counterclockwise spectral circle, because the inner root has negative degree as a function of \(\kappa\).

On those boundaries,

\[
A\sim-\kappa/3,\qquad B\sim3Q/\kappa,
\qquad z_{\kappa+1}\sim-1/2,\quad z_{\kappa+2}\sim-2.
\]

The maximum principle for \(z\) and \(z^{-1}\) consequently gives, throughout this annulus,

\[
|\mathsf X_1|>1,\qquad |\mathsf X_2|<1
\]

after the scale separation is sufficiently strong. There is no physical logarithmic zero inside the neck. The second logarithm is single-valued there. The first has exactly the affine period

\[
f_1=\ell+\log q+\log z_{\kappa+1}-\log z
+\log(1-\mathsf X_1^{-1}),
\tag{11}
\]

namely \(-2\pi i\) for a positive circuit around the annulus in its \(z\) coordinate. Equation (11) retains the continued \(\ell\).

At either profile ramification point, choose a coordinate \(v\) so that
\(A=z_c e^{v+O(v^2)}\), \(B=z_c e^{-v+O(v^2)}\), and \(\kappa-e=c v^2+O(v^3)\). The only singular root-pair term in \(\mathcal B\,d\kappa\) is

\[
\frac{B/A}{1-B/A}\,d\log A
=\frac12\frac{dv}{v}+O(dv).
\]

Every remote pair is regular there, as are the shifts by one and two. Thus

\[
\boxed{
\operatorname{Res}_{z=z_c}\Xi_b\,d\kappa=-\frac12,
\qquad b=1,2.
}
\tag{12}
\]

These are residues on the inverse-profile surface. In the base coordinate the corresponding simple-pole coefficient is \(-1/4\), so using \(-1/2\) as a base-plane coefficient would double the answer.

Cut the annulus along the path \(\gamma\) in (10). Define both boundary logarithms by continuation on this slit annulus, and put

\[
I_b^\pm(\eta)=\frac1{2\pi i}
\int_{\Gamma_\pm}f_b\Xi_b\,d\kappa.
\]

Stokes' theorem and (12) now evaluate the actual sum of boundary integrals:

\[
\boxed{
\begin{aligned}
I_2^+(\eta)+I_2^-(\eta)
&=-\frac12\bigl(f_2(e_+)+f_2(e_-)\bigr),\\
I_1^+(\eta)+I_1^-(\eta)
&=-\frac12\bigl(f_1(e_+)+f_1(e_-)\bigr)
-\log M_{\kappa_*}.
\end{aligned}
}
\tag{13}
\]

For the sign of the second line, orient \(\gamma\) from the inner to the outer boundary. The two banks of the slit contribute \(+2\pi i\int_\gamma\Xi_1d\kappa\), because the continued logarithm decreases by \(2\pi i\) after a positive annulus circuit. Moving this contribution to the other side gives the minus sign in (13). Every value \(f_b(e_\pm)\) is taken on the same slit continuation. The branch points of \(T\) in this formula are distinct from the three-torsion critical points of the degree-three elliptic function.

## Physical cap

The original physical endpoint circle has a fixed small radius \(\rho\), hence \(\rho\gg|q|\). Between it and the neck, the outer principal sheet has one simple zero of \(1-\mathsf X_1\), denoted \(\kappa_c^+\), and no zero of \(1-\mathsf X_2\). The first zero has \(\kappa_c^+\sim3q/2\): after \(\kappa=qv\), the root ratio tends to \(3/(2v)\), so the simple zero persists by the analytic implicit-function theorem. The \(b=2\) ratio remains small on this outer sheet between the two contours. These are analytic location arguments, not coefficient tests for the target series.

Choose a cap slit \(\gamma_c\) from a neck base point \(\kappa_*\) to \(\kappa_c^+\), and orient it in that direction. Choose its banks so that the jump of \(f_1\) from the lower to the upper bank is \(+2\pi i\). The one-body differential is regular on this cap. Its exact evaluation is

\[
\boxed{
\begin{aligned}
I_1^+(\rho)
&=I_1^+(\eta)
-h_1(\kappa_c^+)+h_1(\kappa_*),\\
I_2^+(\rho)&=I_2^+(\eta).
\end{aligned}
}
\tag{14}
\]

Indeed, the cap boundary consists of the outer circle minus the neck circle and the two slit banks. Their slit contribution is \(2\pi i\int_{\gamma_c}\Xi_1d\kappa\). There are no meromorphic residues in the cap, and the small circle about its logarithmic zero has vanishing integral. Equation (6) therefore proves (14), including its sign. The lower continuation has the complementary \(f_2\) zero \(\kappa_c^-\), related to \(-\kappa_c^+\) on the matched reflected lift; it must be included when that lower cycle is moved outward. It is not one of \(e_\pm\).

In intrinsic coordinates, the physical one-body term is \(-I_1^+(\rho)-I_2^+(\rho)\). Thus (14) isolates its marked physical endpoint contribution as \(+h_1(\kappa_c^+)-h_1(\kappa_*)\), while (13) evaluates the neck sum and its required affine open period.

There is also a finite endpoint formula for both boundaries at the physical radius. Let \(\Sigma_\rho\) be the inverse-profile annulus over \(|\kappa|<\rho\). On its principal boundary the winding of \(1-\mathsf X_b\) is zero; on its deck boundary, parameterized counterclockwise in \(\kappa\), it is \(+1\). Since \(\mathsf X_b\) is nonzero and holomorphic on the annulus, the argument principle gives exactly one simple physical zero \(P_b\) on \(\Sigma_\rho\). These are the upper \(b=1\) and lower \(b=2\) marked points just described.

Choose an arc from \(P_b\) to a base point \(r_b\) on the deck boundary, avoiding the profile ramification points. Continue the cusp logarithm from the principal boundary on the slit surface. With the arc oriented \(P_b\to r_b\), its left-bank minus right-bank logarithmic jump is \(-2\pi i\). The same Stokes calculation therefore gives the evaluated boundary cocycle

\[
\boxed{
I_b(\Gamma_+)+I_b(\Gamma_-)
=h_b(r_b)-h_b(P_b)
-\frac12\bigl(f_b(e_+)+f_b(e_-)\bigr).
}
\tag{15}
\]

The values of \(h_b\) are those of (6) continued along this arc, so (15) has no unevaluated line integral. The deck-boundary integral starts at \(r_b\) and retains its affine logarithmic period. Formula (15) is an alternative to the neck-plus-cap decomposition; the two are not additional contributions to be added together.

## Remaining cycle

Equations (3), (10), (13), and (14) give local welding, an evaluated slit period, the exact profile-ramification residues, and the physical upper cap. Equation (15) packages the actual two-boundary cocycle into finite endpoint values. They keep both kinds of marked point and the shared continuation of \(\log(-1)\).

The two boundary integrals in (13) are not interchangeable copies of the physical one. Reflection sends the zero-centered cycle to its translated cycle and changes the analytic lift; the minus sign in the insertion welding also matters. Consequently (13) cannot be divided by two to obtain the original contour. The remaining step is the global assembly of these actual cycles with the already evaluated quadratic-energy cocycle, including the complementary lower cap. No isolated one-body identity here sets that energy correction or the remaining determinant period to zero, and no full critical-coordinate or rank-three quadratic equality is claimed.
