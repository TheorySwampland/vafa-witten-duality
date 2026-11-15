# Exact toric coefficient calculation

Date: 2026-11-15. Status: reproducible exact calculation used for the twisted boundary coefficient; awaiting review.

[gk-toric.py](gk-toric.py) computes the generating series $\mathsf Z_S(a,c,s,1,q)$ of Göttsche–Kool, *Virtual refinements of the Vafa–Witten formula*, [arXiv:1703.07196v4, Definition 3.2 and §4](https://arxiv.org/html/1703.07196v4#S4). The implementation uses the defining Hilbert-scheme integral and toric localization directly. It does not use the printed Appendix A universal series, a conjectural closed form, or a value inferred from S-duality.

## Data

The calculation retains exact rational Laurent coefficients in $s$:

| Case | Surface | $(a,c)$ | Computed order | Output |
| --- | --- | --- | --- | --- |
| $P$ | $\mathbb P^2$ | $(0,0)$ | $q^5$ | [JSON](gk-toric-P.json) |
| $Q$ | $\mathbb P^2$ | $(0,H)$ | $q^5$ | [JSON](gk-toric-Q.json) |
| $R$ | $\mathbb P^2$ | $(H,H)$ | $q^3$ | [JSON](gk-toric-R.json) |
| $S$ | $\mathbb P^2$ | $(H,2H)$ | $q^3$ | [JSON](gk-toric-S.json) |
| $T$ | $\mathbb P^1\times\mathbb P^1$ | $(0,0)$ | $q^5$ | [JSON](gk-toric-T.json) |
| $U$ | $\mathbb P^1\times\mathbb P^1$ | $(0,F)$ | $q^5$ | [JSON](gk-toric-U.json) |

Here $H$ is the hyperplane class, and $F$ is the divisor from the first $\mathbb P^1$ factor. A JSON entry `coefficient[n][p]` is the rational coefficient of $q^ns^p$. Missing powers have coefficient zero. The script uses only the Python standard library.

Reproduce a case by running

```
uv run python research/vafa-witten-s-duality-2/work/gk-toric.py --case <case> --order <order> --output <output-path>
```

## Local integrand

Let $\epsilon u,\epsilon v$ be the physical tangent weights of a toric chart. The weight of the monomial with indices $(i,j)$ in its tautological bundle is $-\epsilon(iu+jv)$. Let $\epsilon a,\epsilon c$ be the chart's line-bundle weights and put $d=c-2a$.

For partitions $\lambda,\mu$, the framed Ext character $N_{\lambda,\mu}$ has weights

$$
\{-\ell_\mu(\square)u+(a_\lambda(\square)+1)v:\square\in\lambda\}
\cup
\{(\ell_\lambda(\square)+1)u-a_\mu(\square)v:\square\in\mu\}.
$$

Leg lengths against the other partition can be negative. In particular, $N_{\lambda,\lambda}$ is the Hilbert-scheme tangent character. The two moving cross characters in Definition 3.2 are $d+N_{\lambda,\mu}$ with weight $+2s$ and $-d+N_{\mu,\lambda}$ with weight $-2s$. This is the arm-leg form of the local character calculation in the source's Proposition 4.1.

The fixed-point integrand is

$$
\prod_{w\in T_\lambda\cup T_\mu}\frac{1+\epsilon w}{\epsilon w}
\prod_{w\in d+N_{\lambda,\mu}}\frac{1+2s+\epsilon w}{2s+\epsilon w}
\prod_{w\in-d+N_{\mu,\lambda}}\frac{1-2s+\epsilon w}{-2s+\epsilon w}
\prod_{(i,j)\in\lambda}\epsilon(a-iu-jv)
\prod_{(i,j)\in\mu}\bigl(2s+\epsilon(c-a-iu-jv)\bigr).
$$

Products over all toric charts are then summed over partition configurations of total size $N$. The prefactor has explicit power $\epsilon^{|\boldsymbol\lambda|-2N}$, while every remaining factor is regular in $\epsilon$ over $\mathbb Q(s)$. Hence Taylor expansion only through degree $2N-|\boldsymbol\lambda|$ is needed to obtain the exact nonequivariant coefficient. There is no numerical limiting procedure or truncation in $s$.

When $a=0$, any nonempty first partition contributes zero because the tautological Euler factor contains its $(0,0)$ box. The program therefore enumerates only the second partitions in cases $P,Q,T,U$.

## Torus convention

On $\mathbb P^2$ the homogeneous-coordinate weights are $(0,1,7)$. At the chart indexed by $i$, the tangent weights are the two differences with that coordinate, and $\mathcal O(k)$ has fiber weight $-k$ times the $i$-th coordinate weight. On $\mathbb P^1\times\mathbb P^1$, the four charts have tangent weights $(\pm1,\pm7)$, and $\mathcal O(F)$ has weight $0$ or $-1$ according to the first factor.

These choices have no zero Hilbert tangent weight through the requested orders. The script raises an error if a zero denominator weight occurs. All arithmetic, including the expansion of $(\pm2s+\epsilon w)^{-1}$, uses exact fractions.

At order five there are 108 single-Hilbert configurations on $\mathbb P^2$ and 252 on $\mathbb P^1\times\mathbb P^1$. At order three the double-Hilbert cases enumerate 98 configurations each, including terms killed by tautological Euler factors.

## Boundary use

The six series determine the needed universal combinations without solving for the individual universal functions:

$$
X_0=\frac{T^{28}}{UP^{24}},\quad
Y_0=\frac{S^2T^{22}U^5}{R^2Q^6P^{18}},\quad
X_2=\frac{Q^2T^{31}}{U^4P^{26}},\quad
Y_2=\frac{S^2T^{25}U^2}{R^2Q^4P^{20}}.
$$

These are respectively $A_5^2A_7^3$, $A_2^2A_5^2A_7^3$, $A_3^2A_5^2A_7^3$, and $A_2^2A_3^2A_5^2A_7^3$ in the convention of Definition 3.2 and Proposition 3.3.

For $u=2s/(1+2s)$ and $v=-2s/(1-2s)$, the two exact boundary extractions give

$$
\begin{aligned}
\operatorname{CT}_s\!\left[-\frac{u^2v^4}{2s}[q^4]X_0\right]&=2962,
&\operatorname{CT}_s\!\left[2su^{-2}[q^2]Y_0\right]&=-2962,\\
\operatorname{CT}_s\!\left[-\frac{u^3v^5}{4s^2}[q^5]X_2\right]&=42174,
&\operatorname{CT}_s\!\left[u^{-1}v[q^3]Y_2\right]&=-42174.
\end{aligned}
$$

The two totals are zero. Their identification with geometric virtual dimensions seven and nine, including the determinant twist and Mochizuki hypotheses, belongs to [the twisted boundary derivation](twisted-boundary.md).
