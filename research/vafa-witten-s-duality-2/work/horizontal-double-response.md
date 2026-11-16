# Horizontal double response

Date: 2026-11-15. Status: exact coefficientwise second/mixed response and marked-vertex reduction, awaiting independent review. All partition sums and normalized averages below are formal in \(q\). No convergence of the content-deformed background is assumed.

## Physical direction and target

Fix the Coulomb parameter \(a=A/2\), put

\[
m=a+\delta,\qquad x=h,\qquad z=-h+\eta,
\]

and keep the ordinary additive adjoint mass \(M=1\). Retaining \(M\) symbolically in intermediate formulas makes the numerator convention explicit. The first and second color partitions are denoted by \(\lambda,\mu\). Their fundamental factors are

\[
P_\lambda(\delta,\eta)
=\prod_{(i,j)\in\lambda}
\bigl(\delta+h(i-j)+(j-1)\eta\bigr),
\]

\[
P_\mu(A+\delta,\eta)
=\prod_{(i,j)\in\mu}
\bigl(A+\delta+h(i-j)+(j-1)\eta\bigr).
\tag{1}
\]

The relevant simple-type combination from the horizontal reduction is

\[
\boxed{
\mathscr R
=-\operatorname{CT}_{h=0}h^2
\left.(\partial_\delta^2+2\partial_\delta\partial_\eta)
\log Z\right|_{\delta=\eta=0}.
}
\tag{2}
\]

Here \(\partial_\delta\) is taken at fixed \(a\), so the framing difference \(A=2a\) does not vary. In coordinates \(\sigma=m+a\), this derivative is
\((\partial_\delta+\partial_\sigma)_{\rm old}\). Omitting the second summand would incorrectly retain a framing derivative and omit the second-color fundamental derivative.

## Generic Ext form

Use

\[
N_{\rho\nu}^{\eta}(v)
=\prod_{\square\in\rho}
\bigl(v-hh_{\rho\nu}+\eta(A_\rho+1)\bigr)
\prod_{\square\in\nu}
\bigl(v+hh_{\nu\rho}-\eta A_\nu\bigr),
\]

\[
D_\nu^\eta(M)=\frac{N_{\nu\nu}^\eta(M)}{N_{\nu\nu}^\eta(0)},\qquad
C_{\mu\lambda}^\eta(A;M)=
\frac{N_{\mu\lambda}^\eta(A+M)
N_{\mu\lambda}^\eta(A-M-\eta)}
{N_{\mu\lambda}^\eta(A)N_{\mu\lambda}^\eta(A-\eta)}.
\tag{3}
\]

The second adjoint argument is \(A-M-\eta\), since the physical numerator is \(e(T\otimes\mathbb C_M)\). The complete fixed-point weight is

\[
W_{\lambda\mu}
=D_\lambda^\eta(M)D_\mu^\eta(M)
C_{\mu\lambda}^\eta(A;M)
P_\lambda(\delta,\eta)P_\mu(A+\delta,\eta).
\tag{4}
\]

At \(\eta=0\), \(D_\nu^0(M)=\prod_{H\in H(\nu)}(1-M^2/(h^2H^2))\).

Let \(Y_\mu^\eta\) be the intrinsic transition profile with vacuum value \(Y_\varnothing^\eta(v)=v\). Relative Ext duality and the first-argument boundary product give the exact second-argument formula

\[
\boxed{
\frac{N_{\mu\lambda}^\eta(v)}{N_{\mu\varnothing}^\eta(v)}
=\prod_{\square=(i,j)\in\lambda}
Y_\mu^\eta(v+c_\square),
\qquad
c_\square=(h-\eta)(j-1)-h(i-1).
}
\tag{5}
\]

Indeed the first-argument multiplier is
\(-Y_\mu^\eta(c_\square-\eta-v)\), while
\(N_{\lambda\mu}^\eta(-v-\eta)=(-1)^{|\lambda|+|\mu|}N_{\mu\lambda}^\eta(v)\).
The signs cancel in the quotient (5). Thus the cross-color dressing is a finite product of actual transition profiles for every \(\lambda\), rather than an entrywise inverse of a vertex operator.

## Formal baseline and two-defect expansion

Let \(Z_\varnothing(\delta,\eta)\) be the sum of (4) with \(\lambda=\varnothing\), and let \(\langle\cdot\rangle\) denote its normalized formal average at \(\delta=\eta=0\). Its weight is precisely

\[
q^{|\mu|}D_\mu^0(M)
\prod_{(i,j)\in\mu}
\frac{(A+h(i-j))^2-M^2}{A+h(i-j)}.
\tag{6}
\]

The series has constant term one, so its formal inverse exists. The content potential in (6) is retained in every average.

If \(\lambda\) has Durfee length \(d\), its fundamental factor contains
\(\prod_{i=1}^d(\delta+(i-1)\eta)\). Hence, coefficientwise,

\[
\frac{Z}{Z_\varnothing}
=1+\delta\,\mathcal A(\delta,\eta)
+\delta(\delta+\eta)\,\mathcal B+O((\delta,\eta)^3),
\tag{7}
\]

where \(\mathcal A\) includes the complete Durfee-one regular weight and its varying normalized baseline, and \(\mathcal B\) is the Durfee-two leading coefficient. Therefore

\[
\boxed{
(\partial_\delta^2+2\partial_\delta\partial_\eta)
\log\frac Z{Z_\varnothing}\bigg|_0
=2(\mathcal A_\delta+\mathcal A_\eta)
+4\mathcal B-\mathcal A_0^2.
}
\tag{8}
\]

The coefficient \(4\) is fixed by the genuine zero factor \(\delta(\delta+\eta)\). Replacing it by \(\delta^2\) would lose half the Durfee-two contribution to this target.

## All-size two-hook kernel

For a hook \(\lambda=(\alpha+1,1^\beta)\), let \(L=\alpha+\beta+1\), \(t=M/h\), and define

\[
D_{\alpha|\beta}(t)=
\left(1-\frac{t^2}{L^2}\right)
\prod_{j=1}^{\alpha}\left(1-\frac{t^2}{j^2}\right)
\prod_{j=1}^{\beta}\left(1-\frac{t^2}{j^2}\right).
\]

Its released first coefficient, normalized relative to the same background \(\mu\), is

\[
\boxed{
K_{\alpha|\beta}(\mu)
=(-1)^\alpha h^{L-1}\alpha!\beta!\,
D_{\alpha|\beta}(t)
\prod_{k=-\beta}^{\alpha}
\frac{Y_\mu^0(A+M+hk)Y_\mu^0(A-M+hk)}
{Y_\mu^0(A+hk)^2}.
}
\tag{9}
\]

Thus \(\mathcal A_0=\langle K\rangle\), with
\(K(\mu)=\sum_{\alpha,\beta\ge0}q^L K_{\alpha|\beta}(\mu)\).

For a Durfee-two partition with Frobenius data
\(\alpha_1>\alpha_2\ge0\), \(\beta_1>\beta_2\ge0\), put

\[
L_i=\alpha_i+\beta_i+1,\quad
d_\alpha=\alpha_1-\alpha_2,\quad d_\beta=\beta_1-\beta_2,
\quad U=\alpha_1+\beta_2+1,\quad V=\alpha_2+\beta_1+1.
\]

Its full leading coefficient is the product of the two kernels (9) times

\[
\boxed{
\mathcal I_t=
\left(\frac{d_\alpha d_\beta}{UV}\right)^2
\frac{(t^2-U^2)(t^2-V^2)}
{(t^2-d_\alpha^2)(t^2-d_\beta^2)}.
}
\tag{10}
\]

Consequently

\[
\boxed{
\mathcal B=
\left\langle
\sum_{\substack{\alpha_1>\alpha_2\ge0\\\beta_1>\beta_2\ge0}}
q^{L_1+L_2}
K_{\alpha_1|\beta_1}K_{\alpha_2|\beta_2}\mathcal I_t
\right\rangle.
}
\tag{11}
\]

The finite Frobenius determinant proof is in [the horizontal Frobenius kernel](horizontal-frobenius-kernel.md). The cross-color profile product factors independently over the two diagonal-hook content intervals; all pair interaction is the explicit scalar (10). No extra path multiplicity occurs, because ordered Frobenius coordinates uniquely specify the partition.

## Genuine hook regular derivative

Define the physical shape logarithmic derivatives at \(\eta=0\),

\[
S_{\rho\nu}(v)=
\sum_{\square\in\rho}\frac{A_\rho+1}{v-hh_{\rho\nu}}
-\sum_{\square\in\nu}\frac{A_\nu}{v+hh_{\nu\rho}},
\qquad n_{\rho\nu}(v)=\log N_{\rho\nu}^0(v),
\]

\[
Q_\nu=S_{\nu\nu}(M)-S_{\nu\nu}(0),
\]

\[
\Gamma_{\mu\lambda}
=S_{\mu\lambda}(A+M)+S_{\mu\lambda}(A-M)-2S_{\mu\lambda}(A)
-n'_{\mu\lambda}(A-M)+n'_{\mu\lambda}(A).
\tag{12}
\]

Thus \(Q_\nu=\partial_\eta\log D_\nu^\eta(M)|_0\) and
\(\Gamma_{\mu\lambda}=\partial_\eta\log C_{\mu\lambda}^\eta(A;M)|_0\).
The two argument-derivative terms in \(\Gamma\) retain the shifted masses in (3).

For the hook \((\alpha|\beta)\), the two regular released scores are exactly

\[
r_\delta=\frac{H_\beta-H_\alpha}{h},\qquad
r_\eta=-\frac{\alpha}{h}+Q_\lambda+
\Gamma_{\mu\lambda}-\Gamma_{\mu\varnothing}.
\tag{13}
\]

The first is the reciprocal-content sum. The fundamental contribution to \(r_\eta\) is \(-\alpha/h\): every off-diagonal first-row box contributes \(-1/h\), while the first-column boxes have \(j-1=0\). No framing derivative occurs at fixed \(a\).

The shape expression in (12) is already the genuine derivative in the physical fixed-point basis. If it is replaced by a fixed Heisenberg operator, the associated Jack basis transport must also be included. Setting that transport to zero would change (13).

## Complete connected formula

The baseline scores at the self-dual point are

\[
b_\delta(\mu)=\sum_{(i,j)\in\mu}\frac1{A+h(i-j)},
\]

\[
b_\eta(\mu)=Q_\mu+\Gamma_{\mu\varnothing}
+\sum_{(i,j)\in\mu}\frac{j-1}{A+h(i-j)},
\]

\[
b_{\delta\delta}+2b_{\delta\eta}
=-\sum_{(i,j)\in\mu}
\frac{2j-1}{(A+h(i-j))^2}.
\tag{14}
\]

Put

\[
K_{\rm reg}(\mu)=
\sum_{\alpha,\beta\ge0}
q^{L}K_{\alpha|\beta}(\mu)(r_\delta+r_\eta).
\]

Differentiation of the normalized formal average gives

\[
\mathcal A_\delta+\mathcal A_\eta
=\langle K_{\rm reg}\rangle+
\operatorname{Cov}(K,b_\delta+b_\eta).
\]

The baseline logarithmic contribution is

\[
\mathscr D_\varnothing=
\langle b_{\delta\delta}+2b_{\delta\eta}\rangle
+\operatorname{Var}(b_\delta)
+2\operatorname{Cov}(b_\delta,b_\eta).
\]

Thus the entire requested double response, including every connected subtraction, is

\[
\boxed{
\mathscr R=
-\operatorname{CT}_{h=0}h^2
\left[
\mathscr D_\varnothing
+2\langle K_{\rm reg}\rangle
+2\operatorname{Cov}(K,b_\delta+b_\eta)
+4\mathcal B-\langle K\rangle^2
\right]_{M=1}.
}
\tag{15}
\]

All Durfee-one regular derivatives and all Durfee-two configurations occur. No derivative of a Durfee-two regular factor is needed: it multiplies an existing quadratic zero and starts in total degree three.

## Two-parameter marked creation vertex

The mixed target has a useful exact operator form. Row reversal in the fundamental product proves, for every partition,

\[
\boxed{P_\lambda(\delta,\eta)
=N_{\lambda\varnothing}^\eta(\delta-\eta).}
\tag{16}
\]

Therefore along \(\delta=\eta=s\), still at fixed \(a\), the two fundamentals become

\[
P_\lambda(s,s)=N_{\lambda\varnothing}^s(0),
\qquad
P_\mu(A+s,s)=N_{\mu\varnothing}^s(A).
\tag{17}
\]

The released color is an actual marked Ext creation vertex. Normalize its vacuum column by
\(K_{\lambda\varnothing}(\delta,\eta)=P_\lambda(\delta,\eta)/N_{\lambda\lambda}^\eta(0)\).
The annihilation factor of the Carlsson–Okounkov operator kills the vacuum, and its creation coefficient simplifies exactly:

\[
\theta-1+\frac{\delta-\eta}{h}\theta
=\frac{\delta}{h\alpha},
\qquad \alpha=1-\eta/h,\quad\theta=\alpha^{-1}.
\]

Consequently the physical vacuum-column identity holds for both parameters:

\[
K(\delta,\eta)|0\rangle
=\exp\left[-\frac{\delta}{h\alpha}C_h\right]|0\rangle.
\]

After degree normalization and isometric transport to the Hall basis, the current is the bare \(C=\sum_{n>0}\alpha_{-n}/n\), and the same column becomes

\[
\boxed{
K^{\rm Hall}(\delta,\eta)|0\rangle
=\exp\left[-\frac{\delta}{h\sqrt\alpha}C\right]|0\rangle,
\quad
(K_{\delta\delta}^{\rm Hall}+2K_{\delta\eta}^{\rm Hall})|_0
=\frac{C^2-C}{h^2}.
}
\tag{18a}
\]

In particular, its normal derivative is \(-C/h\), and its mixed derivative is \(-C/(2h^2)\). The metric factor is necessary for the coefficient of \(C\) in (18a). The regular \(\lambda\)-dressing has no \(\delta\)-variation at fixed \(a\); the remaining \(\delta\)-dependence is the second-color fundamental factor, already included in (14).

On the diagonal direction, normalize by
\(K_{0,\lambda\varnothing}=N_{\lambda\varnothing}^s(0)/N_{\lambda\lambda}^s(0)\).
In the physical Nakajima convention,

\[
\boxed{
K_0(s)=
\exp\left[-\frac{s/h}{1-s/h}C_h\right],
\qquad
C_h=\sum_{n>0}\frac{h^{-n}p_n}{n}.
}
\tag{18}
\]

Hence \(K_0'(0)=-C_h/h\) and
\(K_0''(0)=(C_h^2-2C_h)/h^2\).
The regular dressing in this representation is explicit:

\[
\mathcal H_\lambda(s)=
\sum_\mu q^{|\mu|}
N_{\lambda\lambda}^s(M)D_\mu^s(M)
C_{\mu\lambda}^s(A;M)N_{\mu\varnothing}^s(A),
\]

\[
Z(s,s)=\sum_\lambda q^{|\lambda|}
\mathcal H_\lambda(s)K_{0,\lambda\varnothing}(s).
\tag{19}
\]

The genuine derivative of \(\mathcal H\), including its basis conversion when represented in a fixed Fock space, remains part of the second response. The exact orthonormal Hall pairing and its released-vacuum connection are developed in [the horizontal marked-vertex note](horizontal-marked-vertex.md). Formula (18) alone does not replace that derivative.

Since \(Z/Z_\varnothing=1\) identically at \(\delta=0\), its pure \(\eta\)-derivatives vanish. Thus the released part of
\((\partial_\delta^2+2\partial_\delta\partial_\eta)\log Z\)
is precisely the second derivative of
\(\log[Z(s,s)/Z_\varnothing(s,s)]\).
This proves that the zero-Ext vertex retains both the coefficient \(4\mathcal B\) and the hook regular derivatives in (15). It gives an all-size current formulation of the same response.

## Scope

The background (6) is a content-deformed fermionic trace, not the undeformed NO oscillator state. Its ordinary fixed-\(h\) series can have zero convergence radius. Every formula here is consequently coefficientwise formal, with generic auxiliary parameters before the prescribed Laurent extraction.

Equation (15) reduces the required horizontal response to explicit formal Frobenius/profile insertions, and (18)–(19) provide an exact marked-current alternative. Evaluating the resulting finite part, proving the needed coefficient bounds after cancellation, and performing the Mochizuki residue remain separate requirements.
