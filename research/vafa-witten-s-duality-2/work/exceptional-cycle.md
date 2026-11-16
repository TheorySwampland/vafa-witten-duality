# Exceptional flux and the polar response

Date: 2026-11-15. Status: exact geometric flux identity, polar classification and rank-three quadratic corollary, awaiting independent review. The classical-period evaluation used in the corollary is proved separately.

## Result

The actual rank-three exceptional color degree \((1,0,-1)\) can be related to the first shape response, without identifying it with an analytically exchanged critical branch. Write \(J_{\rm exc}\) for this geometric contribution and \(J=\overline B_3^{-1}\) for the zero-flux contribution. Then

\[
\boxed{
\frac{J_{\rm exc}(q)}{J(q)}
=\frac{27q}{4}P(q^3)^9\exp F_+(q),
}
\tag{1}
\]

where \(F_+\) is the already evaluated coefficient of \(u\) in the complete normalized first shape response from [the diagonal response](diagonal-response.md), equation (11). This formula concerns the two actual localization contributions in the proved blowup sum

\[
J+J_{\rm exc}=S.
\tag{2}
\]

Its proof also gives a geometric polar bound for the arithmetic-framing free energy: it has only homogeneous degrees \(-2\) and \(-1\), with coefficients specified in (14) below. The proof uses the regularity of the individual geometric flux quotients and an exact mass-reflection reparametrization. It does not import a regularity theorem for the pure-gauge integrand.

The separate [classical-period theorem](classical-period.md) evaluates the first response:

\[
\boxed{
F_+(q)=
-\log\!\left(\frac{27y_+(q)}4\right)-9\log P(q^3),
}
\tag{3}
\]

where \(y_+(0)=4/27\) is the nonvanishing critical value of the unscaled Tate coordinate in [the profile Ward equation](profile-ward-equation.md). Equation (3) is not assumed in proving (1). Combining their independent arguments with (2) proves the actual flux identification and the rank-three quadratic in the final section.

## Actual exceptional localization factor

Let \(Z_\rho(q;x,z)\) denote the cohomological adjoint Nekrasov function with adjoint mass one and framing parameters \((0,\rho,2\rho)\). The arithmetic function used in the analytic notes is \(Z_1\). The supplied Arbesfeld–Kool–Laarakker source gives the exceptional fixed component with color degrees \(k=(1,0,-1)\): see `eqn:NYlbdef`, `lem:comb`, `eq:GfromchiBl`, and the subset correspondence in the [blowup proof](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex:1264).

For this vector,

\[
D_k=\frac16\sum_{i<j}(k_i-k_j)^2=1,
\]

\[
S_k=2y^{-1}+y^{-2}(1+t_1^{-1}+t_2^{-1})+y^2t_1t_2.
\tag{4}
\]

The character is obtained by substituting \(k\) in the finite edge sum of the source. Its symmetrized genus is

\[
\begin{aligned}
\Upsilon_k={}&y^{-3}
\left(\frac{1-y^2}{1-y}\right)^2
\frac{1-y^3}{1-y^2}
\frac{1-y^3t_1}{1-y^2t_1}
\frac{1-y^3t_2}{1-y^2t_2}\\
&\qquad\times
\frac{1-y^{-1}t_1^{-1}t_2^{-1}}
{1-y^{-2}t_1^{-1}t_2^{-1}}.
\end{aligned}
\]

Use the analytic cohomological conventions
\(t_1=e^{-hx}\), \(t_2=e^{-hz}\), \(y=e^{-h}\), \(e_i=e^{hi}\), and take the common \(h\to0\) limit. The edge factor becomes

\[
\boxed{
E(x,z)=\frac{6(3+x)(3+z)(1+x+z)}
{(2+x)(2+z)(2+x+z)},\qquad E(0,0)=\frac{27}{4}.
}
\tag{5}
\]

The natural fibers of \(\mathcal O(C)\) at the two exceptional fixed points have characters \(t_1,t_2\). Thus the two chart framings are \(a_i-k_ix\) and \(a_i-k_iz\). Removing a common framing shift gives arithmetic spacings \(1+x\) and \(1+z\), respectively; the adjoint mass is still one. Therefore the exact equivariant contributions are

\[
J_0(q;x,z)=
\frac{Z_1(q;x,z-x)Z_1(q;x-z,z)}{Z_1(q;x,z)},
\]

\[
\boxed{
J_k(q;x,z)=qE(x,z)
\frac{Z_{1+x}(q;x,z-x)Z_{1+z}(q;x-z,z)}{Z_1(q;x,z)}.
}
\tag{6}
\]

Their coefficientwise nonequivariant limits are \(J\) and \(J_{\rm exc}\). The compact toric comparison gives regularity of each prescribed flux expression separately. In particular, after removing the leading factor \(qE\), their quotient is a power series in \(q\) with constant term one and coefficients regular at \((x,z)=(0,0)\). The other rank-three color fluxes vanish at this specialization, yielding (2). The source proof does not identify \(J_k\) with a changed spectral branch.

## Mass reflection on the self-dual base

For arbitrary framing, the tangent weights occur in symplectic pairs \(w,\eta-w\), with \(\eta=x+z\). Their adjoint factors show directly that the local function is invariant under

\[
m\longmapsto\eta-m.
\tag{7}
\]

It is also invariant under a common framing translation, under framing permutations, under exchanging the two tangent axes, and under a common nonzero scaling of all tangent, framing and mass parameters. The last statement is homogeneity of the cohomological Euler ratio.

Set the base weights to \((x,z)=(s,-s)\), and put \(u=s^{-1}\). The first chart in (6) has weights \((s,-2s)\), framing spacing \(1+s\), and mass one. Reflection (7) replaces its mass by \(-1-s\). Color reversal changes its framing, up to a common translation, to spacing \(-1-s\). Rescaling all parameters by \(-1-s\) then restores mass and framing spacing one. Its tangent weights become

\[
\left(-\frac{s}{1+s},\frac{2s}{1+s}\right).
\]

The second chart similarly becomes, after exchanging the axes,

\[
\left(\frac{s}{1-s},-\frac{2s}{1-s}\right).
\]

Define the formal Laurent free energy

\[
\mathcal F(u)=\log Z_1(q;u^{-1},-2u^{-1}).
\]

Taking the ratio of the two expressions in (6) gives the exact identity

\[
\boxed{
\frac{J_k(q;s,-s)}{qE(s,-s)J_0(q;s,-s)}
=\exp\bigl[
\mathcal F(u-1)+\mathcal F(-u-1)
-\mathcal F(u)-\mathcal F(-u)\bigr].
}
\tag{8}
\]

The two translations by one are geometric consequences of this nonzero flux. Formula (8) is neither a Weyl symmetry at unchanged parameters nor an exchange of the two Tate branches.

## Polar cocycle classification

For each coefficient of \(q\), expand the arithmetic-framing free energy homogeneously in \((x,z)\). There are finitely many terms of negative degree. Let \(L_{-N}(x,z)\), \(N\ge1\), denote one such homogeneous term.

Regularity of the zero-flux quotient in (6) implies

\[
L_{-N}(x,z-x)+L_{-N}(x-z,z)-L_{-N}(x,z)=0.
\tag{9}
\]

Axis exchange makes \(L_{-N}\) symmetric. Before cancellation, the only possible finite nonzero poles in the ratio \(\beta=z/x\) arise from self-color hook weights and lie on the positive real axis. Off-diagonal framing differences have nonzero integer constant terms at \((x,z)=0\), so they introduce no other poles in a homogeneous coefficient.

Write \(L_{-N}(s,\beta s)=s^{-N}f(\beta)\). If \(f\) had a positive finite pole \(p\) of largest size, equation (9) at \(\beta=p+1\) would have a pole only in its first term: the second argument is negative, and the third lies beyond the largest pole. Therefore \(f\) is a Laurent polynomial, and symmetry gives

\[
f(\beta)=\beta^{-N}f(\beta^{-1}).
\]

The cocycle equation is

\[
f(\beta-1)+(1-\beta)^{-N}
f\!\left(\frac{\beta}{1-\beta}\right)-f(\beta)=0.
\tag{10}
\]

Its complete negative-degree classification is

\[
\boxed{
\begin{array}{ll}
N=1:&L_{-1}=d(x^{-1}+z^{-1}),\\
N=2:&L_{-2}=c/(xz),\\
N\ge3\text{ odd}:&L_{-N}=c_N(x^{-N}+z^{-N}),\\
N\ge4\text{ even}:&L_{-N}=0.
\end{array}
}
\tag{11}
\]

Here is an elementary proof of completeness. Let \(M\) be the largest exponent in \(f\). At infinity, the second term in (10) is \(O(\beta^{-N})\); if \(M>0\), the first minus third terms have a nonzero term of order \(\beta^{M-1}\), a contradiction. Thus \(M\le0\). If \(M=-j<0\), the first minus third terms start at \(\beta^{-j-1}\), forcing \(j\ge N-1\). Symmetry also gives \(2j\le N\). For \(N\ge3\) this is impossible, so \(M=0\) and the lowest exponent is \(-N\).

For \(N\ge3\), the first nonzero negative exponent \(-j\) must again have \(j\ge N-1\). Symmetry rules out \(j=N-1\), since it would give a term of exponent \(-1\). Hence \(f=c_N(1+\beta^{-N})\). Its cocycle defect is \(c_N(1+(-1)^N)(\beta-1)^{-N}\), proving the last two lines of (11). For \(N=1,2\), substitution of the remaining symmetric Laurent polynomials gives the first two lines.

## Exceptional regularity removes the odd ambiguity

The odd terms with \(N\ge3\) are genuine solutions of the zero-flux cocycle. They vanish on the self-dual line and cannot be excluded by that line or the zero-flux blowup alone.

The actual exceptional quotient supplies the missing constraint. Along \((s,-2s)\), the term in the third line of (11) is

\[
c_N(1-2^{-N})u^N.
\]

For odd \(N\), the translated difference in (8) has leading term

\[
-2N c_N(1-2^{-N})u^{N-1}.
\tag{12}
\]

The left side of (8), after its displayed nonzero leading factor is removed, has coefficients regular at \(u=\infty\). Its formal logarithm therefore does too. At a fixed \(q\)-degree, take the highest odd \(N\ge3\) remaining in (11). Equation (12) cannot be canceled by a lower-degree odd term, and there is no higher even polar term. Thus \(c_N=0\); descent removes every such term.

Consequently the complete arithmetic free energy has the polar form

\[
\log Z_1(q;x,z)
=\frac{C(q)}{xz}
+D(q)\frac{x+z}{xz}
+O_{\rm hom}(0).
\tag{13}
\]

This argument is coefficientwise and needs no uniform equivariant convergence assumption.

## Identification with the first response

The exact self-dual product gives \(C(q)=-9\log P(q^3)\). The complete first derivative already evaluated in [the diagonal response](diagonal-response.md) is

\[
\left.\partial_\beta\log Z_1(q;s,\beta s)\right|_{\beta=-1}
=9u^2\log P(q^3)+uF_+(q)+O(u^{-1}).
\]

Differentiating (13) at \(\beta=-1\) therefore gives \(D=-F_+\), so

\[
\boxed{
\log Z_1(q;x,z)
=-\frac{9\log P(q^3)}{xz}
-F_+(q)\frac{x+z}{xz}
+O_{\rm hom}(0).
}
\tag{14}
\]

In particular the polynomial part of \(\mathcal F(u)\) is

\[
\mathcal F(u)=\frac92\log P(q^3)u^2
-\frac12F_+(q)u+O(u^0).
\]

The translated difference in (8) has constant term \(9\log P(q^3)+F_+\). Its remaining terms have negative degree. Taking the geometric limit in (8), using (5), proves (1).

## General arithmetic rank

The polar classification argument extends to every rank \(r\), without asserting convergence of its finite part. Choose the allowed exceptional vector \(k_i=-i\), \(0\le i<r\). Its total first Chern degree is \(-r(r-1)/2\), which is permitted in the source blowup formula, and

\[
D_k=\frac{r(r^2-1)}{24}.
\]

All adjacent differences are one, so the source's edge specialization is nonzero. Both local framings again have spacings \(1+x\) and \(1+z\). The same mass reflection, color reversal and homogeneity give exactly the two translations in (8); only the nonzero leading edge factor and the power \(q^{D_k}\) change. Removing those factors leaves a regular formal unit. The proof of (11)–(13) is independent of rank and removes every higher odd polar degree in the same way. Therefore

\[
\log Z_r(q;x,z;\text{arithmetic framing})
=\frac{C_r(q)}{xz}+D_r(q)\frac{x+z}{xz}+O_{\rm hom}(0),
\qquad C_r(q)=-r^2\log P(q^r).
\tag{14a}
\]

If \(F_{r,+}\) denotes the \(u\)-coefficient of the first shape response, then \(D_r=-F_{r,+}\). This is a coefficientwise geometric polar bound. It does not evaluate \(F_{r,+}\), the finite part, or the full higher-rank partition function.

## Classical-period evaluation

The first-response evaluation writes

\[
F_+(q)=
-\sum_{b=1}^2\operatorname{Res}_{\kappa=0}
\operatorname{Li}_2\!\left(q^b\mathcal R_{3-b,b}^{\rm NS}(\kappa;q^3)\right)
-2U_1(q^3)-2U_2(q^3)-3\log P(q^3).
\tag{15}
\]

The minus sign in front of the intrinsic-coordinate residue is the coordinate reversal from the original ribbon convention. The functions \(U_j\) are the explicitly evaluated ordinary-hook resolvents in [the diagonal response](diagonal-response.md), equation (4).

Combining (1) with the proved geometric sum (2) gives the exact formula

\[
\boxed{
J(q)=\frac{S(q)}{1+\frac{27q}{4}P(q^3)^9e^{F_+(q)}}.
}
\tag{16}
\]

The spectral critical values satisfy \(y_+y_-=q^2\), with \(y_+(0)=4/27\). The separate classical-period proof establishes
\(D_qF_+=27\mathsf S(q^3)-D_q\log y_+\), where \(\mathsf S(Q)=\sum_{n\ge1}nQ^n/(1-Q^n)\). Since \(D_q\log P(q^3)=-3\mathsf S(q^3)\), the cusp conditions \(F_+(0)=0\), \(y_+(0)=4/27\) give (3). Equivalently,

\[
\boxed{
\sum_{b=1}^2\operatorname{Res}_{\kappa=0}
\operatorname{Li}_2\!\left(q^b\mathcal R_{3-b,b}^{\rm NS}(\kappa;q^3)\right)
+2U_1(q^3)+2U_2(q^3)
=\log\!\left(\frac{27y_+(q)}4\right)+6\log P(q^3).
}
\tag{17}
\]

All terms in (17) are classical-profile quantities; no dispersive correction or connected covariance enters this evaluation. Its heat, neck-cycle and NO-pole calculation is in [the classical-period proof](classical-period.md).

## Rank-three quadratic corollary

Substituting (3) into the geometric ratio (1) gives

\[
\boxed{\frac{J_{\rm exc}}J=\frac q{y_+}=:r.}
\tag{18}
\]

Thus the known blowup sum fixes the common factor:

\[
\boxed{J=\frac{S}{1+r},\qquad J_{\rm exc}=\frac{Sr}{1+r}.}
\tag{19}
\]

This identifies the actual nonzero color-flux contribution, rather than defining it by analytic branch exchange. The nonvanishing critical value satisfies

\[
(y_++q)^2=\frac{4A^3}{27}y_+,
\qquad \frac{r}{(1+r)^2}=\frac{27q}{4A^3}.
\]

For the source's ordinary power-series normalization, put \(a=\Theta_{A_2,0}(q)\), \(P=P(q)\), \(P_3=P(q^3)\). The exact theta identities in [the cubic-target note](cubic-theta-target.md) give

\[
S=\frac a{P^3},\qquad
W=\frac{3P_3^3}{P^4},\qquad
A^3=\frac{a^3P^3}{P_3^9}.
\]

Therefore (19) implies

\[
J(S-J)=\frac{S^2r}{(1+r)^2}
=\frac{27qP_3^9}{4aP^9}
=\frac{qW^3}{4S}.
\]

Equivalently,

\[
\boxed{J(q)^2-S(q)J(q)+\frac{qW(q)^3}{4S(q)}=0,\qquad J(0)=1.}
\tag{20}
\]

The cusp condition selects the branch, since \(r(0)=0\) and \(S(0)=1\). This deduction uses the proved geometric flux sum, the polar response, and the separately evaluated classical period. It bypasses the direct global genus-one energy evaluation; it does not claim that the marked one-loop cycle calculation has been completed. The all-rank result in (14a) remains only a polar bound. The full revised Vafa–Witten proposition, including its higher-rank, horizontal and twisted comparisons, is outside this corollary. All new deductions await independent review.
