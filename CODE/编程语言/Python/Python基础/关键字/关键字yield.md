# yield关键字

在Python中，`yield`关键字用于从一个函数中返回一个生成器对象，该对象会一次产生一个值（或多项值），而不是一次性返回所有值。使用`yield`可以创建迭代器，从而可以逐个生成值，这在处理大量数据或需要惰性求值（lazy evaluation）的情况下特别有用。

以下是关于`yield`关键字的一些关键点：

1. **生成器函数**：
   使用`yield`定义的函数被称为生成器函数。调用生成器函数时，会返回一个生成器对象，而不是直接执行函数体中的代码。

2. **惰性求值**：
   生成器函数在每次调用`next()`方法（或在循环中迭代）时才会执行到下一个`yield`语句，从而可以按需生成值。

3. **状态保持**：
   生成器函数在执行过程中，其局部变量和状态会在每次迭代之间保持。

4. **使用示例**：

```python
def simple_generator():
    yield 1
    yield 2
    yield 3

# 创建生成器对象
gen = simple_generator()

# 使用next()方法逐个获取值
print(next(gen))  # 输出: 1
print(next(gen))  # 输出: 2
print(next(gen))  # 输出: 3

# 试图再次获取值会引发StopIteration异常
# print(next(gen))  # 输出: StopIteration

# 使用for循环迭代生成器
for value in simple_generator():
    print(value)  # 输出: 1, 2, 3
```

5. **发送值到生成器**：
   生成器还可以使用`send()`方法发送值进去，这允许生成器在每次`yield`时接收一个值。这通常用于实现协程（coroutines）等更高级的用法。

```python
def generator_with_send():
    value = yield "Start"
    print(f"Received: {value}")
    yield value + 1

gen = generator_with_send()

# 启动生成器
print(next(gen))  # 输出: Start

# 发送值到生成器
print(gen.send(10))  # 输出: Received: 10，然后输出: 11
```

6. **终止生成器**：
   生成器可以通过`close()`方法显式关闭，这将确保生成器中的清理代码（如果有的话）被执行。

```python
def generator_with_cleanup():
    try:
        yield "Cleanup will be called"
    finally:
        print("Cleanup code executed")

gen = generator_with_cleanup()
print(next(gen))  # 输出: Cleanup will be called
gen.close()      # 输出: Cleanup code executed
```

7. **异常处理**：
   生成器可以在`yield`语句之后使用`try`/`except`块来捕获异常。

```python
def generator_with_exception():
    try:
        yield 1
        yield (yield 2)  # 这里尝试yield一个表达式，会引发TypeError
    except TypeError as e:
        print(f"Caught an exception: {e}")

gen = generator_with_exception()
print(next(gen))  # 输出: 1
try:
    print(next(gen))  # 输出: 2，然后尝试yield一个值，但这里会失败
    print(gen.send(3))  # 不会执行，因为上一个yield已经失败
except TypeError as e:
    # 这里的异常不会被捕获，因为异常是在生成器内部被捕获的
    pass
# 生成器内部的异常处理会捕获这个TypeError
# 输出: Caught an exception: 'int' object is not iterable
```

通过`yield`关键字，Python提供了强大而灵活的迭代机制，使得处理复杂的数据流和算法变得更加简单和高效。

# 生成器函数

使用`yield`定义的函数被称为生成器函数，这里的“使用`yield`”确实指的是函数体内部至少包含了一个`yield`语句。`yield`关键字是Python中用于创建生成器（generator）的特殊语法。

生成器函数与普通的函数有几个关键的区别：

1. **返回值类型**：当调用生成器函数时，它不会立即执行函数体内的代码并返回一个具体的值，而是返回一个生成器对象。这个对象是一个迭代器，支持使用`next()`方法或者在循环中直接迭代来逐个获取值。

2. **状态保持**：生成器函数在执行过程中，其局部变量和状态会在每次迭代之间保持。这意味着当函数执行到一个`yield`语句并返回一个值时，函数的状态会被“冻结”，直到下一次迭代时才会从`yield`语句之后继续执行。

3. **惰性求值**：由于生成器函数是逐个生成值的，因此它们支持惰性求值（lazy evaluation）。这意味着只有在需要的时候才会生成值，从而节省了内存和计算资源。

4. **可以使用`send()`方法**：与普通的迭代器不同，生成器还支持使用`send()`方法向生成器发送一个值。这个值会被赋值给生成器函数中最近一个未处理的`yield`表达式的结果，并且生成器会从那个`yield`语句之后继续执行。

5. **异常处理**：生成器函数内部可以使用`try`/`except`块来捕获在迭代过程中发生的异常。

6. **可以关闭**：生成器对象可以通过调用`close()`方法来显式关闭，这通常用于释放资源或执行清理代码。

下面是一个简单的生成器函数示例，它使用`yield`来逐个生成一个范围内的数字：

```python
def number_generator(start, end):
    for i in range(start, end + 1):
        yield i

# 使用生成器函数
gen = number_generator(1, 5)
for num in gen:
    print(num)
```

在这个例子中，`number_generator`是一个生成器函数，它接受两个参数`start`和`end`，并使用一个`for`循环来逐个生成从`start`到`end`（包括`end`）的数字。每次循环迭代时，它都会通过`yield`语句返回一个数字，并在下一次迭代时继续执行循环。