`split()` 是 Python 字符串的内置方法，用于将字符串按指定分隔符拆分为列表，默认按**空白字符（空格、换行、制表符等）**分割。

### **核心语法**

```
str.split(sep=None, maxsplit=-1)  
```

- **`sep`**：分隔符（默认为 `None`，即空白字符）；可指定单个字符、字符串或多字符分隔符（如 `","`、`"||"`）。
- **`maxsplit`**：最大分割次数（默认为 `-1`，表示不限制；若指定 `n`，则分割 `n` 次，返回 `n+1` 个元素）。

### **核心用法**

1. **默认分割（按空白字符）**

   ```
   s = "Hello World Python"  
   print(s.split())  # 输出：['Hello', 'World', 'Python']  
   ```

2. **指定分隔符**

   ```
   s = "apple,banana,orange"  
   print(s.split(","))  # 输出：['apple', 'banana', 'orange']  
   ```

3. **限制分割次数**

   ```
   s = "one two three four"  
   print(s.split(" ", 2))  # 输出：['one', 'two', 'three four']  
   ```

4. **处理连续分隔符**

   ```
   s = "apple,,banana,,cherry"  
   print(s.split(","))  # 输出：['apple', '', 'banana', '', 'cherry']  
   # 若需去除空字符串，可结合 filter：  
   print(list(filter(None, s.split(","))))  # 输出：['apple', 'banana', 'cherry']  
   ```

5. **多字符分隔符**

   ```
   s = "apple||banana||cherry"  
   print(s.split("||"))  # 输出：['apple', 'banana', 'cherry']  
   ```

### **注意事项**

- **原字符串不变**：`split()` 返回新列表，原字符串不被修改。
- **空字符串处理**：连续分隔符或首尾分隔符会产生空字符串，可通过 `filter(None, ...)` 过滤。
- **复杂分隔符**：若需按正则表达式分割（如多种分隔符混合），需使用 `re.split()`。

### **相关方法**

- `rsplit()`：从右侧开始分割（类似 `split()`，但方向相反）。
- `splitlines()`：按行分割（自动处理不同换行符 `\n`、`\r` 等）。

​                                                                                                                                                                                                                                             