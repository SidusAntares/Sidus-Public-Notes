# Java ArrayList 使用完全指南

## 目录

- [ArrayList简介](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#arraylist简介)
- [基本操作](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#基本操作)
- [常用方法详解](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#常用方法详解)
- [遍历方式](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#遍历方式)
- [类型安全与泛型](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#类型安全与泛型)
- [ArrayList vs 数组](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#arraylist-vs-数组)
- [性能考虑](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#性能考虑)
- [实战示例](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#实战示例)
- [最佳实践](https://tencent.yuanbao/chat?from=launch&conversation=2b7455a8-84b9-40e1-a1a6-9ec3983527af&HY82=2&HY56=SlidePage&project_id=&project_name=#最佳实践)

------

## ArrayList简介

`ArrayList` 是Java集合框架中的一个动态数组实现，它实现了List接口，提供了动态增长和缩减的能力。

### 特点

- **动态扩容**：自动处理容量问题
- **随机访问**：通过索引快速访问元素（O(1)时间复杂度）
- **非同步**：不是线程安全的
- **允许null值**：可以存储null元素
- **允许重复**：可以存储重复元素

### 导入和创建

```
import java.util.ArrayList;  // 必须导入

// 创建ArrayList的几种方式
ArrayList<String> list1 = new ArrayList<>();      // 初始容量10
ArrayList<Integer> list2 = new ArrayList<>(20);   // 指定初始容量
ArrayList<String> list3 = new ArrayList<>(existingList); // 从现有集合创建
```

## 基本操作

### 添加元素

```
ArrayList<String> fruits = new ArrayList<>();

// 添加元素到末尾
fruits.add("Apple");
fruits.add("Banana");
fruits.add("Orange");

// 在指定位置插入元素
fruits.add(1, "Mango");  // [Apple, Mango, Banana, Orange]

// 添加多个元素
ArrayList<String> moreFruits = new ArrayList<>();
moreFruits.add("Grape");
moreFruits.add("Peach");
fruits.addAll(moreFruits);
```

### 访问元素

```
// 获取元素
String firstFruit = fruits.get(0);  // Apple

// 获取索引
int index = fruits.indexOf("Banana");  // 2
int lastIndex = fruits.lastIndexOf("Apple"); // 0

// 检查元素是否存在
boolean hasApple = fruits.contains("Apple");  // true
```

### 修改元素

```
// 修改指定位置的元素
fruits.set(0, "Green Apple");  // 替换第一个元素

// 批量修改
fruits.replaceAll(fruit -> fruit.toUpperCase());
```

### 删除元素

```
// 按索引删除
fruits.remove(0);  // 删除第一个元素

// 按对象删除
fruits.remove("Banana");  // 删除第一个出现的Banana

// 删除所有元素
fruits.clear();

// 条件删除
fruits.removeIf(fruit -> fruit.startsWith("A"));  // 删除所有以A开头的水果
```

## 常用方法详解

### 容量相关

```
ArrayList<String> list = new ArrayList<>();

// 大小和容量
int size = list.size();          // 当前元素数量
boolean isEmpty = list.isEmpty(); // 是否为空

// 确保容量
list.ensureCapacity(100);       // 确保至少100的容量

// 优化存储
list.trimToSize();              // 将容量调整为当前大小
```

### 批量操作

```
ArrayList<String> list1 = new ArrayList<>();
list1.add("A");
list1.add("B");

ArrayList<String> list2 = new ArrayList<>();
list2.add("B");
list2.add("C");

// 并集
list1.addAll(list2);            // [A, B, B, C]

// 差集
list1.removeAll(list2);         // [A]

// 交集
list1.retainAll(list2);         // 只保留共有元素

// 包含检查
boolean containsAll = list1.containsAll(list2); // 是否包含所有元素
```

## 遍历方式

### 1. for循环（推荐用于需要索引时）

```
for (int i = 0; i < fruits.size(); i++) {
    System.out.println((i + 1) + ". " + fruits.get(i));
}
```

### 2. 增强for循环（推荐用于简单遍历）

```
for (String fruit : fruits) {
    System.out.println(fruit);
}
```

### 3. 迭代器

```
Iterator<String> iterator = fruits.iterator();
while (iterator.hasNext()) {
    String fruit = iterator.next();
    System.out.println(fruit);
    // 可以在遍历时安全删除
    if (fruit.equals("Banana")) {
        iterator.remove();
    }
}
```

### 4. forEach + Lambda（Java 8+）

```
fruits.forEach(fruit -> System.out.println(fruit));

// 或使用方法引用
fruits.forEach(System.out::println);
```

### 5. ListIterator（双向遍历）

```
ListIterator<String> listIterator = fruits.listIterator();
while (listIterator.hasNext()) {
    System.out.println("Next: " + listIterator.next());
}
while (listIterator.hasPrevious()) {
    System.out.println("Previous: " + listIterator.previous());
}
```

## 类型安全与泛型

### 泛型的使用

```
// 不使用泛型（不推荐）
ArrayList rawList = new ArrayList();  // 可以存储任何类型，但不安全

// 使用泛型（推荐）
ArrayList<String> stringList = new ArrayList<>();
ArrayList<Integer> intList = new ArrayList<>();
ArrayList<CustomObject> customList = new ArrayList<>();
```

### 自定义对象存储

```
class Student {
    private String name;
    private int id;
    
    public Student(String name, int id) {
        this.name = name;
        this.id = id;
    }
    
    // getters, toString等
}

// 使用ArrayList存储自定义对象
ArrayList<Student> students = new ArrayList<>();
students.add(new Student("Alice", 1));
students.add(new Student("Bob", 2));

// 遍历自定义对象
for (Student student : students) {
    System.out.println(student.getName());
}
```

## ArrayList vs 数组

| 特性     | ArrayList        | 数组         |
| -------- | ---------------- | ------------ |
| 大小     | 动态可变         | 固定         |
| 性能     | 插入删除可能较慢 | 随机访问快   |
| 功能     | 丰富的方法       | 基本操作     |
| 类型安全 | 泛型支持         | 需要强制转换 |
| 内存     | 略有开销         | 更高效       |

### 转换示例

```
// ArrayList转数组
String[] array = fruits.toArray(new String[0]);

// 数组转ArrayList
ArrayList<String> listFromArray = new ArrayList<>(Arrays.asList(array));
```

## 性能考虑

### 时间复杂度

| 操作                | 时间复杂度 | 说明                   |
| ------------------- | ---------- | ---------------------- |
| get(index)          | O(1)       | 随机访问快             |
| add(element)        | O(1) 摊销  | 通常很快，偶尔需要扩容 |
| add(index, element) | O(n)       | 需要移动元素           |
| remove(index)       | O(n)       | 需要移动元素           |
| contains(element)   | O(n)       | 需要遍历查找           |
| indexOf(element)    | O(n)       | 需要遍历查找           |

### 优化建议

```
// 1. 预先设置容量（如果知道大致大小）
ArrayList<String> list = new ArrayList<>(1000);

// 2. 避免在开头或中间频繁插入删除
// 如果需要频繁在开头操作，考虑使用LinkedList

// 3. 使用批量操作
list.addAll(anotherList);  // 比循环add效率高
```

## 实战示例

### 示例1：学生管理系统

```
import java.util.ArrayList;
import java.util.Scanner;

class StudentManager {
    private ArrayList<Student> students = new ArrayList<>();
    private Scanner scanner = new Scanner(System.in);
    
    public void addStudent() {
        System.out.print("请输入学生姓名: ");
        String name = scanner.nextLine();
        System.out.print("请输入学生ID: ");
        int id = scanner.nextInt();
        scanner.nextLine();  // 消耗换行符
        
        students.add(new Student(name, id));
        System.out.println("添加成功!");
    }
    
    public void displayStudents() {
        if (students.isEmpty()) {
            System.out.println("没有学生记录");
            return;
        }
        
        System.out.println("=== 学生列表 ===");
        for (int i = 0; i < students.size(); i++) {
            Student s = students.get(i);
            System.out.println((i + 1) + ". " + s.getName() + " (ID: " + s.getId() + ")");
        }
    }
    
    public void removeStudent() {
        System.out.print("请输入要删除的学生ID: ");
        int id = scanner.nextInt();
        scanner.nextLine();
        
        boolean removed = students.removeIf(student -> student.getId() == id);
        if (removed) {
            System.out.println("删除成功!");
        } else {
            System.out.println("未找到该学生");
        }
    }
}
```

### 示例2：数据过滤和转换

```
ArrayList<Integer> numbers = new ArrayList<>();
numbers.add(1);
numbers.add(2);
numbers.add(3);
numbers.add(4);
numbers.add(5);

// 过滤偶数
numbers.removeIf(n -> n % 2 != 0);  // [2, 4]

// 转换操作（平方每个数）
numbers.replaceAll(n -> n * n);     // [4, 16]

// 使用Stream API（Java 8+）
List<Integer> squared = numbers.stream()
                              .map(n -> n * n)
                              .collect(Collectors.toList());
```

### 示例3：分页显示

```
public void displayPage(ArrayList<String> items, int page, int pageSize) {
    int start = page * pageSize;
    int end = Math.min(start + pageSize, items.size());
    
    if (start >= items.size()) {
        System.out.println("没有更多数据");
        return;
    }
    
    System.out.println("=== 第 " + (page + 1) + " 页 ===");
    for (int i = start; i < end; i++) {
        System.out.println((i + 1) + ". " + items.get(i));
    }
}
```

## 最佳实践

### 1. 使用接口类型声明

```
// 推荐：使用List接口
List<String> list = new ArrayList<>();

// 不推荐：直接使用实现类
ArrayList<String> list = new ArrayList<>();
```

### 2. 初始化时指定容量

```
// 如果知道大致大小，预先指定容量
List<String> largeList = new ArrayList<>(10000);
```

### 3. 使用isEmpty()而不是size()==0

```
// 推荐
if (list.isEmpty()) { /* 处理空列表 */ }

// 不推荐
if (list.size() == 0) { /* 处理空列表 */ }
```

### 4. 避免在循环中调用size()

```
// 推荐：缓存size
int size = list.size();
for (int i = 0; i < size; i++) {
    // 操作
}

// 不推荐：每次循环都调用size()
for (int i = 0; i < list.size(); i++) {
    // 操作
}
```

### 5. 线程安全考虑

```
// 如果需要线程安全，使用Collections.synchronizedList
List<String> syncList = Collections.synchronizedList(new ArrayList<>());

// 或者使用CopyOnWriteArrayList（读多写少场景）
List<String> copyOnWriteList = new CopyOnWriteArrayList<>();
```

------

## 总结

`ArrayList` 是Java中最常用和最实用的集合类之一，它提供了：

- ✅ 动态数组功能
- ✅ 快速的随机访问
- ✅ 丰富的操作方法
- ✅ 类型安全的泛型支持

**适用场景**：需要频繁随机访问、知道大致数据量、主要在末尾添加删除元素的情况。

**不适用场景**：需要频繁在开头或中间插入删除元素（考虑LinkedList）、需要线程安全（考虑Vector或同步包装）。