# Uniform ribbon cancellation

Date: 2026-11-15. Status: new all-size identity and exponential bound for a component of the inserted sum, awaiting independent review. The complete connected two-defect quantity \(R_3\) is not yet bounded.

## Result

Fix a base partition \(\lambda\), a ribbon length \(\ell\ge1\), and positive color-block sizes \(a,b\) with \(a+b=r\). Sum the first anisotropy derivative over every one-ribbon attachment \(\mu/\lambda\) of length \(\ell\), normalized by the uninserted Nekrasov–Okounkov weight of \(\lambda\). Its polynomial part at large \(u=1/s\) is

\[
\boxed{\operatorname{Pol}_{u=\infty}\mathcal A_{\lambda,\ell}^{a,b}(u)
=c_{\ell}^{a,b}u.}
\tag{1}
\]

There is no constant term, and the coefficient is independent of the background \(\lambda\). Thus all powers \(u^j\) with \(j\ge2\), which occur in individual long-ribbon terms, cancel before summing over backgrounds.

The coefficient has the explicit expression

\[
\boxed{
c_{\ell}^{a,b}
=-\frac{br}{a\ell^2}
[x^{\ell-1}](1-x)^{-3/2}
\left(1-\frac{(r+b)^2}{a^2}x\right)^{-1/2}.
}
\tag{2}
\]

In particular, with \(\alpha=(r+b)^2/a^2>1\),

\[
|c_{\ell}^{a,b}|
\le\frac{br}{a\ell^2}
(1-\alpha^{-1})^{-3/2}\alpha^{\ell-1}.
\tag{3}
\]

This is a uniform exponential bound for the complete ribbon sum's polynomial part, valid for every base partition. The proper rational remainder still interacts with the bulk normalization and the second connected derivative; (3) is not a bound for all of \(R_r\).

## Ribbon moment identity

Write \(H_\lambda=\prod_{\square\in\lambda}h(\square)\). A ribbon attachment of length \(\ell\) moves an occupied Maya position \(p\) to the unoccupied position \(p+\ell\). Let \(\operatorname{ht}(\mu/\lambda)\) be its height and set

\[
w_{\lambda\mu}=(-1)^{\operatorname{ht}(\mu/\lambda)}\frac{H_\lambda}{H_\mu}.
\]

Then, for every background \(\lambda\),

\[
\sum_{\mu/\lambda\text{ ribbon }\ell}w_{\lambda\mu}p^j=0
\quad(0\le j<\ell-1),
\tag{4}
\]

\[
\sum_{\mu/\lambda\text{ ribbon }\ell}w_{\lambda\mu}p^{\ell-1}=\frac1\ell,
\qquad
\sum_{\mu/\lambda\text{ ribbon }\ell}w_{\lambda\mu}p^\ell=-\frac{\ell+1}{2}.
\tag{5}
\]

Here a power of exponent zero is one. In particular, (5) includes \(\ell=1\).

For an elementary proof choose \(L\ge\operatorname{length}(\lambda)+\ell\) and beta numbers

\[
\beta_i=\lambda_i+L-i,\qquad 1\le i\le L.
\]

The hook-length determinant formula gives, for a legal move \(\beta_i\mapsto\beta_i+\ell\),

\[
w_{\lambda\mu}
=\frac1{(\beta_i+1)_\ell}
\prod_{j\ne i}\frac{\beta_i+\ell-\beta_j}{\beta_i-\beta_j},
\tag{6}
\]

where \((z)_\ell=z(z+1)\cdots(z+\ell-1)\). A move to an occupied position has zero numerator, so it may be included without changing the sum.

Consider

\[
F_\lambda(z)=\frac1{(z+1)_\ell}
\prod_{i=1}^{L}\frac{z+\ell-\beta_i}{z-\beta_i}.
\]

The vacuum tail contains beta numbers \(0,1,\ldots,\ell-1\), which cancel the apparent poles at \(-1,\ldots,-\ell\). Every remaining residue is \(\ell w_{\lambda\mu}\). At infinity,

\[
F_\lambda(z)=z^{-\ell}
\left(1+\frac{\ell(L-(\ell+1)/2)}z+O(z^{-2})\right).
\]

Apply the residue theorem to \((z-L)^jF_\lambda(z)\); since \(p=\beta_i-L\), its first nonzero coefficients at infinity give exactly (4) and (5).

## Attachment weight

The one-defect block calculation used in the current trace route gives the following exact rational weight. Define

\[
N_{\mu\lambda}(t)=
\prod_{\square\in\mu}(t-h_{\mu\lambda}(\square))
\prod_{\square\in\lambda}(t+h_{\lambda\mu}(\square)),
\qquad
D_\lambda(t)=\frac{N_{\lambda\lambda}(t)}{N_{\lambda\lambda}(0)},
\]

and \(A(t)=N_{\mu\lambda}(t)/N_{\lambda\lambda}(t)\). For the chain consisting of \(a\) copies of \(\lambda\), followed by \(b\) copies of \(\mu\), its first anisotropy derivative divided by \(D_\lambda(ru)\) is

\[
\frac{1-\ell^2/(b^2u^2)}{\ell^2A'(0)}
\frac{A(-bu)A(ru)}{A(au)}.
\tag{7}
\]

This is the one-ribbon specialization of the localization factors in [the self-dual defect note](self-dual-defect.md); the endpoint-factor derivation is part of the parallel trace calculation. The sign needed below is

\[
A'(0)=(-1)^{\ell+\operatorname{ht}(\mu/\lambda)+1}
\frac{H_\mu}{\ell H_\lambda}.
\tag{8}
\]

One convenient endpoint representation uses \(S_{\lambda,L}=\{\lambda_i-i:1\le i\le L\}\):

\[
A(t)=\prod_{j=1}^{\ell}(t-p-L-j)
\prod_{y\in S_{\lambda,L}}\frac{t-p+y}{t-p-\ell+y}.
\tag{9}
\]

The expression is independent of the sufficiently large cutoff \(L\). In particular \(A\) has degree \(\ell\) at infinity.

## Cancellation at large mass

Expand the logarithm of (9) at large \(t\). The coefficient of \(-1/(kt^k)\) is

\[
B_k(p)=\sum_{j=1}^{\ell}(p+L+j)^k
+\sum_{y\in S_{\lambda,L}}\big((p-y)^k-(p+\ell-y)^k\big).
\]

Its two highest powers of the moved position are

\[
B_k(p)=\ell p^k+\frac{k\ell(\ell+1)}2p^{k-1}
+\text{terms of degree at most }k-2.
\tag{10}
\]

Both displayed coefficients are independent of \(\lambda\); the cutoff cancels. Consequently the coefficient at order \(u^{-j}\) after factoring the leading \(u^\ell\) from the ratio in (7) is polynomial in \(p\) of degree at most \(j\). Its two highest coefficients are also background-independent. Exponentiating the logarithmic expansion preserves these degree assertions.

Using (8), the prefactor \(1/(\ell^2A'(0))\) is \((-1)^{\ell+1}w_{\lambda\mu}/\ell\). Equations (4)–(5) now show:

* Every power \(u^{\ell-j}\) with \(j<\ell-1\) cancels in the ribbon sum.
* The coefficient of \(u\) is independent of the background.
* The coefficient of \(u^0\) is independent of the background.

The correction \(-\ell^2/(b^2u^2)\) in (7) does not affect these last two coefficients: its relevant position polynomials have degree below \(\ell-1\), so (4) kills them.

It remains to determine the background-independent constant term. Set \(\lambda=\varnothing\). Then the ribbons are hooks. Transposing a hook negates the relative-hook multiset, leaves its ordinary hook product unchanged, and sends its summand in (7) at \(u\) to the negative of the original summand at \(-u\). Their sum is odd in \(u\). Its constant term is therefore zero. This proves (1) once the coefficient of \(u\) is evaluated.

## Exponential coefficient

Only the top position-degree term at order \(u^{-(\ell-1)}\) contributes to the coefficient of \(u\). Set

\[
H(z)=\frac{(1+z/b)(1-z/r)}{1-z/a},\qquad d=br/a.
\]

Equations (5), (7) and (8) give

\[
c_\ell^{a,b}=-\frac{d^\ell}{\ell^2}[z^{\ell-1}]H(z)^\ell.
\tag{11}
\]

Let \(y(x)\) be the branch with \(y(0)=0\) solving \(y=dxH(y)\). Since \(a+b=r\), its equation simplifies to

\[
y^2-ay+\frac{brx}{1-x}=0,
\qquad
y(x)=\frac a2\left(1-\sqrt{\frac{1-\alpha x}{1-x}}\right),
\quad \alpha=\frac{(r+b)^2}{a^2}.
\]

Lagrange inversion turns (11) into

\[
\sum_{\ell\ge1}c_\ell^{a,b}x^\ell
=-\int_0^x\frac{y(t)}t\,dt.
\tag{12}
\]

Differentiating \(y\) yields

\[
y'(x)=\frac{br}{a}(1-x)^{-3/2}(1-\alpha x)^{-1/2},
\]

which proves (2). Its series has positive coefficients. Since \([x^j](1-\alpha x)^{-1/2}\le\alpha^j\), convolution with \((1-x)^{-3/2}\) gives (3).

For rank three, the block \((a,b)=(2,1)\) has \(\alpha=4\), while \((a,b)=(1,2)\) has \(\alpha=25\). The physical degree added is \(b\ell\), so both produce positive convergence radii in the original \(q\)-variable.

## Exact subtraction from the bulk sum

Write the complete normalized attachment as

\[
\mathcal A_{\lambda,\ell}^{a,b}(u)=c_\ell^{a,b}u+\mathcal E_{\lambda,\ell}^{a,b}(u),
\qquad \mathcal E_{\lambda,\ell}^{a,b}(u)=O(u^{-1}).
\]

Because the first term is independent of \(\lambda\), its sum against the NO background measure factors exactly. After division by \(Z_0\), the one-defect first derivative therefore contains the explicit convergent contribution

\[
u\sum_{b=1}^{r-1}\sum_{\ell\ge1}c_\ell^{r-b,b}q^{b\ell}.
\]

This performs a real family of cancellations before taking absolute values and before the background sum. It is stronger than a count of the contributing diagrams or an empty-background estimate.

The remainder \(\mathcal E\) is proper rational in \(u\) for each fixed background, but the NO weight and its inverse have degrees growing with the background size. Thus \(O(u^{-1})\) cannot simply be taken through the normalized formal \(q\)-sum to conclude that its finite part vanishes. The two-defect connected expression likewise requires further control. The result isolates an explicitly summable universal part while leaving that precise bulk-remainder problem open.

## Add–remove balance

There is an exact balance relation compatible with a trace formulation. Define the algebraic kernel before normalization by

\[
W_{ab}(\lambda,\mu;u)=
D_\lambda(au)D_\mu(bu)
\frac{N'_{\mu\lambda}(0)N_{\mu\lambda}(ru)}
{N_{\mu\lambda}(au)N_{\mu\lambda}(bu)},
\qquad
K_{ab}(\lambda,\mu;u)=\frac{W_{ab}(\lambda,\mu;u)}{D_\lambda(ru)}.
\]

The same algebraic expression can be evaluated with \(\lambda,\mu\) reversed. This reverse expression is a proposed removal kernel, not a claim that a non-nested Higgs chain contributes to the original localization sum. Since

\[
N_{\lambda\mu}(t)=(-1)^{|\lambda|+|\mu|}N_{\mu\lambda}(-t),
\]

and every \(D\) is even, direct substitution gives

\[
\boxed{
D_\lambda(ru)K_{ab}(\lambda,\mu;u)
=-D_\mu(ru)K_{ba}(\mu,\lambda;-u).
}
\tag{13}
\]

Let \(Q=q^r\), and let \(\ell=|\mu|-|\lambda|\). Reindexing a removal sum therefore introduces exactly \(Q^\ell\). If the removal kernel is defined as \(U_{ba}(\mu,\lambda;u)=-K_{ba}(\mu,\lambda;-u)\), its trace sum satisfies

\[
\sum_\mu Q^{|\mu|}D_\mu(ru)
\sum_{\lambda:\mu/\lambda\text{ ribbon }\ell}U_{ba}(\mu,\lambda;u)
=Q^\ell
\sum_\lambda Q^{|\lambda|}D_\lambda(ru)
\sum_{\mu:\mu/\lambda\text{ ribbon }\ell}K_{ab}(\lambda,\mu;u).
\tag{14}
\]

Thus the difference of the addition and removal diagonal sums has a trace factor \(1-Q^\ell\). A useful next step would evaluate that diagonal difference as an operator observable whose NO trace is controlled. Equation (14) alone does not evaluate it or show that its proper rational part vanishes.

## One-box profile observable

The diagonal difference is not given solely by the ordinary-hook logarithmic derivative. This can be stated without ambiguity using the cutoff-independent Maya profile

\[
Y_\lambda(z)=(z-L-1)
\prod_{y\in S_{\lambda,L}}\frac{z+y}{z-1+y}.
\]

For a one-box addition at the particle \(p\), the endpoint function (9) is simply \(A(t)=Y_\lambda(t-p)\), and \(-p\) is a zero of \(Y_\lambda\). For generic \(u\), write \(c_k(u)=1-1/(k^2u^2)\). The entire addition diagonal is

\[
\mathcal A_\lambda(u)=c_b(u)
\sum_{z:\,Y_\lambda(z)=0}
\operatorname{Res}_z
\frac{Y_\lambda(z-bu)Y_\lambda(z+ru)}
{Y_\lambda(z)Y_\lambda(z+au)}.
\tag{15}
\]

The removal diagonal in (14) is

\[
\mathcal U_\lambda(u)=-c_a(u)
\sum_{z:\,Y_\lambda\text{ has a pole at }z}
\operatorname{Res}_z
\frac{Y_\lambda(z)Y_\lambda(z-bu)}
{Y_\lambda(z+au)Y_\lambda(z-ru)}.
\tag{16}
\]

These are identities of rational functions, extended from generic \(u\). To derive (16), if \(\lambda=\nu+\square\) and the old occupied particle of \(\nu\) is \(p\), then

\[
Y_\lambda(z)=Y_\nu(z)\left(1-\frac1{(z+p)^2}\right),
\qquad
\operatorname{Res}_{z=-p}Y_\lambda(z)=-A'(0).
\]

The hook ratio obeys

\[
\frac{D_\lambda(t)}{D_\nu(t)}
=\left(1-\frac1{t^2}\right)
\frac{A(t)A(-t)}{A'(0)^2}.
\]

Substitute this into the detailed-balance removal kernel; the factors at \(bu\) and \(ru\) cancel, leaving (16).

For \((a,b,r)=(2,1,3)\), let \(C_\lambda=\mathcal A_\lambda-\mathcal U_\lambda\) and \(C_\varnothing=-3(u^2-1)/(2u)\). At \(\lambda=(1)\), the correction happens to be

\[
C_{(1)}-C_\varnothing
=\frac{27u}{4(9u^2-1)}
=\frac38\partial_u\log D_{(1)}(3u).
\]

This equality does not extend to all backgrounds. Put

\[
E_\lambda=C_\lambda-C_\varnothing
-\frac38\partial_u\log D_\lambda(3u).
\]

Exact substitution of \(\lambda=(2)\) into the kernels gives

\[
E_{(2)}(u)=
\frac{9u(360u^4-114u^3-582u^2-101u+202)}
{4(u-2)(4u^2-9)(9u^2-4)(9u^2-1)},
\qquad
E_{(1,1)}(u)=-E_{(2)}(-u).
\]

The partitions \((2)\) and \((1,1)\) have the same ordinary hook multiset, but their corrections differ. The additional observable therefore retains oriented Maya-profile information. Even transposition symmetry does not remove the entire issue: for the self-transpose partition \((2,1)\), exact calculation gives

\[
\operatorname{Res}_{u=2}E_{(2,1)}(u)=-\frac{1053}{2450},
\]

while \(D_{(2,1)}(3u)=(1-u^2)(1-9u^2)^2\) is nonzero at \(u=2\). These expressions were obtained by exact symbolic arithmetic from the displayed kernels, using `uv run --with sympy python`.

The required extra trace observable is thus concretely specified by (15)–(16). Averaging only \(\partial_u\log D_\lambda(3u)\) via \(\partial_u\log Z_0\) omits a nonzero profile-dependent contribution. This does not affect the all-background polynomial-part cancellation or the balance identities proved above.
