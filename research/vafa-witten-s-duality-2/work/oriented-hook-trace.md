# Oriented-hook trace

Date: 2026-11-15. Status: exact three-density reduction and fixed-mass Fredholm evaluation, awaiting independent review. The large-mass finite part remains unproved.

## Result

The remaining diagonal internal connection statistic can be treated without the periodic double-pole selector. Define

\[
C_j(\lambda;u)=(ju)^2
\sum_{\square\in\lambda}
\frac{A(\square)-\ell(\square)}
{h(\square)((ju)^2-h(\square)^2)}.
\tag{1}
\]

It is an explicit three-point occupation observable. Its average together with any external finite rational profile ratio is evaluated below by a charge-projected Fredholm determinant of the explicit NO theta kernel, with three finite-rank source derivatives. This sums every background partition.

On the positive-measure slice \(u=iv\), its absolute value is bounded by \(|\lambda|\), uniformly in \(v\). The resulting fixed-mass trace is convergent, but this estimate does not justify its large-mass Laurent extraction.

## Relation to the diagonal variation

Use the Hall-gauge vertices and the notation of [the regular variation](regular-variation.md). Put

\[
c_j(\lambda;u)=\frac{(CV_j)_{\lambda\lambda}}{(V_j)_{\lambda\lambda}},
\qquad
S_j(\lambda;u)=\sum_{h\in H(\lambda)}\frac{j}{j^2u^2-h^2}.
\]

The direct diagonal fixed-point derivative, in which the generic diagonal vertex corresponds to the adjoint factor of mass \(-j\), gives

\[
\boxed{
\frac{([V_j,\Omega])_{\lambda\lambda}}{(V_j)_{\lambda\lambda}}
=c_j(\lambda;u)+uS_j(\lambda;u)+C_j(\lambda;u).
}
\tag{2}
\]

The creation-current and ordinary-hook terms have already been evaluated. Formula (1) is the remaining oriented contribution. The sign of the physical mass in the generic diagonal factor matters in deriving (2); it is invisible in its self-dual value \(D_\lambda(ju)\).

## Three-density identity

Let \(n_k=\mathbf1_{k\in M(\lambda)}\). A box at row \(i\), column \(j_0\) determines an occupied position \(p=\lambda_i-i\) and a hole \(q=j_0-1-\lambda'_{j_0}\). Then \(h=p-q\). Among the positions strictly between \(q\) and \(p\), there are exactly \(\ell(\square)\) particles and \(A(\square)\) holes. Therefore

\[
A-\ell=\sum_{q<k<p}(1-2n_k).
\]

This proves the exact identity

\[
\boxed{
C_j(\lambda;u)
=\sum_{a,b>0}
\frac{(ju)^2}{(a+b)((ju)^2-(a+b)^2)}
\sum_{q\in\mathbb Z}
n_{q+a+b}(1-n_q)(1-2n_{q+a}).
}
\tag{3}
\]

All sums are finite for each partition. The occupation factors impose the particle/hole conditions directly; there is no contour selecting coincidences of integer poles.

For reference, the scalar positive-mode kernel is explicit. With \(M=ju\), define

\[
F_M(z)=\sum_{h\ge1}\frac{M^2z^h}{h(M^2-h^2)}
=-\log(1-z)-\frac z2\bigl(\Phi(z,1,1-M)+\Phi(z,1,1+M)\bigr),
\]

where \(\Phi\) is the Lerch series. Then

\[
\sum_{a,b>0}\frac{M^2x^ay^b}{(a+b)(M^2-(a+b)^2)}
=\frac{yF_M(x)-xF_M(y)}{x-y}.
\tag{4}
\]

The apparent diagonal singularity is removable. For nonreal \(M\), the expression is holomorphic on \(|x|,|y|<1\). Its coefficientwise inverse-mass expansion is

\[
F_M(z)=-\log(1-z)+\sum_{k\ge1}M^{-2k}\operatorname{Li}_{1-2k}(z).
\]

No exchange of that asymptotic expansion with the full trace is made below.

## Explicit NO correlation kernel

Set \(Q=q^3\), \(t=3u\),

\[
P(Q)=\prod_{m\ge1}(1-Q^m),\qquad
\vartheta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\qquad
\Theta(\xi;Q)=\sum_{c\in\mathbb Z}\xi^cQ^{c^2/2}.
\]

[Borodin, arXiv:math/0601019v1, Proposition 8.2](https://arxiv.org/html/math/0601019#S8), gives the determinantal kernel for the shift-mixed NO measure. In the integer Maya convention used here it is

\[
\boxed{
\begin{aligned}
K_{t,Q,\xi}(p,q)
={}&-\frac{P(Q)^3}{\Theta(\xi;Q)(2\pi i)^2}
\oint\!\oint
\left(\frac{\vartheta_Q(\zeta)}{\vartheta_Q(\eta^{-1})}\right)^t\\
&\quad\times
\frac{\Theta(\xi\zeta\eta;Q)}
{\Theta(-\zeta\eta Q^{-1/2};Q)}
\frac{d\zeta\,d\eta}{\zeta^{p+1}\eta^{q+1}}.
\end{aligned}
}
\tag{5}
\]

Initially take \(0<Q<1\), with \(Q<|\zeta|<1<|\eta|<Q^{-1}\) and \(1<|\zeta\eta|<Q^{-1}\), then continue analytically where appropriate. The theta powers use the branches fixed by these product contours.

The random charge shift is independent of the partition and has weight \(\xi^cQ^{c^2/2}/\Theta(\xi;Q)\). Thus the charge-zero NO expectation of an occupation observable \(X\) is

\[
\langle X\rangle_{Q,t}
=\operatorname{CT}_{\xi}\left[
\Theta(\xi;Q)\langle X\rangle_{\rm shift}
\right].
\tag{6}
\]

The projection in (6) is essential: the original charge-zero process is not itself assumed determinantal.

## External profile as a multiplicative functional

Consider a balanced finite profile ratio, in particular the outer-ribbon integrand

\[
g_{L,\lambda}^{a,b}(v;u)=
\frac{P_{L,\lambda}(v-bu)P_{L,\lambda}(v+3u)}
{P_{L,\lambda}(v)P_{L,\lambda}(v+au)},\qquad a+b=3.
\]

Let its vacuum value be \(g_0\). The profile occupation product gives

\[
g_{L,\lambda}^{a,b}=g_0\prod_{k\in\mathbb Z}f(k)^{n_k-\mathbf1_{k<0}},
\]

\[
f(k)=
\frac{v-bu+k}{v-bu-L+k}
\frac{v+3u+k}{v+3u-L+k}
\frac{v-L+k}{v+k}
\frac{v+au-L+k}{v+au+k}.
\tag{7}
\]

In particular \(f(k)-1=O(|k|^{-3})\). Define the convergent vacuum factor

\[
v(f)=\prod_{k<0}f(k)^{-1}.
\]

Let \(F\) denote multiplication by \(f(k)\). For a finite set of marked sites, let \(S\) be the diagonal source with entries \(s_k\) on those sites and zero elsewhere. The multiplicative-functional identity for a determinantal process gives

\[
\boxed{
\mathcal Z_f(\xi;\mathbf s)
=v(f)\det\bigl(1+(Fe^S-1)K_{t,Q,\xi}\bigr).
}
\tag{8}
\]

The vacuum factor in (8) is held fixed while differentiating the sources, so derivatives insert \(n_k\), not vacuum-subtracted occupations. Determinants can equivalently be defined by finite-window limits. Their minors supply the corresponding correlation functions. The trace/determinant rule also follows from the fermionic bilinear identity of [Klich, cond-mat/0209642](https://arxiv.org/abs/cond-mat/0209642).

## Full background evaluation

For distinct \(p,q,k\), write

\[
\mathscr D_{p,q,k}
=\left.\partial_{s_p}(1-\partial_{s_q})(1-2\partial_{s_k})\right|_{\mathbf s=0}.
\]

Combining (3), (6) and (8) gives the explicit all-background formula

\[
\boxed{
\begin{aligned}
\left\langle g_{L,\lambda}^{a,b}C_j(\lambda;u)\right\rangle_{Q,3u}
={}&g_0\operatorname{CT}_{\xi}\Theta(\xi;Q)
\sum_{a_1,b_1>0}
\frac{(ju)^2}{(a_1+b_1)((ju)^2-(a_1+b_1)^2)}\\
&\quad\times\sum_{q_0\in\mathbb Z}
\mathscr D_{q_0+a_1+b_1,\,q_0,\,q_0+a_1}
\mathcal Z_f(\xi;\mathbf s).
\end{aligned}
}
\tag{9}
\]

Every object on the right is an explicit theta kernel, a Fredholm determinant, a finite-rank source derivative, or an elementary summation kernel. There is no residual sum over unknown partition weights or an entrywise inverse vertex.

For example, where the tilted kernel exists, the derivative in (9) is the determinant factor times

\[
K_f(p,p)-\det K_f|_{\{p,q\}}
-2\det K_f|_{\{p,k\}}
+2\det K_f|_{\{p,q,k\}}.
\]

The source-derivative form (9) remains valid even when expressing a tilted kernel using an inverse would introduce an apparent singularity.

Multiplying (9) by the known outer prefactor \(c_L^{a,b}(u)\), taking its outer endpoint residue coefficientwise, and summing with \(q^{bL}\) supplies the exact diagonal oriented-hook constituent contracted with the external creation current. The same construction applies to the target-diagonal profile after its finite Maya update.

## Analytic control and remaining extraction

For \(u=iv\),

\[
\boxed{|C_j(\lambda;iv)|\le|\lambda|.}
\tag{10}
\]

Indeed, \(|A-\ell|<h\) and \(j^2v^2/(j^2v^2+h^2)\le1\). The sum of absolute values of the three-density summands in (3) obeys the same bound, since the middle interval has \(h-1\) sites. Away from the real \(u\)-axis this becomes \(|C_j|\le C_u|\lambda|\), locally uniformly in \(u\).

For a fixed external length and spectral arguments away from the integer pole sets, the finite rational profile ratio in (7) has at most polynomial growth in \(|\lambda|\). The positive NO majorant \(P(|Q|)^{-9|u|^2-1}\) therefore proves absolute convergence of the dressed trace in (9) for \(|Q|<1\), initially on the positive-measure slice and then by analytic continuation. These bounds also justify the finite-window determinant limits and the three-density sum in that fixed-parameter regime.

Combining (10) with the one-box positive-slice estimate in [the Ward note](profile-ward.md) gives an \(O_R(v^3)\) bound for the corresponding normalized dressed one-box trace on \(0\le Q\le R<1\). This retains the bulk normalization, but is not a uniform holomorphic estimate for complex \(Q\) at \(v\to\infty\).

Equation (9) removes the periodic-selector obstruction for the diagonal oriented-hook constituent at the exact trace level. The final \(u\)-Laurent coefficient of this theta/Fredholm expression, and a positive-radius bound after that extraction, remain to be established. The fixed-mass determinant evaluation is not promoted to completion of the quartic response.
