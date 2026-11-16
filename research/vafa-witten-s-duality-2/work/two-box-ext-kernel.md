# Two-box Ext kernel

Date: 2026-11-15. Status: exact generic two-box contour and mass expansion, awaiting independent review. The normalized connected analytic assembly is carried out separately in [the two-box Lax-response note](two-box-lax-response.md).

## Result

The complete external-size-two block weight, including disconnected additions and both domino orientations, has an exact double contour over the intrinsic Jack transition profile. A rational ordering weight converts the physical zero-Ext cocycle to a linear factor. The resulting contour has precisely the legal sequential-addition contacts; it introduces no additional unshifted pole.

Use the generic Ext polynomial, contents, and profile convention of [the anisotropic box-ratio note](anisotropic-box-ratio.md). Put $\alpha=1-\delta$, and define

\[
I_\delta(v)=\frac{(v-\alpha)(v+1)}{v(v+\delta)},\qquad
\Gamma_\delta(m;d)=I_\delta(m+d)^{-1}
=\frac{(m+d)(m+d+\delta)}{(m+d-\alpha)(m+d+1)}.
\tag{1}
\]

Throughout this note, $d=c_s-c_t$ is the first added content minus the second added content.

## Ext cocycle

Let $\lambda\subset\nu\subset\mu$ be a sequence of two single-box additions, with $\nu=\lambda+s$ and $\mu=\nu+t$. Then

\[
\boxed{
\frac{N^{(\delta)}_{\mu\lambda}(m)N^{(\delta)}_{\nu\nu}(m)}
{N^{(\delta)}_{\nu\lambda}(m)N^{(\delta)}_{\mu\nu}(m)}
=\Gamma_\delta(m;c_s-c_t).
}
\tag{2}
\]

This is the mixed single-box cross ratio. Indeed, adding the box of content $c_t$ to the first diagram and the box of content $c_s$ to the second leaves, after cancellation, precisely the four factors

\[
\frac{N^{(\delta)}_{\mu\nu}(m)N^{(\delta)}_{\nu\lambda}(m)}
{N^{(\delta)}_{\mu\lambda}(m)N^{(\delta)}_{\nu\nu}(m)}
=\frac{(m+c_s-c_t-\alpha)(m+c_s-c_t+1)}
{(m+c_s-c_t)(m+c_s-c_t+\delta)}.
\tag{3}
\]

For a formal exponential variable, write $Q_\rho=\sum_{v\in\rho}e^{c_v}$ and $Q_\rho^*=\sum_{v\in\rho}e^{-c_v}$. Summing the two relative-hook characters row by row as finite geometric series gives

\[
\sum_{v\in A}e^{-\alpha(A_A(v)+1)-\ell_B(v)}
+\sum_{v\in B}e^{\alpha A_B(v)+\ell_A(v)+1}
=e^\delta Q_A^*+Q_B
+e^{-\alpha}(1-e^\alpha)(1-e)Q_A^*Q_B.
\]

Its mixed finite difference, adding content $c_t$ to $A$ and content $c_s$ to $B$, is

\[
e^{m+c_s-c_t-\alpha}(1-e^\alpha)(1-e),
\]

whose two positive and two negative weights give the numerator and denominator of (3). The unchanged-box terms and both linear terms cancel in the mixed difference. This local calculation does not require the added boxes to have distinct rows or columns. It therefore covers adjacent as well as disconnected boxes.

Let $H_{\lambda\mu}^{(\delta)}$ be the regular fused kernel of [the block-trace note](same-edge-response.md), in any consistent fixed-point normalization. Its diagonal is $G_{3,\lambda}$. Its normalization factors and internal color-block factors cancel from the path cross ratio, giving

\[
\frac{H_{\lambda\mu}^{(\delta)}H_{\nu\nu}^{(\delta)}}
{H_{\lambda\nu}^{(\delta)}H_{\nu\mu}^{(\delta)}}
=\frac{\Gamma_\delta(3u-\delta;d)}
{\Gamma_\delta(2u;d)\Gamma_\delta(u-\delta;d)}.
\tag{4}
\]

For the full physical block weight, including its zero-Ext factor, the corresponding identity is

\[
\boxed{
\frac{W_{\lambda^a\mu^b}(\delta)G_{3,\nu}(\delta)}
{W_{\lambda^a\nu^b}(\delta)W_{\nu^a\mu^b}(\delta)}
=\frac{\Gamma_\delta(0;d)\Gamma_\delta(3u-\delta;d)}
{\Gamma_\delta(2u;d)\Gamma_\delta(u-\delta;d)},
\qquad a+b=3.
}
\tag{5}
\]

As elsewhere, these are rational identities first interpreted at generic parameters, before taking any self-dual or contact limit.

There is also a uniform consequence for an arbitrary nested skew diagram $B=\mu\setminus\lambda$:

\[
\boxed{
\frac{N^{(\delta)}_{\mu\lambda}(m)}{N^{(\delta)}_{\lambda\lambda}(m)}
=(-1)^{|B|}\prod_{s\in B}Y^{(\delta)}_\lambda(c_s-\delta-m).
}
\tag{5a}
\]

Indeed, the displayed character is linear in $Q_A^*$ at fixed second diagram. Its change from $\lambda$ to $\mu$ is the sum of the individual box characters; the one-box calculation identifies their Euler factors with the factors in (5a). Alternatively, along any single-box path, the profile updates (10) cancel the pairwise cocycles (2), leaving exactly (5a). Individual factors may have canceling poles, so the product is taken as a rational function before specialization. Thus the relative Ext dressing already has a fixed-background transition-profile representation at arbitrary external size. A uniform rule for summing the normalized skew shapes is an additional requirement; only size two is supplied below.

## Shape multiplicity

For the difference $e=c_t-c_s=-d$, set

\[
\omega_\delta(e)=-\frac{(e-1)(e+\alpha)}{2\delta e}.
\tag{6}
\]

It obeys the elementary identities

\[
\omega_\delta(e)+\omega_\delta(-e)=1,\qquad
\omega_\delta(\alpha)=\omega_\delta(-1)=1.
\tag{7}
\]

A disconnected two-box skew shape has exactly two legal orders, with opposite content differences, so their total ordering weight is one. A horizontal domino has the unique order $e=\alpha$; a vertical domino has the unique order $e=-1$. Thus, for any scalar quantity depending only on the final pair $(\lambda,\mu)$, summing it over legal two-box paths with weight (6) counts every final shape exactly once.

The apparent pole at $\delta=0$ is useful: combining it with the physical zero-Ext cocycle gives the exact cancellation

\[
\boxed{
\omega_\delta(-d)\Gamma_\delta(0;d)=\frac{d+\delta}{2\delta}.
}
\tag{8}
\]

The unwanted contact poles at $d=\alpha,-1$ disappear in (8), before any contour deformation or specialization is performed.

## Common-background profile

Write $Y_\lambda(z)=Y^{(\delta)}_\lambda(z)$ temporarily, and define the one-box integrand from [the one-box Lax-response note](one-box-lax-response.md):

\[
g_{ab,\lambda}(\delta,z)
=\frac{Y_\lambda(z+bu-\delta)Y_\lambda(z-3u)}
{Y_\lambda(z)Y_\lambda(z-au-\delta)}J_b(\delta,z),
\tag{9}
\]

\[
J_1=1,\qquad
J_2=\frac{Y_\lambda(z-2u)Y_\lambda(z+u-\delta)}
{Y_\lambda(z-2u-\delta)Y_\lambda(z+u)},
\]

\[
p_1=\frac{I_\delta(-u)}{\alpha},\qquad
p_2=\frac{I_\delta(-2u)I_\delta(-u)}{\alpha I_\delta(u)}.
\]

Adding the first box gives the exact profile update

\[
\frac{Y_\nu(z)}{Y_\lambda(z)}=I_\delta(z-c_s).
\tag{10}
\]

Since $I_\delta(-\delta-v)=I_\delta(v)$, substituting (10) into the second integrand and multiplying by the regular cocycle (4) gives the following common-background interactions:

\[
\boxed{
\mathcal I_1(\delta,d;u)
=\frac{\Gamma_\delta(-\delta;d)}
{\Gamma_\delta(-u;d)\Gamma_\delta(u-\delta;d)},
}
\tag{11}
\]

\[
\boxed{
\mathcal I_2(\delta,d;u)
=\frac{\Gamma_\delta(-\delta;d)\Gamma_\delta(u;d)\Gamma_\delta(-u-\delta;d)}
{\Gamma_\delta(-2u;d)\Gamma_\delta(u-\delta;d)
\Gamma_\delta(2u-\delta;d)\Gamma_\delta(-u;d)}.
}
\tag{12}
\]

For example, the update of the core ratio in (9) is

\[
\frac{\Gamma_\delta(-\delta;d)\Gamma_\delta(au;d)}
{\Gamma_\delta(-bu;d)\Gamma_\delta(3u-\delta;d)}.
\]

When $b=2$, the update of $J_2$ supplies the additional factor

\[
\frac{\Gamma_\delta(2u;d)\Gamma_\delta(-u-\delta;d)}
{\Gamma_\delta(2u-\delta;d)\Gamma_\delta(-u;d)}.
\]

Cancellation against (4) proves (11)–(12).

## Exact double contour

Define the full external-size-two coefficient over a fixed background by

\[
\mathcal W_{ab,2}(\lambda;\delta,u)
=\sum_{\substack{\mu\supset\lambda\\|\mu|-|\lambda|=2}}
\frac{W_{\lambda^a\mu^b}(\delta)}{G_{3,\lambda}(\delta)}.
\]

Then

\[
\boxed{
\begin{aligned}
\mathcal W_{ab,2}(\lambda;\delta,u)
={}&\frac{\delta p_b(\delta,u)^2}{2}
\frac1{(2\pi i)^2}\oint_{C_1}dz_1\oint_{C_2}dz_2\\
&\times(z_1-z_2+\delta)
g_{ab,\lambda}(\delta,z_1)g_{ab,\lambda}(\delta,z_2)
\mathcal I_b(\delta,z_1-z_2;u).
\end{aligned}
}
\tag{13}
\]

Choose fixed radii $0<\rho_1<\rho_2$ with $\rho_1+\rho_2$ smaller than every nonzero mass shift, and let $C_i$ be circles of radii $\rho_i|u|$. At each fixed common-partition degree, take $|u|$ sufficiently large. The parameter $\delta$ varies in a fixed small neighborhood of zero. Interpret the iterated residue by integrating $z_1$ first.

For $z_2$ on its outer contour, all interaction contact poles lie outside $C_1$, as do all mass-shifted poles. Its residues therefore select precisely the first addable box $s$. Undoing the profile update reduces the second integrand to $g_{ab,\nu}(\delta,z_2)$ times the regular cocycle (4) and the linear factor (8). The regular cocycle has only nonzero mass-shifted poles and is holomorphic inside $C_2$. Thus the remaining residues select precisely the addable boxes $t$ of $\nu$.

The unshifted denominator of $\Gamma_\delta(-\delta;d)$ is $(d-1)(d+\alpha)$. Its two poles give $z_2=z_1-1$ and $z_2=z_1+\alpha$, exactly the new vertical and horizontal addable corners. The canceled contacts $d=\alpha,-1$ do not reappear. Any canceled or absent corner is handled by the full profile update (10), rather than by assigning a value to an isolated singular factor.

Finally, each ordered pair of one-box residues contributes a factor $\delta^2$ from its two physical weights. Multiplication by (5), by the ordering weight (6), and then by (8) leaves $\delta(d+\delta)/2$. Equations (7) and (11)–(12) prove (13), including all final shapes with their correct multiplicity.

## Mass expansion

Put $d=u\Delta$ on the separated endpoint contours. Uniformly there,

\[
\Gamma_\delta(u\kappa+c\delta;0)
=1+\frac{\alpha}{u^2\kappa^2}
-\frac{\alpha\delta(1+2c)}{u^3\kappa^3}
+O(u^{-4}).
\tag{14}
\]

The equivalent notation $\Gamma_\delta(m;d)$ is understood by taking $m+d=u\kappa+c\delta$. Consequently

\[
\boxed{
\mathcal I_b(\delta,u\Delta;u)
=1+\frac{(1-\delta)h_b(\Delta)}{u^2}
+\frac{(1-\delta)\delta k_b(\Delta)}{u^3}
+O(u^{-4}),
}
\tag{15}
\]

where

\[
h_b(\Delta)=\frac1{\Delta^2}
-\frac1{(\Delta-b)^2}-\frac1{(\Delta+b)^2},
\]

\[
k_1(\Delta)=\frac1{\Delta^3}
+\frac1{(\Delta-1)^3}-\frac1{(\Delta+1)^3},
\]

\[
k_2(\Delta)=\frac1{\Delta^3}
+\frac2{(\Delta-1)^3}-\frac2{(\Delta+1)^3}
+\frac1{(\Delta-2)^3}-\frac1{(\Delta+2)^3}.
\tag{16}
\]

In particular, $\mathcal I_b(0,u\Delta;u)=1+u^{-2}h_b+O(u^{-4})$ and

\[
\left.\partial_\delta\mathcal I_b(\delta,u\Delta;u)\right|_0
=-\frac{h_b(\Delta)}{u^2}+\frac{k_b(\Delta)}{u^3}+O(u^{-4}).
\tag{17}
\]

Only the elementary expansion (14) is needed: each product correction begins at order $u^{-2}$, so products of corrections do not enter (15).

The apparently leading part of (13) causes no new second-dispersion requirement. With $\mathcal I_b$ replaced by one,

\[
\oint\oint(z_1-z_2)g_\lambda(z_1)g_\lambda(z_2)\,dz_1dz_2=0
\]

identically, since both endpoint contours enclose the same unshifted profile poles and all other poles lie outside them. The same holds after differentiating the two identical profile factors. The explicit $+\delta$ part gives the square of the one-box profile integral, whose disconnected part is removed in the logarithm. The remaining term uses $\mathcal I_b-1$, so its first shape finite part requires only the first profile jet, the previously known leading covariance, and the rational coefficients (16)–(17). This is the analytic input supplied to the two-box response calculation; no claim about arbitrary external size is made here.
