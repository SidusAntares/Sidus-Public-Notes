下面这版按**代码结果题**来复习。默认都是 **Python 3**。

最先记住一个总规则：

> 看代码输出题，不要凭感觉读，要先判断：  
> **对象是什么类型 → 操作是否原地修改 → 表达式返回什么 → print 显示的是值还是对象表示。**

---

# 0. 先回答你举的 `b'\x56\xAB5'`

```python
x = b'\x56\xAB5'
print(x)
print(len(x))
print(x[0], x[1], x[2])
print(list(x))
```

输出：

```text
b'V\xab5'
3
86 171 53
[86, 171, 53]
```

解释：

```python
b'\x56\xAB5'
```

是一个 **bytes 字节串**，里面有 3 个字节：

|写法|十六进制|十进制|是否可打印 ASCII|显示|
|---|--:|--:|---|---|
|`\x56`|`0x56`|`86`|是|`V`|
|`\xAB`|`0xAB`|`171`|否，不属于 ASCII 可打印字符|`\xab`|
|`5`|`0x35`|`53`|是|`5`|

所以它的规范显示形式是：

```python
b'V\xab5'
```

不是 5 个字符，而是 **3 个字节**。PPT 里明确讲过：`bytes` 是不可变字节序列，每个字节范围是 `0x00` 到 `0xff`，对 `bytes` 下标索引返回整数，切片返回新的 `bytes`。

---

# 1. `bytes` / `str` / 编码解码：最容易考输出

## 1.1 `bytes` 的显示规则

### 例 1

```python
x = b'\x41\x42\x43'
print(x)
```

输出：

```text
b'ABC'
```

因为：

```text
0x41 = A
0x42 = B
0x43 = C
```

可打印 ASCII 会直接显示成字符。

---

### 例 2

```python
x = b'\x41\x00\xff'
print(x)
print(len(x))
print(list(x))
```

输出：

```text
b'A\x00\xff'
3
[65, 0, 255]
```

判断：

- `\x41` 是 `A`
    
- `\x00` 不可打印，显示为 `\x00`
    
- `\xff` 超出 ASCII，显示为 `\xff`
    

---

## 1.2 `bytes` 下标和切片

```python
x = b'ABC'
print(x[0])
print(x[1:])
```

输出：

```text
65
b'BC'
```

重点：

> `bytes[i]` 返回 **整数**，不是长度为 1 的 bytes。  
> `bytes[i:j]` 返回 **bytes**。

再看：

```python
x = b'\x56\xAB5'
print(x[0])
print(x[:1])
```

输出：

```text
86
b'V'
```

---

## 1.3 `str` 和 `bytes` 不能直接混用

```python
print('abc' + b'def')
```

报错：

```text
TypeError
```

因为 `'abc'` 是 `str`，`b'def'` 是 `bytes`。

正确：

```python
print('abc'.encode() + b'def')
```

输出：

```text
b'abcdef'
```

或者：

```python
print('abc' + b'def'.decode())
```

输出：

```text
abcdef
```

PPT 中把编码定义为 `str -> bytes`，解码定义为 `bytes -> str`；`str.encode()` 是常用编码方法，`bytes.decode()` 是解码方法。

---

## 1.4 中文编码题

```python
s = '中'
b = s.encode('utf-8')
print(b)
print(len(b))
print(list(b))
```

输出：

```text
b'\xe4\xb8\xad'
3
[228, 184, 173]
```

因为 UTF-8 中常用汉字一般占 3 个字节。

---

## 1.5 `b'\u4e2d'` 不是中文

```python
x = b'\u4e2d'
print(x)
print(len(x))
```

输出：

```text
b'\\u4e2d'
6
```

解释：

在 `bytes` 里，`\u` 不按 Unicode 转义处理，而是当作普通字符序列。PPT 也强调：不能用 `\u` 或 `\U` 创建 `bytes` 中的 Unicode 字符，这样的 `\u`、`\U` 只会按字面意义处理。

对比：

```python
x = '\u4e2d'
print(x)
print(len(x))
```

输出：

```text
中
1
```

---

## 1.6 `bytes` 和 `bytearray`

```python
x = b'abc'
x[0] = 65
```

报错：

```text
TypeError
```

因为 `bytes` 不可变。

```python
x = bytearray(b'abc')
x[0] = 65
print(x)
```

输出：

```text
bytearray(b'Abc')
```

因为 `bytearray` 可变。

---

# 2. 列表、元组、字典、集合：结果题核心

## 2.1 `append` 返回 `None`

```python
a = [1, 2]
b = a.append(3)
print(a)
print(b)
```

输出：

```text
[1, 2, 3]
None
```

凡是这种原地修改方法，大多返回 `None`：

```python
append()
extend()
insert()
sort()
reverse()
clear()
remove()
```

---

## 2.2 `append` vs `extend`

```python
a = [1, 2]
a.append([3, 4])
print(a)
```

输出：

```text
[1, 2, [3, 4]]
```

```python
a = [1, 2]
a.extend([3, 4])
print(a)
```

输出：

```text
[1, 2, 3, 4]
```

口诀：

> `append`：整体塞进去。  
> `extend`：拆开逐个加进去。

---

## 2.3 `sort()` vs `sorted()`

```python
a = [3, 1, 2]
b = a.sort()
print(a)
print(b)
```

输出：

```text
[1, 2, 3]
None
```

```python
a = [3, 1, 2]
b = sorted(a)
print(a)
print(b)
```

输出：

```text
[3, 1, 2]
[1, 2, 3]
```

口诀：

> `list.sort()` 改原列表，返回 `None`。  
> `sorted()` 不改原对象，返回新列表。

---

## 2.4 切片赋值会改变列表长度

```python
a = [1, 2, 3, 4]
a[1:3] = [9, 9, 9]
print(a)
```

输出：

```text
[1, 9, 9, 9, 4]
```

原来的 `[2, 3]` 被替换成 `[9, 9, 9]`。

---

## 2.5 循环删除列表元素容易跳过

```python
a = [1, 1, 2, 1]
for x in a:
    if x == 1:
        a.remove(x)
print(a)
```

输出：

```text
[2, 1]
```

原因：遍历时列表长度变了，索引推进会跳过元素。PPT 里也专门强调过，遍历列表时同时改变列表长度有风险。

正确写法：

```python
a = [1, 1, 2, 1]
a = [x for x in a if x != 1]
print(a)
```

输出：

```text
[2]
```

---

## 2.6 浅拷贝：外层新，内层共享

```python
a = [[1, 2], [3, 4]]
b = a.copy()
b[0][0] = 99
print(a)
print(b)
```

输出：

```text
[[99, 2], [3, 4]]
[[99, 2], [3, 4]]
```

因为 `copy()` 是浅拷贝：

- 外层列表复制了；
    
- 内层列表还是同一个对象。
    

---

## 2.7 元组不可变，但元组里的列表可变

```python
t = ([1, 2], 3)
t[0].append(99)
print(t)
```

输出：

```text
([1, 2, 99], 3)
```

但是：

```python
t[1] = 4
```

报错：

```text
TypeError
```

原因：

> 元组不能改“元素引用”，但如果元素本身是可变对象，可以改那个对象内部。

---

## 2.8 字典：重复键覆盖

```python
d = {'a': 1, 'a': 2}
print(d)
```

输出：

```text
{'a': 2}
```

同一个键只能保留一个值，后面的覆盖前面的。

---

## 2.9 字典的 `in` 判断的是键

```python
d = {'a': 1, 'b': 2}
print('a' in d)
print(1 in d)
```

输出：

```text
True
False
```

不是判断 value。

---

## 2.10 集合自动去重，但不要依赖输出顺序

```python
s = {1, 2, 2, 3}
print(s)
```

可能显示：

```text
{1, 2, 3}
```

核心是去重，不要把集合顺序当成考点，集合本质无序。

---

# 3. 条件表达式：`and/or` 输出题很常见

## 3.1 `and/or` 不一定返回布尔值

```python
print(0 and 5)
print(3 and 5)
print(0 or 5)
print(3 or 5)
```

输出：

```text
0
5
5
3
```

规则：

```text
x and y:
    x 假 -> 返回 x
    x 真 -> 返回 y

x or y:
    x 真 -> 返回 x
    x 假 -> 返回 y
```

---

## 3.2 空对象为假

```python
print(bool([]))
print(bool({}))
print(bool(''))
print(bool(0))
print(bool(None))
print(bool([0]))
```

输出：

```text
False
False
False
False
False
True
```

注意 `[0]` 非空，所以为真。

---

## 3.3 `is` vs `==`

```python
a = [1, 2]
b = [1, 2]
print(a == b)
print(a is b)
```

输出：

```text
True
False
```

解释：

- `==` 比较值是否相等；
    
- `is` 比较是否是同一个对象。
    

---

# 4. 函数：代码结果题最高频

PPT 明确说，Python 函数参数是通过引用传递，形参和实参指向同一个对象；如果传入可变对象并在函数内部原地修改，外部对象会受影响。PPT 还强调可变默认参数会导致多次调用共享同一对象。

## 4.1 重新赋值不影响外部

```python
def f(x):
    x = 100

a = 1
f(a)
print(a)
```

输出：

```text
1
```

因为 `x = 100` 是让局部变量 `x` 重新绑定，不是修改 `a` 指向的整数对象。

---

## 4.2 原地修改会影响外部

```python
def f(x):
    x.append(100)

a = [1, 2]
f(a)
print(a)
```

输出：

```text
[1, 2, 100]
```

因为 `x` 和 `a` 指向同一个列表对象。

---

## 4.3 重新绑定列表不影响外部

```python
def f(x):
    x = [100]

a = [1, 2]
f(a)
print(a)
```

输出：

```text
[1, 2]
```

因为 `x = [100]` 是让 `x` 指向新列表，不改原列表。

---

## 4.4 `+=` 对可变对象通常是原地修改

```python
def f(x):
    x += [3]

a = [1, 2]
f(a)
print(a)
```

输出：

```text
[1, 2, 3]
```

因为列表的 `+=` 类似 `extend`，原地修改。

但是：

```python
def f(x):
    x += (3,)

a = (1, 2)
f(a)
print(a)
```

输出：

```text
(1, 2)
```

因为元组不可变，`x += (3,)` 实际产生新元组并让局部变量 `x` 重新绑定。

---

## 4.5 默认参数陷阱

```python
def f(x, a=[]):
    a.append(x)
    return a

print(f(1))
print(f(2))
print(f(3, []))
print(f(4))
```

输出：

```text
[1]
[1, 2]
[3]
[1, 2, 4]
```

解释：

- 默认列表 `a=[]` 只在函数定义时创建一次；
    
- `f(1)`、`f(2)`、`f(4)` 共用同一个默认列表；
    
- `f(3, [])` 传了新列表，不用默认列表。
    

正确写法：

```python
def f(x, a=None):
    if a is None:
        a = []
    a.append(x)
    return a
```

---

## 4.6 没有 `return` 就返回 `None`

```python
def f():
    print('A')

x = f()
print(x)
```

输出：

```text
A
None
```

---

## 4.7 `return` 后面的语句不执行

```python
def f():
    return 1
    print('A')

print(f())
```

输出：

```text
1
```

---

## 4.8 `*args` 和 `**kwargs`

```python
def f(*args, **kwargs):
    print(args)
    print(kwargs)

f(1, 2, a=3, b=4)
```

输出：

```text
(1, 2)
{'a': 3, 'b': 4}
```

口诀：

> `*args` 收多余位置参数，形成元组。  
> `**kwargs` 收多余关键字参数，形成字典。

---

## 4.9 参数解包

```python
def f(a, b, c):
    print(a, b, c)

x = [1, 2, 3]
f(*x)
```

输出：

```text
1 2 3
```

```python
def f(a, b):
    print(a, b)

d = {'a': 1, 'b': 2}
f(**d)
```

输出：

```text
1 2
```

如果写：

```python
f(*d)
```

输出：

```text
a b
```

因为字典直接迭代的是键。

---

## 4.10 局部变量遮蔽全局变量

```python
x = 10

def f():
    x = 20
    print(x)

f()
print(x)
```

输出：

```text
20
10
```

---

## 4.11 函数内先读后赋值会报错

```python
x = 10

def f():
    print(x)
    x = 20

f()
```

报错：

```text
UnboundLocalError
```

原因：函数内有 `x = 20`，Python 把 `x` 视为局部变量；但 `print(x)` 时局部变量还没赋值。

---

## 4.12 使用 `global`

```python
x = 10

def f():
    global x
    x = 20

f()
print(x)
```

输出：

```text
20
```

---

## 4.13 闭包和 `nonlocal`

```python
def outer():
    x = 1
    def inner():
        return x
    return inner

f = outer()
print(f())
```

输出：

```text
1
```

再看：

```python
def outer():
    x = 1
    def inner():
        x = x + 1
        return x
    return inner

f = outer()
print(f())
```

报错：

```text
UnboundLocalError
```

因为 `x = x + 1` 让 `x` 被视为 `inner` 的局部变量，但右边读取时还未赋值。

正确：

```python
def outer():
    x = 1
    def inner():
        nonlocal x
        x = x + 1
        return x
    return inner

f = outer()
print(f())
print(f())
```

输出：

```text
2
3
```

---

# 5. 迭代器、生成器：输出题高危

PPT 明确：可迭代对象实现 `__iter__()`，迭代器实现 `__next__()`；`next()` 到末尾会抛出 `StopIteration`；`for` 循环内部就是调用迭代器的 `__next__()`，并通过捕获 `StopIteration` 结束。

## 5.1 `iter` / `next`

```python
a = [1, 2, 3]
it = iter(a)

print(next(it))
print(next(it))
print(list(it))
```

输出：

```text
1
2
[3]
```

因为迭代器有状态，前两个元素已经被消耗。

---

## 5.2 列表可反复遍历，迭代器会被消耗

```python
a = [1, 2]
print(list(a))
print(list(a))
```

输出：

```text
[1, 2]
[1, 2]
```

```python
it = iter([1, 2])
print(list(it))
print(list(it))
```

输出：

```text
[1, 2]
[]
```

---

## 5.3 `zip/map/filter` 是一次性迭代器

```python
z = zip([1, 2], [3, 4])
print(list(z))
print(list(z))
```

输出：

```text
[(1, 3), (2, 4)]
[]
```

PPT 里也强调：`map()`、`zip()`、`filter()` 的返回值既是可迭代对象，又是自己的迭代器，只维持一个迭代状态。

---

## 5.4 生成器函数调用时不执行函数体

```python
def g():
    print('A')
    yield 1
    print('B')
    yield 2

x = g()
print('C')
print(next(x))
print(next(x))
```

输出：

```text
C
A
1
B
2
```

注意：

```python
x = g()
```

不会打印 `A`，因为生成器函数调用后只是返回生成器对象。

---

## 5.5 `yield` 暂停并保存状态

```python
def g():
    yield 1
    yield 2

x = g()
print(next(x))
print(next(x))
print(next(x))
```

输出：

```text
1
2
StopIteration
```

第三次严格来说不是输出，而是抛异常。

---

## 5.6 生成器表达式 vs 列表推导式

```python
a = [x * x for x in range(3)]
b = (x * x for x in range(3))

print(a)
print(b)
print(list(b))
print(list(b))
```

输出大致：

```text
[0, 1, 4]
<generator object ...>
[0, 1, 4]
[]
```

核心：

- `[]` 是列表推导式，立即生成列表；
    
- `()` 是生成器表达式，惰性生成；
    
- 生成器会被消耗。
    

---

# 6. 面向对象：类属性、实例属性、方法绑定

## 6.1 类属性和实例属性

```python
class A:
    x = 1

a = A()
b = A()

a.x = 2

print(A.x)
print(a.x)
print(b.x)
```

输出：

```text
1
2
1
```

解释：

```python
a.x = 2
```

不是改类属性，而是给 `a` 创建了一个实例属性 `x`。

---

## 6.2 通过类名改类属性

```python
class A:
    x = 1

a = A()
b = A()

A.x = 2

print(a.x)
print(b.x)
```

输出：

```text
2
2
```

因为 `a`、`b` 本身没有实例属性 `x`，所以查到类属性。

---

## 6.3 可变类属性共享

```python
class A:
    nums = []

a = A()
b = A()

a.nums.append(1)
print(b.nums)
```

输出：

```text
[1]
```

因为 `nums` 是类属性，所有实例共享。

如果：

```python
a.nums = [2]
print(A.nums)
print(a.nums)
print(b.nums)
```

输出：

```text
[1]
[2]
[1]
```

因为 `a.nums = [2]` 创建了实例属性。

---

## 6.4 `self` 自动传入

```python
class A:
    def f(self):
        print(self)

a = A()
a.f()
```

等价于：

```python
A.f(a)
```

所以：

```python
class A:
    def f(self, x):
        print(x)

a = A()
a.f(10)
```

输出：

```text
10
```

而：

```python
A.f(10)
```

报错，因为缺少 `x`，且 `10` 被当成了 `self`。

---

## 6.5 实例方法、静态方法、类方法

PPT 对三种方法的总结是：实例方法自动传入实例对象 `self`，静态方法不自动传入实例对象，类方法自动传入类对象 `cls`。

```python
class A:
    x = 1

    def f(self):
        print('self', self.x)

    @staticmethod
    def g():
        print('static')

    @classmethod
    def h(cls):
        print('cls', cls.x)

a = A()
a.f()
a.g()
a.h()
```

输出：

```text
self 1
static
cls 1
```

---

## 6.6 `@property`：访问时不加括号

```python
class A:
    @property
    def x(self):
        return 100

a = A()
print(a.x)
print(a.x())
```

输出：

```text
100
TypeError
```

第二个报错，因为 `a.x` 已经是属性值 `100`，不是方法。

PPT 里强调 `@property` 会把方法转换为实例属性，访问时不能加括号。

---

## 6.7 `__str__` 和 `__repr__`

```python
class A:
    def __str__(self):
        return 'STR'

a = A()
print(a)
```

输出：

```text
STR
```

但在交互式环境直接输入 `a`，未必显示 `STR`，因为直接显示更依赖 `__repr__`。

```python
class A:
    def __repr__(self):
        return 'REPR'

a = A()
print(a)
```

输出：

```text
REPR
```

因为如果没有 `__str__`，`print` 会退而使用 `__repr__`。

---

## 6.8 运算符重载

```python
class A:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        return self.x + other.x

a = A(1)
b = A(2)
print(a + b)
```

输出：

```text
3
```

因为 `a + b` 等价于：

```python
a.__add__(b)
```

---

# 7. 异常：输出题看控制流

## 7.1 `try` 中异常后，后续语句不执行

```python
try:
    print('A')
    1 / 0
    print('B')
except ZeroDivisionError:
    print('C')

print('D')
```

输出：

```text
A
C
D
```

`print('B')` 不执行。PPT 例子也强调：`try` 代码块中异常语句之后的语句不会执行；异常被捕获后，程序继续执行后面的语句。

---

## 7.2 多个 `except` 从上到下匹配

```python
try:
    int('abc')
except Exception:
    print('A')
except ValueError:
    print('B')
```

输出：

```text
A
```

因为 `ValueError` 是 `Exception` 的子类，先被 `Exception` 捕获，后面的 `ValueError` 没机会。

正确顺序：

```python
try:
    int('abc')
except ValueError:
    print('B')
except Exception:
    print('A')
```

输出：

```text
B
```

---

## 7.3 `else`：没有异常才执行

```python
try:
    print('A')
except:
    print('B')
else:
    print('C')
finally:
    print('D')
```

输出：

```text
A
C
D
```

---

## 7.4 `finally` 一定执行

```python
try:
    print('A')
    1 / 0
except ZeroDivisionError:
    print('B')
finally:
    print('C')
```

输出：

```text
A
B
C
```

---

## 7.5 `finally` 中的 `return` 会覆盖前面的 `return`

```python
def f():
    try:
        return 1
    finally:
        return 2

print(f())
```

输出：

```text
2
```

这个很阴，记住即可。

---

# 8. 模块：常考 `__name__`

## 8.1 文件直接运行 vs 被导入

假设 `a.py`：

```python
print(__name__)
```

直接运行：

```text
__main__
```

如果在 `b.py` 中：

```python
import a
```

则 `a.py` 输出：

```text
a
```

PPT 明确说：模块被导入时，`__name__` 是模块名；源文件被直接运行时，`__name__` 是 `'__main__'`。

---

## 8.2 入口判断

```python
def main():
    print('main')

if __name__ == '__main__':
    main()
```

直接运行该文件：

```text
main
```

被其他文件导入：

```text
无输出
```

---

# 9. 装饰器：输出题常考执行顺序

PPT 明确说：

```python
@decorator
def func():
    pass
```

等价于：

```python
def func():
    pass
func = decorator(func)
```

也就是说，装饰器在函数定义阶段执行。

## 9.1 简单装饰器

```python
def deco(f):
    print('A')
    return f

@deco
def func():
    print('B')

print('C')
func()
```

输出：

```text
A
C
B
```

原因：

- 定义 `func` 时执行 `deco(func)`，先打印 `A`；
    
- 后面执行 `print('C')`；
    
- 调用 `func()` 才打印 `B`。
    

---

## 9.2 包装函数

```python
def deco(f):
    def wrapper():
        print('A')
        f()
        print('B')
    return wrapper

@deco
def func():
    print('C')

func()
```

输出：

```text
A
C
B
```

因为 `func` 已经被替换成 `wrapper`。

---

# 10. 一页速查：看到题目先这样判断

## 10.1 遇到 `bytes`

看：

1. 每个字节是否在 `0x00 ~ 0xff`
    
2. 可打印 ASCII 显示成字符
    
3. 不可打印或非 ASCII 显示成 `\xhh`
    
4. 下标返回整数
    
5. 切片返回 `bytes`
    

典型：

```python
b'\x56\xAB5'
```

等价理解：

```text
[0x56, 0xAB, 0x35]
[86, 171, 53]
b'V\xab5'
```

---

## 10.2 遇到列表方法

看它是不是原地修改：

```python
a.append(x)
a.sort()
a.reverse()
a.extend(x)
a.remove(x)
```

这些通常返回：

```text
None
```

---

## 10.3 遇到函数传参

看函数里面是：

```python
x = ...
```

还是：

```python
x.append(...)
x[0] = ...
x += ...
```

口诀：

> 重新赋值：通常不影响外部。  
> 原地修改：可变对象会影响外部。

---

## 10.4 遇到默认参数

看到：

```python
def f(a=[]):
```

直接警觉：

> 多次调用共享同一个列表。

---

## 10.5 遇到迭代器

看到：

```python
iter()
next()
zip()
map()
filter()
生成器表达式
yield
```

直接警觉：

> 它们会被消耗，第二次可能为空。

---

## 10.6 遇到类属性

看到：

```python
class A:
    x = []
```

直接警觉：

> 类属性被实例共享。

看到：

```python
a.x = ...
```

直接判断：

> 创建或修改实例属性，不一定改类属性。

---

## 10.7 遇到异常

看：

1. `try` 中哪一行先出错；
    
2. 出错后 `try` 剩下语句不执行；
    
3. 匹配哪个 `except`；
    
4. `else` 是否执行；
    
5. `finally` 一定执行。
    

---

# 11. 考前最该背的 15 个输出题

## 题 1

```python
x = b'\x56\xAB5'
print(x, len(x), x[1])
```

输出：

```text
b'V\xab5' 3 171
```

---

## 题 2

```python
print(b'abc'[0])
print(b'abc'[:1])
```

输出：

```text
97
b'a'
```

---

## 题 3

```python
print('中'.encode('utf-8'))
print(len('中'.encode('utf-8')))
```

输出：

```text
b'\xe4\xb8\xad'
3
```

---

## 题 4

```python
a = [1, 2]
print(a.append(3))
print(a)
```

输出：

```text
None
[1, 2, 3]
```

---

## 题 5

```python
a = [3, 1, 2]
b = a.sort()
print(a)
print(b)
```

输出：

```text
[1, 2, 3]
None
```

---

## 题 6

```python
def f(x):
    x = [100]

a = [1, 2]
f(a)
print(a)
```

输出：

```text
[1, 2]
```

---

## 题 7

```python
def f(x):
    x.append(100)

a = [1, 2]
f(a)
print(a)
```

输出：

```text
[1, 2, 100]
```

---

## 题 8

```python
def f(x, a=[]):
    a.append(x)
    return a

print(f(1))
print(f(2))
print(f(3, []))
print(f(4))
```

输出：

```text
[1]
[1, 2]
[3]
[1, 2, 4]
```

---

## 题 9

```python
x = 10

def f():
    x = 20

f()
print(x)
```

输出：

```text
10
```

---

## 题 10

```python
x = 10

def f():
    print(x)
    x = 20

f()
```

结果：

```text
UnboundLocalError
```

---

## 题 11

```python
it = iter([1, 2, 3])
print(next(it))
print(list(it))
```

输出：

```text
1
[2, 3]
```

---

## 题 12

```python
z = zip([1, 2], [3, 4])
print(list(z))
print(list(z))
```

输出：

```text
[(1, 3), (2, 4)]
[]
```

---

## 题 13

```python
def g():
    print('A')
    yield 1
    print('B')
    yield 2

x = g()
print('C')
print(next(x))
print(next(x))
```

输出：

```text
C
A
1
B
2
```

---

## 题 14

```python
class A:
    x = 1

a = A()
b = A()
a.x = 2
print(A.x, a.x, b.x)
```

输出：

```text
1 2 1
```

---

## 题 15

```python
try:
    print('A')
    1 / 0
    print('B')
except ZeroDivisionError:
    print('C')
finally:
    print('D')
```

输出：

```text
A
C
D
```

---

最后两小时按这个顺序刷：**bytes/字符串 → 函数传参和默认参数 → 迭代器生成器 → 类属性方法 → 异常流程**。这些最像“给代码问结果”。