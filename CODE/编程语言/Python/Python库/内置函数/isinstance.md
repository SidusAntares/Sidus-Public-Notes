`isinstance()` 是 Python 内置的一个**函数**，用于**检查某个对象是否是某个类（或元组中任意一个类）的实例**。

------

## 🧠 一、基本语法

```
isinstance(object, classinfo)
```

### 参数说明：

- **object**：要检查的对象，比如一个变量、一个数字、一个列表、一个自定义类的实例等。
- **classinfo**：可以是一个 **类（class）**，也可以是一个 **由类组成的元组（tuple）**，用来表示“多个可能的类型”。

### 返回值：

- 如果 `object` 是 `classinfo` 中某个类的实例（或子类的实例），返回 `True`
- 否则返回 `False`

------

## ✅ 二、常见用法示例

### 示例 1：检查一个对象是不是整数

```
x = 10
print(isinstance(x, int))  # 输出: True

y = 3.14
print(isinstance(y, int))  # 输出: False
```

------

### 示例 2：检查一个对象是不是字符串

```
s = "hello"
print(isinstance(s, str))  # 输出: True
```

------

### 示例 3：检查一个对象是不是列表

```
my_list = [1, 2, 3]
print(isinstance(my_list, list))  # 输出: True
```

------

### 示例 4：检查一个对象是不是某个类（或子类）的实例（面向对象编程常用）

假设有如下类定义：

```
class Animal:
    pass

class Dog(Animal):
    pass

d = Dog()
print(isinstance(d, Dog))     # True，d 是 Dog 类的实例
print(isinstance(d, Animal))  # True，d 也是 Animal 的子类实例
```

------

### 示例 5：检查对象是否是多个类型中的一个（使用元组）

你可以传入一个 **元组** 给 `classinfo`，用来检查对象是否是 **其中任意一种类型**。

```
value = 3.14
print(isinstance(value, (int, float)))  # True，因为 3.14 是 float
print(isinstance(value, (int, str)))    # False
```

这在需要同时兼容多种类型时非常有用，比如：

```
def print_length(x):
    if isinstance(x, (str, list, tuple)):
        print(len(x))
    else:
        print("Not a sequence type.")
```

------

## 🤖 三、在您提供的代码中看到的例子

在您之前贴出的代码中有这一行：

```
assert isinstance(unk_class, (int,))
```

它的意思是：

> **请确保变量 `unk_class` 是一个整数（int 类型），否则程序报错（assert 抛出异常）。**

- `unk_class` 应该是一个单一的值，比如 `19`，表示“未知类别的编号”。
- `(int,)` 是一个只包含 `int` 类型的元组，用来表示 “我们只接受 int 类型”。

> 💡 注意：`(int,)` 是一个**单元素元组**，逗号不能省略。如果写成 `(int)`，那只是一个把 `int` 放在括号里的表达式，不是元组！

类似地，你还会看到：

```
assert isinstance(max_seq_len, (int, tuple))
```

意思是：**`max_seq_len` 应该是一个整数 或 一个元组，二者之一都可以接受。**

------

## 📌 总结

| 用法                              | 说明                                  |
| --------------------------------- | ------------------------------------- |
| `isinstance(x, int)`              | 检查 x 是不是整数                     |
| `isinstance(x, (int, float))`     | 检查 x 是不是整数 或 浮点数           |
| `isinstance(x, str)`              | 检查 x 是不是字符串                   |
| `isinstance(x, list)`             | 检查 x 是不是列表                     |
| `isinstance(x, MyClass)`          | 检查 x 是不是某个自定义类的实例       |
| `isinstance(x, (ClassA, ClassB))` | 检查 x 是不是 ClassA 或 ClassB 的实例 |

🔍 **简单来说：`isinstance()` 就是用来在运行时判断一个变量“是什么类型”的，常用于类型检查、参数校验、条件分支等场景。**

------

## ✅ 为什么要用 `isinstance()` 而不是 `type() ==`？

虽然你也可以用 `type(x) == int` 来检查类型，但 `isinstance()` 更强大，因为它：

- 支持继承关系（如果 x 是子类的实例，也会返回 True）
- 支持检查多个类型（通过元组）
- 是 Python 推荐的标准做法

例如：

```
class A: pass
class B(A): pass

b = B()

print(type(b) == B)      # True
print(type(b) == A)      # False，因为 B 不等于 A
print(isinstance(b, B))  # True
print(isinstance(b, A))  # True，因为 B 是 A 的子类
```

所以，在大多数情况下，尤其是需要考虑继承时，推荐使用 `isinstance()`。