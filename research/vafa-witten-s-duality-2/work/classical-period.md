# Classical rank-three period

Date: 2026-11-15. Status: evaluated classical first-response period, awaiting independent review. Combined with the geometric exceptional-flux ratio stated below, this proves the rank-three quadratic identity. It does not prove the full revised Vafa–Witten proposition.

## Result and normalization

Put $Q=q^3$, $P(Q)=\prod_{n\ge1}(1-Q^n)$, and $\mathsf S(Q)=\sum_{n\ge1}nQ^n/(1-Q^n)$. Let $Y_+(q)$ be the nonvanishing critical value of the Tate function in [the profile Ward note](profile-ward-equation.md), with $Y_+(0)=4/27$. The complete first-response coefficient defined in [the diagonal response](diagonal-response.md), equation (10), is

\[
\boxed{
F_+(q)=-\log\left(\frac{27Y_+(q)}4\right)-9\log P(q^3).
}
\tag{1}
\]

Every logarithm has its cusp branch. The proof evaluates the already convergent contour expression, including both color edges and the full equal-partition term. It uses no finite coefficient comparison.

## Classical expression and heat derivative

Use the intrinsic profile convention

\[
T(z)=3D_z\log\theta_Q(z),\qquad
T(z_\kappa)=\kappa,\qquad
p_\kappa=DT(z_\kappa),\qquad r_\kappa=\frac1{p_\kappa}.
\]

For $b=1,2$ put $a=3-b$ and

\[
X_b(\kappa)=q^b\frac{z_{\kappa+b}}{z_\kappa},\quad
\rho(X)=\frac X{1-X},\quad
W_{ij}(\kappa)=\frac{(p_{\kappa+j}-p_{\kappa+i})^2}
{p_{\kappa+i}p_{\kappa+j}}.
\tag{2}
\]

The complete first-response formula, converted from the old profile coordinate by $\zeta=-\kappa$, is

\[
F_+=-\sum_{b=1}^2\operatorname{Res}_{\kappa=0}\operatorname{Li}_2(X_b)
-2U_1(Q)-2U_2(Q)-3\log P(Q).
\tag{3}
\]

Here the residue contours are initially fixed small circles, and

\[
U_j=\frac12\operatorname{CT}_{z,w}
\left[(j-T(z)-T(w))\log\left(1-\frac{T(z)+T(w)}j\right)+T(z)+T(w)\right].
\]

The exact theta heat flow proved in the profile Ward note gives

\[
D_q\log X_b=-\frac32\partial_\kappa(p_{\kappa+b}-p_\kappa),
\qquad D_q=q\partial_q.
\]

Since $\partial_\kappa\log X_b=r_{\kappa+b}-r_\kappa$, integration by parts on the fixed contour proves

\[
\boxed{
D_q\left[-\operatorname{Res}\operatorname{Li}_2(X_b)\right]
=\frac32\operatorname{Res}\rho(X_b)W_{0b}.
}
\tag{4}
\]

For the hook terms define

\[
V_j=\operatorname{CT}_{z,w}
\frac{(DT(z))^2}{j-T(z)-T(w)},\qquad V_\Sigma=V_1+V_2.
\tag{5}
\]

Direct heat differentiation yields

\[
\boxed{D_qU_j=-\frac32V_j.}
\tag{6}
\]

Indeed, differentiating the bracket in $U_j$ gives $-\log(1-(T(z)+T(w))/j)$. The transport term $(T-3/2)DT$ in the heat equation integrates to zero as a $D_z$ primitive. Integrating the $\tfrac32D_z^2T$ term by parts leaves exactly (6).

## Central two-sheet cycle

For positive $q$ sufficiently small choose $\eta=q^\gamma$ with $1<\gamma<3/2$. The central profile cut lies inside $|\kappa|<\eta$, whereas the marked one-step physical zero has size comparable to $q$. The monodromy proof in the profile Ward note gives

\[
z_\kappa^- =Qz_{\kappa+3}^+,\qquad
p_\kappa^-=p_{\kappa+3}^+,
\]

\[
X_b^-(\kappa)=X_a^+(\kappa+b)^{-1},\qquad a=3-b.
\tag{7}
\]

There is no physical zero on either sheet over the disk $|\kappa|<\eta$. To see this directly, a zero has $z_\kappa=q^bz_{\kappa+b}$. The shifted root $z_{\kappa+b}$ is analytic near the disk and approaches $b/(b-3)$. The equation $\kappa=T(q^bz_{\kappa+b})$ has, by the implicit function theorem, its nearby solution at $\kappa/q\to3/2$ for $b=1$ and $\kappa/q\to-3/2$ for $b=2$. Both lie outside $\eta$. The other elliptic critical branch is outside this local shifted-root chart.

Let

\[
I_b^{\rm neck}=\operatorname{Res}_{|\kappa|=\eta}
\rho(X_b^+)W_{0b}^+.
\]

The differential $\rho(X_b)W_{0b}\,d\kappa$ is regular at the two profile branch points: $p_\kappa$ vanishes there, but $d\kappa=p_\kappa\,d\log z$ cancels its apparent reciprocal factor. It has no other pole on the two-sheet preimage of the disk. The two lifted boundary integrals therefore sum to zero.

Using $\rho(X^{-1})=-1-\rho(X)$, equation (7) gives on the second sheet

\[
\rho(X_b^-)W_{0b}^-
=-\rho(X_a^+(\kappa+b))W_{b3}^+
-W_{b3}^+.
\tag{8}
\]

The first term is minus the shifted heat integrand for branch $a$. Its reflection to the central contour has residue $-I_a^{\rm neck}$: both $X_a$ and its symmetric $W$ are invariant under the reflection about the two endpoint centers, while $d\kappa$ changes sign. Hence (8) and the opposite lifted-boundary orientations imply

\[
I_b^{\rm neck}+I_a^{\rm neck}
=\operatorname{Res}_{\kappa=0}W_{b3}(\kappa).
\]

Since $p_{3-\kappa}=p_\kappa$, one has $W_{b3}(\kappa)=W_{0a}(-\kappa)$. Thus

\[
\boxed{I_1^{\rm neck}+I_2^{\rm neck}=-\operatorname{Res}_{\kappa=0}W_{01}.}
\tag{9}
\]

The equality with $W_{02}$ follows as well. This is a sum identity because the rational activity transforms as $-1-\rho$; it is stronger than the difference identity obtained from undifferentiated logarithms. No branch constant of a logarithm is discarded in this step.

## Marked outer residue

The marked-annulus lemma in the profile Ward note proves that the fixed outer endpoint circle encloses exactly one additional pole of $\rho(X_1)$, at the one-step zero, and no pole of $\rho(X_2)$. Let $w_+$ be its elliptic coordinate, so $w_+\to-1/2$, and put

\[
\Delta p=DT(qw_+)-DT(w_+).
\tag{10}
\]

At this zero, $z_\kappa=qw_+$ and $z_{\kappa+1}=w_+$. The simple-pole residue is

\[
\operatorname{Res}_{\kappa=\kappa_*}\rho(X_1)W_{01}
=-\frac{W_{01}}{r_{\kappa+1}-r_\kappa}
=p_{\kappa+1}-p_\kappa=-\Delta p.
\]

Consequently the two fixed-contour integrals in (4) sum to

\[
\boxed{I_1^{\rm outer}+I_2^{\rm outer}
=-\operatorname{Res}W_{01}-\Delta p.}
\tag{11}
\]

This determines which critical value is marked by the original physical cycle.

## Pure NO period identity

The remaining background expression is exactly

\[
\boxed{
\frac32\operatorname{Res}_{\kappa=0}W_{01}-3V_\Sigma
=1-18\mathsf S(Q).
}
\tag{12}
\]

Here is a double-contour proof. For $j=1,2$ set

\[
A_j=\operatorname{CT}_z p_{T(z)+j}.
\]

Using $r_\kappa=G(\kappa)-G(\kappa-3)$, where $G=\partial_\kappa\log\mathcal Y$, and the symmetry $T(Q/z)=-T(z)$ gives

\[
\operatorname{Res}\frac{p_{\kappa+j}}{p_\kappa}=A_j,
\qquad
\operatorname{Res}\frac{p_\kappa}{p_{\kappa+j}}=V_j+V_{3-j}.
\tag{13}
\]

For example, $V_j=-\operatorname{Res}p_\kappa G(\kappa-j)$ by the change of variable $\kappa=T(z)$; the corresponding positive shift is $\operatorname{Res}p_\kappa G(\kappa+j)=V_j$. The other term in the first residue of (13) is analytic inside the central contour. Therefore

\[
\operatorname{Res}W_{0j}=A_j+V_j+V_{3-j}.
\tag{14}
\]

Now enlarge the $w$ contour by the spectral period $Q^{-1}$ in

\[
\frac{(DT(w))^2}{T(w)-T(z)-j}\frac{dw}{w}.
\]

Its outer minus inner value, after the $z$ constant term, is $V_j+V_{3-j}$ by quasi-periodicity and inversion. It crosses one principal root $T(w)=T(z)+j$, whose residue is $p_{T(z)+j}$, and the theta pole at $w=1$.

To compute the latter use $w=e^s$:

\[
T(e^s)=\frac3s+\frac32+\frac{E_2(Q)}4s+O(s^3),
\qquad DT(e^s)=-\frac3{s^2}+\frac{E_2(Q)}4+O(s^2).
\]

For $\xi=T(z)+j$, the pole residue is

\[
\frac{(\xi-3/2)^2}{3}-\frac34E_2(Q).
\]

Since $\operatorname{CT}T=0$, $\operatorname{CT}T^2=-18\mathsf S(Q)$ and $E_2(Q)=1-24\mathsf S(Q)$, its $z$ average is $j^2/3-j+12\mathsf S(Q)$. Hence

\[
A_j-V_j-V_{3-j}=\frac{j(3-j)}3-12\mathsf S(Q).
\tag{15}
\]

Combining (14)–(15) at $j=1$ proves (12). This identity includes the theta-pole residue, which is responsible for its scalar and Eisenstein terms.

## Evaluation

Differentiate (3), and substitute (4), (6), (11), (12), together with $D_q\log P(Q)=-3\mathsf S(Q)$. The result is

\[
D_qF_+
=27\mathsf S(Q)-1-\frac32\Delta p.
\tag{16}
\]

The exact critical-value heat identity from the profile Ward note is

\[
D_q\log Y_+=1+\frac32\Delta p.
\]

Thus $D_qF_+=-9D_q\log P(Q)-D_q\log Y_+$. The cusp values $F_+(0)=0$, $P(0)=1$ and $Y_+(0)=4/27$ fix the integration constant and prove (1).

## Consequence for the flux ratio

The geometric polar-part and exceptional-flux calculation in [the exceptional-cycle note](exceptional-cycle.md), equations (18)–(20), gives the precisely normalized ratio

\[
\frac{J_{\rm other}}J=\frac{27q}{4}P(q^3)^9e^{F_+(q)},
\qquad J+J_{\rm other}=S.
\tag{17}
\]

This is a separate geometric input; the period calculation above does not derive the blowup identity. Substitution of (1) gives $J_{\rm other}/J=r:=q/Y_+$. The critical quadratic $(Y_++q)^2=4A^3Y_+/27$ implies

\[
\frac r{(1+r)^2}=\frac{c(q)^3}{4a(q)^3}.
\]

Using $S=a/P(q)^3$ and $qW^3=c^3/P(q)^9$, equation (17) therefore yields

\[
\boxed{J^2-SJ+\frac{qW^3}{4S}=0,\qquad J(0)=1.}
\tag{18}
\]

The analytic branch is fixed by the marked outer residue, rather than chosen after the calculation. This closes the rank-three vertical quadratic once the separately documented geometric input (17) is combined with the proved period; the complete assembly is recorded in [the rank-three identity](rank-three-identity.md). Horizontal and twisted-sector assertions of the full revised proposition are outside this conclusion.
