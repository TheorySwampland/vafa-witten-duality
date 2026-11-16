# Profile Ward equation

Date: 2026-11-15. Status: exact spectral Ward identity and elliptic critical-point reduction, awaiting independent review. The final evaluation of the complete rank-three response at that critical point remains unproved.

## Result

The classical Jack profile appearing in the completed rank-three contour is an inverse coordinate for a logarithmic theta derivative. Its shift by three satisfies an exact nonlinear difference equation. Consequently, the physical factors $1-q^b\mathcal R_{ab}^{\rm NS}$ vanish on a degree-two elliptic divisor at three-torsion.

That divisor is the critical-point divisor of an explicit degree-three function on $\mathbb C^*/q^{3\mathbb Z}$. The function lies on a Tate normal-form cubic whose coefficients are known theta products. Its two nontrivial critical values contain exactly the square root in the proposed rank-three quadratic formula. Thus the desired identity is reduced to a concrete evaluation of the complete convergent contour at one specified elliptic critical coordinate. Identifying the spectral curve alone does not evaluate that contour.

## Spectral shift

Put

\[
\theta_Q(z)=(z;Q)_\infty(Q/z;Q)_\infty,
\qquad T_Q(z)=3z\partial_z\log\theta_Q(z),
\]

\[
\mathcal Y_-(\kappa;Q)
=\exp\operatorname{CT}_z\log(\kappa-T_Q(z)).
\tag{1}
\]

The logarithm is the large-$\kappa$ branch, subsequently continued to the spectral circles used in [the rank-three response](rank-three-convergence.md). The theta product gives

\[
T_Q(Qz)=T_Q(z)-3,\qquad T_Q(Q/z)=-T_Q(z).
\tag{2}
\]

The second identity also shows that the odd constant-term moments of $T_Q$ vanish. Thus the plus- and minus-sign definitions of the classical profile agree as large-$\kappa$ germs; retaining the sign in (1) makes the inverse-coordinate convention unambiguous.

There is a unique branch $z_*(\kappa;Q)$ satisfying

\[
T_Q(z_*)=\kappa,
\qquad z_*(\kappa;0)=\frac{\kappa}{\kappa-3}.
\]

Its exact relation to the profile is

\[
\boxed{
z_*(\kappa;Q)=\frac{\mathcal Y_-(\kappa;Q)}
{\mathcal Y_-(\kappa-3;Q)},
\qquad
\kappa=3D_z\log\theta_Q(z)\bigg|_{z=\mathcal Y_-(\kappa)/\mathcal Y_-(\kappa-3)}.
}
\tag{3}
\]

For a proof, write $G(\kappa)=\partial_\kappa\log\mathcal Y_-(\kappa)=\operatorname{CT}(\kappa-T_Q)^{-1}$. Choose a small circle $|z|=\rho$ on which $T_0$ is smaller in modulus than both $\kappa$ and $\kappa-3$, uniformly on a compact spectral set avoiding $0,3$. For $Q$ sufficiently small the same inequalities hold. By (2), $G(\kappa-3)$ is the corresponding integral on the outer circle $Q^{-1}\{|z|=\rho\}$. The annulus between them contains exactly one pole of $T_Q$, namely $z=1$.

Both boundary windings of $\kappa-T_Q(z)$ are zero: on the inner boundary this follows from the chosen inequality, and on the outer boundary it is the same assertion for $\kappa-3-T_Q$. The argument principle therefore gives exactly one zero, counted with multiplicity, in the annulus. It is simple and is the branch $z_*$. The reciprocal integrand has no pole at the theta pole. Hence

\[
G(\kappa)-G(\kappa-3)
=\frac1{z_*T'_Q(z_*)}
=\partial_\kappa\log z_*.
\]

The integration constant is one: as $\kappa\to\infty$, both $\mathcal Y_-(\kappa)/\mathcal Y_-(\kappa-3)$ and the zero approaching the theta pole $z=1$ tend to one. This proves (3), initially as an analytic germ and then by continuation on the specified spectral domains. It does not assert that $T_Q$ is globally one-to-one.

For $a+b=3$, the physical four-profile ratio consequently simplifies to

\[
\boxed{
\mathcal R_{ab}^{\rm NS}(\zeta;Q)
=\frac{\mathcal Y_-(\zeta+b)\mathcal Y_-(\zeta-3)}
{\mathcal Y_-(\zeta)\mathcal Y_-(\zeta-a)}
=\frac{z_*(\zeta+b;Q)}{z_*(\zeta;Q)}.
}
\tag{4}
\]

Thus no unknown profile function remains in this ratio once the inverse theta coordinate is chosen.

## Three-torsion critical divisor

Now set $Q=q^3$. If $v=z_*(\zeta)$, a zero of $1-q^b\mathcal R_{ab}^{\rm NS}(\zeta)$ obeys

\[
T_Q(q^{-b}v)-T_Q(v)-b=0.
\tag{5}
\]

The left side is $Q$-periodic and has exactly two simple poles on the elliptic curve, at $v=1$ and $v=q^b$. It therefore has two zeros counting multiplicity. It is invariant under $v\mapsto q^b/v$. For $b=1$, put $v=qw$; equation (5) becomes

\[
1+T_Q(qw)-T_Q(w)=0.
\tag{6}
\]

This is precisely the logarithmic critical-point equation of

\[
F(w)=w\frac{\theta_Q(qw)^3}{\theta_Q(w)^3},
\qquad D_w\log F=1+T_Q(qw)-T_Q(w).
\tag{7}
\]

The theta quasi-period shows $F(Qw)=F(w)$. Its divisor is $3[q^2]-3[1]$. Thus it is a degree-three elliptic function, with a triple zero and a triple pole; (6) gives its other two, generically simple, ramification points. The $b=2$ divisor is a translate of the $b=1$ divisor and supplies no independent critical pair.

The involution is particularly explicit:

\[
F(q^2/w)=\frac{q^2}{F(w)}.
\tag{8}
\]

It exchanges the two nontrivial critical points. Their critical values have product $q^2$.

## Explicit Tate cubic

Write $\theta=\theta_{q^3}$ and $t=\theta(q)=\theta(q^2)$. Define

\[
X(w)=w\frac{\theta(qw)\theta(q^2w)}{\theta(w)^2},
\qquad
Y(w)=-w\frac{\theta(qw)^3}{\theta(w)^3}=-F(w).
\tag{9}
\]

Both functions are elliptic. Their poles at $O=[1]$ have orders two and three respectively. Also

\[
X(q)=X(q^2)=0,\qquad Y(q)=-q,\qquad Y(q^2)=0,
\]

and $Y$ has a triple zero at $P=[q^2]$. They obey the exact cubic

\[
\boxed{Y^2+A XY+qY=X^3,}
\tag{10}
\]

where

\[
\boxed{
A=-\frac{(1-2T_Q(q))t}{\theta'_Q(1)}
=\frac{a(q)t}{P(Q)^2},
\qquad A^3=t^{12}+27q.
}
\tag{11}
\]

Here $P(Q)=\prod_{n\ge1}(1-Q^n)$, $\theta'_Q(1)=-P(Q)^2$, and $a(q)=\Theta_{A_2,0}(q)=1-2T_Q(q)$. The cubic-theta identity and product formulas proving the last equality are recorded with primary references in [the cubic-target note](cubic-theta-target.md).

To prove (10), the leading poles in $Y^2-X^3$ cancel by (9). Riemann–Roch on the elliptic curve expresses the remaining function as a linear combination of $1,X,Y,X^2,XY$. Its order at $P$ removes the coefficients of $1,X,X^2$. Evaluating at $[q]$ fixes the coefficient of $Y$ to $-q$. The remaining coefficient is $-A$.

For the value of $A$, use the local coordinate $w=q^2e^v$. The theta identities give

\[
X(w)=Bv\left(1+\left(T_Q(q)-\tfrac12\right)v+O(v^2)\right),
\]

\[
Y(w)=\frac{B^3}{q}v^3
\left(1+\left(T_Q(q)-\tfrac12\right)v+O(v^2)\right),
\qquad B=\frac{q\theta'_Q(1)}t.
\]

The coefficient of $v^4$ in $X^3-qY=A XY+Y^2$ is exactly (11). This derivation fixes the theta normalization and the sign of the Tate coefficient without a finite instanton calculation.

## Critical quadratic and the geometric target

At either nontrivial critical point of $Y$, differentiating (10) gives $3X^2=AY$. Since $Y\ne0$ there, substitution in (10) also gives

\[
X=-\frac{3(Y+q)}{2A},\qquad
\boxed{(Y+q)^2=\frac{4A^3}{27}Y.}
\tag{12}
\]

Let

\[
\mathfrak x=\frac{27q}{t^{12}},\qquad s=\sqrt{1+\mathfrak x},\qquad s(0)=1.
\]

Then the two critical values are

\[
Y_+=\frac{q(s+1)^2}{\mathfrak x},\qquad
Y_-=\frac{q(s-1)^2}{\mathfrak x},
\quad Y_+(0)=\frac4{27},\quad Y_+Y_-=q^2,
\]

\[
X_+=-\frac{t^8s^{1/3}(s+1)}9,
\qquad X_+(0)=-\frac29.
\tag{13}
\]

The old rank-three normalization is $J=P(Q)^{-1}e^{-R_3}$. Its proposed quadratic equation is algebraically equivalent, by the exact cubic-theta reduction, to the following concrete critical-coordinate evaluation:

\[
\boxed{
e^{-R_3(q)}\stackrel{?}{=}-\frac{9X_+(q)}{2A(q)t(q)^4},
\qquad
J(q)\stackrel{?}{=}-\frac{9X_+(q)}{2A(q)t(q)^4P(q^3)}.
}
\tag{14}
\]

Equivalently,

\[
e^{-2R_3}\stackrel{?}{=}\frac{27Y_+}{4At^8}.
\tag{15}
\]

If $r=q/Y_+$, the same target takes the simple form

\[
\boxed{
R_3(q)\stackrel{?}{=}\frac13\log(1+r(q))+
\frac23\log(1-r(q)).
}
\tag{16}
\]

All logarithms and roots in (13)–(16) have their prescribed cusp branches. Equations (3)–(13) are exact analytic or elliptic identities. The question marks in (14)–(16) mark the remaining physical evaluation: the complete same-edge, distinct-edge and diagonal contour from [the convergence theorem](rank-three-convergence.md) has not yet been shown to equal this critical-coordinate expression. Merely identifying its logarithmic zero divisor does not prove that equality, because the dispersion and covariance terms also contribute.

## Exact heat flow

Let $D=z\partial_z$, $D_q=q\partial_q$, $Q=q^3$, and $\mathsf S(Q)=\sum_{n\ge1}nQ^n/(1-Q^n)$. The Jacobi triple product is

\[
P(Q)\theta_Q(z)=\sum_{n\in\mathbb Z}(-1)^nQ^{n(n-1)/2}z^n.
\]

Termwise differentiation on compact annuli gives the exact heat identities

\[
\boxed{
D_q\log\theta_Q(z)
=\frac12DT_Q(z)+\frac16T_Q(z)^2-\frac12T_Q(z)+3\mathsf S(Q),
}
\]

\[
\boxed{D_qT_Q=(T_Q-\tfrac32)DT_Q+\tfrac32D^2T_Q.}
\tag{17}
\]

At a regular point of the inverse branch define

\[
\mathfrak h(\kappa;Q)
=\left.\frac{D^2T_Q}{DT_Q}\right|_{z=z_*(\kappa;Q)}.
\]

Differentiating $T_Q(z_*)=\kappa$ while holding $\kappa$ fixed yields

\[
\boxed{D_q\log z_*(\kappa;Q)
=-\kappa+\frac32-\frac32\mathfrak h(\kappa;Q).}
\tag{18}
\]

The explicit power of $q$ in the physical symbols cancels the affine part of this velocity:

\[
\boxed{
D_q\log\bigl(q^b\mathcal R_{ab}^{\rm NS}(\zeta;q^3)\bigr)
=-\frac32\bigl(\mathfrak h(\zeta+b;q^3)-\mathfrak h(\zeta;q^3)\bigr).
}
\tag{19}
\]

This is an exact differential Ward identity for the logarithms in the complete response, not only their zero divisor.

If $w_+(q)$ is the critical point of (7) with $w_+(0)=-1/2$, its motion contributes no term to $D_q\log F(w_+(q))$ because $D\log F=0$ there. Applying (17) to (7) and using $T_Q(qw_+)-T_Q(w_+)=-1$ gives

\[
\boxed{
D_q\log Y_+(q)
=1+\frac32\bigl(DT_Q(qw_+)-DT_Q(w_+)\bigr).
}
\tag{20}
\]

Finally the cubic-theta Jacobian $D_q\log\mathfrak x=a(q)^2$, proved in [the target note](cubic-theta-target.md), makes the desired scalar evaluation equivalent to the differential target

\[
\boxed{
D_qR_3(q)\stackrel{?}{=}
a(q)^2\left[-\frac13+
\frac1{2\sqrt{1+\mathfrak x}}-
\frac1{6(1+\mathfrak x)}\right],\qquad R_3(0)=0.
}
\tag{21}
\]

Equations (17)–(20) are proved heat identities. Equation (21) is the exact remaining evaluation target for the complete geometric energy, not a consequence of the heat equation alone.

## Fourier factorization

There is also an exact zero-product form for the Wiener–Hopf coefficients needed by the dispersion and covariance terms. Write on the auxiliary annulus

\[
\log(\kappa-T_Q(z))=\log\mathcal Y_-(\kappa)+
\sum_{n>0}\bigl(f_n(\kappa)z^n+f_{-n}(\kappa)z^{-n}\bigr).
\]

For $\kappa$ on a compact set avoiding $3\mathbb Z$ and $Q$ sufficiently small,

\[
\boxed{
f_n(\kappa)=\frac1n\sum_{m\ge0}Q^{mn}
\left(1-z_*(\kappa-3m)^{-n}\right),
\quad
f_{-n}(\kappa)=\frac1n\sum_{l\ge1}Q^{ln}
\left(1-z_*(\kappa+3l)^n\right).
}
\tag{22}
\]

Indeed, the zeros outside the auxiliary circle are $Q^{-m}z_*(\kappa-3m)$, while those inside are $Q^lz_*(\kappa+3l)$. The corresponding theta poles are $Q^{-m}$ and $Q^l$. Applying the residue theorem to $z^{-n}\partial_z\log(\kappa-T_Q(z))$ outward, and to $z^n\partial_z\log(\kappa-T_Q(z))$ inward, proves (22). The remote boundary integrals vanish: quasi-periodicity makes the logarithmic derivative $O(m^{-1})$ on the translated circles, in addition to their geometric weight. The root branch approaches one as its spectral argument tends to infinity, so the displayed sums converge normally.

For example the ordinary Szegő bilinear has the exact product

\[
\boxed{
\sum_{n>0}n f_n(\kappa)f_{-n}(\lambda)
=\sum_{m\ge0,\,l\ge1}
\log\frac{(1-Q^{m+l}/a_m)(1-Q^{m+l}b_l)}
{(1-Q^{m+l})(1-Q^{m+l}b_l/a_m)},
}
\tag{23}
\]

where $a_m=z_*(\kappa-3m)$ and $b_l=z_*(\lambda+3l)$. This follows by summing $\sum_{n>0}x^n/n=-\log(1-x)$ and is normally convergent on the same compact domains. An additional thermal factor $(1-Q^n)^{-1}$ is represented by one further geometric index. Thus the known dispersion and covariance kernels can be expressed through explicit theta-product building blocks of the same inverse spectral coordinate. Further cancellation among the physical sectors is still needed to turn (23) into the critical-coordinate evaluation.

The complete coherent first jet has a useful exact cancellation inside this product representation. Let $\mathcal J(\kappa)$ be the intrinsic jet of [the one-box response](one-box-lax-response.md), equation (14). Its auxiliary variable there is $w=z^{-1}$. Reversing the Fourier convention gives

\[
\mathcal J(\kappa)
=-\sum_{n>0}n f_{-n}(\kappa)\partial_\kappa f_n(\kappa)
+\sum_{n>0}\frac{Q^n}{1-Q^n}\partial_\kappa f_n(\kappa).
\]

By (22), $nf_{-n}=Q^n/(1-Q^n)-\sum_{l\ge1}Q^{ln}b_l^n$. The vacuum part of the dispersion term therefore cancels its entire explicit thermal-mean correction. Differentiating the positive coefficient in (22) and summing the remaining geometric series yields

\[
\boxed{
\mathcal J(\kappa;Q)
=\sum_{m\ge0,\,l\ge1}
\frac{Q^{m+l}b_l/a_m}{1-Q^{m+l}b_l/a_m}
\partial_\kappa\log a_m,
\quad a_m=z_*(\kappa-3m),\quad b_l=z_*(\kappa+3l).
}
\tag{24}
\]

Equivalently, this is the first-argument derivative of $\sum_{m,l}\log(1-Q^{m+l}b_l/a_m)$, with the second arguments held fixed during that derivative. It is not the total $\kappa$ derivative of that product, since the $b_l$ also depend on $\kappa$. Formula (24) converges normally on the domains of (22) and isolates a pure interaction between inside and outside spectral zeros. The explicit coherent-mean correction must therefore be retained to obtain this cancellation.

The physical shift by three telescopes this double image sum. Put $z_j=z_*(\kappa+3j)$ and

\[
\mathsf F_{p,q}(\kappa)=
\frac{Q^{q-p}z_q/z_p}{1-Q^{q-p}z_q/z_p}.
\]

Then (24) is $\mathcal J(\kappa)=\sum_{p\le0,\,q\ge1}\mathsf F_{p,q}\partial_\kappa\log z_p$. Reindexing both indices after replacing $\kappa$ by $\kappa-3$ cancels the entire common interior, leaving

\[
\boxed{
\begin{aligned}
\mathcal B(\kappa)&:=\mathcal J(\kappa)-\mathcal J(\kappa-3)\\
&=\partial_\kappa\log z_0\sum_{q\ge1}\mathsf F_{0,q}
-\sum_{p\le-1}\mathsf F_{p,0}\partial_\kappa\log z_p.
\end{aligned}
}
\tag{25}
\]

Thus the four coherent-jet terms in the physical insertion $\Xi_{ab}$ reduce exactly to $\mathcal B(\zeta+b)-\mathcal B(\zeta)$. Only interactions between the principal root and its inside or outside images remain. The inversion identity in (2) also implies $z_*(3-\kappa)=z_*(\kappa)^{-1}$ on the continued principal branches, providing an exact relation between these two boundary families. Equations (24)–(25) concern the coherent part of $\Xi$; the explicit argument derivatives and the already allocated hook covariance are separate.

The reflected boundary difference is in fact local. Write $G(\kappa)=\partial_\kappa\log\mathcal Y_-(\kappa)$ and $r(\kappa)=\partial_\kappa\log z_*(\kappa)$. Then

\[
\boxed{
\mathcal B(\kappa)-\mathcal B(3-\kappa)
=G(\kappa)+\left(\frac\kappa3-1\right)r(\kappa).
}
\tag{26}
\]

Here is a direct proof from the zero product. Put $z_j=z_*(\kappa+3j)$ and factor

\[
\kappa-T_Q(z)=\mathcal Y_-(\kappa)(1-z/z_0)U(z)V(z),
\]

\[
U(z)=\frac{\prod_{m\ge1}(1-Q^mz/z_{-m})}{\prod_{m\ge0}(1-Q^mz)},
\qquad
V(z)=\frac{\prod_{l\ge1}(1-Q^lz_l/z)}{\prod_{l\ge1}(1-Q^l/z)}.
\]

At the root, comparison with the first two logarithmic-coordinate derivatives of $T_Q$ gives

\[
\mathcal Y_-\,r\,U(z_0)V(z_0)=1,\qquad
D_z\log(UV)|_{z_0}=\frac{\mathfrak h(\kappa)-1}{2},
\qquad \frac{r'}r=-r\mathfrak h.
\]

Under $\kappa\mapsto3-\kappa$, the images satisfy $z_j\mapsto z_{-j}^{-1}$. Subtracting the two forms of (25) therefore yields

\[
\mathcal B(\kappa)-\mathcal B(3-\kappa)
=2rD_z\log(UV)|_{z_0}
-\frac d{d\kappa}\log(U(z_0)V(z_0))-r\mathsf P(z_0),
\]

where the contribution of the theta poles is

\[
\mathsf P(z_0)=\sum_{m\ge0}\frac{Q^mz_0}{1-Q^mz_0}
-\sum_{l\ge1}\frac{Q^l/z_0}{1-Q^l/z_0}
=-\frac{T_Q(z_0)}3=-\frac\kappa3.
\]

Substitution proves (26), with no residual image sum.

For the physical logarithm $f_b(\zeta)=\log(1-q^b\mathcal R_{ab}^{\rm NS}(\zeta))$, the inverse-coordinate involution gives $f_b(a-\zeta)=f_b(\zeta)$ on corresponding branches. If $L(\kappa)$ denotes the right side of (26), the coherent insertion satisfies

\[
\boxed{
\bigl[\mathcal B(\zeta+b)-\mathcal B(\zeta)\bigr]
+\bigl[\mathcal B(a-\zeta+b)-\mathcal B(a-\zeta)\bigr]
=L(\zeta+b)-L(\zeta).
}
\tag{27}
\]

This provides a local integrand identity for pairing the two reflected endpoint cycles. Deforming the actual physical cycles and combining their other terms still requires the prescribed covariance and contact allocation; (27) does not by itself replace that operation.

The explicit argument shifts in $\Xi$ simplify as well. Differentiating (3) gives $G(\kappa)-G(\kappa-3)=r(\kappa)$. The argument contribution for $b=1$ is therefore $-r(\zeta+1)$; for $b=2$ it is $-r(\zeta+1)-r(\zeta+2)$. Consequently the full coherent and argument insertion, before the separately allocated hook covariance, is

\[
\boxed{
\Xi_{ab}(\zeta)
=\mathcal B(\zeta+b)-\mathcal B(\zeta)
-\sum_{j=1}^{b}r(\zeta+j),\qquad b=1,2.
}
\tag{28}
\]

This is an exact simplification of the insertion in the completed response, rather than a newly proposed replacement for it.

The local reflection term has the explicit prime-form primitive

\[
\boxed{
L(\kappa)=\partial_\kappa\log
\left[\frac{\mathcal Y_-(\kappa)\theta_Q(z_*(\kappa))}{z_*(\kappa)}\right].
}
\tag{29}
\]

Indeed, $D\log\theta_Q(z_*)=\kappa/3$, so the derivative of the theta factor is $(\kappa/3)r$. This makes the local part of the reflected insertion directly integrable. The remaining physical task is the allocation of its endpoint-cycle jumps and the matching elliptic covariance energy.

## Period-cut gluing

The branch change across the central profile cut is explicit. Choose a fixed small $R>0$ and then $\epsilon>0$ sufficiently smaller than $R$. For $Q\ne0$ sufficiently small, the annulus

\[
|Q|/R<|z|<R
\]

contains no theta pole. For $|\kappa|<\epsilon$, the outer boundary winding of $\kappa-T_Q$ is $+1$, and its inner boundary winding is $-1$, by $T_Q(Q/z)=-T_Q(z)$. The argument principle gives exactly two inverse roots there. The same argument for $DT_Q$ gives two critical points. On any sector where $\sqrt Q$ is chosen, the rescaling $z=\sqrt Q\,w$ gives

\[
Q^{-1/2}T_Q(\sqrt Q\,w)\longrightarrow3(w^{-1}-w),\qquad
Q^{-1/2}DT_Q(\sqrt Q\,w)\longrightarrow-3(w+w^{-1})
\]

locally uniformly away from zero and infinity. Hence those critical points are simple for small $Q$, and their distinct critical values lie near $\pm6i\sqrt Q$. Choose a simple cut $\mathcal C_0$ joining them inside the $\kappa$ disk.

On a base region $\sqrt{|Q|}\ll|\kappa|<\epsilon$, the two roots are $z_*(\kappa)$ and $Qz_*(\kappa+3)$, by quasi-periodicity and their limiting locations. Continuation around either simple critical value swaps these roots. If $+$ and $-$ label the two banks, with $+$ continued from the principal branch, this proves

\[
\boxed{
z_-(\kappa)=Qz_+(\kappa+3),\qquad
z_-(\kappa+3)=Q^{-1}z_+(\kappa).
}
\tag{30}
\]

The shifted roots $z_*(\kappa+1)$ and $z_*(\kappa+2)$ are analytic across this central cut. Thus (30) also identifies exactly which images must be exchanged; replacing the cut merely by a change of sign of a local square root would not record the period shift.

Define the one-step physical ratio

\[
\mathsf X(\kappa)=q\frac{z_*(\kappa+1)}{z_*(\kappa)},\qquad
\mathsf X_2(\kappa)=\mathsf X(\kappa)\mathsf X(\kappa+1).
\]

Then $\mathsf X_b=q^b\mathcal R_{3-b,b}^{\rm NS}$, and (30) yields the exact multiplicative gluing

\[
\boxed{
\mathsf X_-(\kappa)=
\frac1{\mathsf X_+(\kappa+1)\mathsf X_+(\kappa+2)},
\qquad
(\mathsf X_2)_-(\kappa)=\frac1{\mathsf X_+(\kappa+2)}.
}
\tag{31}
\]

For $f_b=\log(1-\mathsf X_b)$, the branch-independent differential form of this statement is

\[
\boxed{
\begin{aligned}
df_1^-(\kappa)&=df_2^+(\kappa+1)
-d\log\bigl(\mathsf X_+(\kappa+1)\mathsf X_+(\kappa+2)\bigr),\\
df_2^-(\kappa)&=df_1^+(\kappa+2)-d\log\mathsf X_+(\kappa+2).
\end{aligned}
}
\tag{32}
\]

The differential can be taken in $\kappa$ or in the nome on a common continuation domain. For undifferentiated logarithms, each identity additionally has the locally constant branch of $\log(-1)$: $1-Y^{-1}=-(1-Y)/Y$. It is fixed by continuing all factors from the same base point along the prescribed path avoiding physical zeros. It must not be discarded as zero. In particular, the physical logarithms have additional zero cuts, and moving the original endpoint contour through them requires their jumps. Equations (31)–(32) give exact period welding while retaining that distinction; the differential target (21), together with its cusp constant, can avoid an arbitrary logarithm-constant convention.

The coherent insertion has an equally explicit index correction. Put

\[
\mathsf Z_3(\kappa)=Q\frac{z_*(\kappa+3)}{z_*(\kappa)}
=\mathsf X(\kappa)\mathsf X(\kappa+1)\mathsf X(\kappa+2).
\]

Only $z_0$ and $Qz_1$ in (24) change across the central cut. The functions $\mathcal J(\kappa\pm3)$ are analytic there. In the zero-pair sum, the crossing pair has $\mathsf F_{0,1}=\mathsf Z_3/(1-\mathsf Z_3)$ and transforms to $-1-\mathsf F_{0,1}$; its two logarithmic root derivatives are exchanged. All the other pairs either remain unchanged or exchange their index-zero and index-one boundary terms. This gives

\[
\mathcal J_-(\kappa)+\mathcal J_+(\kappa)
=\mathcal J(\kappa+3)+\mathcal J(\kappa-3)
+\partial_\kappa\log(1-\mathsf Z_3)-r(\kappa+3).
\]

Equivalently,

\[
\boxed{
\mathcal B_-(\kappa)
=\mathcal B_+(\kappa+3)
+\partial_\kappa\log(1-\mathsf Z_3)-r(\kappa+3).
}
\tag{33}
\]

The term $1-\mathsf Z_3$ vanishes precisely when the two central inverse roots collide. Its logarithmic derivative is the retained profile-index correction, not an optional constant.

Write $\Xi_b=\Xi_{3-b,b}$. Formula (28) implies both
$\Xi_1(\kappa)+\Xi_2(\kappa+1)$ and
$\Xi_2(\kappa)+\Xi_1(\kappa+2)$ equal
$\mathcal B(\kappa+3)-\mathcal B(\kappa)-\sum_{j=1}^3r(\kappa+j)$.
Substituting (33) therefore cancels every remaining $\mathcal B$ term and proves the complementary physical welding law

\[
\boxed{
\begin{aligned}
\Xi_1^-(\kappa)+\Xi_2^+(\kappa+1)
&=\Xi_2^-(\kappa)+\Xi_1^+(\kappa+2)\\
&=-\partial_\kappa\log\!left[
(1-\mathsf Z_3(\kappa))z_*(\kappa+1)z_*(\kappa+2)
\right].
\end{aligned}
}
\tag{34}
\]

This is the complete coherent and argument insertion's cut transformation, paired with (32); the connected hook source is allocated separately in the full elliptic energy. Equation (34) does not ignore the branchpoint correction, and introduces no unevaluated infinite image product.

## Marked annulus

The actual endpoint cycle selects the nonvanishing Tate critical branch without an arbitrary choice of a principal zero. Take $q>0$ small, choose $1<\gamma<3/2$, and put $\eta=q^\gamma$. Then

\[
\sqrt Q\ll\eta\ll q,\qquad Q=q^3.
\]

Fix an outer endpoint radius $\rho$ sufficiently small. The central profile cut lies inside $|\kappa|<\eta$. The inverse-coordinate expansion is uniform on $\eta\le|\kappa|\le\rho$: its errors are controlled by $O(\kappa)$ and $O(Q/\kappa^2)$. Consequently, on the inner circle,

\[
\mathcal R_{2,1}^{\rm NS}(\kappa)
=\frac{3}{2\kappa}(1+o(1)),\qquad
\mathcal R_{1,2}^{\rm NS}(\kappa)
=\frac6\kappa(1+o(1)).
\tag{35}
\]

Both ratios are holomorphic on this annulus. On the fixed outer circle, $q^b\mathcal R_{3-b,b}^{\rm NS}$ is uniformly small. On the inner circle, $q\mathcal R_{2,1}^{\rm NS}$ has modulus tending to infinity and winding $-1$, whereas $q^2\mathcal R_{1,2}^{\rm NS}$ tends uniformly to zero. The argument principle therefore proves that $1-q\mathcal R_{2,1}^{\rm NS}$ has exactly one zero in $\eta<|\kappa|<\rho$. The bound $|q^2\mathcal R_{1,2}^{\rm NS}|\le Cq^2/\eta$ throughout the annulus shows that its two-step counterpart has no zero there.

The marked one-step zero obeys $\kappa/q\to3/2$. Its elliptic coordinate $w=q^{-1}z_*(\kappa)$ tends to $-1/2$, so it is precisely the branch with $(X_+,Y_+)\to(-2/9,4/27)$ in (13). This is a uniform Rouché/argument-principle statement; it does not use a finite coefficient comparison. The two-step logarithm instead participates through the inner-sheet gluing (31), which is why selecting a separate outer principal two-step zero would be incorrect.

The new route is therefore specific: combine the complete genus-one contour into a theta-prime-form or Szegő expression on the Tate curve (10), then evaluate that expression at the branch in (13), or derive (21) from (19) and (32). No further coefficient comparison is needed to formulate or normalize this step.
