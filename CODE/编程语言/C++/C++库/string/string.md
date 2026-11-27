`std::string` 是 C++ 标准库中提供的用于处理字符串的类，它提供了丰富的成员函数和操作符，方便进行字符串的操作和处理。下面将详细介绍 `std::string` 中的一些常用函数，并强调其与 `cstring` 的不同之处。

### `std::string` 常用函数

1. **构造函数**
   - `std::string()`：默认构造一个空字符串。
   - `std::string(const char* str)`：从 C 风格字符串构造。
   - `std::string(const std::string& str)`：拷贝构造函数，进行深拷贝。
   - `std::string(std::string&& str)`：移动构造函数。
   - 还可以通过指定字符和重复次数、子串等方式构造。

2. **赋值操作**
   - `std::string& operator=(const std::string& str)`：赋值运算符，将一个字符串的内容复制给另一个字符串。
   - `std::string& operator=(std::string&& str)`：移动赋值运算符。
   - `void swap(std::string& other)`：交换两个字符串的内容。

3. **访问字符**
   - `char& operator[](size_t pos)`：通过索引访问字符串中的字符，返回引用。
   - `const char& operator[](size_t pos) const`：同上，但用于常量字符串。
   - `char& at(size_t n)`：通过索引访问字符串中的字符，带边界检查，越界会抛出异常。
   - `const char& at(size_t n) const`：同上，但用于常量字符串。
   - `char& front()`：返回字符串中的第一个字符。
   - `const char& front() const`：同上，但用于常量字符串。
   - `char& back()`：返回字符串中的最后一个字符。
   - `const char& back() const`：同上，但用于常量字符串。

4. **字符串长度**
   - `size_t length() const`：返回字符串长度，不含末尾的空字符。
   - `size_t size() const`：与 `length()` 等价。
   - `bool empty() const`：检查字符串是否为空。

5. **字符串修改**
   - `void clear()`：清空字符串。
   - `void push_back(char ch)`：在字符串末尾添加一个字符。
   - `void pop_back()`：移除字符串末尾的字符。
   - `std::string& append(const std::string& str)`：在字符串末尾添加一个字符串。
   - `std::string& append(size_t n, char c)`：在字符串末尾追加 n 个字符 c。
   - `std::string& insert(size_t pos, const std::string& str)`：在指定位置插入字符串。
   - `std::string& insert(size_t pos, size_t n, char c)`：在指定位置插入 n 个字符 c。
   - `std::string& erase(size_t pos = 0, size_t len = npos)`：删除字符串中的指定位置或指定范围的字符。
   - `std::string& replace(size_t pos, size_t len, const std::string& str)`：替换字符串中的部分内容。

6. **字符串比较**
   - `int compare(const std::string& str) const`：比较两个字符串。
   - `int compare(size_t pos1, size_t count1, const std::string& str) const`：比较子串。
   - `int compare(size_t pos1, size_t count1, const std::string& str, size_t pos2, size_t count2) const`：比较两个子串。
   - 还可以直接使用 `==`, `!=`, `<`, `>`, `<=`, `>=` 运算符进行比较。

7. **字符串查找**
   - `size_t find(const std::string& str, size_t pos = 0) const`：在字符串中查找子字符串。
   - `size_t rfind(const std::string& str, size_t pos = npos) const`：反向查找子字符串。
   - `size_t find_first_of(const std::string& str, size_t pos = 0) const`：查找第一个在指定字符串中的字符。
   - `size_t find_first_not_of(const std::string& str, size_t pos = 0) const`：查找第一个不在指定字符串中的字符。
   - `size_t find_last_of(const std::string& str, size_t pos = npos) const`：查找最后一个在指定字符串中的字符。
   - `size_t find_last_not_of(const std::string& str, size_t pos = npos) const`：查找最后一个不在指定字符串中的字符。

8. **字符串转换**
   - `const char* c_str() const`：返回指向字符串第一个字符的只读指针，指向的是 C 风格字符串。
   - `size_t copy(char* s, size_t n, size_t pos = 0) const`：将字符串中的字符复制到字符数组 `s` 中，最多复制 `n` 个字符，从位置 `pos` 开始。

9. **其他**
   - `std::string substr(size_t pos = 0, size_t len = npos) const`：返回子串。
   - 还可以使用迭代器遍历字符串。
   
   > [!Note]
   >
   > `std::string::substr` 是 C++ 标准库中的一个成员函数，用于从字符串中提取一个子字符串。这个函数接受两个参数：要提取子字符串的起始位置和子字符串的长度（可选）。如果不提供长度参数，则提取从起始位置到字符串末尾的所有字符。
   >
   > 以下是一些使用 `std::string::substr` 的例子：
   >
   > ### 示例 1：基本用法
   > ```cpp
   > #include <iostream>
   > #include <string>
   > 
   > int main() {
   >     std::string str = "Hello, World!";
   >     std::string subStr = str.substr(7, 5);  // 从索引7开始，提取5个字符
   >     std::cout << "Substring: " << subStr << std::endl;  // 输出: Substring: World
   >     return 0;
   > }
   > ```
   >
   > ### 示例 2：提取到字符串末尾
   > ```cpp
   > #include <iostream>
   > #include <string>
   > 
   > int main() {
   >     std::string str = "Hello, World!";
   >     std::string subStr = str.substr(7);  // 从索引7开始，提取到字符串末尾
   >     std::cout << "Substring: " << subStr << std::endl;  // 输出: Substring: World!
   >     return 0;
   > }
   > ```
   >
   > ### 示例 3：处理边界情况
   > ```cpp
   > #include <iostream>
   > #include <string>
   > 
   > int main() {
   >     std::string str = "Hello";
   >     try {
   >         std::string subStr = str.substr(2, 10);  // 尝试提取超过字符串长度的部分
   >     } catch (const std::out_of_range& e) {
   >         std::cerr << "Exception caught: " << e.what() << std::endl;  // 输出: Exception caught: basic_string::substr: __pos (which is 2) > this->size() (which is 5)
   >     }
   > 
   >     std::string subStrSafe = str.substr(2);  // 安全地提取到字符串末尾
   >     std::cout << "Safe Substring: " << subStrSafe << std::endl;  // 输出: Safe Substring: lo
   >     return 0;
   > }
   > ```
   >
   > ### 示例 4：结合其他字符串操作
   > ```cpp
   > #include <iostream>
   > #include <string>
   > 
   > int main() {
   >     std::string str = "Example String";
   >     std::string firstPart = str.substr(0, 6);  // 提取前6个字符
   >     std::string secondPart = str.substr(7);    // 从第7个字符开始提取到末尾
   >     std::string combined = firstPart + " " + secondPart.substr(0, 6);  // 再次提取子字符串并组合
   >     std::cout << "Combined String: " << combined << std::endl;  // 输出: Combined String: Example String
   >     return 0;
   > }
   > ```
   >
   > ### 注意事项
   > 1. `std::string::substr` 的起始位置从 0 开始计数。
   > 2. 如果提供的起始位置或长度超出了字符串的范围，会抛出 `std::out_of_range` 异常。
   > 3. 如果省略长度参数，则提取从起始位置到字符串末尾的所有字符。
   >
   > 这些例子展示了 `std::string::substr` 的基本用法和如何处理一些常见的边界情况。希望这些示例对你有所帮助！

### 与 `cstring` 的不同之处

1. **内存管理**
   - `std::string` 使用动态内存管理，会自动分配和释放内存，无需程序员手动管理。
   - `cstring` 使用静态内存管理，需要程序员自行管理内存分配和释放，容易出现内存泄漏等问题。

2. **编码方式**
   - `std::string` 支持 Unicode 编码，可以存储国际字符和其他特殊字符。
   - `cstring` 使用 ASCII 编码，限制了可存储的字符集。

3. **安全性**
   - `std::string` 提供了范围检查和自动内存管理，可以防止缓冲区溢出和内存泄漏等安全问题。
   - `cstring` 的函数不进行内存管理，需要程序员自行注意安全性问题。

4. **功能丰富性**
   - `std::string` 提供了丰富的成员函数和操作符，方便进行字符串的操作和处理。
   - `cstring` 提供的函数相对较少，主要基于字符数组进行操作。

5. **易用性**
   - `std::string` 的使用更加直观和方便，符合现代 C++ 的编程风格。
   - `cstring` 的使用相对繁琐，需要程序员自行管理内存和字符数组。

综上所述，`std::string` 是一个功能强大、安全易用的字符串类，适用于现代 C++ 编程中的字符串处理需求。而 `cstring` 则主要适用于与 C 代码交互或对性能要求较高的简单字符串操作场景。