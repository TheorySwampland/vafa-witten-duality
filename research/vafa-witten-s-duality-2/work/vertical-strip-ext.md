# Vertical-strip Ext dressing

Date: 2026-11-15. Status: exact all-size factorization and first shape jet of its mass interaction, awaiting independent review. This identifies the determinant structure needed by a uniform vertical-strip trace; it does not by itself evaluate the complete quartic response or prove its uniform external-size bound.

## Result

For an arbitrary vertical strip, the regular fused rank-three Ext kernel is a product of one-body intrinsic Jack profiles and a symmetric two-body mass factor. The same factorization holds for every nested skew shape before the vertical-strip Pieri matrix is inserted. Combining it with the exact all-size Pieri formula of [the vertical-strip source note](vertical-strip-source.md) isolates a single unshifted Cauchy determinant. The remaining mass factors are regular on small spectral contours and their first explicit shape derivative is a sum of two-body insertions.

The complete pair product is a ratio of Cauchy determinants, rather than a single undressed Cauchy determinant. This distinction matters when constructing a Fredholm formula.

## Arbitrary skew update

Use $\alpha=1-\delta$ and the generic Ext and transition-profile conventions of [the one-box response](one-box-lax-response.md). Let $B=\mu\setminus\lambda$ be a nested skew diagram of size $k$, with box contents $c_1,\ldots,c_k$, and put

\[
A_B(m)=\frac{N^{(\delta)}_{\mu\lambda}(m)}{N^{(\delta)}_{\lambda\lambda}(m)},\qquad
R_B(m)=\frac{N^{(\delta)}_{\mu\mu}(m)}{N^{(\delta)}_{\lambda\lambda}(m)}.
\]

The arbitrary-skew identity from [the Ext-kernel note](two-box-ext-kernel.md), equation (5a), says

\[
A_B(m)=(-1)^k\prod_{i=1}^kY^{(\delta)}_\lambda(c_i-\delta-m).
\tag{1}
\]

Define

\[
I_\delta(v)=\frac{(v-\alpha)(v+1)}{v(v+\delta)},\qquad
P_B(m)=\prod_{i,j=1}^k I_\delta(m+c_i-c_j).
\]

The same mixed Ext character, now summed over all pairs of added boxes, gives

\[
\frac{N^{(\delta)}_{\mu\mu}(m)N^{(\delta)}_{\lambda\lambda}(m)}
{N^{(\delta)}_{\mu\lambda}(m)N^{(\delta)}_{\lambda\mu}(m)}=P_B(m).
\]

Ext duality therefore gives the exact diagonal update

\[
\boxed{R_B(m)=(-1)^k A_B(m)A_B(-\delta-m)P_B(m).}
\tag{2}
\]

These are identities of rational functions before evaluating a mass or a contact. Factors in (1) can have canceling zeros and poles for adjacent added boxes.

## Fused regular factor

Let $H^{\rm phys}_{\lambda\mu}$ be the regular fused kernel in the physical integral-Jack/Nakajima normalization:

\[
H^{\rm phys}_{\lambda\mu}
=N^{(\delta)}_{\mu\mu}(0)G_{a,\lambda}G_{b,\mu}
\frac{N^{(\delta)}_{\mu\lambda}(3u-\delta)}
{N^{(\delta)}_{\mu\lambda}(2u)N^{(\delta)}_{\mu\lambda}(u-\delta)},
\qquad a+b=3.
\tag{3}
\]

Its diagonal is $G_{3,\lambda}$. The equal-block factors of the one-box note imply

\[
\frac{H^{\rm phys}_{\lambda\mu}}{G_{3,\lambda}}
=R_B(0)\frac{G_{b,\mu}}{G_{b,\lambda}}
\frac{A_B(3u-\delta)}{A_B(2u)A_B(u-\delta)}.
\tag{4}
\]

For $b=1$, the first two factors in (4) reduce to $R_B(-u)$. For $b=2$ they reduce to $R_B(-2u)R_B(-u)/R_B(u)$. Substituting (1)–(2) cancels all signs and yields

\[
\boxed{
\frac{H^{\rm phys}_{\lambda\mu}}{G_{3,\lambda}}
=\gamma_b(\delta,u)^k
\prod_{i=1}^k h_{b,\lambda}(\delta,c_i)
\prod_{i<j}\Omega_b(\delta,c_i-c_j;u).
}
\tag{5}
\]

The one-body factors are

\[
\gamma_1=I_\delta(-u),\qquad
\gamma_2=\frac{I_\delta(-2u)I_\delta(-u)}{I_\delta(u)},
\tag{6}
\]

\[
h_{1,\lambda}(\delta,z)
=\frac{Y_\lambda(z+u-\delta)Y_\lambda(z-3u)}{Y_\lambda(z-2u-\delta)},
\]

\[
h_{2,\lambda}(\delta,z)
=\frac{Y_\lambda(z+2u-\delta)Y_\lambda(z-3u)}{Y_\lambda(z-u-\delta)}
\frac{Y_\lambda(z-2u)Y_\lambda(z+u-\delta)}
{Y_\lambda(z-2u-\delta)Y_\lambda(z+u)}.
\tag{7}
\]

Here all profiles have parameter $\delta$. In the one-box notation, $h_b(z)=Y_\lambda(z)g_{ab,\lambda}(\delta,z)$ and $\gamma_b=\alpha p_b$.

For a general mass parameter $m$, set

\[
\Omega_m(\delta,d)=I_\delta(m+d)I_\delta(m-d).
\]

Then the two-body factors in (5) are

\[
\boxed{
\Omega_1(\delta,d;u)=\Omega_{-u}(\delta,d),\qquad
\Omega_2(\delta,d;u)=
\frac{\Omega_{-2u}(\delta,d)\Omega_{-u}(\delta,d)}{\Omega_u(\delta,d)}.
}
\tag{8}
\]

The subscript $b$ on the left labels the block size; the mass subscript $m$ on the right labels the elementary pair factor. Both factors are even in $d$ and independent of the background partition. Formula (5) is valid for every nested skew diagram. No vertical-strip property was used in its derivation.

## Pieri determinant

Now suppose $B$ is a vertical strip. Pad $\lambda$ to $L$ rows and set $c_i=\alpha\lambda_i-i+1$. The selected row set $I$ has size $k$ and contributes one box in each selected row. In the physical integral-Jack normalization the exact coefficient of $J_\mu^{(\alpha)}$ in $e_kJ_\lambda^{(\alpha)}$ is

\[
E_I=\prod_{i\in I}\frac1{c_i+L}
\prod_{\substack{i\in I\\j\notin I}}
\frac{c_i-c_j+1}{c_i-c_j}.
\tag{9}
\]

The [vertical-strip source proof](vertical-strip-source.md) establishes this formula, including the norm conversion. It is zero for illegal row selections. For initial independent addable corners, put $\tau_i=\operatorname{Res}_{z=c_i}T^{(\delta)}_\lambda(z)$. Then

\[
E_I=\prod_{i\in I}\tau_i
\prod_{\substack{i<j\\i,j\in I}}\frac{(c_i-c_j)^2}{(c_i-c_j)^2-1}.
\tag{10}
\]

At a vertical-chain contact, some apparent $\tau_i$ can vanish while a pair factor diverges. Equation (9), or the removable matrix-entry prescription in the source note, is the correct finite interpretation of (10). Individual zero and pole factors must not be specialized separately.

In particular, the matrix-element contraction is exactly

\[
\frac{H^{\rm phys}_{\lambda\mu}(e_k)^{\rm phys}_{\mu\lambda}}{G_{3,\lambda}}
=\gamma_b^k E_I\prod_{i\in I}h_{b,\lambda}(c_i)
\prod_{\substack{i<j\\i,j\in I}}\Omega_b(\delta,c_i-c_j;u).
\tag{11}
\]

This equation keeps the physical normalization explicit. In an orthonormal Hall basis the change of matrix-element normalization cancels between the two factors on the left. One must not retain the physical $H$ while substituting a Hall-normalized Pieri coefficient.

## Cauchy ratio

Define the normalized Cauchy pair and determinant by

\[
\Phi_c(d)=\frac{d^2}{d^2-c^2},\qquad
\mathscr D_c(c_1,\ldots,c_k)
=\det_{i,j}\left[\frac{c}{c+c_i-c_j}\right]
=\prod_{i<j}\Phi_c(c_i-c_j).
\tag{12}
\]

The determinant formula is initially taken at generic contents and $c$ and then continued rationally. Notice $\mathscr D_{-c}=\mathscr D_c$.

The elementary mass pair has the exact factorization

\[
\boxed{
\Omega_m(\delta,d)
=\frac{\Phi_m(d)\Phi_{m+\delta}(d)}
{\Phi_{m-\alpha}(d)\Phi_{m+1}(d)}.
}
\tag{13}
\]

Thus each all-pair mass factor in (11) is a ratio of four Cauchy determinants. At $\delta=0$ the reflection ratio in $b=2$ cancels, and the full pair factor combining (10) and (8) becomes

\[
\Phi_1(d)\Omega_b(0,d;u)
=\frac{\Phi_1(d)\Phi_{bu}(d)^2}
{\Phi_{bu+1}(d)\Phi_{bu-1}(d)}.
\]

Consequently

\[
\boxed{
\prod_{i<j}\Phi_1(c_i-c_j)\Omega_b(0,c_i-c_j;u)
=\frac{\mathscr D_1\mathscr D_{bu}^2}
{\mathscr D_{bu+1}\mathscr D_{bu-1}}.
}
\tag{14}
\]

The single unshifted determinant $\mathscr D_1$ is the Pieri measure. The mass dressing remains a determinant ratio. Equation (14) does not turn its reciprocal determinants into an ordinary operator inverse inside the original Ext trace.

## First explicit shape jet

Differentiate at fixed mass $m$ and fixed spectral difference $d$. Formula (13) gives

\[
\boxed{
\psi_m(d):=
\left.\partial_\delta\log\Omega_m(\delta,d)\right|_0
=\frac{2m}{d^2-m^2}
-\frac{2(m-1)}{d^2-(m-1)^2}.
}
\tag{15}
\]

Equivalently, it is $1/[(m+d)(m+d-1)]+1/[(m-d)(m-d-1)]$. For the fused block,

\[
\psi_b(d;u)=\psi_{-bu}(d)
+\mathbf1_{b=2}\bigl(\psi_{-u}(d)-\psi_u(d)\bigr).
\tag{16}
\]

Therefore the first explicit derivative of the mass pair product is its self-dual value times

\[
\sum_{i<j}\psi_b(c_i-c_j;u).
\tag{17}
\]

There is no three-body or higher-body insertion in this derivative. The one-body factors in (5) differentiate separately. The Cauchy factor $\Phi_1$ has no explicit shape dependence at fixed spectral variables. At fixed boxes, however, the contents themselves move with $\delta$; their motion is retained by the intrinsic profile and its residue contour. Equations (15)–(17) do not authorize omitting that motion in a fixed-partition derivative.

## Uniform local bound

Let $c_i=u\zeta_i$ and restrict all $\zeta_i$ to a fixed small disk $|\zeta_i|\le\rho$, where $2\rho$ is smaller than the least nonzero mass coefficient in (8). For $|u|$ sufficiently large and $\delta$ in a fixed small disk, all mass-pair denominators are uniformly separated from zero, including when two spectral variables coincide. Since $I_\delta(v)=1-\alpha/[v(v+\delta)]$,

\[
|\log\Omega_b(\delta,u(\zeta_i-\zeta_j);u)|
\le\frac{C}{|u|^2},\qquad
|\psi_b(u(\zeta_i-\zeta_j);u)|\le\frac{C}{|u|^2}.
\tag{18}
\]

The constant is independent of $k$ and of the selected contents on this domain. Hence the full mass dressing has bound $\exp(Ck^2/|u|^2)$, and its first logarithmic shape jet has bound $Ck^2/|u|^2$. For any fixed order in the Laurent expansion, its coefficient growth in $k$ is at most polynomial of an explicitly bounded degree.

All unshifted vertical-chain contacts lie in the Pieri determinant rather than in these mass factors. This is compatible with treating a fixed Laurent jet of the mass dressing as a finite two-body correction to a determinantal strip sum. It is not yet a uniform estimate for the entire connected trace when arbitrary $k$ and arbitrary common partitions are summed simultaneously; that step still requires the specified strip-current combination and its normalized profile trace.
