# Marked elliptic energy cocycle

Date: 2026-11-15. Status: exact current gluing, integrated-kernel cocycle, and endpoint-charge reduction, awaiting independent review. The global marked critical-zero-cut allocation and its cap evaluation remain open. In particular, this note does not claim the target \(R_3=\tfrac13\log(1+r)+\tfrac23\log(1-r)\).

## Intrinsic current

Use the intrinsic inverse root \(T_Q(z_\kappa)=\kappa\), with \(Q=q^3\), and put

\[
r_\kappa=\partial_\kappa\log z_\kappa,\qquad
\mathsf X(\kappa)=qz_{\kappa+1}/z_\kappa,\qquad
f_b(\kappa)=\log(1-q^bz_{\kappa+b}/z_\kappa).
\]

Changing variables from the plus-profile source in [the connected determinant](connected-determinant.md) gives the intrinsic current

\[
\langle\mathcal J,A\rangle
=\sum_{b=1}^2\oint f_b(\kappa)
\left[r_{\kappa+b}A(z_{\kappa+b})-r_\kappa A(z_\kappa)\right]
\frac{d\kappa}{2\pi i}.
\tag{1}
\]

The full quadratic source is \(\mathcal J+2G_\Sigma\), with the hook background retained. Its kernel is \(K_Q(w/z)=-D^2\log\theta_Q(w/z)\).

On the two banks of the central cut, [the profile Ward equation](profile-ward-equation.md), equations (30)–(32), gives

\[
z_0^-=Qz_3^+,\qquad z_3^-=Q^{-1}z_0^+,\qquad
z_1^-=z_1^+,\qquad z_2^-=z_2^+,
\]

where \(z_i=z_*(\kappa+i)\). Define

\[
g_{13}=\log(q^2z_3/z_1),\qquad
g_{23}=\log(qz_3/z_2),\qquad \ell=\log(-1),
\]

with every logarithm continued along the same prescribed path. Then

\[
f_1^-=f_2^+(\kappa+1)-g_{13}+\ell,\qquad
f_2^-=f_1^+(\kappa+2)-g_{23}+\ell.
\tag{2}
\]

For a test function \(A\), abbreviate

\[
e_{i3}[A]=r_{\kappa+3}A(z_3)-r_{\kappa+i}A(z_i).
\]

Since the kernel is elliptic, its period factor may be removed from the arguments of \(A\) when \(A\) is a kernel potential. Substituting (2) into (1) gives the exact bank law

\[
\boxed{
\mathcal J^-=
-f_2^+(\kappa+1)e_{13}-f_1^+(\kappa+2)e_{23}
+(g_{13}-\ell)e_{13}+(g_{23}-\ell)e_{23}.
}
\tag{3}
\]

This is a law for the current density on the continued bank. Closing or translating the integration cycle is a further operation. In particular, the common \(\ell\) in (3) is retained until the endpoint charges of that operation have been included.

## Background period jump

Put \(L(\kappa)=\log\mathcal Y_-(\kappa)\). Up to its fixed branch constants,

\[
G_\Sigma(z)=-L(T(z)-1)-L(T(z)-2)+\text{constant}.
\]

The exact relation \(L(\kappa)-L(\kappa-3)=\log z_\kappa\) therefore gives

\[
\boxed{
G_\Sigma(Qz)-G_\Sigma(z)
=\log z_{T(z)-1}+\log z_{T(z)-2}.
}
\tag{4}
\]

At \(z=z_3\), the right side is \(\log(z_1z_2)\). Thus the \(z_1z_2\) factor in the welded one-body term is exactly the period jump of the hook background; it is not an optional normalization.

There is a useful combined potential which also retains the vacuum phase:

\[
\mathcal V(z)=G_\Sigma(z)+2\log\theta_Q(z)-\log z.
\]

Using \(\log\theta_Q(Qz)=\log\theta_Q(z)-\log z+\ell\), one obtains

\[
\boxed{
\mathcal V(Qz_3)-\mathcal V(z_3)
=-\bigl(g_{13}+g_{23}-2\ell\bigr).
}
\tag{5}
\]

Thus the entire affine coefficient at the common endpoint \(z_3\) in (3) is a period difference of a known background-plus-theta potential. At the endpoints \(z_i\), \(i=1,2\), the only nonanalytic part of \(g_{i3}\) across the central cut is \(-L(\kappa)\); after \(T(z_i)=\kappa+i\), it is the corresponding \(G_i\) boundary value up to the fixed analytic terms. Equation (5) identifies the density to use in a cut deformation, without asserting an unproved equality of the global caps.

## Integrated covariance bank law

Let

\[
h_\kappa(z)=\log(\kappa-T(z))-\log(\kappa-3-T(z)).
\]

The integrated Ward identity in [the thermal Ward note](shuffle-ward-equation.md), equation (4), becomes in intrinsic coordinates

\[
\boxed{
\mathscr P(\kappa,\lambda)
:=\exp\mathcal B_Q(h_\kappa,h_\lambda)
=\frac{3P(Q)^2z_\kappa\theta_Q(z_\lambda/z_\kappa)}
{(\lambda-\kappa)\theta_Q(z_\kappa)\theta_Q(z_\lambda)}.
}
\tag{6}
\]

Its branch is fixed by value one at \(Q=0\). Direct theta quasi-periodicity evaluates the bank cocycles:

\[
\boxed{
\mathscr P(\kappa^-,\lambda^+)
=\mathscr P(\kappa+3,\lambda)
\,z_\lambda\frac{\lambda-\kappa-3}{\lambda-\kappa},
}
\tag{7}
\]

\[
\boxed{
\mathscr P(\kappa^-,\lambda^-)
=\mathscr P(\kappa+3,\lambda+3)
\,Qz_{\kappa+3}z_{\lambda+3}.
}
\tag{8}
\]

These are multiplicative identities. For continued logarithms the phases are fixed by the same theta continuation as in (2); they are not reset independently to principal logarithms. In particular, the elementary logarithmic derivation of a first-slot positive period produces \(-2\ell\), invisible in the multiplicative form of (7).

More generally, let \(p\) exchange \(0\) and \(3\), fix \(1,2\), and put \(n=(1,0,0,-1)\). Then \(z_i^-=Q^{n_i}z_{p(i)}^+\), and

\[
\boxed{
\frac{\mathscr P_{ij}^{--}(\kappa,\lambda)}
{\mathscr P_{p(i),p(j)}^{++}(\kappa,\lambda)}
=Q^{n_in_j}z_{\kappa+p(i)}^{n_j}z_{\lambda+p(j)}^{n_i}
\frac{\lambda+p(j)-\kappa-p(i)}{\lambda+j-\kappa-i}.
}
\tag{9}
\]

For a one-bank continuation set the other slot's permutation to the identity and its period index to zero. The theta formula

\[
\theta_Q(Q^m x)=(-1)^mQ^{-m(m-1)/2}x^{-m}\theta_Q(x)
\]

proves (9) for positive and negative indices. The last factor is the exact ordinary Cauchy contact ratio. It must accompany the affine period factors until the explicit endpoint contact has been combined with the covariance.

## Evaluated period-energy correction

After the established cancellation of the Cauchy contact, the quadratic kernel is the elliptic prime form itself. Let \(\rho_i\) be its signed spectral charge measures, including endpoint delta charges for open arcs, and assume their total charge is zero. Define

\[
N=\sum_i\int n_i\rho_i,\qquad
M=\sum_i\int\rho_i\log z_{\kappa+p(i)}.
\]

Contracting (9) gives an evaluated finite-rank cocycle:

\[
\boxed{
\Delta\mathcal E_{\rm period}
=-\frac12\log Q\,N^2-NM
}
\tag{10}
\]

for the physical energy normalization \(-\tfrac12\mathcal B\). The terms depending only on one slot, including the displayed theta phase, vanish by total charge neutrality. This vanishing occurs after the charge prescription has been imposed; it is not a rule to drop the \(\ell\) in the physical logarithm (2).

For the central physical edges, integration by parts gives

\[
\rho_0=df_1+df_2,\qquad \rho_1=-df_1,\qquad
\rho_2=-df_2,\qquad \rho_3=0,
\tag{11}
\]

where all integrals include \((2\pi i)^{-1}\). Therefore

\[
N=N_1+N_2,\qquad N_b=\frac1{2\pi i}\int df_b,
\]

\[
\boxed{
M=\frac1{2\pi i}\int
\left[df_1\log(z_3/z_1)+df_2\log(z_3/z_2)\right].
}
\tag{12}
\]

The original fixed physical contours have zero index for sufficiently small \(q\), so \(N_1=N_2=0\) there. After a deformation through a physical zero cut, the new marked charge must be inserted in (11); it cannot be inferred merely by exchanging the central inverse branches.

At a zero of the first physical symbol, \(qz_1/z_0=1\), and at a zero of the second, \(q^2z_2/z_0=1\). In either case the corresponding affine logarithm evaluates to

\[
g_{13}=\log Z_3\quad\text{or}\quad g_{23}=\log Z_3,
\qquad Z_3=Qz_3/z_0,
\tag{13}
\]

with the continued branch retained. Thus (12) reduces the contribution of any specified marked zero to a concrete inverse-root value. It does not select which marked zero belongs to the physical cap.

## Endpoint charge prescription

For an open spectral arc \(\gamma:A\to B\), integration by parts reads

\[
\int_\gamma f\,d\Phi
=[f\Phi]_A^B-\int_\gamma\Phi\,df.
\tag{14}
\]

The boundary term means that the charge measure is \(-df\) on the arc, together with \(f(B)\delta_B-f(A)\delta_A\), separately at each signed root endpoint. Shifting \(f\) by the common constant \(\ell\) leaves the bulk differential unchanged but adds \(\ell(\delta_B-\delta_A)\). This is the precise reason that the logarithm constant in (2) must be retained on the neck or cap.

These constant-source boundary pairings are explicitly prime-form evaluations. For two endpoint dipoles \((i,3)\), \((j,3)\), define

\[
\Pi_{ij}(\kappa,\lambda)
=\log\frac{\theta_Q(z_3(\lambda)/z_3(\kappa))
\theta_Q(z_j(\lambda)/z_i(\kappa))}
{\theta_Q(z_j(\lambda)/z_3(\kappa))
\theta_Q(z_3(\lambda)/z_i(\kappa))}.
\]

The pairing of constants \(c,d\) on arcs \([A,B]\), \([C,D]\) is exactly

\[
cd\,[\Pi_{ij}(\kappa,\lambda)]_{\kappa=A}^{B}
\big|_{\lambda=C}^{D}.
\tag{15}
\]

The same inherited radial order supplies its diagonal regularization. Thus the branch-constant terms have a finite endpoint formula; they are not assigned zero before closing the cycles.

## Boundary of the reduction

Equations (3)–(5) identify the full affine current and its background/vacuum potential. Equations (7)–(10) evaluate the period part of the Gaussian energy rather than leaving a generic quadratic expansion. Equations (12)–(15) identify its marked logarithmic moment and all open-arc endpoint charges.

What remains is global: the two physical logarithms have their own zero cuts in addition to the central profile cut. The actual deformation of the original cycles must specify their marked critical zeros, the reflected or translated caps, and the corresponding endpoint values in (12) and (15). The local bank law alone does not prove that cap equality. Until that allocation is established and combined with the welded linear term, the critical-coordinate formula for \(R_3\) remains unproved.
