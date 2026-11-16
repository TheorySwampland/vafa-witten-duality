# Horizontal charge hierarchy

Date: 2026-11-15. Status: exact finite Baker–Akhiezer system and coefficientwise bilinear identity for the shifted horizontal baseline, awaiting independent review. The auxiliary content moment remains in the equation. No closed differential equation for the undeformed baseline alone is claimed.

## Finite soliton embedding

Use the finite determinant and notation of [the fermion determinant](horizontal-fermion-determinant.md), with $m=n+\ell$ lattice sites and mass ratio $t=M/h$. Write

$$
c=n-\frac12,\qquad p_a=a-c,\qquad y_a=p_a-t,
\qquad 0\le a<m.
$$

The constant matrix

$$
(G_0)_{ab}=d_aK_{ab}
=\frac{f_a g_b}{p_a-y_b},
\qquad
f_a=d_a\frac{(t)_{a+1}}{a!},
\qquad g_b=\frac{(1-t)_b}{b!}
\tag{1}
$$

satisfies the rank-one identity

$$
PG_0-G_0Y=fg^{\mathsf T},
\qquad P=\operatorname{diag}(p_a),\quad Y=\operatorname{diag}(y_a).
\tag{2}
$$

For independent KP times $T_j$, set $\vartheta_T(z)=\sum_{j\ge1}T_jz^j$ and

$$
\tau(T)=\det\left(I+
\operatorname{diag}\left(e^{\vartheta_T(p_a)-\vartheta_T(y_a)}\right)G_0\right).
\tag{3}
$$

This is an actual finite KP soliton tau function. To match the precise theorem, take the almost-intertwining triple $(G_0^{\mathsf T},Y,P)$ in [Kasman–Gekhtman, Theorem 3.1 and Section 3.2.2](https://arxiv.org/html/math-ph/0011011#S3.SS1). Its rank-one condition is the transpose of (2). The theorem's determinant, after removing an exponential linear in the times and transposing, is (3). Thus the standard KP equation applies; the identification is not an analogy with a matrix ensemble.

In particular,

$$
\left(D_{T_1}^4+3D_{T_2}^2-4D_{T_1}D_{T_3}\right)
\tau\cdot\tau=0.
\tag{4}
$$

Here $D$ denotes Hirota's bilinear derivative, for example $D_xF\cdot G=F_xG-FG_x$.

## Moment flow

Introduce a logarithmic fugacity $s$, logarithmic charge variable $x$, and a second-moment source $u$ by

$$
\mathcal D(s,x,u)
=\det\left(I+
\operatorname{diag}\left(e^{s+xp_a+up_a^2}\right)G_0\right).
\tag{5}
$$

For $t\ne0$, the first three KP times give exactly these independent variables:

$$
s=tT_1-t^2T_2+t^3T_3,\qquad
x=2tT_2-3t^2T_3,\qquad u=3tT_3.
\tag{6}
$$

Consequently

$$
\partial_{T_1}=t\partial_s,\quad
\partial_{T_2}=2t\partial_x-t^2\partial_s,\quad
\partial_{T_3}=3t\partial_u-3t^2\partial_x+t^3\partial_s.
$$

Substituting in (4), the mixed $D_sD_x$ terms cancel. Dividing by $t^2$ gives the exact equation

$$
\boxed{
\left[12\left(D_x^2-D_sD_u\right)
+t^2\left(D_s^4-D_s^2\right)\right]
\mathcal D\cdot\mathcal D=0.
}
\tag{7}
$$

The result extends rationally to removable parameter specializations. It is first proved at generic $t$, where the Cauchy formulas have no coincident denominators.

## Exact physical charge shift

Define the content-moment deformation of the baseline by

$$
Z(A,q;u)=\sum_\lambda q^{|\lambda|}e^{u\kappa_\lambda}
r_{A,\lambda}\langle\lambda|V_t|\lambda\rangle,
\qquad
\kappa_\lambda=\sum_i\lambda_i(\lambda_i-2i+1),
\tag{8}
$$

where

$$
r_A(j)=\frac{(A-hj)^2-M^2}{A-hj},\qquad
r_{A,\lambda}=\prod_{(i,j)\in\lambda}r_A(j-i).
$$

For any integer $k$, define $C_k=C_k(A,h,M)$ by

$$
C_0=1,\qquad
C_k=\prod_{j=0}^{k-1}r_A(j)^{k-j}\quad(k>0),
\qquad
C_{-v}=\prod_{j=1}^{v-1}r_A(-j)^{v-j}\quad(v>0).
\tag{9}
$$

Empty products are one. In particular,

$$
C_1=r_A(0),\qquad C_{-1}=1,\qquad
\frac{C_{k+1}C_{k-1}}{C_k^2}=r_A(k).
\tag{10}
$$

The charge-$n+k$ coefficient of the same finite matrix (5) has a direct interpretation. A partition in that charge sector has occupied indices

$$
a_i=\lambda_i+n+k-i,
\qquad p_{a_i}=\lambda_i+k-i+\frac12.
$$

The content product relative to its own vacuum is therefore the baseline with $A$ replaced by $A-hk$. The diagonal vertex matrix element is independent of the number of zero rows used in its finite-wedge presentation. The two moment differences are

$$
\sum_i p_{a_i}-\sum_{a=0}^{n-1}p_a
=|\lambda|+\frac{k^2}{2},
\tag{11}
$$

$$
\sum_i p_{a_i}^2-\sum_{a=0}^{n-1}p_a^2
=\kappa_\lambda+2k|\lambda|
+\frac{k(4k^2-1)}{12}.
\tag{12}
$$

Both formulas hold for negative $k$ as well. The corresponding ratio of the $d$-vacuum products is $d_{n-1}^kC_k$. This follows directly from $d_a/d_{a-1}=r_A(a-n)$ and proves (9), including its negative-charge convention.

Put $q=e^x$ and $\xi=e^s d_{n-1}$. Divide (5) by its charge-$n$ empty-partition monomial

$$
e^{ns}\,q^{-n^2/2},
\exp\left(u\sum_{a=0}^{n-1}p_a^2\right)
\prod_{a=0}^{n-1}d_a.
\tag{13}
$$

The quotient is

$$
\mathcal T_{n,\ell}
=\sum_{k=-n}^{\ell}\xi^kF_k^{[n,\ell]}(x,u),
\tag{14}
$$

where

$$
F_k^{[n,\ell]}
=C_k\,q^{k^2/2}
\exp\left(\frac{k(4k^2-1)}{12}u\right)
Z_{n+k,\ell-k}\left(A-hk,qe^{2ku};u\right).
\tag{15}
$$

The subscript on $Z$ means the indicated rectangle restriction. Formula (15) is an exact identity before taking any limit. The factor (13) is exponential linear in $s,x,u$, so dividing by it preserves every Hirota bilinear equation. Replacing $s$ by $\log\xi-\log d_{n-1}$ is a constant translation for these three derivatives. Therefore (7) holds unchanged for $\mathcal T_{n,\ell}$, with $D_s$ interpreted as the bilinear derivative in $\log\xi$.

For any fixed $q$-order, only finitely many $k$ contribute because of $q^{k^2/2}$. Increasing $n$ and $\ell$ then removes all rectangle restrictions affecting that order. Thus the coefficientwise limit is

$$
\boxed{
\mathcal T(\xi,q,u)
=\sum_{k\in\mathbb Z}\xi^k C_k q^{k^2/2}
e^{k(4k^2-1)u/12}
Z\left(A-hk,qe^{2ku};u\right),
}
\tag{16}
$$

and it satisfies (7) formally. The Gaussian exponent ensures local finiteness of each coefficient in $q^{1/2}$. This is not an assertion of analytic convergence at fixed $h$.

## Canonical bilinear equation

Let $F_k$ denote the unrestricted summand coefficient in (16). Extracting the coefficient of $\xi^b$ in (7) gives

$$
\boxed{
\sum_{i+j=b}
\left[
12D_x^2-12(i-j)D_u
+t^2\big((i-j)^4-(i-j)^2\big)
\right]F_i\cdot F_j=0.
}
\tag{17}
$$

This equation is valid in the actual Coulomb-shifted baseline functions. In particular, the zero-charge relation is

$$
\boxed{
\sum_{k\in\mathbb Z}
\left[12D_x^2-24kD_u+t^2(16k^4-4k^2)\right]
F_k\cdot F_{-k}=0.
}
\tag{18}
$$

Every coefficient uses finitely many shifts. At $u=0$, the explicit vacuum and rescaling factors can be removed. Write $Z_k=Z(A-hk,q;u)$, let $\theta=q\partial_q=\partial_x$, and evaluate the following expression at $u=0$:

$$
\boxed{
\sum_{k\in\mathbb Z}q^{k^2}C_kC_{-k}
\left[
3D_x^2-6kD_u
-12k^2(\theta^{\mathrm L}+\theta^{\mathrm R})
+(t^2-1)(4k^4-k^2)
\right]Z_k\cdot Z_{-k}=0.
}
\tag{18a}
$$

Here $\theta^{\mathrm L}+\theta^{\mathrm R}$ differentiates the product, while $D_u$ differentiates only the intrinsic $\kappa_\lambda$ source in (8). Indeed, the two vacuum $u$ derivatives differ by $k(4k^2-1)/6$, and the two shifted $q$ arguments add $2k(\theta^{\mathrm L}+\theta^{\mathrm R})$ to $D_u$. Substitution into (18), divided by four, gives (18a). The wedge cutoff has canceled.

The content-moment insertion remains. Dropping $D_u$, or replacing it by a $q$ derivative without a further identity, would change the equation.

Fixed-charge extraction is therefore handled by a coupled hierarchy, not by asserting that each coefficient $F_k$ is itself a KP tau function. Equations (16)–(18) are the concrete governing relation obtained from the determinant construction.

## Classical theta contact equation

The physical scale of the content source is $u=hU$. Indeed, $h\kappa_\lambda=2\sum_{\square}h(j-i)$ is twice the first tautological Chern character in the ordinary-content convention. Thus $e^{hU\kappa_\lambda}$ is an exponential characteristic-class insertion, and the compact-probe extension in [the spectral-operator note](horizontal-spectral-operator.md) applies. Coefficientwise in $q,U$, define the regular classical free energy by

$$
\log Z(A,q;hU)=-h^{-2}\mathcal F(A,q,U)+O(h^0).
\tag{23}
$$

Axis exchange makes this expansion even in $h$: exchanging the axes also transposes the partition, leaving $h\kappa_\lambda$ unchanged. The mass-degree argument for higher odd poles still works with the exponential insertion, coefficient by coefficient in $U$; the coefficient of $U^j$ has additional positive mass degree $j$.

Let $x=\log q$, evaluate all derivatives of $\mathcal F$ at $U=0$, and put

$$
\mathcal Q=q\,\frac{A^2-M^2}{A}\,e^{-\mathcal F_{AA}},
\qquad
\Theta(\mathcal Q)=\sum_{k\in\mathbb Z}\mathcal Q^{k^2},
\qquad \vartheta=\mathcal Q\frac{d}{d\mathcal Q}.
\tag{24}
$$

Then the leading $h^{-2}$ coefficient of the exact equation (18a) is

$$
\boxed{
-6\mathcal F_{xx}\Theta
+\left(12\mathcal F_{Ax}^{,2}
-12\mathcal F_{AU}+24\mathcal F_x-M^2\right)\vartheta\Theta
+4M^2\vartheta^2\Theta=0.
}
\tag{25}
$$

This is a formal theta contact equation for the actual baseline and its first content descendant. It does not assume a Seiberg–Witten curve or a formula for the horizontal universal functions.

Here are the terms of the extraction. For fixed $k$,

$$
C_kC_{-k}\longrightarrow r_A(0)^{k^2},
\qquad
\frac{Z(A-hk)Z(A+hk)}{Z(A)^2}
\longrightarrow e^{-k^2\mathcal F_{AA}}.
$$

After dividing a bilinear expression by its product,

$$
\begin{aligned}
h^2D_x^2&\longrightarrow
4k^2\mathcal F_{Ax}^{,2}-2\mathcal F_{xx},\\
h^2D_u&\longrightarrow 2k\mathcal F_{AU},\\
h^2(\theta^{\mathrm L}+\theta^{\mathrm R})
&\longrightarrow-2\mathcal F_x,\\
h^2(t^2-1)&\longrightarrow M^2.
\end{aligned}
$$

Substitution into (18a) gives (25), since the sums of $1,k^2,k^4$ with weight $\mathcal Q^{k^2}$ are $\Theta,\vartheta\Theta,\vartheta^2\Theta$. Every coefficient in $q$ involves finitely many $k$, so this passage is coefficientwise; no analytic limit of an infinite determinant is involved.

The remaining descendant $\mathcal F_{AU}$ is essential. Equation (25) gives a concrete target for a further Ward identity or geometric insertion formula, rather than a closed differential equation for the unmarked baseline by itself.

## Finite Baker–Akhiezer system

There is also an exact finite linear system for the wave function. For the full-time matrix $G(T)$ in (3), let $f(T)$ be the row-phase deformation of $f$ in (1). Then

$$
PG(T)-G(T)Y=f(T)g^{\mathsf T}.
$$

Solve the finite system

$$
(I+G(T))v(T)=f(T).
\tag{19}
$$

The normalized Baker–Akhiezer factor is

$$
\boxed{
\frac{\psi(T,\zeta)}{e^{\vartheta_T(\zeta)}}
=1-g^{\mathsf T}(\zeta-Y)^{-1}v(T).
}
\tag{20}
$$

To prove it directly, the Miwa shift $T_j\mapsto T_j-1/(j\zeta^j)$ multiplies row $a$ of $G$ by $(\zeta-p_a)/(\zeta-y_a)$. Hence the ratio of shifted and unshifted determinants is

$$
\frac{\det\big((I+G)(\zeta-Y)-f(T)g^{\mathsf T}\big)}
{\det(I+G)\det(\zeta-Y)},
$$

which equals (20) by the rank-one determinant lemma. This is the standard tau-ratio definition of $\psi$ and supplies the finite wave system with its poles and normalization explicitly.

For a separate fugacity $z$, put $\tau(z)=\det(I+zG)$ and $b(z)=\operatorname{adj}(I+zG)f$. The identity

$$
b_j+Gb_{j-1}=\tau_jf,
\qquad b_{-1}=0,
\quad \tau_j=[z^j]\tau,
\tag{21}
$$

follows coefficientwise from $(I+zG)b=\tau f$. The wave numerator has coefficients

$$
[z^j]\left(\tau\frac{\psi}{e^{\vartheta_T(\zeta)}}\right)
=\tau_j-g^{\mathsf T}(\zeta-Y)^{-1}b_{j-1}.
\tag{22}
$$

Thus the linear algebra survives canonical coefficient extraction as an explicit coupled finite system. A bounded-size isomonodromy system after removing the cutoff, elimination of the content source, and a Seiberg–Witten period identification remain additional problems.
