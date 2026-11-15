# Explicit Ext-ratio variation

Date: 2026-11-15. Status: exact operator formula, awaiting independent review. Its remaining trace has not been evaluated or proved convergent.

## Result

The operator \(H_1\) left in [the same-edge response](same-edge-response.md) can be specified entirely in terms of known Ext vertices, creation and annihilation currents, and the explicit Jack connection. Formula (8) below is the genuine fixed-basis derivative. It does not replace an entrywise ratio by an operator inverse.

The orthonormal Hall gauge is convenient for this expression. In that gauge the zero-Ext second derivative is \(C^2-C\), whereas the physical Nakajima gauge in the same-edge note gives \(C^2-2C\). The change is compensated by the corresponding change of \(H_1\); the full trace is identical.

## Vertex normalization

Set \(u=1/s\), \(\delta=\beta+1\), and \(\theta=(1-\delta)^{-1}\). After a fixed degree rescaling, let

\[
C=\sum_{n>0}\frac{\alpha_{-n}}n,
\qquad A=\sum_{n>0}\frac{\alpha_n}n,
\qquad [\alpha_n,\alpha_{-n}]=n.
\]

Write \(N_{\rm bos}=\sum_{n>0}\alpha_{-n}\alpha_n/n\). The Jack inner product is transported to the Hall inner product by \(\theta^{-N_{\rm bos}/2}\). The normalized Ext operator of physical mass parameter \(t\), whose fixed-point matrix is \(N_{\mu\lambda}(t)/N_{\mu\mu}(0)\), becomes

\[
\boxed{
\mathcal V_t(\theta)
=\exp\left[-\left(\sqrt\theta-\theta^{-1/2}+tu\sqrt\theta\right)C\right]
\exp\left(tu\sqrt\theta A\right).
}
\tag{1}
\]

This follows by applying the [Carlsson–Okounkov Jack identity](https://arxiv.org/html/0801.2565v3#S2.SS3) with \(m=t/z\), taking its adjoint, and performing the metric and degree rescalings. In the physical fixed symmetric-function gauge, the corresponding expression is

\[
\exp[-(\theta-1+tu\theta)C]\exp(tuA).
\]

Conjugation by \(\theta^{-N_{\rm bos}/2}\) gives (1). At the self-dual point,

\[
V_j:=\mathcal V_j(1)=e^{-juC}e^{juA},
\qquad (V_j)_{\lambda\lambda}=D_\lambda(ju).
\]

The sign of \(j\) is retained off the diagonal even though the diagonal weight is even.

## Physical parameter derivative

The fused same-edge kernel contains parameters \(t=j-cs\delta\), where \(c=0\) or \(1\). Differentiating (1) at \(\delta=0\) gives the explicit fixed-Hall-space variation

\[
\boxed{
P_{j,c}
=-\left(1+\frac{ju}{2}-c\right)CV_j
+\left(\frac{ju}{2}-c\right)V_jA.
}
\tag{2}
\]

The zero-Ext operator is

\[
K_0(\delta)=e^{-(\sqrt\theta-\theta^{-1/2})C},
\quad K_0'(0)=-C,
\quad K_0''(0)=C^2-C.
\tag{3}
\]

All current products in (2) are genuine operator products, with their usual sums over intermediate partitions.

## Moving Jack matrix

Let \(S(\delta)\) be the matrix of orthonormal Jack vectors transported to Hall space, with \(S(0)=1\), and put \(\Omega=S'(0)\). The [Jack connection](jack-connection.md) gives

\[
\Omega=\frac12\bigl((N_{\rm bos})_<-(N_{\rm bos})_>\bigr),
\]

where the strict triangular parts use dominance order. Therefore the derivative of the moving-Jack matrix of the normalized Ext factor is

\[
\boxed{D_{j,c}=P_{j,c}+[V_j,\Omega].}
\tag{4}
\]

The connection has an explicit four-fermion kernel. For occupied inner positions \(b,b+h\) and outer positions \(b-n,b+h+n\), \(h,n>0\), set

\[
X_{b,h,n}=\psi_{b+h+n}\psi_{b-n}\psi_b^*\psi_{b+h}^*.
\]

Then

\[
\Omega=\frac12\sum_{b\in\mathbb Z}\sum_{h,n>0}
\frac{h}{n(n+h)}(X_{b,h,n}^{\dagger}-X_{b,h,n}).
\tag{5}
\]

The scalar double Fourier series is explicitly

\[
\sum_{h,n>0}\frac{h}{n(n+h)}x^hy^n
=-\frac{x}{1-x}\log(1-y)
-\frac{x\log(1-y)-y\log(1-x)}{x-y},
\]

with the removable diagonal understood. Thus (4) includes a concrete connection kernel, rather than an unspecified derivative of eigenvectors.

## Hadamard derivative

The orthonormalization factors cancel from the fused matrix. At \(\delta=0\), its row \(\lambda\), column \(\mu\) is

\[
(H_0)_{\lambda\mu}
=g_a(\lambda)g_b(\mu)
\frac{(V_3)_{\mu\lambda}}
{(V_2)_{\mu\lambda}(V_1)_{\mu\lambda}},
\qquad (a,b)=(1,2)\text{ or }(2,1),
\tag{6}
\]

where

\[
g_1(\lambda)=(V_{-1})_{\lambda\lambda},
\qquad
g_2(\lambda)=
\frac{(V_{-2})_{\lambda\lambda}(V_{-1})_{\lambda\lambda}}
{(V_1)_{\lambda\lambda}}.
\]

The formula is initially taken at generic \(u\), then as a rational identity. Let

\[
\ell_1(\lambda)=\frac{(D_{-1,0})_{\lambda\lambda}}{(V_{-1})_{\lambda\lambda}},
\]

\[
\ell_2(\lambda)=
\frac{(D_{-2,0})_{\lambda\lambda}}{(V_{-2})_{\lambda\lambda}}
+\frac{(D_{-1,0})_{\lambda\lambda}}{(V_{-1})_{\lambda\lambda}}
-\frac{(D_{1,0})_{\lambda\lambda}}{(V_1)_{\lambda\lambda}}.
\]

Differentiating the entrywise fused kernel gives the moving-basis derivative

\[
\begin{aligned}
\mathcal D_{\lambda\mu}
=(H_0)_{\lambda\mu}\Bigg[&\ell_a(\lambda)+\ell_b(\mu)
+\frac{(D_{3,1})_{\mu\lambda}}{(V_3)_{\mu\lambda}}\\
&-\frac{(D_{2,0})_{\mu\lambda}}{(V_2)_{\mu\lambda}}
-\frac{(D_{1,1})_{\mu\lambda}}{(V_1)_{\mu\lambda}}\Bigg].
\end{aligned}
\tag{7}
\]

The two values \(c=1\) are essential: they differentiate the actual parameters \(3-\eta\) and \(1-\eta\). Since \(\mathcal D\) is still in the moving Jack basis, the genuine fixed-basis class variation is

\[
\boxed{H_1=\mathcal D-[H_0,\Omega].}
\tag{8}
\]

Equations (2), (4), (6)–(8) are an explicit operator formula for the entire remaining first class variation. Each quotient in (6)–(7) is an entrywise scalar quotient. No quotient there denotes composition with a vertex inverse.

## Gauge consistency

The physical gauge in [the same-edge note](same-edge-response.md) has \(K_0''=C^2-2C\). Transporting its metric to Hall space changes

\[
H_1^{\rm Hall}=H_1^{\rm phys}-\frac12[N_{\rm bos},H_0],
\]

and changes \(K_0''\) by \(+C\), since \([N_{\rm bos},C]=C\). In the full second block trace the two changes cancel by cyclicity. Thus using (8) together with (3) gives the same physical response as the earlier formula.

For clarity, the remaining same-edge contribution after the connected double-creation term is

\[
\operatorname{CT}_{u=\infty}
\left[
\frac{\operatorname{Tr}(q^{aN}H_1q^{bN}C)}{Z_0}
+A_0F_{ab}
\right],
\tag{9}
\]

because the extra term proportional to the first ribbon trace has zero Laurent constant. Formula (9) uses the Hall-gauge \(H_1\) of (8); the complete trace is gauge-independent as just shown.

## Remaining evaluation

The currents in (2) insert one ribbon; the connection (5) changes at most two Maya particles. Therefore substitution into (7) produces explicit finite-move matrix sums at each fixed degree. This is substantially more specific than an unknown geometric derivative.

It is not yet a convergence proof. The inverse entries in (7), zero-energy connection sums, and contact configurations must be converted together into rational profile contours with correct signs and chambers. Counting the number of transfers or quoting the convergence of the scalar Fourier kernel alone does not justify that conversion or its normalized large-mass finite part. This evaluation is the remaining analytic step for the complete same-edge sector.
