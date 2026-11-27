`cmath` 是 C++ 语言中的标准库头文件，它包含了一系列数学函数，这些函数用于执行各种数学运算。以下是对 `cmath` 中一些常用函数的详细介绍：

### 一、三角函数

1. **sin(double x)**
   - 功能：返回 x 弧度角的正弦值。
   - 示例：`double result = sin(3.141592653589793 / 2);`

2. **cos(double x)**
   - 功能：返回 x 弧度角的余弦值。
   - 示例：`double result = cos(0.0);`

3. **tan(double x)**
   - 功能：返回 x 弧度角的正切值。
   - 示例：`double result = tan(45.0 * 3.141592653589793 / 180.0);`

### 二、反三角函数

1. **`asin(double x)`**
   - 功能：返回 x 的反正弦值，结果介于 [-π/2, π/2] 之间。
   - 示例：`double result = asin(0.5);`

2. **`acos(double x)`**
   - 功能：返回 x 的反余弦值，结果介于 [0, π] 之间。
   - 示例：`double result = acos(0.5);`

3. **`tan(double x)`**
   - 功能：返回 x 的反正切值，结果介于 [-π/2, π/2] 之间。
   - 示例：`double result = atan(1.0);`

4. **atan2(double y, double x)**
   - 功能：返回点 (x, y) 的极坐标角度，结果介于 [-π, π] 之间。这个函数常用于确定两点之间的角度，或者将笛卡尔坐标转换为极坐标。
   - 示例：`double result = atan2(1.0, 1.0);`

### 三、双曲三角函数

1. **sinh(double x)**
   - 功能：返回 x 的双曲正弦值。
   - 示例：`double result = sinh(1.0);`

2. **cosh(double x)**
   - 功能：返回 x 的双曲余弦值。
   - 示例：`double result = cosh(1.0);`

3. **tanh(double x)**
   - 功能：返回 x 的双曲正切值。
   - 示例：`double result = tanh(1.0);`

### 四、指数与对数函数

1. **exp(double x)**
   - 功能：返回 e 的 x 次幂。
   - 示例：`double result = exp(1.0);`

2. **log(double x)**
   - 功能：返回 x 的自然对数（以 e 为底）。
   - 示例：`double result = log(2.718281828459045);`

3. **log10(double x)**
   - 功能：返回 x 的常用对数（以 10 为底）。
   - 示例：`double result = log10(1000.0);`

### 五、幂函数

1. **pow(double base, double exponent)**
   - 功能：返回 base 的 exponent 次幂。
   - 示例：`double result = pow(2.0, 3.0);`

### 六、平方根函数

1. **sqrt(double x)**
   - 功能：返回 x 的平方根。
   - 示例：`double result = sqrt(4.0);`

### 七、取整函数

1. **ceil(double x)**
   - 功能：返回不小于 x 的最小整数（向上取整）。
   - 示例：`double result = ceil(3.14);`

2. **floor(double x)**
   - 功能：返回不大于 x 的最大整数（向下取整）。
   - 示例：`double result = floor(3.14);`

### 八、绝对值函数

1. **abs(int x)**
   - 功能：返回整数 x 的绝对值。
   - 示例：`int result = abs(-5);`

2. **fabs(double x)**
   - 功能：返回浮点数 x 的绝对值。
   - 示例：`double result = fabs(-5.5);`

### 九、其他函数

1. **hypot(double x, double y)**
   - 功能：返回直角三角形两个直角边 x 和 y 的斜边长度（即 sqrt(x^2 + y^2)）。
   - 示例：`double result = hypot(3.0, 4.0);`

2. **modf(double x, double *iptr)**
   - 功能：将浮点数 x 拆分为小数部分和整数部分，小数部分作为返回值，整数部分存储在 iptr 指向的位置。
   - 示例：
     ```cpp
     double x = 3.14;
     double iptr;
     double result = modf(x, &iptr);
     ```

这些函数构成了 `cmath` 库的核心，它们提供了丰富的数学运算功能，是 C++ 编程中处理数学问题的得力助手。