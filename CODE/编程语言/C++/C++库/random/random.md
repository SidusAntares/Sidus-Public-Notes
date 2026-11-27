C++标准库中的`<random>`头文件提供了一组用于生成随机数的工具和算法。相比于传统的C库中的随机数生成函数（如`rand()`和`srand()`），C++11引入的`<random>`库提供了更为灵活和强大的功能。以下是该库中所有主要函数和类的详细介绍：

### 1. 随机数引擎（Random Number Engines）

随机数引擎是用于生成随机数的核心组件。它们通常是一个类模板，需要模板参数来指定随机数生成的算法。

- **`std::default_random_engine`**：这是一个默认的随机数引擎，其实际类型由实现定义，通常是某个具体的引擎类型。
- **`std::minstd_rand`**：使用线性同余生成算法（Linear Congruential Generator, LCG）的引擎。
- **`std::mt19937`**：Mersenne Twister引擎，具有19937位的周期长度。
- **`std::mt19937_64`**：64位的Mersenne Twister引擎，具有更大的周期长度。
- **`std::ranlux24_base`** 和 **`std::ranlux48_base`**：基于Ranlux算法的引擎，提供较高质量的随机数。
- **`std::knuth_b`**：使用Knuth算法的随机数引擎。

### 2. 随机数分布（Random Number Distributions）

随机数分布类定义了如何从随机数引擎生成的原始随机数中生成特定范围内的随机数。

- **`std::uniform_int_distribution`**：生成指定范围内的均匀分布的整数。
- **`std::uniform_real_distribution`**：生成指定范围内的均匀分布的浮点数。
- **`std::normal_distribution`**：生成正态分布（高斯分布）的浮点数。
- **`std::lognormal_distribution`**：生成对数正态分布的浮点数。
- **`std::exponential_distribution`**：生成指数分布的浮点数。
- **`std::gamma_distribution`**：生成Gamma分布的浮点数。
- **`std::weibull_distribution`**：生成Weibull分布的浮点数。
- **`std::extreme_value_distribution`**：生成极值分布的浮点数。
- **`std::chi_squared_distribution`**：生成卡方分布的浮点数。
- **`std::cauchy_distribution`**：生成柯西分布的浮点数。
- **`std::fisher_f_distribution`**：生成F分布的浮点数。
- **`std::student_t_distribution`**：生成t分布的浮点数。
- **`std::binomial_distribution`**：生成二项分布的整数。
- **`std::geometric_distribution`**：生成几何分布的整数。
- **`std::negative_binomial_distribution`**：生成负二项分布的整数。
- **`std::poisson_distribution`**：生成泊松分布的整数。
- **`std::discrete_distribution`**：生成离散分布的整数，其概率质量函数由用户定义。
- **`std::piecewise_constant_distribution`** 和 **`std::piecewise_linear_distribution`**：生成分段常数和分段线性分布的浮点数。

### 3. 辅助函数

- **`std::random_device`**：一个生成非确定性随机数的类。它通常用于为随机数引擎提供种子。
- **`std::shuffle`**：用于对容器中的元素进行随机打乱。
- **`std::sample`**：从指定范围内随机选择指定数量的元素，并存储到另一个容器中。

### 使用示例

以下是一个简单的使用示例，展示如何生成一个范围内的均匀分布的整数：

```cpp
#include <iostream>
#include <random>

int main() {
    // 创建随机数引擎
    std::random_device rd;  // 用于获取随机种子
    std::mt19937 gen(rd()); // 使用Mersenne Twister引擎

    // 创建随机数分布
    std::uniform_int_distribution<> dis(1, 100); // 生成1到100之间的整数

    // 生成随机数
    for (int n = 0; n < 10; ++n)
        std::cout << dis(gen) << ' ';
    std::cout << std::endl;

    return 0;
}
```

### 总结

C++11的`<random>`库提供了丰富的工具来生成高质量的随机数，并支持多种不同的分布类型。通过合理使用这些工具和类，可以方便地生成符合特定需求的随机数。