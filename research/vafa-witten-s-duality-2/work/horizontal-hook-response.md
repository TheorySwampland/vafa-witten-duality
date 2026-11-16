# Horizontal hook response

Date: 2026-11-15. Status: exact all-background first normal derivative, an all-hook generating operator, analytic fixed-background Laurent jets, and a formal evaluation of the full leading normal response in terms of the actual classical background profile, awaiting independent review. That profile and the final horizontal residue are not evaluated here.

## Fixed-framing normal derivative

Use the physical adjoint mass $M$, with $M=1$ for the actual total-Chern horizontal integrand. Put

\[
x=h,\quad z=-h,\quad A=2a,\quad \delta=m-a,\quad
t=A/h,\quad u=M/h.
\]

The primary derivative in this note holds $a$ fixed, so the second color's fundamental mass is $m+a=A+\delta$. Let $\lambda$ be the first color and $\mu$ the second. Write $c=i-j$ for the source's fundamental content, and define

\[
N_{\mu\lambda}(v)=\prod_{\mu}(v-h_{\mu\lambda})
\prod_{\lambda}(v+h_{\lambda\mu}),\qquad
D_\nu(u)=\prod_{H\in H(\nu)}(1-u^2/H^2).
\]

The full self-dual weight is exactly

\[
\begin{aligned}
W_{\lambda\mu}(\delta)
={}&D_\lambda(u)D_\mu(u)
\frac{N_{\mu\lambda}(t-u)N_{\mu\lambda}(t+u)}{N_{\mu\lambda}(t)^2}\\
&\times\prod_{\square\in\lambda}(\delta+hc(\square))
\prod_{\square\in\mu}(A+\delta+hc(\square)).
\end{aligned}
\tag{1}
\]

At $\delta=0$ the first color is empty. Its remaining weight and partition sum are

\[
B_\mu=D_\mu(u)\prod_{\square\in\mu}
\frac{(A+hc(\square))^2-M^2}{A+hc(\square)},
\qquad Z_{\rm base}=\sum_\mu q^{|\mu|}B_\mu.
\tag{2}
\]

This is the content-deformed NO measure of [the horizontal regularity note](horizontal-regularity.md). It is not replaced by the undeformed NO measure.

Only hooks survive when the first color is nonempty and one differentiates once. Write

\[
\lambda=(a_0+1,1^l),\qquad n=a_0+l+1.
\]

Its fundamental derivative is $h^{n-1}(-1)^{a_0}a_0!l!$. For the empty first color, differentiating the second fundamental factor gives

\[
\mathcal B_\mu=\sum_{\square\in\mu}\frac1{A+hc(\square)}.
\tag{3}
\]

Thus the complete fixed-$a$ normal derivative, including the baseline term, is

\[
\boxed{
\left.\partial_\delta\log Z(h,-h;a,a+\delta,M;q)\right|_0
=\frac1{Z_{\rm base}}\sum_\mu q^{|\mu|}B_\mu
\bigl(\mathcal B_\mu+\mathcal K_\mu(q)\bigr),
}
\tag{4}
\]

where the exact all-hook insertion $\mathcal K_\mu$ is given below. Formula (4) is coefficientwise formal. No ordinary fixed-$h$ convergence is asserted.

## Relative hook profile

Let $\mathcal Y_\mu(v)$ be the intrinsic centered transition profile, with vacuum $\mathcal Y_\varnothing(v)=v$. Its zeros have ordinary contents $j-i$, opposite to the fundamental convention $c=i-j$. The relative Ext identity proved in [the hook-kernel note](horizontal-hook-kernel.md) is

\[
\boxed{
\frac{N_{\mu,(a_0+1,1^l)}(v)}{N_{\mu,\varnothing}(v)}
=\prod_{k=-l}^{a_0}\mathcal Y_\mu(v+k).
}
\tag{5}
\]

Set

\[
\mathcal R_\mu(v;u)
=\frac{\mathcal Y_\mu(v-u)\mathcal Y_\mu(v+u)}{\mathcal Y_\mu(v)^2},
\qquad
c_j(u)=\frac{(1-u)_j(1+u)_j}{j!}.
\]

Combining (1) and (5) gives the hook contribution relative to $B_\mu$:

\[
\boxed{
\mathcal K_\mu(q)
=\sum_{a_0,l\ge0}q^nh^{n-1}(-1)^{a_0}
\left(1-\frac{u^2}{n^2}\right)c_{a_0}(u)c_l(u)
\prod_{k=-l}^{a_0}\mathcal R_\mu(t+k;u).
}
\tag{6}
\]

Every background partition and every hook size occur. The factorial factor from the fundamental derivative has already been combined with the ordinary hook lengths: $H_\lambda=n\,a_0!l!$ and
$D_\lambda=(1-u^2/n^2)\prod_{j\le a_0}(1-u^2/j^2)\prod_{j\le l}(1-u^2/j^2)$.

The same kernel note proves the arbitrary-Frobenius extension of (5). Thus a two-pair first-color partition contributes the product of its two cross-color hook insertions; its additional interaction comes from its self-color and fundamental factors, not a missing cross-color term.

## All-hook generating operator

Put $z=qh$ and $\Theta=z\partial_z$. Define two formal endpoint series

\[
\mathcal H_+(z;t,u,\mu)
=\sum_{j\ge0}c_j(u)(-z)^j
\prod_{k=1}^j\mathcal R_\mu(t+k;u),
\]

\[
\mathcal H_-(z;t,u,\mu)
=\sum_{j\ge0}c_j(u)z^j
\prod_{k=1}^j\mathcal R_\mu(t-k;u).
\]

Then (6) is the exact single generating-operator identity

\[
\boxed{
\mathcal K_\mu(q)
=q\mathcal R_\mu(t;u)
\left[1-u^2(\Theta+1)^{-2}\right]
\bigl(\mathcal H_+\mathcal H_-\bigr)(qh).
}
\tag{7}
\]

The inverse Euler operator multiplies $z^j$ by $(j+1)^{-2}$. Equivalently it is the coefficientwise integral $\int_0^1(-\log s)f(sz)\,ds$. Thus (7) sums the entire hook family and keeps its two endpoint dependences separate.

For any fixed $\mu$, $\mathcal Y_\mu$ is rational, so each endpoint series is a generalized hypergeometric series. For example, the vacuum has

\[
\mathcal H_+
={}_4F_2\left(\begin{matrix}1-u,1+u,t+1-u,t+1+u\\t+1,t+1\end{matrix};-z\right),
\]

\[
\mathcal H_-
={}_4F_2\left(\begin{matrix}1-u,1+u,1-t-u,1-t+u\\1-t,1-t\end{matrix};z\right).
\tag{8}
\]

For a general profile, each addable or removable corner contributes the corresponding balanced pair of Pochhammer parameters to (8). These are formal hypergeometric series of type $p=q+2$; their appearance is not a fixed-equivariant-parameter convergence claim.

## Occupation observable and exact background insertion

Define the physical Maya ratio and its mass combination by

\[
P_\mu(v;h)=\prod_{i\ge1}\frac{v+h(i-\mu_i)}{v+hi},\qquad
C_\mu(v;h)=\frac{P_\mu(v;h)^2}
{P_\mu(v-M;h)P_\mu(v+M;h)}.
\tag{9}
\]

The product is finite after vacuum cancellation. The entire background dependence of a hook's cross insertion, relative to the vacuum cross factor, is

\[
\boxed{
\frac{C_\mu(A+ha_0;h)}{C_\mu(A-h(l+1);h)}.
}
\tag{10}
\]

Equivalently, it is a rational multiplicative occupation observable
$\prod_i f(\mu_i-i)/f(-i)$ with $f(k)-1=O(k^{-3})$; its explicit six-factor form is in the hook-kernel note. It can be inserted in the actual content-deformed free-fermion trace from (2). This is an exact operator insertion and does not require identifying that state with the Gaussian oscillator state of the adjoint-only model.

There is a useful alternate form of (7). Let $F_h(q)$ be the first vacuum series in (8) evaluated at $z=qh$, and write $\vartheta=q\partial_q$. Then $\mathcal H_-^{\varnothing}=F_{-h}(q)$, and

\[
\boxed{
\begin{aligned}
\mathcal K_\mu(q)=q\left(1-\frac{M^2}{A^2}\right)
\left[1-\frac{M^2}{h^2(\vartheta+1)^2}\right]
\Big\{&\big[C_\mu(A+h\vartheta;h)F_h\big]\\
&\times\big[C_\mu(A-h(\vartheta+1);h)^{-1}F_{-h}\big]\Big\}.
\end{aligned}
}
\tag{11}
\]

The Euler operators inside each square bracket act on that factor before multiplication. The outer inverse Euler operator acts on the product. This convention is essential. Formula (11) follows directly by applying (10) to the arm and leg coefficients of (8).

## Analytic Laurent jets at fixed background

For generic masses with $A(A^2-M^2)\ne0$, the opposite-sign hypergeometric factors in (11) have canceling principal WKB actions. Indeed $F_h(0)=1$ and its exact differential equation is

\[
\boxed{
\left[h\vartheta(h\vartheta+A)^2
+q\big((h\vartheta+h)^2-M^2\big)
\big((h\vartheta+h+A)^2-M^2\big)\right]F_h=0.
}
\tag{12}
\]

Its principal momentum is the cusp root

\[
\boxed{
\xi(\xi+A)^2+q(\xi^2-M^2)((\xi+A)^2-M^2)=0,
\qquad \xi(0)=0.
}
\tag{13}
\]

The derivative with respect to $\xi$ at the cusp is $A^2$, so $\xi$ is holomorphic for small $q$. The formal transport equations determine analytic functions $S_j(q)$ with

\[
F_h=\exp\bigl(h^{-1}S_0+S_1+hS_2+\cdots\bigr),
\qquad \vartheta S_0=\xi.
\]

Their denominators remain nonzero near the cusp, and their integration constants are fixed by $F_h(0)=1$. Replacing $h$ by $-h$ cancels the actions in the product. For fixed $\mu$, conjugating either finite rational Euler operator in (11) by the corresponding exponential has analytic formal $h$ jets; its leading denominators are among $A+\xi$ and $A+\xi\pm M$, which are also nonzero near the cusp.

Consequently, for each fixed background $\mu$, $\mathcal K_\mu$ has a formal $h$ expansion with pole order at most two, and each fixed Laurent coefficient is a holomorphic function of $q$ near zero. The common disk can be chosen independently of $\mu$ and the fixed jet index. More precisely, [the hook-scalar note](horizontal-hook-scalar.md) proves

\[
\boxed{
|[q^n h^j]\mathcal K_\mu|
\le C_j(1+|\mu|)^{j+2}\rho^{-n},\qquad j\ge-2.
}
\tag{13a}
\]

The partition dependence comes from finitely many Maya moments at each jet order. Their total degree is bounded by that order, while the WKB transport denominators depend only on the masses and the common algebraic branch (13).

This is a bound for the required type of equivariant jet, not ordinary convergence at fixed $h$. It also does not exchange the Laurent expansion with the unrestricted background sum in (4): that measure itself has a nontrivial large-mass limit and can promote arbitrarily deep fixed-background terms. Its classical factorization and spectral analysis are a separate task.

## All-background classical normal response

The formal classical-factorization theorem in [the horizontal spectral-operator note](horizontal-spectral-operator.md), equations (13)–(14), now permits the entire leading hook response to be averaged. A spectral convention must first be fixed: that note's profile uses contents $h(i-j)$, whereas the intrinsic profile in (5) uses $h(j-i)$. In this section define

\[
Y_h^{\rm cross}(v)=h\mathcal Y_\mu(v/h)
=-Y_h^{\rm source}(-v),\qquad
\mathcal Y(v;Q)=\lim_{h\to0}^{\rm formal}Y_h^{\rm cross}(v).
\tag{16}
\]

The limit and all products below are in the normalized content-deformed background measure with instanton variable $Q$. No transposition symmetry of that measure is assumed. Its factorization theorem applies to (16) by spectral reflection and also to every fixed spectral derivative.

Keep an independent variable $w$ for the released-hook size, and put

\[
\mathcal R(v;Q)=
\frac{\mathcal Y(v-M;Q)\mathcal Y(v+M;Q)}{\mathcal Y(v;Q)^2},
\qquad B(\xi;Q)=(\xi^2-M^2)\mathcal R(A+\xi;Q).
\]

There is a unique formal cusp root

\[
\boxed{\xi(w;Q)+wB(\xi(w;Q);Q)=0,\qquad \xi(0;Q)=0.}
\tag{17}
\]

Then the complete leading released-hook response is the single classical period

\[
\boxed{
\lim_{h\to0}^{\rm formal}h^2
\langle\mathcal K_\mu(w)\rangle_{{\rm base},Q}
=-\int_0^w\xi(v;Q)\,\frac{dv}{v}.
}
\tag{18}
\]

To prove this, temporarily freeze the background rational profile and use an independent small parameter in the two hook endpoint chains. Their exact recurrence is the rational-operator equation

\[
\bigl[h\vartheta+wB(h\vartheta+h)\bigr]F_h=0,
\qquad \vartheta=w\partial_w,
\]

and the leg chain has the opposite parameter. The same WKB calculation as above gives the principal equation (17). If $\Delta=1+wB'(\xi)$, the first transport equation is

\[
\Delta\,\vartheta S_1+wB'(\xi)
+\frac w2B''(\xi)\vartheta\xi=0,
\qquad \vartheta\xi=\frac\xi\Delta.
\]

Its normalized solution satisfies the exact leading-amplitude identity

\[
\boxed{e^{2S_1}=\frac{B(\xi)}{B(0)\Delta}.}
\tag{19}
\]

In the leading $h^{-2}$ coefficient of (7), $B(0)=-M^2\mathcal R(A)$ cancels the prefactor. Since $B(\xi)=-\xi/w$, the inverse Euler operator gives

\[
-M^2w\mathcal R(A)(\vartheta+1)^{-2}
\frac{B(\xi)}{B(0)\Delta}
=-\vartheta^{-1}\xi.
\]

This proves (18) for a frozen profile. At each fixed coefficient of $w$, its transport expressions involve only finitely many profile values, inverses and spectral derivatives. The geometric probe estimate bounds these products at order $h^0$ and makes their leading means factorize. Positive transport powers therefore do not contribute to the displayed limit, and the frozen profile is replaced by (16). This justifies the unrestricted formal background average in (18); it is stronger than taking fixed-background jets term by term.

Let $F_0$ be normalized by $xz\log Z=F_0+O(x,z)$, and define the fixed-framing normal prepotential derivative

\[
g(a,M;q)=\left.\partial_mF_0(a,m,M;q)\right|_{m=a}.
\]

On the self-dual line $F_0=-\lim h^2\log Z$. The baseline insertion (3) has

\[
\lim h^2\langle\mathcal B_\mu\rangle
=-\int_A^\infty\log\frac{\mathcal Y(v;Q)}v\,dv.
\]

Indeed, differentiating its probe variable gives the leading central finite difference $\log(\mathcal Y(v)/v)$, and the insertion vanishes at infinite probe mass. The integral is interpreted as a formal inverse-mass primitive. Combining this with (18) yields the full all-background identity

\[
\boxed{
g(a,M;q)
=\left.left[
\int_A^\infty\log\frac{\mathcal Y(v;Q)}v\,dv
+\int_0^w\xi(v;Q)\frac{dv}{v}
\right]\right|_{A=2a,\;w=Q=q}.
}
\tag{20}
\]

The background profile depends on the fixed parameters $A,M,Q$ throughout the first integral; its integration variable is a separate probe. Likewise the second integral varies the released-hook variable while keeping $Q$ fixed. Only afterward are $w$ and $Q$ set equal. Equation (20) evaluates the first normal response in terms of the actual background spectral profile and its marked algebraic root (17); it does not assert that this unknown profile is the adjoint-only theta profile or that the resulting full series is analytically convergent.

## Coordinate conversion and framing variation

For comparison, hold $\sigma=m+a$ fixed and vary $\delta=m-a$. Then $2a=\sigma-\delta$, and the adjoint cross parameter is $(\sigma-\delta)/h$. The empty-first-color term has insertion

\[
\widetilde{\mathcal B}_\mu
=-\sum_{\square\in\mu}\left[
\frac1{A+hc-M}+\frac1{A+hc+M}-\frac2{A+hc}\right].
\tag{21}
\]

The released-hook term (6) is unchanged at first order: its fundamental factor already has one zero, so differentiating the framing-dependent factor contributes only at second order. Thus the fixed-$\sigma$ first response is (4) with $\mathcal B$ replaced by $\widetilde{\mathcal B}$.

The coordinate conversion is exact:

\[
\mathcal B_\mu-\widetilde{\mathcal B}_\mu
=\partial_A\log B_\mu,
\qquad
\left.\partial_\delta\right|_a
=\left.\partial_\delta\right|_\sigma+\left.\partial_\sigma\right|_\delta.
\tag{22}
\]

This retains the framing contribution explicitly and prevents mixing the two normal derivatives. The fixed-$a$ formula (4) is the direction used for the reduced horizontal target $g=F_{0,m}$, whose classical reduction is (20), and the subsequent combination $F_{0,mm}+2H_m$. The background spectral profile, that second combined response, and the final Mochizuki residue remain to be evaluated.
