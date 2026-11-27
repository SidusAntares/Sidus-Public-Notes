# iostream

## 一.I/O

### 1.cin

```cpp
char name[arrSize];
int size;
cin.get(name,size);

char ch;
cin.get(ch);

cin.get(char);
```

#### 面向行的输入
| 函数               | 差别 |
| ------------------ | ---- |
| cin.getline(name,size) | 丢弃换行符 |
| cin.get(name,size) | 不再读取并丢弃换行符,将换行符保留在输入序列中 |

> [!Note]
>
> 两者接受的参数相同,解释参数的方式也相同,并且都读取到行尾.
>
> ==第一个参数是用来存储输入行的数组的名称,第二个参数是要读取的字符数==

> [!Note]
>
> **cin.getline()**
>
> 使用通过回车符输入的换行符来确定输入的行尾,但不保存换行符,在存储字符串时,它用空字符来替换换行符
>
> 若第二个参数为20,则函数最多读取19个字符,余下的空间用于存储自动在结尾处添加的空字符
>
> 还可以接受第三个参数

> [!Note]
>
> **cin.get()**
>
> 第一次调用后,换行符将留在输入队列中,因此第二次调用时看到的第一个字符便是换行符,此时需要cin.get()读取下一个字符,处理换行符,为读取下一行做准备
>
> ```cpp
> cin.get(name,size);
> cin.get()
> //或
> cin.get(name,size).get();
> ```

#### 面向字符的输入


| 属性               | cin.get(ch) | ch=cin.get()       |
| ------------------ | ----------- | ------------------ |
| 传递输入字符的方式 | 赋给参数ch  | 将函数返回值赋给ch |
| 用于字符输入函数的返回值 | istream对象（执行bool转换后为true） | int类型的字符编码 |
| 到达EOF时函数的返回值 | istream对象（执行bool转换后为true） | EOF |

> [!Note]
>
> Ctrl+Z（+ENTER）模拟EOF，cin检测到EOF后，将两位(eofbit和failbit)都设置为1（将设置cin对象中一个指示EOF条件的标记），设置这个标记后，cin将不读取输入，再次调用cin也不管用。**cin.clear()**方法可能清除EOF标记，使输入继续进行。
>
> 在有些系统中，Ctrl+Z实际上将结束输入和输出，cin.clear()将无法恢复输入和输出。

| 函数      | 返回值       |
| --------- | --------------------- |
| cin.eof() | 若eofbit被设置为1，则bool值true，否则false |
|cin.fail（）|若eofbit或failbit被设置1，则bool值true，否则false|
