# Classical profile spectral curve

Date: 2026-11-15. Status: exact analytic and elliptic-function deductions, awaiting independent review. The spectral construction below produces a function satisfying the missing rank-three quadratic. Its identification with the connected geometric response remains unproved.

## Result

Put

\[
P(q)=\prod_{n\ge1}(1-q^n),\qquad Q=q^3,\qquad
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\qquad T_Q(z)=3z\partial_z\log\vartheta_Q(z).
\]

The classical profile from [the trace calculation](classical-profile.md) has the exact local spectral description

\[
\mathcal Y(\kappa)=\exp\operatorname{CT}_z\log(\kappa-T_Q(z)),\qquad
z(\kappa)=\frac{\mathcal Y(\kappa)}{\mathcal Y(\kappa-3)},\qquad
T_Q(z(\kappa))=\kappa.
\tag{1}
\]

The branch has \(z(\kappa;0)=\kappa/(\kappa-3)\). The plus sign in the original trace definition gives the same large-\(\kappa\) germ, as proved below.

Define the elliptic function

\[
V(z)=-q^{-1}z
\left(\frac{\vartheta_Q(qz)}{\vartheta_Q(z)}\right)^3.
\tag{2}
\]

Let \(v_*(q)\) be its finite nonzero critical value tending to zero as \(q\to0\). Write

\[
a(q)=\Theta_{A_2,0}(q),\qquad c(q)=\Theta_{A_2,1}(q),\qquad
S=\frac{a}{P(q)^3},\qquad W=\frac{q^{-1/3}c}{P(q)^3}.
\]

Then

\[
\boxed{
v_*^2-\left(\frac{4a^3}{c^3}-2\right)v_*+1=0,
\qquad
J_{\rm sp}(q):=\frac{S(q)}{1+v_*(q)}
}
\tag{3}
\]

satisfies exactly

\[
\boxed{
J_{\rm sp}^2-SJ_{\rm sp}+\frac{qW^3}{4S}=0,
\qquad J_{\rm sp}(0)=1.
}
\tag{4}
\]

Thus the remaining scalar identity can be written without a conjectural square root as

\[
\boxed{
P(q^3)^{-1}e^{-R_3(q)}=\frac{S(q)}{1+v_*(q)}.
}
\tag{5}
\]

The left side is the geometric function whose convergence was proved in [the rank-three assembly](rank-three-convergence.md). No equality in (5) is asserted here. Equations (1)–(4) are derived from the already evaluated classical profile and elliptic-function identities; they do not use finite-coefficient fitting or the conjectural universal formula.

## Analytic branch

[The profile Ward equation](profile-ward-equation.md), equations (1)–(4), records the full annular root count and contour-displacement proof of (1). On each compact spectral set avoiding \(0,3\), it constructs the unique simple zero in \(\rho<|z|<\rho/|Q|\), holomorphic locally in \((\kappa,Q)\), and fixes the profile ratio by its limit at infinity. The identity \(T_Q(Q/z)=-T_Q(z)\) makes all odd constant-term moments vanish and identifies the plus and minus profile conventions. These are statements about the specified analytic germ and its continuation, not a claim of a global single-valued inverse.

The same note records the normalized Fourier factorization and exact heat flow. The spectral curve agrees with [Grekov–Nekrasov, equations (42) and (51)](https://arxiv.org/html/2403.07168v1#S4) after changing their mass to \(-3\); the direct contour proof specifies its applicability to the trace observable here.

## Physical divisor

For \(a_0+b=3\), the intrinsic classical ratio in the full response reduces to

\[
\mathcal R_{a_0b}^{\rm NS}(\zeta)
=\frac{\mathcal Y(\zeta+b)\mathcal Y(\zeta-3)}
{\mathcal Y(\zeta)\mathcal Y(\zeta-a_0)}
=\frac{z(\zeta+b)}{z(\zeta)}.
\tag{7}
\]

After \(Q=q^3\), a zero of \(1-q^b\mathcal R_{a_0b}^{\rm NS}\) on a chosen continuation sheet gives a zero of

\[
H_b(w)=T_Q(q^{-b}w)-T_Q(w)-b.
\tag{8}
\]

Conversely, a zero of (8) supplies a zero of the symbol when the two inverse branches in (7) are continued to \(w\) and \(q^{-b}w\). This sheet qualification is necessary.

The function \(H_b\) is elliptic on \(\mathbb C^*/Q^{\mathbb Z}\), with exactly two simple poles, at \(1,q^b\). It obeys

\[
H_b(q^b/w)=H_b(w),\qquad
H_2(w)=-H_1(qw),\qquad
H_1(w)+H_1(qw)+H_1(q^2w)=0.
\tag{9}
\]

Its two zeros therefore pair as \(w_+w_-=q^b\), with representatives chosen by continuation near \(q=0\). For \(b=2\), one zero \(w_0(q)\) extends holomorphically from \(w_0(0)=-1/2\), and the other is \(q^2/w_0(q)\). Indeed, \(H_2(w)=T_Q(qw)-T_Q(w)+1\) has the limiting function \((1+2w)/(1-w)\) near \(-1/2\). The implicit function theorem applies because this limiting zero is simple.

The entire divisor has the exact prime-form expression

\[
H_b(w)=C_b
\frac{\vartheta_Q(w/w_+)\vartheta_Q(w/w_-)}
{\vartheta_Q(w)\vartheta_Q(w/q^b)},
\qquad
C_b=\frac{3P(Q)^2\vartheta_Q(q^{-b})}
{\vartheta_Q(1/w_+)\vartheta_Q(1/w_-)}.
\tag{10}
\]

The quotient is elliptic, has the required divisor, and its constant is fixed by the residue \(-3\) of \(H_b(w)\,dw\) at \(w=1\). This proves (10) directly.

## Torsion model

Choose a local logarithm \(v=\log q\), and use the Weierstrass functions for the lattice

\[
\Lambda=2\pi i\mathbb Z+3v\mathbb Z.
\]

Set \(x_0=\wp(v)\) and \(y_0=\wp'(v)\). The required torsion values are

\[
\boxed{
a=1-2T_Q(q)=\frac{\wp''(v)}{\wp'(v)},\qquad
x_0=\frac{a^2}{12},\qquad
y_0=q\frac{P(Q)^9}{P(q)^3}=\frac{c^3}{27}.
}
\tag{11}
\]

For the first identity, write \(t(w)=D\log\vartheta_Q(e^w)=\zeta_\Lambda(w)+1/2-Cw\). If \(\eta_\Omega\) is the quasi-period of \(\zeta_\Lambda\) for \(\Omega=3v\), then \(C\Omega=\eta_\Omega+1\). Since \(2v=-v+\Omega\), the zeta doubling identity gives

\[
3\zeta_\Lambda(v)-\eta_\Omega
=-\frac{\wp''(v)}{2\wp'(v)}.
\]

Substitution proves \(1-6t(v)=\wp''(v)/\wp'(v)\). The Weierstrass doubling formula and \(\wp(2v)=\wp(v)\) give \(a^2=12x_0\).

For the last identity, the sigma duplication formula in multiplicative theta coordinates gives

\[
\wp'(\log z)
=zP(Q)^6\frac{\vartheta_Q(z^2)}{\vartheta_Q(z)^4}.
\]

At \(z=q\), use \(\vartheta_Q(q^2)=\vartheta_Q(q)=P(q)/P(Q)\). Finally,

\[
1-2T_Q(q)
=1+6\sum_{n\ge1}\frac{q^n-q^{2n}}{1-q^{3n}}
=a(q),\qquad
c(q)=3q^{1/3}\frac{P(q^3)^3}{P(q)}.
\]

These are the classical cubic-theta Lambert and product identities. [Hirschhorn–Garvan–Borwein, equations (1.5)–(1.8)](https://doi.org/10.4153/CJM-1993-038-2) give self-contained proofs; their unshifted \(c\) is multiplied here by \(q^{1/3}\) to match \(\Theta_{A_2,1}\). Thus (11) uses the same root-lattice normalization as the old quadratic target.

The Tate model and its complete theta-divisor proof are recorded in [the profile Ward equation](profile-ward-equation.md), equations (9)–(12). In the present Weierstrass normalization it reads

\[
X(z)=\wp(\log z)-x_0,\qquad \eta(z)=y_0V(z),\qquad
\eta^2+aX\eta+y_0\eta=X^3.
\tag{12}
\]

The coordinate change is explicitly

\[
\eta(z)=-\frac12\left[\wp'(\log z)+aX(z)+y_0\right].
\tag{13}
\]

The discriminant of the cubic in \(X\) is \(\eta^2[4a^3\eta-27(\eta+y_0)^2]\). Substitution of \(\eta=y_0V\) and \(27y_0=c^3\) proves (3). The involution \(z\mapsto q^2/z\) sends \(V\) to \(1/V\), so the two finite nonzero critical values are reciprocal. The small value is holomorphic at \(q=0\): multiplying its quadratic by \(c^3\) gives an equation whose derivative in \(V\) at \((q,V)=(0,0)\) is \(-4\).

Finally, \(qW^3/S^3=c^3/a^3\), and (3) gives

\[
\frac{v_*}{(1+v_*)^2}=\frac{c^3}{4a^3}.
\]

This proves the quadratic (4) for \(J_{\rm sp}=S/(1+v_*)\).

## Critical Jacobian

The same branch can be expressed without the degree-three map. The zeta addition identity gives

\[
H_2(qe^s)=a+\frac{3y_0}{\wp(s)-x_0}.
\tag{14}
\]

At either zero, \(\wp(s)=x_0-3y_0/a\). Expanding the Weierstrass cubic at \(x_0\) gives

\[
\wp'(s)^2=4y_0^2\left(1-\frac{27y_0}{a^3}\right),
\]

and therefore

\[
\boxed{\bigl(DH_2(w_\pm)\bigr)^2=\frac49a(a^3-c^3).}
\tag{15}
\]

For the branch \(w_0(q)\to-1/2\), \(DH_2(w_0)\to-2/3\). Hence

\[
\boxed{
J_{\rm sp}(q)=\frac1{2P(q)^3}
\left(a-\frac{3}{2a}DH_2(w_0(q))\right).
}
\tag{16}
\]

Indeed (15) gives the quadratic, and the limiting value selects the same root as (4). Thus the discriminant in the proposed universal function is precisely a critical-point Jacobian of the spectral map. It is not introduced by fitting a modular expression.

## Quantum source boundary

[Grekov–Nekrasov](https://arxiv.org/html/2403.07168v1#S3), equations (35)–(42), passes from the finite-\(\hbar\) Ward identity to the classical product by factorization as \(\hbar\to0\). Appendix (98) factors that classical auxiliary partition sum. It supplies no genus-one determinant or anisotropic second response. The separate limit (96) holds one equivariant parameter fixed and does not identify \(R_3\).

There is a precise correction term. At mass \(m=3\), the auxiliary weight in (35) is

\[
P(Q)^{1-\hbar^2/9}Q^{|\nu|}
\prod_{h\in H(\nu)}\left(1-\frac{\hbar^2}{9h^2}\right).
\]

Let \((x_i,\epsilon_i)\) be the shifted boundary arguments and signs of \(\nu\), and put \(O_\nu=\prod_i\mathcal Y(x_i)^{\epsilon_i}\). Expanding the exact Ward identity using the independently evaluated \(L_1,\mathcal C\) of [the classical trace](classical-profile.md) gives the coefficientwise identity

\[
\boxed{
\sum_\nu Q^{|\nu|}O_\nu
\left[
\sum_i\epsilon_iL_1(x_i)
+\frac12\sum_{i,j}\epsilon_i\epsilon_j\mathcal C(x_i,x_j)
-\frac{\log P(Q)+\sum_{h\in H(\nu)}h^{-2}}9
\right]=0.
}
\tag{17}
\]

Thus differentiating the classical factorization alone omits an auxiliary hook insertion and the connected covariance. Equation (17) is a genuine all-order Ward constraint before performing the auxiliary theta transform; it does not by itself imply (5).

Its hook term is already centered. Indeed, for the uniform auxiliary measure \(\mathbb E_0[F]=P(Q)\sum_\nu Q^{|\nu|}F(\nu)\), differentiating the Nekrasov–Okounkov identity \(\sum_\nu Q^{|\nu|}\prod_h(1-z/h^2)=P(Q)^{z-1}\) at \(z=0\) gives

\[
H_\nu:=\sum_{h\in H(\nu)}h^{-2},\qquad
\mathbb E_0[H_\nu]=-\log P(Q),\qquad
\mathbb E_0[O_\nu(H_\nu+\log P(Q))]
=\operatorname{Cov}_0(O_\nu,H_\nu).
\tag{18}
\]

Thus the last term in (17) is exactly a connected auxiliary hook/profile covariance. Its uninserted mean vanishes, which does not make the covariance vanish. Matching this auxiliary covariance to the bulk covariance and dispersive terms of the rank-three assembly would require a further identity.

## Finite normalization

The character in [Nekrasov, equations (110), (146)–(147), and (153)](https://arxiv.org/html/1512.05388v2#S7.SS1.SSS2) is unnormalized in the auxiliary partition. At \((\varepsilon_1,\varepsilon_2)=(\hbar,-\hbar)\), mass \(3\), and zero Coulomb center, its precise relation to the normalized Grekov–Nekrasov character is

\[
X_\hbar(x)=\sum_\nu Q^{|\nu|}
\prod_{h\in H(\nu)}\left(1-\frac{\hbar^2}{9h^2}\right)
\mathbf O_\nu(x),\qquad
Z_{\rm aux}=P(Q)^{\hbar^2/9-1},
\]

\[
\boxed{\langle X_\hbar(x)\rangle=Z_{\rm aux}x,\qquad
\chi_\hbar=X_\hbar/Z_{\rm aux},\qquad
\langle\chi_\hbar(x)\rangle=x.}
\tag{19}
\]

Here \(\mathbf O_\nu\) denotes the boundary product of the finite-\(\hbar\) random profile. Polynomiality cancels its finite spectral poles only after averaging the complete character. Its leading coefficient is \(Z_{\rm aux}\); its constant term is zero by the boundary-content identity.

For \(\Theta_Q(z)=P(Q)\vartheta_Q(z)\), the exact theta-transform normalization is consequently

\[
\boxed{
\sum_{n\in\mathbb Z}(-z)^nQ^{n(n-1)/2}
\langle X_\hbar(x+3n)\rangle
=Z_{\rm aux}\bigl(x\Theta_Q(z)+3D\Theta_Q(z)\bigr).
}
\tag{20}
\]

The factor \(Z_{\rm aux}\) produces the \(+\log P(Q)\) in (17). In Grekov–Nekrasov's appendix, (97) includes a factor \(P(Q)\) which is absent from (100); its combinatorial product proof factors the unnormalized auxiliary sum. Main equation (42) retains the correct factor. Formula (20) avoids that notational inconsistency.

The 2016 paper states polynomiality as its main theorem and defers the full regularity argument in §8.6. [BPS/CFT III, §§3.4, 4.4–5](https://arxiv.org/html/1701.00189v3#S3.SS4) supplies the crossed-instanton regularity argument using [BPS/CFT II, §8, equations (236)–(252)](https://arxiv.org/html/1608.07272#S8). The latter proves compactness for its specified tori under positive stability and framing nonresonance; [§9.2, equations (258)–(259)](https://arxiv.org/html/1608.07272#S9.SS2) gives fixed-degree polynomiality in framing centers. This is a theorem-based identity, not a conjectural modular evaluation. Its self-dual specialization is legitimate coefficientwise: nonzero \(\hbar\) leaves the background hook denominators nonzero, and the auxiliary denominators are \(9h^2\). Each total \(Q\)-degree contains finitely many pairs of partitions, so rational continuation from generic equivariant parameters gives (19). This argument alone supplies no estimate uniform in instanton degree or \(\hbar\) for summing the series.

## Boundary

The full contour assembly for \(R_3\) contains the dispersive insertion and connected covariance terms in addition to the classical symbol. Their reduction to the critical value or Jacobian in (5) or (16) remains necessary. A degree-two critical divisor alone does not evaluate that connected response. No conclusion about the revised proposition, global modular continuation of the geometric function, or equality of \(J\) and \(J_{\rm sp}\) follows until this remaining identification is proved.
