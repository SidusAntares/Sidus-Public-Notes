
### Wallis公式

$$
\int^{\frac{\pi}{2}}_0\sin^nx\mathrm dx=\cases{\frac{(n-1)!!}{(n)!!}\cdot\frac{\pi}{2}\quad n为正偶数\\ \frac{(n-1)!!}{(n)!!}\quad n为正奇数}
$$

也可以写作
$$
\int^{\frac{\pi}{2}}_0\sin^nx\mathrm dx=\cases{\frac{n-1}{n}\cdot \frac{n-3}{n-2}\cdot\cdots\cdot\frac{3}{4}\cdot\frac{1}{2}\cdot\frac{\pi}{2}\quad n为正偶数\\
\frac{n-1}{n}\cdot \frac{n-3}{n-2}\cdot\cdots\cdot\frac{4}{5}\cdot\frac{2}{3}\quad n为大于1的正奇数
}
$$
其中$\sin x$可换为$\cos x$

证明：
$$
\begin{align}
I_n=\int^{\frac{\pi}{2}}_0\sin^nx\mathrm dx
&=-\int^{\frac{\pi}{2}}_0\sin^{n-1}x\mathrm d{(\cos x)}\\
&=[-\cos xsin^{n-1}x]^\frac{\pi}{2}_0+(n-1)\int^{\frac{\pi}{2}}_0\sin^{n-2}x\cos^2x\mathrm dx\\
&=(n-1)\int^{\frac{\pi}{2}}_0sin^{n-2}x(1-\sin^2x)\mathrm dx\\
&=(n-1)\int^{\frac{\pi}{2}}_0\sin^{n-2}x\mathrm dx-(n-1)\int^{\frac{\pi}{2}}_0\sin^nx\mathrm dx\\
&=(n-1)I_{n-2}-(n-1)I_n
\end{align}
$$
所以
$$
I_n=\frac{n-1}{n}I_{n-2}
$$
递推即得证。

由上文内容可知$\sin x$可以换为$\cos x$.

