# Uniform vertical-strip determinant

Date: 2026-11-15. Status: exact all-size consequence of Jack Pieri, awaiting independent review. The physical Ext dressing is separate from this current coefficient.

## Result

Use the integral Jack normalization \(J_\lambda^{(\alpha)}\), with \(\alpha=1-\delta\). Pad \(\lambda\) by zero rows to length \(N\), and put

\[
c_i=\alpha\lambda_i-i+1,\qquad 1\le i\le N.
\]

For \(I\subseteq\{1,\ldots,N\}\), let \(\lambda+\mathbf1_I\) mean addition of one box in each selected row. The exact coefficient is

\[
\boxed{
[J_{\lambda+\mathbf1_I}](e_kJ_\lambda)
=E_I(\lambda):=
\prod_{i\in I}\frac1{c_i+N}
\prod_{\substack{i\in I\\j\notin I}}
\frac{c_i-c_j+1}{c_i-c_j},\qquad |I|=k.
}
\tag{1}
\]

If the proposed shape is not a partition, the right side is zero. Formula (1) includes vertical chains whose lower boxes were not initially addable. Taking \(N\ge\operatorname{length}(\lambda)+k\) captures every vertical \(k\)-strip.

Define the row-slot rational weights

\[
\tau_i=\frac1{c_i+N}\prod_{j\ne i}\frac{c_i-c_j+1}{c_i-c_j},
\]

and the matrix

\[
L_{ij}=\frac{\tau_i}{c_i-c_j+1}.
\tag{2}
\]

The apparent singularities of (2) at vertical contacts are removable. For \(i\ne j\), use its cancelled expression

\[
\boxed{
L_{ij}=
\frac1{(c_i+N)(c_i-c_j)}
\prod_{\ell\ne i,j}\frac{c_i-c_\ell+1}{c_i-c_\ell},
\qquad L_{ii}=\tau_i.
}
\tag{3}
\]

Then every principal minor gives the exact vertical-strip coefficient:

\[
\boxed{E_I(\lambda)=\det L_{I,I}.}
\tag{4}
\]

In particular, a blocked row can have \(\tau_i=0\) while its off-diagonal entries in (3) remain nonzero. This is how the determinant retains legal vertical chains; setting an entire such row to zero would lose them.

## Primary Pieri input

[Knop–Sahi, *Difference Equations and Symmetric Polynomials Defined by Their Zeros*, Theorem 6.3](https://sites.math.rutgers.edu/~sahi/Reprints/96imrn-zeros.pdf) gives the elementary Jack Pieri rule in monic normalization. With

\[
h_\lambda(s)=\alpha A_\lambda(s)+\ell_\lambda(s)+1,
\qquad
h'_\lambda(s)=\alpha(A_\lambda(s)+1)+\ell_\lambda(s),
\]

its coefficient for a vertical strip \(\mu/\lambda\) is

\[
\psi'_{\mu/\lambda}
=\prod_{s\in X}
\frac{h_\mu(s)/h'_\mu(s)}{h_\lambda(s)/h'_\lambda(s)},
\]

where \(X\) consists of boxes in unchanged rows and columns receiving added boxes. Since \(J_\lambda=h_\lambda P_\lambda\), with \(h_\lambda=\prod_{s\in\lambda}h_\lambda(s)\), the integral coefficient is \(h_\lambda\psi'_{\mu/\lambda}/h_\mu\). The following telescoping calculation rewrites this source formula as (1).

The source's §6 also constructs commuting dehomogenization difference operators whose top homogeneous action is multiplication by \(e_k\). Formula (1) instead records the stable coefficient directly on the partition labels, which is the normalization needed for the current trace.

## Telescoping proof

Assume \(\mu=\lambda+\mathbf1_I\) is a partition. In a selected row \(i\), match an old box in column \(j\) to the new row's box in column \(j+1\). Its contribution to the lower-hook norm ratio is

\[
\frac1{\alpha\lambda_i+\mu'_1-i+1}
\prod_{j=1}^{\lambda_i}
\frac{\alpha(\lambda_i-j)+\lambda'_j-i+1}
{\alpha(\lambda_i-j)+\mu'_{j+1}-i+1}.
\tag{5}
\]

For each \(j\),

\[
\mu'_{j+1}=\lambda'_j-\#\{l\notin I:\lambda_l=j\}.
\]

Within a group of equal row lengths, legality of the strip makes the selected rows an initial segment. Thus each ratio in (5) telescopes over the unselected rows of that length. Including unselected zero rows converts (5) into

\[
\frac1{c_i+N}
\prod_{\substack{j\notin I\\j>i}}
\frac{c_i-c_j+1}{c_i-c_j}.
\tag{6}
\]

In an unchanged row \(j\notin I\), the Pieri factor converts each affected lower-hook norm ratio to the upper-hook ratio \(h'_\lambda/h'_\mu\). At a column receiving boxes from selected rows, that ratio telescopes over exactly those rows. Its result is

\[
\prod_{\substack{i\in I\\i>j}}
\frac{c_i-c_j+1}{c_i-c_j}.
\tag{7}
\]

Equations (6) and (7) account for selected/unselected pairs in the two possible row orders. Their product is (1).

If the strip is illegal, there are adjacent rows \(j,j+1\) of equal length with \(j\notin I\), \(j+1\in I\). Then \(c_{j+1}-c_j=-1\), so (1) vanishes. For positive \(\alpha\), all denominators \(c_i-c_j\) with \(i\ne j\) and \(c_i+N\) are nonzero. The identity then extends rationally to generic \(\alpha\).

## Cauchy minor

Initially regard the \(c_i\) as independent. The Cauchy determinant formula gives

\[
\det\left[\frac1{c_i-c_j+1}\right]_{i,j\in I}
=\prod_{\substack{i<j\\i,j\in I}}
\frac{(c_i-c_j)^2}{(c_i-c_j)^2-1}.
\]

After multiplying by \(\prod_{i\in I}\tau_i\), every selected/selected factor from the product defining \(\tau_i\) cancels this pair factor. The remaining expression is precisely (1). This proves (4) as a rational identity. Equation (3) then supplies its finite value at all physical vertical contacts, without an arbitrary point-splitting prescription.

For initially independent addable corners, the same identity may be written

\[
E_I=\prod_{i\in I}\tau_i
\prod_{\substack{i<j\\i,j\in I}}
\frac{(c_i-c_j)^2}{(c_i-c_j)^2-1}.
\tag{8}
\]

Using (8) literally as a product of vanishing and divergent factors at a vertical chain is inappropriate; (1) or (3)–(4) is the contact-inclusive form.

## Difference determinant

Let \(S_i\) shift the partition label by \(\lambda_i\mapsto\lambda_i+1\), equivalently \(c_i\mapsto c_i+\alpha\). Define a normal-ordered determinant by placing all rational coefficient functions to the left of the commuting shifts. Then

\[
\boxed{
\mathscr E(v)
:=:\det\bigl(I+vL\operatorname{diag}(S_1,\ldots,S_N)\bigr):
=\sum_{I\subseteq[N]}v^{|I|}E_I(\lambda)S_I.
}
\tag{9}
\]

The coefficient of \(v^k\) has exactly the integral-Jack matrix coefficients of multiplication by \(e_k\). The normal-ordering signs are essential: an ordinary determinant of noncommuting difference operators would shift coefficient functions during multiplication and is not what (9) asserts.

Padding by another zero row leaves every fixed existing-strip coefficient unchanged. The new prefactor \((c_i+N+1)^{-1}\) is cancelled by its cross factor with the added zero row. If \(N\ge\operatorname{length}(\lambda)+k\), any size-\(k\) selection reaching a further row is illegal and already vanishes. Hence (9) has a well-defined coefficientwise stable interpretation.

## Scope for the physical trace

This determinant evaluates the elementary-current part uniformly in external size and includes all vertical contacts. Rescaling the Jack basis multiplies the coefficient by the usual endpoint normalization ratio; the integral convention in (1) fixes that ratio explicitly.

The physical Ext kernel contributes additional one-body and pair factors. They may be combined with the principal-minor formula, but they cannot simply be omitted or declared to be an ordinary operator composition. Establishing convergence of the resulting completed determinant or determinant ratio remains a separate analytic step.
