# Two-box Jack Pieri kernel

Date: 2026-11-15. Status: exact generic-parameter identities, awaiting independent review. These identify the current/Pieri part of a two-box contour; the physical Ext dressing must still be retained when applying them.

## Normalization

Put \(\alpha=1-\delta\), with anisotropic box content

\[
c(i,j)=\alpha(j-1)-(i-1).
\]

Use the integral Jack basis \(J_\lambda^{(\alpha)}\), whose degree-two elements are \(J_{(2)}=p_1^2+\alpha p_2\) and \(J_{(1,1)}=p_1^2-p_2\). Let

\[
T_\lambda(z)=
\frac{\prod_{r\in\mathcal R_\lambda}(z-c_r+\delta)}
{\prod_{s\in\mathcal A_\lambda}(z-c_s)},
\qquad
\tau_s^\lambda=\operatorname{Res}_{z=c_s}T_\lambda(z).
\]

This is the transition resolvent of [Mickler–Moll, Theorem 2.2](https://arxiv.org/html/2211.01586v2#S2.SS2). The one-box Jack Pieri rule, in this integral normalization, is

\[
p_1J_\lambda=\sum_{s\in\mathcal A_\lambda}\tau_s^\lambda J_{\lambda+s}.
\tag{1}
\]

For comparison, if \(J_\lambda=h_\lambda^{(\alpha)}P_\lambda\), where \(P\) is monic and \(h_\lambda^{(\alpha)}=\prod_{\square\in\lambda}(\alpha A_\lambda+\ell_\lambda+1)\), its monic Pieri coefficient is \(h_{\lambda+s}^{(\alpha)}\tau_s^\lambda/h_\lambda^{(\alpha)}\). This is the one-box specialization of [Stanley's Jack Pieri formula, Theorem 6.1](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf), rewritten using the corner product.

## Ordered path formula

Consider an ordered legal path

\[
\lambda\xrightarrow{s}\lambda+s\xrightarrow{t}\mu,
\qquad d=c_t-c_s,
\]

and put \(P(s,t)=\tau_s^\lambda\tau_t^{\lambda+s}\). Then the exact coefficients are

\[
\boxed{
[J_\mu](p_1^2J_\lambda)=\sum_{(s,t):\lambda+s+t=\mu}P(s,t),
}
\tag{2}
\]

\[
\boxed{
[J_\mu](p_2J_\lambda)=\sum_{(s,t):\lambda+s+t=\mu}\frac d\alpha P(s,t),
}
\tag{3}
\]

\[
\boxed{
[J_\mu](e_2J_\lambda)=\sum_{(s,t):\lambda+s+t=\mu}
\frac{\alpha-d}{2\alpha}P(s,t).
}
\tag{4}
\]

Here \(e_2=(p_1^2-p_2)/2\) is multiplication by the elementary symmetric function, not an affine-Yangian mode with a similar name. Horizontal and vertical dominoes have one legal order, while a disconnected two-box skew shape has two.

For a short operator proof, define \(D_j=j\partial_{p_j}\) and

\[
\mathscr U=\sum_{j\ge1}p_{j+1}D_j,
\]

\[
\mathcal H_2=
\sum_{i,j\ge1}p_ip_jD_{i+j}
+\alpha\sum_{i,j\ge1}p_{i+j}D_iD_j
+(\alpha-1)\sum_{k\ge1}(k-1)p_kD_k.
\]

The spectral Hamiltonian has eigenvalue \(2\sum_{\square\in\lambda}c(\square)\); see [Thibon, equations (131) and (138)](https://arxiv.org/html/2609.10284v1#S7). Direct commutation gives

\[
[\mathcal H_2,p_1]=2\alpha\mathscr U,
\qquad [\mathscr U,p_1]=p_2.
\]

Consequently \(\mathscr U\) has one-box matrix coefficient \((c_s/\alpha)\tau_s^\lambda\). In the commutator \(\mathscr U p_1-p_1\mathscr U\), the two placements of \(\mathscr U\) along the same ordered path contribute \((c_t-c_s)/\alpha\), proving (3). Equations (2) and (4) follow from (1) and the elementary identity for \(e_2\). Thus no separate higher-degree Pieri calculation is required.

## Initial-profile kernel

Adding one box changes the corner profile by the local four-factor ratio:

\[
T_{\lambda+s}(z)
=T_\lambda(z)\,\mathcal R(z-c_s),
\qquad
\mathcal R(d)=\frac{d(d+\delta)}{(d-\alpha)(d+1)}.
\tag{5}
\]

For a second corner already addable to \(\lambda\), this gives \(\tau_t^{\lambda+s}=\tau_t^\lambda\mathcal R(d)\). For a newly created corner, its transition weight is the corresponding residue of the right side of (5).

Thus the three initial-profile double-contour kernels, multiplying \(T_\lambda(z_1)T_\lambda(z_2)\) with \(d=z_2-z_1\), are

\[
\boxed{
\begin{aligned}
\mathcal K_{p_1^2}(d)&=\frac{d(d+\delta)}{(d-\alpha)(d+1)},\\
\mathcal K_{p_2}(d)&=\frac{d^2(d+\delta)}{\alpha(d-\alpha)(d+1)},\\
\mathcal K_{e_2}(d)&=-\frac{d(d+\delta)}{2\alpha(d+1)}.
\end{aligned}
}
\tag{6}
\]

The residue prescription takes \(z_1\) at an addable corner of \(\lambda\), then \(z_2\) at the addable corners of \(\lambda+s\), equivalently at the uncancelled initial and created poles of (5). A vanished numerator removes an illegal created corner. The old corner \(z_2=z_1\) is cancelled. The only possible created differences are \(d=\alpha\) and \(d=-1\); the opposite contacts \(d=-\alpha,1\) are not poles of these kernels.

Formula (6) is regular at the Schur parameter \(\delta=0\). It has no explicit \(1/\delta\) singularity. Any physical two-box dressing can be included in these ordered residues only after matching its normalization and dependence on the two paths; the Pieri identities do not discard that dressing.

## Disconnected box pair

Suppose both boxes \(s,t\) are addable before either is inserted. Their two orders give

\[
\boxed{
[J_{\lambda+s+t}](e_2J_\lambda)
=\tau_s^\lambda\tau_t^\lambda\frac{d^2}{d^2-1},
}
\tag{7}
\]

\[
\boxed{
[J_{\lambda+s+t}](p_2J_\lambda)
=-\tau_s^\lambda\tau_t^\lambda
\frac{2\delta d^2}{(d^2-\alpha^2)(d^2-1)}.
}
\tag{8}
\]

These follow by adding the two values \(\mathcal K(d)+\mathcal K(-d)\) in (6). In particular, the disconnected \(p_2\) coefficient is proportional to \(\delta\) and vanishes in the Schur specialization, as required by the usual ribbon rule. Its first anisotropy derivative can nevertheless contribute to a second-response calculation.

The corresponding unordered \(p_1^2\) coefficient is

\[
\tau_s^\lambda\tau_t^\lambda
\frac{2d^2(d^2-\alpha-\delta^2)}{(d^2-\alpha^2)(d^2-1)}.
\]

## Domino contact

For a horizontal domino, the second box is created at \(c_s+\alpha\). The contribution is

\[
[J_\mu](p_2J_\lambda)
=\frac{\alpha}{\alpha+1}\tau_s^\lambda T_\lambda(c_s+\alpha),
\qquad
[J_\mu](e_2J_\lambda)=0.
\tag{9}
\]

For a vertical domino, the second box is created at \(c_s-1\), and

\[
\boxed{
[J_\mu](p_2J_\lambda)
=\frac1{\alpha+1}\tau_s^\lambda T_\lambda(c_s-1),
\qquad
[J_\mu](e_2J_\lambda)
=-\frac12\tau_s^\lambda T_\lambda(c_s-1).
}
\tag{10}
\]

These are the residues of (6) at \(d=\alpha,-1\), respectively. They automatically vanish if the proposed second box is not legal, because the profile has the cancelling zero there.

## Gauge conversion

Replacing \(J_\lambda\) by any scalar-normalized Jack basis \(\widehat J_\lambda=b_\lambda J_\lambda\) multiplies every two-box matrix coefficient by \(b_\lambda/b_\mu\). The product of two one-box coefficients acquires the same factor because the intermediate normalization cancels. Therefore the relative path multipliers \(d/\alpha\) and \((\alpha-d)/(2\alpha)\) are unchanged. This makes (3)–(4) directly transferable to the orthonormal Hall gauge after its endpoint norms are included.

The formulas above separate disconnected two-box terms from the legal vertical and horizontal contacts at generic Jack parameter. They provide the exact current kernel required for an external-size-two construction; no all-size convergence conclusion is asserted here.
