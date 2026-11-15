# Ribbon insertion and an exponential sector bound

Date: 2026-11-15. Status: new all-size formulas and a partial convergence theorem, awaiting independent review. The full connected response \(R_3\) remains unevaluated.

## Result

The one-transfer contribution in [the self-dual defect reduction](self-dual-defect.md) admits an explicit insertion weight over the single-partition Nekrasov–Okounkov measure. For a ribbon move \(p\to v\) in the Maya set of \(\lambda\), with \(\mu/\lambda\) the resulting ribbon of length \(\ell=v-p\), the weight is given by equations (6) and (7) below. It is a finite product over occupied Maya positions, valid at every partition size.

There is also a positive-radius result for an infinite part of the derivative sum: the bare first and second shape-derivative series contributed by every nested chain with empty first partition and total defect at most two have exponentially bounded coefficients. The proof includes both one-ribbon and two-ribbon chains. It uses bounded Durfee size and the hook formula, not finite coefficient testing.

These results do not yet bound the complete normalized connected trace. In that trace, a nonempty common partition is unbounded, and the division by the self-dual partition function and connected subtraction must be performed before finite-part extraction.

## Ext polynomial

Set \(u=1/s\), and use \(\beta\) for the shape parameter in \((\epsilon_1,\epsilon_2)=(s,\beta s)\). Define

\[
N_{\mu\lambda}(t)=
\prod_{\square\in\mu}(t-h_{\mu\lambda}(\square))
\prod_{\square\in\lambda}(t+h_{\lambda\mu}(\square)),
\]

\[
D_\lambda(t)=\frac{N_{\lambda\lambda}(t)}{N_{\lambda\lambda}(0)}
=\prod_{\square\in\lambda}\left(1-\frac{t^2}{h(\square)^2}\right),
\qquad H_\lambda=\prod_{\square\in\lambda}h(\square).
\tag{1}
\]

Thus \(N_{\lambda\lambda}(0)=(-1)^{|\lambda|}H_\lambda^2\). The uninserted rank-\(r\) self-dual weight is \(D_\lambda(ru)\).

For a ribbon \(\mu/\lambda\), let \(h\) denote its height, meaning its number of rows minus one. The normalized Ext vertex formula gives

\[
N'_{\mu\lambda}(0)
=(-1)^{|\mu|+h+1}\frac{H_\mu H_\lambda}{\ell}.
\tag{2}
\]

One way to obtain (2) is to specialize the [Carlsson–Okounkov vertex identity, Theorem 1 and Corollary 5](https://arxiv.org/html/0801.2565v3#S2.SS3), to the Schur basis. With Heisenberg operators normalized by \([\alpha_k,\alpha_{-k}]=k\), use

\[
V_z=\exp\left(z\sum_{k>0}\frac{\alpha_{-k}}k\right)
\exp\left(-z\sum_{k>0}\frac{\alpha_k}k\right).
\]

The convention is \(N_{\mu\lambda}(t)=(-1)^{|\mu|}H_\mu H_\lambda\langle\mu|V_{-t}|\lambda\rangle\). Its first derivative is the ribbon matrix element \((-1)^{h+1}/\ell\), by the power-sum ribbon rule.

The unique relative-hook zero of a one-transfer nested pair is at the last box of its first differing row. Its arm is zero, so the vanishing numerator is exactly \(s(\beta+1)\). Hence the first anisotropic derivative equals the derivative of the zero Ext factor with unit coefficient. No extra arm insertion is present in (2).

## Color fusion

Take \(a\) copies of \(\lambda\) followed by \(b\) copies of \(\mu\), where \(a,b>0\) and \(a+b=r\). Let \(W_{\lambda^a\mu^b}(s,\beta)\) be this localization term, and write a dot for \(\partial_\beta|_{\beta=-1}\). The exact one-transfer formula is

\[
\boxed{
\dot W_{\lambda^a\mu^b}
=D_\lambda(au)D_\mu(bu)
\frac{N'_{\mu\lambda}(0)N_{\mu\lambda}(ru)}
{N_{\mu\lambda}(au)N_{\mu\lambda}(bu)}.
}
\tag{3}
\]

To derive it, first group all unordered cross-color factors by their color difference \(d\). If \(c_d\) is the number of pairs of colors, one in each block, with difference \(d\), their product is

\[
\prod_d\left(
\frac{N((d-1)u)N((d+1)u)}{N(du)^2}
\right)^{c_d}
=\frac{N(0)N(ru)}{N(au)N(bu)}.
\]

This is a second-difference telescoping identity for the two consecutive color intervals. Within each block, the equal-partition factors telescope to \(D_\lambda(au)\) and \(D_\mu(bu)\). Differentiating the unique zero factor proves (3).

For rank three, the two cases are \((a,b)=(2,1)\) and \((1,2)\). Their total degrees are respectively \(3|\lambda|+\ell\) and \(3|\lambda|+2\ell\).

## Maya product

Define

\[
A(t)=\frac{N_{\mu\lambda}(t)}{N_{\lambda\lambda}(t)}.
\]

Choose \(K\) sufficiently large that both partitions are represented by their first \(K\) Maya positions and the removed position \(p\) lies in

\[
S_K(\lambda)=\{\lambda_i-i:1\le i\le K\}.
\]

Replacing \(p\) by the previously unoccupied position \(v=p+\ell\) gives

\[
\boxed{
A(t)=
\prod_{j=1}^{\ell}(t-p-K-j)
\prod_{y\in S_K(\lambda)}\frac{t-p+y}{t-v+y}.
}
\tag{4}
\]

After cancellation this is independent of sufficiently large \(K\). It is the direct finite-product ratio of the generalized-hook polynomials under the single change of a Maya position. For example, moving the vacuum position \(-1\) to \(\ell-1\) yields \(A(t)=t(t-1)\cdots(t-\ell+1)\); moving \(-\ell\) to zero yields \(A(t)=t(t+1)\cdots(t+\ell-1)\).

A useful derivation is to introduce

\[
E_{\alpha\beta}(z)=
\prod_{\alpha}(z+h_{\alpha\beta})\prod_{\beta}(z-h_{\beta\alpha}).
\]

For \(x_i=\alpha_i-i\), \(y_j=\beta_j-j\), cancellation of the finite relative-hook products gives

\[
E_{\alpha\beta}(z)=
\prod_{i=1}^K\frac{\Gamma(z+x_i+K+1)}{\Gamma(z-i+K+1)}
\prod_{j=1}^K\frac{\Gamma(z+j-K)}{\Gamma(z-y_j-K)}
\prod_{i,j=1}^K\frac{z-i+j}{z+x_i-y_j}.
\]

Only finite integer-shift gamma ratios occur. Changing \(x_i=p\) to \(v\), and using \(N_{\alpha\beta}(t)=(-1)^{|\alpha|+|\beta|}E_{\alpha\beta}(-t)\), gives (4).

Changing the second Maya set as well gives the diagonal ratio

\[
\frac{N_{\mu\mu}(t)}{N_{\lambda\lambda}(t)}
=(-1)^\ell A(t)A(-t)\left(1-\frac{\ell^2}{t^2}\right).
\tag{5}
\]

Its value at zero is \((-1)^\ell\ell^2A'(0)^2\). Substituting (5) into (3) yields an explicit insertion over the unperturbed NO weight:

\[
\boxed{
\frac{\dot W_{\lambda^a\mu^b}}{D_\lambda(ru)}
=\frac{1-\ell^2/(b^2u^2)}{\ell^2A'(0)}
\frac{A(-bu)A(ru)}{A(au)}.
}
\tag{6}
\]

Thus the complete one-transfer part of the first derivative is the exact sum

\[
\boxed{
T_{1,D=1}(q,s)=
\sum_{a=1}^{r-1}\sum_\lambda\sum_{\mu/\lambda\ \mathrm{ribbon}}
q^{r|\lambda|+(r-a)|\mu/\lambda|}
D_\lambda(ru)\,
\frac{1-\ell^2/((r-a)^2u^2)}{\ell^2A'(0)}
\frac{A(-(r-a)u)A(ru)}{A(au)}.
}
\tag{7}
\]

This is a concrete rational multiplicative observable in the occupied Maya positions. The factors in (6) are entrywise ratios of Ext matrix elements; replacing them by operator products or operator inverses would require a further identity.

## Second derivative kernel

For a one-transfer tuple write \(W=(\beta+1)V\). Then

\[
\ddot W=2\dot W\,\left.\partial_\beta\log V\right|_{\beta=-1}.
\tag{8}
\]

The latter insertion is explicit. For a box of color \(I\), let \(A\) be its arm and \(H_J=A+\ell_{\lambda_J}+1\), and put \(d=I-J-sH_J\). Sum

\[
\frac{s(A+1)}{d-1}+\frac{sA}{d+1}-\frac{s(2A+1)}d
\tag{9}
\]

over boxes and colors, omitting only the reciprocal term corresponding to the unique zero numerator. Equations (6), (8), (9) give the all-size one-transfer contribution to \(T_2\).

At rank three the two-edge, two-transfer contribution also has a closed Ext kernel. If \(\lambda\subset\mu\subset\nu\), with both successive differences ribbons, it is

\[
\begin{aligned}
\ddot W_{\lambda,\mu,\nu}
={}&2D_\lambda(u)D_\mu(u)D_\nu(u)\\
&\times\frac{N'_{\mu\lambda}(0)N_{\mu\lambda}(2u)}{N_{\mu\lambda}(u)^2}
\frac{N'_{\nu\mu}(0)N_{\nu\mu}(2u)}{N_{\nu\mu}(u)^2}\\
&\times\frac{N_{\nu\lambda}(u)N_{\nu\lambda}(3u)}{N_{\nu\lambda}(2u)^2}.
\end{aligned}
\tag{10}
\]

The factor two comes from differentiating the two simple zero factors. Their arms are both zero, so no additional slope appears. The other two-transfer case, in which a single color edge changes two Maya particles, also involves a second-order zero of one Ext factor, but its two anisotropic slopes need not both equal one. Equation (10) does not include that separate case.

## Empty-base evaluation

For empty base and a single transfer, \(\mu\) is a hook \((a+1,1^l)\), of size \(n=a+l+1\). Take \(r-k\) empty colors followed by \(k\) copies of \(\mu\), with \(1\le k<r\). Formula (3) simplifies to

\[
\boxed{
\dot W_k(a,l;u)=
\frac r{k(r-k)u}\left(1-\frac{k^2u^2}{n^2}\right)
\frac{(1+ku)_a(1-ru)_a}{a!(1-(r-k)u)_a}
\frac{(1-ku)_l(1+ru)_l}{l!(1+(r-k)u)_l}.
}
\tag{11}
\]

The total instanton degree is \(kn\). This evaluates every empty-base one-transfer weight in finite Pochhammer products. Transposing the hook interchanges \(a,l\) and sends \(u\) to \(-u\); consequently the sum of (11) over hooks of fixed size is odd in \(u\), and its constant term is zero. Multiplication by the even self-dual inverse \(P(q^r)^{1-r^2u^2}\) preserves that constant-term vanishing for this first-derivative sector.

## All-hook summation

The complete sum of (11) over hooks has a useful exact hypergeometric representation. Put \(d=r-k\), \(e=r+k\), and define

\[
H(x,u)={}_2F_1(ku,-ru;1-du;x)\,
{}_2F_1(-ku,ru;1+du;x),
\qquad S(x,u)=\frac{H(x,u)}{(1-x)^2}.
\]

Euler's hypergeometric transformation converts the two Pochhammer factors in (11) to this product. In particular,

\[
\sum_{a+l=n-1}\dot W_k(a,l;u)
=\frac r{kdu}\left(1-\frac{k^2u^2}{n^2}\right)[x^{n-1}]S(x,u).
\tag{12}
\]

The two factors of \(H\), after multiplying the second by \(x^{du}\), are the two Frobenius solutions of the same Gauss equation. Its symmetric-square equation gives the following finite recurrence for \(H_n(u)=[x^n]H(x,u)\):

\[
\begin{aligned}
0={}&n(n^2-d^2u^2)H_n\\
&+\left\{-2(n-1)^3+u^2[(d^2+e^2)(n-1)+2rk]\right\}H_{n-1}\\
&+(n-2)((n-2)^2-e^2u^2)H_{n-2},
\qquad H_0=1,\quad H_{-1}=0.
\end{aligned}
\tag{13}
\]

This proves inductively that each \(H_n(u)\) is bounded as \(u\to\infty\). Dividing (13) by \(u^2\) and taking its coefficientwise limit yields a first-order equation with solution

\[
H(x,\infty)=\sqrt{\frac{1-x}{1-\rho x}},
\qquad \rho=\frac{e^2}{d^2}.
\]

Consequently the polynomial part at \(u=\infty\) of the full hook sum is exactly

\[
\boxed{
\operatorname{Pol}_{u=\infty}\sum_{a+l=n-1}\dot W_k(a,l;u)
=-\frac{rk}{d n^2}\,u\,
[x^{n-1}](1-x)^{-3/2}(1-\rho x)^{-1/2}.
}
\tag{14}
\]

Every positive power above \(u^1\) cancels, although the degree of an individual hook term grows with its size. Formula (14) is an all-size cancellation, not a finite coefficient observation. At rank three, \(\rho=4\) for \(k=1\) and \(\rho=25\) for \(k=2\); the coefficients in (14) therefore have explicit exponential bounds.

## Arbitrary-base cancellation

The polynomial part of the normalized attachment is in fact independent of the base partition. Let \(\Phi_{a,b}(\lambda,\mu;u)\) denote the right side of (6). For every fixed \(\lambda\) and ribbon length \(\ell\),

\[
\boxed{
\sum_{\substack{\mu/\lambda\ \mathrm{ribbon}\\|\mu/\lambda|=\ell}}
\Phi_{a,b}(\lambda,\mu;u)
=c_{r,b,\ell}\,u+O(u^{-1}),
}
\tag{15}
\]

where

\[
c_{r,b,\ell}
=-\frac{rb}{a\ell^2}
[x^{\ell-1}](1-x)^{-3/2}
\left(1-\frac{(r+b)^2}{a^2}x\right)^{-1/2}.
\tag{16}
\]

In particular, all higher positive powers and the constant term cancel for every background partition.

The key ribbon moment identities are as follows. Write \(p\) for the removed Maya position and \(w_{\lambda\mu}=(-1)^{\mathrm{height}}H_\lambda/H_\mu\). Then

\[
\sum_\mu w_{\lambda\mu}p^j=0\quad(j<\ell-1),\qquad
\sum_\mu w_{\lambda\mu}p^{\ell-1}=\frac1\ell,
\qquad
\sum_\mu w_{\lambda\mu}p^\ell=-\frac{\ell+1}{2}.
\tag{17}
\]

For a direct proof choose \(K\) large and put \(\beta_i=\lambda_i+K-i\). The rational function

\[
\frac1{(z+1)_\ell}\prod_i\frac{z+\ell-\beta_i}{z-\beta_i}
\]

has residue \(\ell w_{\lambda\mu}\) at the allowed move \(\beta_i\to\beta_i+\ell\). Collision moves have zero residue, and the apparent negative-integer poles cancel against the vacuum tail. Expanding at infinity and then replacing \(\beta_i\) by \(p+K\) proves (17).

In the large-\(u\) expansion of (6), the coefficient multiplying \(u^{\ell-j}\) is a polynomial in \(p\) of degree at most \(j\). The top two degrees are independent of the background: expanding the logarithm of (4) gives the power sums

\[
\sum_{m=1}^{\ell}(p+K+m)^k+
\sum_{y\in S_K(\lambda)}[(p-y)^k-(p+\ell-y)^k]
=\ell p^k+\frac{k\ell(\ell+1)}2p^{k-1}+\text{lower degree}.
\]

Equations (17) therefore remove the terms of degree above one in \(u\), and make both the linear and constant coefficient independent of \(\lambda\). The empty-base calculation fixes them to (16) and zero. This proves (15); the full residue proof is also recorded in [the ribbon moment note](ribbon-bound.md).

There is an explicit convergent component of the normalized one-transfer trace. Define

\[
C_{r,b}(q)=\sum_{\ell\ge1}c_{r,b,\ell}q^{b\ell},\qquad
\theta_q=q\frac d{dq}.
\]

Then

\[
\theta_q^2 C_{r,b}(q)
=-\frac{rb^3}{a}\frac{q^b}
{(1-q^b)^{3/2}(1-((r+b)/a)^2q^b)^{1/2}}.
\tag{18}
\]

The normalizing NO trace cancels exactly for the \(\lambda\)-independent linear part, so \(u\sum_b C_{r,b}(q)\) is an explicitly evaluated contribution to \(T_{1,D=1}/Z_0\). At rank three these components converge respectively for \(|q|<1/4\) and \(|q|<1/5\).

The remaining attachment in (15) is proper at \(u=\infty\) for every fixed base partition. This does not imply its NO expectation remains proper: the measure itself is polynomial in \(u\) coefficientwise, and can promote negative attachment powers to nonnegative powers. No such interchange is made in (15)–(18).

## Fixed-framing mass identity

There is an exact way to replace the first shape derivative by a mass insertion. In this paragraph only, write the mass as an independent variable \(m\) and keep the Coulomb framing fixed at \(a_j=j\). Define

\[
L(s,\beta;m)=\log Z_r(q;s,\beta s;\mathbf a=(0,\ldots,r-1),m),
\]

\[
\mathcal A(s)=\left.\partial_\beta L(s,\beta;1)\right|_{\beta=-1},
\qquad
\mathcal M(s)=\left.\partial_m L(s,-1;m)\right|_{m=1}.
\]

Then

\[
\boxed{
\mathcal A_{\mathrm{even}}(s)=\frac{r^2}{s^2}\log P(q^r),
\qquad
\mathcal A_{\mathrm{odd}}(s)=-\frac s2\mathcal M(s).
}
\tag{19}
\]

For the first equality, differentiate axis symmetry \(L(s,\beta;m)=L(\beta s,\beta^{-1};m)\) at \(\beta=-1\), then use the exact self-dual product. For the second, the adjoint Euler ratio is invariant under \(m\mapsto x+z-m\): tangent weights occur in symplectic pairs \(E,x+z-E\). Homogeneity and the reversal of the arithmetic framing give

\[
L(-s,\beta;m)=L(s,\beta;m+s(1+\beta)).
\]

Differentiating at \(\beta=-1,m=1\) yields \(\mathcal A(-s)=\mathcal A(s)+s\mathcal M(s)\), proving (19). The mass derivative is taken with \(\mathbf a\) fixed; differentiating the already-specialized product while also moving \(a_j=jm\) would compute a different derivative.

The even part in (19) is supported only at \(s^{-2}\), so its square and its cross term with the odd part contribute no Laurent constant. Therefore

\[
\operatorname{CT}_{s=0}\mathcal A(s)^2
=\frac14\operatorname{CT}_{s=0}s^2\mathcal M(s)^2.
\tag{20}
\]

Unlike a shape derivative, a fixed-framing mass derivative activates both ribbon orientations. Thus (19) is a valid entry point for addition/removal relations in a fermionic trace. It does not identify those opposite-orientation weights with each other or evaluate their normalized trace.

## Exponential bound

Consider all nested chains with \(\lambda_0=\varnothing\) and \(D(\boldsymbol\lambda)\le2\), not only the one-transfer hooks. The Maya-distance triangle inequality shows that every partition in such a chain has Durfee size at most two.

More generally, if a partition \(\lambda\) has Durfee size at most \(d\), its boxes split into its first \(d\) rows and the remaining parts of its first \(d\) columns. A standard tableau determines a word recording which of these \(2d\) chains contains each successive label. Each word determines at most one tableau, so

\[
f^\lambda\le(2d)^{|\lambda|},
\qquad
H_\lambda=\frac{|\lambda|!}{f^\lambda}
\ge\frac{|\lambda|!}{(2d)^{|\lambda|}}.
\tag{21}
\]

Fix a sufficiently small \(\eta>0\). On \(|\beta+1|\le\eta\), diagonal hook weights have modulus bounded below by a fixed multiple of \(|s|h\). For a tuple of total degree \(N\), take \(|s|=\delta/(N+1)\) with fixed small \(\delta\). Every off-diagonal denominator remains bounded away from zero. The localization bound from [the convergence note](convergence.md) is uniform on this shape disk and gives

\[
|W_{\boldsymbol\lambda}(s,\beta)|
\le C_r^N\frac{(N+1)^{2N}}{\prod_iH_{\lambda_i}^2}.
\]

Applying (21) with \(d=2\), and writing \(N_i=|\lambda_i|\), gives

\[
|W_{\boldsymbol\lambda}|
\le C_r'^N\frac{(N+1)^{2N}}{\prod_i(N_i!)^2}
\le C_r''^N.
\tag{22}
\]

Indeed, \(\prod_iN_i!\ge N!/r^N\) and \(N!\ge(N/e)^N\). Cauchy's estimate on the fixed \(\beta\)-disk gives the same exponential bound, up to a constant, for the first two shape derivatives. The small \(s\)-circle encloses no nonzero pole of an individual term, so its integral against \(ds/s\) extracts the Laurent constant term even when that term has a pole at zero. Summing over the subexponentially many permitted tuples preserves an exponential bound.

Therefore the bare finite-part first- and second-derivative series restricted to empty-base defect-at-most-two chains have positive convergence radius. The same argument works for any fixed bound on the Durfee sizes of every partition in the chain.

This theorem does not apply after silently including an unbounded common partition or dividing by \(Z_0\). The exact full response remains

\[
R_3=-\frac12\operatorname{CT}_{s=0}
\left(\frac{T_2}{Z_0}-\left(\frac{T_1}{Z_0}\right)^2\right),
\qquad Z_0=P(q^3)^{9/s^2-1}.
\]

The outstanding task is summing the explicit insertion (6) and its second-derivative counterparts over the unbounded NO background while preserving this normalization and connected subtraction. The formulas above identify that weighted trace concretely; they do not claim its evaluation or the old rank-three quadratic identity.
