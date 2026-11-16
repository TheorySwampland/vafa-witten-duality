# Rank-three vertical evaluation and horizontal transfer

Date: 2026-11-15. Status: new consequences of the rank-three scalar identity, awaiting independent review. The scalar input is the geometric theorem recorded in [the exceptional-flux note](exceptional-cycle.md), equations (18)–(20), using [the classical-period evaluation](classical-period.md). No horizontal enumerative formula or S-duality identity is assumed.

## Scalar input and universal factor

Put

$$
s=\frac{\Theta_{A_2,0}}{\eta^3},\qquad
w=\frac{\Theta_{A_2,1}}{\eta^3},\qquad
p=\frac{w^3}{4s}.
$$

The new identity determines the cohomological rank-three universal factors through two roots

$$
u+v=s,\qquad uv=p,
$$

with cusp branches

$$
u=q^{-1/8}(1+O(q)),\qquad
v=\frac{27}{4}q^{7/8}(1+O(q)).
$$

In the Arbesfeld–Kool–Laarakker normalization,

$$
\boxed{
A_3=\frac1{3\eta(3\tau)^{12}},\qquad
B=\frac1u,\qquad
C_{11}=C_{22}=\frac uw,\qquad
C_{12}=\frac{4s}{w}.
}
\tag{1}
$$

The normalized factor called $C_0$ in Göttsche–Kool–Laarakker is $sB=s/u$. Thus the new scalar identity supplies precisely the formerly conjectural rank-three vertical specialization in [GKL, §3.1](https://arxiv.org/html/2108.13413v2#S3.SS1). Individual root expressions need not be chosen globally to evaluate the actual partition function.

## A branch-independent formula on every surface

Let $X$ satisfy $H_1(X,\mathbb Z)=0$ and $p_g(X)>0$. Write $K=K_X$, $\chi=\chi(\mathcal O_X)$, and let $\beta_1,\beta_2$ be SW basic classes. Set

$$
d=\beta_1\beta_2,\qquad
e=(K-\beta_1)(K-\beta_2),\qquad
f=(\beta_1-\beta_2)^2.
$$

Simple type gives $\beta_i^2=\beta_iK$, so

$$
d+e+f=K^2.
\tag{2}
$$

Define Newton polynomials by

$$
N_0=2,\qquad N_1=s,\qquad
N_j=sN_{j-1}-pN_{j-2}\quad(j\ge2),
$$

and the rational function

$$
\mathcal R_{\beta_1,\beta_2}(s,w)
=
\frac12\,w^{-f}p^{-\max(d,e)}
N_{|d-e|}(s,p),
\qquad p=\frac{w^3}{4s}.
\tag{3}
$$

Then the complete normalized vertical sector is

$$
\boxed{
V_c(\tau)
=
A_3(\tau)^\chi
\sum_{\beta_1,\beta_2}
\delta_{c,\beta_1+2\beta_2}\,
\operatorname{SW}(\beta_1)\operatorname{SW}(\beta_2)\,
\mathcal R_{\beta_1,\beta_2}(s,w).
}
\tag{4}
$$

The congruence is modulo $3H^2(X,\mathbb Z)$, and the vertical contribution to the SU function is $V_c/3$.

To prove (4), the universal monomial in (1) is

$$
B^{K^2}C_{11}^{\beta_1^2+\beta_2^2}
C_{12}^{\beta_1\beta_2}
=u^{-e}v^{-d}w^{-f}.
$$

The involution

$$
(\beta_1,\beta_2)\longmapsto(K-\beta_2,K-\beta_1)
$$

preserves the determinant congruence and SW product, interchanges $d,e$, and fixes $f$. Averaging each summand with its image gives

$$
\frac12w^{-f}
\left(u^{-e}v^{-d}+u^{-d}v^{-e}\right)
=
\frac12w^{-f}p^{-\max(d,e)}N_{|d-e|}(s,p).
$$

This identity holds for arbitrary integral $d,e$, including negative values. Fixed tuples cause no extra multiplicity: $N_0=2$ supplies exactly the original term.

Equation (4) is a finite rational expression in explicit eta and theta functions. Its normalized Laurent expansion converges absolutely near the cusp, and it extends meromorphically throughout $\mathbb H$. This proves both analytic properties for every rank-three vertical sector, including the strictly semistable sectors covered by the [vertical universality theorem](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex:420). It proves those properties for the complete SW sum, without asserting globally meromorphic individual radicals.

## A new general-type evaluation

Suppose the only basic classes are $0,K\ne0$, with invariants $1,(-1)^\chi$, and put $k=K^2>0$. Then

$$
V_c=A_3^\chi\left[
\delta_{c,0}\frac{N_k(s,p)}{p^k}
+(-1)^\chi
\left(\delta_{c,K}+\delta_{c,2K}\right)w^{-k}
\right].
\tag{5}
$$

The congruence indicators are retained even if $K$ is divisible modulo three. The zero-residue term is the previously undetermined part.

For a smooth quintic, $K^2=\chi=5$ and $K=H$, giving

$$
\boxed{
V_0=
\frac{
1024s^{10}w^{-15}
-1280s^7w^{-12}
+320s^4w^{-9}
}{
(3\eta(3\tau)^{12})^5
},
\qquad
V_H=V_{2H}
=
-\frac{w^{-5}}{(3\eta(3\tau)^{12})^5}.
}
\tag{6}
$$

These are full vertical series, rather than finite coefficient checks.

In fact (5) is holomorphic on $\mathbb H$. The theta product gives

$$
w=\frac{3\eta(3\tau)^3}{\eta(\tau)^4},
$$

which has no zero there. Expanding $p^{-k}N_k(s,p)$ gives terms proportional to $s^{2k-3j}w^{-3k+3j}$ with $0\le j\le\lfloor k/2\rfloor$, so no negative power of $s$ occurs. The same holomorphy persists under ordinary point blowups, whose already proved vertical multiplier is $\Theta_{A_2,\ell}/\eta^3$.

For elliptic surfaces and their blowups, the vertical formula was already fixed before the new quadratic identity: isotropic fiber basic classes remove the unknown factors on the minimal surface, and the summed blowup multiplier was known. Equation (6), and the general formula (4) where nontrivial universal pairings survive, are the new geometric evaluations.

## Exact S-image and an analytic horizontal candidate

Write $\zeta=e^{2\pi i/3}$ and define

$$
\widetilde s=s+2w,\qquad
\widetilde w=s-w,\qquad
\widetilde p=\frac{\widetilde w^3}{4\widetilde s}.
$$

For every residue $c\in H^2(X,\mathbb Z)/3H^2(X,\mathbb Z)$, algebraic or not, define the explicit analytic function

$$
\boxed{
\Phi_c(\tau)
=
3^{\,2+K^2-\chi}\eta(\tau/3)^{-12\chi}
\sum_{\beta_1,\beta_2}
\zeta^{c(\beta_1+2\beta_2)}
\operatorname{SW}(\beta_1)\operatorname{SW}(\beta_2)\,
\mathcal R_{\beta_1,\beta_2}(\widetilde s,\widetilde w).
}
\tag{7}
$$

This is a definition of an analytic candidate, not an identification with geometric horizontal invariants. It is meromorphic on $\mathbb H$ and has a convergent cusp expansion in powers of $q^{1/3}$ times $q^a$, where $a=-\chi/6+K^2/8$. Its coefficients are rational: the rational theta expression leaves only the coefficient field $\mathbb Q(\zeta)$, and swapping $\beta_1,\beta_2$ fixes $\mathcal R$ while conjugating the phase. This does not prove the predicted integrality.

The theta transformation gives

$$
s(-1/\tau)=\frac{(\tau/i)^{-1/2}}{\sqrt3}\widetilde s,
\qquad
w(-1/\tau)=\frac{(\tau/i)^{-1/2}}{\sqrt3}\widetilde w.
$$

Equation (2) makes $\mathcal R$ homogeneous of degree $-K^2$ in $s,w$. Also

$$
A_3(-1/\tau)=3^5(\tau/i)^{-6}\eta(\tau/3)^{-12}.
$$

Consequently the evaluated vertical sector satisfies the exact identity

$$
\boxed{
V_c(-1/\tau)
=
\left(\frac{3\tau}{i}\right)^{-e(X)/2}
\sum_{w_0\in H^2(X,\mathbb Z)/3H^2(X,\mathbb Z)}
\zeta^{cw_0}\Phi_{w_0}(\tau).
}
\tag{8}
$$

For the finite Fourier calculation, $b_2=e(X)-2=12\chi-K^2-2$. The Fourier sum in (7) contributes $3^{b_2}\delta_{c+\beta_1+2\beta_2,0}$, making the total scalar $3^{11\chi}$. Swapping $\beta_1,\beta_2$ changes the residue to its negative and leaves $\mathcal R$ and the SW product unchanged, so the negative indicator becomes the one in (4). This proves (8), including its normalization.

The candidate for the actual normalized horizontal series is the exponent projection

$$
\mathcal H_c(\tau)
=
\frac13\sum_{j=0}^2
e^{-2\pi ij\lambda_c}\Phi_c(\tau+j),
\qquad
\lambda_c=-\frac{c^2}{3}-\frac{e(X)}8.
\tag{9}
$$

Indeed, $\lambda_c-a=-(c^2+4\chi)/3$, so (9) retains precisely the exponents $N-c^2/3-e(X)/8$ required by the geometric Chern-class convention. It is independent of the integral representative of $c$.

The remaining horizontal theorem is therefore the concrete enumerative statement

$$
I_{X,c}=\mathcal H_c.
\tag{10}
$$

For nonalgebraic fluxes, an additional statement must identify their actual twisted series with the same projected candidate. The algebraic S-duality check for these rank-three candidate formulas is established in [GKL, §4.3, Proposition 4.12](https://arxiv.org/html/2108.13413v2#S4.SS3); that check is not a proof of (10) or of the twisted identification. The source itself explicitly distinguishes its extended nonalgebraic formula from the geometric twisted counts.

## The candidate has the required blowup multiplier

The new horizontal candidate can be tested against the operational blowup target exactly, without evaluating a coefficient.

Choose roots $U,V$ of

$$
U+V=\widetilde s,\qquad
UV=\widetilde p.
$$

On blowing up a point and changing the electric class to $\pi^*c+\ell E$, the four exceptional SW choices multiply the unaveraged sum in (7) by

$$
U+\zeta^{-\ell}\widetilde w
+\zeta^{-2\ell}\widetilde w+V.
$$

The prefactor $3^{2+K^2-\chi}$ gains a factor $1/3$. Thus the total exceptional factor is

$$
\frac13\left(\widetilde s+
(\zeta^{-\ell}+\zeta^{-2\ell})\widetilde w\right)
=
\begin{cases}
s,&\ell\equiv0\pmod3,\\
w,&\ell\equiv1,2\pmod3.
\end{cases}
$$

In particular,

$$
\widehat\Phi_{\pi^*c+\ell E}
=
\frac{\Theta_{A_2,\ell}}{\eta^3}\Phi_c.
\tag{11}
$$

The multiplier has $T$-phase $e^{2\pi i(\ell^2/3-1/8)}$, exactly the change in $\lambda_c$ in (9). Therefore the exponent projection commutes with multiplication and gives

$$
\boxed{
\widehat{\mathcal H}_{\pi^*c+\ell E}
=
\mathcal B_{3,\ell}\mathcal H_c,
\qquad
\mathcal B_{3,\ell}=\frac{\Theta_{A_2,\ell}}{\eta^3}.
}
\tag{12}
$$

This shows compatibility of the explicit candidate with the geometric blowup factor. It does not identify the candidate with actual horizontal invariants.

## What generalized blowup would settle

Suppose the operational construction supplies, for a prime rank $r$, the actual horizontal identity

$$
\widehat I_{\pi^*c+E}
=
\mathcal B_{r,1}I_c,
\qquad
\mathcal B_{r,1}=\frac{\Theta_{A_{r-1},1}}{\eta^r}.
\tag{13}
$$

For $r=2,3$, this follows from an established total identity and the known vertical identity, because only horizontal and vertical fixed loci survive.

Choose

$$
\widehat H=rL\pi^*H-E,\qquad L\gg0.
$$

Then $(\pi^*c+E)\widehat H\equiv1\pmod r$. Hence the blowup moduli are slope-coprime, even when the base charge is divisible. If the closed horizontal coefficient formula is proved for these slope-coprime blowup determinants, its compatibility (12) and the nonzero leading term of $\mathcal B_{r,1}$ imply the formula for the actual generalized base invariant by formal division. A large tensor power of $\mathcal O(\widehat H)$ preserves Gieseker stability and meets Mochizuki's positivity and strict-slope hypotheses coefficientwise.

Thus the new all-rank operational theorem, once assembled in the needed scope, would remove semistability as a separate algebraic horizontal gate. It would reduce the universal horizontal problem to an explicit stable coefficient identity on one-point blowups. It does not determine that identity on minimal surfaces merely from the exceptional multiplier.

The remaining twisted step is distinct. A blowup with exceptional flux one makes a nonalgebraic flux polarization-coprime as well, but dividing back requires a geometric twisted blowup theorem, and using a Brauer-trivial specialization still requires an applicable deformation family. Neither follows from an ordinary algebraic blowup theorem alone.

## Concrete next calculation

The shortest new local target is the rank-two horizontal matter insertion documented in [the source and response note](horizontal-matter-target.md). Its defining Hilbert-scheme integral is governed by an adjoint-plus-fundamental framed partition function, with Coulomb and fundamental-mass derivatives through degree two. These are additional insertions absent from the adjoint-only ratio determining $J$.

The printed mass convention in the source requires care: its displayed additive adjoint mass zero must not be identified with the total-Chern insertion without accounting for a shift. The exact target is defined by the weight factors $(1+\omega)/\omega$, as recorded in that note.

A marked fundamental-mass response theorem for this exact local integrand would evaluate the seven rank-two horizontal universal series entering the proved Mochizuki residue. Combined with (13), an all-coefficient stable residue identity would then propagate to generalized algebraic sectors. Rank three has the corresponding eleven-function, two-variable residue problem. This is a new geometric/localization calculation, rather than another use of the already exhausted blowup sum.
