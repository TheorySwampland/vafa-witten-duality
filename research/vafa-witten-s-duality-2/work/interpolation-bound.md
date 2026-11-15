# Limit of pole interpolation

Date: 2026-11-15. Status: new elementary analytic argument, awaiting independent review. The examples below are rational countermodels to an estimation method, not Vafa–Witten invariants or counterexamples to the proposition.

## Result

Pole locations, bounded pole order, a prescribed limit at infinity and even locally uniform convergence of the generic parameter series do **not** imply convergence after setting the parameter to zero. This remains true with only the already encountered column locations

\[
p_k=-\frac1{k+i},\qquad k\ge1,
\]

with every pole simple and with \(p_k\) first appearing at degree \(k\). The countermodel also obeys a Gevrey-1 bound at zero. Consequently the known pole geometry and generic convergence estimates cannot by themselves improve the current factorial bound to an exponential bound. Additional geometric residue relations must enter.

The parent analytic route supplied the stronger countermodel in the third section below. The finite-Blaschke calculation gives the sharp explanation for the loss on a single fixed contour.

## Sharp fixed-contour bound

Let \(f\) be meromorphic on a neighborhood of \(|s|\le R\), regular at zero, and with poles \(p_j\ne0\) of orders at most \(m_j\), all strictly inside that disk. Define

\[
B(s)=\prod_j\left(\frac{R(s-p_j)}{R^2-\overline{p_j}s}\right)^{m_j}.
\]

For \(|s|=R\), each factor has modulus one. Multiplication by \(B\) cancels all poles of \(f\) in the disk, and the denominators of \(B\) have zeros outside it. The maximum-modulus principle therefore gives

\[
|f(0)B(0)|\le\sup_{|s|=R}|f(s)|.
\]

Equivalently,

\[
\boxed{
|f(0)|\le\sup_{|s|=R}|f(s)|
\prod_j\left(\frac R{|p_j|}\right)^{m_j}.
}
\tag{1}
\]

The factor in (1) is optimal: equality holds for a constant multiple of \(B^{-1}\). No better uniform factor can follow from these data alone.

For \(p_k=-1/(k+i)\), \(1\le k\le n\), and simple poles, this sharp loss is

\[
A_n=R^n\prod_{k=1}^n\sqrt{k^2+1}
=R^n n!\prod_{k=1}^n\sqrt{1+k^{-2}}
\sim C_*R^n n!,
\tag{2}
\]

where \(C_*=\prod_{k\ge1}\sqrt{1+k^{-2}}\) is finite and strictly positive. Thus even a linear number of the permitted poles already causes factorial loss; the larger general \(O(n\log n)\) pole-count estimate is not the central obstacle.

A prescribed limit at infinity does not remove this obstruction. Let

\[
Q_n(s)=\prod_{k=1}^n\frac{R^2-\overline{p_k}s}{R(s-p_k)},
\qquad
c_n=Q_n(\infty)=\prod_{k=1}^n\frac{-\overline{p_k}}R.
\]

Then \(|Q_n|=1\) on \(|s|=R\), \(|Q_n(0)|=A_n\), and \(|c_n|=A_n^{-1}\). For any nonnegative subexponential sequence \(d_n\), the rational function

\[
f_n(s)=d_n+Q_n(s)-c_n
\]

satisfies

\[
f_n(\infty)=d_n,
\qquad
\sup_{|s|=R}|f_n(s)|\le d_n+1+A_n^{-1},
\qquad
|f_n(0)|\sim A_n.
\]

These examples match the fixed-contour and infinity data while retaining factorial growth at zero. They need not match optimal generic convergence on every interior compact set; the next construction also supplies that property.

## Countermodel with generic convergence

Let

\[
L_n=\lceil\log(n+1)\rceil\ge1,
\qquad
h_n(s)=\frac{n!}{L_n^n\prod_{k=1}^n(1+(k+i)s)},
\qquad n\ge1.
\tag{3}
\]

Fix a positive integer \(d\), and write

\[
p_d(n)=[q^n]\prod_{k\ge1}(1-q^k)^{-d},
\qquad
f_0(s)=1,
\qquad
f_n(s)=p_d(n)+h_n(s).
\tag{4}
\]

This differs from the unnormalized product \(L_n^{-n}\prod(s+1/(k+i))^{-1}\) by \(\prod k/(k+i)\), whose modulus is bounded above and below by positive constants. The normalization makes \(h_n(0)\) exactly positive rational. The following statements hold directly.

* Every \(f_n\) is rational and regular at zero.
* Its nonzero poles are exactly \(p_1,\ldots,p_n\), all simple; these are permitted rectangle poles of degrees at most \(n\).
* It has precisely the required type of infinity value: \(f_n(\infty)=p_d(n)\).
* Its pole count is \(n\), and all poles lie in \(|s|<1\).
* Its specialized coefficients obey a factorial upper bound, but have zero ordinary convergence radius.
* For every fixed nonzero \(s\) outside the pole set, \(\sum h_n(s)q^n\) is entire in \(q\). This convergence is locally uniform in \(s\) on the complement of the poles and zero. Thus \(\sum f_n(s)q^n\) has the usual colored-partition convergence radius one at every such generic parameter.

For the specialized growth, (3) gives the exact product

\[
h_n(0)=\frac{n!}{L_n^n}.
\tag{5}
\]

Since \(L_n\sim\log n\), Stirling's formula yields

\[
|h_n(0)|^{1/n}\sim\frac{n}{e\log n}\longrightarrow\infty.
\tag{6}
\]

The addition of \(p_d(n)\), which grows subexponentially, does not change this conclusion. On the other hand, \(L_n\ge1\) gives \(h_n(0)\le n!\). The construction therefore fits the existing Gevrey-1 bound, with positive rational specialized coefficients.

For generic convergence, let \(K\) be a compact subset of

\[
\mathbb C\setminus\bigl(\{0\}\cup\{p_k:k\ge1\}\bigr).
\]

Set \(a=\min_{s\in K}|s|>0\). Write the normalized product as \(\prod[k/(k+i)]L_n^{-n}\prod(s-p_k)^{-1}\); the first factor has modulus at most one. For sufficiently large fixed \(k_0\), \(|p_k|<a/2\) whenever \(k\ge k_0\). The finitely many initial denominators \(s-p_k\) are uniformly bounded away from zero on \(K\), and every remaining one has modulus at least \(a/2\). Hence a constant \(C_K\), independent of \(n\), satisfies

\[
\sup_{s\in K}|h_n(s)|
\le C_K\left(\frac2{aL_n}\right)^n.
\tag{7}
\]

Its \(n\)-th root tends to zero. This proves locally uniform entire convergence of the added series. It is stronger than a subexponential bound on any single fixed outer contour.

## Residue consequence

The all-pole identity used in [the residue route](residue-recursion.md) also holds for this countermodel. Since \(h_n(\infty)=0\), the residue theorem gives

\[
\sum_{p\ne0}\operatorname{Res}_{s=p}\frac{f_n(s)}s
=-h_n(0)
=p_d(n)-f_n(0).
\tag{8}
\]

Thus even the prescribed infinity term and exact all-pole relation coexist with a superexponential signed residue sum. They are not sufficient replacements for a geometric majorant.

The functions (3) are not claimed to satisfy the Nekrasov rectangle residue factorization, the shifted-data recursion, or the blowup identities. Those structures remain possible sources of the missing estimate. The construction only rules out an argument that uses pole location/order/count, coefficientwise regularity, generic compact convergence, the limit at infinity, and the factorial bound while discarding the geometric relations among residues.
