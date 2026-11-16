# Vertical-strip determinant trace

Date: 2026-11-15. Status: exact all-size generating formula, a uniform matrix bound, and a relative Fredholm representation, awaiting independent review. This determinant argument does not itself control the normalized large-mass logarithm of the full quartic response.

## Result

The elementary Jack currents admit an exact determinant on row slots. Its matrix has removable vertical-chain contacts, rather than undefined products of zero transition weights and infinite pair factors. The matrix is uniformly Hilbert–Schmidt over every background partition when the Jack parameter ranges in a fixed positive real interval. Bounded one-body insertions consequently have a uniformly controlled regularized Fredholm determinant.

For the physical one-body Ext insertion the weights grow linearly down the vacuum tail, so that bounded-weight theorem does not apply directly. Nevertheless, the resulting matrix differs from a unilateral shift by a trace-class operator. Its complete vertical-strip generating function is an ordinary relative Fredholm determinant on $|t|<1$. The physical mass pair factor is an exact quadratic differential deformation of this determinant. These statements are uniform in the strip size; they do not assert an interchange with the normalized NO Laurent constant.

## Exact row matrix

Fix $\alpha>0$, pad the partition $\lambda$ by zeros, and put $c_i=\alpha\lambda_i-i+1$. For finite $N>\operatorname{length}(\lambda)$ define

\[
\tau_i=\frac1{c_i+N}\prod_{j\ne i}\frac{c_i-c_j+1}{c_i-c_j},
\quad
L_{ii}=\tau_i,
\]

\[
L_{ij}=\frac1{(c_i+N)(c_i-c_j)}
\prod_{\ell\ne i,j}\frac{c_i-c_\ell+1}{c_i-c_\ell}
\qquad(i\ne j).
\tag{1}
\]

For noncontact pairs this is $\tau_i/(c_i-c_j+1)$. Equation (1) defines its finite value also at $c_i=c_j-1$. The exact all-size Jack Pieri formula proved from [Knop–Sahi, Theorem 6.3](https://sites.math.rutgers.edu/~sahi/Reprints/96imrn-zeros.pdf) in [the source note](vertical-strip-source.md) is

\[
[J_{\lambda+\mathbf1_I}](e_kJ_\lambda)=\det L_{I,I},\qquad |I|=k.
\tag{2}
\]

Illegal row selections have zero minor. This includes all vertical chains, whose lower rows can have $\tau_i=0$ and a nonzero contact entry in (1). Padding by another zero row leaves every existing matrix entry unchanged: the new tail factor telescopes against $c_i+N$. Thus these matrices are compressions of an infinite matrix $L_\lambda$.

For a sequence of one-body weights $v_i$, the scalar fixed-background generating function is

\[
Z_\lambda(t;v)=\sum_{I\text{ finite}}t^{|I|}\det L_{I,I}\prod_{i\in I}v_i.
\tag{3}
\]

Each coefficient is finite: a legal vertical strip of size $k$ reaches at most row $\operatorname{length}(\lambda)+k$. For a finite cutoff, (3) is $\det(I+tD_vL)$, where $D_v=\operatorname{diag}(v_i)$.

The corresponding generating **operator** retains the row shifts $S_i:\lambda_i\mapsto\lambda_i+1$:

\[
\mathscr E(t)=:\det(I+tL\operatorname{diag}(S_i)):
=\sum_I t^{|I|}\det L_{I,I}S_I.
\tag{4}
\]

The colons place every coefficient to the left of every shift. Formula (4) represents multiplication by $\sum_k e_kt^k$ in the integral Jack basis. The operator logarithm in $p_S=(-1)^{S-1}S[t^S]\log\mathscr E(t)$ uses composition, including the changes of background in intermediate factors. It is not the ordinary logarithm of (3) at a fixed background.

## Uniform Hilbert–Schmidt bound

Assume $\alpha\ge\alpha_0>0$. The row contents decrease with gaps at least one. The nonzero $\tau_i$ are the positive transition residues of the Jack profile; they satisfy

\[
\tau_i\ge0,\qquad\sum_i\tau_i=1.
\]

For a noncontact entry, the denominator obeys

\[
|c_i-c_j+1|\ge
\begin{cases}
j-i+1,&j>i,\\
\alpha_0,&j=i-1\text{ and }\lambda_{i-1}>\lambda_i,\\
i-j-1,&j<i-1.
\end{cases}
\]

Including the diagonal, the sum of squared noncontact entries in row $i$ is therefore at most

\[
\bigl(2\zeta(2)+\alpha_0^{-2}\bigr)\tau_i^2.
\tag{5}
\]

The only contact entries have $j=i-1$ and $\lambda_i=\lambda_{i-1}$. Let $T_\lambda(z)$ be the transition resolvent. Cancellation in (1) gives the particularly useful identity

\[
L_{i,i-1}=T_\lambda(c_i)
=\sum_{s\in\mathcal A_\lambda}\frac{\tau_s}{c_i-c_s}.
\tag{6}
\]

Such a $c_i$ is not an addable content. Its distance from every addable content is at least one, and the contact contents themselves are separated by at least one. Jensen's inequality and the two one-sided square sums give

\[
\begin{aligned}
\sum_{i\text{ contact}}|T_\lambda(c_i)|^2
&\le\sum_s\tau_s\sum_{i\text{ contact}}|c_i-c_s|^{-2}\\
&\le2\zeta(2).
\end{aligned}
\tag{7}
\]

Since $\sum_i\tau_i^2\le1$, equations (5)–(7) prove the uniform bound

\[
\boxed{\|L_\lambda\|_{\mathrm{HS}}^2
\le4\zeta(2)+\alpha_0^{-2}=:C_{\alpha_0}.}
\tag{8}
\]

The constant is independent of the partition, the row cutoff and the strip size. The argument requires a positive real Jack parameter; it does not silently extend the estimate to a complex parameter derivative.

## Bounded one-body determinant

If $\sup_i|v_i|\le M$, then $D_vL$ is Hilbert–Schmidt, while its diagonal sum is absolutely bounded by $M$. Define

\[
\boxed{
Z_\lambda(t;v)
=\exp\left(t\sum_i v_i\tau_i\right)
\det{}_2(I+tD_vL).
}
\tag{9}
\]

The finite compressions converge in Hilbert–Schmidt norm and their diagonal sums converge. Thus (9) is the locally uniform limit of their ordinary determinants and has exactly the stabilized coefficients (3). The standard canonical-product inequality $|\det_2(I+A)|\le e^{\|A\|_{\mathrm{HS}}^2/2}$ yields

\[
\boxed{
|Z_\lambda(t;v)|
\le\exp\left(M|t|+\frac12C_{\alpha_0}M^2|t|^2\right).
}
\tag{10}
\]

In particular this is an entire generating function, with uniform coefficient bounds. Any fixed number of one-body source derivatives is controlled on a slightly larger $t$ circle by the same estimate. The determinant keeps the vertical-chain contacts throughout; no count of only initially addable boxes is used.

## Physical relative determinant

For the physical regular Ext factor, [the dressing note](vertical-strip-ext.md) proves the one-body weight

\[
h_i=h_{b,\lambda}(\delta,c_i)=Y_\lambda^{(\delta)}(c_i)g_{ab,\lambda}^{(\delta)}(c_i),
\qquad \gamma_b=\alpha p_b.
\tag{11}
\]

At addable contents the right side is interpreted by cancellation; the explicit expression for $h_b$ in that note is regular for generic mass. In the vacuum tail, $c_i=1-i$, $\lambda_i=\lambda_{i-1}=0$, and the only nonzero entry of row $i$ of $L$ is (6). Therefore

\[
(D_hL)_{i,i-1}=g_{ab,\lambda}^{(\delta)}(c_i).
\tag{12}
\]

The transition profile has $Y_\lambda(z)=z+O(z^{-1})$. The shifts in $g$ have total signed sum zero, including the extra $b=2$ reflection factors. Consequently, at fixed background and generic mass,

\[
g_{ab,\lambda}^{(\delta)}(z)=1+O(z^{-2})\quad(z\longrightarrow\infty).
\tag{13}
\]

Let $S$ be the unilateral lower shift, $S_{i,i-1}=1$. Equations (12)–(13) show that the tail of $K:=D_hL$ differs from $S$ by an absolutely summable weighted shift. The remaining finitely many rows form a finite-rank bounded operator: their entries decay as $j^{-1}$. Hence

\[
K-S\text{ is trace class}.
\tag{14}
\]

The physical one-body vertical-strip sum is thus the exact relative Fredholm determinant

\[
\boxed{
\sum_I t^{|I|}\det L_{I,I}\prod_{i\in I}h_i
=\det\left[(I+tK)(I+tS)^{-1}\right]
=\det\left[I+t(K-S)(I+tS)^{-1}\right],
\quad |t|<1.
}
\tag{15}
\]

For a proof, compress both shifts and matrices to $N$ rows. The lower-triangular $I+tS_N$ has determinant one. The finite determinant ratio is therefore the principal-minor sum in (3). Trace-class convergence of the difference and uniform boundedness of the shift resolvent on compact subsets of $|t|<1$ give (15). The physical scalar $\gamma_b^{|I|}$ is inserted by replacing $t$ with $\gamma_bt$.

This formula is analytic for each fixed background and generic mass. The trace norm in (14) has not been bounded uniformly in the simultaneous large-mass and NO-background limit.

## Exact pair deformation

The remaining physical factor for a selected row set is

\[
\prod_{i<j\in I}\Omega_b(\delta,c_i-c_j;u),
\]

with the explicit rational mass function in [the dressing note](vertical-strip-ext.md), equation (8). Introduce independent formal one-body variables $v_i$ and Euler derivatives $\mathsf n_i=v_i\partial_{v_i}$. Define, coefficientwise in the external variable,

\[
\boxed{
\mathscr D_{\Omega}
=\exp\left(\sum_{i<j}\log\Omega_b(\delta,c_i-c_j;u)\,
\mathsf n_i\mathsf n_j\right).
}
\tag{16}
\]

Every monomial in (3) is square-free. Thus $\mathsf n_i\mathsf n_j$ acts as the indicator that both rows were selected, and (16) multiplies its coefficient by exactly the required pair product. The fully dressed elementary contraction at the fixed background is therefore

\[
\boxed{
\sum_{k\ge0}t^k
\sum_{\mu/\lambda\text{ vertical }k\text{-strip}}
\frac{H^{\rm phys}_{\lambda\mu}(e_k)^{\rm phys}_{\mu\lambda}}
{G_{3,\lambda}}
=\left.\mathscr D_{\Omega},Z_\lambda(\gamma_bt;v)\right|_{v_i=h_i}.
}
\tag{17}
\]

The logarithms in (16) may be taken formally near the mass-asymptotic value one; (17) itself is a rational coefficientwise identity and does not depend on a logarithm branch. The normalization is the physical integral-Jack convention from the dressing note; endpoint basis changes cancel between its two matrix elements.

The first explicit shape derivative of (16) inserts only $\sum_{i<j}\psi_b(c_i-c_j;u)\mathsf n_i\mathsf n_j$. On the common scaled spectral disk, $\log\Omega_b=O(u^{-2})$ and $\psi_b=O(u^{-2})$, uniformly even at coincident spectral variables. At each fixed Laurent order, expansion of (16) therefore uses finitely many two-body insertions with polynomial, rather than factorial, growth in the number of selected rows. The motion of contents, the intrinsic Jack profile and the normal-ordered operator composition must still be included separately.

## Remaining uniform step

Equations (4), (15) and (17) provide actual all-size generating objects, while (8)–(10) give a background-independent bound for their bounded one-body version. Two operations are not yet justified for the physical target: exchanging the normalized NO large-mass finite part with the deformed determinant, and replacing the normal-ordered operator logarithm by a scalar fixed-background logarithm. The latter replacement is generally false because intermediate row shifts change the coefficients and the Ext dressing has its nontrivial pair cocycle.

The useful remaining target is a connected expansion of (17), with the shift-background part removed by (15), that controls those coefficient updates and the finite collection of pair insertions at the required Laurent order. The completed size-one and size-two formulas exhibit the required cancellations, but no bound uniform in every external size is claimed here.
