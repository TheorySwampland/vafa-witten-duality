# Self-dual defect reduction

Date: 2026-11-15. Status: exact combinatorial reduction, awaiting independent review. The [rank-three continuation](rank-three-convergence.md) now evaluates and bounds this complete connected finite part at $r=3$. The reduction below remains valid in all ranks; the analogous general-rank evaluation is not asserted.

## Result

The unknown refined finite part in [the toric free-energy note](toric-free-energy.md) can be computed from colored partitions that differ by at most two Maya particle-hole transfers across neighboring colors. In particular, at most three distinct partitions occur in any contributing tuple, for every rank.

This follows from two facts specific to the VW arithmetic framing:

* A localization term is generically nonzero exactly when its partitions form a nested chain \(\lambda_0\subseteq\cdots\subseteq\lambda_{r-1}\).
* Its order of vanishing at the self-dual ratio \(b=-1\) equals

\[
D(\boldsymbol\lambda)=\sum_{j=0}^{r-2}
\left|M(\lambda_{j+1})\setminus M(\lambda_j)\right|,
\qquad
M(\lambda)=\{\lambda_i-i:i\ge1\}.
\tag{1}
\]

Only \(D\le2\) terms can survive a second derivative in \(b\). A change of distance one between nested partitions is a ribbon addition, equivalently one move of an occupied Maya position to a larger unoccupied position. The positions and ribbon lengths are unbounded, so this is a finite-defect reduction, not a finite sum independent of instanton degree.

## Generic nesting

Use mass one, \(a_j=j\), \(x=s,z=bs\), and the local factors

\[
\frac{d-1}{d}\frac{d'+1}{d'},
\quad
d=I-J-s\ell_{\lambda_J}+bs(A_{\lambda_I}+1),
\quad
d'=I-J-s(\ell_{\lambda_J}+1)+bsA_{\lambda_I}.
\]

The only possible numerator identically zero as a function of \((s,b)\) is the second one for neighboring colors \(J=I+1\), with \(A=0\) and \(\ell_{\lambda_{I+1}}=-1\). If \(\lambda_I\not\subseteq\lambda_{I+1}\), choose the first row \(i\) with \(\lambda_{I,i}>\lambda_{I+1,i}\). At its last box, earlier-row containment implies \(\lambda'_{I+1,\lambda_{I,i}}=i-1\), giving exactly that zero.

Conversely, if \(\lambda_I\subseteq\lambda_{I+1}\), every box of \(\lambda_I\) lies in \(\lambda_{I+1}\), so its relative leg is nonnegative. No such identically zero factor occurs. The first numerator for the reverse neighboring pair cannot vanish identically, because its arm coefficient is \(A+1>0\). Other color differences have nonzero constant numerator. Hence the nested chains are precisely the generically surviving tuples.

## Zero count

For a nested pair \(\lambda\subseteq\mu\), relative hooks for boxes of \(\lambda\) are positive. The only self-dual numerator zeros therefore come from boxes of \(\mu\) satisfying

\[
h_{\mu\lambda}(i,j)=\mu_i-j+\lambda'_j-i+1=0.
\tag{2}
\]

The complement of the occupied Maya set has the standard boundary description

\[
\mathbb Z\setminus M(\lambda)
=\{j-1-\lambda'_j:j\ge1\}.
\]

Equation (2) identifies the occupied position \(\mu_i-i\) with the hole \(j-1-\lambda'_j\). Every element of \(M(\mu)\setminus M(\lambda)\) gives one such pair \((i,j)\). It lies in the diagram of \(\mu\): otherwise \(j>\mu_i\), and the equality would imply \(\lambda'_j\ge i\), contradicting \(\lambda_i\le\mu_i<j\). Thus the zero boxes are in bijection with \(M(\mu)\setminus M(\lambda)\).

At such a box, the relevant numerator is

\[
s(A+1)(b+1),
\]

so its zero is simple. For generic nonzero \(s\), all denominators and the remaining numerator factors are nonzero at \(b=-1\). Multiplying over adjacent pairs proves (1).

The Maya sets have equal charge, so their finite differences satisfy

\[
|M(\mu)\setminus M(\lambda)|
=|M(\lambda)\setminus M(\mu)|.
\]

Distance one removes one occupied position and inserts one new position. The beta-number description of partitions identifies this with adding a connected skew ribbon with no \(2\times2\) square. Distance two permits two such occupied/hole changes; no claim that a unique intermediate ribbon decomposition exists is needed here.

## Exact derivative expression

Let \(W_{\boldsymbol\lambda}(s,b)\) denote the localization contribution. Define

\[
T_k(q,s)=\sum_{\substack{\boldsymbol\lambda\ \mathrm{nested}\\D(\boldsymbol\lambda)\le k}}
q^{|\boldsymbol\lambda|}
\left.\partial_b^k W_{\boldsymbol\lambda}(s,b)\right|_{b=-1},
\qquad k=1,2.
\]

The sums are finite in each degree. With

\[
Z_0(q,s)=P(q^r)^{r^2/s^2-1},
\]

the unknown series has the exact representation

\[
\boxed{
R_r(q)=-\frac12\operatorname{CT}_{s=0}
\left(\frac{T_2(q,s)}{Z_0(q,s)}-
\left(\frac{T_1(q,s)}{Z_0(q,s)}\right)^2\right).
}
\tag{3}
\]

No small-equivariant-parameter regularity theorem or conjectural modular evaluation is used in (3). The first-derivative correction is necessary; replacing the second logarithmic derivative by \(T_2/Z_0\) alone would give a different quantity.

For fixed rank and total degree \(n\), a contributing chain is determined by a base partition and at most two color-edge changes of at most two occupied/hole pairs in total. Changed positions lie between \(-n\) and \(n\). A rough upper bound for the number of such chains is a fixed polynomial in \(n\), times the number of partitions of size at most \(n\). Their number is therefore subexponential. This count alone does not control their rational weights or the finite part in (3).

## Remaining step

Formula (3) suggests a trace calculation with at most two particle-hole insertions in the single-partition Nekrasov–Okounkov measure. The uninserted trace is evaluated by the hook identity; the insertion weights retain arm/leg information and rational mass dependence. A justified fermionic correlator formula or an exponential bound for these connected inserted traces would advance the convergence question.

The exact self-dual product does not itself bound the derivative transverse to that slice. Taking absolute values before the connected subtraction in (3) can also destroy needed cancellation. No convergence or closed formula for \(R_r\) is claimed at this stage.
