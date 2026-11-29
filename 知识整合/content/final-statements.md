## 9.3 余事件的概率
在概率空间 $(\Omega,\mathcal T,\PP)$ 中，若 $A\in\mathcal T$，则 $\PP(A^c)=1-\PP(A)$。

## 9.5 两个事件的容斥公式
若 $A,B\in\mathcal T$，则 $\PP(A\cup B)=\PP(A)+\PP(B)-\PP(A\cap B)$。

## 9.12 全概率公式和 Bayes 公式
设 $(B_i)_{i\in I}$ 是 $\Omega$ 的可数可测分割，且每个 $\PP(B_i)>0$。对所有 $A\in\mathcal T$，
$$\PP(A)=\sum_{i\in I}\PP(A\mid B_i)\PP(B_i).$$
若另有 $\PP(A)>0$，则对每个 $j\in I$，
$$\PP(B_j\mid A)=\frac{\PP(A\mid B_j)\PP(B_j)}{\sum_{i\in I}\PP(A\mid B_i)\PP(B_i)}.$$

## 9.15 独立性的等价判别
若 $\PP(A)>0$ 且 $\PP(B)>0$，则 $\PP(B\mid A)=\PP(B)$、$\PP(A\mid B)=\PP(A)$ 与 $\PP(A\cap B)=\PP(A)\PP(B)$ 三个条件等价。

## 9.29 分布函数的性质
实随机变量 $X$ 的分布函数 $F_X$ 单调不减，在 $-\infty$ 处的极限为 $0$，在 $+\infty$ 处的极限为 $1$，且在每一点右连续。

对任意 $a\in\RR$，左极限为 $F_X(a-)=\PP(X<a)$。$F_X$ 在 $a$ 处不连续，当且仅当 $a$ 是原子，即 $\PP(X=a)>0$。跳跃大小为
$$F_X(a)-F_X(a-)=\PP(X=a).$$

## 9.31 Cantor 分布的概率构造
令 $(B_n)_{n\ge1}$ 相互独立，且各自服从参数 $1/2$ 的 Bernoulli 分布。令
$$X=\sum_{n\ge1}\frac{2B_n}{3^n}.$$
则 $X$ 几乎必然取值于三进 Cantor 集 $C$，其分布为 Cantor 测度 $\nu_C$。对所有 $x\in\RR$，$\PP(X=x)=0$，但 $\PP(X\in C)=1$ 且 $\lambda(C)=0$。

## 9.33 分布函数刻画概率分布
对实随机变量 $X,Y$，其分布相同当且仅当其分布函数相同，即 $\PP_X=\PP_Y\iff F_X=F_Y$。

## 9.38 由密度构造概率测度
设 $f:\RR\to[0,\infty)$ 可测且 $\int_{\RR}f(t)\,\mathrm dt=1$。对每个 Borel 集 $A$ 令
$$\mu_f(A)=\int_A f(t)\,\mathrm dt.$$
则 $\mu_f$ 是 $(\RR,\mathcal B(\RR))$ 上的概率测度。若 $X$ 以 $\mu_f$ 为分布，记作 $X\sim\mu_f$，也常简写为 $X\sim f$。

## 9.39 分布函数与密度的关系
若实随机变量 $X$ 对 Lebesgue 测度 $\lambda$ 有密度 $f_X$，则对任意 $a\in\RR$，
$$F_X(a)=\PP(X\le a)=\int_{(-\infty,a]}f_X(t)\,\mathrm d\lambda(t).$$
若 $f_X$ 在 $a$ 连续，则 $F_X'(a)=f_X(a)$。此外，$F_X$ 绝对连续，且 $F_X'=f_X$ 在 $\lambda$ 几乎处处成立。反过来，若 $F_X$ 绝对连续，则 $X$ 有密度，$F_X'$ 给出其几乎处处定义的一个版本。

## 9.40 Radon–Nikodym 定理的概率表述
设 $X$ 为实随机变量。$X$ 相对于 Lebesgue 测度 $\lambda$ 有密度，当且仅当 $\PP_X\ll\lambda$。此时 $f_X=\mathrm d\PP_X/\mathrm d\lambda$，在 $\lambda$ 几乎处处意义下唯一。在 $f_X$ 的每一个连续点，分布函数可导且 $F_X'=f_X$。

## 9.48 期望与方差的基本性质
若 $X,Y$ 可积且 $a,b\in\RR$，则期望满足线性性 $\EE(aX+bY)=a\EE X+b\EE Y$、$\EE c=c$，以及单调性 $X\le Y$ 几乎必然时 $\EE X\le\EE Y$。此外 $|\EE X|\le\EE|X|$。

若 $X\in L^2(\PP)$，则 $\Var(X)\ge0$，$\Var(aX+b)=a^2\Var(X)$，并且 $\Var(X)=0$ 当且仅当 $X=\EE X$ 几乎必然。

## 9.50 按分布类型计算期望
设 $X$ 可积。若 $X$ 的取值集合有限或可数，则 $\EE X=\sum_{x\in X(\Omega)} x\PP(X=x)$，该级数绝对收敛。如果只知道 $\PP(X\in S)=1$，其中 $S$ 可数，也可在 $S$ 上求和。

对事件 $A$，
$$\begin{aligned}
\EE(X\ind_A)&=\sum_{x\in X(\Omega)}x\PP(X\ind_A=x)\\
&=\sum_{x\in X(A)}x\PP(A\cap\{X=x\}).
\end{aligned}$$
若 $X$ 有密度 $f_X$，则 $\EE X=\int_{\RR}xf_X(x)\,\mathrm dx$。

## 9.53 分层积分公式
令 $X\ge0$，其扩展期望 $\EE X=\int_\Omega X\,\mathrm d\PP$ 可以是 $+\infty$。有
$$\EE X=\int_0^\infty \PP(X>t)\,\mathrm dt.$$
对任意 $p>0$，$\EE(X^p)=p\int_0^\infty t^{p-1}\PP(X>t)\,\mathrm dt$。若 $X$ 取值于 $\NN$，则 $\EE X=\sum_{n=0}^\infty\PP(X>n)$。这些等式在期望无穷大时仍成立。

## 9.55 Koenig–Huygens 方差公式
若 $X$ 有有限二阶矩，则 $\Var(X)=\EE(X^2)-(\EE X)^2$。

## 9.57 转移公式
设 $X:\Omega\to\RR$ 是随机变量，$g:\RR\to\RR$ 可测。只要等式的一边有定义，就有
$$\EE[g(X)]=\int_{\RR}g(x)\,\mathrm d\PP_X(x).$$

## 9.58 有密度随机变量的转移公式
设 $X$ 有密度 $f_X$，且 $g:\RR\to\RR$ 可测。只要一边有定义，就有 $\EE[g(X)]=\int_{\RR}g(x)f_X(x)\,\mathrm dx$。

## 9.59 按分布类型计算矩与方差
设 $k\ge1$，并假设相应矩有限。若 $X$ 取值于可数集 $S$，
$$\EE(X^k)=\sum_{x\in S}x^k\PP(X=x),$$
且 $\Var(X)$ 是二阶矩减去上述一阶矩的平方。若 $X$ 有密度 $f_X$，
$$\EE(X^k)=\int_{\RR}x^kf_X(x)\,\mathrm dx,$$
且 $\Var(X)=\int_{\RR}x^2f_X(x)\,\mathrm dx-(\int_{\RR}xf_X(x)\,\mathrm dx)^2$。

## 9.63 Markov 不等式
对非负实随机变量 $X$ 和 $a>0$，有 $\PP(X\ge a)\le\EE X/a$。

## 9.64 Bienaymé–Chebyshev 不等式
设实随机变量 $X$ 平方可积。对任意 $\varepsilon>0$，
$$\PP(|X-\EE X|\ge\varepsilon)\le\frac{\Var(X)}{\varepsilon^2}.$$

## 9.65 Cauchy–Schwarz 不等式
若实随机变量 $X,Y$ 平方可积，则 $XY$ 可积，且
$$|\EE(XY)|\le\sqrt{\EE(X^2)}\sqrt{\EE(Y^2)}.$$

## 9.66 Hölder 不等式
设 $p,q\in(1,\infty)$ 且 $1/p+1/q=1$。若 $\EE|X|^p$ 与 $\EE|Y|^q$ 均有限，则 $XY$ 可积，且
$$\EE|XY|\le(\EE|X|^p)^{1/p}(\EE|Y|^q)^{1/q}.$$

## 9.67 矩空间的包含关系
在概率空间上，若 $1\le q<p\le\infty$，则 $L^p\subset L^q$。有限的 $p$ 阶绝对矩蕴含有限的 $q$ 阶绝对矩，$p=\infty$ 时使用本质有界性。

## 9.68 Minkowski 不等式
若 $1\le p<\infty$ 且 $X,Y$ 有有限 $p$ 阶绝对矩，则 $X+Y$ 也具有有限 $p$ 阶绝对矩，并且
$$\bigl(\EE|X+Y|^p\bigr)^{1/p}\le\bigl(\EE|X|^p\bigr)^{1/p}+\bigl(\EE|Y|^p\bigr)^{1/p}.$$

## 9.69 Jensen 不等式
设 $X$ 为可积实随机变量，$\varphi:\RR\to\RR$ 为凸函数，且 $\varphi(X)$ 可积。则 $\varphi(\EE X)\le\EE[\varphi(X)]$。

## 9.70 控制收敛定理
设实或复随机变量 $X_n$ 几乎必然收敛到 $X$。若存在与 $n$ 无关的非负可积随机变量 $Y$，使每个 $|X_n|\le Y$ 几乎必然成立，则 $X$ 可积，
$$\EE|X_n-X|\longrightarrow0,\qquad\EE X_n\longrightarrow\EE X.$$
对 $|X_n-X|$ 使用控制收敛定理时，可取控制变量 $2Y$。

## 9.75 通过 Bernoulli 分解计算二项分布的期望和方差
若 $X\sim\mathcal B(n,p)$，则 $\EE X=np$，$\Var(X)=np(1-p)$。

## 9.76 稀有事件的 Poisson 近似
固定 $\lambda>0$，令 $X_n\sim\mathcal B(n,\lambda/n)$，其中整数 $n>\lambda$。对每个固定整数 $k\ge0$，
$$\PP(X_n=k)\longrightarrow e^{-\lambda}\frac{\lambda^k}{k!}.$$
这用均值为 $\lambda$ 的 Poisson 分布近似大量独立且成功概率很小的试验中的成功次数。

## 9.80 Cauchy 分布的不可积性
若 $X$ 服从标准 Cauchy 分布，则 $\EE|X|=+\infty$，因此 $X$ 的期望和方差均不存在。

## 9.83 Gamma 分布的期望和方差
若 $X\sim\operatorname{Gamma}(a,\lambda)$，其中形状参数 $a>0$、率参数 $\lambda>0$，则 $\EE X=a/\lambda$，$\Var(X)=a/\lambda^2$。

## 9.85 正态分布的常用公式
若 $X\sim\mathcal N(\mu,\sigma^2)$ 且 $\sigma>0$，则 $Z=(X-\mu)/\sigma\sim\mathcal N(0,1)$。记 $\Phi$ 为标准正态分布函数，则 $F_X(t)=\Phi((t-\mu)/\sigma)$。

正态分布没有原子，对每个 $a$ 都有 $\PP(X=a)=0$，因此 $\PP(X<a)=\PP(X\le a)$ 且 $\PP(X>a)=\PP(X\ge a)$。若 $\mu=0$，则 $X$ 与 $-X$ 同分布，$F_X(-t)=1-F_X(t)$，特别地 $\Phi(-t)=1-\Phi(t)$。

## 9.89 指数分布的无记忆性
若 $T$ 的密度为 $f_T(t)=\lambda e^{-\lambda t}\ind_{\{t>0\}}$，则对所有 $s,t\ge0$，
$$\PP(T>s+t\mid T>s)=\PP(T>t).$$

## 9.94 有密度随机变量的单调变换
设 $X$ 有密度 $f_X$，$\PP(X\in I)=1$，而 $h:I\to J$ 是两个区间之间的 $C^1$ 微分同胚。则 $Y=h(X)$ 在 $J$ 上的密度为
$$f_Y(y)=f_X(h^{-1}(y))\left|(h^{-1})'(y)\right|.$$

## 9.95 有密度随机变量的仿射变换
若 $Y=aX+b$，$a\ne0$ 且 $X$ 有密度 $f_X$，则 $f_Y(y)=|a|^{-1}f_X((y-b)/a)$。特别地，若 $X\sim\mathcal N(m,\sigma^2)$，则 $(X-m)/\sigma\sim\mathcal N(0,1)$。

## 9.103 独立随机变量最小值的分布
设实随机变量 $X_1,\ldots,X_n$ 相互独立，令 $M=\min_i X_i$。对任意 $t\in\RR$，
$$\PP(M>t)=\prod_{i=1}^n\PP(X_i>t)=\prod_{i=1}^n(1-F_{X_i}(t)).$$
因此 $F_M(t)=1-\prod_{i=1}^n(1-F_{X_i}(t))$。

## 9.107 独立性的刻画
对于实随机变量 $X_1,X_2$，以下三个命题等价。

1. $X_1,X_2$ 独立。
2. 联合分布满足 $\PP_{(X_1,X_2)}=\PP_{X_1}\otimes\PP_{X_2}$。
3. 对任意有界连续 $\varphi,\psi:\RR\to\RR$，$\EE[\varphi(X_1)\psi(X_2)]=\EE[\varphi(X_1)]\,\EE[\psi(X_2)]$。

## 9.108 独立随机变量乘积的期望与和的方差
设实随机变量 $X_1,X_2$ 独立。若二者可积，则 $X_1X_2$ 可积，且 $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$。若二者平方可积，上述等式仍成立，且 $\Var(X_1+X_2)=\Var(X_1)+\Var(X_2)$。

## 9.115 生成函数刻画分布
设 $X,Y$ 取值于 $\NN$。若生成函数 $G_X,G_Y$ 在 $[-1,1]$ 上相同，甚至仅在 $0$ 的某个邻域内相同，则 $X,Y$ 同分布。

## 9.117 生成函数的性质
设 $X$ 取值于 $\NN$。$G_X$ 在 $(-1,1)$ 上无穷次可微。对 $j\ge0$、$|s|<1$，
$$G_X^{(j)}(s)=\sum_{k\ge j}\frac{k!}{(k-j)!}\PP(X=k)s^{k-j}.$$
$G_X(1)=1$，且 $G_X$ 在 $[0,1]$ 上单调不减、为凸函数。若 $\EE X$ 有限，则 $G_X'(1-)=\EE X$。更一般地，若 $k$ 阶阶乘矩有限，则
$$G_X^{(k)}(1-)=\EE[X(X-1)\cdots(X-k+1)].$$
若 $X_1,\ldots,X_n$ 相互独立且取值于 $\NN$，则 $G_{X_1+\cdots+X_n}=\prod_{i=1}^nG_{X_i}$。

## 10.2 随机向量的分量判别
设 $X=(X_1,\ldots,X_n):\Omega\to\RR^n$。$X$ 是随机向量，当且仅当每个分量 $X_i$ 都是实随机变量。

## 10.5 联合分布函数刻画联合分布
设 $X,Y$ 为 $\RR^n$ 值随机向量，可以定义在不同的概率空间。则 $\PP_X=\PP_Y$ 当且仅当 $F_X=F_Y$。

## 10.16 联合密度或联合分布的因式分解
若 $X=(X_1,\ldots,X_n)$ 有联合密度，则其分量相互独立，当且仅当
$$f_X(x_1,\ldots,x_n)=\prod_{i=1}^n f_{X_i}(x_i)$$
在 $\lambda_n$ 几乎处处成立。同一分布的不同密度允许在零测集上不同。

若 $X$ 离散，则分量相互独立，当且仅当对所有取值组合都有 $\PP(X_1=x_1,\ldots,X_n=x_n)=\prod_{i=1}^n\PP(X_i=x_i)$。

## 10.19 独立随机变量的可测函数仍相互独立
若 $X_1,\ldots,X_n$ 相互独立，且 $g_1,\ldots,g_n:\RR\to\RR$ 都是 Borel 可测函数，则 $g_1(X_1),\ldots,g_n(X_n)$ 相互独立。

## 10.22 协方差的基本性质
对 $X,Y,Z\in L^2(\Omega,\PP)$ 和 $a,b\in\RR$，协方差 $\Cov(X,Y)$ 有限，$\Cov(X,Y)=\Cov(Y,X)$，且
$$\Cov(aX+bY,Z)=a\Cov(X,Z)+b\Cov(Y,Z).$$
此外 $\Cov(X,X)=\Var(X)$。

## 10.24 Cauchy–Schwarz 不等式与相关系数
对 $X,Y\in L^2$，
$$|\Cov(X,Y)|\le\sqrt{\Var(X)\Var(Y)}.$$
相关系数 $\rho(X,Y)$ 有定义时，其值在 $[-1,1]$ 内。$|\rho(X,Y)|=1$ 当且仅当 $Y$ 几乎必然是 $X$ 的仿射函数。

## 10.25 独立性与协方差
若 $X,Y\in L^2$ 独立，则 $\Cov(X,Y)=0$，也称 $X,Y$ 不相关。

## 10.30 协方差矩阵的性质
协方差矩阵 $\Sigma_X$ 对称且半正定。对任意 $a=(a_1,\ldots,a_n)\in\RR^n$，
$$a^\top\Sigma_Xa=\Var\Bigl(\sum_i a_iX_i\Bigr)\ge0.$$

## 10.32 仿射变换的期望与协方差
设 $X\in L^2(\Omega;\RR^n)$，其均值为 $m_X$，协方差矩阵为 $\Sigma_X$。若 $A\in M_{p,n}(\RR)$、$b\in\RR^p$ 是确定的，则 $Y=AX+b$ 平方可积，且 $\EE Y=A\EE X+b$，$\Sigma_Y=A\Sigma_XA^\top$。这些公式适用于一般的平方可积向量。

## 10.33 独立随机向量和的协方差
若 $X,Y\in L^2(\Omega;\RR^n)$ 独立，则 $\EE(X+Y)=\EE X+\EE Y$，$\Sigma_{X+Y}=\Sigma_X+\Sigma_Y$。

## 10.35 离散卷积
若 $X,Y$ 独立且取值于 $\mathbb Z$，则对任意 $k\in\mathbb Z$，
$$\PP(X+Y=k)=\sum_{j\in\mathbb Z}\PP(X=j)\PP(Y=k-j).$$

## 10.37 有密度情形的卷积
若 $X,Y$ 独立，分别有密度 $f_X,f_Y$，则 $X+Y$ 有密度
$$f_{X+Y}(z)=(f_X*f_Y)(z)=\int_{\RR}f_X(x)f_Y(z-x)\,\mathrm dx.$$
积分在 $\lambda$ 几乎处处有限，并给出概率密度。

## 11.4 条件期望的存在与唯一性
设 $(\Omega,\mathcal T,\PP)$ 是概率空间，$\mathcal G$ 是 $\mathcal T$ 的子 $\sigma$ 代数，$X$ 可积。存在 $\mathcal G$ 可测且可积的 $Z$，在几乎必然相等意义下唯一，满足
$$\int_A Z\,\mathrm d\PP=\int_A X\,\mathrm d\PP,\qquad A\in\mathcal G.$$
记 $Z=\EE(X\mid\mathcal G)$。

## 11.9 可测随机变量构成闭子空间
对概率空间 $(\Omega,\mathcal T,\PP)$ 和子 $\sigma$ 代数 $\mathcal G\subseteq\mathcal T$，自然包含
$$L^2(\Omega,\mathcal G,\PP|_{\mathcal G})\subseteq L^2(\Omega,\mathcal T,\PP)$$
将左侧识别为右侧的闭线性子空间，两边使用相同的 $L^2$ 范数 $\|Z\|_2=(\int_\Omega|Z|^2\,\mathrm d\PP)^{1/2}$。

## 11.13 离散条件期望与全期望
设 $X$ 可积，$Y$ 取值有限或可数。令 $S=\{y\in Y(\Omega):\PP(Y=y)>0\}$。则
$$\EE(X\mid Y)=\sum_{y\in S}\EE(X\mid Y=y)\ind_{\{Y=y\}}\quad\text{a.s.}$$
这给出一个随机变量。全期望公式给出数值
$$\EE X=\sum_{y\in S}\EE(X\mid Y=y)\PP(Y=y).$$

## 11.15 有限 σ 代数下的可测性
设有限 $\sigma$ 代数 $\mathcal G$ 的非空原子为 $C_1,\ldots,C_r$，它们构成 $\Omega$ 的分割。$Z:\Omega\to\RR$ 为 $\mathcal G$ 可测，当且仅当 $Z$ 在每个原子上为常数，也就是 $Z=\sum_{j=1}^r z_j\ind_{C_j}$，其中 $z_j\in\RR$。

## 11.18 有限 σ 代数下的条件期望
设有限 $\sigma$ 代数 $\mathcal G$ 的原子为 $C_1,\ldots,C_r$，且 $X$ 可积。只对正概率原子求和，有
$$\EE(X\mid\mathcal G)=\sum_{j:\,\PP(C_j)>0}\frac{\EE(X\ind_{C_j})}{\PP(C_j)}\ind_{C_j}\quad\text{a.s.}$$

## 11.23 条件期望的性质
设 $\mathcal H\subseteq\mathcal G\subseteq\mathcal T$，$X,Y$ 可积，$\lambda\in\RR$。涉及随机变量的等式按几乎必然理解。

1. 线性性给出 $\EE(X+\lambda Y\mid\mathcal G)=\EE(X\mid\mathcal G)+\lambda\EE(Y\mid\mathcal G)$。
2. 由正性，若 $X\ge0$ 几乎必然，则 $\EE(X\mid\mathcal G)\ge0$ 几乎必然。
3. 由全期望公式，$\EE[\EE(X\mid\mathcal G)]=\EE X$。
4. 由塔式性质，$\EE[\EE(X\mid\mathcal G)\mid\mathcal H]=\EE(X\mid\mathcal H)$。
5. 若 $Y$ 为 $\mathcal G$ 可测且 $XY$ 可积，可提取已知量，得到 $\EE(XY\mid\mathcal G)=Y\EE(X\mid\mathcal G)$。
6. 若 $X$ 与 $\mathcal G$ 独立，则 $\EE(X\mid\mathcal G)=\EE X$。
7. 若 $\varphi$ 凸且 $\varphi(X)$ 可积，则条件 Jensen 不等式给出 $\varphi(\EE(X\mid\mathcal G))\le\EE(\varphi(X)\mid\mathcal G)$。

## 11.32 条件分布的存在性
对任意实随机变量对 $(X,Y)$，存在给定 $Y$ 时 $X$ 的条件分布。任意两个版本在 $\PP_Y$ 几乎所有的 $y$ 处相同。

## 11.33 条件转移公式
设 $(\PP_{X\mid Y=y})_y$ 是给定 $Y$ 时 $X$ 的条件分布，$\varphi:\RR\to\RR$ 可测且 $\varphi(X)$ 可积。令 $h(y)=\int_{\RR}\varphi(x)\,\mathrm d\PP_{X\mid Y=y}(x)$，积分非有限之处任意赋值。则
$$\EE(\varphi(X)\mid Y)=h(Y)\quad\text{a.s.}$$
特别地，在相应表达式有定义时，$\EE(X\mid Y=y)=\int_{\RR}x\,\mathrm d\PP_{X\mid Y=y}(x)$，且 $\PP(X\in A\mid Y=y)=\PP_{X\mid Y=y}(A)$。

## 12.3 期望的三角不等式
对任何可积的实或复随机变量 $Z$，$|\EE Z|\le\EE|Z|$。特别地，概率空间上的有界复随机变量均可积，且 $|\EE Z|\le\sup|Z|$。

## 12.6 整数值分布的特征函数
若 $X$ 取值于 $\mathbb Z$，则 $\varphi_X(t)=\sum_{k\in\mathbb Z}\PP(X=k)e^{itk}$。

## 12.7 有密度随机变量的特征函数
若 $X$ 有密度 $f$，则 $\varphi_X(t)=\int_{\RR}e^{itx}f(x)\,\mathrm dx$。

## 12.12 特征函数的基本性质
实随机变量 $X$ 的特征函数 $\varphi_X$ 在 $\RR$ 上连续，对每个 $t$ 有 $|\varphi_X(t)|\le\varphi_X(0)=1$。对任意 $a,b\in\RR$，
$$\varphi_{aX+b}(t)=e^{ibt}\varphi_X(at).$$

## 12.14 独立随机变量之和的特征函数
若 $X_1,\ldots,X_n$ 相互独立，则 $\varphi_{\sum_{i=1}^nX_i}(t)=\prod_{i=1}^n\varphi_{X_i}(t)$。

## 12.16 反演公式与唯一性
设实随机变量 $X$ 的分布函数为 $F_X$，特征函数为 $\varphi_X$。若 $a<b$ 都是 $F_X$ 的连续点，则
$$F_X(b)-F_X(a)=\lim_{N\to\infty}\int_{-N}^{N}\frac{e^{-iat}-e^{-ibt}}{2i\pi t}\varphi_X(t)\,\mathrm dt.$$
特别地，特征函数相同的实随机变量具有相同分布。

## 12.29 高斯向量的特征函数
设 $X$ 是均值 $m$、协方差矩阵 $\Sigma$ 的高斯向量。对所有 $t\in\RR^n$，
$$\varphi_X(t)=\EE(e^{it^\top X})=\exp\bigl(it^\top m-\tfrac12t^\top\Sigma t\bigr).$$
因此 $X$ 的分布由 $(m,\Sigma)$ 唯一确定，记作 $\mathcal N_n(m,\Sigma)$。

## 12.31 标准高斯向量
标准高斯向量 $Z$ 是高斯向量，其分布为 $\mathcal N_n(0,I_n)$。

## 12.33 一般高斯向量的构造
给定 $m\in\RR^n$ 和对称半正定矩阵 $\Sigma\in M_n(\RR)$，存在高斯向量 $X$ 服从 $\mathcal N_n(m,\Sigma)$。

## 12.39 非退化高斯向量的密度
设 $X\sim\mathcal N_n(m,\Sigma)$ 且 $\Sigma$ 可逆。则 $X$ 有密度，对 $x\in\RR^n$，
$$f_X(x)=\frac{\exp[-\tfrac12(x-m)^\top\Sigma^{-1}(x-m)]}{(2\pi)^{n/2}\sqrt{\det\Sigma}}.$$

## 12.43 高斯向量的分块独立性
将 $X\sim\mathcal N_n(m,\Sigma)$ 写成两个子向量 $X^{(1)}\in\RR^{n_1}$、$X^{(2)}\in\RR^{n_2}$，其中 $n_1+n_2=n$。两块独立，当且仅当对所有 $i,j$，$\Cov(X_i^{(1)},X_j^{(2)})=0$，即 $\Sigma$ 是分块对角矩阵。

## 12.50 高斯向量的仿射像
若 $X\sim\mathcal N_n(m,\Sigma)$，$B$ 为 $p\times n$ 矩阵，$c\in\RR^p$，则 $BX+c$ 是高斯向量，分布为 $\mathcal N_p(Bm+c,B\Sigma B^\top)$。

## 12.52 独立高斯向量之和
若相互独立的 $X,Y$ 分别服从 $\mathcal N_n(m_1,\Sigma_1)$ 和 $\mathcal N_n(m_2,\Sigma_2)$，则 $X+Y\sim\mathcal N_n(m_1+m_2,\Sigma_1+\Sigma_2)$。

## 13.9 Borel–Cantelli 引理
对概率空间上的一列事件 $(A_n)_{n\ge1}$，$\limsup_n A_n=\bigcap_{N\ge1}\bigcup_{n\ge N}A_n$ 表示无穷多个 $A_n$ 发生。

1. 若 $\sum_n\PP(A_n)<\infty$，则 $\PP(\limsup_n A_n)=0$。
2. 若事件 $A_n$ 相互独立，且 $\sum_n\PP(A_n)=\infty$，则 $\PP(\limsup_n A_n)=1$。

## 13.16 依分布收敛的分布函数判别
$X_n$ 依分布收敛到 $X$，当且仅当在 $F_X$ 的每个连续点 $a$ 上都有 $F_{X_n}(a)\to F_X(a)$。

## 13.20 Lᵖ 空间的包含关系
在概率空间上，若 $1\le p<q\le\infty$，则 $L^q\subset L^p$，且 $\|X\|_p\le\|X\|_q$。

## 13.22 Lᑫ 收敛推出 Lᵖ 收敛
在概率空间上，若 $1\le p<q\le\infty$，且 $X_n\to X$ 在 $L^q$ 中成立，则 $X_n\to X$ 在 $L^p$ 中也成立。

## 13.23 L∞ 收敛推出几乎必然收敛
若 $X_n$ 在 $L^\infty$ 中收敛到 $X$，则 $X_n$ 几乎必然收敛到 $X$。

## 13.24 Lᵖ 收敛推出依概率收敛
对 $p\ge1$，若 $X_n$ 在 $L^p$ 中收敛到 $X$，则 $X_n$ 依概率收敛到 $X$。

## 13.25 几乎必然收敛推出依概率收敛
若 $X_n$ 几乎必然收敛到 $X$，则 $X_n$ 依概率收敛到 $X$。

## 13.26 依概率收敛推出依分布收敛
若 $X_n$ 依概率收敛到 $X$，则 $X_n$ 依分布收敛到 $X$。

## 13.constant 依分布收敛到常数
若 $c\in\RR$ 为常数，则 $X_n$ 依分布收敛到 $c$，当且仅当 $X_n$ 依概率收敛到 $c$。

## 13.27 依分布收敛的连续映射定理
若 $\RR^d$ 值随机向量 $X_n$ 依分布收敛到 $X$，且 $g:\RR^d\to\RR^k$ 连续，则 $g(X_n)$ 在 $\RR^k$ 中依分布收敛到 $g(X)$。

## 13.27-extra 其他收敛方式的连续映射性质
设 $g:\RR^d\to\RR^k$ 连续。若 $X_n\to X$ 几乎必然，则 $g(X_n)\to g(X)$ 几乎必然。若 $X_n\to X$ 依概率，则 $g(X_n)\to g(X)$ 依概率。

若 $1\le p<\infty$，$X_n\to X$ 在 $L^p$ 中成立，且 $g$ 是 Lipschitz 函数，则 $g(X_n)\to g(X)$ 在 $L^p$ 中成立。

## 13.31 Lévy 连续性定理
对实随机变量，
$$X_n\xrightarrow{\mathcal L}X\iff\varphi_{X_n}(t)\to\varphi_X(t)\quad(\forall t\in\RR).$$
更一般地，若 $\varphi_{X_n}$ 逐点收敛到在 $0$ 连续的函数 $\varphi$，则 $\varphi$ 是某个实随机变量 $X$ 的特征函数，且 $X_n$ 依分布收敛到 $X$。

## 13.33 弱大数定律的两个版本
设实随机变量 $X_i$ 独立同分布，记 $\overline X_n=n^{-1}\sum_{i=1}^nX_i$。

1. 有限方差版本（13.33）：若 $\EE X_1=\mu$ 且 $\Var(X_1)<\infty$，则 $\overline X_n\xrightarrow{\PP}\mu$。
2. 可积版本（13.43）：若 $\EE|X_1|<\infty$，令 $\mu=\EE X_1$，则 $\overline X_n\xrightarrow{\PP}\mu$，因此也依分布收敛。

## 13.38 强大数定律的两个版本
设实随机变量 $X_i$ 独立同分布，记 $\overline X_n=n^{-1}\sum_{i=1}^nX_i$。

1. 四阶矩版本（13.38）：若 $\EE(X_1^4)<\infty$，则 $\overline X_n$ 几乎必然收敛到 $\EE X_1$。
2. Kolmogorov 版本（13.39）：若 $\EE|X_1|<\infty$，也有 $\overline X_n$ 几乎必然收敛到 $\EE X_1$。

## 13.46 中心极限定理
设实随机变量 $X_i$ 独立同分布，$\EE(X_1^2)<\infty$，$\mu=\EE X_1$，$\sigma^2=\Var(X_1)>0$。则
$$\frac{\sum_{i=1}^n(X_i-\mu)}{\sigma\sqrt n}\xrightarrow{\mathcal L}\mathcal N(0,1).$$

## 13.51 向量版 Lévy 连续性定理（原文列为承认）
对 $\RR^d$ 值随机向量，$X_n\xrightarrow{\mathcal L}X$ 当且仅当对每个 $t\in\RR^d$，$\varphi_{X_n}(t)\to\varphi_X(t)$。更一般地，若 $\varphi_{X_n}$ 在 $\RR^d$ 上逐点收敛到在 $0$ 连续的 $\varphi$，则 $\varphi$ 是某个随机向量 $X$ 的特征函数，且 $X_n\xrightarrow{\mathcal L}X$。

## 13.52 Cramér–Wold 定理
对 $\RR^d$ 值随机向量，$X_n\xrightarrow{\mathcal L}X$ 当且仅当对任意 $u\in\RR^d$，都有 $u^\top X_n\xrightarrow{\mathcal L}u^\top X$。即向量的依分布收敛可由所有实线性组合判定。

## 13.53 高斯向量序列的收敛
若 $X_n\sim\mathcal N_d(m_n,\Sigma_n)$，且 $m_n\to m$、$\Sigma_n\to\Sigma$ 逐坐标成立，则 $X_n\xrightarrow{\mathcal L}\mathcal N_d(m,\Sigma)$。

## 13.55 多维中心极限定理
设 $\RR^d$ 值随机向量 $X_i$ 独立同分布，各分量平方可积，均值为 $m$、协方差矩阵为 $\Sigma$。记 $\overline X_n=n^{-1}\sum_{i=1}^nX_i$，则
$$\sqrt n(\overline X_n-m)\xrightarrow{\mathcal L}\mathcal N_d(0,\Sigma).$$
