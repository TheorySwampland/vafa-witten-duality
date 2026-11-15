# A pole surviving the rank-three blowup ratio

Date: 2026-11-15. Status: exact finite-degree calculation, awaiting independent review.

## Result

The first pole collision in the [residue recursion investigation](residue-recursion.md) survives in the zero exceptional-degree blowup ratio. Consequently this quotient does not remove the pole mechanism before taking its nonequivariant limit.

Write \(Z(q;x,z)\) for the rank-three cohomological adjoint Nekrasov series with mass \(m=1\) and Coulomb parameters \((a_0,a_1,a_2)=(0,1,2)\), in the conventions of that investigation. Set

\[
J(q,s)=\frac{Z(q;s,(i-1)s)Z(q;(1-i)s,is)}{Z(q;s,is)}
=1+\sum_{n\ge1}J_n(s)q^n,
\]

\[
p=-\frac1{1+i}=\frac{-1+i}{2},\qquad t=s-p.
\]

An exact calculation over \(\mathbb Q(i)\) gives

\[
J_1(s)=9+O(t),\qquad J_2(s)=651+O(t),
\]

\[
\boxed{J_3(s)=-\frac{1950(1-i)}t+O(1),}
\tag{1}
\]

\[
\boxed{J_4(s)=-\frac{8775i}{t^2}-\frac{277155(1-i)}{2t}+O(1).}
\tag{2}
\]

Both numerator chart series have coefficients regular at \(p\) through degree four. This is a finite-degree calculation; it is not a claim that those chart series remain regular at \(p\) in all degrees.

## Calculation

The reproducible script is [blowup-collision.py](blowup-collision.py). Run it with:

```sh
uv run --with sympy python research/vafa-witten-s-duality-2/work/blowup-collision.py
```

For each rank-three colored partition of size at most four, it forms the linear tangent-weight factors, expands the numerator and denominator as polynomials in \(t\), and divides their power series after extracting their orders of vanishing. All arithmetic uses the Gaussian-rational field. Summing gives the following principal parts, together with the regular values needed at lower degree. Here \(D_n=[q^n]Z(q;s,is)\), \(A_n=[q^n]Z(q;s,(i-1)s)\), and \(B_n=[q^n]Z(q;(1-i)s,is)\).

| Degree | Original chart \(D_n\) | First blowup chart \(A_n\) | Second blowup chart \(B_n\) |
| --- | --- | --- | --- |
| 1 | \(-15+O(t)\) | \(-3-3i+O(t)\) | \(-3+3i+O(t)\) |
| 2 | \(-495+O(t)\) | \(\tfrac32-\tfrac{51}2i+O(t)\) | \(\tfrac32+\tfrac{51}2i+O(t)\) |
| 3 | \(1950(1-i)t^{-1}+O(1)\) | \(O(1)\) | \(O(1)\) |
| 4 | \(8775it^{-2}+\tfrac{183555}2(1-i)t^{-1}+O(1)\) | \(O(1)\) | \(O(1)\) |

Let \(N_n=\sum_{k=0}^n A_kB_{n-k}\), with all degree-zero coefficients equal to one. Formal division in \(q\) gives

\[
J_n=N_n-\sum_{k=1}^{n}D_kJ_{n-k}.
\tag{3}
\]

In particular, \(N_1(p)=-6\), \(N_2(p)=21\), hence \(J_1(p)=9\) and \(J_2(p)=651\). At degree three only \(-D_3\) contributes a negative Laurent power, yielding (1). At degree four, the singular terms are \(-D_4-D_3J_1-D_1J_3\). Their simple-pole coefficients add to

\[
-\frac{183555}2(1-i)-9\cdot1950(1-i)-15\cdot1950(1-i)
=-\frac{277155}2(1-i),
\]

and the double pole is \(-8775i\), yielding (2).

The script retains Laurent coefficients through exponent twelve. For the displayed principal parts, degree-three and degree-four coefficients have poles of order at most one and two respectively, and degree-one and degree-two coefficients are regular. Thus no discarded high Laurent coefficient can affect (1) or (2).

## Geometric implication

The [old rank-three geometric route](../../vafa-witten-s-duality/work/rank-three-route.md) identifies the nonequivariant limit of this zero exceptional-degree ratio with the inverse universal series \(\overline B^{-1}\), subject to the prescribed order of specialization. The present calculation studies its equivariant rational coefficients away from that limit. It rules out a proposed simplification in which the ratio itself cancels the first local pole collision before taking \(s\to0\).

This ratio is one contribution to the full blowup sum. The known blowup theorem constrains the full sum over exceptional degrees. Its additional summands, and cancellation after taking the nonequivariant limit, are not evaluated here. The calculation therefore supplies no counterexample to that theorem or to the revised S-duality proposition. It shows that convergence estimates for the missing rank-three scalar still need to control poles or use cancellations beyond this individual ratio.
