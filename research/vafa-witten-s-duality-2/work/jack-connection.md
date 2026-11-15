# Jack connection at the Schur point

Date: 2026-11-15. Status: new exact operator reduction, awaiting independent review. This supplies the basis-variation term required by the same-edge second-response calculation; it does not alone evaluate the dressed partition sum.

## Result

Let \(\mathcal N=\sum_{n>0}\alpha_{-n}\alpha_n/n\), acting on power sums by their number of factors. The infinitesimal change of the orthonormal Jack basis, transported isometrically to the Hall Fock space, is

\[
\boxed{\Omega=\frac12(\mathcal N_<-\mathcal N_>),}
\tag{1}
\]

where the subscripts denote strict dominance-triangular parts in the Schur basis. The connection is skew-adjoint. It has an explicit four-fermion formula with elementary coefficients, given in (5).

For the normalized pure-creation zero-Ext operator, the second derivative at the Schur point includes a commutator with this connection. With \(\theta=-\epsilon_1/\epsilon_2=(1-\delta)^{-1}\), \(\delta=\beta+1\), it is

\[
\boxed{C^2+C+2[C,\Omega],}
\tag{2}
\]

where \(C=\log E\) is the creation-current combination in the Carlsson–Okounkov normalization. Physical fixed-point Euler factors and the remaining fused Ext ratios must still be included when applying (2) to the complete same-edge weight.

## Metric derivation

The Jack convention in [Carlsson–Okounkov, §2.3](https://arxiv.org/html/0801.2565v3#S2.SS3) is

\[
\langle p_\rho,p_\sigma\rangle_\theta
=\delta_{\rho\sigma}z_\rho\theta^{-\ell(\rho)}.
\]

Relative to the Hall inner product at \(\theta=1\), the metric is therefore \(G_\theta=\theta^{-\mathcal N}\). Let \(P_\lambda^{(\theta)}\) be monic Jack polynomials. Their dominance triangularity gives

\[
\left.\partial_\theta P_\lambda^{(\theta)}\right|_1
=\sum_{\mu<\lambda}U_{\mu\lambda}s_\mu.
\]

Differentiate the Jack orthogonality relation. Since \(G'_1=-\mathcal N\), it gives

\[
U_{\mu\lambda}+U_{\lambda\mu}=\mathcal N_{\mu\lambda}.
\]

Hence \(U_{\mu\lambda}=\mathcal N_{\mu\lambda}\) when \(\mu<\lambda\), and zero in the opposite direction. Incomparable matrix elements vanish. The derivative of the squared norm is \(-\mathcal N_{\lambda\lambda}\), so the unit-norm Jack vector has derivative

\[
\sum_{\mu<\lambda}\mathcal N_{\mu\lambda}s_\mu
+\frac12\mathcal N_{\lambda\lambda}s_\lambda.
\]

Transport to the fixed Hall space by the isometry \(G_\theta^{1/2}=\theta^{-\mathcal N/2}\). Its derivative subtracts \(\mathcal N/2\), proving (1). No choice of an eigenvalue denominator or resolution of a degenerate Calogero–Sutherland eigenvalue is needed.

## Pure-creation operator

At zero Ext mass, Corollary 5 of the cited source gives the transpose of \((E^*)^{\theta-1}\), hence the pure creation operator \(E^{\theta-1}\), after the fixed-point normalization. Put \(C=\log E\); it is linear in creation Heisenberg modes. Conjugating to the fixed Hall space gives

\[
G_\theta^{1/2}E^{\theta-1}G_\theta^{-1/2}
=\exp\bigl((\sqrt\theta-\theta^{-1/2})C\bigr),
\]

because \([\mathcal N,C]=C\). If \(\tau=\log\theta\), its coefficient is \(2\sinh(\tau/2)=\tau+O(\tau^3)\). Conjugating this operator into the moving orthonormal Jack basis therefore gives second \(\tau\)-derivative

\[
C^2+2[C,\Omega].
\tag{3}
\]

In the arm-normalized convention \(\theta=-\epsilon_1/\epsilon_2=-1/\beta\), one has \(\tau=\delta+\delta^2/2+O(\delta^3)\), yielding (2). Spectral degree phases or the sign convention for \(E\) change the corresponding creation-current coefficients explicitly; they do not remove the connection term.

## Four-fermion formula

Use integer Maya modes with \(\{\psi_i,\psi_j^*\}=\delta_{ij}\), and currents

\[
\alpha_{-n}=\sum_i\psi_{i+n}\psi_i^*,\qquad
\alpha_n=\sum_i\psi_{i-n}\psi_i^*.
\]

For \(b\in\mathbb Z\), \(h,n>0\), set

\[
X_{b,h,n}=
\psi_{b+h+n}\psi_{b-n}\psi_b^*\psi_{b+h}^*.
\]

It replaces the inner occupied pair \((b+h,b)\) by the outer pair \((b+h+n,b-n)\). The latter configuration dominates the former, independently of the unchanged background positions. Normal ordering \(\alpha_{-n}\alpha_n\) shows that the two paths producing this pair change have transfers \(n\) and \(n+h\), with opposite fermionic signs. Thus

\[
\mathcal N_{\rm offdiag}
=\sum_{b\in\mathbb Z}\sum_{h,n>0}
\left(\frac1n-\frac1{n+h}\right)(X_{b,h,n}+X_{b,h,n}^*).
\tag{4}
\]

There is one such unordered pair-change representation for each nonzero off-diagonal transition. Pauli exclusion automatically removes moves with occupied targets. Dominance orientation in (1) gives

\[
\boxed{
\Omega=\frac12\sum_{b\in\mathbb Z}\sum_{h,n>0}
\frac{h}{n(n+h)}(X_{b,h,n}^*-X_{b,h,n}).
}
\tag{5}
\]

These expressions are coefficientwise finite on each energy subspace. The diagonal normal-ordering term in \(\mathcal N\) drops out of \(\Omega\).

## Explicit contour kernel

The positive-mode coefficient in (5) has the generating function

\[
\boxed{
\mathcal G(x,y)=\sum_{h,n>0}\frac{h}{n(n+h)}x^hy^n
=-\frac{x}{1-x}\log(1-y)
-\frac{x\log(1-y)-y\log(1-x)}{x-y}.
}
\tag{6}
\]

The apparent singularity at \(x=y\) is removable, and the function is holomorphic on \(|x|,|y|<1\). This follows either by summing \(1/n-1/(n+h)\), or by integrating the geometric series for the second term. In particular, the mode coefficients are bounded by \(1/n\).

With formal fields \(\psi(z)=\sum_i\psi_i z^i\) and \(\psi^*(z)=\sum_i\psi_i^*z^{-i}\), the coefficient of \(x^hy^n\) in

\[
\operatorname{CT}_z
\psi(z)\psi(z/y)\psi^*(zx/y)\psi^*(z/x)
\]

is \(\sum_b X_{b,h,n}\). Equation (6) therefore gives a scalar constant-term kernel for the full connection, together with the adjoint expression. It is not an unspecified sum over Jack-basis derivatives.

If \(C=\sum_{L>0}c_L\alpha_{-L}\), then

\[
[\alpha_{-L},\psi_i]=\psi_{i+L},\qquad
[\alpha_{-L},\psi_i^*]=-\psi_{i-L}^*.
\]

Hence \([C,\Omega]\) is again a four-fermion operator, with possible one-transfer contact contractions. In field form the commutator multiplies the quartic product by

\[
\sum_{L>0}c_L(z_1^{-L}+z_2^{-L}-z_3^{-L}-z_4^{-L}).
\tag{7}
\]

For a graded creation current with \(c_L=q^{bL}/L\), this is an explicit combination of four logarithms. Its series converges for sufficiently small \(|q|\) on fixed nonzero spectral contours. The connection term therefore has a controlled logarithmic mode kernel and supports at most two Maya transfers, as required by the second-order zero-Ext expansion.

The remaining same-edge problem is the dressing of (2), including its connection contribution, by the other generic-shape Ext factors and normalization. Equations (5)–(7) make the basis variation concrete; they do not justify replacing entrywise Ext ratios by ordinary operator inverses or omitting derivatives of the dressing.
