# Dressed quartic commutator

Date: 2026-11-15. Status: exact all-size mode, contact and finite-Maya dressing formulas, awaiting independent review. A positive-transfer reduction removes the unbounded opposite-sign modes from this outer commutator. Its complete contact-corrected normalized finite part is not yet evaluated.

## Target and result

The outer basis-conversion term in the same-edge variation is

\[
R_{\rm out}^{a,b}
=-\operatorname{CT}_{u=\infty}
\frac{\operatorname{Tr}(q^{aN}[H_0,\Omega]q^{bN}C)}{Z_0}
=-\operatorname{CT}_{u=\infty}
\frac{\operatorname{Tr}(q^{aN}H_0q^{bN}[\Omega,C])}{Z_0}.
\tag{1}
\]

Here \(a+b=3\), \(Q=q^3\), and \(Z_0=P(Q)^{9u^2-1}\). The equality uses degree preservation of \(\Omega\), so it commutes with both degree weights.

The commutator has only two-transfer and one-transfer contact channels. Their coefficients and their exact Ext dressing are specified below. The general dressing allows signed transfers; the additional support argument in (15)–(18) shows that this particular commutator can be assembled entirely from positive transfers and explicit contacts.

A necessary Dirac-sea counterterm appears in the one-transfer channel. It is \(-C/2\) as an operator. Its eventual outer Laurent constant vanishes, but omitting it before contact assembly gives an incorrect exact identity.

## Mode coefficient

For descending pairs \(q_1>q_2\), \(p_1>p_2\) of equal total energy, define

\[
\omega(q;p)=\frac{2\min(q_1-q_2,p_1-p_2)}
{(p_1-p_2)^2-(q_1-q_2)^2}.
\]

Set it to zero for identical pairs, coincident entries or unequal total energy, and extend antisymmetrically in each pair. For four distinct endpoints with

\[
L=q_1+q_2-p_1-p_2>0,
\]

the coefficient of
\(\psi_{q_1}\psi_{q_2}\psi_{p_2}^*\psi_{p_1}^*\)
in \([\Omega,C]\) is

\[
\begin{aligned}
f_L(q;p)=\frac1L\big[&
\omega(q_1,q_2;p_1+L,p_2)
+\omega(q_1,q_2;p_1,p_2+L)\\
&-\omega(q_1-L,q_2;p_1,p_2)
-\omega(q_1,q_2-L;p_1,p_2)\big].
\end{aligned}
\tag{2}
\]

The four terms arise by commuting the bilinear creation current through the four fermions. Invalid shifted pairs give zero. In particular \(|f_L|\le2/L\), uniformly in the endpoints. The full derivation and conventions are in [the quartic mode kernel](quartic-mode-kernel.md).

## Exact contact

For a legal one-particle move \(p\to p+L\), the coefficient relative to its fermionic sign is

\[
\boxed{
c_\lambda(p,L)=
\sum_{\substack{k\in M(\lambda)\\k\ne p,p+L}}
\left[\frac1{2(k-p)(k-p-L)}
+\frac{\mathbf1_{p<k<p+L}}{L^2}\right]
-\frac1{2L}.
}
\tag{3}
\]

The sum converges absolutely. The final term is required: restrict all indices of the original \(\Omega\) and current to \([-K,K]\) before commuting. Reindexing the interior gives the displayed spectator sum. The bottom \(L\) occupied modes lack one of the shifted terms; their total tends to \(-1/(2L)\). The upper boundary is empty. Taking the cutoff to infinity gives (3).

Thus the boundary operator is \(-C/2\). For instance, \(\Omega\) vanishes in energies zero and one, so the vacuum-to-one-box commutator must vanish. The uncorrected spectator sum instead gives \(1/2\).

There is a useful profile expression. Let \(\ell_{\rm ht}\) be the ribbon height and set
\(A(t)=P_{L,\lambda}(t-p)\). Then

\[
\boxed{
c_\lambda(p,L)
=-\frac{A''(0)}{4L A'(0)}
+\frac{\ell_{\rm ht}+1/2}{L^2}
-\frac1{2L}.
}
\tag{4}
\]

The height is the finite interval occupation
\(\sum_{k=1}^{L-1}\mathbf1_{p+k\in M(\lambda)}\).
Consequently the contact is an explicit rational-profile derivative plus a finite density insertion, not an unspecified function of the partition. It obeys the uniform bound

\[
|c_\lambda(p,L)|\le\frac{2H_L-\tfrac12}{L}.
\tag{5}
\]

This bound controls the commutator coefficient only; it is not a bound on the normalized dressed trace.

## Finite-Maya selector

The following formulas evaluate the Ext dressing for arbitrary signed two-particle moves. Choose a sufficiently large cutoff \(K\), and define

\[
F_\lambda(z)=
\frac{\prod_{y\in S_K(\lambda)}(z-y)}{\Gamma(z+K+1)},
\qquad S_K(\lambda)=\{\lambda_i-i:1\le i\le K\}.
\]

This function is independent of sufficiently large \(K\). Its zeros at integer points are precisely the occupied Maya positions. For occupied \(p\), set

\[
\mathcal K_\lambda(q,p)=
\frac{F_\lambda(q)}{(q-p)F'_\lambda(p)}.
\tag{6}
\]

If \(q\) is occupied, extend the quotient by
\(\mathcal K_\lambda(q,p)=\delta_{qp}\). In particular, an occupied target not among the removed sources automatically gives zero.

For source set \(P=\{p_1,p_2\}\) and target set \(Q'=\{q_1,q_2\}\), put

\[
\gamma_\lambda(P,Q')
=\det_{i,j=1,2}\mathcal K_\lambda(q_i,p_j).
\tag{7}
\]

If the fermionic move gives the partition \(\mu\), and its canonical matrix element has sign \(\varepsilon\), then

\[
\gamma_\lambda(P,Q')=\varepsilon\,\frac{H_\lambda}{H_\mu}.
\tag{8}
\]

This follows from the finite hook determinant: express \(H_\lambda\) by factorials of beta numbers divided by their Vandermonde, replace the selected beta numbers, and apply the Cauchy determinant. No nesting assumption enters.

The extension in (6) treats contacts exactly. A common source and target reduces (7) to its signed minor, with the corresponding initial occupation factor. If both sets agree it reduces to the product of the two initial occupations. Thus a target created only in an intermediate sequential move must not be mistaken for an occupied spectator in the initial state.

## Ext dressing

Let

\[
\Delta=|\mu|-|\lambda|=\sum_i(q_i-p_i),\qquad
A(t)=\frac{N_{\mu\lambda}(t)}{N_{\lambda\lambda}(t)}.
\]

The finite row-change formula gives

\[
\boxed{
A(t)=(-1)^\Delta
\prod_{i=1}^2\frac{F_\lambda(p_i-t)}{F_\lambda(q_i-t)}.
}
\tag{9}
\]

Define the elementary interaction

\[
\mathcal S(t)=
\prod_{i,j=1}^2
\frac{(t-q_i+p_j)(t-p_i+q_j)}
{(t-q_i+q_j)(t-p_i+p_j)}.
\tag{10}
\]

Changing both arguments of the Ext polynomial yields

\[
\frac{N_{\mu\mu}(t)}{N_{\lambda\lambda}(t)}
=(-1)^\Delta A(t)A(-t)\mathcal S(t).
\]

Using this identity in the fused Hall matrix gives its exact fermion-sign-normalized weight:

\[
\boxed{
\mathcal W_\lambda^{a,b}(P,Q';u)
:=\frac{\varepsilon(H_0)_{\lambda\mu}}{D_\lambda(3u)}
=(-1)^\Delta\gamma_\lambda(P,Q')\,
\mathcal S(bu)\frac{A(-bu)A(3u)}{A(au)}.
}
\tag{11}
\]

All hook normalization factors have been eliminated. Common endpoints cancel from \(A\) and \(\mathcal S\), while the determinant supplies the correct occupation projector. Formula (11) therefore also has the correct CAR reduction on contacts.

For a single legal ribbon of length \(L\), (11) reduces to

\[
\mathcal W_\lambda^{a,b}(p,p+L;u)
=-L\,K_{ab}(\lambda,\mu;u),
\tag{12}
\]

where \(K_{ab}\) is the first-ribbon kernel already evaluated in the preceding notes.

## Signed rational-profile form

For an integer \(\ell\ne0\), extend the profile product by

\[
P_{\ell,\lambda}(z)=
\begin{cases}
\prod_{j=0}^{\ell-1}Y_\lambda(z-j),&\ell>0,\\
\prod_{j=1}^{-\ell}Y_\lambda(z+j)^{-1},&\ell<0.
\end{cases}
\]

If \(L_i=q_i-p_i\), then

\[
A(t)=P_{L_1,\lambda}(t-p_1)P_{L_2,\lambda}(t-p_2).
\]

For four distinct legal endpoints, the Cauchy determinant in (7) is
\(\Gamma(0;d)/(L_1L_2)\) times the endpoint factors, where \(d=p_1-p_2\) and

\[
\Gamma(t;d)=
\frac{(t+d+L_1-L_2)(t+d)}
{(t+d-L_2)(t+d+L_1)}.
\]

Also

\[
\mathcal S(t)=
\frac{(1-L_1^2/t^2)(1-L_2^2/t^2)}
{\Gamma(t;d)\Gamma(-t;d)}.
\]

Consequently (11) is the double source residue of

\[
\boxed{
\frac{(1-L_1^2/(b^2u^2))(1-L_2^2/(b^2u^2))}{L_1L_2}
g_{L_1,\lambda}^{a,b}(z_1;u)\,
g_{L_2,\lambda}^{a,b}(z_2;u)\,
\frac{\Gamma(0;z_2-z_1)}
{\Gamma(bu;z_2-z_1)\Gamma(-bu;z_2-z_1)}.
}
\tag{13}
\]

The two residues here are at the specified original occupied sources, with their targets unoccupied. The coefficient is \(1/(L_1L_2)\), not \(1/(L_1^2L_2^2)\): the quartic fermion matrix element has no two creation-current factors \(1/L_i\). When endpoints overlap, use the determinant reduction (6)–(11), or equivalently reduce by CAR before applying (13). An unrestricted sequential contour would otherwise include an unoccupied created-source contact.

## Complete algebraic reduction

Equations (2), (3) and (11) give an exact expression for the target:

\[
\begin{aligned}
R_{\rm out}^{a,b}=-\operatorname{CT}_{u=\infty}
\sum_{L>0}q^{bL}
\Bigg\langle&
\sum_{\substack{P\subset M(\lambda),\,Q'\cap M(\lambda)=\varnothing\\
|P|=|Q'|=2,\ \sum Q'-\sum P=L}}
f_L(Q';P)\,\mathcal W_\lambda^{a,b}(P,Q';u)\\
&+\sum_{\substack{p\in M(\lambda)\\p+L\notin M(\lambda)}}
c_\lambda(p,L)\,
\mathcal W_\lambda^{a,b}(p,p+L;u)
\Bigg\rangle_{Q,3u}.
\end{aligned}
\tag{14}
\]

Each pair is ordered descending once, so no additional factorial occurs. At any fixed \(q\)-degree the genuine two-transfer terms are finite. The spectator sum in the one-transfer coefficient is absolutely convergent with the prescribed boundary correction.

By (12), the contact term in (14) can equivalently be written as an outer ribbon trace with insertion

\[
L c_\lambda(p,L)
=-\frac{A''(0)}{4A'(0)}
+\frac{\ell_{\rm ht}+1/2}{L}-\frac12.
\]

The last constant contributes \(-F_{ab}/2\), whose Laurent constant is zero because the completed first-ribbon trace is odd in \(u\). It is legitimate to remove this contribution only at this final stage.

## Positive-transfer reduction

The genuine two-transfer part has a stronger support property than the general signed dressing requires. Let the source and target pairs be descending, with gaps \(d=p_1-p_2>0\), \(e=q_1-q_2>0\), and total degree \(\Delta>0\). Put \(x=e-d\) and \(y=e+d\). Away from shared endpoints, the coefficient in (2) is

\[
f_\Delta=
\begin{cases}
0,&|x|>\Delta,\\[2pt]
\displaystyle\frac4{y^2-\Delta^2}
-\frac{4\mathbf1_{\{y<\Delta\}}}{x^2-\Delta^2},
&|x|<\Delta.
\end{cases}
\tag{15}
\]

Indeed, the antisymmetric extension of the equal-energy kernel is

\[
\omega(e,d)=-\frac{\operatorname{sgn}(e+d)}{e-d}
+\frac{\operatorname{sgn}(e-d)}{e+d}.
\]

Substituting it into
\(\Delta^{-1}[\omega(e,d+\Delta)+\omega(e,d-\Delta)-\omega(e-\Delta,d)-\omega(e+\Delta,d)]\)
proves (15) by cancellation on each sign chamber. The contact boundaries use the zero-diagonal convention in (2), not the divergent limits of (15).

Consequently the sorted matching has positive lengths

\[
L=q_1-p_1=\frac{\Delta+e-d}{2}>0,\qquad
M=q_2-p_2=\frac{\Delta-e+d}{2}>0.
\]

In these variables,

\[
f_\Delta=\frac1{(d-M)(d+L)}
+\frac{\mathbf1_{\{d<M\}}}{LM}.
\tag{16}
\]

The indicator can be removed by summing both positive matchings. When \(d<M\), the crossed matching has lengths \(M-d,L+d>0\), its rational coefficient is \(-1/(LM)\), and swapping its targets changes the fermionic sign. It supplies precisely the second term in (16). Thus the genuine four-distinct part of \([\Omega,C]\) equals

\[
\frac12
\sum_{\substack{L,M>0,\ p_1\ne p_2\\
\{p_1,p_2,p_1+L,p_2+M\}\ {\rm distinct}}}
\frac{\psi_{p_1+L}\psi_{p_2+M}\psi_{p_2}^*\psi_{p_1}^*}
{(p_1-p_2-M)(p_1-p_2+L)}.
\tag{17}
\]

The factor \(1/2\) removes simultaneous relabeling of the two moves. Initial occupations and vacancies are imposed by the fermions. Every term carries degree \(L+M\), hence the trace weight \(q^{b(L+M)}\). There is no unbounded opposite-sign transfer index in this outer commutator.

Since
\[
\frac1{(d-M)(d+L)}=\frac{\Gamma(0;d)-1}{LM},
\]
its exact dressed source-residue kernel is

\[
\boxed{
\frac{(1-L^2/b^2u^2)(1-M^2/b^2u^2)}
{2L^2M^2}\,
g_{L,\lambda}^{a,b}(z_1)g_{M,\lambda}^{a,b}(z_2)
\frac{\Gamma(0;z_2-z_1)^2-\Gamma(0;z_2-z_1)}
{\Gamma(bu;z_2-z_1)\Gamma(-bu;z_2-z_1)}.
}
\tag{18}
\]

The residues in (18) select four distinct, legal original-background endpoints. Its extension to nested contours must still include an explicit correction for the one-transfer contacts (3). Equation (18) is the difference between the two previously studied same-edge interactions, with its normalization fixed by the mode calculation; it does not license dropping either interaction's contact.

## Evaluated unrestricted contour

Let \(\mathcal N_\lambda^{a,b}\) denote the unrestricted nested contour of (18), summed with \(q^{b(L+M)}\). The exact [contact decomposition](outer-contact.md) separates it into the four-distinct channel and two explicit extra terms, \(\mathcal C_{\lambda,S}^{\rm legal}\) and \(\mathcal C_{\lambda,S}^{\rm blocked}\). The latter is a quadratic occupation insertion; a double-pole fusion can contribute even when the fused endpoint is already occupied. Such a contact has no legal final ribbon.

The unrestricted contour itself is evaluated by the established classical profile. With centered variables \(z_1=(L+1)/2+u\zeta_1\), \(z_2=(M+1)/2+u\zeta_2\),

\[
\frac{\Gamma(0)^2-\Gamma(0)}{\Gamma(bu)\Gamma(-bu)}
=\frac{LM}{u^2(\zeta_2-\zeta_1)^2}+O(u^{-4}).
\]

The two differentials supply \(u^2\), so only the leading classical profile ratio is needed. Write
\(\mathcal R=\mathcal R_{ab}(\zeta;q^3)\) as in [the classical-profile note](classical-profile.md). Then

\[
\boxed{
\operatorname{CT}_{u=\infty}
\left\langle\mathcal N_\lambda^{a,b}\right\rangle_{Q,3u}
=\frac12\operatorname{Res}_{\zeta_1=0}
\operatorname{Res}_{\zeta_2=0}
\frac{\log(1-q^b\mathcal R(\zeta_1))
\log(1-q^b\mathcal R(\zeta_2))}
{(\zeta_2-\zeta_1)^2}.
}
\tag{19}
\]

The second contour is outside the first. Fixed separated small circles make both logarithms normally convergent for sufficiently small \(|q|\), so (19) has positive radius of convergence. This is an evaluation of the unrestricted contour, not an identification with the outer commutator.

Using the precise contact formulas in that note, the remaining outer response is exactly

\[
\begin{aligned}
R_{\rm out}^{a,b}
={}&-\frac12\operatorname{Res}_{\zeta_1=0}
\operatorname{Res}_{\zeta_2=0}
\frac{\log(1-q^b\mathcal R(\zeta_1))
\log(1-q^b\mathcal R(\zeta_2))}
{(\zeta_2-\zeta_1)^2}\\
&+\operatorname{CT}_{u=\infty}
\left\langle\sum_{S\ge1}q^{bS}
\left[
\mathcal C_{\lambda,S}^{\rm legal}
+\mathcal C_{\lambda,S}^{\rm blocked}
+\sum_{\substack{p\in M(\lambda)\\p+S\notin M(\lambda)}}
S c_\lambda(p,S)K_{ab}(\lambda,\lambda+(p\to p+S);u)
\right]\right\rangle_{Q,3u}.
\end{aligned}
\tag{20}
\]

The two fusion terms are zero for \(S=1\). Their signs in (20) follow because the unrestricted contour adds them to the genuine four-distinct channel, whereas the exact one-transfer contribution before the outer minus sign is \(-Sc_\lambda K_{ab}\). Formula (20) supplies an evaluated analytic part and an explicit contact remainder; it does not presume that the remainder vanishes.

## Remaining analytic step

The degree-preserving gap variables in \(\Omega\) have the explicit logarithmic Fourier kernel in [the Jack-connection note](jack-connection.md). Formula (14) supplies their missing rational Ext dressing and their precise zero-energy contacts.

A convergence proof for the outer term now has to evaluate or bound the contact remainder on the second line of (20), preserving the occupied-versus-created endpoint distinction. The sign-chamber reduction removes the former opposite-transfer Fourier obstruction from this outer term, and (19) evaluates its unrestricted positive contour. The internal Hadamard connection terms have not been reduced by this argument. The uniform coefficient bounds alone still do not bound the contact-normalized finite part. No complete evaluation or positive-radius claim for \(R_{\rm out}^{a,b}\) is made here.
