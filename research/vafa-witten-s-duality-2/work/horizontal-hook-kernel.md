# Horizontal hook insertion

Date: 2026-11-15. Status: exact arbitrary-background hook kernel, awaiting independent review. The content-deformed background trace and its required nonequivariant finite parts are not evaluated here.

## Result

At the self-dual point, inserting a hook in the previously empty color is a finite product of the other partition's transition profile. Its physical adjoint ratio separates into an arm-endpoint factor and a leg-endpoint factor. Thus the background insertion preserves a two-sequence convolution structure in the hook arm and leg; it does not create an additional interaction between their lengths.

Use the relative-hook convention

\[
N_{\mu\lambda}(t)
=\prod_{\square\in\mu}(t-h_{\mu\lambda}(\square))
\prod_{\square\in\lambda}(t+h_{\lambda\mu}(\square)),
\quad h_{\mu\lambda}=A_\mu+\ell_\lambda+1.
\]

Let $\lambda=(A+1,1^L)$, where $A,L\ge0$, and write $n=A+L+1$. The other partition $\mu$ is arbitrary. With integer Maya positions $y_i=\mu_i-i$, define the finite rational characteristic ratio

\[
\mathcal R_\mu(w)=\prod_{i\ge1}\frac{w-y_i}{w+i}.
\tag{1}
\]

Only rows with $\mu_i\ne0$ contribute. Define the intrinsic profile

\[
\mathcal Y_\mu(x)
=x\frac{\mathcal R_\mu(x-1)}{\mathcal R_\mu(x)},
\qquad \mathcal Y_\varnothing(x)=x.
\tag{2}
\]

Then the exact hook Ext ratio is

\[
\boxed{
B_{\mu;A,L}(t):=
\frac{N_{\mu,(A+1,1^L)}(t)}{N_{\mu,\varnothing}(t)}
=(t-L)_n\frac{\mathcal R_\mu(t-L-1)}{\mathcal R_\mu(t+A)}
=\prod_{r=-L}^{A}\mathcal Y_\mu(t+r).
}
\tag{3}
\]

Here $(x)_n=x(x+1)\cdots(x+n-1)$. In particular the exact vacuum-hook factor is $B_{\varnothing;A,L}(t)=(t-L)_n$.

## Maya derivation and profile convention

Choose $K\ge\max(\operatorname{length}(\mu),L+1)$. The hook changes the vacuum Maya set by the single move $p=-L-1\longmapsto v=A$, of length $n$. Canceling the finite relative-hook products when this move is made in the second argument of $N$ gives

\[
B_{\mu;A,L}(t)
=(t+K-L)_n\prod_{i=1}^K
\frac{t-L-1-y_i}{t+A-y_i}.
\tag{4}
\]

For example, this follows by applying the finite-Maya Ext formula to the second-argument move: the gamma quotient is

\[
(-1)^n\frac{\Gamma(-t-p-K)}{\Gamma(-t-v-K)}=(t+K-L)_n,
\]

and its interaction with the unchanged first Maya set is the product in (4). The gamma quotient has integer shift $n$, so this is just a finite-product calculation.

With $y_i=-i$, equation (4) telescopes to $(t-L)_n$. Dividing (4) by that vacuum expression gives the characteristic-ratio factor in (3). Multiplying (2) over $x=t-L,\ldots,t+A$ telescopes the same ratio and proves the final equality in (3).

To compare with the profile used in the earlier ribbon notation, define

\[
Y_\mu(z)=(z-K-1)\prod_{i=1}^K\frac{z+y_i}{z-1+y_i},
\qquad P_{n,\mu}(z)=\prod_{j=0}^{n-1}Y_\mu(z-j).
\]

Then $\mathcal Y_\mu(x)=-Y_\mu(1-x)$, and (3) becomes

\[
\boxed{B_{\mu;A,L}(t)=(-1)^nP_{n,\mu}(L+1-t).}
\tag{5}
\]

This fixes both the spectral reflection and the overall sign. The signs cancel in the physical three-mass ratio below.

## Physical cross factor

Put $t=\sigma/h$ and $u=M/h$ at the mass slice of [the horizontal regularity note](horizontal-regularity.md). The relative cross-color insertion is

\[
\boxed{
\Phi_{\mu;A,L}(t,u)
=\frac{B_{\mu;A,L}(t-u)B_{\mu;A,L}(t+u)}{B_{\mu;A,L}(t)^2}
=\frac{P_{n,\mu}(L+1-t+u)P_{n,\mu}(L+1-t-u)}
{P_{n,\mu}(L+1-t)^2}.
}
\tag{6}
\]

It is the quotient of the full cross factor with second partition $\lambda$ by the full cross factor with second partition empty. Its exact vacuum part is

\[
\Phi_{\varnothing;A,L}(t,u)
=\frac{(t-L-u)_n(t-L+u)_n}{(t-L)_n^2}
=\prod_{r=-L}^{A}\left(1-\frac{u^2}{(t+r)^2}\right).
\tag{7}
\]

Set $r_-=t-L-1$ and $r_+=t+A$. The remaining background factor is

\[
\boxed{
\frac{\Phi_{\mu;A,L}}{\Phi_{\varnothing;A,L}}
=\frac{\mathcal R_\mu(r_--u)\mathcal R_\mu(r_-+u)\mathcal R_\mu(r_+)^2}
{\mathcal R_\mu(r_-)^2\mathcal R_\mu(r_+-u)\mathcal R_\mu(r_++u)}.
}
\tag{8}
\]

In occupation language, this is $\prod_i f(y_i)/f(-i)$ with

\[
f(k)=\frac{(r_--u-k)(r_-+u-k)(r_+-k)^2}
{(r_--k)^2(r_+-u-k)(r_++u-k)}.
\tag{9}
\]

The first two power sums of the numerator and denominator shifts agree, so $f(k)-1=O(k^{-3})$ on the vacuum tail. This is an exact diagonal fermion insertion into the content-deformed background trace. It does not replace that trace by the undeformed oscillator-Gaussian NO measure.

## Endpoint separation

The full insertion in (6), including its vacuum factor, separates into the two hook endpoints. Define meromorphic auxiliaries

\[
\mathcal F_\mu(w)=\frac{\Gamma(w+1)}{\mathcal R_\mu(w)},\qquad
\mathcal H_\mu(w;u)
=\frac{\mathcal F_\mu(w-u)\mathcal F_\mu(w+u)}{\mathcal F_\mu(w)^2}.
\]

Only finite integer-shift ratios enter the following identities:

\[
\boxed{
B_{\mu;A,L}(t)=\frac{\mathcal F_\mu(t+A)}{\mathcal F_\mu(t-L-1)},\qquad
\Phi_{\mu;A,L}(t,u)
=\frac{\mathcal H_\mu(t+A;u)}{\mathcal H_\mu(t-L-1;u)}.
}
\tag{10}
\]

Equivalently, the vacuum part separates explicitly as

\[
\begin{aligned}
\Phi_{\varnothing;A,L}
={}&\left(1-\frac{u^2}{t^2}\right)
\frac{(1+t-u)_A(1+t+u)_A}{(1+t)_A^2}\\
&\times\frac{(1-t-u)_L(1-t+u)_L}{(1-t)_L^2}.
\end{aligned}
\tag{11}
\]

Thus the arm factor depends only on $A$, and the leg factor only on $L$. The same is true of the background factor (8). Any coupling through $n=A+L+1$ in the released-hook scalar remains the original coupling; no further such coupling is introduced by the cross Ext factor.

## Released-hook weight

For completeness, at $x=h,z=-h$ the derivative of the forbidden-color fundamental factor is

\[
\left.\partial_\delta\prod_{(i,j)\in\lambda}\bigl(\delta+h(i-j)\bigr)\right|_0
=(-1)^A h^{n-1}A!L!.
\]

The hook-length multiset is $\{n\}\sqcup\{1,\ldots,A\}\sqcup\{1,\ldots,L\}$. Including its self-color NO factor therefore gives the exact scalar

\[
s_{A,L}(h,u)
=(-1)^A h^{n-1}\left(1-\frac{u^2}{n^2}\right)
\frac{(1-u)_A(1+u)_A}{A!}
\frac{(1-u)_L(1+u)_L}{L!}.
\tag{12}
\]

Let $\mathcal B_\mu(\sigma,h,M)$ denote the content-deformed one-color weight in equation (14) of the horizontal regularity note. The released-hook part of the first normal derivative is exactly

\[
\sum_\mu q^{|\mu|}\mathcal B_\mu(\sigma,h,M)
\sum_{A,L\ge0}q^{A+L+1}s_{A,L}(h,u)\Phi_{\mu;A,L}(t,u).
\tag{13}
\]

This formula retains every unrestricted background and every hook size. It describes the released-hook part only: at fixed $\sigma=m+a$, varying $\delta=m-a$ also changes the framing separation, so the empty-color background and the second derivative have their own framing terms.

Those further derivatives can use (6) directly. For example, the relative cross insertion has

\[
\partial_t\log\Phi_{\mu;A,L}
=\sum_{r=-L}^{A}
\left[
\frac{\mathcal Y'_\mu(t-u+r)}{\mathcal Y_\mu(t-u+r)}
+\frac{\mathcal Y'_\mu(t+u+r)}{\mathcal Y_\mu(t+u+r)}
-2\frac{\mathcal Y'_\mu(t+r)}{\mathcal Y_\mu(t+r)}
\right].
\tag{14}
\]

The fundamental second derivative alone multiplies its first derivative by $2(H_L-H_A)/h$, with $H_j=\sum_{r=1}^j1/r$. It must be assembled with the framing derivative described in [the matter-response target](horizontal-matter-target.md). No convergence or period evaluation for that assembled deformed trace is inferred solely from the finite-product identities above.

## Frobenius extension

The same calculation also handles the two-Frobenius-pair support of the horizontal two-jet. For any partition $\lambda$ with Frobenius coordinates $(A_i\mid L_i)_{i=1}^d$, its Maya set is obtained from the vacuum by removing $-L_i-1$ and inserting $A_i$. The dependence of the finite-Maya Ext formula on the second Maya set is multiplicative over these changes. Hence

\[
\boxed{
\frac{N_{\mu\lambda}(t)}{N_{\mu,\varnothing}(t)}
=\prod_{i=1}^d B_{\mu;A_i,L_i}(t)
=\prod_{(i,j)\in\lambda}\mathcal Y_\mu(t+j-i).
}
\tag{15}
\]

The second equality uses the disjoint principal-hook decomposition of the diagram: its $i$th principal hook has contents $-L_i,\ldots,A_i$. Therefore the relative physical cross insertion is exactly $\prod_{i=1}^d\Phi_{\mu;A_i,L_i}(t,u)$. In particular, at Durfee length two this cross factor adds no interaction between the two Frobenius pairs. Their self-color hook factor, fundamental scalar, and connected subtraction still have to be included; equation (15) concerns only the exact cross Ext factor.
