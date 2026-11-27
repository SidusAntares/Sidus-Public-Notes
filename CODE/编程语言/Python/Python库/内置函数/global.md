以下是一篇关于 Python 内置函数 [`globals()`](https://docs.python.org/3/library/functions.html#globals)用法的总结性 Markdown 笔记，适合用于学习、笔记整理或技术分享：

---

# 📘 Python `globals()`函数详解

## 🧩 一、什么是 `globals()`？

`globals()`是 Python 的一个**内置函数**，用于返回当前模块（即当前运行的 Python 脚本/文件）的**全局符号表（symbol table）**，它是一个**字典（dict）**，包含了当前模块中所有**全局变量、函数、类等对象的名字与它们的引用**。

---

## 📌 二、基本语法

```
globals()
```

### ➤ 返回值：

- •
    
    返回一个字典，表示当前模块的 **全局命名空间（global namespace）**。
    
- •
    
    字典的 **key 是变量/函数/类等的名字（字符串）**，
    
- •
    
    字典的 **value 是它们对应的实际对象（变量值、函数对象、类对象等）**。
    

---

## 🧪 三、简单示例

### ✅ 示例 1：查看当前全局变量

```
x = 10
y = "hello"

print(globals().keys())  # 查看所有全局名字
print(globals()['x'])    # 获取变量 x 的值：10
print(globals()['y'])    # 获取变量 y 的值：'hello'
```

### 输出可能类似：

```
dict_keys(['__name__', '__doc__', ..., 'x', 'y'])
10
hello
```

> 注意：`globals()`返回的字典中包含许多 Python 内置的全局变量（如 `__name__`、`__file__`等），以及你自己定义的变量。

---

## 🎯 四、`globals()`的常见用途

### 1. ✅ 动态获取全局变量（通过字符串名字）

当你只知道变量名（字符串形式），但想获取它的值时，可以用 `globals()[变量名字符串]`。

```
var_name = "x"
value = globals()[var_name]  # 相当于直接访问 x
print(value)  # 输出 10
```

---

### 2. ✅ 动态获取函数 / 类

如果你定义了一个函数或类，也可以通过 `globals()`按名字获取它：

```
def my_func():
    return "Hello from my_func"

class MyClass:
    pass

# 通过字符串名字获取函数和类
func = globals()["my_func"]
cls = globals()["MyClass"]

print(func())      # 输出: Hello from my_func
print(cls)         # 输出: <class '__main__.MyClass'>
```

---

### 3. ✅ 动态创建或调用对象（高级用法，如插件系统、工厂模式）

结合字符串和 `globals()`，可以实现根据配置或输入动态加载类、函数，常用于：

- •
    
    框架设计（如根据配置加载模型类）
    
- •
    
    插件系统
    
- •
    
    实验管理 / 可配置训练流程
    
- •
    
    动态任务分发
    

---

## 🛠️ 五、实际应用场景举例

### ✅ 场景 1：根据字符串选择类并实例化

```
class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")

animal_type = "Dog"  # 可以是配置项或用户输入

# 动态获取类
animal_class = globals().get(animal_type)

if animal_class:
    pet = animal_class()
    pet.speak()
else:
    print(f"未知的动物类型: {animal_type}")
```

### 输出：

```
Woof!
```

---

### ✅ 场景 2：在函数内查看或修改全局变量

```
counter = 0

def increment_counter():
    global counter
    counter += 1
    print("当前计数器：", counter)

def debug_globals():
    print("全局变量中的 counter:", globals()['counter'])

increment_counter()
debug_globals()
```

### 输出：

```
当前计数器： 1
全局变量中的 counter: 1
```

> 注意：虽然可以通过 `globals()['counter']`访问，但通常更推荐使用 `global`关键字或直接操作变量，这样更清晰、更安全。

---

## ⚠️ 六、注意事项 & 最佳实践

### ❗ 1. 不要滥用 `globals()`—— 降低可读性

- •
    
    使用 `globals()["xxx"]`虽然灵活，但会让代码难以理解和维护。
    
- •
    
    尽量使用 **明确的变量名、字典映射、或类注册机制**​ 代替动态字符串查找。
    

✅ **推荐替代方案：使用显式字典做映射**

```
# 更清晰、更安全
models = {
    "ResNet": ResNet,
    "VGG": VGG,
}

model_name = "ResNet"
model_class = models[model_name]  # 而不是 globals()[model_name]
```

---

### ❗ 2. 可能引发 `KeyError`—— 名字不存在时

如果 `globals()[key]`中的 `key`并不存在，会抛出异常：

```
value = globals()["NonExistentName"]  # KeyError
```

✅ 安全做法：使用 `.get()`

```
value = globals().get("NonExistentName", None)
if value is None:
    print("未找到该名称的全局对象")
```

---

### ❗ 3. 安全性问题 —— 尤其当字符串来自用户输入时

- •
    
    **不要使用 `globals()[user_input]`直接执行或获取对象，如果 `user_input`是外部可控的字符串！**
    
- •
    
    这可能导致任意代码执行或敏感信息泄露，属于安全漏洞。
    

🔐 **推荐做法：使用白名单机制，如预先定义好的字典，只允许特定 key 被使用。**

---

## 🧠 七、`globals()`vs `locals()`

|函数|作用|作用域|
|---|---|---|
|`globals()`|返回当前模块的 **全局符号表（字典）**​|当前模块（全局）|
|`locals()`|返回当前局部作用域的符号表（通常是函数内）|函数内部（局部）|

> ⚠️ 注意：在函数内部调用 `locals()`通常是只读的，修改它不一定影响实际变量。

---

## 📚 八、小结：`globals()`核心要点

|项目|说明|
|---|---|
|**作用**​|返回当前模块的 **全局变量、函数、类等组成的字典**​|
|**语法**​|`globals()`|
|**返回值**​|一个字典，key 是变量/函数/类名（字符串），value 是对应的对象|
|**常见用途**​|动态获取变量/函数/类、实现插件或工厂模式、实验配置管理等|
|**优点**​|灵活，可实现动态行为和运行时反射|
|**缺点**​|可读性差、容易出错、可能不安全，需谨慎使用|
|**替代方案**​|推荐使用显式字典映射（如 `{"ClassA": ClassA}`），更安全、更清晰|
|**类似函数**​|`locals()`：返回当前函数/代码块的局部符号表|

---

## ✅ 推荐使用场景

- •
    
    框架开发中根据字符串动态加载类或函数（如模型工厂、插件系统）
    
- •
    
    实验配置中根据名称选择数据集、模型、损失函数等
    
- •
    
    调试时查看当前全局变量状态
    
- •
    
    高级 Python 编程与元编程（metaprogramming）
    

---

## ❌ 不推荐使用场景

- •
    
    普通业务代码中为了省事用字符串动态取变量（可读性差）
    
- •
    
    直接通过用户输入的字符串去 `globals()[input()]`获取对象（有安全风险）
    
- •
    
    过度依赖动态特性导致代码难以维护
    

---

## 🧩 九、完整代码示例

```
# 定义一些全局对象
x = 42
y = "hello world"

def say_hello():
    print("Hello from say_hello!")

class Example:
    def __init__(self):
        print("Example 类被实例化")

# 通过 globals() 动态获取
print(globals().keys())

var_name = "x"
print("x 的值是:", globals()[var_name])

func_name = "say_hello"
globals()[func_name]()  # 调用函数

class_name = "Example"
example_cls = globals()[class_name]
obj = example_cls()  # 创建类的实例
```

---

## 📌 总结一句话

> `globals()`返回当前模块全局作用域内的所有变量、函数、类等组成的字典，可以通过字符串名字动态访问它们，但应谨慎使用，优先考虑更清晰、更安全的替代方案（如显式字典映射）。
