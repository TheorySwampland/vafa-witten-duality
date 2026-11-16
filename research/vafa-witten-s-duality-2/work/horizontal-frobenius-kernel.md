# Horizontal two-Frobenius kernel

Date: 2026-11-15. Status: exact all-size Durfee-two contribution to the horizontal matter two-jet, awaiting independent review. The unrestricted background is the content-deformed trace of [horizontal regularity](horizontal-regularity.md), not the undeformed Nekrasov–Okounkov measure. This note does not evaluate its connected finite part or claim convergence of the horizontal universal functions.

## Local parameter and background

Fix \(a=A/2\), put \(m=a+\delta\), and write \(x=h\), \(z=-h+\eta\). Keep the physical adjoint mass \(M\) explicit; the horizontal total-Chern integrand has \(M=1\). The released color is \(\lambda\), and the other color is \(\mu\).

The normalized background weight at \(\lambda=\varnothing\), \(\delta=\eta=0\), is

\[
\mathsf W_\mu
=q^{|\mu|}D_\mu(M/h)
\prod_{(i,j)\in\mu}
\frac{(A+h(i-j))^2-M^2}{A+h(i-j)},
\qquad
Z_{\rm bg}=\sum_\mu\mathsf W_\mu,
\tag{1}
\]

where \(D_\nu(t)=\prod_{H\in H(\nu)}(1-t^2/H^2)\). Write \(\langle\cdot\rangle_{\rm mat}\) for normalization by (1).

Use the physical self-dual profile \(\mathscr Y_\mu(v)\), with vacuum \(\mathscr Y_\varnothing(v)=v\), and define

\[
\mathscr Q_\mu(v)
=\frac{\mathscr Y_\mu(v+M)\mathscr Y_\mu(v-M)}
{\mathscr Y_\mu(v)^2}.
\tag{2}
\]

This profile equals \(h\mathcal Y_\mu(v/h)\) in the intrinsic hook convention of [the horizontal hook kernel](horizontal-hook-kernel.md). Its contents are \(j-i\). The fundamental factor instead uses \(i-j\); the distinction is kept below.

## Fundamental zero

Let \(\lambda\) have Durfee length two and Frobenius data

\[
(a_1,a_2\mid b_1,b_2),\qquad
a_1>a_2\ge0,\quad b_1>b_2\ge0.
\]

Put \(L_i=a_i+b_i+1\), so \(|\lambda|=L_1+L_2\). Its two diagonal boxes contribute exactly \(\delta\) and \(\delta+\eta\). Every other fundamental factor can be evaluated at zero for the total two-jet. The principal-hook decomposition therefore gives

\[
\boxed{
\prod_{(i,j)\in\lambda}
\bigl(\delta+h(i-j)+(j-1)\eta\bigr)
=\delta(\delta+\eta)(-1)^{a_1+a_2}
h^{|\lambda|-2}a_1!a_2!b_1!b_2!
+O((\delta,\eta)^3).
}
\tag{3}
\]

All tangent denominators and all unreleased-color factors are regular in \((\delta,\eta)\) at generic \((h,A,M)\). Thus their derivatives multiply the degree-two zero in (3) and first enter total degree three. The complete Durfee-two two-jet uses only their self-dual values.

## Cross-color factor

The generic first/second-argument Ext product is linear in the changed tautological character. In the convention used here,

\[
\frac{N_{\mu\lambda}^{(\eta)}(v)}{N_{\mu\varnothing}^{(\eta)}(v)}
=\prod_{s\in\lambda}\mathscr Y_\mu^{(\eta)}(v+c_s),
\qquad
c_s=(h-\eta)(j-1)-h(i-1).
\]

At \(\eta=0\), this gives the exact unordered cross-color adjoint ratio relative to the background:

\[
\frac{\mathsf C_{\lambda\mu}}{\mathsf C_{\varnothing\mu}}
=\prod_{s\in\lambda}\mathscr Q_\mu(A+h(j-i))
=\prod_{i=1}^2\prod_{k=-b_i}^{a_i}\mathscr Q_\mu(A+hk).
\tag{4}
\]

Indeed the cross Euler ratio is
\(N_{\mu\lambda}(A+M)N_{\mu\lambda}(A-M)/N_{\mu\lambda}(A)^2\). Dividing by its empty-color value and applying the product identity proves (4). The signed hook intervals in (4) partition the contents of \(\lambda\). There is no background-dependent interaction between the two Frobenius pairs.

## Cauchy determinant and hook interaction

Set

\[
t=M/h,\quad d_a=a_1-a_2,\quad d_b=b_1-b_2,\quad
U=a_1+b_2+1,\quad V=a_2+b_1+1.
\]

The vacuum Maya moves are \(p_i=-b_i-1\to q_i=a_i\). The finite Cauchy hook formula gives

\[
\frac1{H_\lambda}
=\frac1{a_1!a_2!b_1!b_2!}
\det\left[\frac1{a_i+b_j+1}\right]_{i,j=1}^2,
\]

\[
\det\left[\frac1{a_i+b_j+1}\right]
=\frac{d_ad_b}{L_1L_2UV},\qquad
\frac{H_{(a_1\mid b_1)}H_{(a_2\mid b_2)}}{H_\lambda}
=\frac{d_ad_b}{UV}.
\tag{5}
\]

For the diagonal Ext factor the two single-move Euler factors are multiplied by the universal cross correction

\[
\frac{(t^2-U^2)(t^2-V^2)}
{(t^2-d_a^2)(t^2-d_b^2)}.
\]

This follows directly from the finite Maya pair product

\[
\prod_{i,j}
\frac{(t-q_i+p_j)(t-p_i+q_j)}
{(t-q_i+q_j)(t-p_i+p_j)}:
\]

its diagonal terms are \(1-L_i^2/t^2\), and its two off-diagonal terms give the displayed correction. Combining this with (5) proves

\[
\boxed{
D_\lambda(t)=D_{(a_1\mid b_1)}(t)D_{(a_2\mid b_2)}(t)
\mathcal I_t(a_1,a_2;b_1,b_2),
}
\tag{6}
\]

\[
\boxed{
\mathcal I_t
=\left(\frac{d_ad_b}{UV}\right)^2
\frac{(t^2-U^2)(t^2-V^2)}
{(t^2-d_a^2)(t^2-d_b^2)}.
}
\tag{7}
\]

The individual hook weight is entirely explicit:

\[
D_{(a\mid b)}(t)
=\left(1-\frac{t^2}{(a+b+1)^2}\right)
\prod_{k=1}^a\left(1-\frac{t^2}{k^2}\right)
\prod_{k=1}^b\left(1-\frac{t^2}{k^2}\right).
\tag{8}
\]

The apparent poles of (7) cancel in the product (6), which is the original polynomial in \(t\). Formula (7) is used as a rational identity before any coincident-mass specialization.

There is an equivalent determinant form. With \(C_s=(1/(a_i+b_j+1+s))_{i,j=1}^2\),

\[
D_\lambda(t)
=\prod_{i=1}^2\left[
\prod_{k=1}^{a_i}(1-t^2/k^2)
\prod_{k=1}^{b_i}(1-t^2/k^2)\right]
\frac{\det(C_0)^2}{\det(C_t)\det(C_{-t})}
\frac1{(1-t^2/d_a^2)(1-t^2/d_b^2)}.
\tag{9}
\]

Thus the interaction is a finite Maya/Cauchy normalization, not an unspecified quotient of full partition weights.

## Complete Durfee-two kernel

Define the first-release hook kernel at fixed background by

\[
\mathcal K_{ab}^{\mu}(h,A,M;q)
=q^{a+b+1}(-1)^a h^{a+b}a!b!
D_{(a\mid b)}(M/h)
\prod_{k=-b}^{a}\mathscr Q_\mu(A+hk).
\tag{10}
\]

Its normalization includes the entire released hook size. Combining (3), (4), and (6) gives the full contribution of a Durfee-two partition:

\[
\boxed{
\mathsf W_{\lambda,\mu}
=\mathsf W_\mu\,\delta(\delta+\eta)
\mathcal K_{a_1b_1}^{\mu}\mathcal K_{a_2b_2}^{\mu}
\mathcal I_{M/h}(a_1,a_2;b_1,b_2)
+O((\delta,\eta)^3).
}
\tag{11}
\]

Here \(\mathsf W_{\lambda,\mu}\) includes \(q^{|\lambda|+|\mu|}\). No factor two or path multiplicity is present: decreasing Frobenius arms and legs specify each partition exactly once.

For reference, (10) has separated arm and leg weights. Put

\[
c_\mu=q\mathscr Q_\mu(A),
\]

\[
u_a=(-qh)^aa!\prod_{k=1}^a\left[(1-t^2/k^2)\mathscr Q_\mu(A+hk)\right],
\qquad
v_b=(qh)^bb!\prod_{k=1}^b\left[(1-t^2/k^2)\mathscr Q_\mu(A-hk)\right].
\]

Then

\[
\mathcal K_{ab}^{\mu}=c_\mu u_av_b
\left(1-\frac{t^2}{(a+b+1)^2}\right).
\tag{12}
\]

Consequently all nonseparable dependence of the two-pair release is the explicit rational interaction (7).

## Two-jet normalization and boundary

Set

\[
\mathcal D_2(\mu)=
\sum_{\substack{a_1>a_2\ge0\\b_1>b_2\ge0}}
\mathcal K_{a_1b_1}^{\mu}\mathcal K_{a_2b_2}^{\mu}
\mathcal I_{M/h}(a_1,a_2;b_1,b_2).
\]

The Durfee-two term of \(Z/Z_{\rm bg}\) is exactly
\(\delta(\delta+\eta)\langle\mathcal D_2\rangle_{\rm mat}\) modulo total degree three. Hence the requested response operator gives

\[
(\partial_\delta^2+2\partial_\delta\partial_\eta)
\bigl[\delta(\delta+\eta)\bigr]=4,
\]

and the raw Durfee-two contribution to the finite part is

\[
\boxed{-4\operatorname{CT}_{h=0}
h^2\langle\mathcal D_2\rangle_{\rm mat},\qquad M=1.}
\tag{13}
\]

The logarithm additionally contains the connected subtraction from first releases, the regular derivatives of the Durfee-one kernels, and the background response. Those terms are not included in (13). The background average in (13) retains the content factor (1); replacing it by the undeformed Gaussian NO average would change the problem.

Equations (7), (10), and (11) give an all-size explicit two-Frobenius kernel with the correct \(\delta(\delta+\eta)\) normalization. Its summation and matter-trace finite-part evaluation remain to be carried out together with the other two-jet terms.
