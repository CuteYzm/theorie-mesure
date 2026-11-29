## 9.29-I 分布函数的单调性、极限和右连续性
对实随机变量 $X$，其分布函数 $F_X$ 单调不减，两端极限分别为 $0$ 和 $1$，并且处处右连续。

若 $a\le b$，则 $(-\infty,a]\subseteq(-\infty,b]$，由测度的单调性，$F_X(a)\le F_X(b)$。

半直线 $(-\infty,-n]$ 递减到空集，$(-\infty,n]$ 递增到 $\RR$。由于 $\PP_X$ 有限，由测度的单调连续性，
$$F_X(-n)\to\PP_X(\varnothing)=0,\qquad F_X(n)\to\PP_X(\RR)=1.$$
再用 $F_X$ 的单调性，将整数点上的极限推广到 $t\to\pm\infty$。

任取 $a$ 和 $t_n\downarrow a$，事件区间 $(-\infty,t_n]$ 递减到 $(-\infty,a]$。由有限测度的从上连续性，
$$F_X(t_n)=\PP_X((-\infty,t_n])\longrightarrow\PP_X((-\infty,a])=F_X(a).$$
所以 $F_X$ 在 $a$ 处右连续。

## 9.29-II 分布函数的左极限、跳跃与原子
对每个 $a\in\RR$，$F_X(a-)=\PP(X<a)$。$F_X$ 在 $a$ 处不连续，当且仅当 $\PP(X=a)>0$，跳跃值恰为该点概率。

取 $t_n<a$ 且 $t_n\uparrow a$。因为 $(-\infty,t_n]\uparrow(-\infty,a)$，测度的从下连续性给出
$$F_X(t_n)\to\PP_X((-\infty,a))=\PP(X<a).$$
由单调性，该值与逼近数列的选择无关，正是 $F_X(a-)$。

结合右连续性，是否连续只取决于 $F_X(a)$ 是否等于 $F_X(a-)$。而
$$F_X(a)-F_X(a-)=\PP(X\le a)-\PP(X<a)=\PP(X=a).$$
于是跳跃为正当且仅当 $a$ 为原子。

## 9.33 同分布与分布函数相同的等价性
若 $\PP_X=\PP_Y$，对每个 $a$，$F_X(a)=\PP_X((-\infty,a])=\PP_Y((-\infty,a])=F_Y(a)$。

反过来，若 $F_X=F_Y$，则两概率测度在 $\mathcal C=\{(-\infty,a]:a\in\RR\}$ 上相等。因为两半直线的交仍是端点取较小值的同类半直线，$\mathcal C$ 是 $\pi$ 系统，并生成 $\mathcal B(\RR)$。由 $\pi$–$\lambda$ 定理推得两概率测度在全部 Borel 集上相同。

## 9.53 分层积分公式的证明
设 $X\ge0$，允许扩展期望取 $+\infty$。对每个 $x\ge0$，$x=\int_0^\infty\ind_{\{t<x\}}\,\mathrm dt$。代入 $X(\omega)$ 后，被积函数 $(\omega,t)\mapsto\ind_{\{t<X(\omega)\}}$ 可测且非负，Tonelli 定理给出
$$\EE X=\int_\Omega\!\int_0^\infty\ind_{\{t<X(\omega)\}}\,\mathrm dt\,\mathrm d\PP(\omega)
=\int_0^\infty\PP(X>t)\,\mathrm dt.$$
由于非负，不需要先假设 $X$ 可积。

对 $p>0$，用 $x^p=\int_0^\infty pt^{p-1}\ind_{\{t<x\}}\,\mathrm dt$ 重复同一推导，得到 $\EE(X^p)=p\int_0^\infty t^{p-1}\PP(X>t)\,\mathrm dt$。若 $X$ 取值于 $\NN$，逐点有 $X=\sum_{n\ge0}\ind_{\{X>n\}}$，对部分和使用单调收敛定理，即得 $\EE X=\sum_{n\ge0}\PP(X>n)$。

## 9.38 由密度构造概率测度的证明
设 $f\ge0$ 可测且 $\int_{\RR}f(t)\,\mathrm dt=1$。定义 $\mu_f(A)=\int_A f(t)\,\mathrm dt$。它非负，$\mu_f(\varnothing)=0$，总质量为 $1$。

对两两不交的 Borel 集 $(A_n)$，$\ind_{\cup_n A_n}=\sum_n\ind_{A_n}$。该和乘以 $f$ 后，部分和单调递增，因而
$$\mu_f\Bigl(\bigcup_n A_n\Bigr)=\int_{\RR}\sum_n\ind_{A_n}(t)f(t)\,\mathrm dt=\sum_n\mu_f(A_n).$$
故 $\mu_f$ 是概率测度。若 $X$ 的分布为 $\mu_f$，记 $X\sim\mu_f$ 或 $X\sim f$。

## 9.57 转移公式的证明
设 $X$ 为实随机变量，$g:\RR\to\RR$ 可测。目标是证明 $\EE[g(X)]=\int g\,\mathrm d\PP_X$，条件是积分在扩展实数意义下有定义。

1. 指示函数。若 $g=\ind_A$，两边都等于 $\PP(X\in A)=\PP_X(A)$，其中用到了像测度定义和指示函数的积分。
2. 简单函数。将 $g=\sum_i a_i\ind_{A_i}$ 代入，两边分别用积分线性性，得到 $\sum_i a_i\PP_X(A_i)$。
3. 非负可测函数。取非负简单函数 $g_n\uparrow g$，则 $g_n(X)\uparrow g(X)$。在等式两侧分别用单调收敛定理，得到目标等式。
4. 一般可测函数。将 $g$ 写为 $g^+-g^-$，对两个非负部分分别应用上一步。只要差有定义，即未出现 $+\infty-\infty$，两等式相减即得结论。

## 9.69 Jensen 不等式的证明
设 $X$、$\varphi(X)$ 可积，且 $\varphi:\RR\to\RR$ 为凸函数。令 $m=\EE X$。有限凸函数在 $m$ 有次梯度 $a$，例如取 $a\in[\varphi'_-(m),\varphi'_+(m)]$，则对所有 $x$，
$$\varphi(x)\ge\varphi(m)+a(x-m).$$
代入 $X$，按可积性和期望线性性取期望，得 $\EE[\varphi(X)]\ge\varphi(m)+a(\EE X-m)=\varphi(\EE X)$。

## 9.70 控制收敛定理的证明
设 $X_n\to X$ 几乎必然，且 $|X_n|\le Y$ 几乎必然，其中 $Y\ge0$ 可积并与 $n$ 无关。去掉所有例外零测集的可数并后，各不等式和收敛同时成立。取极限得到 $|X|\le Y$，故 $X$ 可积。

令 $Z_n=|X_n-X|$，则 $0\le Z_n\le2Y$，且 $Z_n\to0$。对 $2Y-Z_n$ 用 Fatou 引理，
$$2\EE Y\le\liminf_n\EE(2Y-Z_n)=2\EE Y-\limsup_n\EE Z_n.$$
消去有限的 $2\EE Y$ 得 $\limsup_n\EE Z_n\le0$，从而 $\EE|X_n-X|\to0$。再用 $|\EE X_n-\EE X|\le\EE|X_n-X|$ 得到期望收敛。用复数的模，同一推导也适用于复随机变量。

## 9.76 Poisson 近似的证明
固定 $\lambda>0$ 和整数 $k\ge0$。对整数 $n>\lambda$，令 $X_n\sim\mathcal B(n,\lambda/n)$，则
$$\PP(X_n=k)=\binom nk\left(\frac{\lambda}{n}\right)^k(1-\lambda/n)^{n-k}.$$
将因子写为 $\lambda^k\,[\binom nk/n^k]\,(1-\lambda/n)^n(1-\lambda/n)^{-k}$。由于
$$\frac{\binom nk}{n^k}=\frac{n(n-1)\cdots(n-k+1)}{k!\,n^k}\to\frac{1}{k!},$$
而其余两个随 $n$ 变化的因子分别趋于 $e^{-\lambda}$ 和 $1$，最终得到 $e^{-\lambda}\lambda^k/k!$。

## 9.108-I 独立随机变量乘积的期望
设 $X_1,X_2$ 独立且可积，联合分布是 $\PP_{X_1}\otimes\PP_{X_2}$。Tonelli 定理将 $|x_1x_2|$ 对乘积测度的积分分解为
$$\left(\int |x_1|\,\mathrm d\PP_{X_1}\right)\left(\int |x_2|\,\mathrm d\PP_{X_2}\right)<\infty.$$
由转移公式，$X_1X_2$ 可积。再用转移公式和 Fubini 定理，
$$\begin{aligned}
\EE(X_1X_2)&=\int x_1x_2\,\mathrm d(\PP_{X_1}\otimes\PP_{X_2})\\
&=\left(\int x_1\,\mathrm d\PP_{X_1}\right)\left(\int x_2\,\mathrm d\PP_{X_2}\right).
\end{aligned}$$
分别应用转移公式，得到 $\EE(X_1X_2)=\EE(X_1)\EE(X_2)$。

## 9.108-II 独立随机变量之和的方差
若独立的 $X_1,X_2$ 平方可积，Cauchy–Schwarz 不等式给出 $\EE|X_1X_2|\le\sqrt{\EE(X_1^2)\EE(X_2^2)}<\infty$。由第一部分，$\EE(X_1X_2)=\EE(X_1)\EE(X_2)$。

用 $\Var(X_1+X_2)=\EE[(X_1+X_2)^2]-(\EE X_1+\EE X_2)^2$，展开得到交叉项 $2\EE(X_1X_2)-2\EE X_1\,\EE X_2=0$。其余各项是两变量的方差之和。

## 10.2 随机向量的分量可测性
若 $X:\Omega\to\RR^n$ 可测，坐标投影 $\pi_i$ 连续且 Borel 可测，故 $X_i=\pi_i\circ X$ 可测。具体而言，对任一 Borel 集 $B$，$\{X_i\in B\}=\{X\in\pi_i^{-1}(B)\}\in\mathcal T$。

反方向，若各 $X_i$ 可测，对任一 Borel 矩形 $B_1\times\cdots\times B_n$，
$$\{X\in B_1\times\cdots\times B_n\}=\bigcap_{i=1}^n\{X_i\in B_i\}\in\mathcal T.$$
这类矩形包含生成 $\mathcal B(\RR^n)$ 的下半矩形 $\prod_i(-\infty,a_i]$。用生成族上的可测性判别，得到 $X$ 是随机向量。

## 10.5 联合分布函数刻画联合分布的证明
若 $\PP_X=\PP_Y$，则对任一 $x=(x_1,\ldots,x_n)$，两分布在 $\prod_i(-\infty,x_i]$ 上取值相同，故 $F_X(x)=F_Y(x)$。

反方向，若 $F_X=F_Y$，两分布在这族下半矩形上相同。两矩形的交只需将各坐标端点取最小值，因此该族是生成 $\mathcal B(\RR^n)$ 的 $\pi$ 系统。两测度总质量均为 $1$，由单调类结果，它们在全部 Borel 集上相同。

## 10.16 联合密度分解的充要条件
有联合密度时，分量相互独立当且仅当 $f_X=\prod_i f_{X_i}$ 在 $\lambda_n$ 几乎处处成立。离散情形将密度因式分解换为联合点概率的因式分解，并将下列积分换为求和。

若各分量相互独立，则 $\PP_X=\bigotimes_i\PP_{X_i}$。对任意 Borel 矩形 $A_1\times\cdots\times A_n$，
$$\begin{aligned}
\PP(X\in A_1\times\cdots\times A_n)&=\prod_i\int_{A_i}f_{X_i}(x_i)\,\mathrm dx_i\\
&=\int_{A_1\times\cdots\times A_n}\prod_i f_{X_i}(x_i)\,\mathrm d\lambda_n.
\end{aligned}$$
最后一步用 Tonelli 定理。Borel 矩形构成生成 $\mathcal B(\RR^n)$ 的 $\pi$ 系统。$\PP_X$ 和密度 $\prod_i f_{X_i}$ 定义的概率测度在该族上相同，故它们相等。密度的几乎处处唯一性给出所需等式。

反方向，若联合密度几乎处处是边缘密度的乘积，则 $\PP(X\in A_1\times\cdots\times A_n)$ 等于上述乘积积分，由 Tonelli 定理正好为 $\prod_i\PP(X_i\in A_i)$。这就是分量相互独立的定义。

## 10.37 密度卷积公式的证明
设 $X,Y$ 独立且具有密度 $f_X,f_Y$，令 $S=X+Y$。对任一 Borel 集 $A$，$\PP(S\in A)=\EE[\ind_A(S)]$。向量的转移公式以及联合密度的独立分解给出
$$\PP(S\in A)=\int_{\RR^2}\ind_A(x+y)f_X(x)f_Y(y)\,\mathrm dx\,\mathrm dy.$$
换元 $(u,v)=(x,x+y)$，逆为 $(x,y)=(u,v-u)$，Jacobian 的绝对值为 $1$。被积函数非负，Tonelli 定理给出
$$\PP(S\in A)=\int_A g(v)\,\mathrm dv,\qquad g(v)=\int_{\RR}f_X(u)f_Y(v-u)\,\mathrm du.$$
Tonelli 定理保证 $g$ 可测、非负。取 $A=\RR$ 得 $\int g=1$，因而 $g$ 几乎处处有限，且对任意 $A$ 给出 $S$ 的概率，正是所求的卷积密度。

## 12.12 特征函数的基本性质及证明
任取 $t_n\to t$。$e^{it_nX}\to e^{itX}$ 逐点成立，且模恒为 $1$。常量 $1$ 对概率测度可积，由控制收敛定理（也可分别处理实部与虚部）得 $\varphi_X(t_n)\to\varphi_X(t)$。

由期望的三角不等式，$|\varphi_X(t)|\le\EE|e^{itX}|=1$，且 $\varphi_X(0)=\EE 1=1$。

对于 $a,b\in\RR$，$\varphi_{aX+b}(t)=\EE(e^{it(aX+b)})=e^{ibt}\EE(e^{i(at)X})=e^{ibt}\varphi_X(at)$。

## 12.29 高斯向量的特征函数推导
设高斯向量 $X$ 的均值为 $m$、协方差为 $\Sigma$。固定 $t\in\RR^n$，令 $Y=t^\top X$。由高斯向量的定义，$Y$ 是一维高斯变量，其均值 $\mu=t^\top m$，方差 $\sigma^2=t^\top\Sigma t$。

将 $Y$ 的特征函数在 $1$ 处求值，得到
$$\varphi_X(t)=\EE(e^{it^\top X})=\varphi_Y(1)=\exp(i\mu-\sigma^2/2)=\exp(it^\top m-\tfrac12t^\top\Sigma t).$$
由向量版特征函数唯一性，$(m,\Sigma)$ 决定 $X$ 的分布。原证明将向量版唯一性的推导指向 TD9 第 3 部分。

## 12.39 非退化高斯向量密度的推导
若 $X\sim\mathcal N_n(m,\Sigma)$ 且 $\Sigma$ 可逆，则 $X$ 与 $m+AZ$ 同分布，其中 $Z$ 为标准高斯向量、$AA^\top=\Sigma$，因此 $A$ 可逆。标准高斯分量相互独立，其联合密度为
$$f_Z(z)=(2\pi)^{-n/2}\exp(-\|z\|^2/2).$$
映射 $\Phi(z)=m+Az$ 是 $C^1$ 微分同胚，其逆为 $\Phi^{-1}(x)=A^{-1}(x-m)$，逆变换的 Jacobian 绝对值为 $1/|\det A|$。对有界连续函数 $\varphi$，由转移公式再换元，
$$\begin{aligned}
\EE[\varphi(X)]&=\int_{\RR^n}\varphi(m+Az)f_Z(z)\,\mathrm dz\\
&=\int_{\RR^n}\varphi(x)\frac{f_Z(A^{-1}(x-m))}{|\det A|}\,\mathrm dx.
\end{aligned}$$
因此密度是 $f_Z(A^{-1}(x-m))/|\det A|$。利用
$$\begin{aligned}
\|A^{-1}(x-m)\|^2&=(x-m)^\top(AA^\top)^{-1}(x-m)\\
&=(x-m)^\top\Sigma^{-1}(x-m),
\end{aligned}$$
以及 $|\det A|=\sqrt{\det(AA^\top)}=\sqrt{\det\Sigma}$，代回得到
$$f_X(x)=\frac{\exp[-\tfrac12(x-m)^\top\Sigma^{-1}(x-m)]}{(2\pi)^{n/2}\sqrt{\det\Sigma}}.$$

## 13.9 Borel–Cantelli 两个引理的证明
第一引理。若 $\sum_n\PP(A_n)<\infty$，由于 $\limsup_n A_n\subseteq\bigcup_{n\ge N}A_n$，次可加性给出
$$0\le\PP(\limsup_n A_n)\le\sum_{n\ge N}\PP(A_n)\xrightarrow{N\to\infty}0.$$

第二引理。若 $A_n$ 相互独立且 $\sum_n\PP(A_n)=\infty$，对 $M\ge N$，独立性和 $1-x\le e^{-x}$ 给出
$$\PP\Bigl(\bigcap_{n=N}^M A_n^c\Bigr)=\prod_{n=N}^M(1-\PP(A_n))\le\exp\Bigl(-\sum_{n=N}^M\PP(A_n)\Bigr)\to0.$$
让 $M\to\infty$ 并用测度从上连续性，对每个 $N$ 都有 $\PP(\bigcap_{n\ge N}A_n^c)=0$。只有有限多个 $A_n$ 发生的事件是 $\bigcup_N\bigcap_{n\ge N}A_n^c$，概率为零。其余事件即 $\limsup_n A_n$，概率为 $1$。

## 13.26 依概率收敛推出依分布收敛的证明
设 $X_n\to X$ 依概率成立，固定 $F_X$ 的连续点 $a$，并取 $\varepsilon>0$。当 $|X_n-X|<\varepsilon$ 时，$X_n\le a$ 蕴含 $X\le a+\varepsilon$，而 $X\le a-\varepsilon$ 蕴含 $X_n\le a$。因此
$$F_X(a-\varepsilon)-\PP(|X_n-X|\ge\varepsilon)\le F_{X_n}(a)\le F_X(a+\varepsilon)+\PP(|X_n-X|\ge\varepsilon).$$
误差项至多为 $\PP(|X_n-X|>\varepsilon/2)$，随 $n\to\infty$ 趋向 $0$。取下、上极限，再令 $\varepsilon\downarrow0$。由于 $F_X$ 在 $a$ 连续，得到 $F_{X_n}(a)\to F_X(a)$。用分布函数判别，即得 $X_n$ 依分布收敛到 $X$。

## 13.53 高斯向量序列依分布收敛的证明
设 $X_n\sim\mathcal N_d(m_n,\Sigma_n)$，且参数逐坐标趋于 $(m,\Sigma)$。对固定的 $t\in\RR^d$，$t^\top m_n\to t^\top m$，$t^\top\Sigma_n t\to t^\top\Sigma t$。由指数函数连续性，
$$\varphi_{X_n}(t)=\exp(it^\top m_n-\tfrac12t^\top\Sigma_n t)\longrightarrow \exp(it^\top m-\tfrac12t^\top\Sigma t).$$
$\Sigma$ 是对称半正定矩阵的极限，仍对称半正定，因此存在 $X\sim\mathcal N_d(m,\Sigma)$，右侧即 $\varphi_X(t)$，且在 $0$ 连续。用向量版 Lévy 定理得到 $X_n\xrightarrow{\mathcal L}X$。
