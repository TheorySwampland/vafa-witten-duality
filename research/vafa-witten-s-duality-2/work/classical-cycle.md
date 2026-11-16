# Classical cycle closure

Date: 2026-11-15. Status: exact classical period evaluation, awaiting independent review. This note fixes the bank and contour signs in the classical cycle argument. The resulting rank-three quadratic and its geometric flux application are assembled separately.

## Classical observable

Put \(Q=q^3\), \(T(z)=3D_z\log\theta_Q(z)\), and let \(z_\kappa=z_*(\kappa)\) be the intrinsic inverse branch \(T(z_\kappa)=\kappa\). Define

\[
p_\kappa=(DT)(z_\kappa),\qquad
X_b(\kappa)=q^b\frac{z_{\kappa+b}}{z_\kappa},\qquad
\rho(X)=\frac{X}{1-X},
\]

\[
W_{ij}(\kappa)=
\frac{(p_{\kappa+j}-p_{\kappa+i})^2}
{p_{\kappa+i}p_{\kappa+j}},\qquad
G_b(\kappa)=\rho(X_b(\kappa))W_{0b}(\kappa),
\quad b=1,2.
\tag{1}
\]

These are the classical activities arising by differentiating the dilogarithm contribution to the complete first shape response. They are distinct from the quantum logarithmic insertions \(\Xi_bf_b\). In particular their reflected cycle equations have a different null space.

Let \(C_0\) be a neck circle enclosing the central inverse-profile cut, with
\(|q|^{3/2}\ll\eta\ll|q|\), and write

\[
I_b^0=\operatorname{Res}_{C_0}G_b,\qquad
R_b=\operatorname{Res}_{C_0}W_{0b}.
\]

No physical zero \(X_b=1\) lies inside this neck on either inverse bank.

## Bank identity and contour sign

Across the central cut, the roots \(z_\kappa\) and \(Qz_{\kappa+3}\) exchange; the shifted roots at \(\kappa+1,\kappa+2\) remain unchanged. Thus, with \(a=3-b\),

\[
X_b^-=\bigl(X_a^+(\kappa+b)\bigr)^{-1},\qquad
W_{0b}^-=W_{b3}^+.
\]

Since \(\rho(X^{-1})=-1-\rho(X)\), this gives

\[
\boxed{
G_b^-=-G_a^+(\kappa+b)-W_{b3}^+.
}
\tag{2}
\]

The other translated profile cut of \(G_a(\kappa+b)\) gives the complementary identity

\[
\boxed{
G_a^-(\kappa+b)=-G_b^+(\kappa)-W_{0b}^+.
}
\tag{3}
\]

Subtract the two cut jumps. Their common activity terms cancel:

\[
(G_b^+-G_b^-)
-\bigl(G_a^+(\kappa+b)-G_a^-(\kappa+b)\bigr)
=W_{b3}^+-W_{0b}^+.
\]

The right side is the negative cut jump of \(W_{0b}\), because
\(W_{0b}^-=W_{b3}^+\). Integrating along one consistently oriented bank therefore proves

\[
\boxed{
I_b^0-I_a^{C_b}=-R_b.
}
\tag{4}
\]

There is no factor two in (4): it integrates one bank difference, rather than integrating the difference once more around the entire cut.

The inverse-coordinate reflection gives

\[
z_{3-\kappa}=z_\kappa^{-1},\qquad p_{3-\kappa}=p_\kappa.
\]

Consequently \(G_a(b-\kappa)=G_a(\kappa)\). The substitution
\(\kappa=b-t\) maps the translated \(C_b\)-cycle to \(C_0\), with the minus sign from its differential:

\[
I_a^{C_b}=-I_a^0.
\]

Combining with (4) yields the exact classical common-cycle identity

\[
\boxed{I_1^0+I_2^0=-R_1=-R_2.}
\tag{5}
\]

Thus the classical activity pairing determines the sum that remained undetermined by the quantum logarithmic cycle equations. No quantum common-period identity is assumed here.

## Marked outer residue

On the fixed physical endpoint contour there is one additional zero of \(1-X_1\), and no additional zero of \(1-X_2\). The winding argument and the scale separation establishing this are recorded in the marked-cycle note. Let its marked root be \(\kappa_c\), and put

\[
\Delta p=p_{\kappa_c}-p_{\kappa_c+1}.
\]

At \(X_1=1\),

\[
\partial_\kappa\log X_1
=\frac1{p_{\kappa+1}}-\frac1{p_\kappa}.
\]

Hence the physical residue is

\[
\boxed{
\operatorname{Res}_{\kappa_c}\rho(X_1)W_{01}
=p_{\kappa_c+1}-p_{\kappa_c}
=-\Delta p.
}
\tag{6}
\]

It follows that the sum on the two original outer contours is

\[
I_1^{\rm out}+I_2^{\rm out}=-R_1-\Delta p.
\tag{7}
\]

This uses the marked principal-sheet zero. It does not replace the second edge by a guessed principal critical point.

## Heat identity and evaluation

Let \(\mathsf S(Q)=\sum_{m\ge1}mQ^m/(1-Q^m)\). The complete classical coefficient is

\[
F_+(q)=
-\sum_{b=1}^2\operatorname{Res}_{\kappa=0}
\operatorname{Li}_2(X_b(\kappa))
-2(U_1(Q)+U_2(Q))-3\log P(Q).
\tag{8}
\]

The classical-profile and diagonal calculations already establish this normalization. Write

\[
\mathcal V_j(Q)=
\operatorname{CT}_{z,w}
\frac{(DT(z))^2}{j-T(z)-T(w)},\qquad
\mathcal V_\Sigma=\mathcal V_1+\mathcal V_2.
\]

The heat equation gives \(D_qU_j=-3\mathcal V_j/2\). Moreover

\[
D_q\log X_b
=-\frac32\partial_\kappa(p_{\kappa+b}-p_\kappa).
\]

Differentiating (8) and integrating by parts on the original endpoint contours yields the exact scalar heat formula

\[
\boxed{
D_qF_+
=\frac32(I_1^{\rm out}+I_2^{\rm out})
+3\mathcal V_\Sigma+9\mathsf S(Q).
}
\tag{9}
\]

For clarity, \(\partial_\kappa\log(1-X_b)
=\rho(X_b)(p_{\kappa+b}-p_\kappa)/(p_\kappa p_{\kappa+b})\); this fixes the positive sign of the activity integral in (9).

The pure NO period residue, proved in [the classical-period calculation](classical-period.md), is

\[
\boxed{
R_1=2\mathcal V_\Sigma+\frac23-12\mathsf S(Q).
}
\tag{10}
\]

It is obtained by enlarging the auxiliary contour through one period, retaining the theta pole at \(z=1\). Equations (7), (9), and (10) cancel the entire background period and give

\[
D_qF_+=27\mathsf S(Q)-1-\frac32\Delta p.
\]

Let \(y_+(q)\) be the marked unscaled Tate critical value with \(y_+(0)=4/27\). Its exact critical-point heat equation is
\(D_q\log y_+=1+3\Delta p/2\). Therefore

\[
D_qF_+=27\mathsf S(Q)-D_q\log y_+.
\]

Since \(D_q\log P(q^3)=-3\mathsf S(q^3)\), and \(F_+(0)=0\), integration fixes the constant:

\[
\boxed{
F_+(q)
=-\log\left(\frac{27y_+(q)}4\right)-9\log P(q^3).
}
\tag{11}
\]

The logarithms are the cusp branches. Equation (11) is an all-order analytic identity, using the already established positive-radius bounds. It supplies the classical period required by the geometric exceptional-flux ratio. Its application to the rank-three quadratic uses that separate geometric ratio and the proved blowup sum, rather than an identification with the unresolved one-loop determinant period.
