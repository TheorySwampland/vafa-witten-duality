# Odd-rank staircase period

Date: 2026-11-15. Status: exact geometric staircase-flux ratio at every odd rank, awaiting independent review. This evaluates one exceptional contribution relative to the zero-flux contribution; it does not determine every higher-rank universal series.

## Result

Fix an odd integer \(r\ge3\), put \(Q=q^r\), and let \(J_r\) be the actual zero-exceptional-color contribution to the blowup factor. Let \(J_r^{\rm stair}\) be the contribution of the centered staircase

\[
k_i=\frac{r-1}{2}-i,\qquad 0\le i<r.
\]

Both vectors have total exceptional degree zero. For the marked critical values \(Y_b\) in [the odd-rank classical period](prime-rank-period.md),

\[
\boxed{
\frac{J_r^{\rm stair}(q)}{J_r(q)}
=\frac{q^{r(r^2-1)/24}}
{\displaystyle\prod_{b=1}^{(r-1)/2}Y_b(q)}
=\prod_{b=1}^{(r-1)/2}
\frac{q^{b(r-b)/2}}{Y_b(q)}.
}
\tag{1}
\]

The proof determines the finite edge normalization directly from the source localization character. In particular, the constant in front of the geometric shifted-framing expression is

\[
\boxed{
\kappa_r=
\frac{r^{r(r-1)/2}}{\displaystyle\prod_{j=1}^{r-1}j^j}.
}
\tag{2}
\]

No spectral-branch identification is assumed to normalize this constant.

## Edge character

The Nakajima–Yoshioka edge character in the supplied Arbesfeld–Kool–Laarakker source, equation `eqn:NYlbdef` and Lemma `lem:comb`, depends only on differences of the exceptional color degrees. Thus the centered staircase can equivalently be replaced by \(k_i=-i\) in the calculation. For \(d=j-i>0\), its two ordered color contributions are

\[
\frac{e_j}{e_i}\sum_{m,n\ge0,\ m+n\le d-1}t_1^{-m}t_2^{-n},
\qquad
\frac{e_i}{e_j}\sum_{m,n\ge0,\ m+n\le d-2}t_1^{m+1}t_2^{n+1}.
\tag{3}
\]

The second sum is empty for \(d=1\). There are \(r-d\) color pairs at distance \(d\). At \(t_1=t_2=1\), \(e_i=y^{-i}\), the character is therefore

\[
S_k=\sum_{d=1}^{r-1}(r-d)
\left[\binom{d+1}{2}y^{-d}+\binom d2y^d\right].
\tag{4}
\]

The charge shift is

\[
\begin{aligned}
D_k&=\frac1{2r}\sum_{i<j}(k_i-k_j)^2
=\frac1{2r}\sum_{d=1}^{r-1}(r-d)d^2\\
&=\frac{r(r^2-1)}{24}=:D_r.
\end{aligned}
\tag{5}
\]

For odd \(r\), \(D_r\) is an integer.

The source's symmetrized edge factor is
\(y^{-rD_r}\Lambda_{-y}S_k^\vee/\Lambda_{-1}S_k^\vee\). In the cohomological conventions \(t_1=e^{-hx}\), \(t_2=e^{-hz}\), \(y=e^{-h}\), \(e_i=e^{hi}\), its exact finite factor is

\[
\begin{aligned}
E_r(x,z)=\prod_{d=1}^{r-1}\Bigg[
&\prod_{m+n\le d-1}
\frac{d+1+mx+nz}{d+mx+nz}\\
&\times\prod_{m+n\le d-2}
\frac{d-1+(m+1)x+(n+1)z}
{d+(m+1)x+(n+1)z}
\Bigg]^{r-d}.
\end{aligned}
\tag{6}
\]

All indices in these products are nonnegative integers. No denominator in (6) vanishes at \((x,z)=(0,0)\), and the empty second product at \(d=1\) avoids any zero numerator. Consequently

\[
\kappa_r=E_r(0,0)
=\prod_{d=1}^{r-1}
\left(\frac{d+1}{d}\right)^{(r-d)d(d+1)/2}
\left(\frac{d-1}{d}\right)^{(r-d)d(d-1)/2},
\tag{7}
\]

where the second factor is omitted at \(d=1\).

## Telescoping the edge constant

For an integer \(2\le j\le r-1\), its exponent in the product (7) is

\[
\begin{aligned}
&\frac{(r-j+1)(j-1)j}{2}
+\frac{(r-j-1)(j+1)j}{2}
-(r-j)j^2\\
&\hspace{3cm}=-j.
\end{aligned}
\]

At \(j=r\), only the first numerator with \(d=r-1\) occurs, with exponent \(r(r-1)/2\). The integer one contributes no factor. This proves (2) for every rank directly from the edge character. In particular, no extrapolation from the rank-three normalization is used.

## Actual shifted-framing ratio

Let \(Z_{r,\rho}(q;x,z)\) have adjoint mass one and arithmetic framing \(a_i=i\rho\). The exceptional line has fibers of characters \(t_1,t_2\) on the two blowup charts. For the staircase vector, its framing shifts are

\[
a_i-k_ix=i(1+x)-\frac{r-1}{2}x,
\qquad
a_i-k_iz=i(1+z)-\frac{r-1}{2}z.
\]

Common framing translations have no effect. Hence the ratio of the actual staircase contribution to the actual zero-flux contribution is the nonequivariant limit of

\[
q^{D_r}E_r(x,z)
\frac{Z_{r,1+x}(q;x,z-x)Z_{r,1+z}(q;x-z,z)}
{Z_{r,1}(q;x,z-x)Z_{r,1}(q;x-z,z)}.
\tag{8}
\]

The quotient is formed before specialization. Its componentwise regularity follows from the same compact toric comparison used for the rank-three exceptional contribution.

On the base self-dual line \((x,z)=(s,-s)\), the mass reflection \(m\mapsto x+z-m\), color reversal and homogeneity turn the two numerator charts into the arithmetic charts with inverse scales \(-u-1\) and \(u-1\), where \(u=s^{-1}\). The exact argument in [the exceptional-flux note](exceptional-cycle.md), equation (8), is independent of rank. Its geometric polar bound (14a) gives

\[
\log Z_{r,1}(q;u^{-1},-2u^{-1})
=\frac{r^2}{2}\log P(Q)\,u^2
-\frac12F_{r,+}(q)u+O(u^0).
\]

The translated difference has constant term \(r^2\log P(Q)+F_{r,+}\), and no positive powers. Taking the geometric limit in (8) proves

\[
\boxed{
\frac{J_r^{\rm stair}}{J_r}
=\kappa_r q^{D_r}P(Q)^{r^2}e^{F_{r,+}}.
}
\tag{9}
\]

## Period normalization

For \(1\le b\le(r-1)/2\), set \(a=r-b\) and

\[
Y_b=(-1)^b w_b^b
\left(\frac{\theta_Q(q^bw_b)}{\theta_Q(w_b)}\right)^r,
\qquad w_b(0)=-\frac ba,
\]

\[
C_b=Y_b(0)=\frac{b^ba^a}{r^r}.
\]

The completed [odd-rank classical-period formula](prime-rank-period.md) is

\[
F_{r,+}=-r^2\log P(Q)
-\sum_{b=1}^{(r-1)/2}\log\frac{Y_b}{C_b}.
\tag{10}
\]

Every integer \(1\le j<r\) occurs once among \(b\) and \(r-b\) as \(b\) ranges over this half interval. Consequently

\[
\prod_{b=1}^{(r-1)/2}C_b
=\frac{\prod_{j=1}^{r-1}j^j}{r^{r(r-1)/2}}
=\kappa_r^{-1}.
\tag{11}
\]

Substitution of (10)–(11) into (9) proves the first equality in (1). The second follows from

\[
\sum_{b=1}^{(r-1)/2}\frac{b(r-b)}2
=\frac{r(r^2-1)}{24}.
\]

Thus the finite edge factor cancels exactly the complete collection of critical-value cusp constants.

## Scope

Each \(Y_b\) is a nonzero holomorphic cusp germ. Equation (1) therefore proves convergence and an exponential coefficient bound for this particular staircase-to-zero-flux ratio at every odd rank, including every odd prime. It does not separately prove convergence of \(J_r\) or determine \(J_r\) when other exceptional contributions occur in the same blowup sum. At rank three only the zero and staircase terms occur, so their known sum gives the completed quadratic. At larger odd rank the remaining flux contributions and higher-rank universal identities are still required.

The finite edge calculation (2) and the geometric polar argument used in (9) hold at every rank. The critical-value evaluation (10), and hence the conclusion (1), is used only at odd rank; no claim about the unresolved even-rank middle edge is made.
