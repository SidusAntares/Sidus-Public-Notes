# Java Scanner类使用指南

## 目录

- [Scanner类简介](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#scanner类简介)
- [基本导入和使用](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#基本导入和使用)
- [读取不同类型的数据](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#读取不同类型的数据)
- [常用方法](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#常用方法)
- [注意事项和常见问题](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#注意事项和常见问题)
- [实战示例](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#实战示例)

------

## Scanner类简介

`java.util.Scanner` 是Java中一个用于解析基本类型和字符串的简单文本扫描器。它可以将输入分解为标记，然后使用各种next方法将其转换为不同的数据类型。

**主要特点：**

- 支持从多种输入源读取数据（控制台、文件、字符串等）
- 提供丰富的方法来解析不同类型的数据
- 支持正则表达式进行模式匹配
- 自动处理数据类型转换

## 基本导入和使用

### 导入Scanner类

```
import java.util.Scanner;  // 必须的导入语句
```

### 创建Scanner对象

```
// 从标准输入（控制台）读取
Scanner scanner = new Scanner(System.in);

// 从字符串读取
Scanner stringScanner = new Scanner("Hello World 123");

// 从文件读取（需要处理异常）
try {
    Scanner fileScanner = new Scanner(new File("data.txt"));
} catch (FileNotFoundException e) {
    e.printStackTrace();
}
```

### 基本使用模板

```
import java.util.Scanner;

public class ScannerExample {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        // 读取操作...
        
        scanner.close();  // 记得关闭Scanner
    }
}
```

## 读取不同类型的数据

### 字符串读取

```
Scanner scanner = new Scanner(System.in);

// 读取单个单词（以空格为分隔符）
System.out.print("请输入一个单词: ");
String word = scanner.next();

// 读取整行文本
System.out.print("请输入一行文本: ");
scanner.nextLine();  // 先消耗可能存在的换行符
String line = scanner.nextLine();
```

### 数值读取

```
// 读取整数
System.out.print("请输入一个整数: ");
int number = scanner.nextInt();

// 读取浮点数
System.out.print("请输入一个小数: ");
double decimal = scanner.nextDouble();

// 读取布尔值
System.out.print("请输入true或false: ");
boolean flag = scanner.nextBoolean();
```

### 完整输入示例

```
Scanner scanner = new Scanner(System.in);

System.out.print("请输入姓名: ");
String name = scanner.nextLine();

System.out.print("请输入年龄: ");
int age = scanner.nextInt();

System.out.print("请输入身高(m): ");
double height = scanner.nextDouble();

scanner.nextLine();  // 消耗换行符

System.out.print("请输入地址: ");
String address = scanner.nextLine();
```

## 常用方法

### 数据读取方法

| 方法            | 描述                   | 示例                                 |
| --------------- | ---------------------- | ------------------------------------ |
| `next()`        | 读取下一个单词         | `String s = scanner.next();`         |
| `nextLine()`    | 读取下一行文本         | `String line = scanner.nextLine();`  |
| `nextInt()`     | 读取下一个整数         | `int num = scanner.nextInt();`       |
| `nextDouble()`  | 读取下一个双精度浮点数 | `double d = scanner.nextDouble();`   |
| `nextBoolean()` | 读取下一个布尔值       | `boolean b = scanner.nextBoolean();` |

### 判断方法

| 方法              | 描述                   | 示例                           |
| ----------------- | ---------------------- | ------------------------------ |
| `hasNext()`       | 是否还有下一个单词     | `while(scanner.hasNext())`     |
| `hasNextInt()`    | 是否还有下一个整数     | `if(scanner.hasNextInt())`     |
| `hasNextDouble()` | 是否还有下一个双精度数 | `if(scanner.hasNextDouble())`  |
| `hasNextLine()`   | 是否还有下一行         | `while(scanner.hasNextLine())` |

## 注意事项和常见问题

### 1. 换行符处理问题

**问题描述：** 在读取数值后直接读取字符串时会出现跳过输入的情况

**解决方案：**

```
Scanner scanner = new Scanner(System.in);

System.out.print("请输入数字: ");
int number = scanner.nextInt();

scanner.nextLine();  // 消耗换行符！！！重要！！！

System.out.print("请输入字符串: ");
String text = scanner.nextLine();  // 现在可以正常读取
```

### 2. 输入验证

```
Scanner scanner = new Scanner(System.in);

System.out.print("请输入年龄: ");
while (!scanner.hasNextInt()) {
    System.out.println("请输入有效的数字!");
    scanner.next();  // 消耗无效输入
    System.out.print("请重新输入年龄: ");
}
int age = scanner.nextInt();
```

### 3. 资源关闭

```
Scanner scanner = null;
try {
    scanner = new Scanner(System.in);
    // 读取操作...
} finally {
    if (scanner != null) {
        scanner.close();  // 确保资源被释放
    }
}
```

### 4. 分隔符设置

```
Scanner scanner = new Scanner("apple,orange,banana");
scanner.useDelimiter(",");  // 设置逗号为分隔符

while (scanner.hasNext()) {
    System.out.println(scanner.next());
}
// 输出: apple orange banana
```

## 实战示例

### 示例1：简单的用户信息输入

```
import java.util.Scanner;

public class UserInputExample {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        System.out.println("=== 用户信息录入 ===");
        
        System.out.print("姓名: ");
        String name = scanner.nextLine();
        
        System.out.print("年龄: ");
        int age = scanner.nextInt();
        
        System.out.print("工资: ");
        double salary = scanner.nextDouble();
        
        scanner.nextLine();  // 消耗换行符
        
        System.out.print("邮箱: ");
        String email = scanner.nextLine();
        
        System.out.println("\n=== 录入完成 ===");
        System.out.println("姓名: " + name);
        System.out.println("年龄: " + age);
        System.out.println("工资: " + salary);
        System.out.println("邮箱: " + email);
        
        scanner.close();
    }
}
```

### 示例2：带验证的输入循环

```
import java.util.Scanner;

public class ValidatedInput {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int[] numbers = new int[5];
        
        for (int i = 0; i < numbers.length; i++) {
            System.out.print("请输入第" + (i + 1) + "个整数: ");
            
            while (!scanner.hasNextInt()) {
                System.out.println("输入无效，请输入整数!");
                scanner.next();  // 消耗无效输入
                System.out.print("请重新输入: ");
            }
            
            numbers[i] = scanner.nextInt();
        }
        
        System.out.println("您输入的数字是:");
        for (int num : numbers) {
            System.out.print(num + " ");
        }
        
        scanner.close();
    }
}
```

### 示例3：文件读取

```
import java.io.File;
import java.io.FileNotFoundException;
import java.util.Scanner;

public class FileReaderExample {
    public static void main(String[] args) {
        try {
            Scanner fileScanner = new Scanner(new File("data.txt"));
            int lineCount = 0;
            
            while (fileScanner.hasNextLine()) {
                String line = fileScanner.nextLine();
                lineCount++;
                System.out.println("第" + lineCount + "行: " + line);
            }
            
            System.out.println("总共读取了 " + lineCount + " 行");
            fileScanner.close();
            
        } catch (FileNotFoundException e) {
            System.out.println("文件未找到: " + e.getMessage());
        }
    }
}
```

------

## 总结要点

1. **始终记得导入**：`import java.util.Scanner;`
2. **及时关闭资源**：使用完后调用`scanner.close()`
3. **注意换行符**：数值输入后要用`nextLine()`消耗换行符
4. **进行输入验证**：使用`hasNextXxx()`方法验证输入有效性
5. **选择合适方法**：根据需求选择`next()`或`nextLine()`

> 📌 **最佳实践建议**：在大型项目中，考虑将输入验证逻辑封装成独立的方法，提高代码复用性和可维护性。