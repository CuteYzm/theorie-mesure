## 9.3
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $A\in\mathcal T$. Alors $\PP(A^c)=1-\PP(A)$.

## 9.5
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $A,B\in\mathcal T$. Alors
$$\PP(A\cup B)=\PP(A)+\PP(B)-\PP(A\cap B).$$

## 9.12
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $(B_i)_{i\in I}$ un système complet d’événements (partition dénombrable de $\Omega$, $\PP(B_i)>0$ pour tout $i$). Alors, pour $A\in\mathcal T$,
$$\PP(A)=\sum_{i\in I}\PP(A\mid B_i)\PP(B_i)\quad\text{(probabilités totales)}.$$
Si de plus $\PP(A)>0$, pour tout $j\in I$,
$$\PP(B_j\mid A)=\frac{\PP(A\mid B_j)\PP(B_j)}{\sum_{i\in I}\PP(A\mid B_i)\PP(B_i)}\quad\text{(Bayes)}.$$

## 9.15
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $A,B\in\mathcal T$ tels que $\PP(A)>0$ et $\PP(B)>0$. Les trois propriétés suivantes sont équivalentes.

1. $\PP(B\mid A)=\PP(B)$.
2. $\PP(A\mid B)=\PP(A)$.
3. $\PP(A\cap B)=\PP(A)\PP(B)$.

## 9.29
Soit $X$ une variable aléatoire réelle. Alors $F_X$ est

1. croissante sur $\RR$.
2. de limite $0$ en $-\infty$ et $1$ en $+\infty$.
3. continue à droite en tout point.
4. pourvue d’une limite à gauche en tout point $a\in\RR$, égale à $F_X(a^-)=\PP(X<a)$.
5. discontinue en $a$ si et seulement si $a$ est un atome de $X$ (c’est-à-dire $\PP(X=a)>0$), le saut valant alors exactement $F_X(a)-F_X(a^-)=\PP(X=a)$.

## 9.31
Soit $(B_n)_{n\ge1}$ une suite de variables de Bernoulli indépendantes de paramètre $1/2$, et posons
$$X:=\sum_{n\ge1}\frac{2B_n}{3^n}.$$
Alors $X$ prend ses valeurs dans l’ensemble triadique de Cantor $C$ presque sûrement et sa loi est la mesure de Cantor $\nu_C$. De plus, $\PP(X=x)=0$ pour tout $x\in\RR$, alors que $\PP(X\in C)=1$ et $\lambda(C)=0$.

## 9.33
Soient $X,Y$ deux variables aléatoires réelles. Alors $\PP_X=\PP_Y\iff F_X=F_Y$.

## 9.38
Soit $f:\RR\to\RR_+$ mesurable telle que $\int_{\RR}f(t)\,\mathrm dt=1$. Alors l’application
$$\mu_f:\mathcal B(\RR)\to[0,1],\qquad A\mapsto\int_A f(t)\,\mathrm dt,$$
est une mesure de probabilité sur $(\RR,\mathcal B(\RR))$. Lorsqu’une variable aléatoire $X$ a pour loi $\mu_f$, on note $X\sim\mu_f$, ou, par abus de notation, $X\sim f$.

## 9.39
Soit $X$ une variable aléatoire réelle admettant une densité $f_X$ par rapport à la mesure de Lebesgue $\lambda$. Alors, pour tout $a\in\RR$,
$$\boxed{F_X(a)=\PP(X\le a)=\int_{]-\infty,a]}f_X(t)\,\mathrm d\lambda(t).}$$
Si $f_X$ est **continue en un point** $a\in\RR$, alors $F_X$ est **dérivable** en $a$ et
$$\boxed{F'_X(a)=f_X(a).}$$
De plus, $F_X$ est absolument continue et $F'_X=f_X$ $\lambda$-presque partout. Réciproquement, si $F_X$ est absolument continue, alors $X$ admet une densité, dont $F'_X$ est une version définie $\lambda$-presque partout.

## 9.40
Soit $X$ une variable aléatoire réelle, $\PP_X$ sa loi, $\lambda$ la mesure de Lebesgue sur $\RR$. Les deux assertions suivantes sont équivalentes.

1. $X$ admet une densité par rapport à la mesure de Lebesgue.
2. $\PP_X\ll\lambda$ (la loi de $X$ est absolument continue par rapport à $\lambda$).

Dans ce cas, la densité $f_X$ de $X$ n’est autre que la dérivée de Radon–Nikodym $\mathrm d\PP_X/\mathrm d\lambda$. Elle est unique à un ensemble $\lambda$-négligeable près (deux densités d’une même loi coïncident $\lambda$-presque partout). De plus, en tout point de continuité de $f_X$, la fonction de répartition $F_X$ est dérivable, de dérivée $F'_X=f_X$ (théorème fondamental du calcul intégral).

## 9.48
Soient $X,Y$ des variables aléatoires intégrables et $a,b\in\RR$.

1. Linéarité : $\EE(aX+bY)=a\EE(X)+b\EE(Y)$.
2. Constantes : $\EE(c)=c$ pour toute constante $c$.
3. Monotonie : $X\le Y$ $\PP$-p.p. implique $\EE(X)\le\EE(Y)$.
4. Contrôle absolu : $|\EE(X)|\le\EE(|X|)$.

Si de plus $X\in L^2(\PP)$, alors $\Var(X)\ge0$, $\Var(aX+b)=a^2\Var(X)$ et $\Var(X)=0$ si et seulement si $X=\EE(X)$ $\PP$-p.p.

## 9.50
Soit $X$ intégrable.

1. Si $X(\Omega)$ est fini ou dénombrable, alors
$$\boxed{\EE(X)=\sum_{x\in X(\Omega)}\PP(X=x)x}$$
(la série converge absolument, puisque $X$ est intégrable). Plus généralement, si $\PP(X\in S)=1$ pour un ensemble dénombrable $S$ (même lorsque l’image $X(\Omega)$ est plus grande), on peut sommer sur $S$. Pour tout événement $A\in\mathcal T$, on a de même
$$\begin{aligned}
\boxed{\EE(X\ind_A)}&=\sum_{x\in X(\Omega)}\PP(X\ind_A=x)x\\
&=\boxed{\sum_{x\in X(A)}\PP(A\cap\{X=x\})x}.
\end{aligned}$$
2. Si $X$ admet une densité $f_X$ par rapport à $\lambda$, alors
$$\boxed{\EE(X)=\int_{\RR}xf_X(x)\,\mathrm dx.}$$

## 9.53
Soit $X\ge0$ une variable aléatoire réelle, non nécessairement intégrable. Pour un tel $X$, on entend $\EE(X)=\int_\Omega X\,\mathrm d\PP$ au sens étendu, dans $[0,+\infty]$. Sa ==fonction de survie== est $t\mapsto\PP(X>t)$. La ==formule en couches== donne l’égalité dans $[0,+\infty]$ :
$$\boxed{\EE(X)=\int_0^{+\infty}\PP(X>t)\,\mathrm dt.}$$
Plus généralement, pour tout $p>0$,
$$\boxed{\EE(X^p)=p\int_0^{+\infty}t^{p-1}\PP(X>t)\,\mathrm dt.}$$
Si $X$ prend ses valeurs dans $\NN$, la ==version discrète== s’écrit
$$\boxed{\EE(X)=\sum_{n=0}^{+\infty}\PP(X>n).}$$
Toutes ces égalités restent valables lorsque l’espérance est infinie.

## 9.55
Si $X$ admet un moment d’ordre $2$, alors
$$\boxed{\Var(X)=\EE(X^2)-\EE(X)^2.}$$

## 9.57
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $X:\Omega\to\RR$ une variable aléatoire, $g:\RR\to\RR$ mesurable. Alors, dès que l’un des membres est bien défini,
$$\EE(g(X))=\int_{\RR}g(x)\,\mathrm d\PP_X(x).$$

## 9.58
Si $X\sim\mu_{f_X}$ et si $g:\RR\to\RR$ est mesurable, alors, dès que l’un des membres est bien défini,
$$\boxed{\EE(g(X))=\int_{\RR}g(x)f_X(x)\,\mathrm dx.}$$

## 9.59
Soit $k\ge1$ et supposons les moments considérés finis.

**Variable discrète.** Si $X$ prend ses valeurs dans un ensemble dénombrable $S$,
$$\EE(X^k)=\sum_{x\in S}x^k\PP(X=x).$$
De plus,
$$\begin{aligned}
\Var(X)&=\EE(X^2)-\EE(X)^2\\
&=\sum_{x\in S}x^2\PP(X=x)-\left(\sum_{x\in S}x\PP(X=x)\right)^2.
\end{aligned}$$
**Variable à densité.** Si $X$ admet une densité $f_X$,
$$\EE(X^k)=\int_{\RR}x^kf_X(x)\,\mathrm dx.$$
Et
$$\Var(X)=\int_{\RR}x^2f_X(x)\,\mathrm dx-\left(\int_{\RR}xf_X(x)\,\mathrm dx\right)^2.$$

## 9.63
Soit $X$ une variable aléatoire réelle positive, $a>0$. Alors
$$\PP(X\ge a)\le\frac{\EE(X)}a.$$

## 9.64
Soit $X$ une variable aléatoire réelle de carré intégrable. Alors, pour tout $\varepsilon>0$,
$$\PP(|X-\EE(X)|\ge\varepsilon)\le\frac{\Var(X)}{\varepsilon^2}.$$

## 9.65
Soient $X,Y$ deux variables aléatoires réelles de carré intégrable. Alors $XY$ est intégrable et
$$|\EE(XY)|\le\sqrt{\EE(X^2)}\sqrt{\EE(Y^2)}.$$

## 9.66
Soient $X,Y$ deux variables aléatoires réelles, $p,q\in]1,+\infty[$ conjugués ($1/p+1/q=1$). Si $\EE(|X|^p)<+\infty$ et $\EE(|Y|^q)<+\infty$, alors $XY$ est intégrable et
$$\EE(|XY|)\le\EE(|X|^p)^{1/p}\EE(|Y|^q)^{1/q}.$$

## 9.67
Soit $X$ une variable aléatoire réelle, $1\le q<p\le+\infty$. Si $X$ admet un moment d’ordre $p$ (ou est bornée, si $p=+\infty$), alors $X$ admet un moment d’ordre $q$ : $L^p(\Omega,\PP)\subset L^q(\Omega,\PP)$. Autrement dit, en probabilités, plus l’ordre du moment est élevé, plus l’hypothèse est forte.

## 9.68
Soient $p\in[1,+\infty[$ et $X,Y$ deux variables aléatoires réelles admettant un moment d’ordre $p$. Alors $X+Y$ admet un moment d’ordre $p$ et
$$\EE(|X+Y|^p)^{1/p}\le\EE(|X|^p)^{1/p}+\EE(|Y|^p)^{1/p}.$$

## 9.69
Soit $X$ une variable aléatoire réelle intégrable, $\varphi:\RR\to\RR$ convexe telle que $\varphi(X)$ soit également intégrable. Alors $\varphi(\EE(X))\le\EE(\varphi(X))$.

## 9.70
Soient $(X_n)_{n\ge1}$ et $X$ des variables aléatoires réelles (ou complexes) telles que

1. $X_n\to X$ presque sûrement.
2. Il existe une variable aléatoire $Y\ge0$, indépendante de $n$, telle que $\EE(Y)<+\infty$ et $|X_n|\le Y$ presque sûrement pour tout $n$.

Alors $X$ est intégrable, $\EE(|X_n-X|)\to0$, et en particulier $\EE(X_n)\to\EE(X)$. Pour la convergence dans $L^1$, on applique la convergence dominée à $|X_n-X|$, dominée par $2Y$.

## 9.75
Si $X\sim\mathcal B(n,p)$, alors $\EE(X)=np$ et $\Var(X)=np(1-p)$.

## 9.76
Soit $\lambda>0$. Pour tout entier $n>\lambda$, soit $X_n\sim\mathcal B(n,\lambda/n)$. Alors, pour tout entier fixé $k\ge0$,
$$\PP(X_n=k)\longrightarrow e^{-\lambda}\frac{\lambda^k}{k!}.$$
Autrement dit, le nombre de succès parmi un grand nombre d’occasions indépendantes, chacune ayant une petite probabilité de succès, est naturellement approché par une loi de Poisson de paramètre égal au nombre moyen d’événements.

## 9.80
Si $X$ suit la loi de Cauchy standard, alors $\EE(|X|)=+\infty$. $X$ n’est pas intégrable, et n’admet donc ni espérance ni variance.

## 9.83
Si $X\sim\operatorname{Gamma}(a,\lambda)$, avec $a,\lambda>0$, alors $\EE(X)=a/\lambda$ et $\Var(X)=a/\lambda^2$.

## 9.85
Soit $X\sim\mathcal N(\mu,\sigma^2)$ avec $\sigma>0$.

1. La variable centrée réduite $Z:=(X-\mu)/\sigma$ suit la loi $\mathcal N(0,1)$. En particulier, pour tout $t\in\RR$, $F_X(t)=\Phi((t-\mu)/\sigma)$.
2. La loi normale est sans atome : pour tout $a\in\RR$, $\PP(X=a)=0$. Ainsi $\PP(X<a)=\PP(X\le a)$ et $\PP(X\ge a)=\PP(X>a)$.
3. Si $\mu=0$, alors $X$ et $-X$ ont la même loi. En particulier, pour tout $t\in\RR$, $F_X(-t)=1-F_X(t)$. Pour la loi normale centrée réduite, cela s’écrit
$$\boxed{\Phi(-t)=1-\Phi(t).}$$

## 9.89
Si $T$ possède la densité $f_T(t)=\lambda e^{-\lambda t}\ind_{\{t>0\}}$, alors pour tous $s,t\ge0$,
$$\boxed{\PP(T>s+t\mid T>s)=\PP(T>t).}$$

## 9.94
Soit $X$ de densité $f_X$. Soit $h:I\to J$ un $C^1$-difféomorphisme entre deux intervalles, et supposons $\PP(X\in I)=1$. Alors $Y=h(X)$ possède sur $J$ la densité
$$\boxed{f_Y(y)=f_X(h^{-1}(y))\left|(h^{-1})'(y)\right|.}$$

## 9.95
Si $Y=aX+b$ avec $a\ne0$ et $X$ de densité $f_X$, alors
$$\boxed{f_Y(y)=\frac1{|a|}f_X\left(\frac{y-b}a\right).}$$
En particulier, si $X\sim\mathcal N(m,\sigma^2)$, alors $(X-m)/\sigma\sim\mathcal N(0,1)$.

## 9.103
Soient $X_1,\ldots,X_n$ des variables aléatoires réelles mutuellement indépendantes et $M:=\min(X_1,\ldots,X_n)$. Alors, pour tout $t\in\RR$,
$$\begin{aligned}
\PP(M>t)&=\prod_{i=1}^n \PP(X_i>t)\\
&=\prod_{i=1}^n(1-F_{X_i}(t)),
\end{aligned}$$
et donc
$$\boxed{F_M(t)=1-\prod_{i=1}^n(1-F_{X_i}(t)).}$$

## 9.107
Soient $X_1,X_2$ deux variables aléatoires réelles. Les trois propositions suivantes sont équivalentes.

1. $X_1$ et $X_2$ sont indépendantes.
2. La loi du couple $X=(X_1,X_2)$ est le produit tensoriel $\PP_X=\PP_{X_1}\otimes\PP_{X_2}$.
3. Pour toutes fonctions $\varphi,\psi:\RR\to\RR$ continues bornées, $\EE(\varphi(X_1)\psi(X_2))=\EE(\varphi(X_1))\,\EE(\psi(X_2))$.

## 9.108
Soient $X_1,X_2$ deux variables aléatoires réelles indépendantes.

1. Si $X_1,X_2$ sont intégrables, alors leur produit $X_1X_2$ est intégrable et $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$.
2. Si $X_1,X_2$ sont de carré intégrable, alors $X_1X_2$ est intégrable, $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$, et $\Var(X_1+X_2)=\Var(X_1)+\Var(X_2)$.

## 9.115
Soient $X,Y$ deux variables aléatoires à valeurs dans $\NN$. Si $G_X=G_Y$ (égalité des fonctions génératrices sur $[-1,1]$, ou même seulement au voisinage de $0$), alors $X$ et $Y$ ont la même loi.

## 9.117
Soit $X$ à valeurs dans $\NN$. La fonction $G_X$ est de classe $C^\infty$ sur $]-1,1[$ et, pour tout $j\ge0$,
$$G_X^{(j)}(s)=\sum_{k\ge j}\frac{k!}{(k-j)!}\PP(X=k)s^{k-j},\qquad |s|<1.$$
On a $G_X(1)=1$, $G_X$ est croissante et convexe sur $[0,1]$. Si $X$ admet une espérance finie, $G_X$ est dérivable à gauche en $1$ avec $G'_X(1^-)=\EE(X)$. Plus généralement, si $X$ admet un moment factoriel fini d’ordre $k\ge1$,
$$G_X^{(k)}(1^-)=\EE\bigl(X(X-1)\cdots(X-k+1)\bigr).$$
Si $X_1,\ldots,X_n$ sont mutuellement indépendantes à valeurs dans $\NN$, alors $G_{X_1+\cdots+X_n}=G_{X_1}\times\cdots\times G_{X_n}$.

## 10.2
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé et $X=(X_1,\ldots,X_n):\Omega\to\RR^n$. Alors $X$ est un vecteur aléatoire si et seulement si chacune de ses composantes $X_i$ est une variable aléatoire réelle.

## 10.5
Soient $X$ et $Y$ deux vecteurs aléatoires à valeurs dans $\RR^n$ (éventuellement définis sur des espaces probabilisés différents). Alors leurs lois jointes coïncident si et seulement si leurs fonctions de répartition jointes coïncident : $\PP_X=\PP_Y\iff F_X=F_Y$. En particulier, la fonction de répartition jointe d’un vecteur aléatoire détermine entièrement sa loi.

## 10.16
Si $X=(X_1,\ldots,X_n)$ est à densité, ses composantes sont indépendantes si et seulement si
$$f_X(x_1,\ldots,x_n)=\prod_{i=1}^n f_{X_i}(x_i)$$
pour $\lambda_n$-presque tout $(x_1,\ldots,x_n)\in\RR^n$. L’égalité est presque partout : deux densités d’une même loi peuvent différer sur un ensemble de mesure de Lebesgue nulle.

Si $X$ est discret, ses composantes sont indépendantes si et seulement si
$$\PP(X_1=x_1,\ldots,X_n=x_n)=\prod_i\PP(X_i=x_i)$$
pour tout $n$-uplet de valeurs.

## 10.19
Soient $X_1,\ldots,X_n$ des variables aléatoires réelles mutuellement indépendantes, et $g_1,\ldots,g_n:\RR\to\RR$ boréliennes. Alors $g_1(X_1),\ldots,g_n(X_n)$ sont des variables aléatoires réelles mutuellement indépendantes.

## 10.22
Pour $X,Y,Z\in L^2(\Omega,\PP)$ et $a,b\in\RR$,

1. $\Cov(X,Y)$ est bien définie (finie).
2. Symétrie : $\Cov(X,Y)=\Cov(Y,X)$.
3. Bilinéarité : $\Cov(aX+bY,Z)=a\Cov(X,Z)+b\Cov(Y,Z)$.
4. $\Cov(X,X)=\Var(X)$.

## 10.24
Pour $X,Y\in L^2$,
$$|\Cov(X,Y)|\le\sqrt{\Var(X)}\sqrt{\Var(Y)}.$$
En particulier $\rho(X,Y)\in[-1,1]$ lorsqu’il est défini. De plus, $|\rho(X,Y)|=1$ si et seulement si $Y$ est presque sûrement une fonction affine de $X$.

## 10.25
Si $X,Y\in L^2$ sont indépendantes, alors $\Cov(X,Y)=0$ (on dit qu’elles sont décorrélées).

## 10.30
La matrice $\Sigma_X$ est symétrique et semi-définie positive : pour tout $a=(a_1,\ldots,a_n)\in\RR^n$,
$$a^\top\Sigma_X a=\Var\left(\sum_i a_iX_i\right)\ge0.$$

## 10.32
Soit $X=(X_1,\ldots,X_n)\in L^2(\Omega;\RR^n)$, de vecteur d’espérance $m_X$ et de matrice de covariance $\Sigma_X$. Soient $A\in M_{p,n}(\RR)$ et $b\in\RR^p$ déterministes. Alors $Y=AX+b$ est un vecteur aléatoire de carré intégrable et
$$\boxed{\EE(Y)=A\EE(X)+b,\qquad \Sigma_Y=A\Sigma_XA^\top.}$$
Ces deux formules sont valables sans hypothèse d’indépendance entre les composantes de $X$, et sans hypothèse gaussienne.

## 10.33
Si $X,Y\in L^2(\Omega;\RR^n)$ sont deux vecteurs aléatoires indépendants, alors
$$\boxed{\begin{gathered}
\EE(X+Y)=\EE(X)+\EE(Y),\\
\Sigma_{X+Y}=\Sigma_X+\Sigma_Y.
\end{gathered}}$$

## 10.35
Soient $X,Y$ deux variables aléatoires indépendantes, à valeurs dans $\mathbb Z$. Alors, pour tout $k\in\mathbb Z$,
$$\PP(X+Y=k)=\sum_{j\in\mathbb Z}\PP(X=j)\PP(Y=k-j).$$

## 10.37
Soient $X,Y$ deux variables aléatoires indépendantes, de densités respectives $f_X,f_Y$. Alors $X+Y$ est à densité, de densité
$$f_{X+Y}(z)=\int_{\RR}f_X(x)f_Y(z-x)\,\mathrm dx=:(f_X*f_Y)(z)$$
pour $\lambda$-presque tout $z\in\RR$. Cette expression est finie pour presque tout $z$ et définit une densité de probabilité.

## 11.4
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $\mathcal G$ une sous-tribu de $\mathcal T$, $X$ une variable aléatoire intégrable. Il existe une variable aléatoire $Z$, $\mathcal G$-mesurable et intégrable, unique à l’égalité presque sûre près, telle que pour tout $A\in\mathcal G$,
$$\int_A Z\,\mathrm d\PP=\int_A X\,\mathrm d\PP.$$
On note $Z=\EE(X\mid\mathcal G)$, appelée espérance conditionnelle de $X$ sachant $\mathcal G$.

## 11.9
Soient $(\Omega,\mathcal T,\PP)$ un espace probabilisé et $\mathcal G\subseteq\mathcal T$ une sous-tribu. Alors l’inclusion naturelle
$$\boxed{L^2(\Omega,\mathcal G,\PP|_{\mathcal G})\subseteq L^2(\Omega,\mathcal T,\PP)}$$
identifie le premier espace à un sous-espace vectoriel fermé du second, pour la même norme $\|Z\|_2=(\int_\Omega |Z|^2\,\mathrm d\PP)^{1/2}$.

## 11.13
Soit $X$ intégrable et $Y(\Omega)$ fini ou dénombrable. On a
$$\boxed{\EE(X\mid Y)}=\sum_{\substack{y\in Y(\Omega)\\\PP(Y=y)>0}}\EE(X\mid Y=y)\ind_{\{Y=y\}}\quad\text{p.s.},$$
$$\boxed{\EE(X)}=\sum_{\substack{y\in Y(\Omega)\\\PP(Y=y)>0}}\EE(X\mid Y=y)\PP(Y=y).$$
La première expression est une **variable aléatoire**, la seconde est un **nombre** : c’est la formule de l’espérance totale.

## 11.15
Soit $\mathcal G$ une **tribu finie** sur $\Omega$ et $C_1,\ldots,C_r$ ses atomes non vides, qui forment une partition de $\Omega$. Une fonction $Z:\Omega\to\RR$ est $\mathcal G$-mesurable **si et seulement si** elle est constante sur chaque atome $C_j$. Autrement dit,
$$\boxed{\begin{gathered}
Z\text{ est }\mathcal G\text{-mesurable}\iff Z=\sum_{j=1}^r z_j\ind_{C_j}\\
\text{pour certains }z_j\in\RR.
\end{gathered}}$$

## 11.18
Soit $\mathcal G$ une tribu finie d’atomes $C_1,\ldots,C_r$ et $X$ une variable aléatoire intégrable. En ne retenant que les atomes de probabilité strictement positive,
$$\boxed{\EE(X\mid\mathcal G)=\sum_{\substack{1\le j\le r\\\PP(C_j)>0}}\frac{\EE(X\ind_{C_j})}{\PP(C_j)}\ind_{C_j}}\quad\text{p.s.}$$

## 11.23
Soient $(\Omega,\mathcal T,\PP)$, $\mathcal G,\mathcal H$ des sous-tribus avec $\mathcal H\subset\mathcal G\subset\mathcal T$, $X,Y$ intégrables et $\lambda\in\RR$.

1. Linéarité : $\EE(X+\lambda Y\mid\mathcal G)=\EE(X\mid\mathcal G)+\lambda\EE(Y\mid\mathcal G)$ p.s.
2. Positivité : si $X\ge0$ p.s., alors $\EE(X\mid\mathcal G)\ge0$ p.s.
3. Espérance totale : $\EE(\EE(X\mid\mathcal G))=\EE(X)$.
4. Tour, ou « la plus petite tribu gagne » : $\EE(\EE(X\mid\mathcal G)\mid\mathcal H)=\EE(X\mid\mathcal H)$.
5. Sortie des termes connus : si $Y$ est $\mathcal G$-mesurable et $XY$ intégrable, $\EE(XY\mid\mathcal G)=Y\EE(X\mid\mathcal G)$.
6. Indépendance : si $X$ est indépendante de $\mathcal G$ (i.e. de tout événement de $\mathcal G$), $\EE(X\mid\mathcal G)=\EE(X)$.
7. Jensen conditionnelle : si $\varphi:\RR\to\RR$ est convexe et $\varphi(X)$ intégrable, $\varphi(\EE(X\mid\mathcal G))\le\EE(\varphi(X)\mid\mathcal G)$ p.s.

## 11.32
Pour tout couple $(X,Y)$ de variables aléatoires réelles, il existe une loi conditionnelle de $X$ sachant $Y$, unique $\PP_Y$-presque partout (au sens où deux versions coïncident pour $\PP_Y$-presque tout $y$).

## 11.33
Soit $(\PP_{X\mid Y=y})_y$ une loi conditionnelle de $X$ sachant $Y$. Pour toute fonction $\varphi:\RR\to\RR$ mesurable telle que $\varphi(X)$ soit intégrable, en posant $h(y):=\int_{\RR}\varphi(x)\,\mathrm d\PP_{X\mid Y=y}(x)$ là où cette intégrale est finie (et en lui attribuant une valeur arbitraire ailleurs), on a
$$\EE(\varphi(X)\mid Y)=h(Y)\qquad\text{presque sûrement}.$$
En particulier, $\EE(X\mid Y=y)=\int_{\RR}x\,\mathrm d\PP_{X\mid Y=y}(x)$ et $\PP(X\in A\mid Y=y)=\PP_{X\mid Y=y}(A)$, lorsque ces expressions sont définies.

## 12.3
Pour toute variable aléatoire (réelle ou complexe) intégrable $Z$,
$$\boxed{|\EE(Z)|\le\EE(|Z|).}$$
En particulier, toute variable complexe bornée est intégrable sur un espace probabilisé, et $|\EE(Z)|\le\sup|Z|$.

## 12.6
Si $X:\Omega\to\mathbb Z$, alors $\varphi_X(t)=\sum_{k\in\mathbb Z}\PP(X=k)e^{itk}$.

## 12.7
Si $X$ a pour densité $f$, alors $\varphi_X(t)=\int_{\RR}e^{itx}f(x)\,\mathrm dx$.

## 12.12
Soit $X$ une variable aléatoire réelle, $\varphi_X$ sa fonction caractéristique. Alors

1. $\varphi_X$ est continue sur $\RR$.
2. $|\varphi_X(t)|\le\varphi_X(0)=1$ pour tout $t$.
3. Pour tous $a,b\in\RR$, $\varphi_{aX+b}(t)=e^{ibt}\varphi_X(at)$.

## 12.14
Si $X_1,\ldots,X_n$ sont mutuellement indépendantes, alors $\varphi_{\sum_{i=1}^n X_i}(t)=\prod_{i=1}^n\varphi_{X_i}(t)$.

## 12.16
Soit $X$ une variable aléatoire réelle, $F_X$ sa fonction de répartition, $\varphi_X$ sa fonction caractéristique. Pour tous $a<b$ points de continuité de $F_X$,
$$F_X(b)-F_X(a)=\lim_{N\to+\infty}\int_{-N}^N\frac{e^{-iat}-e^{-ibt}}{2i\pi t}\varphi_X(t)\,\mathrm dt.$$
En particulier, si $X,Y$ ont même fonction caractéristique, elles ont même loi.

## 12.29
Soit $X$ un vecteur gaussien de vecteur d’espérance $m=\EE(X)\in\RR^n$ et de matrice de covariance $\Sigma=\Sigma_X$. Alors, pour tout $t\in\RR^n$,
$$\varphi_X(t):=\EE(e^{it^\top X})=\exp\bigl(it^\top m-\tfrac12 t^\top\Sigma t\bigr).$$
En particulier, la loi de $X$ ne dépend que de $(m,\Sigma)$ : on la note $\mathcal N_n(m,\Sigma)$.

## 12.31
Un vecteur gaussien standard $Z$ est bien un vecteur gaussien, de loi $\mathcal N_n(0,I_n)$.

## 12.33
Soit $m\in\RR^n$, $\Sigma\in M_n(\RR)$ symétrique semi-définie positive. Il existe un vecteur gaussien $X$ de loi $\mathcal N_n(m,\Sigma)$.

## 12.39
Soit $X\sim\mathcal N_n(m,\Sigma)$ avec $\Sigma$ inversible (on dit que $X$ est non dégénéré). Alors $X$ est à densité, de densité
$$f_X(x)=\frac{\exp[-\tfrac12(x-m)^\top\Sigma^{-1}(x-m)]}{(2\pi)^{n/2}\sqrt{\det\Sigma}},\qquad x\in\RR^n.$$

## 12.43
Soit $X=(X^{(1)},X^{(2)})\sim\mathcal N_n(m,\Sigma)$ un vecteur gaussien, découpé en deux blocs $X^{(1)}\in\RR^{n_1}$, $X^{(2)}\in\RR^{n_2}$ ($n_1+n_2=n$). Alors $X^{(1)}$ et $X^{(2)}$ sont indépendants si et seulement si $\Cov(X^{(1)}_i,X^{(2)}_j)=0$ pour tout $i,j$ (c’est-à-dire si $\Sigma$ est diagonale par blocs).

## 12.50
Soit $X\sim\mathcal N_n(m,\Sigma)$, $B$ une matrice $p\times n$, $c\in\RR^p$. Alors $BX+c$ est un vecteur gaussien de $\RR^p$, de loi $\mathcal N_p(Bm+c,B\Sigma B^\top)$.

## 12.52
Si $X\sim\mathcal N_n(m_1,\Sigma_1)$ et $Y\sim\mathcal N_n(m_2,\Sigma_2)$ sont indépendants, alors $X+Y\sim\mathcal N_n(m_1+m_2,\Sigma_1+\Sigma_2)$.

## 13.9
Soit $(A_n)_{n\ge1}$ une suite d’événements sur un espace probabilisé $(\Omega,\mathcal T,\PP)$.

1. Premier lemme. Si $\sum_{n\ge1}\PP(A_n)<+\infty$, alors $\PP(\limsup_{n\to+\infty} A_n)=0$.
2. Second lemme (réciproque sous indépendance). Si les événements $A_n$ sont mutuellement indépendants et si $\sum_{n\ge1}\PP(A_n)=+\infty$, alors $\PP(\limsup_{n\to+\infty} A_n)=1$.

Rappelons que $\limsup_n A_n=\bigcap_{N\ge1}\bigcup_{n\ge N}A_n$ est l’événement « une infinité de $A_n$ se réalisent ». Le premier lemme a déjà été démontré en théorie de la mesure.

## 13.16
$(X_n)$ converge en loi vers $X$ si et seulement si $F_{X_n}(a)\to F_X(a)$ en tout point $a$ de continuité de $F_X$.

## 13.20
Soit $1\le p<q\le+\infty$. Si $X\in L^q$, alors $X\in L^p$ (autrement dit $L^q\subset L^p$ pour une mesure de probabilité). De plus, $\|X\|_p\le\|X\|_q$.

## 13.22
Sur un espace probabilisé, si $1\le p<q\le+\infty$ et si $X_n\to X$ dans $L^q$, alors $X_n\to X$ dans $L^p$.

## 13.23
Si $(X_n)$ converge dans $L^\infty$ vers $X$, alors $(X_n)$ converge presque sûrement vers $X$.

## 13.24
Pour tout $p\ge1$, si $(X_n)$ converge dans $L^p$ vers $X$, alors $(X_n)$ converge en probabilité vers $X$.

## 13.25
Si $(X_n)$ converge presque sûrement vers $X$, alors $(X_n)$ converge en probabilité vers $X$.

## 13.26
Si $(X_n)$ converge en probabilité vers $X$, alors $(X_n)$ converge en loi vers $X$.

## 13.constant
Soit $(X_n)$ une suite de variables aléatoires réelles et $c\in\RR$ une constante. Alors
$$X_n\xrightarrow{\text{loi}}c\iff X_n\xrightarrow{\PP}c.$$

## 13.27
Si $X_n\to X$ en loi dans $\RR^d$ et si $g:\RR^d\to\RR^k$ est continue, alors $g(X_n)\to g(X)$ en loi dans $\RR^k$.

## 13.27-extra
Soient $X_n,X$ des vecteurs aléatoires de $\RR^d$ et $g:\RR^d\to\RR^k$ une application continue.

1. Si $X_n\to X$ presque sûrement, alors $g(X_n)\to g(X)$ presque sûrement.
2. Si $X_n\to X$ en probabilité, alors $g(X_n)\to g(X)$ en probabilité.
3. Si $X_n\to X$ dans $L^p$, $1\le p<\infty$, et $g$ est lipschitzienne, alors $g(X_n)\to g(X)$ dans $L^p$.

## 13.31
Soient $(X_n)_{n\ge1}$ des variables aléatoires réelles et $X$ une variable aléatoire réelle. Alors
$$X_n\xrightarrow{\text{loi}}X\iff \forall t\in\RR,\quad\varphi_{X_n}(t)\longrightarrow\varphi_X(t).$$
Plus généralement, si $(\varphi_{X_n})$ converge simplement vers une fonction $\varphi$ continue en $0$, alors $\varphi$ est la fonction caractéristique d’une variable aléatoire $X$, et $(X_n)$ converge en loi vers $X$.

## 13.33
Soit $(X_n)_{n\ge1}$ une suite de variables aléatoires réelles indépendantes et identiquement distribuées, et posons $\overline X_n=\frac1n\sum_{i=1}^n X_i$.

1. Version à variance finie (13.33). Si $\EE(X_1)=\mu$ et $\Var(X_1)<+\infty$, alors $\overline X_n\to\mu$ en probabilité.
2. Version intégrable (13.43). Si $\EE(|X_1|)<+\infty$ et $\mu=\EE(X_1)$, alors $\overline X_n\to\mu$ en probabilité (donc en loi).

## 13.38
Soit $(X_n)_{n\ge1}$ une suite de variables aléatoires réelles indépendantes et identiquement distribuées, et posons $\overline X_n=\frac1n\sum_{i=1}^n X_i$.

1. Version avec moment d’ordre $4$ (13.38). Si $\EE(X_1^4)<+\infty$, alors $\overline X_n\to\EE(X_1)$ presque sûrement.
2. Loi forte de Kolmogorov (13.39). Si $\EE(|X_1|)<+\infty$, alors $\overline X_n\to\EE(X_1)$ presque sûrement.

## 13.46
Soit $(X_n)_{n\ge1}$ i.i.d., $\EE(X_1^2)<+\infty$, $\mu=\EE(X_1)$, $\sigma^2=\Var(X_1)>0$. Alors
$$\frac{\sum_{i=1}^n(X_i-\mu)}{\sigma\sqrt n}\xrightarrow[n\to+\infty]{\text{loi}}\mathcal N(0,1).$$

## 13.51
Soient $(X_n)_{n\ge1}$ des vecteurs aléatoires dans $\RR^d$ et $X$ un vecteur aléatoire dans $\RR^d$. Alors
$$X_n\xrightarrow{\text{loi}}X\iff \forall t\in\RR^d,\quad\varphi_{X_n}(t)\longrightarrow\varphi_X(t).$$
Plus généralement, si $(\varphi_{X_n})$ converge simplement sur $\RR^d$ vers une fonction $\varphi$ continue en $0$, alors $\varphi$ est la fonction caractéristique d’un vecteur aléatoire $X$, et $(X_n)$ converge en loi vers $X$.

## 13.52
Soit $(X_n)_{n\ge1}$ une suite de vecteurs aléatoires de $\RR^d$, $X$ un vecteur aléatoire de $\RR^d$. Alors
$$X_n\xrightarrow{\text{loi}}X\iff \forall u\in\RR^d,\quad u^\top X_n\xrightarrow{\text{loi}}u^\top X \quad(\text{dans }\RR).$$
Autrement dit, une suite de vecteurs aléatoires converge en loi si et seulement si toutes ses combinaisons linéaires réelles convergent en loi.

## 13.53
Soit $(X_n)_{n\ge1}$ une suite de vecteurs gaussiens, $X_n\sim\mathcal N_d(m_n,\Sigma_n)$. Si $m_n\to m$ et $\Sigma_n\to\Sigma$ (convergence coordonnée par coordonnée), alors $X_n$ converge en loi vers $X\sim\mathcal N_d(m,\Sigma)$.

## 13.55
Soit $(X_i)_{i\ge1}$ une suite de vecteurs aléatoires de $\RR^d$, indépendants entre eux et de même loi (au sens de l’indépendance des vecteurs aléatoires), de carré intégrable (chaque coordonnée admet un moment d’ordre $2$), d’espérance $m\in\RR^d$ et de matrice de covariance $\Sigma$. Alors
$$\sqrt n\,(\overline X_n-m)\xrightarrow[n\to+\infty]{\text{loi}}\mathcal N_d(0,\Sigma),$$
où $\overline X_n:=\frac1n\sum_{i=1}^n X_i$.
