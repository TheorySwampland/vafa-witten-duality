# Horizontal hook scalar and finite jet

Date: 2026-11-15. Status: exact hook summation and a positive-radius theorem for every fixed Laurent jet, awaiting independent review. The physical cross-color factor is retained in the theorem. The complete background trace and the ordinary fixed-equivariant-parameter series are not claimed to converge.

## Physical hook theorem

Use physical adjoint mass \(M\), framing gap \(A_0=2a\), and self-dual parameters \((h,-h)\). Assume

\[
A_0\ne0,\qquad A_0^2\ne M^2.
\]

Fix a background partition \(\mu\) in the other color. Let \(K_\mu(q,h)\) be the sum over every released hook in the first fundamental-mass derivative, divided by the unreleased background weight. The exact cross-color kernel is the one in [the hook-kernel note](horizontal-hook-kernel.md). Then

\[
\boxed{
K_\mu(q,h)=\sum_{j\ge-2}h^jK_{\mu,j}(q),
\qquad K_{\mu,j}(q)\text{ is holomorphic for }|q|<\rho.
}
\tag{1}
\]

Here \(\rho>0\) can be chosen independently of \(\mu\) and of the fixed jet index \(j\). The constants in coefficient bounds depend on the jet. More precisely, after decreasing \(\rho\),

\[
\boxed{
|[q^n]K_{\mu,j}(q)|
\le C_j(1+|\mu|)^{j+2}\rho^{-n},\qquad j\ge-2.
}
\tag{2}
\]

All expansions in \(h\) are coefficientwise in \(q\). The original hypergeometric series are used formally; their ordinary fixed-\(h\) convergence is unnecessary and is not asserted. Formula (1) concerns the hook release component, not every contribution to the total mass derivative.

## Elementary scalar

For \(\lambda=(A+1,1^L)\), put \(k=A+L+1\) and \(u=M/h\). Its hook multiset is \(\{k\}\sqcup\{1,\ldots,A\}\sqcup\{1,\ldots,L\}\). Thus its NO weight multiplied by the first fundamental derivative is exactly

\[
s_{A,L}
=h^{A+L}(-1)^A\left(1-\frac{u^2}{k^2}\right)g_A(u)g_L(u),
\qquad
g_n(u)=\frac{(1-u)_n(1+u)_n}{n!}.
\tag{3}
\]

Without the cross-color factor, there is a closed signed convolution:

\[
\sum_{A+L=2n}(-1)^Ag_Ag_L
=\binom{2n+1}{n}(1-u)_n(1+u)_n,
\qquad
\sum_{A+L=2n+1}(-1)^Ag_Ag_L=0.
\tag{4}
\]

For a direct proof, \(G(x)=\sum g_nx^n\) solves
\(x^2G''+(3x-1)G'+(1-u^2)G=0\). Apply this equation to \(G(x)\) and \(G(-x)\), and eliminate their mixed derivatives. If \(c_N=[x^N]G(x)G(-x)\), the result is

\[
c_{N+2}=\frac{N+3}{N+4}
\bigl(N(N+4)+4(1-u^2)\bigr)c_N.
\]

Together with \(c_0=1\), \(c_1=0\), this proves (4). Consequently the sum omitting the cross factor equals

\[
\sum_{A,L\ge0}q^{A+L+1}s_{A,L}
=q\sum_{n\ge0}\binom{2n+1}{n}q^{2n}
\prod_{j=1}^n(j^2h^2-M^2)
\left(1-\frac{M^2}{h^2(2n+1)^2}\right).
\tag{5}
\]

For \(z=-M^2q^2\) and \(C(z)=(1-\sqrt{1-4z})/(2z)\), its Laurent constant is

\[
q\left[\frac2{\sqrt{1-4z}}-C(z)
+\frac{z}{3(1-4z)^{3/2}}\right].
\tag{6}
\]

This auxiliary identity exhibits the cancellation explicitly. It is not the physical hook sum, since it omits the cross-color tangent factor. The following argument includes that factor.

## Physical vacuum cross factor

Write \(t=A_0/h\). For an empty background, the full cross factor is

\[
\left(1-\frac{u^2}{t^2}\right)
\frac{(1+t-u)_A(1+t+u)_A}{(1+t)_A^2}
\frac{(1-t-u)_L(1-t+u)_L}{(1-t)_L^2}.
\tag{7}
\]

Let \(\theta=q\partial_q\) and define the formal series

\[
F_h(q)={}_4F_2\left(
\begin{matrix}1-u,1+u,1+t-u,1+t+u\\1+t,1+t\end{matrix};-qh\right).
\tag{8}
\]

The leg series is exactly \(F_{-h}(q)\). Hence the physical vacuum hook sum is

\[
\boxed{
K_\varnothing
=q\left(1-\frac{M^2}{A_0^2}\right)
\left[1-\frac{M^2}{h^2}(\theta+1)^{-2}\right]
\bigl(F_hF_{-h}\bigr).
}
\tag{9}
\]

The inverse Euler operator multiplies \(q^n\) by \((n+1)^{-2}\). It preserves holomorphic germs and introduces no small denominator.

The coefficient recurrence of (8) gives the exact differential equation

\[
\boxed{
\left\{
h\theta(h\theta+A_0)^2
+q\bigl((h\theta+h)^2-M^2\bigr)
\bigl((h\theta+h+A_0)^2-M^2\bigr)
\right\}F_h=0.
}
\tag{10}
\]

This equation, rather than convergence of the formal \({}_4F_2\), controls the Laurent jets.

## WKB transport

Define

\[
p(\eta,q)=\eta(\eta+A_0)^2
+q(\eta^2-M^2)((\eta+A_0)^2-M^2).
\tag{11}
\]

Since \(p(0,0)=0\) and \(p_\eta(0,0)=A_0^2\ne0\), the branch \(\eta(q)\) with \(\eta(0)=0\) is holomorphic near zero. Choose a common disk on which \(p_\eta(\eta(q),q)\), \(A_0+\eta(q)\), and \(A_0+\eta(q)\pm M\) are nonzero.

Equation (10) has a unique normalized formal WKB solution

\[
\log F_h(q)=h^{-1}S_0(q)+S_1(q)+hS_2(q)+h^2S_3(q)+\cdots,
\qquad S_j(0)=0,
\tag{12}
\]

whose every \(S_j\) is holomorphic on that disk. Here \(\theta S_0=\eta\).

To see this directly, set \(w=h\theta\log F_h\), divide (10) by \(F_h\), and expand in \(h\). At leading order the equation is \(p(w,q)=0\). At each successive order the new coefficient \(w_j\) occurs as \(p_\eta(\eta,q)w_j\); derivatives of \(w_j\) carry an additional factor of \(h\). Thus the transport equation determines \(w_j\) algebraically from derivatives of previously known holomorphic functions. Its value at \(q=0\) is zero, and \(S_j=\theta^{-1}w_j\), normalized at zero, is holomorphic. Uniqueness of the \(q\)-coefficient recurrence in (10) identifies this WKB solution with (8) in \(\mathbb C((h))[[q]]\).

The two actions now cancel exactly:

\[
F_hF_{-h}
=\exp\left(2S_1+2h^2S_3+2h^4S_5+\cdots\right).
\tag{13}
\]

Every fixed coefficient on the right is holomorphic in the same disk. Equation (9) proves (1) for \(\mu=\varnothing\). In particular its Laurent constant has the explicit transport evaluation

\[
K_{\varnothing,0}
=q\left(1-\frac{M^2}{A_0^2}\right)
\left[e^{2S_1}-2M^2(\theta+1)^{-2}(S_3e^{2S_1})\right].
\tag{14}
\]

## Exact background dressing

The endpoint factorization in [the hook-kernel note](horizontal-hook-kernel.md), equation (10), reduces an arbitrary fixed background to finite rational Euler operators. Define

\[
P_\mu(v;h)=\prod_{i=1}^{\ell(\mu)}
\frac{v+h(i-\mu_i)}{v+hi},\qquad
C_\mu(v;h)=\frac{P_\mu(v;h)^2}
{P_\mu(v-M;h)P_\mu(v+M;h)}.
\tag{15}
\]

For arm and leg lengths \((A,L)\), the extra background factor relative to (7) is

\[
\frac{C_\mu(A_0+hA;h)}{C_\mu(A_0-h(L+1);h)}.
\]

Consequently the full physical sum is exactly

\[
\boxed{
\begin{aligned}
K_\mu={}&q\left(1-\frac{M^2}{A_0^2}\right)
\left[1-\frac{M^2}{h^2}(\theta+1)^{-2}\right]\mathcal B_\mu,\\
\mathcal B_\mu={}&
\bigl[C_\mu(A_0+h\theta;h)F_h\bigr]
\bigl[C_\mu(A_0-h(\theta+1);h)^{-1}F_{-h}\bigr].
\end{aligned}
}
\tag{16}
\]

Each Euler operator acts on its own factor before the two factors are multiplied. Rational Euler operators are interpreted by their diagonal action on \(q^n\). This convention fixes their order without any contour ambiguity.

Conjugate the first operator by the WKB exponential in (12), and the second by its \(-h\) counterpart. Their leading spectral argument is \(A_0+\eta(q)\) in both cases. Their rational denominators therefore have nonzero leading terms on the disk already chosen after (11). Each has a well-defined expansion in nonnegative powers of \(h\), with holomorphic coefficients. Since \(C_\mu(v;h)=1+O(h)\), the leading amplitude is one. Multiplication cancels the two WKB actions as before, so \(\mathcal B_\mu\) has only nonnegative powers of \(h\). Equation (16) proves the pole bound and holomorphy in (1).

The dependence on \(\mu\) can also be controlled at fixed jet order. In the logarithm of \(P_\mu\), the coefficient of \(h^d\) is a rational multiple of

\[
\sum_i\bigl((i-\mu_i)^d-i^d\bigr),
\]

whose absolute value is at most \(C_d(1+|\mu|)^d\). At total order \(h^j\), only products with total such degree at most \(j\) occur. Conjugation by the vacuum WKB solution introduces derivatives and mass-dependent rational functions, but no additional \(\mu\)-dependence or negative power of \(h\). Thus \([h^j]\mathcal B_\mu\) is bounded on a smaller fixed circle by \(C_j(1+|\mu|)^j\). Formula (16), followed by Cauchy's coefficient estimate, proves (2).

## Boundary

This theorem includes the full cross-color interaction with any fixed background and gives a common positive radius for every fixed Laurent jet of the released-hook kernel. It does not justify exchanging this jet extraction with the unrestricted background trace. The background weight itself has pole order growing with \(|\mu|\), so extracting a fixed final Laurent coefficient can sample increasingly high kernel jets. The constants and polynomial degree in (2) then also grow. Controlling that coupled sum remains a separate problem.

The result also does not assert ordinary convergence at fixed nonzero \(h\). The formal hypergeometric representation and the analytic fixed-jet statement are distinct, and the latter remains valid when the former has zero ordinary radius.
