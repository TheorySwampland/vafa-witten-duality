# Odd-rank classical period

Date: 2026-11-15. Status: all-odd-rank evaluation of the complete classical first-response coefficient, awaiting independent review. This includes every odd prime rank. It does not determine the full higher-rank universal function from a blowup sum with more than two terms.

## Result

Fix an odd integer $r\ge3$, put $Q=q^r$, and write $P(Q)=\prod_{n\ge1}(1-Q^n)$. The complete first shape response has the expansion

\[
\frac{T_1}{Z_0}=r^2u^2\log P(Q)+uF_{r,+}(q)+O(u^{-1}),
\quad Z_0=P(Q)^{r^2u^2-1}.
\]

For $1\le b\le(r-1)/2$, put $a=r-b$ and define the degree-$r$ elliptic function

\[
\mathscr F_b(w)=w^b\left(\frac{\theta_Q(q^bw)}{\theta_Q(w)}\right)^r.
\]

Let $w_b(q)$ be its critical branch continued from $w_b(0)=-b/a$, and set

\[
Y_b(q)=(-1)^b\mathscr F_b(w_b(q)),\qquad
C_b=\frac{b^ba^a}{r^r}=Y_b(0).
\tag{1}
\]

Then the exact period is

\[
\boxed{
F_{r,+}(q)=-r^2\log P(q^r)
-\sum_{b=1}^{(r-1)/2}\log\frac{Y_b(q)}{C_b}.
}
\tag{2}
\]

All functions and logarithms are the holomorphic cusp germs. For $r=3$, (2) is precisely [the completed rank-three period](classical-period.md). Higher odd ranks involve one marked critical value for each complementary color-edge pair, rather than only the $b=1$ critical value.

## General profile and heat identity

The first-response calculations in [the ribbon trace](ribbon-trace.md), [the classical profile](classical-profile.md), and [the diagonal response](diagonal-response.md) hold at general rank. Use

\[
T(z)=rD_z\log\theta_Q(z),\quad T(z_\kappa)=\kappa,\quad
p_\kappa=DT(z_\kappa),\quad
X_b(\kappa)=q^b\frac{z_{\kappa+b}}{z_\kappa}.
\]

The same annular proof as in [the profile Ward equation](profile-ward-equation.md) gives

\[
z_\kappa=\frac{\mathcal Y(\kappa)}{\mathcal Y(\kappa-r)},\qquad
z_{r-\kappa}=z_\kappa^{-1},\qquad p_{r-\kappa}=p_\kappa.
\tag{3}
\]

In intrinsic coordinates the complete first coefficient is

\[
F_{r,+}=-\sum_{b=1}^{r-1}\operatorname{Res}_{\kappa=0}\operatorname{Li}_2(X_b)
-2\sum_{j=1}^{r-1}U_j(Q)-r\log P(Q).
\tag{4}
\]

Here $U_j$ is the same hook functional as in the rank-three calculation, with $T=rD\log\theta_Q$. Write

\[
V_j=\operatorname{CT}_{z,w}\frac{(DT(z))^2}{j-T(z)-T(w)},
\qquad V_\Sigma=\sum_{j=1}^{r-1}V_j,
\]

\[
W_{ij}(\kappa)=\frac{(p_{\kappa+j}-p_{\kappa+i})^2}{p_{\kappa+i}p_{\kappa+j}},
\qquad \rho(X)=\frac X{1-X}.
\]

The general heat equation is

\[
D_qT=(T-r/2)DT+(r/2)D^2T.
\]

Consequently, with the same integrations by parts as at rank three,

\[
\boxed{
D_q[-\operatorname{Res}\operatorname{Li}_2(X_b)]
=\frac r2\operatorname{Res}\rho(X_b)W_{0b},
\qquad
D_qU_j=-\frac r2V_j.
}
\tag{5}
\]

## Complementary neck pair

Choose $(r-1)/2<\gamma<r/2$ and $\eta=q^\gamma$ for small positive $q$. Then $\sqrt Q\ll\eta$, while $\eta\ll q^b$ for every $b\le(r-1)/2$. Across the central inverse cut,

\[
z_\kappa^-=Qz_{\kappa+r}^+,\qquad
X_b^-(\kappa)=X_{r-b}^+(\kappa+b)^{-1}.
\tag{6}
\]

The two-sheet neck has no physical zero on either bank. The neighboring critical equation is $\kappa=T(q^bz_{\kappa+b})$. For $b<r/2$ its nearby solution satisfies $\kappa\sim rbq^b/(r-b)$; for $b>r/2$ it satisfies $\kappa\sim-r(r-b)q^{r-b}/b$. Thus a complementary pair has equal-order, oppositely located critical values, both outside $\eta$ on their respective sheets. The same holomorphic-differential and reflection argument used in the classical-period proof therefore gives

\[
\boxed{
I_b^{\rm neck}+I_{r-b}^{\rm neck}
=-\operatorname{Res}W_{0b},
\qquad I_b=\operatorname{Res}\rho(X_b)W_{0b}.
}
\tag{7}
\]

This is one identity for each complementary pair, with no repeated middle edge because $r$ is odd.

On the inner circle, uniformly,

\[
X_b(\kappa)=\frac{rb}{r-b}\frac{q^b}{\kappa}(1+o(1)).
\]

For $b<r/2$ it has large modulus and winding $-1$; for $b>r/2$ it is small. The fixed outer circle has small $X_b$ for every $b$. Thus each $b<r/2$ has exactly one marked physical zero in the annulus, and its complement has none. At that zero, $z_\kappa=q^bw_b$ and $z_{\kappa+b}=w_b$. Set

\[
\Delta_b=DT(q^bw_b)-DT(w_b).
\]

Its residue in the $b$th heat integral is $-\Delta_b$. Hence

\[
\sum_{b=1}^{r-1}I_b^{\rm outer}
=-\sum_{b=1}^{(r-1)/2}\operatorname{Res}W_{0b}
-\sum_{b=1}^{(r-1)/2}\Delta_b.
\tag{8}
\]

## General pure NO identity

The rank-three double-contour proof extends with no change of principle. Put $\mathsf S(Q)=\sum_{n\ge1}nQ^n/(1-Q^n)$ and $A_j=\operatorname{CT}_z p_{T(z)+j}$. Then

\[
\operatorname{Res}W_{0j}=A_j+V_j+V_{r-j}.
\]

Enlarging the auxiliary $w$ contour by $Q^{-1}$ in $(DT(w))^2/[T(w)-T(z)-j]$ crosses its principal root and the theta pole. In logarithmic local coordinates,

\[
T(e^s)=\frac rs+\frac r2+\frac{rE_2(Q)}{12}s+O(s^3).
\]

The pole residue at spectral value $\xi=T(z)+j$ is

\[
\frac{(\xi-r/2)^2}{r}-\frac r4E_2(Q).
\]

Using $\operatorname{CT}T^2=-2r^2\mathsf S(Q)$, its average is $j^2/r-j+4r\mathsf S(Q)$. Therefore

\[
\boxed{
A_j-V_j-V_{r-j}=\frac{j(r-j)}r-4r\mathsf S(Q),
}
\]

\[
\boxed{
\operatorname{Res}W_{0j}
=2(V_j+V_{r-j})+\frac{j(r-j)}r-4r\mathsf S(Q).
}
\tag{9}
\]

Summing over one representative from each complementary pair gives

\[
\sum_{b=1}^{(r-1)/2}\operatorname{Res}W_{0b}
=2V_\Sigma+\frac{r^2-1}{12}-2r(r-1)\mathsf S(Q).
\tag{10}
\]

## Critical-value integration

The function $\mathscr F_b$ in (1) is elliptic because $Q=q^r$. Its divisor is $r[q^{r-b}]-r[1]$, and its critical equation is

\[
b+T(q^bw)-T(w)=0.
\]

The chosen critical point is simple at $q=0$, so $w_b$ and the nonzero $Y_b$ are holomorphic for small $q$. The critical-point motion drops out of its logarithmic nome derivative. The heat equation then gives the exact identity

\[
\boxed{
D_q\log Y_b=\frac{b(r-b)}2+\frac r2\Delta_b.
}
\tag{11}
\]

Substituting (5), (8), and (10) into the derivative of (4) yields

\[
D_qF_{r,+}
=r^3\mathsf S(Q)-\frac{r(r^2-1)}{24}
-\frac r2\sum_{b=1}^{(r-1)/2}\Delta_b.
\]

Since $\sum_{b=1}^{(r-1)/2}b(r-b)/2=r(r^2-1)/24$, equation (11) reduces this to

\[
D_qF_{r,+}=-r^2D_q\log P(Q)
-\sum_{b=1}^{(r-1)/2}D_q\log Y_b.
\]

The cusp values $F_{r,+}(0)=0$ and $Y_b(0)=C_b$ prove (2).

## Critical ratio and geometric scope

The elliptic involution gives

\[
\mathscr F_b(w)\mathscr F_b(q^{r-b}/w)=q^{b(r-b)}.
\tag{12}
\]

Thus its small and large critical values have product $q^{b(r-b)}$. The natural marked ratio for this complementary pair is $q^{b(r-b)/2}/Y_b$; the exponent is an integer when $r$ is odd. Also

\[
\prod_{b=1}^{(r-1)/2}C_b
=\frac{\prod_{j=1}^{r-1}j^j}{r^{r(r-1)/2}}.
\tag{13}
\]

If a geometric exceptional contribution is normalized as

\[
\kappa_r q^{r(r^2-1)/24}P(Q)^{r^2}e^{F_{r,+}},
\]

then (2) evaluates it exactly as

\[
\kappa_r\left(\prod_bC_b\right)
\prod_{b=1}^{(r-1)/2}\frac{q^{b(r-b)/2}}{Y_b}.
\tag{14}
\]

The finite geometric prefactor $\kappa_r$ must be established in that flux calculation; it is not inferred from the rank-three value. At rank three it is $27/4=C_1^{-1}$, so (14) is the single ratio used in the completed quadratic proof. At larger odd ranks, even a fully evaluated maximal exceptional ratio does not determine the universal series from a blowup sum containing further flux terms.

For even rank, the middle edge $b=r/2$ lies at the profile scale $q^{r/2}=\sqrt Q$. Its critical point $w=-1$ places a physical zero on the central two-sheet neck, so (7) cannot be used without a separate residue analysis. No even-rank extension is claimed here. The all-odd-rank period (2), including every odd prime, is independent of that unresolved middle-edge case.
