在 Java 中，`static`是一个关键字，它可以用来修饰 **变量、方法、代码块和嵌套类**。使用 `static`关键字修饰的成员属于 **类本身，而不是类的某个实例对象**。这意味着，即使没有创建类的对象，也可以通过类名直接访问这些静态成员。

下面详细介绍 `static`的各种用法：

---

## 一、静态变量（类变量）

### 定义：

用 `static`修饰的变量称为 **静态变量**​ 或 **类变量**，它属于类，而不是某个对象。

### 特点：

- •
    
    所有该类的对象 **共享同一份静态变量**。
    
- •
    
    在类加载时初始化，内存中只有一份。
    
- •
    
    可以通过 **类名直接访问**，不需要创建对象。
    

### 示例：

```
class Counter {
    static int count = 0; // 静态变量

    Counter() {
        count++; // 每创建一个对象，count加1
    }
}

public class Test {
    public static void main(String[] args) {
        new Counter();
        new Counter();
        System.out.println(Counter.count); // 输出 2，通过类名访问
    }
}
```

---

## 二、静态方法

### 定义：

使用 `static`修饰的方法称为 **静态方法**​ 或 **类方法**。

### 特点：

- •
    
    静态方法 **属于类，不属于对象**，可以通过类名直接调用。
    
- •
    
    **不能直接访问非静态成员（非静态变量和非静态方法）**，因为非静态成员是属于对象的，而静态方法调用时可能还没有对象存在。
    
- •
    
    静态方法中 **可以访问静态变量和其他静态方法**。
    
- •
    
    常用于工具类方法，如 `Math.sqrt()`、`Arrays.sort()`等。
    

同一功能使用static与non-static method实现的区别在于是否使用this
```
public staic dog compare(dog d1,dog d2){  
    if(d1.weight>d2.weight){  
        return d1;  
    }else{  
        return d2;  
    }  
}  
public dog compare(dog d){  
    if(this.weight>d.weight){  
        return this;  
    }else{  
        return d;  
    }  
}
```
### 示例：

```
class MathUtils {
    static int add(int a, int b) {
        return a + b;
    }
}

public class Test {
    public static void main(String[] args) {
        int result = MathUtils.add(3, 5); // 直接通过类名调用
        System.out.println(result); // 输出 8
    }
}
```

> ⚠️ 注意：在静态方法中不能使用 `this`和 `super`，因为它们与对象相关。

---

## 三、静态代码块

### 定义：

用 `static {}`包裹的代码块称为 **静态代码块**。

### 特点：

- 
    在 **类加载到 JVM 时执行，且只执行一次**。
- 
    通常用于 **初始化静态变量或执行只需运行一次的初始化操作**。
- 
    执行顺序：在类加载时，**静态代码块先于构造方法和普通代码块执行**。

### 示例：

```
class Example {
    static {
        System.out.println("静态代码块执行");
    }

    Example() {
        System.out.println("构造方法执行");
    }
}

public class Test {
    public static void main(String[] args) {
        new Example(); // 输出：静态代码块执行 -> 构造方法执行
        new Example(); // 只输出：构造方法执行（静态代码块不再执行）
    }
}
```

---

## 四、静态内部类（嵌套类）

### 定义：

使用 `static`修饰的 **内部类**​ 称为 **静态内部类**。

### 特点：

- 
    不依赖于外部类的实例，可以直接通过外部类名访问。
- 
    只能访问外部类的 **静态成员**，不能直接访问外部类的非静态成员。
- 
    常用于组织代码，或者作为工具类的容器。

### 示例：

```
class Outer {
    static int staticValue = 10;

    static class Inner {
        void show() {
            System.out.println("静态内部类访问外部类静态变量: " + staticValue);
        }
    }
}

public class Test {
    public static void main(String[] args) {
        Outer.Inner inner = new Outer.Inner(); // 不需要外部类对象
        inner.show(); // 输出：静态内部类访问外部类静态变量: 10
    }
}
```

> ⚠️ 非静态内部类（没有 static 修饰）必须依赖外部类的实例才能创建。

---

## 五、static 的使用场景总结

|场景|说明|
|---|---|
|**静态变量**​|多个对象共享的数据，如计数器、全局配置等|
|**静态方法**​|工具方法，不需要对象即可调用，如 Math 类中的方法|
|**静态代码块**​|类加载时执行一次，常用于初始化静态资源|
|**静态内部类**​|不依赖外部类实例，常用于代码组织或工具类|

---

## 六、注意事项

1. 
    **静态 vs 实例**
    - 
        **静态成员**属于类，**实例成员**属于对象。
    - 
        静态方法中不能访问非静态成员。
    - 
        非静态方法中可以访问静态成员。
    
2. 
    
    **this 和 super**
    
    - 
        不能在静态方法中使用 `this`和 `super`，因为它们依赖于对象。
    
1. 
    
    **main 方法是静态的**
    
    ```
    public class Main {
        public static void main(String[] args) {
            // JVM 调用 main 方法时，并没有创建 Main 类的对象
        }
    }
    ```
    
    - 
        
        `main`方法是静态的，所以 Java 虚拟机可以直接调用它，而不需要创建对象。
        
    

---

## 七、小结

|关键字|作用对象|是否依赖对象|常见用途|
|---|---|---|---|
|static|变量、方法、代码块、内部类|否|共享数据、工具方法、初始化、组织代码|

正确使用 `static`能提高程序的可维护性和性能，但滥用可能导致代码难以理解和维护，尤其是在面向对象设计时应谨慎使用。
