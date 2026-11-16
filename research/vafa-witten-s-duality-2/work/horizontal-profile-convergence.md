# Horizontal classical-profile convergence

Date: 2026-11-15. Status: a convergent solution of the exact classical principal-part Ward equation, awaiting independent review. This concerns the small-equivariant prepotential and its first normal response, not the divergent fixed-equivariant local partition function or the final horizontal residue.

## Exact equation and result

Use the source-content convention of [the matter Ward identity](horizontal-matter-ward.md). Put \(A=2a\), retain the physical adjoint mass \(M\), and define

\[
r_A(v)=\frac{(A+v)^2-M^2}{A+v}.
\]

That note proves the coefficientwise equation for the actual normalized classical background profile:

\[
\boxed{
Y(v)=v-q\,\operatorname{PP}_0
\left[r_A(v)\frac{Y(v-M)Y(v+M)}{Y(v)}\right],
\qquad Y(v)=v+O(qv^{-1}).
}
\tag{1}
\]

The projection keeps strictly negative Laurent powers on the central cluster. The proof uses the full growing-degree character and groups auxiliary diagrams at their content-zero corner; it does not truncate that character to two terms globally.

For \(A M\ne0\), equation (1) has a unique solution analytic in \(q\) near zero in an exterior Wiener algebra. It is jointly holomorphic in \(A,M\) on a neighborhood of any such fixed parameters. Its Taylor coefficients coincide with the geometric formal profile. The same assertion holds for its fixed spectral and mass derivatives on smaller domains.

## Banach-space proof

Choose

\[
0<\rho<\min\{|A|,|M|/3\}.
\]

Let \(\mathcal A_\rho\) be the Laurent Wiener algebra with norm

\[
\left\|\sum_{k\in\mathbb Z}a_kv^k\right\|_\rho
=\sum_{k\in\mathbb Z}|a_k|\rho^k,
\]

and let \(\mathcal A^-_\rho\) be its closed subspace of strictly negative powers. This subspace represents holomorphic functions outside the circle that vanish at infinity. The projection \(P_-\) has norm one. Write \(Y=v+u\), with \(u\in\mathcal A^-_\rho\).

For a negative monomial, expansion on the circle gives

\[
\|(v\pm M)^{-n}\|_\rho=(|M|-\rho)^{-n}.
\]

Hence the shift maps are bounded:

\[
\|u(v\pm M)\|_\rho
\le\vartheta\|u\|_\rho,
\qquad \vartheta=\frac\rho{|M|-\rho}<1.
\tag{2}
\]

Take \(0<b<1\) and restrict to \(\|u\|_\rho\le b\rho\). The geometric-series inverse yields

\[
\|(v+u)^{-1}\|_\rho\le\frac1{\rho(1-b)}.
\tag{3}
\]

The multiplier is also bounded:

\[
\|r_A\|_\rho
\le |A|+\rho+\frac{|M|^2}{|A|-\rho}=:R_0.
\]

Thus

\[
\mathcal T(u)=-qP_-\left[
r_A(v)\frac{(v-M+u(v-M))(v+M+u(v+M))}{v+u(v)}
\right]
\]

is a holomorphic map of this ball, with

\[
\|\mathcal T(u)\|_\rho\le |q|C_0,
\qquad
\|\mathcal T(u)-\mathcal T(\widetilde u)\|_\rho
\le |q|C_1\|u-\widetilde u\|_\rho.
\tag{4}
\]

Finite constants \(C_0,C_1\) follow directly from (2)–(3), the Wiener algebra product bound, and the inverse difference identity. They are locally uniform in \(A,M\). Taking \(|q|C_0<b\rho\) and \(|q|C_1<1\) proves existence and uniqueness by contraction. Equivalently the analytic implicit-function theorem applies at \((q,u)=(0,0)\), since the derivative in \(u\) of \(u-\mathcal T(u)\) is the identity there.

At formal degree \(q^n\), the right side of (1) depends only on preceding coefficients of \(u\). Therefore its formal solution is unique. The analytic Taylor solution must equal the already identified geometric classical profile, not a different solution selected by a cut assumption.

Using a slightly smaller Wiener circle than the desired spectral domain gives uniform bounds for every fixed spectral derivative. The same argument on a small compact mass neighborhood gives holomorphic mass derivatives by Cauchy's formula.

## Baseline prepotential

Let \(f(a,M;q)=F_0(a,a,M;q)\). For the finite-partition profile,

\[
Y_h(v)=v-\frac{h^2|\mu|}{v}+O(v^{-2}).
\]

Since \(F_0=-\lim h^2\log Z_{\rm base}\) on the self-dual slice, its exact formal size identity is

\[
\boxed{q\partial_q f(a,M;q)=[v^{-1}](Y(v)-v),\qquad f(a,M;0)=0.}
\tag{5}
\]

The coefficient functional is continuous on \(\mathcal A^-_\rho\). Equation (5) therefore evaluates the baseline prepotential by an analytic primitive and proves its positive radius in \(q\), locally uniformly at generic masses. Its required fixed mass derivatives, including the total diagonal second derivative, are analytic on smaller domains.

## First normal response

The cross-Ext profile used by the marked response is

\[
\mathcal Y(v)=-Y(-v).
\]

This reflection is necessary because the content-deformed measure is asymmetric. Suppose also \(A^2\ne M^2\), and decrease \(\rho\) so that the marked spectral arguments \(A,A-M,A+M\) stay outside its disk. Then

\[
\Phi(v;Q)=\frac{\mathcal Y(v-M;Q)\mathcal Y(v+M;Q)}{\mathcal Y(v;Q)^2}
\]

is jointly analytic near the arguments required in the first normal period. The equation

\[
\xi+w(\xi^2-M^2)\Phi(A+\xi;Q)=0,\qquad \xi(0;Q)=0,
\]

has a unique jointly holomorphic solution near \((w,Q)=(0,0)\), since its \(\xi\)-derivative there is one. The exact all-background formula [proved in the hook-response note](horizontal-hook-response.md) is

\[
\boxed{
g(a,M;q)=F_{0,m}(a,a,M;q)
=\left[
\int_A^\infty\log\frac{\mathcal Y(v;Q)}v\,dv
+\int_0^w\xi(t;Q)\frac{dt}{t}
\right]_{w=Q=q}.
}
\tag{6}
\]

The first integral is the convergent inverse-mass primitive, on a path in the exterior domain; its integrand is \(O(v^{-2})\). The second is analytic because \(\xi=O(w)\). Thus (6) and its fixed total mass derivative \(g'\) have positive convergence radius at generic \(A,M\), including physical \(M=1\) away from the indicated exceptional mass loci.

## Boundary

The theorem proves convergence of the classical profile, baseline prepotential, and first normal prepotential response. It does not justify termwise convergence of the fixed-\(h\) partition sum; [the factorial-growth theorem](horizontal-divergence.md) shows why that assertion would be false.

It also does not evaluate \(H\), \(G_1\), \(G_2\), or the combined marked response \(F_{0,mm}+2H_m\). Their first shape jet and connected covariance remain to be extracted from the actual content-deformed state. Finally, the physical Mochizuki residue uses the singular mass variable \(a=s\) and the substitution \(q=Q/s\). Uniform control through that residue is a separate requirement; convergence at fixed generic mass does not establish the horizontal VW theorem.
