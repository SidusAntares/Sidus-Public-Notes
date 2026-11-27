<iomanip>是C++标准库中的一个头文件，它提供了对输入/输出流的格式化操作。通过一系列的控制符和接口函数，开发者能够灵活地控制数据的显示格式，包括设置小数点后的位数、字段宽度、对齐方式等。以下是<iomanip>库中各个函3数的详细介绍及使用示例：


### 1. setw(int n)

* **功能**：设置字段宽度为n位。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 7890;
    std::cout << std::setw(6) << i << std::endl; // 输出 " 7890"，前面有两个空格以达到总宽度6
    return 0;
}
```


### 2. setfill(char c)

* **功能**：设置填充字符为c，默认是空格。通常与setw一起使用。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    std::cout << std::setfill('0') << std::setw(5) << 42 << std::endl; // 输出 "00042"
    std::cout << std::setfill('*') << std::setw(10) << "Hello" << std::endl; // 输出 "*****Hello"
    return 0;
}
```

### 3. left, right, internal

* **功能**：控制对齐方式。

	* left：设置左对齐。
	* right：设置右对齐（默认）。
	* internal：符号靠左，其余靠右（主要用于数字前导零）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int intNum = 12345;
    std::cout << std::left << std::setw(10) << intNum << std::endl; // 左对齐输出
    std::cout << std::right << std::setw(10) << intNum << std::endl; // 右对齐输出（默认）
    // internal的使用通常与数字的前导零有关，此处略去具体示例
    return 0;
}
```

### 4. setprecision(int n)

* **功能**：设置浮点数的有效位数为n位。如果不与fixed或scientific配合使用，则设置的是总的有效数字位数。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    double num = 123.456789;
    std::cout << "Default: " << num << std::endl; // 默认输出
    std::cout << "Set precision (3): " << std::setprecision(3) << num << std::endl; // 设置精度为3
    return 0;
}

# 若要全局设置
cout << fixed;
cout.prscision(3);
```

### 5. fixed, scientific

* **功能**：控制浮点数的输出格式。

	* fixed：设置定点格式输出浮点数。
	* scientific：设置科学计数法格式输出浮点数。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    double num = 123456789.0;
    std::cout << "Fixed: " << std::fixed << num << std::endl; // 定点格式输出
    std::cout << "Scientific: " << std::scientific << num << std::endl; // 科学计数法输出
    return 0;
}
```

### 6. hex, oct, dec

* **功能**：设置整数的进制显示。

	* hex：设置整数以十六进制显示。
	* oct：设置整数以八进制显示。
	* dec：设置整数以十进制显示（默认）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::hex << i << std::endl; // 十六进制输出：2a
    std::cout << std::oct << i << std::endl; // 八进制输出：52
    std::cout << std::dec << i << std::endl; // 十进制输出：42（默认）
    return 0;
}
```

### 7. showbase, noshowbase

* **功能**：控制是否显示进制前缀。

	* showbase：显示进制前缀（如0x表示十六进制）。
	* noshowbase：隐藏进制前缀（默认）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::showbase << std::hex << i << std::endl; // 显示十六进制前缀：0x2a
    std::cout << std::noshowbase << std::hex << i << std::endl; // 不显示十六进制前缀：2a
    return 0;
}
```

### 8. uppercase, nouppercase

* **功能**：控制十六进制字母的大小写显示。

	* uppercase：十六进制字母显示为大写。
	* nouppercase：十六进制字母显示为小写（默认）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::uppercase << std::hex << i << std::endl; // 大写十六进制：2A
    std::cout << std::nouppercase << std::hex << i << std::endl; // 小写十六进制：2a（默认）
    return 0;
}
```

### 9. showpos, noshowpos

* **功能**：控制是否在正数前显示+符号。

	* showpos：在正数前显示+符号。
	* noshowpos：不显示正数的+符号（默认）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::showpos << i << std::endl; // 显示+符号：+42
    std::cout << std::noshowpos << i << std::endl; // 不显示+符号：42（默认）
    return 0;
}
```

### 10. boolalpha, noboolalpha

* **功能**：控制布尔值的输出格式。

	* boolalpha：布尔值以true/false输出。
	* noboolalpha：布尔值以1/0输出（默认）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    bool b = true;
    std::cout << std::boolalpha << b << std::endl; // 输出true
    std::cout << std::noboolalpha << b << std::endl; // 输出1（默认）
    return 0;
}
```

### 11. setbase(int n)

* **功能**：设置整数的进制（支持8、10、16）。
* **使用示例**：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::setbase(16) << i << std::endl; // 十六进制输出：2a
    // 可以通过setbase再次设置为其他进制，此处略去具体示例
    return 0;
}
```

### 12. setiosflags, resetiosflags

* **功能**：设置或重置流的格式标志。
* **使用示例**（结合showbase和noshowbase）：

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int i = 42;
    std::cout << std::setiosflags(std::ios::showbase) << std::hex << i << std::endl; // 显示十六进制前缀：0x2a
    std::cout << std::resetiosflags(std::ios::showbase) << std::hex << i << std::endl; // 不显示十六进制前缀：2a
    return 0;
}
```

<iomanip>库中的这些函数和操纵符为C++程序员提供了强大的格式化输出能力，使得输出数据的显示更加灵活和可控。