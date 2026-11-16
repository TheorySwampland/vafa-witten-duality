# A scalar modular remainder on E(3)

Date: 2026-11-15. Status: exact reformulation and a vanishing equivalence, awaiting independent review. The geometric identity $Z_0=I_F$ eliminates the meromorphic ambiguity allowed by the earlier constraints. The subsequent endomorphism-cover theorem proves $Z_0=Z_1=I_F=0$; only the even-charge part of $I_0$ remains.

## Current reduction

The [endomorphism-cover theorem](endomorphism-cover.md) now proves $Z_0=Z_1=0$ at every coefficient, and the [determinant comparison](twisted-boundary.md) gives $I_F=0$ and all odd-charge $I_0$ coefficients zero. Together with the completed charges zero and two,

$$
I_0(\tau)=qA(q^2)
$$

for an unevaluated formal series $A$. The first possible term corresponds to $c_2=4$. The formulas below reduce to

$$
U_0=\tfrac12I_0-\tfrac1{16}D_2,\qquad U_F=\tfrac1{16}D_2,
\qquad F_0^{\mathrm{PSU}}=I_0+2^{32}D_0,\quad
F_F^{\mathrm{PSU}}=I_0-2^{32}D_0.
$$

The nonzero-degree electric identity requires $I_0=I_F=0$. Conversely, $I_0=0$ leaves only the evaluated eta expressions, which satisfy every clause of the target for the four algebraic fluxes. Thus the full rank-two target on the very general $E(3)$ is now equivalent to the single remaining statement $I_0=0$. Its generalized even-charge coefficients are not evaluated by the twisted-moduli theorem.

The scalar and trace arguments below record the stronger modular restriction discovered before the two shell series were evaluated. Their conclusions remain correct; their analytic countermodels are excluded by the proved geometry.

The [all-height sector table](all-height-remainder.md) now extends the reduction to every very general $E(n)$, $n\ge3$, and gives a simpler necessity proof: the electric-$F$ S-identity alone forces $I_0=0$, because its SU function is already evaluated. The trace calculation below is retained as the earlier structural argument.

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

whenever the series converge; the phase identities also hold coefficientwise formally. The [boundary and determinant comparison](twisted-boundary.md) improves the formal support bounds to $Z_0=I_F=O(q^3)$ and $Z_1=O(q^{5/2})$. It also proves equality of the $I_0$ and $I_F$ coefficients at every odd second Chern class.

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

The positive factor in (3) includes the original sign: $-4(2\tau/i)^{-18}=2^{-16}\tau^{-18}$. Without further geometric input, equations (1)–(3) admit nonzero meromorphic solutions. The new identity $Z_0=I_F$ supplies exactly such input: as proved below, the full target now forces all four remaining series to vanish, even when interior poles are allowed.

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

The [charge-two vanishing](horizontal-collision.md) removes its $q^{-1}$ horizontal coefficient. If $I_0=I_F$ holds, the proved $I_F$ vanishing through $c_2<6$ gives $J=O(q^3)$. These low-order facts alone do not determine a meromorphic modular remainder. The all-coefficient determinant comparison does.

## Geometric identity forces vanishing under S-duality

The [Mochizuki comparison](twisted-boundary.md) proves the unconditional formal identity

$$
Z_0=I_F.
\tag{6}
$$

Assume the full analytic and S-transformation target for the four algebraic fluxes on this very general $E(3)$. The nonzero-degree identities give $I_0=I_F$, so $J=2Z_0$. Cusp convergence and meromorphic continuation of the functions used below follow from the target and the evaluated eta terms; no holomorphy inside $\mathbb H$ is assumed.

Put $L=2^{16}$ and $G=J|_{-18}S$. Taking the even translation projection of (4), using $Z_0=J/2$, gives

$$
L(G+G|_{-18}T)-2J=2M_0Z_0=M_0J,
$$

and hence

$$
G+G|_{-18}T=(L+1)J,
\tag{7}
$$

because $M_0+2=L(L+1)$. We already know that $J$ is a weight-$-18$ meromorphic form for $\Gamma_0(2)$. This subgroup has index three in $\mathrm{SL}_2(\mathbb Z)$, with left coset representatives $1,S,ST$. Its full-level trace is therefore

$$
\operatorname{Tr}(J)=J+J|_{-18}S+J|_{-18}ST=(L+2)J.
\tag{8}
$$

Right multiplication permutes these left cosets, so the trace is invariant under the full modular group. Since $L+2\ne0$, equation (8) implies that $J$ itself is full-level invariant. In particular $G=G|T=J$. Substitution into (7) yields $(L-1)J=0$, and therefore

$$
\boxed{I_0=I_F=Z_0=Z_1=0.}
\tag{9}
$$

The last equality follows from (3), since $M_1\ne0$. Conversely, if all four formal geometric series vanish, the already evaluated eta expressions give the required convergence, continuation and S-identities for all four algebraic fluxes. Thus the complete target on this surface is equivalent to (9).

For a direct group-relation check, put $I=I_F=I_0$ under the target. Equation (3) becomes

$$
I|S=\frac{L+1}{2}I+\frac{L-1}{2}Z_1.
$$

The relation $S^2=1$ in even weight then forces

$$
Z_1|S=-\frac{L+3}{2}I-\frac{L+1}{2}Z_1,
\qquad I|T=I,\quad Z_1|T=-Z_1.
$$

The resulting matrix for $ST$ has determinant one and trace $L+1>2$. Its eigenvalues are not cube roots of unity, so $(ST)^3=1$ forces this vector of functions to be zero. This gives the same conclusion without a negative-weight holomorphy argument.

This is a necessary-and-sufficient reduction, not a proof of (9). In particular, modular consistency cannot establish geometric vanishing before the remaining S-equation has been proved. The next unevaluated zero-flux coefficient is still $c_2=4$.

## Earlier meromorphic ambiguity and its exclusion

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
\tag{10}
$$

They preserve the nonzero-degree sectors, the vertical series, the exact T phases, rationality/integrality, the equality $I_0=I_F$ if present, and every fixed coefficient below degree $k$. They also preserve the remaining S-equation. To check this directly,

$$
\delta J=(2^{16}+2)f_k,
\qquad
\delta\Phi=M_0f_k=(2^{16}-1)(2^{16}+2)f_k.
$$

Since $f_k|_{-18}S=f_k$, equation (4) is preserved exactly. The odd-electric PSU functions are unchanged because the shifted fiber-line horizontal values cancel; the nonalgebraic $Z_0$ shifts also cancel in those Fourier sums. The zero-electric functions transform correctly by (2)–(4).

The deformations (10) exist beyond any prescribed finite truncation. Distinct $k$ have different leading orders, so they give infinitely many independent analytic ambiguities for the earlier constraints. They violate the new geometric identity (6), since $\delta Z_0=f_k$ but $\delta I_F=(2^{15}+1)f_k$. They are therefore excluded from the current geometric problem. This construction remains useful as a precise account of why the earlier finite-coefficient argument was insufficient; it is not a counterexample to S-duality.

If one additionally knew holomorphy on $\mathbb H$ and at both cusps, negative-weight modularity would already force vanishing. The problem asks only for meromorphic continuation, so that holomorphy cannot be assumed. The trace argument above uses the proved geometric identity instead and applies equally to meromorphic functions.
