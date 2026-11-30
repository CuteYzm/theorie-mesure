## 9.29-I
Soit $X$ une variable aléatoire réelle. Alors sa fonction de répartition $F_X$ est

1. croissante sur $\RR$.
2. de limite $0$ en $-\infty$ et $1$ en $+\infty$.
3. continue à droite en tout point.

**Démonstration.**

**Croissance.** Si $a\le b$, alors $]-\infty,a]\subseteq]-\infty,b]$. Par croissance d’une mesure,
$$F_X(a)=\PP_X(]-\infty,a])\le\PP_X(]-\infty,b])=F_X(b).$$

**Limites.** Les demi-droites vérifient
$$\bigcap_{n\in\NN}]-\infty,-n]=\varnothing,\qquad\bigcup_{n\in\NN}]-\infty,n]=\RR.$$
La première famille est décroissante et de mesure finie, tandis que la seconde est croissante. Par continuité monotone,
$$\begin{aligned}
F_X(-n)&=\PP_X(]-\infty,-n])\longrightarrow\PP_X(\varnothing)=0,\\
F_X(n)&=\PP_X(]-\infty,n])\longrightarrow\PP_X(\RR)=1.
\end{aligned}$$
La monotonie de $F_X$ permet de passer de ces limites le long des entiers aux limites usuelles en $\pm\infty$.

**Continuité à droite.** Soit $a\in\RR$ et $(t_n)$ une suite décroissant vers $a$. Alors
$$\bigcap_{n\ge1}]-\infty,t_n]=]-\infty,a],$$
$$F_X(t_n)=\PP_X(]-\infty,t_n])\longrightarrow\PP_X(]-\infty,a])=F_X(a).$$
La continuité décroissante s’applique puisque les mesures sont finies. Ainsi $F_X$ est continue à droite en $a$. $\blacksquare$

## 9.29-II
Soit $X$ une variable aléatoire réelle. Alors sa fonction de répartition $F_X$ est

1. pourvue d’une limite à gauche en tout point $a\in\RR$, égale à $F_X(a^-)=\PP(X<a)$.
2. discontinue en $a$ si et seulement si $a$ est un atome de $X$ (c’est-à-dire $\PP(X=a)>0$), le saut valant alors exactement $F_X(a)-F_X(a^-)=\PP(X=a)$.

**Démonstration.** **Limite à gauche.** Soit $a\in\RR$ et $(t_n)$ une suite croissant vers $a$, avec $t_n<a$ pour tout $n$. Alors
$$\bigcup_{n\ge1}]-\infty,t_n]=]-\infty,a[,$$
$$F_X(t_n)=\PP_X(]-\infty,t_n])\longrightarrow\PP_X(]-\infty,a[)=\PP(X<a).$$
La monotonie de $F_X$ assure que cette limite ne dépend pas de la suite choisie : c’est la limite à gauche $F_X(a^-)$.

**Discontinuités et atomes.** Comme $F_X$ est continue à droite et possède une limite à gauche en tout point,
$$\begin{aligned}
F_X(a)-F_X(a^-)&=\PP(X\le a)-\PP(X<a)\\
&=\PP(\{X\le a\}\setminus\{X<a\})=\PP(X=a).
\end{aligned}$$
Par conséquent, $F_X(a)\ne F_X(a^-)$ si et seulement si $\PP(X=a)>0$, c’est-à-dire si et seulement si $a$ est un atome de $X$. Le saut vaut donc exactement $\PP(X=a)$. $\blacksquare$

## 9.33
Soient $X,Y$ deux variables aléatoires réelles. Alors $\PP_X=\PP_Y\iff F_X=F_Y$.

**Démonstration.** Si $\PP_X=\PP_Y$, alors, pour tout $a\in\RR$,
$$F_X(a)=\PP_X(]-\infty,a])=\PP_Y(]-\infty,a])=F_Y(a).$$
Réciproquement, supposons $F_X=F_Y$ et posons $\mathcal C=\{\,]-\infty,a]:a\in\RR\,\}$. La famille $\mathcal C$ est un $\pi$-système, car
$$]-\infty,a]\cap]-\infty,b]=]-\infty,\min(a,b)],$$
et elle engendre $\mathcal B(\RR)$. De plus, pour tout $a\in\RR$,
$$\PP_X(]-\infty,a])=F_X(a)=F_Y(a)=\PP_Y(]-\infty,a]).$$
Ainsi les deux mesures de probabilité $\PP_X$ et $\PP_Y$ coïncident sur le $\pi$-système générateur $\mathcal C$. Le « Lemme des classes monotones », conséquence du théorème $\pi$–$\lambda$ de Dynkin, donne alors $\PP_X=\PP_Y$ sur $\mathcal B(\RR)$. $\blacksquare$

## 9.53
Soit $X\ge0$ une variable aléatoire réelle, non nécessairement intégrable. On entend $\EE(X)=\int_\Omega X\,\mathrm d\PP$ au sens étendu, dans $[0,+\infty]$. Sa ==fonction de survie== est $t\mapsto\PP(X>t)$. La ==formule en couches== donne
$$\boxed{\EE(X)=\int_0^{+\infty}\PP(X>t)\,\mathrm dt.}$$
Plus généralement, pour tout $p>0$,
$$\boxed{\EE(X^p)=p\int_0^{+\infty}t^{p-1}\PP(X>t)\,\mathrm dt.}$$
Si $X$ prend ses valeurs dans $\NN$, la ==version discrète== s’écrit
$$\boxed{\EE(X)=\sum_{n=0}^{+\infty}\PP(X>n).}$$
Toutes ces égalités restent valables lorsque l’espérance est infinie.

**Démonstration.** Pour tout $x\ge0$, on a l’identité ponctuelle $x=\int_0^{+\infty}\ind_{\{t<x\}}\,\mathrm dt$. En l’appliquant à $x=X(\omega)$, puis en utilisant le théorème de Fubini–Tonelli pour la fonction positive mesurable $(\omega,t)\mapsto\ind_{\{0\le t<X(\omega)\}}$, on obtient
$$\begin{aligned}
\EE(X)&=\int_\Omega\int_0^{+\infty}\ind_{\{t<X(\omega)\}}\,\mathrm dt\,\mathrm d\PP(\omega)\\
&=\int_0^{+\infty}\int_\Omega\ind_{\{X(\omega)>t\}}\,\mathrm d\PP(\omega)\,\mathrm dt\\
&=\int_0^{+\infty}\PP(X>t)\,\mathrm dt.
\end{aligned}$$
Aucune hypothèse d’intégrabilité n’est requise car l’intégrande est positive. Pour $p>0$, la même preuve utilise l’identité $x^p=\int_0^{+\infty}pt^{p-1}\ind_{\{t<x\}}\,\mathrm dt$. Enfin, si $X$ est à valeurs dans $\NN$, on dispose de l’identité ponctuelle $X=\sum_{n\ge0}\ind_{\{X>n\}}$ et le théorème de convergence monotone autorise l’échange de l’espérance et de la somme croissante de termes positifs. $\blacksquare$

## 9.38
Soit $f:\RR\to\RR_+$ mesurable telle que $\int_{\RR}f(t)\,\mathrm dt=1$. Alors
$$\mu_f:\mathcal B(\RR)\to[0,1],\qquad A\mapsto\int_A f(t)\,\mathrm dt,$$
est une mesure de probabilité sur $(\RR,\mathcal B(\RR))$. Lorsqu’une variable aléatoire $X$ a pour loi $\mu_f$, on note $X\sim\mu_f$ ou, par abus de notation, $X\sim f$.

**Démonstration.** On a $\mu_f(\RR)=\int_{\RR}f\,\mathrm dt=1$ par hypothèse. La positivité est immédiate puisque $f\ge0$. Enfin, si $(A_n)_{n\ge1}$ sont des boréliens deux à deux disjoints, alors $\ind_{\bigcup_{n\ge1}A_n}=\sum_{n\ge1}\ind_{A_n}$, et le théorème de convergence monotone donne
$$\begin{aligned}
\mu_f\Bigl(\bigcup_{n\ge1}A_n\Bigr)
&=\int_{\RR}\ind_{\bigcup_{n\ge1}A_n}f\,\mathrm dt\\
&=\sum_{n\ge1}\int_{\RR}\ind_{A_n}f\,\mathrm dt
=\sum_{n\ge1}\mu_f(A_n).
\end{aligned}$$
Ainsi $\mu_f$ est bien une mesure de probabilité. $\blacksquare$

## 9.57
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé, $X:\Omega\to\RR$ une variable aléatoire, $g:\RR\to\RR$ mesurable. Alors, dès que les intégrales sont définies au sens étendu (sans indétermination $+\infty-\infty$),
$$\EE(g(X))=\int_{\RR}g(x)\,\mathrm d\PP_X(x).$$

**Démonstration.** **Cas de l’indicatrice.** Soit $g=\ind_A$, $A$ borélien. Alors
$$\begin{aligned}
\EE(\ind_A(X))&=\int_\Omega \ind_A(X)\,\mathrm d\PP\\
&=\PP(X\in A)=\PP_X(A)=\int_{\RR}\ind_A\,\mathrm d\PP_X.
\end{aligned}$$
La troisième égalité est la définition de la loi image, et la dernière celle de l’intégrale d’une indicatrice.

**Cas étagé.** Si $g=\sum_{i=1}^n a_i\ind_{A_i}$, la linéarité de l’intégrale donne
$$\begin{aligned}
\EE(g(X))&=\sum_{i=1}^n a_i\int_{\RR}\ind_{A_i}\,\mathrm d\PP_X\\
&=\int_{\RR}\left(\sum_{i=1}^n a_i\ind_{A_i}\right)\,\mathrm d\PP_X
=\int_{\RR}g\,\mathrm d\PP_X.
\end{aligned}$$

**Cas positif.** Par le lemme d’approximation, on choisit une suite $(g_n)$ de fonctions étagées positives telle que $g_n\uparrow g$. Alors $g_n(X)\uparrow g(X)$ et, par le théorème de convergence monotone appliqué des deux côtés,
$$\EE(g(X))=\lim_n\EE(g_n(X))=\lim_n\int_{\RR}g_n\,\mathrm d\PP_X=\int_{\RR}g\,\mathrm d\PP_X.$$

**Cas de signe quelconque.** On écrit $g=g^+-g^-$. Le cas positif s’applique séparément à $g^+$ et à $g^-$. Dès que l’expression est bien définie,
$$\begin{aligned}
\EE(g(X))&=\EE(g^+(X))-\EE(g^-(X))\\
&=\int_{\RR}g^+\,\mathrm d\PP_X-\int_{\RR}g^-\,\mathrm d\PP_X
=\int_{\RR}g\,\mathrm d\PP_X.
\end{aligned}$$
$\blacksquare$

## 9.69
Soit $X$ une variable aléatoire réelle intégrable, $\varphi:\RR\to\RR$ convexe telle que $\varphi(X)$ soit également intégrable. Alors $\varphi(\EE(X))\le\EE(\varphi(X))$. Il s’agit du cas particulier $\mu=\PP$, donc $\mu(\Omega)=1$, de l’inégalité de Jensen.

**Démonstration.** Posons $m=\EE(X)$. La fonction $\varphi$, convexe et finie sur $\RR$, admet en $m$ une pente de sous-gradient $a\in\RR$ (par exemple $a\in[\varphi'_{\mathrm g}(m),\varphi'_{\mathrm d}(m)]$). Ainsi, pour tout $x\in\RR$,
$$\varphi(x)\ge\varphi(m)+a(x-m).$$
En évaluant en $x=X(\omega)$ puis en prenant l’espérance, ce qui est licite par les hypothèses d’intégrabilité et la linéarité, on obtient
$$\EE(\varphi(X))\ge\varphi(m)+a(\EE(X)-m)=\varphi(m)=\varphi(\EE(X)).$$
$\blacksquare$

## 9.70
Soient $(X_n)_{n\ge1}$ et $X$ des variables aléatoires réelles (ou complexes) telles que

1. $X_n\to X$ presque sûrement.
2. Il existe une variable aléatoire $Y\ge0$, indépendante de $n$, telle que $\EE(Y)<+\infty$ et $|X_n|\le Y$ presque sûrement pour tout $n$.

Alors $X$ est intégrable, $\EE(|X_n-X|)\to0$, et en particulier $\EE(X_n)\to\EE(X)$. L’inégalité $|X_n-X|\le2Y$ permet également de montrer la convergence dans $L^1$.

**Démonstration.** Quitte à supprimer un ensemble négligeable (réunion dénombrable des ensembles exceptionnels), on peut supposer simultanément que $X_n\to X$ et $|X_n|\le Y$ partout. Par passage à la limite, $|X|\le Y$ : $X$ est donc intégrable.

Posons $Z_n=|X_n-X|$. Alors $Z_n\to0$ presque sûrement et $0\le Z_n\le2Y$. Les variables $2Y-Z_n$ sont mesurables, positives et convergent presque sûrement vers $2Y$. Par le lemme de Fatou,
$$\begin{aligned}
2\EE(Y)&=\EE\bigl(\liminf_n(2Y-Z_n)\bigr)\\
&\le\liminf_n\EE(2Y-Z_n)
=2\EE(Y)-\limsup_n\EE(Z_n).
\end{aligned}$$
Comme $\EE(Y)<+\infty$, on simplifie et on obtient $\limsup_n\EE(Z_n)\le0$. D’autre part $\EE(Z_n)\ge0$, donc $\EE(|X_n-X|)\to0$. Finalement,
$$|\EE(X_n)-\EE(X)|\le\EE(|X_n-X|)\longrightarrow0.$$
Cette démonstration vaut également pour des variables complexes, grâce au module. $\blacksquare$

## 9.76
Soit $\lambda>0$. Pour tout entier $n>\lambda$, soit $X_n\sim\mathcal B(n,\lambda/n)$. Alors, pour tout entier fixé $k\ge0$, $\PP(X_n=k)\to e^{-\lambda}\lambda^k/k!$. Autrement dit, le nombre de succès parmi un grand nombre d’occasions indépendantes, chacune ayant une petite probabilité de succès, est naturellement approché par une loi de Poisson de paramètre égal au nombre moyen d’événements.

**Démonstration.** Pour $k$ fixé,
$$\PP(X_n=k)=\binom nk\left(\frac\lambda n\right)^k\left(1-\frac\lambda n\right)^{n-k}.$$
Or
$$\frac{\binom nk}{n^k}=\frac{n(n-1)\cdots(n-k+1)}{k!\,n^k}\longrightarrow\frac1{k!},$$
$\left(1-\frac\lambda n\right)^n\to e^{-\lambda}$ et $\left(1-\frac\lambda n\right)^{-k}\to1$. Le produit donne la limite annoncée. $\blacksquare$

## 9.108-I
Soient $X_1,X_2$ deux variables aléatoires réelles indépendantes et intégrables. Alors $X_1X_2$ est intégrable et $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$.

**Démonstration.** Par indépendance de $X_1$ et $X_2$, $\PP_{(X_1,X_2)}=\PP_{X_1}\otimes\PP_{X_2}$. Les variables $X_1,X_2$ étant intégrables, Tonelli donne
$$\begin{aligned}
\int_{\RR^2}|x_1x_2|\,\mathrm d(\PP_{X_1}\otimes\PP_{X_2})
&=\left(\int_{\RR}|x_1|\,\mathrm d\PP_{X_1}\right)
  \left(\int_{\RR}|x_2|\,\mathrm d\PP_{X_2}\right)\\
&<+\infty.
\end{aligned}$$
Ainsi $X_1X_2$ est intégrable. Par la formule de transfert appliquée au couple $(X_1,X_2)$ et à $h(x_1,x_2)=x_1x_2$,
$$\EE(X_1X_2)=\int_{\RR^2}x_1x_2\,\mathrm d(\PP_{X_1}\otimes\PP_{X_2}).$$
L’intégrabilité établie ci-dessus permet d’appliquer le théorème de Fubini. On obtient
$$\EE(X_1X_2)=\left(\int_{\RR}x_1\,\mathrm d\PP_{X_1}\right)\left(\int_{\RR}x_2\,\mathrm d\PP_{X_2}\right).$$
Une nouvelle application de la formule de transfert, séparément à $X_1$ et à $X_2$, donne
$$\boxed{\EE(X_1X_2)=\EE(X_1)\EE(X_2).}$$
$\blacksquare$

## 9.108-II
Soient $X_1,X_2$ deux variables aléatoires réelles indépendantes et de carré intégrable. Alors $X_1X_2$ est intégrable, $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$ et $\Var(X_1+X_2)=\Var(X_1)+\Var(X_2)$.

**Démonstration.** Supposons $X_1,X_2\in L^2(\Omega,\PP)$. Par l’inégalité de Cauchy–Schwarz,
$$\EE(|X_1X_2|)\le\sqrt{\EE(X_1^2)}\sqrt{\EE(X_2^2)}<+\infty,$$
donc $X_1X_2$ est intégrable et la partie (I) s’applique. Par la formule de Koenig–Huygens et la linéarité de l’espérance,
$$\Var(X_1+X_2)=\EE((X_1+X_2)^2)-\EE(X_1+X_2)^2.$$
En développant les deux carrés,
$$\begin{aligned}
\Var(X_1+X_2)={}&\EE(X_1^2)+2\EE(X_1X_2)+\EE(X_2^2)\\
&-\EE(X_1)^2-2\EE(X_1)\EE(X_2)-\EE(X_2)^2.
\end{aligned}$$
Comme $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$, les termes croisés s’annulent. Il reste
$$\Var(X_1+X_2)=\Var(X_1)+\Var(X_2).$$
$\blacksquare$

## 10.2
Soit $(\Omega,\mathcal T,\PP)$ un espace probabilisé et $X=(X_1,\ldots,X_n):\Omega\to\RR^n$. Alors $X$ est un vecteur aléatoire si et seulement si chacune de ses composantes $X_i$ est une variable aléatoire réelle.

**Démonstration.** Supposons que $X$ soit un vecteur aléatoire. Pour tout $i\in\{1,\ldots,n\}$ et tout $B\in\mathcal B(\RR)$, la projection $\pi_i:\RR^n\to\RR$ est continue, donc mesurable. Ainsi, $\pi_i^{-1}(B)\in\mathcal B(\RR^n)$ et
$$\{X_i\in B\}=\{X\in\pi_i^{-1}(B)\}\in\mathcal T.$$
Chaque $X_i$ est donc une variable aléatoire réelle.

Réciproquement, supposons que les $X_i$ soient toutes des variables aléatoires réelles. Pour chaque pavé borélien $B_1\times\cdots\times B_n$, où $B_i\in\mathcal B(\RR)$,
$$\{X\in B_1\times\cdots\times B_n\}=\bigcap_{i=1}^n\{X_i\in B_i\}\in\mathcal T.$$
Les pavés $\prod_{i=1}^n]-\infty,a_i]$ engendrent $\mathcal B(\RR^n)$ et sont un cas particulier des pavés considérés. La caractérisation de la mesurabilité par une famille génératrice montre que $X$ est un vecteur aléatoire. Il s’agit de la version probabiliste de la caractérisation des fonctions mesurables à valeurs vectorielles. $\blacksquare$

## 10.5
Soient $X,Y$ deux vecteurs aléatoires à valeurs dans $\RR^n$, éventuellement définis sur des espaces probabilisés différents. Leurs lois jointes coïncident si et seulement si leurs fonctions de répartition jointes coïncident : $\PP_X=\PP_Y\iff F_X=F_Y$. En particulier, la fonction de répartition jointe détermine entièrement la loi d’un vecteur aléatoire.

**Démonstration.** Si $\PP_X=\PP_Y$, alors, pour tout $(x_1,\ldots,x_n)\in\RR^n$,
$$\begin{aligned}
F_X(x_1,\ldots,x_n)&=\PP_X\left(\prod_{i=1}^n]-\infty,x_i]\right)\\
&=\PP_Y\left(\prod_{i=1}^n]-\infty,x_i]\right)=F_Y(x_1,\ldots,x_n).
\end{aligned}$$
Réciproquement, supposons $F_X=F_Y$. Les deux mesures de probabilité coïncident sur tous les pavés $\prod_{i=1}^n]-\infty,x_i]$. Cette famille est stable par intersection finie, car l’intersection de deux tels pavés s’obtient en prenant le minimum des bornes pour chaque coordonnée. Elle engendre $\mathcal B(\RR^n)$. Les mesures étant finies et de même masse totale $1$, le lemme des classes monotones entraîne $\PP_X=\PP_Y$. C’est l’analogue en dimension $n$ de la caractérisation de la loi par la fonction de répartition. $\blacksquare$

## 10.16
Si $X=(X_1,\ldots,X_n)$ est à densité, ses composantes sont indépendantes si et seulement si
$$f_X(x_1,\ldots,x_n)=\prod_{i=1}^n f_{X_i}(x_i)$$
pour $\lambda_n$-presque tout $(x_1,\ldots,x_n)\in\RR^n$. L’égalité est presque partout : deux densités d’une même loi peuvent différer sur un ensemble de mesure de Lebesgue nulle. Si $X$ est discret, ses composantes sont indépendantes si et seulement si
$$\PP(X_1=x_1,\ldots,X_n=x_n)=\prod_i\PP(X_i=x_i)$$
pour tout $n$-uplet de valeurs.

**Démonstration.** Traitons le cas à densité. Le cas discret se traite de façon analogue, en remplaçant les intégrales par des sommes.

**Sens direct.** Si les composantes sont indépendantes, $\PP_X=\PP_{X_1}\otimes\cdots\otimes\PP_{X_n}$. Pour tout pavé $A_1\times\cdots\times A_n$,
$$\begin{aligned}
\PP(X\in A_1\times\cdots\times A_n)&=\prod_{i=1}^n\PP_{X_i}(A_i)\\
&=\prod_{i=1}^n\int_{A_i}f_{X_i}(x_i)\,\mathrm dx_i\\
&=\int_{A_1\times\cdots\times A_n}\prod_{i=1}^n f_{X_i}(x_i)\,\mathrm d\lambda_n.
\end{aligned}$$
La dernière égalité suit de Tonelli appliqué à la fonction positive $\prod_i f_{X_i}(x_i)$. Ainsi $\PP_X$ et la mesure de densité $\prod_i f_{X_i}$ coïncident sur les pavés, un $\pi$-système engendrant $\mathcal B(\RR^n)$. Les deux mesures étant finies, de masse totale $1$, elles coïncident partout par le lemme des classes monotones. Par unicité de la dérivée de Radon–Nikodym, $f_X=\prod_i f_{X_i}$ $\lambda_n$-presque partout.

**Réciproque.** Si la densité jointe est le produit des marginales $\lambda_n$-presque partout, alors pour tout pavé, par Fubini–Tonelli,
$$\begin{aligned}
\PP(X\in A_1\times\cdots\times A_n)
&=\int_{A_1\times\cdots\times A_n}\prod_i f_{X_i}(x_i)\,\mathrm d\lambda_n\\
&=\prod_i\int_{A_i}f_{X_i}(x_i)\,\mathrm dx_i
=\prod_i\PP(X_i\in A_i).
\end{aligned}$$
C’est exactement la définition de l’indépendance mutuelle des composantes. $\blacksquare$

## 10.37
Soient $X,Y$ deux variables aléatoires indépendantes, de densités respectives $f_X,f_Y$. Alors $X+Y$ est à densité, de densité
$$f_{X+Y}(z)=\int_{\RR} f_X(x)f_Y(z-x)\,\mathrm dx=:(f_X*f_Y)(z)$$
pour $\lambda$-presque tout $z\in\RR$. Cette expression est finie pour presque tout $z$ et définit une densité de probabilité.

**Démonstration.** Fixons $A\in\mathcal B(\RR)$ et posons $S=X+Y$. Par définition de l’espérance d’une indicatrice, $\PP(S\in A)=\EE[\ind_A(S)]$. La formule de transfert appliquée au couple $(X,Y)$ et à la fonction borélienne positive $(x,y)\mapsto\ind_A(x+y)$ donne
$$\EE[\ind_A(S)]=\int_{\RR^2}\ind_A(x+y)\,\mathrm d\PP_{(X,Y)}(x,y).$$
Par indépendance, la densité jointe vaut $f_X(x)f_Y(y)$ $\lambda_2$-presque partout. Ainsi
$$\PP(S\in A)=\int_{\RR^2}\ind_A(x+y)f_X(x)f_Y(y)\,\mathrm d\lambda_2(x,y).$$
Appliquons le changement de variables $\Phi(x,y)=(x,x+y)=(u,v)$. C’est un $C^1$-difféomorphisme, d’inverse $(u,v)\mapsto(u,v-u)$ et de jacobien absolu $1$. L’intégrande étant positif, Fubini–Tonelli donne
$$\begin{aligned}
\PP(S\in A)&=\int_{\RR^2}\ind_A(v)f_X(u)f_Y(v-u)\,\mathrm d\lambda_2(u,v)\\
&=\int_A g(v)\,\mathrm d\lambda(v),
\qquad g(v)=\int_{\RR}f_X(u)f_Y(v-u)\,\mathrm d\lambda(u).
\end{aligned}$$
La fonction $g$ est mesurable et positive par Tonelli. En choisissant $A=\RR$, on obtient $\int_{\RR}g\,\mathrm d\lambda=1$, donc $g$ est finie presque partout. Comme $\PP(S\in A)=\int_Ag\,\mathrm d\lambda$ pour tout borélien $A$, $g$ est une densité de $S=X+Y$, et $f_{X+Y}=f_X*f_Y$ $\lambda$-presque partout. $\blacksquare$

## 12.12
Soit $X$ une variable aléatoire réelle, $\varphi_X$ sa fonction caractéristique. Alors

1. $\varphi_X$ est continue sur $\RR$.
2. $|\varphi_X(t)|\le\varphi_X(0)=1$ pour tout $t$.
3. Pour tous $a,b\in\RR$, $\varphi_{aX+b}(t)=e^{ibt}\varphi_X(at)$.

**Démonstration.** **Continuité.** Soit $t\in\RR$ et $(t_n)$ une suite réelle convergeant vers $t$. Pour tout $\omega$, $e^{it_nX(\omega)}\to e^{itX(\omega)}$ par continuité de l’exponentielle complexe, et $|e^{it_nX(\omega)}|=1$. La suite est dominée par la constante $1$, intégrable puisque $\PP$ est une mesure de probabilité. Par convergence dominée (on peut traiter séparément les parties réelle et imaginaire), $\varphi_X(t_n)=\EE(e^{it_nX})\to\EE(e^{itX})=\varphi_X(t)$. Ainsi $\varphi_X$ est continue.

**Point 2.** Pour une variable aléatoire complexe intégrable $Z$, $|\EE(Z)|\le\EE(|Z|)$. En appliquant ceci à $Z=e^{itX}$,
$$|\varphi_X(t)|\le\EE(|e^{itX}|)=1,\qquad\varphi_X(0)=\EE(1)=1.$$

**Point 3.** Le facteur déterministe $e^{ibt}$ sort de l’espérance :
$$\varphi_{aX+b}(t)=\EE(e^{it(aX+b)})=e^{ibt}\EE(e^{i(at)X})=e^{ibt}\varphi_X(at).$$
$\blacksquare$

## 12.29
Soit $X$ un vecteur gaussien de vecteur d’espérance $m=\EE(X)\in\RR^n$ et de matrice de covariance $\Sigma=\Sigma_X$. Pour tout $t\in\RR^n$,
$$\varphi_X(t):=\EE(e^{it^\top X})=\exp\bigl(it^\top m-\tfrac12t^\top\Sigma t\bigr).$$
En particulier, la loi de $X$ ne dépend que de $(m,\Sigma)$ et se note $\mathcal N_n(m,\Sigma)$.

**Démonstration.** Fixons $t\in\RR^n$ et posons $Y:=t^\top X$. Par définition d’un vecteur gaussien, $Y\sim\mathcal N(\mu,\sigma^2)$. La linéarité de l’espérance donne $\mu=\EE(Y)=t^\top\EE(X)=t^\top m$, et la propriété de la matrice de covariance donne $\sigma^2=\Var(t^\top X)=t^\top\Sigma t$. En évaluant la fonction caractéristique de $Y$ en $1$,
$$\begin{aligned}
\varphi_X(t)&=\EE(e^{it^\top X})=\EE(e^{iY})=\varphi_Y(1)\\
&=\exp(i\mu-\sigma^2/2)=\exp(it^\top m-\tfrac12t^\top\Sigma t).
\end{aligned}$$
L’unicité s’obtient en admettant l’extension à $\RR^n$ du théorème « Inversion et unicité » : la fonction caractéristique d’un vecteur aléatoire détermine entièrement sa loi. La démonstration de cette extension est renvoyée au TD9, partie 3. $\blacksquare$

## 12.39
Soit $X\sim\mathcal N_n(m,\Sigma)$ avec $\Sigma$ inversible (on dit que $X$ est non dégénéré). Alors $X$ est à densité, de densité
$$f_X(x)=\frac{\exp[-\tfrac12(x-m)^\top\Sigma^{-1}(x-m)]}{(2\pi)^{n/2}\sqrt{\det\Sigma}},\qquad x\in\RR^n.$$

**Démonstration.** Par le théorème de construction d’un vecteur gaussien et l’unicité de la loi gaussienne de paramètres $(m,\Sigma)$, $X$ a même loi que $m+AZ$, où $Z$ est standard et $AA^\top=\Sigma$. Puisque $\Sigma$ est inversible, $A$ l’est aussi. Il suffit donc de calculer la densité de $m+AZ$. L’indépendance des composantes $Z_i\sim\mathcal N(0,1)$ donne
$$f_Z(z)=\prod_{i=1}^n\frac{e^{-z_i^2/2}}{\sqrt{2\pi}}=\frac{e^{-\|z\|^2/2}}{(2\pi)^{n/2}}.$$
L’application $\Phi:z\mapsto m+Az$ est un $C^1$-difféomorphisme de $\RR^n$, d’inverse $\Phi^{-1}(x)=A^{-1}(x-m)$, de jacobien absolu constant $|\det A|$. Pour $\varphi$ continue bornée, la formule de transfert puis le changement de variable $x=\Phi(z)$ donnent
$$\begin{aligned}
\EE(\varphi(X))&=\int_{\RR^n}\varphi(m+Az)f_Z(z)\,\mathrm dz\\
&=\int_{\RR^n}\varphi(x)f_Z\bigl(A^{-1}(x-m)\bigr)\frac{\mathrm dx}{|\det A|}.
\end{aligned}$$
Le jacobien absolu de l’inverse vaut $1/|\det A|$. La densité obtenue est donc $f_Z(A^{-1}(x-m))/|\det A|$. Or
$$\begin{aligned}
\|A^{-1}(x-m)\|^2
&=(x-m)^\top(A^{-1})^\top A^{-1}(x-m)\\
&=(x-m)^\top(AA^\top)^{-1}(x-m)\\
&=(x-m)^\top\Sigma^{-1}(x-m),\\
|\det A|&=\sqrt{\det(AA^\top)}=\sqrt{\det\Sigma}.
\end{aligned}$$
En substituant, on retrouve l’expression annoncée de $f_X$. $\blacksquare$

## 13.9
Soit $(A_n)_{n\ge1}$ une suite d’événements sur un espace probabilisé $(\Omega,\mathcal T,\PP)$.

1. Premier lemme. Si $\sum_{n\ge1}\PP(A_n)<+\infty$, alors $\PP(\limsup_n A_n)=0$.
2. Second lemme (réciproque sous indépendance). Si les événements $A_n$ sont mutuellement indépendants et si $\sum_{n\ge1}\PP(A_n)=+\infty$, alors $\PP(\limsup_n A_n)=1$.

Rappelons que $\limsup_n A_n=\bigcap_{N\ge1}\bigcup_{n\ge N}A_n$ est l’événement « une infinité de $A_n$ se réalisent ». Le premier lemme a déjà été démontré en théorie de la mesure.

**Démonstration.** **Premier lemme.** Pour chaque $N$, la sous-additivité donne
$$\PP\left(\bigcup_{n\ge N}A_n\right)\le\sum_{n\ge N}\PP(A_n).$$
Puisque $\limsup_n A_n\subseteq\bigcup_{n\ge N}A_n$ pour tout $N$, on a $0\le\PP(\limsup_n A_n)\le\sum_{n\ge N}\PP(A_n)\to0$ lorsque $N\to+\infty$.

**Second lemme.** Par indépendance, pour $M\ge N$,
$$\begin{aligned}
\PP\left(\bigcap_{n=N}^M A_n^c\right)&=\prod_{n=N}^M(1-\PP(A_n))\\
&\le\exp\left(-\sum_{n=N}^M\PP(A_n)\right)\xrightarrow[M\to+\infty]{}0,
\end{aligned}$$
où l’on a utilisé $1-x\le e^{-x}$ pour $x\ge0$. Par continuité décroissante, $\PP(\bigcap_{n\ge N}A_n^c)=0$ pour tout $N$. L’événement « seuls un nombre fini de $A_n$ se réalisent » est $\bigcup_{N\ge1}\bigcap_{n\ge N}A_n^c$, de probabilité nulle. Son complément $\limsup_n A_n$ est donc de probabilité $1$. $\blacksquare$

## 13.26
Si $(X_n)$ converge en probabilité vers $X$, alors $(X_n)$ converge en loi vers $X$.

**Démonstration.** Soit $a$ un point de continuité de $F_X$ et $\varepsilon>0$. On a les inclusions
$$\begin{aligned}
\{X_n\le a\}&\subseteq\{X\le a+\varepsilon\}\cup\{|X_n-X|\ge\varepsilon\},\\
\{X\le a-\varepsilon\}&\subseteq\{X_n\le a\}\cup\{|X_n-X|\ge\varepsilon\}.
\end{aligned}$$
En effet, si $|X_n-X|<\varepsilon$, alors $X_n\le a$ entraîne $X<X_n+\varepsilon\le a+\varepsilon$, et $X\le a-\varepsilon$ entraîne $X_n<X+\varepsilon\le a$. En passant aux probabilités par sous-additivité,
$$\begin{aligned}
F_X(a-\varepsilon)-\PP(|X_n-X|\ge\varepsilon)
&\le F_{X_n}(a)\\
&\le F_X(a+\varepsilon)+\PP(|X_n-X|\ge\varepsilon).
\end{aligned}$$
Par convergence en probabilité, $\PP(|X_n-X|\ge\varepsilon)\le\PP(|X_n-X|>\varepsilon/2)\to0$. En faisant tendre $n$ vers $+\infty$,
$$F_X(a-\varepsilon)\le\liminf_n F_{X_n}(a)\le\limsup_n F_{X_n}(a)\le F_X(a+\varepsilon).$$
En faisant enfin tendre $\varepsilon$ vers $0$, la continuité de $F_X$ en $a$ donne $F_{X_n}(a)\to F_X(a)$. Ceci étant vrai pour tout point de continuité de $F_X$, la caractérisation de la convergence en loi par la fonction de répartition donne le résultat. $\blacksquare$

## 13.53
Soit $(X_n)_{n\ge1}$ une suite de vecteurs gaussiens, $X_n\sim\mathcal N_d(m_n,\Sigma_n)$. Si $m_n\to m$ et $\Sigma_n\to\Sigma$ (convergence coordonnée par coordonnée), alors $X_n$ converge en loi vers $X\sim\mathcal N_d(m,\Sigma)$.

**Démonstration.** Par le théorème sur la fonction caractéristique d’un vecteur gaussien, pour tout $t\in\RR^d$,
$$\varphi_{X_n}(t)=\exp\bigl(it^\top m_n-\tfrac12 t^\top\Sigma_n t\bigr).$$
Comme $m_n\to m$ et $\Sigma_n\to\Sigma$ coordonnée par coordonnée, à $t$ fixé on a $t^\top m_n\to t^\top m$ et $t^\top\Sigma_n t\to t^\top\Sigma t$. Par continuité de l’exponentielle complexe,
$$\varphi_{X_n}(t)\longrightarrow\exp\bigl(it^\top m-\tfrac12 t^\top\Sigma t\bigr)=\varphi_X(t),$$
où $X\sim\mathcal N_d(m,\Sigma)$. Un tel vecteur existe car $\Sigma$, limite de matrices de covariance, est symétrique semi-définie positive. La convergence a lieu pour tout $t\in\RR^d$, et $\varphi_X$ est continue en $0$. Par le théorème de Lévy dans le cas vectoriel, $X_n$ converge en loi vers $X$. $\blacksquare$
