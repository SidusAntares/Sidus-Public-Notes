`replace()` 是 Python 字符串的内置方法，用于将字符串中的指定子串替换为新的子串，并返回替换后的新字符串（**原字符串不变**）。

### **核心语法**

```
str.replace(old, new[, count])  
```

- 参数：
  - `old`：必需，需要被替换的子串。
  - `new`：必需，替换后的新子串。
  - `count`：可选，指定替换的次数（默认替换所有匹配项）。
- **返回值**：返回替换后的新字符串。

### **核心用法**

1. **基本替换**：替换所有匹配的子串。

   ```
   s = "hello world, hello python"  
   print(s.replace("hello", "hi"))  # 输出: "hi world, hi python"  
   ```

2. **指定替换次数**：仅替换前 `count` 次匹配的子串。

   ```
   s = "one two one three one four"  
   print(s.replace("one", "five", 2))  # 输出: "five two five three one four"  
   ```

3. **删除子串**：用空字符串 `""` 替换目标子串。

   ```
   s = "apple banana apple"  
   print(s.replace("apple", ""))  # 输出: " banana "  
   ```

4. **链式调用**：支持连续多次替换。

   ```
   s = "I like Java and JavaScript"  
   print(s.replace("Java", "Python").replace("JavaScript", "PyScript"))  
   # 输出: "I like Python and PyScript"  
   ```

### **注意事项**

- **区分大小写**：`replace()` 是大小写敏感的，需完全匹配才会替换。

- **不修改原字符串**：字符串是不可变对象，`replace()` 会返回新字符串，原字符串保持不变。

- 特殊字符处理：若需替换特殊字符（如换行符 \n），可直接使用转义符。

  ```
  s = "hello\nworld"  
  print(s.replace("\n", " "))  # 输出: "hello world"  
  ```

### **适用场景**

- 简单文本替换（如格式化字符串、清理数据）。
- 需批量替换固定子串的场景（如日志处理、用户输入标准化）。