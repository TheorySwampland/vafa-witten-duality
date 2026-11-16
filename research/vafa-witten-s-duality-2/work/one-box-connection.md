# One-box connection reduction

Date: 2026-11-15. Status: exact one-box reduction, awaiting independent review. The remaining oriented bulk statistic and row/column boundary term have not been evaluated after the normalized NO Laurent constant.

This note uses the exact regular ribbon connection $\mathcal E_t$, current quotient $\mathfrak B_t$, and relative-hook convention of [the ribbon-connection formula](ribbon-connection.md). Its equation references (2) and (9) below refer to that note.

## Boundary reduction

Let \(\mu=\lambda+(i,j)\) differ by a single added box. The general formula separates its bulk shape statistic from an explicit affected-row and affected-column correction. For an ordinary box of \(\lambda\), write \(h=A+\ell+1\), \(d=A-\ell\), and set

\[
F_t^+(h,d)=\frac{t(d+1)}{2h(t-h)},\qquad
F_t^-(h,d)=\frac{t(d-1)}{2h(t+h)},
\qquad
U_t(\lambda)=\sum_{\square\in\lambda}(F_t^++F_t^-).
\tag{10}
\]

Thus \(U_t\) is exactly the hook-resolvent term plus the oriented hook statistic in (9):

\[
U_{3u}(\lambda)
=\sum_{\square\in\lambda}\frac{3u}{9u^2-h^2}
+\mathscr C_3(\lambda;u),
\qquad
\mathscr C_3(\lambda;u)
=9u^2\sum_{\square\in\lambda}
\frac{A-\ell}{h(9u^2-h^2)}.
\]

Let \(\mathsf R\) be the old boxes in row \(i\), and \(\mathsf C\) the old boxes in column \(j\). Define

\[
\begin{aligned}
\Delta_t={}&
\sum_{\mathsf R}\bigl[F_t^+(h+1,d+1)-F_t^+(h,d)\bigr]\\
&+\sum_{\mathsf C}\bigl[F_t^-(h+1,d-1)-F_t^-(h,d)\bigr],
\end{aligned}
\]

\[
\begin{aligned}
\overline\Delta_t={}&
\sum_{\mathsf R}\bigl[F_t^-(h+1,d+1)-F_t^-(h,d)\bigr]\\
&+\sum_{\mathsf C}\bigl[F_t^+(h+1,d-1)-F_t^+(h,d)\bigr].
\end{aligned}
\tag{11}
\]

The two old-box sets are disjoint. Formula (2), with \(S=1\) and \(b_0=0\), becomes

\[
\boxed{\mathcal E_t(\mu,\lambda)
=\mathfrak B_t(\mu,\lambda)+\frac1t+U_t(\lambda)+\Delta_t.}
\tag{12}
\]

To see this, \(h_{\mu\lambda}\) changes from \(h\) to \(h+1\) only on the old row, while \(h_{\lambda\mu}\) changes only on the old column. Outside these sets the two terms in (2) combine into \(F_t^++F_t^-\). The new box is the unique zero relative hook and is excluded. On the row, \((h,d)\) becomes \((h+1,d+1)\); on the column it becomes \((h+1,d-1)\). These are exactly (11).

For the ordinary hook statistic, both changes occur and the new box has \(h=1,d=0\). Hence

\[
U_t(\mu)-U_t(\lambda)
=\frac{t}{t^2-1}+\Delta_t+\overline\Delta_t.
\tag{13}
\]

Write \(\mathfrak J_t(\nu)=\mathfrak O_t(\nu,\nu)=\mathfrak B_t(\nu,\nu)+U_t(\nu)\). The rank-three regular insertion after the exact constant-contact cancellation is

\[
\mathfrak I_{ab}
=\mathfrak J_{au}(\lambda)+\mathfrak J_{bu}(\mu)
+\mathcal E_{3u}-\mathcal E_{2u}-\mathcal E_u,
\qquad \{a,b\}=\{1,2\}.
\]

Equations (12) and (13) give the exact reduction

\[
\boxed{
\begin{aligned}
\mathfrak I_{ab}={}&
U_{3u}(\lambda)
+\mathfrak B_{au}(\lambda,\lambda)
+\mathfrak B_{bu}(\mu,\mu)\\
&+\mathfrak B_{3u}(\mu,\lambda)
-\mathfrak B_{2u}(\mu,\lambda)
-\mathfrak B_u(\mu,\lambda)\\
&-\frac7{6u}+\frac{bu}{b^2u^2-1}
+\Delta_{3u}-\Delta_{au}+\overline\Delta_{bu}.
\end{aligned}
}
\tag{14}
\]

The diagonal connection quotient is even in \(t\): \(V_{-t}=V_t^*\), \(\Omega^*=-\Omega\), so its diagonal commutator and diagonal vertex are unchanged. Therefore the internal color-block factors in the Hadamard derivative reduce precisely to \(\mathfrak J_{au}(\lambda)\) and \(\mathfrak J_{bu}(\mu)\), including the block of size two.

Only one bulk oriented hook statistic remains in (14), the one at mass \(3u\). All other current terms have the previously evaluated creation-profile representation. The remaining boundary term is an explicit rational sum over the affected row and column; its coefficients still involve \(d=A-\ell\). No identity reducing it solely to the ordinary \(Y\)-profile derivative, or evaluating its complete NO Laurent constant, is claimed.
