# Evaluated profile trace

Date: 2026-11-15. Status: new all-size trace evaluations and a classical finite-part factorization, awaiting independent review. The complete two-defect response \(R_3\) remains unresolved.

## Result

The oriented Maya occupation trace and the proper rational observable

\[
\left\langle\partial_z\log\frac{Y_\lambda(z)}{z-1}\right\rangle_{\nu,Q}
\]

are evaluated below by explicit theta products and scalar contour integrals. For positive integer mass the occupation trace reduces to a single finite residue; at mass two it is the closed theta expression (7).

The parallel [classical-profile derivation](classical-profile.md) uses this exact kernel and connected Wick degree bounds to evaluate large-mass finite parts of nonlinear profile ratios, including the unbounded background sum. It also proves positive convergence radius for the resulting classical one-box ribbon trace. This note records the fixed-mass kernel, its proper-profile evaluation and the additional integer-mass simplification without repeating that derivation.

## Measure and convention

Let

\[
D_\lambda(\nu)=\prod_{\square\in\lambda}
\left(1-\frac{\nu^2}{h(\square)^2}\right),
\qquad
Z_\nu(Q)=P(Q)^{\nu^2-1},
\qquad P(Q)=\prod_{n\ge1}(1-Q^n),
\]

and define

\[
\langle F\rangle_{\nu,Q}
=Z_\nu(Q)^{-1}\sum_\lambda Q^{|\lambda|}D_\lambda(\nu)F_\lambda.
\]

For the current rank-three route, \(\nu=3u\) and \(Q=q^3\). The profile in [the ribbon note](ribbon-bound.md) has vacuum value \(Y_\varnothing(z)=z-1\). In terms of Maya occupation deviations

\[
\delta n_k(\lambda)=\mathbf1_{k\in M(\lambda)}-\mathbf1_{k<0},
\]

it satisfies

\[
\frac{Y_\lambda(z)}{z-1}
=\prod_{k\in\mathbb Z}
\left(\frac{z+k}{z-1+k}\right)^{\delta n_k(\lambda)}.
\tag{3}
\]

Only finitely many exponents are nonzero for each partition.

Define

\[
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\]

\[
\Theta_Q(x)=(x^{1/2}-x^{-1/2})
\prod_{n\ge1}\frac{(1-Q^nx)(1-Q^n/x)}{(1-Q^n)^2}.
\]

On \(|Q|<|z|<1\), use the convergent logarithm

\[
\log\vartheta_Q(z)
=-\sum_{n\ge1}\frac{z^n+Q^nz^{-n}}{n(1-Q^n)}.
\tag{4}
\]

Powers of theta ratios use this logarithm. A constant term is the scalar contour integral in an annulus where the indicated Laurent expansions converge, followed by formal continuation where needed.

## Exact occupation kernel

Let

\[
E_\lambda(x)=\sum_{i\ge1}x^{\lambda_i-i+1/2},
\qquad E_\varnothing(x)=\frac1{x^{1/2}-x^{-1/2}}.
\]

The difference is always a finite Laurent polynomial. Its normalized expectation is

\[
\boxed{
\mathcal F_\nu(x;Q):=\langle E_\lambda(x)\rangle_{\nu,Q}
=\frac1{\Theta_Q(x)}\operatorname{CT}_z
\left(\frac{\vartheta_Q(xz)}{\vartheta_Q(z)}\right)^\nu.
}
\tag{5}
\]

This follows from the [Carlsson–Okounkov Ext vertex formula](https://arxiv.org/html/0801.2565v3#S2.SS3). In a charge-zero fermionic Fock space, use the vertex

\[
V_\nu=\exp\left(\nu\sum_{n>0}\frac{\alpha_{-n}}n\right)
\exp\left(-\nu\sum_{n>0}\frac{\alpha_n}n\right).
\]

Its diagonal matrix element is \(D_\lambda(\nu)\). Bosonizing a fermion pair and evaluating the oscillator trace gives the explicit kernel

\[
\frac{\operatorname{Tr}_{0}(Q^H V_\nu\Psi(z)\Psi^*(w))}{Z_\nu(Q)}
=\frac1{\Theta_Q(z/w)}
\left(\frac{\vartheta_Q(z)}{\vartheta_Q(w)}\right)^\nu.
\tag{6}
\]

For completeness, for each oscillator the normalized trace of a normally ordered exponential is

\[
\frac{\operatorname{Tr}(Q^{nN}e^{A\alpha_{-n}}e^{B\alpha_n})}
{\operatorname{Tr}(Q^{nN})}
=\exp\left(\frac{nABQ^n}{1-Q^n}\right).
\]

Normal ordering \(V_\nu\) with the fermion-pair vertex yields the theta ratio in (6); the pair's quadratic contraction gives \(\Theta_Q(z/w)^{-1}\). Taking the common-mode constant term gives (5). This evaluates the trace rather than leaving it as an operator expression.

Initially one may choose \(|Q|<|w|<|z|<1\). Formula (5) continues to \(|Q|<|x|<|Q|^{-1}\), with the vacuum pole at \(x=1\). The difference \(\mathcal F_\nu-E_\varnothing\) is regular at that point. The square root is chosen near \(x=1\); multiplication by \(x^{-1/2}\) removes the half-integer powers.

At integer mass two the scalar constant term can also be evaluated explicitly:

\[
\mathcal F_2(x;Q)=\frac{2x^2\Theta'_Q(x)}{x^2-1}.
\tag{7}
\]

Indeed, for positive integer \(M\), the integrand in (5) satisfies \(R(Qz)=x^{-M}R(z)\), so its annular integral reduces to the pole at \(z=1\). For \(M=2\), use \(\vartheta'_Q(1)=-P(Q)^2\), \(\vartheta''_Q(1)=0\), and \(\vartheta_Q(x)=-\sqrt{x}P(Q)^2\Theta_Q(x)\) to obtain (7).

More explicitly, the all-integer-mass formula is

\[
\boxed{
\mathcal F_M(x;Q)
=\frac{1}{(x^M-1)\Theta_Q(x)}
\operatorname{Res}_{z=1}
\left(\frac{\vartheta_Q(xz)}{\vartheta_Q(z)}\right)^M\frac{dz}{z}.
}
\tag{7a}
\]

Choose a circle of radius between one and \(|Q|^{-1}\), and compare its integral with the circle obtained by multiplication by \(Q\). Only the order-\(M\) pole at one lies between them. The scaling relation gives the factor \(x^M-1\); the inner integral is the constant term in the defining annulus. Thus (7a) involves only derivatives through order \(M-1\) of explicit theta functions. Apparent singularities at nontrivial \(M\)-th roots of unity are removable, as follows from the original occupation trace.

## A proper rational profile average

Set

\[
G_\nu(x;Q)=x^{-1/2}\bigl(\mathcal F_\nu(x;Q)-E_\varnothing(x)\bigr)
=\sum_{k\in\mathbb Z}c_k(Q,\nu)x^k.
\]

Then \(c_k=\langle\delta n_k\rangle\). Differentiating (3) gives an evaluated proper rational observable:

\[
\boxed{
\left\langle\partial_z\log\frac{Y_\lambda(z)}{z-1}\right\rangle_{\nu,Q}
=\sum_k c_k(Q,\nu)
\left(\frac1{z+k}-\frac1{z-1+k}\right).
}
\tag{8}
\]

Equivalently, for \(z\notin\mathbb Z\), it is the explicit scalar integral

\[
\frac{i}{e^{2\pi iz}-1}\int_0^{2\pi}
e^{iz\theta}(1-e^{-i\theta})G_\nu(e^{i\theta};Q)\,d\theta.
\tag{9}
\]

There is no unevaluated partition or operator trace in (8)–(9). For fixed \(\nu\), these expressions converge for \(|Q|<1\), locally uniformly away from the displayed spectral poles. One direct majorant is

\[
|D_\lambda(\nu)|\le D_\lambda(i|\nu|),
\qquad
\sum_\lambda |Q|^{|\lambda|}D_\lambda(i|\nu|)
=P(|Q|)^{-1-|\nu|^2}.
\]

The rational observable in (8) grows at most linearly with \(|\lambda|\) on a compact spectral set avoiding the integers. Thus the majorant also justifies its summed expectation.

## Relation to the remaining response

The [classical-profile theorem](classical-profile.md) evaluates the Laurent constant of finitely many scaled rational-profile factors and the leading large-mass coefficient of the full one-box addition trace. The proper-profile expectation (8) is an evaluated linear observable; a logarithmic derivative of an expectation is generally different from the expectation of a logarithmic derivative.

The [completed qq-character identity](qq-profile.md) supplies a second exact nonlinear profile trace. In the rank-three notation, the two ribbon kernels satisfy

\[
R_2(z)=R_1(z-u)R_1(z),
\qquad
R_1(z)R_1(z+u)R_1(z+2u)
=\frac{Y(z-u)Y(z+5u)}{Y(z+2u)^2}.
\]

The last expression is the mass-\(3u\) qq-character root centered at \(z+2u\). These are exact links between the ribbon observable and a completed averaged identity. Averaging the completed product does not separately determine its factors.

The full connected \(R_3\) still requires subleading and two-insertion profile information, together with the sum over ribbon lengths. No evaluation of that complete response is claimed here.
