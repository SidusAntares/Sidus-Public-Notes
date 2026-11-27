`.format` 是 Python 中用于格式化字符串的方法，通过 `{}` 占位符将变量、表达式或其他值插入字符串中，支持位置参数、关键字参数、对象属性访问等灵活方式。以下是其核心语法和用法：

**1. 基本语法**

```
"字符串{占位符}".format(参数)
```

- **`{}`** 是占位符，用于标记需要替换的位置。
- **`format()`** 方法将参数按顺序或指定方式填充到占位符中。

**2. 核心用法**

**(1) 位置参数（按顺序填充）**

```
print("{} {}".format("Hello", "World"))  # 输出: Hello World
print("{1} {0}".format("World", "Hello"))  # 指定位置，输出: Hello World
```

**(2) 关键字参数（按名称填充）**

```
print("{greeting} {target}".format(greeting="Hello", target="World"))  
# 输出: Hello World
```

**(3) 对象属性访问**

```
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 25)
print("{name} is {age} years old.".format(name=p.name, age=p.age))  
# 输出: Alice is 25 years old.
```

**3. 高级格式化选项**

**(1) 数字格式化**

- 保留小数位数：{:.2f}（保留 2 位小数）

  ```
  print("{:.2f}".format(3.14159))  # 输出: 3.14
  ```

- 千位分隔符：{:,}

  ```
  print("{:,}".format(1000000))  # 输出: 1,000,000
  ```

- 科学计数法：{:.2e}

  ```
  print("{:.2e}".format(12345.6789))  # 输出: 1.23e+04
  ```

**(2) 对齐与填充**

- 左对齐：{:<宽度}

  ```
  print("{:<10}".format("left"))  # 输出: left      
  ```

- 右对齐：{:>宽度}

  ```
  print("{:>10}".format("right"))  # 输出:      right
  ```

- 居中对齐：{:^宽度}

  ```
  print("{:^10}".format("center"))  # 输出:   center  
  ```

- 填充字符：{:*<宽度}（左对齐，用 * 填充）

  ```
  print("{:*<10}".format("left"))  # 输出: left******
  ```

**4. 混合使用**

可以同时使用位置参数、关键字参数和属性访问：

```
data = {"name": "Alice", "age": 25}
print("Name: {0[name]}, Age: {1[age]}, City: {city}".format(data, data, city="New York"))
# 输出: Name: Alice, Age: 25, City: New York
```

**5. 注意事项**

- **参数顺序**：位置参数必须按顺序传递，关键字参数需在位置参数之后。
- **`*args` 解包**：可用 `*` 解包列表/元组，`**` 解包字典（需键名与占位符一致）。
- **Python 3.6+ 替代方案**：更推荐使用 **f-string**（如 `f"Name: {p.name}"`），语法更简洁。