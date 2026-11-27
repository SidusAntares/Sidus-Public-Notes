utility库是C++标准模板库（STL）中的一个重要部分，提供了一系列实用的工具类和函数，主要用于简化编程任务，提高代码的可读性和可维护性。以下是对utility库的详细介绍以及每个主要函数的使用示例：

### 一、utility库简介

utility库主要包含了pair类、make_pair函数、swap函数、forward函数和move函数等。这些工具类和函数在编写高效、可读性强的代码时非常有用。

### 二、主要函数及使用示例

1. **pair类**

	* **简介**：pair是一个模板类，可以存储两个不同类型的值。它通常用于存储和返回两个相关联的值。
	* **语法**：`std::pair<T1, T2> p;`，其中T1和T2是两个不同的类型，p是一个pair对象，包含两个元素：first和second。
	* **示例**：

	```cpp
	#include <iostream>
	#include <utility>

	int main() {
	    std::pair<int, int> p;
	    p.first = 10;
	    p.second = 20;
	    std::cout << "First element: " << p.first << std::endl;
	    std::cout << "Second element: " << p.second << std::endl;
	    return 0;
	}
	```

2. **make_pair函数**

	* **简介**：make_pair是一个函数模板，用于创建pair对象。
	* **语法**：`auto p = std::make_pair(x, y);`，其中x和y是两个值，p是一个pair对象，其first成员存储x，second成员存储y。
	* **示例**：

	```cpp
	#include <iostream>
	#include <utility>

	int main() {
	    auto p = std::make_pair(10, 20);
	    std::cout << "First element: " << p.first << std::endl;
	    std::cout << "Second element: " << p.second << std::endl;
	    return 0;
	}
	```

3. **swap函数**

	* **简介**：swap是一个函数模板，用于交换两个对象的值。
	* **语法**：`std::swap(a, b);`，其中a和b是两个对象，swap函数将它们的值进行交换。
	* **示例**：

	```cpp
	#include <iostream>
	#include <utility>

	int main() {
	    int a = 5;
	    int b = 10;
	    std::cout << "Before swap: a = " << a << ", b = " << b << std::endl;
	    std::swap(a, b);
	    std::cout << "After swap: a = " << a << ", b = " << b << std::endl;
	    return 0;
	}
	```

4. **forward函数**

	* **简介**：forward用于保留引用类型（lvalue或rvalue）参数，实现完美转发。
	* **语法**：通常与模板和完美转发一起使用，如`process(std::forward<T>(t));`。
	* **示例**：

	```cpp
	#include <iostream>
	#include <utility>

	void process(int& i) {
	    std::cout << "Lvalue reference to " << i << std::endl;
	}

	void process(int&& i) {
	    std::cout << "Rvalue reference to " << i << std::endl;
	}

	template <typename T>
	void forward_example(T&& t) {
	    process(std::forward<T>(t));
	}

	int main() {
	    int x = 10;
	    forward_example(x);      // Lvalue reference
	    forward_example(20);     // Rvalue reference
	    forward_example(std::move(x)); // Rvalue reference
	    return 0;
	}
	```

5. **move函数**

	* **简介**：move用于指示对象t可以“被移动”，即允许从t到另一对象的有效率的资源传递。它生成标识其参数t的亡值表达式，等价于到右值引用类型的static_cast。
	* **语法**：`std::move(t);`，其中t是要被移动的对象。
	* **示例**：

	```cpp
	#include <iostream>
	#include <vector>
	#include <utility>
	
	int main() {
	    std::vector<int> v1 = {1, 2, 3, 4, 5};
	    std::vector<int> v2 = std::move(v1);
	    std::cout << "v1 size: " << v1.size() << std::endl; // v1 现在为空
	    std::cout << "v2 size: " << v2.size() << std::endl; // v2 拥有 v1 的元素
	    return 0;
	}
	```

综上所述，utility库提供了丰富的工具类和函数，这些工具类和函数在C++编程中非常实用。通过合理使用这些工具类和函数，可以编写出更加高效、可读性强的代码。