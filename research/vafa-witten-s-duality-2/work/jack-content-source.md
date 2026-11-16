# Jack content operator comparison

Date: 2026-11-15. Status: source matching and a derived connection identity; no evaluation of the external one-box quartic trace.

This source comparison remains valid, while the complete all-background one-box target is subsequently evaluated and bounded by the generic transition contour in [the one-box Lax-response note](one-box-lax-response.md).

## Applicable source

[Thibon, arXiv:2609.10284v1](https://arxiv.org/html/2609.10284v1) constructs Jack content Hamiltonians. Equation (183) gives their complete diagonal generating series. Propositions 10.1–10.2 identify the first affine-Yangian modes and give explicit normal ordering through the second raising/lowering modes. The conclusion distinguishes these formulas from the still-unsupplied general closed normal ordering of higher currents.

Two convention changes matter here. The source uses \(\langle p_\rho,p_\rho\rangle_\alpha=z_\rho\alpha^{\ell(\rho)}\), so its parameter is \(\alpha=\theta^{-1}=1-\delta\) in [the regular variation](regular-variation.md). Its multiplication Hamiltonian is the Hall adjoint of its ordinary-Jack spectral Hamiltonian. Neither conversion can be omitted when comparing with the physical connection \(\Omega\).

The source does not give a Jack-parameter derivative of the fused entrywise Ext quotient, nor a theorem evaluating its NO trace. Its finite current formulas therefore do not directly establish the all-\(Q\) one-box target in [the quartic assembly](quartic-assembly.md).

## Connection identity

There is nevertheless a concrete operator consequence. Put

\[
\mathsf A=\sum_{i,j\ge1}p_i p_jD_{i+j},\qquad
\mathsf B=\sum_{i,j\ge1}p_{i+j}D_iD_j,\qquad
\mathsf N_1=\sum_{k\ge1}(k-1)p_kD_k,
\]

where \(D_k=k\partial_{p_k}\), and let \(\mathsf K=\mathsf A+\mathsf B\). The source's ordinary-Jack spectral Hamiltonian is

\[
\mathcal H_2(\alpha)=\mathsf A+\alpha\mathsf B+(\alpha-1)\mathsf N_1.
\]

Its eigenvalue is \(2\sum_{(i,j)\in\lambda}(\alpha(j-1)-(i-1))\). Transport to the fixed Hall space by \(\alpha^{N_{\rm bos}/2}\), where \(N_{\rm bos}\) counts power-sum factors. Since \(\mathsf A\) raises that count by one and \(\mathsf B\) lowers it by one, the transported operator is

\[
\widetilde{\mathcal H}_2(\alpha)
=\sqrt\alpha\,\mathsf K+(\alpha-1)\mathsf N_1.
\]

At \(\delta=0\), differentiating \(\alpha=1-\delta\) gives

\[
\left.\partial_\delta\widetilde{\mathcal H}_2\right|_0
=-\frac12\mathsf K-\mathsf N_1.
\]

Let \(S(\delta)\) be the transported orthonormal Jack basis, with \(S(0)=1\), \(S'(0)=\Omega\). Differentiate
\(\widetilde{\mathcal H}_2S=S\Lambda\). The spectral derivative is
\(\Lambda'_\lambda=-2n(\lambda')\), while \(\mathsf K_\lambda=2(n(\lambda')-n(\lambda))\). Therefore

\[
\boxed{
[\mathsf K,\Omega]=\mathsf N_1-\mathsf T,
\qquad
\mathsf T s_\lambda=(n(\lambda)+n(\lambda'))s_\lambda.
}
\tag{1}
\]

Here \(n(\lambda)=\sum_i(i-1)\lambda_i\). In particular \(\mathsf T\) is the Schur diagonal part of \(\mathsf N_1\). Formula (1) is a source-compatible relation for the already constructed connection. It does not resolve it by dividing an eigenvalue difference, which can vanish.

## Why the one-box target is still larger

The source's lowest creation generator is multiplication by \(p_1\). This statement is about a fixed power-sum operator. Its matrix in the moving orthonormal Jack basis still has a derivative containing \([p_1,\Omega]\), together with the explicit metric-rescaling term. Parameter independence of the fixed generator therefore does not make the connection contribution zero.

For the present target, even restricting the external move to one box leaves

\[
K_{ab}(\lambda,\mu;u)
\bigl[\mathcal J_{au}(\lambda)+\mathcal J_{bu}(\mu)
+\mathcal E_{3u}(\mu,\lambda)
-\mathcal E_{2u}(\mu,\lambda)-\mathcal E_u(\mu,\lambda)\bigr].
\]

The factors contain inverse **matrix entries** of Ext vertices and rational profile evaluations at mass-dependent shifts. They are not a single undressed Pieri matrix element. Expressing their rational profile factors in the content Cartan algebra involves the complete generating series, not just the explicit modes through degree two.

Equation (1) supplies a useful commutator, but moving it through the entrywise quotients is a new operation requiring proof. The source does not provide a truncation showing that finitely many current modes suffice after the large-mass Laurent extraction, nor a uniform trace bound for the completed current series. Thus it offers an algebraic language and a check on normalization, rather than a completed bosonization or convergence theorem for this one-box sector.
