# A scalar modular remainder on E(3)

Date: 2026-11-15. Status: exact reformulation and analytic nonuniqueness result, awaiting independent review. The functions in the final construction are not asserted to be geometric invariants.

## Remaining geometric data

Work at rank two on a very general $E(3)$ with Picard lattice $\langle B,F\rangle$. The [coprime-sector evaluation](elliptic-coprime-degree.md), [fiber translation](elliptic-monodromy.md), and [zero-fiber monodromy reduction](fiber-zero-twisted.md) leave

$$
I_0,\quad I_F,\quad Z_0,\quad Z_1.
$$

Put

$$
J=I_0+I_F,\qquad
\Phi=M_0Z_0+M_1Z_1,
$$

$$
M_0=2^{32}+2^{16}-2,\qquad
M_1=2^{32}-2^{16}.
$$

The exact exponent convention gives

$$
J(\tau+1)=J(\tau),\qquad
Z_0(\tau+1)=Z_0(\tau),\qquad
Z_1(\tau+1)=-Z_1(\tau)
\tag{1}
$$

whenever the series converge; the phase identities also hold coefficientwise formally. The support bounds in the zero-fiber note are $Z_0=O(q)$ and $Z_1=O(q^{3/2})$.

For the zero-fiber electric classes, set $D_0=\eta(\tau/2)^{-36}$ and $D_2=\eta(2\tau)^{-36}$. The geometric series satisfy

$$
U_0=\frac12I_0-\frac1{16}D_2,\qquad
U_F=\frac12I_F+\frac1{16}D_2,
$$

$$
F_0^{\mathrm{PSU}}=J+2^{32}D_0+\Phi,\qquad
F_F^{\mathrm{PSU}}=J-2^{32}D_0+\Phi.
\tag{2}
$$

The already established odd-electric identities require precisely $I_0=I_F$. Once that equality holds, subtracting the two zero-electric S-identities is an evaluated eta identity. Their sum leaves the single equation

$$
\boxed{J(-1/\tau)=2^{-16}\tau^{-18}\bigl(J(\tau)+\Phi(\tau)\bigr).}
\tag{3}
$$

The positive factor in (3) includes the original sign: $-4(2\tau/i)^{-18}=2^{-16}\tau^{-18}$. Thus the task on these four algebraic fluxes does not require separate vanishing of $J,Z_0,Z_1$. The stronger all-zero prediction is one possible solution of the remaining relation, not a logical consequence of its stated meromorphic form.

## Level-two scalar formulation

For weight $-18$, define

$$
(J|_{-18}S)(\tau)=\tau^{18}J(-1/\tau)=:G(\tau).
$$

Equation (3) becomes

$$
\Phi=2^{16}G-J.
\tag{4}
$$

By (1), $\Phi$ has period two. Since $J$ has period one, (4) forces $G$ to have period two. Equivalently, $J$ is invariant under the weight-$-18$ actions of $T$ and $ST^2S^{-1}$. Together with $-I$, which acts trivially in this even weight, these generate $\Gamma_0(2)$. A primary reference for the equivalent generating set $T,ST^2ST$ is [Liu, *Gravitational anomaly cancellation and modular invariance*, §2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/460/10670-Kefeng_Liu_128.pdf).

The two quadratic-shell series are determined from the scalar remainder by translation projection:

$$
\boxed{
Z_0=\frac{\Phi(\tau)+\Phi(\tau+1)}{2M_0},\qquad
Z_1=\frac{\Phi(\tau)-\Phi(\tau+1)}{2M_1},
\quad \Phi=2^{16}(J|_{-18}S)-J.
}
\tag{5}
$$

Consequently a route to the complete rank-two identity on this surface is to prove $I_0=I_F$, then identify the actual geometric $J$ as a weight-$-18$ meromorphic form for $\Gamma_0(2)$ with its two geometric shell series given by (5). Cusp convergence and meromorphic continuation must still be justified; neither a formal slash operation nor the phase identities define them.

Conversely, if $J$ has such a meromorphic modular realization, meromorphic at both cusps, and (5) identifies the geometric shell expansions, then the finite formulas above prove all analytic and S-transformation clauses for the four algebraic electric fluxes. Under the original conjecture these cusp properties also follow: $J$ is recovered from the SU sums, $\Phi$ from the PSU sums, and the geometric support bounds give only finitely many negative Fourier exponents at the two cusps.

The new [charge-two vanishing](horizontal-collision.md) removes its $q^{-1}$ horizontal coefficient. If $I_0=I_F$ holds, the already proved $I_F$ vanishing through $c_2<6$ further gives $J=O(q^3)$. These low-order facts do not determine a meromorphic modular remainder uniquely.

## Explicit meromorphic ambiguity

Let $E_6$ have constant term one and let $\Delta=\eta^{24}$. Their modular weights and Fourier expansions follow from the classical Eisenstein series and discriminant construction; see [Stein, *Modular Forms, a Computational Approach*, Chapter 2](https://wstein.org/books/modform/modform/level_one.html). The normalization here is $E_6=1-504\sum_{m\ge1}\sigma_5(m)q^m$, not the book's coefficient-of-$q$ normalization.

For any integer $k\ge3$, set

$$
f_k(\tau)=\frac{\Delta(\tau)^k}{E_6(\tau)^{2k+3}}.
$$

This is a nonzero weight-$-18$ meromorphic form for the full modular group, starts with $q^k$, and has integral Fourier coefficients. Indeed its numerator has integral coefficients and the denominator has constant term one; its reciprocal integer power is an integral formal power series. It converges near the cusp and continues meromorphically to $\mathbb H$. Zeros of $E_6$ can produce interior poles, which the original proposition permits.

Consider the following simultaneous changes to the remaining sector functions:

$$
\boxed{
\delta Z_0=f_k,\qquad \delta Z_1=0,\qquad
\delta I_0=\delta I_F=(2^{15}+1)f_k.
}
\tag{6}
$$

They preserve every known nonzero-degree sector, the vertical series, the exact T phases, rationality/integrality, the equality $I_0=I_F$ if present, and every previously fixed coefficient below degree $k$. They also preserve the remaining S-equation. To check this directly,

$$
\delta J=(2^{16}+2)f_k,
\qquad
\delta\Phi=M_0f_k=(2^{16}-1)(2^{16}+2)f_k.
$$

Since $f_k|_{-18}S=f_k$, equation (4) is preserved exactly. The odd-electric PSU functions are unchanged because the shifted fiber-line horizontal values cancel; the nonalgebraic $Z_0$ shifts also cancel in those Fourier sums. The zero-electric functions transform correctly by (2)–(4).

The deformations (6) exist beyond any prescribed finite truncation. Distinct $k$ have different leading orders, so they give infinitely many independent analytic ambiguities. This is a limitation of modular reconstruction from the current constraints, not a freedom in the actual geometric definitions and not a counterexample to S-duality.

If one additionally knew holomorphy on $\mathbb H$ and at both cusps, a negative-weight modular form for $\Gamma_0(2)$ would vanish. That stronger analytic input would remove this ambiguity. The problem asks only for meromorphic continuation, so such holomorphy cannot be assumed. A successful proof may establish the coupled geometric relation (3) without first evaluating all three remaining series as zero.
