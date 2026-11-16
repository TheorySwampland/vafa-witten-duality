# Horizontal marked vertex

Date: 2026-11-15. Status: exact generic-shape vertex and complete marked two-jet reduction, awaiting independent review. The content-deformed background trace and the horizontal residue remain unevaluated. No convergence assertion is made.

## Result and convention

Fix the framing difference \(A=2a\), put \(m=a+\delta\), and write

\[
x=h,\qquad z=-h+\eta,\qquad
e=\eta/h,\qquad \alpha=1-e.
\]

The physical adjoint mass is \(M\), with the horizontal total-Chern specialization \(M=1\). Throughout, derivatives in \(\delta\) hold \(A\) fixed. The target marked response is

\[
\mathcal L=\partial_\delta^2+2\partial_\delta\partial_\eta.
\]

The exact fundamental insertion is a vacuum Ext matrix element at generic shape. In the orthonormal Hall gauge it is the pure creation state

\[
\boxed{
|K(\delta,\eta)\rangle
=\exp\left(-\frac{\delta}{h\sqrt\alpha}C\right)|0\rangle,
\qquad C=\sum_{n>0}\frac{\alpha_{-n}}n.
}
\tag{1}
\]

Thus \(\mathcal L|K\rangle|_0=h^{-2}(C^2-C)|0\rangle\). This is a finite fermion-degree statement: \(C\) is a bilinear, and \(C^2\) has at most four fermion fields. It is not a truncation of the mode or instanton sums. The regular dressing still has a genuine first derivative. Equations (8)–(12) below give its physical box formula, its Jack connection, and the exact connected response.

## Generic fundamental identity

For a box in \(\mu\), set

\[
E_{\mu\lambda}=-h\ell_\lambda+(-h+\eta)(A_\mu+1),
\]

\[
N^\eta_{\mu\lambda}(t)
=\prod_{\mu}(t+E_{\mu\lambda})
\prod_{\lambda}(t-E_{\lambda\mu}+\eta).
\tag{2}
\]

Let \(\Delta_\lambda=N^\eta_{\lambda\lambda}(0)\). The first-color fundamental factor is

\[
P_\lambda(\delta,\eta)
=\prod_{(i,j)\in\lambda}
\bigl(\delta+h(i-j)+(j-1)\eta\bigr).
\]

Reversing the box order within each row proves the exact identity

\[
\boxed{
P_\lambda(\delta,\eta)=N^\eta_{\lambda\varnothing}(\delta-\eta).
}
\tag{3}
\]

Indeed the factor on the right for row \(i\) is
\(\delta+h(i-1-A_\lambda)+\eta A_\lambda\), and \(A_\lambda\) runs through \(0,\ldots,\lambda_i-1\). The second-color fundamental is correspondingly
\(N^\eta_{\mu\varnothing}(A+\delta-\eta)\). Along the useful diagonal \(\delta=\eta\), the two masses are exactly \(0\) and \(A\), respectively. Changing \(\delta\) here does not move the Coulomb difference.

For completeness, let \(J_\lambda^{(\alpha)}\) be integral Jack polynomials with scalar product
\(\langle p_\rho,p_\rho\rangle_\alpha=z_\rho\alpha^{\ell(\rho)}\). Their norm is

\[
j_\lambda(\alpha)=\prod_{\square\in\lambda}
(\alpha A+\ell+1)(\alpha(A+1)+\ell),
\qquad
\Delta_\lambda=(-1)^{|\lambda|}h^{2|\lambda|}j_\lambda(\alpha).
\tag{4}
\]

The Jack evaluation and Cauchy identities give

\[
P_\lambda(\delta,\eta)
=(-h)^{|\lambda|}J_\lambda^{(\alpha)}[p_n=-\delta/h].
\]

These identities are [Stanley, Proposition 2.1 and Theorems 5.4 and 5.8](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf). Transporting the Jack metric to Hall space, then applying the degree sign \((-1)^{L_0}\), yields (1). More explicitly, if \(S(e)\) has columns the transported orthonormal Jack vectors, its moving-basis coefficient is

\[
\langle\lambda|S(e)^\dagger K(\delta,\eta)\rangle
=\frac{N^\eta_{\lambda\varnothing}(\delta-\eta)}
{(-1)^{|\lambda|}h^{|\lambda|}\sqrt{j_\lambda(\alpha)}}.
\tag{5}
\]

The square root is the formal branch equal to the ordinary hook product at \(e=0\). In the fixed Nakajima gauge before this degree/norm normalization, the same operator is
\(\exp[-\delta C_h/(h\alpha)]\), with \(C_h=\sum h^{-n}p_n/n\). That current must not be substituted for the bare \(C\) in (1) while retaining the Hall dressing below.

## Exact dressing pairing

The unordered cross-color adjoint factor is

\[
\mathscr C_{\lambda\mu}^\eta(A,M)
=\frac{N^\eta_{\mu\lambda}(A+M)
N^\eta_{\mu\lambda}(A-M-\eta)}
{N^\eta_{\mu\lambda}(A)
N^\eta_{\mu\lambda}(A-\eta)}.
\tag{6}
\]

This retains both shape-dependent mass arguments. The self factors are \(D_\nu(M)=N^\eta_{\nu\nu}(M)/\Delta_\nu\). Define a covector by its moving-Hall components:

\[
\mathscr H_\lambda(\delta,\eta)
=\sum_\mu q^{|\mu|}
\frac{N^\eta_{\lambda\lambda}(M)}
{h^{|\lambda|}\sqrt{j_\lambda(\alpha)}}
\frac{N^\eta_{\mu\mu}(M)}{\Delta_\mu}
\mathscr C_{\lambda\mu}^\eta(A,M)
N^\eta_{\mu\varnothing}(A+\delta-\eta).
\]

Put \(\mathscr H^{\rm fix}=\mathscr H^{\rm mov}S(e)^\dagger\). Direct multiplication of (5) proves

\[
\boxed{
Z(\delta,\eta)
=\mathscr H^{\rm fix}(\delta,\eta)q^{L_0}|K(\delta,\eta)\rangle,
\qquad
Z_{\varnothing}(\delta,\eta)
=\mathscr H^{\rm fix}(\delta,\eta)|0\rangle.
}
\tag{7}
\]

The second expression is the original partition sum restricted to \(\lambda=\varnothing\). This is a covector-state pairing, not an inverse of an Ext operator. The unrestricted \(\mu\) sum remains in the regular covector. Its \(q\)-degree has not been absorbed into a fictitious oscillator-Gaussian average.

## Genuine regular derivative

All the physical first variations can be written as finite box sums at each pair of partitions. At \(\eta=0\), put

\[
\mathfrak d_{\mu\lambda}(t)
=\left.\partial_\eta\log N^\eta_{\mu\lambda}(t)\right|_0
=\sum_{\mu}\frac{A_\mu+1}{t-hh_{\mu\lambda}}
-\sum_{\lambda}\frac{A_\lambda}{t+hh_{\lambda\mu}},
\]

\[
\mathfrak l_{\mu\lambda}(t)
=\partial_t\log N^0_{\mu\lambda}(t),
\qquad h_{\mu\lambda}=A_\mu+\ell_\lambda+1.
\]

The complete cross-factor score is

\[
\mathfrak c_{\lambda\mu}
=\mathfrak d_{\mu\lambda}(A+M)
+\mathfrak d_{\mu\lambda}(A-M)-2\mathfrak d_{\mu\lambda}(A)
-\mathfrak l_{\mu\lambda}(A-M)+\mathfrak l_{\mu\lambda}(A).
\tag{8}
\]

The last two terms differentiate the explicit \(-\eta\) shifts in (6). They would be absent in an incorrect fixed-mass cross-factor variation.

Let \(R_{\lambda\mu}\) denote the summand in \(\mathscr H_\lambda\) at \(\delta=\eta=0\), excluding \(q^{|\mu|}\). Differentiate along \(\delta=\eta=he\), and use a dot for \(d/de\). Then

\[
\boxed{
\dot{\mathscr H}^{\rm mov}_\lambda
=\sum_\mu q^{|\mu|}R_{\lambda\mu}\Lambda_{\lambda\mu},
}
\]

\[
\boxed{
\begin{aligned}
\Lambda_{\lambda\mu}=h\Big[&
\mathfrak d_{\lambda\lambda}(M)
-\tfrac12\mathfrak d_{\lambda\lambda}(0)
+\mathfrak d_{\mu\mu}(M)-\mathfrak d_{\mu\mu}(0)\\
&+\mathfrak c_{\lambda\mu}
+\mathfrak d_{\mu\varnothing}(A)\Big].
\end{aligned}
}
\tag{9}
\]

The half coefficient is the derivative of the moving norm in the first-color dressing. The second-color Euler denominator contributes its full coefficient. Its fundamental mass \(A+\delta-\eta\) is constant along this diagonal, giving precisely the final shape derivative in (9). Equivalently, reversing each row gives

\[
\mathfrak d_{\mu\varnothing}(A)
=\sum_{(i,j)\in\mu}\frac{j}{A+h(i-j)}.
\]

Thus (9) includes the first-color self factor, the unrestricted background self factor, the cross factor, and the background fundamental derivative. It uses physical \(M\), which is set to one for the horizontal integrand. No adjoint derivative is induced by \(\delta\) at fixed framing.

The derivative of the fixed covector also contains the Jack connection. With the conventions of [the Jack-connection note](jack-connection.md),

\[
S'(0)=\Omega,\qquad
\Omega=\tfrac12(\mathcal N_<-\mathcal N_>),\qquad
\mathcal N=\sum_{n>0}\alpha_{-n}\alpha_n/n,
\]

\[
\boxed{
\mathscr H_1^{\rm fix}
=\dot{\mathscr H}^{\rm mov}-\mathscr H_0\Omega.
}
\tag{10}
\]

Although \(\Omega|0\rangle=0\), its action on \(C|0\rangle\) is not zero. The \(\mu\)-shape dependence in (9) comes from differentiating its full physical fixed-point weight. If that sum is further factorized into fermion operators, the derivatives of those operators must reproduce these terms; individual moving-basis pieces may not be dropped.

## Connected marked two-jet

Set \(B(\delta,\eta)=Z/Z_{\varnothing}\). Since the fundamental factor forces \(\lambda=\varnothing\) at \(\delta=0\), one has \(B(0,\eta)=1\). Therefore

\[
\mathcal L\log B\big|_0
=h^{-2}\left.\frac{d^2}{de^2}\log B(he,he)\right|_{e=0}.
\]

Write

\[
Z_0=\mathscr H_0|0\rangle,\qquad
A_0=\frac{\dot{\mathscr H}^{\rm mov}|0\rangle}{Z_0},\qquad
F=-\frac{\mathscr H_0q^{L_0}C|0\rangle}{Z_0}.
\]

Differentiating the exact pairing (7) gives

\[
\boxed{
\mathcal L\log B\big|_0
=\frac1{h^2}\left[
\frac{\mathscr H_0q^{L_0}(C^2-C)|0\rangle
-2\mathscr H_1^{\rm fix}q^{L_0}C|0\rangle}{Z_0}
-2A_0F-F^2\right].
}
\tag{11}
\]

This combines the one-Durfee-pair second response and the two-Durfee-pair sector, with their empty-color normalization and connected subtraction. The full local target also contains the separate background response \(\mathcal L\log Z_{\varnothing}\). Equation (11) must not be identified with that full response without adding it.

## Explicit marked connection

The only connection state needed in (11) admits an all-size bilinear evaluation. Use integer Maya modes with
\(\psi_p\psi^*_{-l-1}|0\rangle=(-1)^l|(p+1,1^l)\rangle\). For \(p,l\ge0\), put \(N=p+l+1\) and

\[
k_{p,l}=\frac1{2N}\left(H_p-H_l+\frac{2p+1}{N}\right),
\qquad H_0=0,
\]

\[
\mathcal K=-\sum_{p,l\ge0}k_{p,l}\psi_p\psi^*_{-l-1}.
\]

Then

\[
\boxed{
\Omega C|0\rangle
=\left(\tfrac12C^2+\tfrac12C+\mathcal K\right)|0\rangle.
}
\tag{12}
\]

One proof differentiates the normalized Jack evaluation in (5) independently in \(\delta/h\) and \(\eta/h\). A hook has first marked coefficient \((-1)^p/N\) before the degree sign, while its mixed coefficient uses the reciprocal-content sum and the norm derivative. For Durfee length two, the diagonal factor is \((\delta/h)(\delta/h+\eta/h)\), so its mixed coefficient is half its second normal coefficient. Longer Durfee length contributes zero to this jet. These identities give (12) for every partition, without a finite-degree comparison.

For explicit normalization, the hook norm contribution is

\[
-\partial_e\log\sqrt{j_{(p+1,1^l)}(1-e)}\big|_0
=p+\tfrac12(H_l-H_p)+\frac{2p+1}{2N}.
\]

Substitution with the hook fundamental derivative gives precisely \(k_{p,l}\). The scalar generating kernel is

\[
\sum_{p,l\ge0}k_{p,l}x^py^l
=\frac{\log^2((1-y)/(1-x))}{4(x-y)}
+\frac12(2x\partial_x+1)
\frac{\operatorname{Li}_2(x)-\operatorname{Li}_2(y)}{x-y}.
\tag{13}
\]

The diagonal singularities are removable, and the kernel is holomorphic on \(|x|,|y|<1\). Formula (12) therefore specifies a genuine finite fermion-degree contact state, including its complete infinite mode sum.

Combining (10) and (12), the numerator in (11) becomes

\[
\boxed{
2\mathscr H_0q^{L_0}(C^2+\mathcal K)|0\rangle
-2\dot{\mathscr H}^{\rm mov}q^{L_0}C|0\rangle.
}
\tag{14}
\]

This form has no unspecified Jack connection matrix element on the marked vacuum. Its remaining regular derivative is exactly the physical box score (9).

## Direct hook interpretation

The genuine one-Durfee-pair derivative can also be read without choosing a Fock gauge. For \(\lambda=(p+1,1^l)\), let

\[
c_\lambda=(-1)^p p!l!h^{p+l}.
\]

Along \(\delta=\eta=t\), direct multiplication gives

\[
P_\lambda(t,t)
=t c_\lambda\left[1+
\frac{t}{h}(H_l-H_p-p)+O(t^2)\right].
\tag{15}
\]

After dividing the complete fixed-point weight by \(t\), its logarithmic derivative at zero is

\[
\boxed{
\frac{H_l-H_p-p}{h}
+\sum_{(i,j)\in\mu}\frac{j}{A+h(i-j)}
+\sum_{\nu=\lambda,\mu}
\bigl(\mathfrak d_{\nu\nu}(M)-\mathfrak d_{\nu\nu}(0)\bigr)
+\mathfrak c_{\lambda\mu}.
}
\tag{16}
\]

In particular, the first-color self-factor derivative and the cross-shape derivative do not vanish. Formula (16) is the raw physical counterpart of (9), (12), and the creation-state derivative; the different half-norm allocation in (9) is compensated in that assembled expression.

## Remaining trace

The background at \(\delta=\eta=0\) is the content-deformed NO trace identified in [horizontal regularity](horizontal-regularity.md), equation (15). It is a product of fermion-bilinear exponentials with a diagonal content potential. It is not the Heisenberg Gaussian state used in the adjoint-only calculation. At fixed charge, a fermion determinant evaluation must also retain the charge projection or its fugacity extraction.

Equations (1), (7), (9), and (11)–(14) complete the requested formal marked-vertex reduction. They retain the physical mass, the two shifted cross arguments, all regular first variations, and the Jack correction. What remains is the evaluation of these dressed finite-fermion insertions in the content-deformed background, followed by the required mass finite part and Mochizuki residue. No analytic bound, period formula, or horizontal VW equality follows merely from finite fermion degree.
