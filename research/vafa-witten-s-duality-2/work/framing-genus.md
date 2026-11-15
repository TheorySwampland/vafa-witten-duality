# A finite polynomial behind every framing

Date: 2026-11-15. Status: an exact refined framing reduction, a general negative-dimension vanishing criterion, and a completed minimal-charge evaluation; awaiting independent review. This does not prove the remaining all-charge horizontal vanishing.

The new criterion gives an explicit polar cutoff for every trivial-determinant charge on $E(n)$, $n\ge3$, at prime rank. It also proves vanishing of the minimal-positive-charge horizontal contribution, using the already completed rank-two $E(3)$ calculation in its unique borderline case. At charge four on rank-two $E(3)$, the same argument instead leaves an explicit five-parameter polynomial and explains why a large-framing limit does not finish the problem.

## Result

Work at rank two on the sectioned $E(3)$ of the current unit, with determinant zero and second Chern class $N$ even. Put

$$
d=4N-9.
$$

There is an intrinsic polynomial $A_N(y)\in\mathbb Z[y]$ such that, for every sufficiently large Joyce–Song framing $L=H^k$ with dimension $\lambda=\chi(E\otimes L)$, the proper horizontal pair space satisfies

$$
\boxed{
\chi_{-y}^{\mathrm{vir}}(P_L^0)
=\frac{1-y^\lambda}{1-y^2}\,A_N(y).
}
\tag{1}
$$

Here one can work at a fixed fiber-suitable polarization $H=B+\beta F$ and take $L=H^k$ for all sufficiently large $k$. The polynomial has

$$
\boxed{
\deg A_N\le d+1=4N-8,
\qquad A_N(y)=y^{d+1}A_N(y^{-1}).
}
\tag{2}
$$

For $d+1<0$ it is zero. The normalized refined horizontal coefficient and its unrefined specialization are

$$
\boxed{
H_N(y)=y^{-d/2}\frac{A_N(y)}{1+y},
\qquad
h_N=[q^{N-3}]I_0=\frac{A_N(1)}2\in\tfrac12\mathbb Z.
}
\tag{3}
$$

Thus all sufficiently large framings encode one finite integral polynomial. Framing independence leaves its value at $y=1$ undetermined. In particular, taking the framing dimension to infinity does not suppress the possible higher-relative-Chern correction in [the surface-class comparison](horizontal-comparison.md).

## Refined branch independence

Use the unsigned symmetric quantum integer

$$
\langle\lambda\rangle_y
=y^{-(\lambda-1)/2}\frac{1-y^\lambda}{1-y}.
$$

The refined total VW pair identity is established in the supplied [Liu source](../input/arxiv-2309.03673v3/source/VW-invars.tex), Theorem `thm:VW-invars`, and in the [operational KLT theorem](source/klt-2512.23012v1/introduction.tex), equation `eq:VW-sst-invariants-pg-positive`. Their quantum integer includes the additional sign $(-1)^{\lambda-1}$.

At prime rank only the horizontal and vertical branches contribute. The exact refined vertical framing statement is [Laarakker, *Vertical Vafa–Witten invariants*, arXiv:1906.01264v1, §1.4 and Theorem A, page 3](https://arxiv.org/pdf/1906.01264v1). It defines the vertical fixed-locus pair contribution as $(-1)^{\lambda-1}\langle\lambda\rangle_y\mathrm{VW}^{\mathrm{vert}}_\alpha(y)$ for every sufficiently large framing and proves that the resulting rational function is well-defined, including strictly semistable charges. Its refined proof is §9, pages 20–21. This is also the framing-independent refined vertical series in Theorem `thm:Laarakker` and the following semistable remark of the supplied [Arbesfeld–Kool–Laarakker source](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex).

Subtracting that contribution from the refined total one-term pair formula gives framing independence of the refined horizontal coefficient. This uses the refined statements on both sides; unrefined framing independence alone would not suffice. It also avoids separating the fixed substacks of an Artin stack by a naive choice of linearization.

The horizontal pair virtual dimension is

$$
D=d+\lambda-1.
$$

Its refined fixed-locus contribution is $(-1)^D y^{-D/2}\chi_{-y}^{\mathrm{vir}}(P_L^0)$. The signed quantum integer in the pair normalization and the flux-sector sign $(-1)^d$ cancel, exactly as in the unrefined derivation. Consequently

$$
H_N(y)
=\frac{y^{-D/2}\chi_{-y}^{\mathrm{vir}}(P_L^0)}
{\langle\lambda\rangle_y}
=y^{-d/2}\frac{\chi_{-y}^{\mathrm{vir}}(P_L^0)}{S_\lambda(y)},
\qquad
S_\lambda(y)=1+y+\cdots+y^{\lambda-1}.
\tag{4}
$$

The quantity $H_N$ is independent of the large framing. It specializes to $e^{\mathrm{vir}}(P_L^0)/\lambda=h_N$ at $y=1$.

## Polynomiality of the virtual genus

For a proper scheme $P$ with a perfect obstruction theory of virtual dimension $D\ge0$, write $T^{\mathrm{vir}}$ for its virtual tangent class. Virtual Riemann–Roch gives

$$
\chi_{-y}^{\mathrm{vir}}(P)
=\int_{[P]^{\mathrm{vir}}}
\operatorname{td}(T^{\mathrm{vir}})
\operatorname{ch}\Lambda_{-y}((T^{\mathrm{vir}})^\vee).
\tag{5}
$$

Its multiplicative characteristic factor for a Chern root $x$ is

$$
Q_y(x)=\frac{x(1-ye^{-x})}{1-e^{-x}}
=(1-y)\operatorname{td}(x)+yx.
$$

Set $t=y/(1-y)$. After extracting $(1-y)^D$ from the virtual rank, the normalized characteristic factor is $\operatorname{td}(x)+tx$. In its inverse factors as well as its direct factors, a term of degree $j$ in $t$ has cohomological degree at least $j$. Therefore the component of cohomological degree $D$ is a polynomial in $t$ of degree at most $D$. Multiplication by $(1-y)^D$ shows that (5) is a polynomial in $y$ of degree at most $D$.

Its coefficients are integers. Before applying Riemann–Roch, each coefficient in the formal expansion of $\mathcal O_P^{\mathrm{vir}}\otimes\Lambda_{-y}((T^{\mathrm{vir}})^\vee)$ is a coherent $K$-class with integral Euler characteristic. The degree bound just proved makes this integral series a polynomial.

Virtual Serre duality gives

$$
\chi_{-y}^{\mathrm{vir}}(P)
=y^D\chi_{-y^{-1}}^{\mathrm{vir}}(P).
\tag{6}
$$

Equivalently, the symmetrized genus is invariant under $y\mapsto y^{-1}$, as recorded for this obstruction-theory convention in the supplied AKL source immediately after equation `hor`.

This polynomiality applies after integration over the whole proper pair scheme. It does not assert that an individual $\Lambda_{-y}$ class of a virtual bundle is regular at $y=1$ before integration, nor that the relative factor can be specialized first.

## The common denominator is $1+y$

Write $N=2n$ and take $H=B+\beta F$ with integer $\beta>3$. Then $H^2=2\beta-3=:a$ is odd and $H\cdot K_X=1$. For $L=H^k$,

$$
\lambda_k=2\bigl(\chi(H^k)-n\bigr),
\qquad
\chi(H^k)-n=3-n+\frac{ak^2-k}{2}.
$$

All sufficiently large $k$ are valid framings. Successive differences of the last integer polynomial are

$$
ak+\frac{a-1}{2}.
$$

Since $\gcd(a,(a-1)/2)=1$, the gcd of $\chi(H^k)-n$ over any sufficiently large tail is one. Hence

$$
\gcd_{k\gg0}\lambda_k=2.
\tag{7}
$$

Let

$$
B_N(y)=y^{d/2}H_N(y).
$$

By (4), $S_{\lambda_k}(y)B_N(y)$ is an integral polynomial for every sufficiently large $k$. The polynomials $S_m$ have simple roots, namely the nontrivial $m$th roots of unity, so

$$
\gcd_{k\gg0}S_{\lambda_k}(y)=S_2(y)=1+y.
$$

Thus $A_N(y):=(1+y)B_N(y)$ is a polynomial over $\mathbb Q$. For any one valid framing,

$$
\chi_{-y}^{\mathrm{vir}}(P_L^0)
=\frac{S_\lambda(y)}{1+y}A_N(y).
$$

The first factor is monic with integral coefficients. Polynomial division therefore makes $A_N$ integral. Comparing the degree with $D=d+\lambda-1$ yields $\deg A_N\le d+1$. Applying (6), and using that $S_\lambda/(1+y)$ is palindromic of degree $\lambda-2$, gives (2). This proves (1)–(3).

Refined full VW polarization invariance, followed by subtraction of the independently invariant vertical branch, transports the normalized coefficient to the original polarization of the task. The auxiliary polarization above is used only to exhibit the gcd in (7).

## General prime-rank vanishing criterion

The polynomial argument does not depend on rank two. Let $\alpha$ be any fixed charge of prime rank on a surface satisfying the task's $p_g>0$ and $H_1=0$ hypotheses. Let $d$ be its surface virtual dimension and let

$$
g=\gcd_{k\gg0}\chi(E\otimes H^k)
$$

for a fixed polarization. By refined horizontal framing independence, put $B_\alpha(y)=y^{d/2}H_\alpha(y)$. Every $S_{\lambda_k}B_\alpha$ is an integral polynomial of degree at most $d+\lambda_k-1$. Their common denominator therefore divides $S_g$. Exactly as above, there is an integral polynomial

$$
A_\alpha(y)=S_g(y)B_\alpha(y)
$$

with

$$
\boxed{
\deg A_\alpha\le d+g-1,
\qquad A_\alpha(y)=y^{d+g-1}A_\alpha(y^{-1}),
\qquad h_\alpha=\frac{A_\alpha(1)}g.
}
\tag{8}
$$

Consequently

$$
\boxed{d+g-1<0\quad\Longrightarrow\quad H_\alpha(y)=0.}
\tag{9}
$$

This is a vanishing statement for the full generalized horizontal invariant, including all higher-relative-Chern terms. It does not prove that those terms vanish individually or identify their sum with Joyce's homogeneous class. At composite rank, the subtraction used here would require control of the other possible fixed-locus types, so that extension is not asserted.

## Exact elliptic framing divisor

Let $X=E(n)$ with $n\ge3$, a section $B$, integral fibers and $K_X=(n-2)F$. Fix any rank $r$ and any second Chern class $N$, with trivial determinant. Choose

$$
H=B+(2n-2)F.
$$

This is ample: $H\cdot B=n-2>0$, $H^2=3n-4>0$, and every other irreducible curve has positive intersection because $B$ is effective and the fibers are integral. Riemann–Roch gives

$$
\chi(H^m)=n+\frac{(3n-4)m^2-(n-2)m}{2},
\qquad
\lambda_m=\chi(E\otimes H^m)=r\chi(H^m)-N.
$$

The consecutive differences are

$$
\chi(H^{m+1})-\chi(H^m)=(3n-4)m+(n-1).
$$

Their gcd over any sufficiently large tail is one, since

$$
\gcd(3n-4,n-1)=\gcd(3(n-1)-1,n-1)=1.
$$

It follows that the gcd of the differences $\lambda_{m+1}-\lambda_m$ is $r$. Any common divisor of all sufficiently large $\lambda_m$ therefore divides $r$, and the congruence $\lambda_m\equiv-N\pmod r$ makes it divide $N$ as well. Conversely, $\gcd(r,N)$ divides every $\lambda_m$. Thus the exact framing divisor is

$$
\boxed{g=\gcd_{m\gg0}\lambda_m=\gcd(r,N).}
\tag{10}
$$

At prime rank the general criterion (9) now reads

$$
\boxed{
2rN-(r^2-1)n<1-\gcd(r,N)
\quad\Longrightarrow\quad H_{r,0,N}(y)=0.
}
\tag{11}
$$

In particular, every nondivisible charge with negative virtual dimension vanishes. For charges divisible by $r$, the only negative virtual dimensions not eliminated by this argument lie in the finite strip $1-r\le d<0$. No nonvanishing is asserted within that strip. The refined horizontal invariant at any remaining charge has an integral numerator of degree at most $d+\gcd(r,N)-1$, and its unrefined coefficient belongs to $\gcd(r,N)^{-1}\mathbb Z$.

Equation (10) is arithmetic and does not require primality. The vanishing conclusion uses the prime-rank branch decomposition explained above. Polarization invariance transports the normalized result from this auxiliary polarization to the polarization in the task.

## Minimal positive charge on elliptic surfaces

Take $X=E(n)$ with $n\ge3$, a section $B$, integral fibers, and $K_X=(n-2)F$. At prime rank $r$, consider

$$
\alpha=(r,0,c_2=r),
\qquad d=n-(n-2)r^2.
$$

Equation (10) gives $g=r$ at this charge.

For $r\ge3$ and $n\ge3$,

$$
d+r-1=n+r-1-(n-2)r^2
\le 2+r-r^2=-(r-2)(r+1)<0.
$$

For $r=2$ and $n\ge4$, the same quantity is $9-3n<0$. Equation (9) therefore proves refined horizontal vanishing in all these cases. The sole remaining case is $(r,n)=(2,3)$, for which $d+g-1=0$. Here $A_\alpha$ is constant, and the independently proved [charge-two unrefined vanishing](horizontal-collision.md) says $A_\alpha(1)/2=0$. The constant is therefore zero as well.

Hence

$$
\boxed{
H_{r,0,r}(y)=0
\quad\text{on }E(n),\quad n\ge3,\quad r\text{ prime}.
}
\tag{12}
$$

This numerically completes the minimal-positive-charge horizontal integral left open by the [point-Quot family and Fulton reduction](horizontal-fulton-route.md). That geometric reduction remains valid, but its unevaluated intersection expression must have zero total value in the stated prime-rank cases. The argument does not require an individual evaluation of its upper Fulton components.

The bound is compatible with the K3 exception: for $n=2$ the virtual dimension is $2$, so $d+r-1=r+1>0$, and no vanishing follows. The known nonzero K3 minimal-charge horizontal coefficient is not contradicted.

## What remains at charge four

For $N=4$, one has $d=7$. All framing and duality constraints above are exactly compatible with

$$
\begin{aligned}
A_4(y)={}&a_0(1+y^8)+a_1(y+y^7)+a_2(y^2+y^6)\\
&+a_3(y^3+y^5)+a_4y^4,
\qquad a_i\in\mathbb Z,
\end{aligned}
$$

and

$$
h_4=a_0+a_1+a_2+a_3+\frac{a_4}{2}.
\tag{13}
$$

Thus the infinite family of large-framing virtual genera reduces to five integers. It does not impose their combination in (13) to be zero. The exact boundary Fulton calculation remains necessary unless additional geometric input determines $A_4$ or just its value at one.

More generally, for every even $N\ge2$ the formal choice

$$
A_N(y)=y^{2N-4}
$$

obeys integrality, the degree bound, palindromicity, and every large-framing divisibility relation. It gives

$$
\chi_{-y}^{\mathrm{vir}}(P_L^0)
=y^{2N-4}(1+y^2+\cdots+y^{\lambda-2}),
\qquad h_N=\frac12.
$$

These polynomials are not claimed to be actual geometric genera. They are explicit numerical countermodels to the claim that framing independence, polynomiality and virtual Serre symmetry alone force the invariant to vanish. At $N=2$, the independent geometric charge-two calculation rules out this nonzero possibility, demonstrating precisely the extra information that the framing constraints do not contain.

In particular, at $y=1$, equation (1) reads

$$
e^{\mathrm{vir}}(P_L^0)=\frac\lambda2 A_N(1).
$$

There is no lower-order remainder in $\lambda$ that tends to zero after normalization: the undetermined quantity is the exact coefficient of the linear growth. This is the obstruction to the proposed large-framing-limit shortcut. The comparison with Joyce's homogeneous class still needs control of the full higher-relative-Chern contribution, or a geometric evaluation of this finite polynomial.
