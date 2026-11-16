# Factorial growth of the horizontal local trace

Date: 2026-11-15. Status: exact consequence of the new self-dual trace formula, awaiting independent review. This is a limitation of a local analytic strategy, not a counterexample to the specified Vafa–Witten proposition.

## Statement

The rank-two local adjoint-plus-fundamental partition function needed for the horizontal calculation need not converge as a power series in its instanton variable, even at regular equivariant parameters and at physical adjoint mass one. There is an explicit positive family with factorial coefficient growth.

Use the exact self-dual specialization from [the horizontal regularity note](horizontal-regularity.md), with tangent weights $(h,-h)$, fundamental mass equal to the Coulomb parameter $m=a$, and adjoint mass $M=1$:

$$
Z(q)=\sum_\lambda q^{|\lambda|}
\prod_{\square\in\lambda}
\left(1-\frac1{h^2H_\lambda(\square)^2}\right)
\prod_{(i,j)\in\lambda}
\frac{(2a+h(i-j))^2-1}{2a+h(i-j)}.
\tag{1}
$$

Here $H_\lambda(\square)$ is the positive integer hook length. At this specialization the other color is empty: its fundamental factor at the first box vanishes. The formula is coefficientwise, with no analytic interchange assumed.

Choose any real $h>1$, a positive integer $N$, and

$$
2a=Nh+1.
\tag{2}
$$

Then every coefficient in (1) is finite, every nonzero summand is positive, and there is a constant $C>0$ such that

$$
\boxed{[q^n]Z(q)\ge C h^n(N+1/h)_n\quad(n\ge0).}
\tag{3}
$$

Thus the radius of convergence of $Z$ is zero.

## Regularity and positivity

The content denominator in (1) is

$$
t_{ij}=h(N+i-j)+1.
$$

It never vanishes: $N+i-j$ is an integer and $-1/h$ is strictly between $-1$ and zero. Equivalently the Coulomb difference in units of $h$ is $N+1/h$, which is not an integer. The off-diagonal tangent denominators of the original two-color formula are therefore also nonzero, so the empty-color specialization is legitimate.

If $\lambda_1>N$, its first row contains $(1,N+1)$, where $t_{1,N+1}=1$. The corresponding numerator $t^2-1$ vanishes, and the summand is zero. If $\lambda_1\le N$, every box has $N+i-j\ge1$, hence $t_{ij}\ge h+1>1$. All content factors are then positive. Every hook factor is positive as well, because $h>1$ and $H_\lambda(\square)\ge1$. This proves that the complete coefficient cannot cancel the positive column contribution.

The choice (2) matters. Taking $2a/h=N$ instead would produce a zero content denominator and would not justify a physical-mass-one argument.

## Column lower bound

For the column $\lambda=(1^n)$, the hooks are $1,\ldots,n$ and its contents give

$$
t_i=h(N+i-1)+1\quad(1\le i\le n).
$$

Its weight in (1) is

$$
\left[\prod_{j=1}^n\left(1-\frac1{h^2j^2}\right)\right]
\left[\prod_{i=1}^n\left(1-\frac1{t_i^2}\right)\right]
h^n(N+1/h)_n.
\tag{4}
$$

Both bracketed products have strictly positive infinite limits: every factor is positive and the sums of their deficits converge. Their finite products are bounded below by the product $C>0$ of those limits. Positivity of the remaining summands proves (3).

Since $(N+1/h)_n=\Gamma(n+N+1/h)/\Gamma(N+1/h)$, Stirling's formula gives $([q^n]Z)^{1/n}\ge (h/e)n(1+o(1))$. The Cauchy–Hadamard formula now gives zero radius.

## Exact Borel radius

The same positive family has Gevrey order one, with an exactly determined ordinary Borel radius. Let $a_n=[q^n]Z$. Order the boxes of a surviving partition row by row. Its $k$th box has $i\le k$ and $j\ge1$, so

$$
t_{ij}\le h(N+k-1)+1.
$$

Every hook factor is at most one and every content factor $t-1/t$ is at most $t$. Thus each nonzero summand is at most $h^n(N+1/h)_n$. A partition of width at most $N$ is specified by its $N$ column lengths, giving at most $(n+1)^N$ possibilities. Together with (3), this proves

$$
C h^n(N+1/h)_n
\le a_n\le(n+1)^N h^n(N+1/h)_n.
\tag{5}
$$

Consequently

$$
\lim_{n\to\infty}\left(\frac{a_n}{n!}\right)^{1/n}=h,
\qquad
\boxed{\operatorname{rad}\left(\sum_{n\ge0}\frac{a_n}{n!}\xi^n\right)=h^{-1}.}
\tag{6}
$$

This supplies a concrete Borel-scale normalization for the local trace. It does not prescribe a summation contour or prove a relation between a Borel sum and the eventual compact geometric generating function.

## Consequence for the current route

The horizontal local fermion trace is therefore a formal object at some fully regular parameters. It cannot be treated as a convergent Gaussian NO trace merely by carrying over the vertical proof. A useful closed expression may instead be an asymptotic or Borel-resummed function, or the argument may work coefficientwise until compact toric and Mochizuki residue cancellations have been performed.

This statement does not concern the nonequivariant geometric partition functions in the task. It also does not prove divergence of any of the four nonequivariant free-energy coefficients: the example has fixed $h>1$, whereas those coefficients arise from a separate small-equivariant expansion. Compact integration, coefficient extraction and residue summation can remove factorial growth, just as other local growth was canceled in earlier stages of this exploration. Those operations must be justified explicitly before drawing the target's analytic conclusions.
