# Two-move Ext dressing

Date: 2026-11-15. Status: exact finite-Maya reduction, awaiting independent review. The determinant and its contact reduction below allow signed moves and partitions that are not nested. They do not by themselves establish the remaining Fourier-sum bound for the quartic Jack-connection contribution.

## Convention

Write \(r=a+b\), with \((a,b)=(1,2)\) or \((2,1)\) for rank three, and let \(u=s^{-1}\). Use the conventions of [the regular-variation calculation](regular-variation.md):

\[
D_\lambda(t)=\prod_{h\in H(\lambda)}(1-t^2/h^2),\qquad
N_{\mu\lambda}(t)=(-1)^{|\mu|}H_\mu H_\lambda V(t)_{\mu\lambda},
\]

where \(H_\lambda=\prod_{h\in H(\lambda)}h\), \(V(ju)=V_j\), and

\[
(H_0)_{\lambda\mu}
=D_\lambda(au)D_\mu(bu)
\frac{V(ru)_{\mu\lambda}}
{V(au)_{\mu\lambda}V(bu)_{\mu\lambda}}.
\tag{1}
\]

All formulas are meromorphic identities in \(u\); exceptional coincident Ext zeros are interpreted after cancellation.

Choose a cutoff \(K\) large enough that every endpoint under consideration lies at least \(-K\), and write

\[
S_K(\lambda)=\{\lambda_i-i:1\le i\le K\},\qquad
F_\lambda(z)=\frac{\prod_{p\in S_K(\lambda)}(z-p)}{\Gamma(z+K+1)}.
\tag{2}
\]

Increasing \(K\) multiplies numerator and denominator by the same factor, so \(F_\lambda\) is independent of the sufficiently large cutoff. Its values and derivatives below occur at integer endpoints or through ratios with integer shifts, where the Gamma factors reduce to rational products.

## Finite determinant

Let \(p_1,p_2\) be distinct occupied modes of \(\lambda\), let \(q_1,q_2\) be distinct modes outside \(M(\lambda)\setminus\{p_1,p_2\}\), and put

\[
M(\mu)=\bigl(M(\lambda)\setminus\{p_1,p_2\}\bigr)
\cup\{q_1,q_2\},\qquad
\Delta=q_1+q_2-p_1-p_2.
\]

Define the ordered fermion monomial and its sign by

\[
T=\psi_{q_1}\psi_{q_2}\psi_{p_2}^*\psi_{p_1}^*,\qquad
\epsilon=\langle\mu|T|\lambda\rangle\in\{1,-1\}.
\]

The interpolation matrix

\[
\mathcal K_\lambda(q,p)
=\frac{F_\lambda(q)}{(q-p)F_\lambda'(p)}
\tag{3}
\]

extends at an occupied \(q\) by \(\mathcal K_\lambda(q,p)=\delta_{qp}\). Then

\[
\boxed{\gamma:=\det[\mathcal K_\lambda(q_i,p_j)]_{i,j=1}^2
=\epsilon\frac{H_\lambda}{H_\mu}.}
\tag{4}
\]

To prove (4), put \(\beta_i=\lambda_i+K-i\). The finite hook formula is

\[
H_\lambda=\frac{\prod_i\beta_i!}
{\prod_{i<j}(\beta_i-\beta_j)}.
\]

Replacing the two selected \(\beta\)'s gives the ratio of the two Vandermonde determinants, times the factorial ratio. The Cauchy determinant in (4) is precisely this replacement ratio, including the sign required to restore decreasing order. The one-column version gives (3). This also proves the coincident-endpoint extension by continuity of the interpolation matrix. No positivity assumption on either \(q_i-p_i\) enters.

## Ext factor

Set

\[
A(t)=\frac{N_{\mu\lambda}(t)}{N_{\lambda\lambda}(t)},\qquad
S(t)=\prod_{i,j=1}^2
\frac{(t-q_i+p_j)(t-p_i+q_j)}
{(t-q_i+q_j)(t-p_i+p_j)}.
\]

The finite-Maya product for the relative Ext polynomial gives

\[
A(t)=(-1)^\Delta\prod_{i=1}^2
\frac{F_\lambda(p_i-t)}{F_\lambda(q_i-t)},\qquad
\frac{N_{\mu\mu}(t)}{N_{\lambda\lambda}(t)}
=(-1)^\Delta A(t)A(-t)S(t).
\tag{5}
\]

The first formula changes only the two selected rows of the relative Ext product. Applying the same formula to its second argument contributes the pair correction \(S\). In particular,

\[
\frac{D_\mu(t)}{D_\lambda(t)}
=\left(\frac{H_\lambda}{H_\mu}\right)^2A(t)A(-t)S(t).
\tag{6}
\]

Substituting (5) and (6) into (1) proves the exact dressed matrix element

\[
\boxed{
\epsilon\frac{(H_0)_{\lambda\mu}}{D_\lambda(ru)}
=(-1)^\Delta\gamma\,S(bu)
\frac{A(-bu)A(ru)}{A(au)}.
}
\tag{7}
\]

Equivalently, when all four endpoints are distinct, (7) is

\[
\det\left[\frac1{q_i-p_j}\right]S(bu)
\prod_{i=1}^2
\frac{F_\lambda(q_i)F_\lambda(p_i+bu)F_\lambda(p_i-ru)F_\lambda(q_i-au)}
{F_\lambda'(p_i)F_\lambda(q_i+bu)F_\lambda(q_i-ru)F_\lambda(p_i-au)}.
\tag{8}
\]

All parity signs have cancelled in (8). Equations (4), (5), and (7), rather than the expanded expression (8), define its values on contacts.

## Signed profile residue

Use the profile \(Y_\lambda\) of [the ribbon calculation](ribbon-bound.md), with \(Y_\varnothing(z)=z-1\). For an arbitrary nonzero integer \(L\), define

\[
P_{L,\lambda}(z)=
\begin{cases}
\displaystyle\prod_{j=0}^{L-1}Y_\lambda(z-j),&L>0,\\[4pt]
\displaystyle\prod_{j=1}^{-L}Y_\lambda(z+j)^{-1},&L<0.
\end{cases}
\]

For \(L=q-p\), one has

\[
A_{p,q}(t)=(-1)^L\frac{F_\lambda(p-t)}{F_\lambda(q-t)}
=P_{L,\lambda}(t-p).
\tag{9}
\]

If the individual move \(p\to q\) is legal on \(\lambda\), then \(P_{L,\lambda}\) has a simple zero at \(-p\) and

\[
\frac{F_\lambda(q)}{F_\lambda'(p)}
=\frac{(-1)^{L+1}}{A_{p,q}'(0)}.
\]

Put \(L=q_1-p_1\), \(M=q_2-p_2\), \(d=p_1-p_2\), and

\[
\Gamma(t;d)=\frac{(t+d+L-M)(t+d)}
{(t+d-M)(t+d+L)}.
\]

Directly from the two-by-two Cauchy determinant,

\[
\det\left[\frac1{q_i-p_j}\right]=\frac{\Gamma(0;d)}{LM},\qquad
S(t)=\frac{(1-L^2/t^2)(1-M^2/t^2)}{\Gamma(t;d)\Gamma(-t;d)}.
\tag{10}
\]

Define

\[
g_{L,\lambda}^{a,b}(z)
=\frac{P_{L,\lambda}(z-bu)P_{L,\lambda}(z+ru)}
{P_{L,\lambda}(z)P_{L,\lambda}(z+au)}.
\]

For four distinct endpoints with both individual moves legal on the initial partition, (7) is the double residue at \(z_i=-p_i\) of

\[
\boxed{
\frac{(1-L^2/b^2u^2)(1-M^2/b^2u^2)}{LM}
g_{L,\lambda}^{a,b}(z_1)g_{M,\lambda}^{a,b}(z_2)
\frac{\Gamma(0;z_2-z_1)}
{\Gamma(bu;z_2-z_1)\Gamma(-bu;z_2-z_1)}.
}
\tag{11}
\]

The prefactor is \(1/(LM)\) for a bare quartic fermion monomial. The \(1/(L^2M^2)\) in the two-creation-current calculation additionally includes the current coefficients \(1/L\) and \(1/M\). Formula (11) remains valid with signed \(L,M\); it does not require nested partitions.

## Contact prescription

The exact domain of (4) permits targets to coincide with removed source modes. When \(q_i=p_j=c\), the interpolation row is a Kronecker delta, so its determinant reduces to the signed minor. On Fock space the same reduction is

\[
T=(-1)^{i+j}n_c\psi_q\psi_p^*,\qquad
n_c=\psi_c\psi_c^*,
\tag{12}
\]

where \(p,q\) are the other source and target and are distinct from \(c\). The factors \(A\) and \(S\) cancel the common endpoint automatically. Thus its dressed contribution is the single-move formula multiplied by \((-1)^{i+j}n_c\). If the two source and target sets coincide, then

\[
T=\det[\delta_{q_i,p_j}]\,n_{p_1}n_{p_2}.
\tag{13}
\]

Repeated sources or repeated targets give zero. Equations (12) and (13), together with the generic four-distinct residue (11), are a complete finite coefficientwise prescription. In the positive-energy operator \([\Omega,C]\), (13) does not occur because its degree is zero.

This contact prescription is necessary before replacing source sums by nested contours. For \(B(q,p)=\psi_q\psi_p^*\), the canonical anticommutation relation gives

\[
B(q_2,p_2)B(q_1,p_1)
=T+\delta_{p_2,q_1}B(q_2,p_1).
\tag{14}
\]

A sequential contour that permits the first move to create the second source includes the second term in (14). That term is not part of the normal-ordered quartic monomial. The normal-ordered contact instead requires that common source to be occupied in the initial partition, exactly as in (12). Therefore an unrestricted sequential contour cannot be substituted for (11) plus (12) without its explicit CAR correction.

## Positive-transfer commutator

There is a stronger simplification for the outer commutator itself. Let

\[
C=\sum_{\Delta>0}\frac{\alpha_{-\Delta}}{\Delta}.
\]

For the coefficient of a canonical quartic monomial with ordered sources \(p_1>p_2\), ordered targets \(q_1>q_2\), and equal source and target energy, write \(d=p_1-p_2\), \(e=q_1-q_2\). The formula for \(\Omega\) in [the Jack-connection note](jack-connection.md) gives

\[
\omega(d,e)=-\frac{2\min(d,e)}{e^2-d^2}.
\]

Its odd extension in each gap has the useful form

\[
\omega(d,e)
=-\frac{\operatorname{sgn}(e+d)}{e-d}
+\frac{\operatorname{sgn}(e-d)}{e+d}.
\tag{15}
\]

Set \(\omega=0\) when a source or target repeats, or when the two endpoint sets agree: these are the zero-gap and diagonal cases excluded from \(\Omega\).

Now impose positive energy \(\Delta=q_1+q_2-p_1-p_2>0\), and put \(x=e-d\), \(y=e+d\). Shifting each creator or annihilator by the \(\Delta\)-th current gives the coefficient of \([\Omega,C]\):

\[
k_\Delta(d,e)
=\frac1\Delta\bigl[
\omega(d-\Delta,e)+\omega(d+\Delta,e)
-\omega(d,e-\Delta)-\omega(d,e+\Delta)
\bigr].
\tag{16}
\]

This is a discrete wave operator. Wherever none of its arguments crosses \(e-d=0\) or \(e+d=0\), (15) is a sum of a function of \(e-d\) and a function of \(e+d\); hence (16) vanishes exactly. For four distinct endpoints with \(d,e>0\), the result is

\[
\boxed{
k_\Delta(d,e)=
\begin{cases}
0,&|x|>\Delta,\\[2pt]
\displaystyle\frac4{y^2-\Delta^2}
-\frac{4\,\mathbf1_{y<\Delta}}{x^2-\Delta^2},&|x|<\Delta.
\end{cases}}
\tag{17}
\]

Thus every surviving genuine two-transfer term admits positive paired lengths

\[
L=\frac{\Delta+x}{2},\qquad M=\frac{\Delta-x}{2}.
\]

These are integers because of the endpoint energy constraint. They satisfy \(L+M=\Delta\), and (17) becomes

\[
k_\Delta(d,e)
=\frac1{(d-M)(d+L)}
+\frac{\mathbf1_{0<d<M}}{LM},\qquad e=d+L-M>0.
\tag{18}
\]

The indicator in (18) disappears after summing positive target assignments. The direct assignment has lengths \(L,M\) and coefficient \(((d-M)(d+L))^{-1}\). An alternate positive assignment exists precisely when \(d<M\); its lengths are \(M-d,L+d\), its coefficient is \(-1/(LM)\), and swapping its targets reverses the fermion sign. It therefore supplies exactly the second term in (18).

Consequently the part with four distinct endpoints is

\[
\boxed{
[\Omega,C]_{\mathrm{distinct}}
=\frac12\sum_{L,M>0}\sum_{p_1,p_2}^{\mathrm{distinct}}
\frac{
\psi_{p_1+L}\psi_{p_2+M}\psi_{p_2}^*\psi_{p_1}^*
}{(p_1-p_2-M)(p_1-p_2+L)}.
}
\tag{19}
\]

Here the superscript requires all four endpoints to be distinct. The factor \(1/2\) removes simultaneous relabeling of the two sources and two targets. A graded current \(q^{b\Delta}\alpha_{-\Delta}/\Delta\) simply inserts \(q^{b(L+M)}\) in (19). There is no unbounded negative-length transfer index in this operator.

Multiplying (19) by the Ext dressing (11) produces the universal profile interaction

\[
\frac12\frac{(1-L^2/b^2u^2)(1-M^2/b^2u^2)}{L^2M^2}
g_L(z_1)g_M(z_2)
\frac{\Gamma(0)^2-\Gamma(0)}{\Gamma(bu)\Gamma(-bu)},
\tag{20}
\]

because \(\Gamma(0)-1=LM/((d-M)(d+L))\). Formula (20) initially means only the distinct-endpoint residues specified in (19); its contact completion must be added before using unrestricted nested contours.

## Commutator contact

The values on the boundaries excluded from (17) follow directly from (16), setting diagonal values of \(\omega\) to zero:

\[
\begin{aligned}
|x|=\Delta,\ y>\Delta:&\quad
k_\Delta=\frac2{y^2-\Delta^2},\\
y=\Delta,\ |x|<\Delta:&\quad
k_\Delta=\frac1{2de}-\frac1{\Delta^2}.
\end{aligned}
\tag{21}
\]

For a fixed single move \(p\to q=p+\Delta\) and a common occupied endpoint \(c\ne p,q\), the CAR sign from (12) converts these into

\[
\kappa_\Delta(c;p)
=\frac1{2(c-p)(c-q)}
+\frac{\mathbf1_{p<c<q}}{\Delta^2}.
\tag{22}
\]

There is also a Fermi-sea boundary term when the infinite mode sum is regrouped by final endpoints. It is \(-\alpha_{-\Delta}/(2\Delta)\), or \(-C/2\) after summing \(\Delta\). The cutoff derivation and its necessity are recorded in [the mode-kernel calculation](quartic-mode-kernel.md). Thus the completed one-transfer contribution is

\[
\sum_{\Delta>0}\sum_p
\left(
\sum_{c\ne p,p+\Delta}\kappa_\Delta(c;p)n_c
-\frac1{2\Delta}
\right)\psi_{p+\Delta}\psi_p^*.
\tag{23}
\]

The inner sum is absolutely convergent: its negative vacuum tail is \(O(c^{-2})\). Omitting the last term in (23) is incorrect; for example, it would give a nonzero degree-one action on the vacuum even though \(\Omega\) vanishes on both degrees zero and one. Formula (23) is to be combined with (19), and graded currents multiply each degree-\(\Delta\) summand by its grading factor.

## Remaining analytic step

The general two-transfer dressing has been reduced to signed rational profiles and occupied single-transfer contacts. For the outer commutator, the stronger identity (19) removes every negative-length transfer and gives the rational kernel (20). Its remaining contour task is the exact conversion of the occupied contact sum (23), together with the contacts excluded from (20), into a common analytically controlled profile contour. The analogous internal \([V_j,\Omega]\) insertion is not covered by the positive-transfer cancellation (16).

For more general signed kernels, a potentially useful chamber remains: if the lengths are \(N+\Delta\) and \(-N\), with \(\Delta>0\), the classical profile factor is \(R_+^\Delta(R_+/R_-)^N\). Near the origin \(R(\zeta)\sim-br/(a\zeta)\); placing the negative-length profile contour inside the positive-length profile contour makes \(|R_+/R_-|<1\) for sufficiently small \(q\). This controls that individual transfer index, but does not by itself bound an independent source-gap sum or settle the internal variation. No bound for the complete quartic contribution is claimed here.
