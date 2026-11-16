# Exact rank-two horizontal residue target

Date: 2026-11-15. Status: exact reduction from the proved Mochizuki formula and [horizontal regularity](horizontal-regularity.md), awaiting independent review. The final residue evaluation below is the remaining theorem. No strong form of Mochizuki's formula is assumed.

## Convention

Let $X$ be smooth projective with $H_1(X,\mathbb Z)=0$ and $p_g(X)>0$. Fix rank two, determinant $c$, second Chern number $N$, and an ample polarization $H$ with $cH$ odd. Write

$$
h=\chi(\mathcal O_X),\quad
k=K_X^2,\quad
x=c^2,\quad y=cK_X,\quad
\gamma=\frac{x-y}{2}.
$$

Wu's identity makes $\gamma$ integral. For a SW basic class $a$, put

$$
b=ac,\qquad t=aK_X=a^2.
$$

Thus

$$
\chi(E)=2h+\gamma-N,\qquad
\operatorname{vd}=4N-x-3h.
$$

Use $Q$ for the integer second-Chern generating variable in the Mochizuki integral, $s$ for its residue parameter, and $z$ for the local instanton variable before substitution. The physical partition-function variable is $q=e^{2\pi i\tau}$.

The local framed partition function is the exact total-Chern series in [the matter-response note](horizontal-matter-target.md). Its ordinary additive adjoint mass is one:

$$
\prod_{\omega\in T}\frac{1+\omega}{\omega}.
$$

The printed adjoint mass zero in the source appendix is not used without a shift convention. All formulas below use physical mass one.

## Six responses suffice

The new regularity theorem supplies four local functions defined by

$$
\epsilon_1\epsilon_2\log Z
=
F_0+(\epsilon_1+\epsilon_2)H_0
+(\epsilon_1+\epsilon_2)^2G_1
+\epsilon_1\epsilon_2G_2+O_{\rm hom}(3).
$$

The Coulomb weights are $(-A,A)$ and the fundamental mass is $m$. Define, at fixed local instanton variable $z$,

$$
\begin{aligned}
f(s,z)&=F_0(A=s,m=s;z),\\
h_0(s,z)&=H_0(A=s,m=s;z),\\
g(s,z)&=\partial_mF_0(A=s,m=s;z),\\
R(s,z)&=\partial_m^2F_0(A=s,m=s;z)
+2\partial_mH_0(A=s,m=s;z),\\
g_i(s,z)&=G_i(A=s,m=s;z),\qquad i=1,2.
\end{aligned}
\tag{1}
$$

The normal direction here varies $m$ with $A$ fixed. A prime below means diagonal differentiation in $s$ with $z$ fixed. Perform those derivatives before substituting $z=Q/s$ or $Q/(2s)$.

The compact universal Hilbert integral satisfies

$$
\begin{aligned}
\log\mathsf Z_X(a,c;s,z)
={}&\frac{x}{8}f''
+b\left(-\frac12f''+\frac12g'\right)\\
&+t\left(\frac12f''-g'-h_0'+\frac12R\right)
+\frac y2h_0'\\
&+k(g_1-g_2)+12h\,g_2.
\end{aligned}
\tag{2}
$$

Indeed, its established four-function formula is

$$
\frac{(c-2a)^2}{8}F_{0,AA}
+\frac{(c-2a)c}{4}F_{0,Am}
+\frac{c^2}{8}F_{0,mm}
+\frac{(c-2a)K_X}{2}(H_0)_A
+\frac{cK_X}{2}(H_0)_m
+kG_1+e(X)G_2.
$$

On the diagonal,

$$
F_{0,AA}=f''-2g'+F_{0,mm},
\qquad
F_{0,Am}=g'-F_{0,mm},
\qquad
(H_0)_A=h_0'-(H_0)_m.
$$

Using $a^2=aK_X$ and $e(X)=12h-k$ gives (2).

Thus the needed combinations are

$$
\boxed{
f'',\quad g',\quad h_0',\quad R,\quad g_1-g_2,\quad g_2.
}
\tag{3}
$$

The only genuinely normal-mass data in this list are $g'$ and $R$. In particular, the residue does not require separate evaluations of $F_{0,mm}$ and $(H_0)_m$ if their combination in (1) can be computed directly.

For a fixed-$\sigma$ convention, with $\sigma=(A+m)/2$ and $\delta=m-A$, put $\widetilde g=\partial_\delta F_0|_{\delta=0}$ and $\widetilde R=\partial_\delta^2F_0+2\partial_\delta H_0|_{\delta=0}$. The coefficients of $b,t$ in (2) become respectively

$$
-\frac14f''+\frac12\widetilde g',
\qquad
\frac18f''-\frac12\widetilde g'
-\frac12h_0'+\frac12\widetilde R.
$$

The other coefficients are unchanged. This conversion includes the framing variation induced by changing $\delta$ at fixed $\sigma$.

## Exact coefficient operation

Put

$$
U(s)=\frac{2s}{1+2s},\qquad
V(s)=\frac{-2s}{1-2s}.
$$

Before absorbing any power of two, [Göttsche–Kool's key expression and Theorem 2.3](source/gk-1703.07196v4/main.tex:416) give

$$
\begin{aligned}
e^{\rm vir}M_H(2,c,N)
={}&-2^{1-\chi(E)}
\operatorname{CT}_{s}[Q^N]
\sum_a\operatorname{SW}(a)\,
Q^{b-t}(2s)^h\\
&\quad\times
U^{\,h+\gamma-2b+3t}
V^{\,h+\gamma+y-2b+t}\,
\mathsf Z_X\!\left(a,c;s,\frac{Q}{2s}\right).
\end{aligned}
\tag{4}
$$

At this stage the argument is $Q/(2s)$. The factor $2^{1-\chi(E)}=2^{1-2h-\gamma+N}$ is charge-dependent.

The identity $2^N[Q^N]F(Q)=[Q^N]F(2Q)$ absorbs that dependence exactly. After this step, every local response is evaluated at

$$
\boxed{z=Q/s.}
\tag{5}
$$

Define six factors, with the exponent functions evaluated according to (5),

$$
\begin{aligned}
X_t&=\frac{U^3V}{2Q}
 \exp\left(\frac12f''-g'-h_0'+\frac12R\right),\\
X_b&=\frac{2Q}{U^2V^2}
 \exp\left(-\frac12f''+\frac12g'\right),\\
X_\gamma&=\frac{UV}{2}\exp\left(\frac14f''\right),\\
X_y&=V\exp\left(\frac18f''+\frac12h_0'\right),\\
X_k&=\exp(g_1-g_2),\\
X_h&=\frac{sUV}{2}\exp(12g_2).
\end{aligned}
\tag{6}
$$

Then the complete operation is

$$
\boxed{
e^{\rm vir}M_H(2,c,N)
=
\operatorname{CT}_s[Q^N]
\sum_a\operatorname{SW}(a)\,
\mathcal K_{h,k,\gamma,y;b,t}(s,Q),
}
\tag{7}
$$

where

$$
\boxed{
\mathcal K_{h,k,\gamma,y;b,t}
=-2X_t^tX_b^bX_\gamma^\gamma X_y^yX_k^kX_h^h.
}
\tag{8}
$$

All exponents in (8) are integers. The choice of $\gamma=(x-y)/2$ avoids artificial square-root conventions in the elementary factors of the source's seven-function formula.

The constant term is the Laurent constant at $s=0$, equivalently the formal residue of $\mathcal K\,ds/s$. The rational factors $(1\pm2s)^{-1}$ are expanded there, in the chamber prescribed by Mochizuki's formula. No interchange of a contour limit with an infinite instanton sum is needed: first take the finite coefficient $[Q^N]$, then its Laurent constant.

Equations (4) and (7) are the same operation. Mixing the prefactor of (4) with the substitution (5), or using $Q/(2s)$ in (6), would give the wrong invariant.

## Precisely justified chamber

For (4)–(7), require

$$
\chi(E)>0,\qquad
cH>2K_XH,\qquad
cH>2\max_{a\ {\rm basic}}aH.
\tag{9}
$$

Odd $cH$ gives stable equals semistable. The second inequality implies the reduced Hilbert-polynomial inequality in Mochizuki's theorem. The third includes every basic class in its strict sum. Therefore using the full SW sum in (4) is justified in this chamber by the proved theorem, rather than its conjectural strong form.

These requirements lose no fixed slope-coprime coefficient. Tensor by $\mathcal O_X(\ell H)$:

$$
c_\ell=c+2\ell H,\qquad
N_\ell=N+\ell cH+\ell^2H^2.
$$

Gieseker stability is preserved because the reduced Hilbert polynomial is shifted. Moreover,

$$
\chi(E(\ell H))
=\chi(E)+\ell(c-K_X)H+\ell^2H^2,
$$

and $c_\ell H$ grows without bound, so (9) holds for all sufficiently large $\ell$. The SW set is finite. The twist may depend on the fixed coefficient $N$, which is sufficient.

The normalized exponent is unchanged:

$$
N_\ell-\frac{c_\ell^2}{4}-h+\frac{k}{12}
=
N-\frac{c^2}{4}-h+\frac{k}{12}.
$$

The theta candidate below is also unchanged by the twist, since its SW signs depend only on $c\bmod2$. Thus proving the residue identity only in (9) proves the stable horizontal formula for every slope-coprime charge.

## Exact dual-theta target

Use the root-lattice theta functions with the same convention as the vertical formula, and put

$$
\mathfrak s(\tau)
=\frac{\Theta_{A_1,0}(\tau)+\Theta_{A_1,1}(\tau)}
{\eta(\tau)^2},
\qquad
\mathfrak w(\tau)
=\frac{\Theta_{A_1,0}(\tau)-\Theta_{A_1,1}(\tau)}
{\eta(\tau)^2}.
$$

Define the explicit unprojected horizontal candidate

$$
\Phi_c(\tau)
=
2^{2+k-h}\eta(\tau/2)^{-12h}
\sum_a(-1)^{ac}\operatorname{SW}(a)\,
\mathfrak s^{\,aK_X-k}\mathfrak w^{-aK_X}.
\tag{10}
$$

The required coefficient identity is exactly

$$
\boxed{
\operatorname{CT}_s[Q^N]
\sum_a\operatorname{SW}(a)\,
\mathcal K_{h,k,\gamma,y;ac,aK_X}
=
[q^{\,N-x/4-h+k/12}]\Phi_c(q).
}
\tag{11}
$$

This is the geometric horizontal statement in the target normalization. There is no SU factor on either side: the horizontal contribution to the SU function is one half of the normalized horizontal series.

For clarity, if $\lambda_c=-x/4-h+k/12$, the candidate normalized series is the exponent projection

$$
\mathcal H_c(\tau)
=\frac14\sum_{j=0}^3e^{-2\pi ij\lambda_c}\Phi_c(\tau+j).
$$

The complementary-basic-class relation and Wu's parity give
$\Phi_c(\tau+2)=e^{4\pi i\lambda_c}\Phi_c(\tau)$, so this also equals

$$
\mathcal H_c(\tau)
=\frac12\left(\Phi_c(\tau)
+e^{-2\pi i\lambda_c}\Phi_c(\tau+1)\right).
\tag{12}
$$

Equation (11) is coefficientwise equivalent to $I_c=\mathcal H_c$ in the slope-coprime setting.

## The smallest general-type residue

If the basic classes are exactly $0,K_X\ne0$, then their SW invariants are $1,(-1)^h$. The entire remaining theorem reduces to the single two-term identity

$$
\boxed{
\begin{aligned}
&\operatorname{CT}_s[Q^N]
\left\{
-2X_\gamma^\gamma X_y^yX_k^kX_h^h
\left[1+(-1)^hX_t^kX_b^y\right]
\right\}\\
&\qquad=
[q^{\,N-x/4-h+k/12}]
\left\{
2^{2+k-h}\eta(\tau/2)^{-12h}
\left[\mathfrak s^{-k}
+(-1)^{h+y}\mathfrak w^{-k}\right]
\right\}.
\end{aligned}
}
\tag{13}
$$

This applies, in particular, to minimal general-type surfaces in the cited SW setting. It is a concrete next target beyond the completed elliptic theorem: only the six responses (3) and one Laurent residue remain.

There is no valid requirement that an individual raw Mochizuki SW summand equal the corresponding individual theta summand. The existing virtual-dimension-seven $E(3)$ calculation has two raw terms $2962$ and $-2962$, whereas the separate theta terms have no coefficient in that exponent. The cancellation must be retained. A complementary-pair identity would be a sufficient route in more general SW configurations, but is stronger than the full weighted equality (11) and is not assumed.

## Transfer to generalized algebraic charges

The assembled [generalized total blowup theorem](general-blowup.md), minus the proved vertical blowup identity at rank two, gives the actual horizontal identity

$$
\widehat I_{\pi^*c+e}
=\mathcal B_{2,1}I_c,
\qquad
\mathcal B_{2,1}=\frac{\Theta_{A_1,1}}{\eta^2}.
$$

Choose $\widehat H=2L\pi^*H-e$ with $L\gg0$. Then
$(\pi^*c+e)\widehat H\equiv1\pmod2$, so every coefficient on the blowup is slope-coprime. Large twists put it in (9).

The candidate has the same multiplier directly. The two exceptional SW choices multiply (10) by

$$
\frac12\left(\mathfrak s+(-1)^\ell\mathfrak w\right)
=
\frac{\Theta_{A_1,\ell}}{\eta^2},
\qquad \ell=0,1.
$$

Its $T$-phase matches the change $\lambda_{\pi^*c+\ell e}-\lambda_c=\ell^2/4-1/12$, so the projection (12) commutes with this multiplier. Since $\mathcal B_{2,1}$ has nonzero leading term, proving (11) for the slope-coprime blowup classes implies the formula for every generalized algebraic rank-two charge by formal division.

This transfer supplies no missing evaluation of the responses (3) or the residue (11). Those are now the specific local and coefficient-level targets for the horizontal analytic calculation.
