# Low-genus source and differential lemma

Status: a new extension of the differential argument is available; no published theorem asserting the full desired genus bound was located. The parent note develops the resulting bisection argument. This record identifies the precise usable source and records the new fiberwise lemma.

## Primary source

Douglas Ulmer, *Rational curves on elliptic surfaces*, J. Algebraic Geom. 26 (2017), 357–377, [published author PDF](https://dlulmer.github.io/research/papers/2017a.pdf), [DOI](https://doi.org/10.1090/jag/680). The PDF is linked as the local version from the [author's research page](https://dlulmer.github.io/research/index.html).

Theorem 1.2 only excludes rational multisections. Proposition 4.4, pp. 368–369, constructs globally regular forms for every polynomial of degree at most $n-3$. Proposition 4.2 and §4.5 identify these as a basis. Proposition 5.1 gives the two first integrals $j$ and $k=xA/B$.

Use the published PDF in the final step: p. 373 replaces the arXiv version's transverse-intersection claim by an odd-intersection calculation at the $6n$ zeroes of $B$. The cases are determined by $\beta=\operatorname{ord}_{1728}f$ when $k=f(j)$. The calculation also treats $\beta=0$ and cancellation of the linear term. Pages 373–374 establish irreducibility and positive genus for the other case, using Pakovich.

## New differential lemma

Let $S$ be smooth of dimension $N$, let $\Phi:\mathcal X\to S$ be the pulled-back family of height-$n$ elliptic surfaces in Ulmer's setup, and let $q:\mathcal C\to S$ be a smooth proper family of connected curves, with a morphism $i:\mathcal C\to\mathcal X$ over $S$. Suppose the composite $t:\mathcal C_s\to\mathbb P^1$ is nonconstant.

Choose local parameters $s_1,\ldots,s_N$ on $S$ and the distinguished tangent direction indexed by a root $\lambda_i$ of Ulmer's polynomial $\Gamma$. Proposition 4.4 supplies the regular forms

$$
\Omega_{i,p}
=ds_1\wedge\cdots\wedge\widehat{ds_i}\wedge\cdots\wedge ds_N
\wedge p(t)
\frac{
(t-\lambda_i)\,dt\wedge dx
+(\alpha_i-\beta_i t)\,ds_i\wedge dx
+2n\beta_i x\,ds_i\wedge dt
}{2y},
\qquad \deg p\le n-3.
$$

The displayed expression specifies their restriction along the chosen central surface and tangent direction. The source asserts extension as regular forms over the whole central surface, including infinity, in a neighborhood of the base point. This is stronger than regularity only in the affine Weierstrass chart.

Because $q$ is smooth of relative dimension one,

$$
\Omega_{\mathcal C}^{N+1}
\cong q^*K_S\otimes\omega_{\mathcal C/S}.
$$

Trivializing $K_S$ by $ds_1\wedge\cdots\wedge ds_N$ and restricting $i^*\Omega_{i,1}$ to $\mathcal C_s$ gives a holomorphic one-form $\eta_i$. For $p=t^j$, the same operation gives $t^j\eta_i$, for $0\le j\le n-3$. These equalities hold on the dense affine chart, hence as meromorphic forms everywhere; regularity of the source forms shows that every $t^j\eta_i$ is holomorphic.

If $\eta_i\ne0$, these $n-2$ holomorphic one-forms are linearly independent. Indeed,

$$
\sum_{j=0}^{n-3}a_jt^j\eta_i=0
\quad\Longrightarrow\quad
\sum_{j=0}^{n-3}a_jt^j=0
$$

in the function field of $\mathcal C_s$. A nonconstant map to $\mathbb P^1$ induces an injection $\mathbb C(t)\hookrightarrow\mathbb C(\mathcal C_s)$, so all $a_j$ vanish.

Consequently, if $g(\mathcal C_s)<n-2$, every $\eta_i$ is zero. Applying this fiberwise on the smooth family shows that all pulled-back $\Omega_{i,p}$ vanish. Their spanning property then gives the same distribution containment used by Ulmer for rational curves:

$$
\mathcal D_{i(c)}\subset di(T_{\mathcal C,c})
$$

on a dense open subset. The argument does not require $\mathcal C=S\times C_0$ or an isotrivial curve family. It uses the canonical bundle identity for a general smooth proper relative curve.

This lemma is a deduction from the explicit forms, rather than a claim that Ulmer stated a low-genus theorem.

## Why the other source route is insufficient

[Bogomolov–Tschinkel, *Algebraic varieties over small fields*, Remark 6.11](https://webdoc.sub.gwdg.de/pub/math/2006/tschinkel/48-algebraic2005.pdf), constructs elliptic surfaces excluding multisections of any fixed bounded genus after a sequence of base changes. It does not provide the sharp height-dependent threshold $n-2$ required here.

[Kloosterman, *Higher Noether–Lefschetz loci of elliptic surfaces*, J. Differential Geom. 76 (2007), 293–316](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/680-JDG-76-2-293-316.pdf), Theorem 1.1 and Proposition 4.7, give ambient Picard-rank and fixed-fiber-configuration dimensions. These do not give the needed relative codimension for the extra Mordell–Weil locus in a quadratic-twist family. Remark 9.2 explicitly allows smaller-than-$p_g$ relative jumps in higher Noether–Lefschetz loci.

For clarity, a quadratic twist branched at $2g+2$ smooth fibers has height $h=n+g+1$ and trivial-lattice rank $8g+10$. Its configuration stratum has dimension

$$
10h-(8g+10)=10n+2g.
$$

The ambient higher Noether–Lefschetz bound only limits its positive-rank sublocus to dimension at most $10n+2g-1$. The base moduli has dimension $10n-2$, so this bound does not rule out a dominating projection after the $2g+2$ branch parameters vary. A putative relative codimension $n+g$ must not be inferred from the ordinary Cox theorem.
