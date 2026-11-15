# Shifted-mass current response

Date: 2026-11-15. Status: exact connected constituent and convergence proof, awaiting independent review. This evaluates the prescribed parameter-shift part of the linear Ext variation; the left-creation and Jack-connection terms are separate.

## Decomposition

In the fixed Hall realization of [the regular variation](regular-variation.md),

\[
P_{j,c}=-CV_j+\left(\frac j2-\frac cu\right)\partial_jV_j,
\qquad
\partial_jV_j=u(-CV_j+V_jA).
\tag{1}
\]

The common dilation of all masses gives \(H_{\rm dil}=(u/2)\partial_uH_0\), including the diagonal block factors. Its connected Laurent constant vanishes: the normalized trace with \(H_0C\) is \(-F_{ab}\), odd in \(u\), whereas \(\log Z_0=(9u^2-1)\log P(q^3)\) is even. Differentiation and its matching diagonal normalization leave only odd powers.

The two prescribed shifts, \(3-\eta\) and \(1-\eta\), give

\[
\boxed{
\frac{(H_{\rm sh})_{\lambda\mu}}{(H_0)_{\lambda\mu}}
=\partial_m\log(V_1)_{\mu\lambda}
-\partial_m\log(V_3)_{\mu\lambda},
\qquad m=ju.
}
\tag{2}
\]

If \(v_1,v_3\) are independent parameters of the fused entry, this means \(H_{\rm sh}=-u^{-1}(\partial_{v_1}+\partial_{v_3})H_0\). The plus sign accounts for \(V_1\) being a denominator.

For a ribbon \(\lambda\to\mu\), put \(A(t)=N_{\mu\lambda}(t)/N_{\lambda\lambda}(t)\) and \(S_j=\sum_hj/(j^2u^2-h^2)\). Since the vertex normalizations are mass-independent,

\[
\frac{H_{\rm sh}}{H_0}
=2u(S_1-S_3)+\partial_t\log A(u)-\partial_t\log A(3u).
\tag{3}
\]

Its diagonal normalized trace is \(A_{0,{\rm sh}}=2u\langle S_1-S_3\rangle\).

## Evaluated connected formula

Use the evaluated functions \(\mathcal Y,T,K_Q\) from [the bulk profile](classical-profile.md), with \(Q=q^3\), and the hook-symbol derivatives \(G_j\) from [the diagonal response](diagonal-response.md). For \((a,b)=(1,2)\) or \((2,1)\), set

\[
\boldsymbol\kappa=(\zeta-b,\zeta+3,\zeta,\zeta+a),
\qquad
\boldsymbol\varepsilon=(1,1,-1,-1),
\]

\[
\mathcal R_{ab}(\zeta;Q)
=\frac{\mathcal Y(\zeta-b;Q)\mathcal Y(\zeta+3;Q)}
{\mathcal Y(\zeta;Q)\mathcal Y(\zeta+a;Q)},
\]

\[
\mathcal D_j^{ab}(\zeta;Q)
=\sum_i\varepsilon_i\operatorname{CT}_{z,w}
\frac{K_Q(w/z)G_j(z;Q)}{\kappa_i+T(w)}.
\tag{4}
\]

Then

\[
\boxed{
\begin{aligned}
R_{{\rm sh},ab}(q)
={}&\operatorname{Res}_{\zeta=0}
\Bigg[2(\mathcal D_1^{ab}-\mathcal D_3^{ab})
+\left.\partial_\kappa\log\mathcal Y(\kappa;Q)\right|_{\kappa=\zeta+1}\\
&\hspace{35mm}
-\left.\partial_\kappa\log\mathcal Y(\kappa;Q)\right|_{\kappa=\zeta+3}
\Bigg]\log(1-q^b\mathcal R_{ab}(\zeta;Q)),
\qquad Q=q^3.
\end{aligned}
}
\tag{5}
\]

The precise constituent and sign are

\[
R_{{\rm sh},ab}
=\operatorname{CT}_{u=\infty}
\left[
\frac{\operatorname{Tr}(q^{aN}H_{\rm sh}q^{bN}C)}{Z_0}
+A_{0,{\rm sh}}F_{ab}
\right].
\tag{6}
\]

This is one additive part of equation (9) of the regular-variation note, with its own diagonal normalization.

## Derivation

The trace with \(H_0C\) is minus the normalized first-ribbon sum. The first term in (3), together with the normalization in (6), therefore gives a negative hook/ribbon covariance: its disconnected means cancel exactly.

At fixed ribbon length \(\ell\), the leading connected covariance of \(S_j\) and the profile insertion is \(\ell u^{-2}\mathcal D_j^{ab}\). The endpoint differential supplies \(u\), the factor \(2u\) in (3) supplies another \(u\), and the ribbon kernel has normalization \(\ell^{-2}\). Thus this part of the Laurent constant is

\[
-\frac2\ell\operatorname{Res}_{\zeta=0}
\mathcal R_{ab}^{\ell}(\mathcal D_1^{ab}-\mathcal D_3^{ab}).
\]

For the remaining terms use \(A(t)=P_{\ell,\lambda}(z+t)\). At \(t=ju\), its leading logarithmic derivative is

\[
\frac{\ell}{u}\partial_\kappa\log\mathcal Y(\kappa;Q)
\Big|_{\kappa=\zeta+j}.
\]

Connected corrections have lower mass degree and cannot affect this Laurent constant. Multiplying by the leading ribbon kernel gives minus the two derivative terms in (5), divided by \(\ell\). Finally,

\[
\sum_{\ell\ge1}\frac{q^{b\ell}\mathcal R_{ab}^\ell}{\ell}
=-\log(1-q^b\mathcal R_{ab}),
\]

which proves (5), including all backgrounds and all external ribbon lengths.

## Convergence and allocation

Choose a fixed small endpoint circle excluding the nonzero shifts. The auxiliary profile and covariance contours can be chosen uniformly on it. For sufficiently small \(|q|\), all kernels are holomorphic and \(|q^b\mathcal R_{ab}|<1\); the logarithm converges normally. Hence (5) has positive cusp-convergence radius.

The left-creation term in the decomposition (1) must be allocated separately. In particular, one must not add (5) again if another calculation has already evaluated the original \(P_{j,c}\) constants, including their annihilation pieces. The quartic Jack connection is not part of this result.
