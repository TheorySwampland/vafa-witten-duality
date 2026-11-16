# Cubic Jack-connection check

Date: 2026-11-15. Status: exact finite-degree symbolic calculation, awaiting independent review.

## Result

For the branch \((a,b)=(2,1)\), the coefficient of \(q^3\) in the complete Jack-connection contribution is

\[
[q^3]R_\Omega^{2,1}=-\frac{45}{32}.
\]

This agrees with the proposed unrestricted double-positive contour with interaction \((\Gamma(0)^2-\Gamma(0))/(\Gamma(u)\Gamma(-u))\). The equality tests a new assembly proposal beyond its degree-two coincidence; it does not prove the proposal at arbitrary degree.

The reproducible calculation is [omega-cubic-check.py](omega-cubic-check.py), run by

~~~sh
uv run --with sympy python research/vafa-witten-s-duality-2/work/omega-cubic-check.py
~~~

## Exact matrix

Use the Hall gauge and the entrywise derivative of [regular-variation.md](regular-variation.md). At total degree \(3\), only \(\lambda=\varnothing\), \(|\mu|=3\) contributes to the trace with the positive creation operator \(C\). The normalization \(Z_0=P(q^3)^{9u^2-1}\) does not alter this coefficient because the numerator has zero constant term.

In partition order \((3),(21),(111)\),

\[
\Omega=
\begin{pmatrix}
0&-1/3&1/12\\
1/3&0&-1/3\\
-1/12&1/3&0
\end{pmatrix},
\qquad
c=C|\varnothing\rangle=\frac13
\begin{pmatrix}1\\-1\\1\end{pmatrix}.
\]

The matrix is obtained from \(\Omega=\tfrac12((N_{\rm bos})_<-(N_{\rm bos})_>)\), with

\[
N_{\rm bos}=
\begin{pmatrix}
11/6&2/3&-1/6\\
2/3&7/3&2/3\\
-1/6&2/3&11/6
\end{pmatrix}.
\]

Writing \(V(t)=e^{-tC}e^{tA}\), its vacuum column is

\[
v(t)=
\begin{pmatrix}
-t(t-1)(t-2)/6\\
-t(t^2-1)/3\\
-t(t+1)(t+2)/6
\end{pmatrix}.
\]

The full degree-three block of \(V(t)\) is computed without a vertex-inverse interpretation: on symmetric functions,

\[
V(t)f(p_1,p_2,\ldots)
=e^{-t\sum_{n>0}p_n/n}f(p_1+t,p_2+t,\ldots),
\]

followed by projection to degree three and conversion to the Schur basis.

Set \(v_j=v(ju)\), and let \(h_\mu=(H_0)_{\varnothing\mu}\). For \(b=1\),

\[
h_\mu=(V(-u))_{\mu\mu}
\frac{(v_3)_\mu}{(v_2)_\mu(v_1)_\mu}.
\]

The three terms retained in the exact calculation are

\[
\begin{aligned}
E_{\rm diag}(u)
&=\sum_\mu h_\mu c_\mu
\frac{[V(-u),\Omega]_{\mu\mu}}{V(-u)_{\mu\mu}},\\
E_{\rm int}(u)
&=\sum_\mu h_\mu c_\mu
\left(
-\frac{(\Omega v_3)_\mu}{(v_3)_\mu}
+\frac{(\Omega v_2)_\mu}{(v_2)_\mu}
+\frac{(\Omega v_1)_\mu}{(v_1)_\mu}
\right),\\
E_{\rm out}(u)&=-h^{\mathsf T}\Omega c.
\end{aligned}
\]

They are respectively the diagonal Hadamard variation, the three off-diagonal vertex commutators, and the fixed-basis correction \(-[H_0,\Omega]\). Thus no term of the complete \(\Omega\) variation has been dropped.

Their Laurent constants at \(u=\infty\) are

\[
\operatorname{CT}E_{\rm diag}=-\frac{763}{128},
\qquad
\operatorname{CT}E_{\rm int}=\frac{21}{256},
\qquad
\operatorname{CT}E_{\rm out}=\frac{1145}{256}.
\]

Before taking the Laurent constant, their sum simplifies to

\[
E_{\rm diag}+E_{\rm int}+E_{\rm out}
=
-\frac{9u^2(5u^8-153u^6+430u^4-261u^2+51)}
{2(u^2-4)(u^2-1)^2(4u^2-1)^2}.
\]

Its polynomial part has constant \(-45/32\).

## Contour comparison

At empty background define

\[
R(\zeta)=\frac{(\zeta-1)(\zeta+3)}{\zeta(\zeta+2)}
=-\frac{3}{2\zeta}+\frac74-\frac38\zeta+\frac3{16}\zeta^2+\cdots.
\]

For ribbon lengths \(L,M\), the centered interaction satisfies

\[
\frac{\Gamma(0)^2-\Gamma(0)}{\Gamma(u)\Gamma(-u)}
=\frac{LM}{u^2(\zeta_2-\zeta_1)^2}+O(u^{-4}).
\]

The two contour differentials supply \(u^2\), while the leading ribbon prefactors supply \(1/(L^2M^2)\). Therefore the proposed coefficient at \(L+M=3\) is exactly

\[
-\frac12\sum_{L+M=3}\frac1{LM}
\operatorname*{Res}_{|\zeta_1|<|\zeta_2|}
\frac{R(\zeta_1)^LR(\zeta_2)^M}
{(\zeta_2-\zeta_1)^2}.
\]

Both nested residues, for \((L,M)=(1,2)\) and \((2,1)\), equal \(45/16\). Hence the candidate is also \(-45/32\).

The comparison establishes this vacuum coefficient with the stated contour order. The all-background extension is disproved by the background limitation below.

## Full rational comparison

The follow-up [omega-rational-check.py](omega-rational-check.py) evaluates the unexpanded contour, with

\[
P_L(z)=\prod_{k=1}^L(z-k),\quad
g_L(z)=\frac{P_L(z-u)P_L(z+3u)}{P_L(z)P_L(z+2u)},\quad
c_L=\frac{1-L^2/u^2}{L^2}.
\]

Write

\[
\Gamma_{L,M}(t;d)
=\frac{(t+d+L-M)(t+d)}{(t+d-M)(t+d+L)},
\qquad d=z_2-z_1.
\]

The inner contour takes the poles \(z_1=1,\ldots,L\). For each resulting \(z_1=k\), the outer contour includes \(z_2=1,\ldots,M\) and both unshifted contacts \(z_2=k-L,k+M\); poles translated by a nonzero multiple of \(u\) are excluded. Repeated locations are counted once, with their full pole multiplicity.

Define the positive candidate correction

\[
N_{\rm exact}
=\frac12\sum_{L+M=3}c_Lc_M
\operatorname*{Res}_{z_1\ {\rm inner},\,z_2\ {\rm outer}}
g_L(z_1)g_M(z_2)
\frac{\Gamma(0)^2-\Gamma(0)}{\Gamma(u)\Gamma(-u)}.
\]

Both ordered \((L,M)\) integrals give the same rational expression, so their half-sum is

\[
N_{\rm exact}
=
\frac{9u^2(5u^8-237u^6+739u^4-441u^2+78)}
{2(u^2-4)(u^2-1)^2(4u^2-1)^2}.
\]

The physical trace and the negative candidate agree only after taking the Laurent constant:

\[
\boxed{
E_\Omega+N_{\rm exact}
=
-\frac{27u^2(u^2-3)(7u^2-3)}
{2(u^2-4)(u^2-1)^2(4u^2-1)}.
}
\]

This difference is nonzero and is \(O(u^{-2})\). In particular, its vanishing Laurent constant comes from a proper rational remainder; full rational equality is false already at degree three.

The difference is an Euler derivative \(u\partial_u\Phi(u)\), where the primitive normalized to vanish formally at infinity is

\[
\Phi(u)
=
\frac6{u^2-1}
-\frac54\log\left(1-\frac4{u^2}\right)
-\frac32\log\left(1-\frac1{u^2}\right)
+\frac{11}{4}\log\left(1-\frac1{4u^2}\right).
\]

There is no rational primitive: \((E_\Omega+N_{\rm exact})/u\) has nonzero simple-pole residues \(-5/4\) at \(u=\pm2\), \(-3/2\) at \(u=\pm1\), and \(11/4\) at \(u=\pm1/2\). Thus the specific possibility of an Euler derivative of a rational first-trace coefficient is excluded by this computation. A logarithmic or more general primitive remains possible.

## Background limitation

The vacuum cubic match does not extend to the complete background-dependent trace. Introduce an independent variable \(Q\) for the Nekrasov–Okounkov background and \(x\) for the external ribbon weight. The proposed pure double-positive contour begins at \(x^2\), so its coefficient of \(Qx\) is zero. The exact full Jack-connection calculation in [quartic-assembly.md](quartic-assembly.md) instead gives

\[
[Qx]\operatorname{CT}_{u=\infty}R_\Omega^{2,1}=\frac{27}{16},
\qquad
[Qx]\operatorname{CT}_{u=\infty}R_\Omega^{1,2}=54.
\]

Thus the pure-contour proposal is false with a nonempty background. The vacuum calculations above remain valid, but they cannot support an all-background cancellation theorem. A corrected assembly must retain the missing background-dependent contribution.
