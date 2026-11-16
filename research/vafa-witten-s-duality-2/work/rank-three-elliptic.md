# Rank-three elliptic scope

Date: 2026-11-15. Status: exact specialization of the completed rank-three universal identity and existing elliptic sector theorems, awaiting independent review. This records the remaining horizontal and twisted averages explicitly; it does not assert full elliptic S-duality.

## Effect of the quadratic theorem

The proved [rank-three quadratic](rank-three-identity.md) determines the missing cohomological vertical universal function. Complementary Seiberg–Witten pairing makes the complete rank-three vertical expression symmetric in its two algebraic roots, so it has a branch-independent meromorphic continuation. The general-surface formula is developed separately; individual radicals need not be single-valued on the upper half-plane.

For the elliptic family considered here, all vertical sectors were already explicit before that quadratic was proved. On a minimal \(E(n)\), \(K^2=F^2=0\) removes the previously unknown universal factors. On a blowup, the proved summed AKL exceptional identity already supplies the theta multiplier. Thus the new quadratic strengthens the general vertical theory but does not, by itself, evaluate a previously unknown horizontal or twisted sector on this elliptic family.

## Surface and normalization

Let \(X=E(n)\), \(n\ge3\), have a section \(B\), irreducible nodal singular fibers, and no multiple fibers. Then

\[
\chi(\mathcal O_X)=n,\quad e(X)=12n,\quad
K=(n-2)F,\quad B^2=-n,\quad BF=1,\quad F^2=0.
\]

Use the polarization and comparison hypotheses of [the coprime-degree calculation](elliptic-coprime-degree.md). Write

\[
3U_c=I_c+V_c,\qquad z_w=\mathsf{VW}_{X,w},\qquad
F_c^{\rm PSU}=\sum_w\zeta^{cw}z_w,\quad
\zeta=e^{2\pi i/3}.
\]

The functions \(I_c,V_c\) include the specified vacuum factor. In particular, the SU vertical contribution is \(V_c/3\). Set

\[
D_j(\tau)=\eta((\tau+j)/3)^{-12n},\quad j=0,1,2,
\qquad E(\tau)=\eta(3\tau)^{-12n},
\qquad
\mathcal K(\tau)=\left(\frac{3\tau}{i}\right)^{-6n}.
\tag{1}
\]

The S-duality sign at rank three is \(+1\) for every \(n\). None of the statements below imposes \(3\mid n\) or \(3\mid(n-2)\).

## Evaluated flux sector

Every algebraic or nonalgebraic flux with \(wF\ne0\bmod3\) is already evaluated by the complete fiber-coprime comparison:

\[
\boxed{
z_w=\frac13
\left[D_0+(-1)^n\zeta^{\xi^2}D_1+\zeta^{2\xi^2}D_2\right].
}
\tag{2}
\]

Here \(\xi\) is any integral lift. For algebraic \(c\) of nonzero fiber degree, \(U_c=z_c/3\). Formula (2) is holomorphic on all of \(\mathbb H\) and its series converges absolutely there.

Equivalently, if
\(\sum_{N\ge0}h_Nt^N=P(t)^{-12n}\), then

\[
z_w=q^{-n/6}
\sum_{\substack{N\ge0\\N\equiv-\xi^2-n\ (3)}}h_Nq^{N/3}.
\]

This includes the original vacuum factor and the eta phases. It uses the already established complete moduli comparison, rather than the new vertical quadratic.

The minimal-surface vertical terms are

\[
\boxed{
V_c=
\begin{cases}
(3\mathbf1_{k=0}-1)E/27,&c\equiv kF\bmod3,\\
0,&c\bmod3\notin\langle F\rangle .
\end{cases}
}
\tag{3}
\]

Thus the three SU vertical coefficients are \(2E/81,-E/81,-E/81\). These factors follow from [the explicit elliptic formula](explicit-formula.md).

## Already proved electric projection

For \(c_\ell=B+\ell F\), define
\(\mathcal U_m=\sum_{\ell=0}^2\zeta^{-m\ell}U_{c_\ell}\) and
\(\mathcal P_m=\sum_{\ell=0}^2\zeta^{-m\ell}F_{c_\ell}^{\rm PSU}\).
The two nonzero projections are

\[
\begin{array}{c|c|c}
m&\mathcal U_m&\mathcal P_m\\ \hline
1&\zeta^nD_2/3&
3^{6n-1}e^{-\pi i n/3}D_1\\
2&e^{\pi i n/3}D_1/3&
3^{6n-1}e^{-2\pi i n/3}D_2 .
\end{array}
\tag{4}
\]

They satisfy
\(\mathcal U_m(-1/\tau)=\mathcal K(\tau)\mathcal P_m(\tau)\),
including absolute cusp convergence and global holomorphic continuation. Finite Fourier inversion gives every difference within this electric family. This does not establish the individual functions' common average.

## Nonzero-degree electric remainder

Now assume the surface is very general, so
\(\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF\). Put

\[
I_j=I_{jF},\qquad
\mathcal H_d=I_0+\zeta^dI_1+\zeta^{2d}I_2,\quad d=1,2.
\]

For any algebraic electric class \(c\) with \(d=cF\ne0\bmod3\), the exact geometric formulas are

\[
\boxed{
U_c=\frac19
\left[D_0+(-1)^n\zeta^{c^2}D_1+\zeta^{2c^2}D_2\right],
}
\]

\[
\boxed{
F_c^{\rm PSU}
=3^{6n-2}
\left[(-1)^n\zeta^{-c^2}D_1+\zeta^{-2c^2}D_2\right]
+\frac E9+\mathcal H_d.
}
\tag{5}
\]

The nonalgebraic zero-degree fluxes cancel here by their established translation invariance under \(w\mapsto w+F\). The only unknown term is the ordinary fiber-line horizontal average.

All three \(I_j\) have rational coefficients and the same exponent progression \(k-3n/2\). The cyclotomic polynomial \(1+t+t^2\) therefore proves

\[
\boxed{
\mathcal H_1=0
\quad\Longleftrightarrow\quad
I_0=I_1=I_2
\quad\Longleftrightarrow\quad
\mathcal H_2=0.
}
\tag{6}
\]

Together with the known eta transformations, (5)–(6) show that every nonzero-fiber-degree electric S-identity on this very general \(E(n)\), including its analytic clauses, is equivalent to equality of these three horizontal series. Their common value need not converge for this implication: it cancels from the relevant PSU functions.

The quadratic theorem determines no equality or vanishing among these \(I_j\). This is the rank-three specialization of [the horizontal-average reduction](horizontal-average.md).

## Exact zero-degree electric remainder

Define the geometrically specified total zero-fiber-degree flux series

\[
\mathcal Z^{(0)}=\sum_{wF=0}z_w.
\]

For \(k=0,1,2\), summing the known nonzero-degree fluxes in (2) gives the new exact specialization

\[
\boxed{
F_{kF}^{\rm PSU}
=3^{12n-4}(3\mathbf1_{k=0}-1)D_0+\mathcal Z^{(0)}.
}
\tag{7}
\]

This formula does not require Picard rank two. To prove it, use the unimodular splitting
\(H^2(X,\mathbb Z)=\langle B,F\rangle\perp T\), with
\(\operatorname{rank}T=12n-4\), and write a nonzero-degree flux as
\(w=dB+bF+t\), \(d=1,2\).
The terms \(D_1,D_2\) in (2) vanish after summing \(b\), because their quadratic phases contain the nontrivial character \(2jdb\bmod3\). The \(D_0\) term contributes \(3^{12n-4}D_0\) for each \(d\). Finally
\(\sum_{d=1}^2\zeta^{kd}=3\mathbf1_{k=0}-1\), proving (7).

In particular,

\[
\boxed{
F_0^{\rm PSU}-F_F^{\rm PSU}=3^{12n-3}D_0,\qquad
F_F^{\rm PSU}=F_{2F}^{\rm PSU}.
}
\tag{8}
\]

The equality and difference in (8) hold before the unknown average is evaluated.

For the very general surface, choose \(z_t=z_{t+0F}\) for each nonzero \(t\in T/3T\). Translation invariance gives \(z_{t+bF}=z_t\). Since the vertical terms in (3) sum to zero,

\[
\boxed{
\mathcal Z^{(0)}
=I_0+I_1+I_2+\mathcal T_0,\qquad
\mathcal T_0=3\sum_{\substack{t\in T/3T\\t\ne0}}z_t.
}
\tag{9}
\]

Every term of \(\mathcal T_0\) is a nonalgebraic zero-fiber-degree flux. These terms are not covered by the fiber-coprime theorem. If the Picard rank jumps, (9) must include the additional algebraic degree-zero horizontal sectors; they cannot be classified as twisted merely by using this very-general notation.

The eta S-transform of \(V_{kF}/3\) in (3) equals the transform required by the known \(D_0\) term in (7). Thus the entire remaining zero-degree electric comparison is exactly

\[
\boxed{
\frac13 I_k(-1/\tau)=\mathcal K(\tau)\mathcal Z^{(0)}(\tau),
\qquad k=0,1,2,
}
\tag{10}
\]

together with convergence and meromorphic continuation of the geometric series involved. If (6) is already proved and \(I\) denotes the common value, this reduces to the single aggregate equation

\[
\boxed{
I(-1/\tau)
=3\mathcal K(\tau)\bigl(3I(\tau)+\mathcal T_0(\tau)\bigr).
}
\tag{11}
\]

Unlike the nonzero-degree electric case, the common horizontal series and the twisted aggregate do not cancel. Formula (11) is a remaining condition on their actual geometric coefficients, not a definition by S-duality.

Thus all algebraic electric sectors on this very general minimal elliptic surface reduce to two requirements: the ordinary equality (6), and the analytic aggregate transformation (11). The vertical quadratic supplies neither requirement.

## Stability and charge boundary

For a fiber-line determinant at rank three,

\[
\operatorname{vd}(jF,k)=6k-8n,\qquad
q^{a+\operatorname{vd}/6}=q^{k-3n/2}.
\]

The zero determinant can have a strictly semistable ordinary sheaf only if \(3\mid k\): equality of reduced Hilbert polynomials with a rank-one or rank-two factor forces \(3\mid\chi(E)=3n-k\). This arithmetic restriction does not evaluate those generalized contributions, nor the stable charges with \(3\nmid k\).

For \(j=1,2\), a polarization \(H'=B+\beta F\), \(\beta>n\), has \(jF\cdot H'\not\equiv0\bmod3\), so stability equals semistability at every charge. The proved polarization independence transfers the full invariant, and the known vertical contribution can be subtracted. The resulting stable zero-degree horizontal series \(I_1,I_2\) are nevertheless unevaluated.

Nonalgebraic rank-three sectors are automatically stable by the prime period-index condition in the input. Stability alone does not evaluate their zero-fiber-degree virtual Euler series or the aggregate \(\mathcal T_0\).

## Blowup scope

For \(m\) blowups, let \(\nu\) exceptional determinant residues be zero and let \(\mu=m-\nu\) be nonzero modulo three. Put

\[
s=\Theta_{A_2,0}/\eta^3,\qquad
w=\Theta_{A_2,1}/\eta^3=\Theta_{A_2,2}/\eta^3.
\]

The already proved summed blowup formula gives

\[
\boxed{
\widehat V_{\widehat c}
=s^\nu w^\mu\,\frac{3\mathbf1_{k=0}-1}{27}E
}
\tag{12}
\]

when the base determinant is \(kF\bmod3\), and zero when its base residue is outside the fiber line. Divide by three for the SU vertical contribution. For \(E(2)\), which lies in the already settled K3 family, replace the base factor by \(\mathbf1_{k=0}E/9\).

These theta/eta products are holomorphic on \(\mathbb H\), without any radical choice. Their weight is \(-6n-m/2=-e(\widehat X)/2\). They were available independently of the new quadratic.

The later [all-flux generalized blowup theorem](general-blowup.md) now covers divisible algebraic and nonalgebraic sectors. [The exact Fourier transfer](blowup-s-duality.md) consequently makes the full target equivalent on the minimal surface and every point blowup. The vertical product (12) was available independently of that new theorem.

## Precise conclusion

The rank-three vertical universal gap is now closed, with branch-independent meromorphic continuation on the general surface class covered by that formula. On minimal \(E(n)\) and its blowups, the vertical theta/eta expressions were already explicit. The rank-three elliptic S-duality problem still contains the ordinary comparison \(I_0=I_F=I_{2F}\), the zero-degree twisted aggregate and its common horizontal transformation, and the missing horizontal/twisted blowup comparisons.

No conclusion here asserts S-duality for every elliptic electric sector, every allowed surface, or every prime rank.

## Completed cubic twisted continuation

The later [intrinsic corank-one theorem](corank-one-virtual-euler.md) and [cubic Picard/Milnor proof](cubic-milnor.md) now establish $\mathcal T_0=0$ on very general $E(3)$. This is virtual Euler vanishing on the complete proper twisted moduli, not merely ordinary Euler vanishing. On this surface the full rank-three target is therefore equivalent to

$$
\boxed{I_0=I_1=I_2=0.}
\tag{13}
$$

For necessity, the nonzero-degree electric identities give equality of the three series by (6). Write their common meromorphic continuation as $I$. Equation (11), with the now-vanishing twisted term, becomes $I(-1/\tau)=9\mathcal K(\tau)I(\tau)$. At $n=3$,

$$
\mathcal K(-1/\tau)\mathcal K(\tau)=3^{-36}.
$$

Applying S twice gives $I=3^{-32}I$, hence $I=0$. This argument allows meromorphic poles and makes no negative-weight holomorphy assumption. Conversely, (13) and the twisted vanishing evaluate every flux in (2)–(3); (5), (7) and the known eta transformations then prove the full S-law and both analytic clauses. The new blowup theorem transfers that equivalence to every point blowup of this surface.

Thus the remaining cubic geometric task after twisted vanishing is ordinary fiber-line horizontal vanishing. The older scope statements above record the stage before the corank-one and general blowup theorems; equations (13) and the cited later notes supersede those two gaps.

The subsequent [fiber-line vanishing theorem](rank-three-fiber-vanishing.md) now proves (13) by actual higher-rank Mochizuki comparison and generalized blowup. Hence the full rank-three target on very general $E(3)$ and every point blowup is complete, awaiting independent review.
