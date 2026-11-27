# cctype

| 函数名称  | 返回值为true时参数是 |
| :---------: | :------:|
| isalnum() | 字母或数字 |
|isalpha()| 字母 |
| iscntrl() | 控制字符 |
|isdigit()| 数字（0~9）                                                  |
|isgraph()| 除空格以外的打印字符 |
|islower()| 小写字母 |
|isprint()| 打印字符（包含空格） |
|ispunct()| 标点符号 |
|isspace()| 标准空白字符，如空格、进纸、换行符、回车、水平制表符或者垂直制表符 |
|isupper()| 大写字母 |
|isxdigit()| 十六进制数字（0 ~ 9，a ~ f或A ~ F) |

|函数名称|返回值|
|:-----:|:--------:|
|tolower()| 大写字符转小写 |
|toupper()| 小写字符转大写|

```cpp
#include<iostream>
#include<cctype>
#include<algorithm>
#include<string>
using namespace std;
int main() {
	string str = "abc";
	transform(str.begin(), str.end(), str.begin(), ::toupper);
	cout << str;
}
```

