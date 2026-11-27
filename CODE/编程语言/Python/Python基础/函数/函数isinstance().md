`isinstance()` 是 Python 中的一个内置函数，用于检查一个对象是否是一个已知的类型，或者是该类型的子类的一个实例。这个函数非常有用，因为它允许你在运行时动态地检查对象的类型，从而可以根据对象的类型来执行不同的操作。

### 语法

```python
isinstance(object, classinfo)
```

- `object`：要检查的对象。
- `classinfo`：可以是单个类型，也可以是包含多个类型的元组。如果是元组，那么只要`object`是元组中任何一个类型的实例，`isinstance()`就会返回`True`。

### 返回值

- 如果`object`是`classinfo`的类型或者是`classinfo`的类型的子类的一个实例，则返回`True`。
- 否则，返回`False`。

### 示例

```python
# 检查一个对象是否是整数
num = 42
print(isinstance(num, int))  # 输出: True

# 检查一个对象是否是列表或元组
seq = [1, 2, 3]
print(isinstance(seq, (list, tuple)))  # 输出: True

# 检查一个对象是否是自定义类的实例
class MyClass:
    pass

obj = MyClass()
print(isinstance(obj, MyClass))  # 输出: True

# 检查一个对象是否不是某个类型（通过逻辑非操作）
print(not isinstance(num, str))  # 输出: True，因为num不是字符串
```

### 注意事项

- `isinstance()` 检查的是对象的实际类型，而不是它表现出来的类型（例如，通过`__class__`属性动态修改的类型）。
- 对于自定义类，`isinstance()` 也会检查类的继承关系。如果`classinfo`是一个类的子类（或孙类，以此类推），并且`object`是该子类（或孙类）的一个实例，那么`isinstance()` 将返回`True`。
- `isinstance()` 是鸭子类型（duck typing）的一个例外，因为鸭子类型通常关注的是对象的行为，而不是它的类型。然而，在某些情况下，检查类型可能是必要的或有用的。

`isinstance()` 是编写灵活和可维护代码的重要工具，因为它允许你编写能够处理多种类型输入的函数和方法。