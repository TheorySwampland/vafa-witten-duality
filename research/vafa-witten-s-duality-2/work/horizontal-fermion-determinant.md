# Horizontal finite fermion determinant

Date: 2026-11-15. Status: exact formal determinant and Cauchy-kernel reduction, awaiting independent review. This note evaluates the operator structure of the proposed horizontal baseline trace. It does not prove its small-equivariant-parameter asymptotics or the general horizontal Vafa–Witten formula.

## Trace and scope

Let the charge-zero partition basis be $|\lambda\rangle$, with $L_0|\lambda\rangle=|\lambda||\lambda\rangle$, and put

$$
V_t=\exp\left(t\sum_{j\ge1}\frac{\alpha_{-j}}j\right)
\exp\left(-t\sum_{j\ge1}\frac{\alpha_j}j\right),
\qquad
D_r|\lambda\rangle=r_\lambda|\lambda\rangle,
\qquad
r_\lambda=\prod_{(i,j)\in\lambda}r(j-i).
\tag{1}
$$

The object considered here is

$$
Z(q)=\operatorname{Tr}_{\mathcal F_0}(q^{L_0}V_tD_r)
=\sum_\lambda q^{|\lambda|}r_\lambda\langle\lambda|V_t|\lambda\rangle.
\tag{2}
$$

Everything below is an identity of formal $q$-series over the coefficient field of the parameters. There is a finite-dimensional determinant computing every coefficient. No infinite-dimensional trace-class assertion is needed.

The horizontal specialization motivating the note is

$$
t=\frac Mh,\qquad
r(k)=\frac{(A-hk)^2-M^2}{A-hk}.
\tag{3}
$$

Here $M$ is the physical cohomological adjoint mass. In the total-Chern normalization it equals one. The cutoff introduced next is independent of $t$; it is not a specialization of the mass ratio to an integer.

## Finite wedge identity

Define

$$
h_j(t)=[z^j](1-z)^{-t}=\frac{(t)_j}{j!}
\quad(j\ge0),\qquad h_j(t)=0\quad(j<0).
\tag{4}
$$

The boson–fermion correspondence gives

$$
\langle\lambda|V_t|\lambda\rangle
=\sum_{\mu\subseteq\lambda}s_{\lambda/\mu}(1^t)s_{\lambda/\mu}(1^{-t}),
\tag{5}
$$

where the notation $1^t$ means the symmetric-function specialization $p_j=t$ for every $j$, including nonintegral $t$.

Fix integers $n\ge1$ and $\ell\ge0$, and restrict to partitions in the $n\times\ell$ rectangle. Their strictly decreasing particle coordinates are

$$
p_i=\lambda_i+n-i,\qquad
0\le p_n<\cdots<p_1<n+\ell.
\tag{6}
$$

Set

$$
K_{ab}(t)=\sum_{k=0}^{\min(a,b)}h_{a-k}(t)h_{b-k}(-t),
\qquad a,b\ge0.
\tag{7}
$$

Skew Jacobi–Trudi expresses the two Schur factors in (5) as minors with intermediate particle coordinates $k_i=\mu_i+n-i$. Cauchy–Binet then gives

$$
\boxed{\langle\lambda|V_t|\lambda\rangle
=\det_{1\le i,j\le n}K_{p_i p_j}(t).}
\tag{8}
$$

There is no contribution from intermediate partitions outside $\mu\subseteq\lambda$, because the relevant triangular minors vanish. Padding $\lambda$ and $\mu$ by zero parts does not change either skew Schur function. Thus (8) holds for every $n\ge\ell(\lambda)$, not merely in a limit.

Choose nonzero scalars $d_a$ by

$$
d_0=1,\qquad \frac{d_a}{d_{a-1}}=r(a-n)\quad(a\ge1).
\tag{9}
$$

Direct telescoping along each row gives

$$
r_\lambda=\prod_{i=1}^n\frac{d_{p_i}}{d_{n-i}},
\qquad
|\lambda|=\sum_i p_i-\frac{n(n-1)}2.
\tag{10}
$$

Let $K^{[n+\ell]}$ be the upper-left $(n+\ell)\times(n+\ell)$ submatrix of (7), and let

$$
G_{ab}=q^a d_aK_{ab},\qquad 0\le a,b<n+\ell.
$$

The principal-minor expansion of a finite determinant, followed by (8)–(10), proves

$$
\boxed{
Z_{n,\ell}(q)
\equiv\sum_{\lambda\subseteq(\ell^n)}q^{|\lambda|}r_\lambda
\langle\lambda|V_t|\lambda\rangle
=\frac{[z^n]\det(I+zG)}
{q^{n(n-1)/2}\prod_{a=0}^{n-1}d_a}.
}
\tag{11}
$$

If $n,\ell\ge m$, every partition of size at most $m$ lies in the rectangle. Consequently

$$
Z_{n,\ell}(q)=Z(q)\pmod{q^{m+1}}.
\tag{12}
$$

Equations (11) and (12) are the required exact coefficientwise interpretation of the thermal trace. They retain the fixed charge. Replacing the coefficient $[z^n]$ by evaluation at a fixed fugacity would change the object.

## Explicit Cauchy kernel

The finite convolution in (7) has the closed form

$$
\boxed{
K_{ab}(t)=\frac{(t)_{a+1}(1-t)_b}{a!\,b!\,(a-b+t)}.
}
\tag{13}
$$

This is first read at generic $t$. Its apparent poles are removable, since (7) is polynomial in $t$.

For completeness, (7) has boundary values $K_{a0}=h_a(t)$ and $K_{0b}=h_b(-t)$ and satisfies

$$
K_{ab}-K_{a-1,b-1}=h_a(t)h_b(-t).
\tag{14}
$$

The right-hand side of (13) has the same boundary values. Its difference in (14) is

$$
\frac{(t)_a(1-t)_{b-1}}{a!b!}
\frac{(a+t)(b-t)-ab}{a-b+t}
=\frac{(t)_a(-t)_b}{a!b!}.
$$

Induction proves (13) for all $a,b$. Thus (11) is a weighted finite Cauchy determinant, rather than an unevaluated matrix of partition sums.

The Cauchy determinant formula also gives the exact discrete-particle form

$$
\det K_{p_i p_j}
=\prod_{i=1}^n\frac{(1+t)_{p_i}(1-t)_{p_i}}{(p_i!)^2}
\prod_{i<j}\frac{(p_i-p_j)^2}{(p_i-p_j)^2-t^2}.
\tag{15}
$$

The product on the right must likewise be interpreted by its removable limit at integral $t$. Individual factors need not have finite limits there. The convolution formula (7) is always safe.

In particular, if $\omega_a=q^a d_a(1+t)_a(1-t)_a/(a!)^2$, then (11) is a finite lattice gas with one-particle weights $\omega_a$ and the explicit pair factor in (15). This is a new exact representation; no positivity assumption is made.

## Rational content specialization

Write $\alpha=A/h$ and retain $t=M/h$. For (3), equation (9) becomes

$$
\boxed{
d_a=(-h)^a
\frac{(1-n-\alpha-t)_a(1-n-\alpha+t)_a}
{(1-n-\alpha)_a}.
}
\tag{16}
$$

Hence all one-particle data are explicit, and

$$
\frac{\omega_{a+1}}{\omega_a}
=-hq\,
\frac{(a+1-n-\alpha-t)(a+1-n-\alpha+t)
(a+1+t)(a+1-t)}
{(a+1-n-\alpha)(a+1)^2}.
\tag{17}
$$

Generic parameters suffice for the proof. Rational continuation gives the identities at any specialization where the original partition coefficient is defined.

There is also a rank-one displacement identity. With $X=\operatorname{diag}(0,1,\ldots,n+\ell-1)$,

$$
(X+tI)G-GX=f g^{\mathsf T},
\quad
f_a=q^a d_a\frac{(t)_{a+1}}{a!},
\quad
g_b=\frac{(1-t)_b}{b!}.
\tag{18}
$$

This follows entrywise from (13). It supplies concrete structured-matrix data for deriving a discrete linear system. A particular Painlevé, isomonodromy, or finite-genus spectral-curve identification has not been established here.

## Response and analytic limit

The finite grand determinant $\mathcal D(z,q)=\det(I+zG)$ satisfies the exact identity

$$
q\partial_q\log\mathcal D
=\operatorname{Tr}\big((I+zG)^{-1}zXG\big).
\tag{19}
$$

For the fixed-charge trace one must instead use

$$
q\partial_q\log Z_{n,\ell}
=-\frac{n(n-1)}2+
\frac{[z^n]\left\{\mathcal D\,
\operatorname{Tr}\big((I+zG)^{-1}zXG\big)\right\}}
{[z^n]\mathcal D}.
\tag{20}
$$

In particular, coefficient extraction does not commute with taking the logarithm. Analogous formulas follow for $A,M,h$ derivatives by differentiating the explicit matrices and their normalization.

An analytic infinite determinant is not supplied by these formulas. For generic fixed $h\ne0$, (16) has factorial growth in $a$, while $K_{aa}=(1+t)_a(1-t)_a/(a!)^2$ tends to a nonzero constant. Therefore the naive diagonal $q^a d_aK_{aa}$ does not even tend to zero for any fixed nonzero $q$. The coefficientwise cutoff identity remains valid, but a trace-class limit on the naive sequence space cannot be assumed. This observation is not a proof that the fully summed horizontal partition series diverges: different partition contributions may cancel, and the intended small-$h$ operation is separate.

The useful next problem is therefore explicit: derive the small-$h$ connected asymptotics of the canonical Cauchy ensemble (11), with (16), before removing the coefficientwise cutoff. The exact determinant alone does not establish regularity of $h^2\log Z$, its transverse mass derivatives, or the general horizontal series.

## Source relation

The standard diagonal-fermion/content-product correspondence is stated in [Harnad, equations (2.40)–(2.43)](https://arxiv.org/html/1504.03408#S2.SS4). Its ordinary hypergeometric Toda function is a vacuum matrix element with a double Schur expansion. Formula (2) is instead a trace and retains the inner skew partition in (5).

[Betea–Bouttier, Section 4](https://arxiv.org/html/1807.09022v2#S4) formulate the periodic Schur process using fermion traces and explain the passage to a grand canonical ensemble. Their treatment motivates keeping a charge variable, but their unmodified periodic weights do not evaluate the rational content insertion (3).

The finite determinant/principal-minor step is also the number-conserving case of [Klich's Fock-space trace formula, Section 2](https://arxiv.org/html/cond-mat/0209642#S2). Equations (7)–(18) above supply the explicit matrix and a self-contained proof in the present fixed-charge situation, so no infinite-dimensional extension of that theorem is invoked.
