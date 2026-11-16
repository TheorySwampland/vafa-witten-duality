# One-box Lax response

Date: 2026-11-15. Status: exact generic-shape contour and positive-radius theorem for the complete external one-box sector, awaiting independent review. This does not evaluate the sectors with external size at least two and does not complete the quartic connection or $R_3$.

## Result

The full normalized shape response with $|\mu|-|\lambda|=1$ has positive radius in the independent common-partition variable $Q$. The generic relative Ext factor is the intrinsic Jack transition profile, with an essential shape-dependent spectral shift. Its Euler normalization converts the added-box weight into the transition residue. Consequently, this sector is a finite rational function of commuting Nazarov–Sklyanin transfer operators inside the ordinary rank-one Ext trace. Its Laurent constant requires only the first dispersive profile jet, which has the convergent Wiener–Hopf evaluation of [the Lax-response note](lax-profile-response.md).

This gives an all-background result for the entire external one-box sector. Subtracting its already evaluated linear-current part also proves positive radius for the external one-box part of the remaining quartic connection. No assertion about the other external sizes follows from this argument.

## Generic transition contour

Put $\alpha=1-\delta$, with $\delta=\beta+1$, and use the dimensionless generic Ext polynomial

\[
N^{(\delta)}_{\mu\lambda}(t)
=\prod_{\mu}\bigl(t-h_{\mu\lambda}+\delta(A_\mu+1)\bigr)
\prod_{\lambda}\bigl(t+h_{\lambda\mu}-\delta A_\lambda\bigr).
\]

Let $\mu=\lambda+s$ for an addable box $s=(j-1,i-1)$, and set $c_s=\alpha(j-1)-(i-1)$. The Jack transition transform and its inverse are

\[
T^{(\delta)}_\lambda(z)
=\frac{\prod_{r\in\mathcal R_\lambda^+}(z-c_r)}
{\prod_{s\in\mathcal A_\lambda}(z-c_s)},
\qquad Y^{(\delta)}_\lambda(z)=T^{(\delta)}_\lambda(z)^{-1}.
\tag{1}
\]

Here $\mathcal R^+_\lambda=\mathcal R_\lambda+(1,1)$, so its contents also depend on $\delta$. The spectral identification with the vacuum Lax resolvent is [Mickler–Moll, Theorem 2.2 and equation (2.4)](https://arxiv.org/html/2211.01586v2#S2), in the parameter convention $\varepsilon_1=\alpha$, $\varepsilon_2=-1$.

The complete row/column telescoping proof in [the anisotropic box-ratio note](anisotropic-box-ratio.md) gives

\[
A_s(t):=\frac{N^{(\delta)}_{\mu\lambda}(t)}{N^{(\delta)}_{\lambda\lambda}(t)}
=-Y^{(\delta)}_\lambda(c_s-\delta-t).
\tag{2}
\]

Define

\[
I_\delta(t)=\frac{(t-\alpha)(t+1)}{t(t+\delta)},\qquad
R_s(t)=\frac{N^{(\delta)}_{\mu\mu}(t)}{N^{(\delta)}_{\lambda\lambda}(t)}.
\]

Ext duality and the local four-factor update give

\[
R_s(t)=-I_\delta(t)A_s(t)A_s(-\delta-t).
\tag{3}
\]

Since $A_s(-\delta)=0$, writing $\tau_s=\operatorname{Res}_{z=c_s}T^{(\delta)}_\lambda(z)$ yields

\[
R_s(0)=-\frac{\alpha}{\delta}A_s(0)A'_s(-\delta),
\qquad
\frac{A_s(0)}{\delta R_s(0)}=-\frac{\tau_s}{\alpha}.
\tag{4}
\]

All identities are rational identities in the parameters; nongeneric presentations are interpreted by continuation.

For $a+b=3$, let $G_{k,\lambda}(\delta)$ be the equal-partition color-block factor from [the diagonal-kernel note](diagonal-kernel.md). In terms of $D^{(\delta)}_\lambda(t)=N^{(\delta)}_{\lambda\lambda}(t)/N^{(\delta)}_{\lambda\lambda}(0)$,

\[
G_{1,\lambda}=D^{(\delta)}_\lambda(-u),\quad
G_{2,\lambda}=\frac{D^{(\delta)}_\lambda(-2u)D^{(\delta)}_\lambda(-u)}{D^{(\delta)}_\lambda(u)},
\]

\[
G_{3,\lambda}=D^{(\delta)}_\lambda(-3u)
\frac{D^{(\delta)}_\lambda(-u)D^{(\delta)}_\lambda(-2u)}
{D^{(\delta)}_\lambda(u)D^{(\delta)}_\lambda(2u)}.
\tag{5}
\]

The generic color fusion in [the block-trace note](same-edge-response.md) now gives

\[
\frac{W_{\lambda^a\mu^b}(\delta)}{\delta G_{3,\lambda}(\delta)}
=\frac{G_{b,\mu}}{G_{b,\lambda}}
\frac{A_s(0)A_s(3u-\delta)}{\delta A_s(2u)A_s(u-\delta)}.
\tag{6}
\]

Substitution of (3)–(4), followed by summing the transition residues, proves the exact contour identity

\[
\boxed{
K_{ab,\lambda}(\delta):=
\sum_{\mu/\lambda=\square}
\frac{W_{\lambda^a\mu^b}(\delta)}{\delta G_{3,\lambda}(\delta)}
=-p_b(\delta,u)\oint
\frac{Y^{(\delta)}_\lambda(z+bu-\delta)Y^{(\delta)}_\lambda(z-3u)}
{Y^{(\delta)}_\lambda(z)Y^{(\delta)}_\lambda(z-au-\delta)}
J_b(\delta,z)\,\frac{dz}{2\pi i}.
}
\tag{7}
\]

The contour encloses precisely the addable-content poles of $1/Y_\lambda^{(\delta)}(z)$. At each fixed $Q$ degree it can be taken to be $z=u\zeta$ with a fixed small circle in $\zeta$ for sufficiently large $u$. The additional factors are

\[
p_1=\frac{I_\delta(-u)}{\alpha},\qquad J_1=1,
\]

\[
p_2=\frac{I_\delta(-2u)I_\delta(-u)}{\alpha I_\delta(u)},\qquad
J_2=\frac{Y^{(\delta)}_\lambda(z-2u)Y^{(\delta)}_\lambda(z+u-\delta)}
{Y^{(\delta)}_\lambda(z-2u-\delta)Y^{(\delta)}_\lambda(z+u)}.
\tag{8}
\]

In particular, the $b=2$ mass-reflection correction cannot be discarded before differentiating. Formula (7) contains actual commuting diagonal transfer operators. It does not replace an entrywise Ext quotient by an inverse Ext operator.

## Coherent Lax derivative

Transport the Jack inner product to the fixed Hall space. In this space the Lax operator with the parameters of (1) is exactly

\[
\mathsf L_\delta=-\delta D+\sqrt\alpha\,\mathsf L_0,
\qquad De_n=ne_n,
\tag{9}
\]

where $\mathsf L_0$ has entries $\alpha_{-(j-i)}$ above the diagonal and $\alpha_{i-j}$ below it. Its transfer operator is $\pi_0(z-\mathsf L_\delta)^{-1}$ and has eigenvalue (1) in the transported Jack basis.

The rank-one factor $D^{(\delta)}_\lambda(-3u)$ is the diagonal matrix element of the Hall-space vertex

\[
\mathsf V_{-3u}(\delta)
=\exp\left(\frac{3u-\delta}{\sqrt\alpha}C\right)
\exp\left(-\frac{3u}{\sqrt\alpha}A\right),
\quad C=\sum_{k>0}\frac{\alpha_{-k}}k,\quad A=\sum_{k>0}\frac{\alpha_k}k.
\tag{10}
\]

Thus every product in (7) can be averaged in its normalized ordinary Gaussian trace, with no remaining sum over moving-basis derivatives.

Use the auxiliary variable $w$ in the Lax matrix, and put

\[
\sigma_Q(w)=-3\sum_{k>0}\frac{w^{-k}-Q^kw^k}{1-Q^k},
\qquad \eta_Q(w)=\sum_{k>0}\frac{Q^kw^k}{1-Q^k}.
\tag{11}
\]

These series converge on $1<|w|<|Q|^{-1}$. The coherent means under (10) give the scaled Lax matrix

\[
u^{-1}\mathsf L_\delta
=\mathsf T(\sigma_Q)
-\frac\delta u\bigl(D+\mathsf T(\eta_Q)\bigr)
+\frac{\sqrt\alpha}{u}\widehat X.
\tag{12}
\]

Here $\widehat X$ is linear in centered thermal Heisenberg modes. Its covariance is independent of $u$ and its mean is zero. The cancellation of $\sqrt\alpha$ against the coherent displacement makes the leading symbol in (12) independent of $\delta$.

For a compact set of nonzero $\kappa$, choose a fixed auxiliary annulus and then $|Q|$ sufficiently small that $|\sigma_Q|<|\kappa|$. Set

\[
F_\kappa(w)=\kappa-\sigma_Q(w),\quad
\ell(\kappa;Q)=\operatorname{CT}_w\log F_\kappa(w),\quad
\mathcal Y(\kappa;Q)=e^{\ell(\kappa;Q)}.
\tag{13}
\]

Write $f=\log F_\kappa$, $a=e^{-\Pi_{\ge0}f}$, $b=e^{-\Pi_{<0}f}$. The first coherent shape jet of the logarithmic inverse transfer profile is

\[
\boxed{
\mathcal J(\kappa;Q)
=\sum_{n>0}n\,a_n b_{-n}
+\operatorname{CT}_w\frac{\eta_Q(w)}{F_\kappa(w)}.
}
\tag{14}
\]

The first term is the negative-dispersion version of the Wiener–Hopf formula in [the Lax-response note](lax-profile-response.md). The second term is the bounded coherent-mean change in (12). In formal mass expansion, a single centered noise has zero expectation and each nonzero Wick contraction contributes at least $u^{-2}$. Consequently (14), divided by $u$, is the entire first shape jet at order $u^{-1}$, also for any fixed product of the profiles. No genus-one contraction is needed for the coefficient extracted below.

## Evaluated normalized coefficient

Define the classical ratio and its shape insertion by

\[
\mathcal R_{ab}^{\rm NS}(\zeta;Q)
=\frac{\mathcal Y(\zeta+b)\mathcal Y(\zeta-3)}
{\mathcal Y(\zeta)\mathcal Y(\zeta-a)},
\]

\[
\begin{aligned}
\Xi_{ab}(\zeta;Q)={}&
\mathcal J(\zeta+b)+\mathcal J(\zeta-3)
-\mathcal J(\zeta)-\mathcal J(\zeta-a)\\
&-\ell'(\zeta+b)+\ell'(\zeta-a)
 +\mathbf1_{b=2}\bigl(\ell'(\zeta-2)-\ell'(\zeta+1)\bigr).
\end{aligned}
\tag{15}
\]

The derivative terms in the second line are the explicit argument changes in (7)–(8). Also

\[
p_b(0,u)=1-\frac1{b^2u^2},\qquad
\partial_\delta p_b(0,u)=1+O(u^{-2}).
\]

Neither prefactor contains a term of order $u^{-1}$. Its derivative therefore cannot contribute to the Laurent constant: the undifferentiated profile trace has only even powers of $u^{-1}$ before the endpoint differential supplies $u$. Equations (7) and (12)–(15) give the complete rank-one normalized part

\[
\operatorname{CT}_{u=\infty}
\left.\partial_\delta\langle K_{ab,\lambda}(\delta)\rangle_{D^{(\delta)}(-3u),Q}\right|_0
=-\operatorname{Res}_{\zeta=0}
\mathcal R_{ab}^{\rm NS}(\zeta;Q)\Xi_{ab}(\zeta;Q).
\tag{16}
\]

There is one remaining, already evaluated normalization correction. Define

\[
\mathscr F_{ab}(\delta;Q)
=\frac{\sum_\lambda Q^{|\lambda|}G_{3,\lambda}(\delta)K_{ab,\lambda}(\delta)}
{\sum_\lambda Q^{|\lambda|}G_{3,\lambda}(\delta)}.
\]

The reflection factor in (5) has logarithmic derivative $-2u(S_1+S_2)$ at zero. Therefore the exact connected answer is

\[
\boxed{
\operatorname{CT}_{u=\infty}\mathscr F'_{ab}(0;Q)
=-\operatorname{Res}_{\zeta=0}\mathcal R_{ab}^{\rm NS}\Xi_{ab}
-2\mathscr C_{ab}(Q),
}
\tag{17}
\]

\[
\mathscr C_{ab}(Q)
=\operatorname{CT}_{u=\infty}
u\operatorname{Cov}_{\rm NO}\bigl(K_{ab,\lambda}(0),S_1+S_2\bigr).
\]

For an explicit evaluation of this last quantity use the original profile convention of [the shifted-current response](shift-current-response.md), equations (4)–(5):

\[
\mathscr C_{ab}(Q)
=\operatorname{Res}_{\xi=0}
\mathcal R_{ab}(\xi;Q)
\bigl(\mathcal D_1^{ab}(\xi;Q)+\mathcal D_2^{ab}(\xi;Q)\bigr).
\tag{18}
\]

The two profile conventions satisfy $\mathcal Y_{\rm NS}(\kappa)=-\mathcal Y_{\rm old}(-\kappa)$ and $\mathcal R_{ab}^{\rm NS}(\zeta)=\mathcal R_{ab}(-\zeta)$; the negative residue under this change accounts for the sign of the leading kernel in (7). Formula (18) retains the diagonal normalization rather than replacing a covariance by a raw expectation.

## Convergence and scope

Take a fixed small endpoint circle avoiding the nonzero shifts in (15). All its spectral arguments belong to a compact set disjoint from zero. The auxiliary annulus can be chosen uniformly so $|\sigma_Q|<|\kappa|$ for sufficiently small $|Q|$. Wiener–Hopf Fourier coefficients then decay geometrically on two nested circles. In particular, $\sum n a_n b_{-n}$ converges normally, and the second term of (14), the spectral derivatives in (15), and the endpoint residue in (16) are holomorphic in the same $Q$ disk. The covariance (18) is holomorphic by the previously proved thermal-kernel bound. This proves positive radius for (17), and hence an exponential bound for its Taylor coefficients.

To identify the physical sector, introduce an independent variable $x$ for $|\mu|-|\lambda|$. The normalized block partition function has

\[
[x]\log B_{ab}(\delta;Q,x)=\delta\,\mathscr F_{ab}(\delta;Q).
\]

It follows that the complete external one-box contribution to the connected response is

\[
[x]R_{ab}(Q,x)=-\operatorname{CT}_{u=\infty}\mathscr F'_{ab}(0;Q).
\tag{19}
\]

Thus (17)–(19) evaluate and bound all backgrounds in this sector. In the operator allocation, $C^2$ has no external-size-one matrix element, and the remaining term proportional to $C$ has zero Laurent constant because the normalized first-ribbon trace is odd in $u$. The previously evaluated linear-current terms can therefore be subtracted to isolate precisely the quartic connection contribution at external size one. The proof uses the one-box transition-residue identity (4); it does not extend without an additional identity to a general ribbon or to arbitrary two-transfer configurations. The complete same-edge response and the full rank-three series remain unresolved.
