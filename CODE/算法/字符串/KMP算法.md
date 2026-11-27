# KMP算法

KMP算法解决的问题

字符串str1和str2,str1是否包含str2,如果包含返回str2在str1中开始的位置。如何做到时间复杂度$O(N)$完成?

经典办法尝试每一个开头，时间复杂度 $O(N*M)$,n为str1长度，要试m次

kmp返回str2开头在str1的位置，若不存在返回-1

## 概念

**前缀和后缀的最大匹配长度**

属于字符串中某一个字符的信息。指该字符前的字符串的前缀与后缀最大匹配长度。
假若该字符为k，字符串一直到k位置信息假若为abbabbk

| 长度 | 1    | 2    | 3    | 4    | 5     |
| ---- | ---- | ---- | ---- | ---- | ----- |
| 前缀 | a    | ab   | abb  | abba | abbab |
| 后缀|b|ab|abb|babb|bbabb|

长度为6的时候，即整体，不考虑没意义

由此k的前缀和后缀最大匹配长度为3

## 实现

前缀和后缀的最大匹配长度是对str 2求的，每个字符下面都需要这个信息，申请所有的信息就是一个数组，叫做next 数组，该数组求的过程可以是很高效的，加速的过程写下文介绍  

![image-20250608172215089](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608172215089.png)

对于第一个字符，0位置，前面没字符串，认为规定为-1，1位置字符，不考虑整体，故最大匹配长度为0

### kmp主体部分

![image-20250608172546671](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608172546671.png)

第一次发现e不等于w，str 2移到t，然后比较t与e，相当于t及前面那一段一道后面与str 1后面比较，接着从t移到s，s不等于e，s前最大匹配长度为0，移到最前面a与e比较，最后移到e后一位比较

![image-20250608172704985](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608172704985.png)

![image-20250608172726985](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608172726985.png)

![image-20250608172804751](C:\Users\wzj\AppData\Roaming\Typora\typora-user-images\image-20250608172804751.png)

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608180833066.png" alt="image-20250608180833066" style="zoom:200%;" />

#### 时间复杂度

**str1最大长度N**

| 循环分支 | $i_{1}$(max->N) | $i_{1}-i_{2}$(max->N) |
| -------- | --------------- | --------------------- |
| 第一个   | 增              | 不变                  |
| 第二个   | 增              | 增                    |
| 第三个   | 不变            | 增                    |

这两个量往上走的幅度是$2*N$的幅度，由于两个量没下降的情况，因此循环的次数是与这两个量变化的幅度绑定在一起，所以整个循环发生的次数不会超过$2*N$次，于是就证明这个while是线性的，循环是$O(N)$的

### next数组的求解

0位置认为规定为-1，1位置是0，2位置可以用0、1位置信息来求，3位置可以用0、1、2位置信息来求

来到i位置时，利用i-1位置的信息，假设i-1的信息为7，说明i-1位置前缀和后缀最大匹配长度为7，那么看前缀后一个字符是否与i-1位置字符相同，若相同则i位置信息为i-1信息加一；若不一样，则去找，前缀后一个字符的前缀后一个字符，检查是否相等，若相等，则等于该字符的信息加一，循环，直到最后到的字符的最大匹配长度为0，即跳到最前面，仍没跳出来，那么i-1位置信息为0

![image-20250608173411040](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608173411040.png)

一直跳，跳到最开头的a，若问号不是a，a前面没字符串了，i位置信息为0，若是则i位置信息为1

![image-20250608173604503](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608173604503.png)

cn指你要拿哪个位置的字符和i-1位置的字符去比，又可以指i-1位置字符的信息

因为处理完i位置，接下来要处理i+1位置，一上来就要使用i位置的信息去和cn+1位置信息比对，所以++cn

#### 时间复杂度估计

**str2长度m**

| 逻辑分支 | i(max->m) | i-cn  (max->m) |
| -------- | --------- | -------------- |
| 第一个   | 增        | 不变           |
| 第二个   | 不变      | 增             |
| 第三个   | 增        | 增             |

这两个量变化幅度2m，所以求解next数组时间复杂度是线性的

****

由于m不可能大于n，所以kmp整个时间复杂度$O(N)$

```cpp
#include<iostream>
#include<string>
#include<vector>
using namespace std;
class KMP {
public:
	int getIndexOf(string str1, string str2);
	vector<int>getNextArray(string ms);
};
int KMP::getIndexOf(string str1, string str2) {
	if (str1.size() == 0 || str2.size() == 0 || str1.max_size() < str2.size()) {
		return -1;
	}
	int i1 = 0, i2 = 0;
	vector<int>next(str2.size()); next = getNextArray(str2);
	while (i1 < str1.size() && i2 < str2.size()) {
		if (str1[i1] == str2[i2]) {
			i1++;
			i2++;
		}
		else if (next[i2] == -1) {
			i1++;
		}
		else {
			i2 = next[i2];
		}
	}
	return i2 == str2.size() ? i1 - i2 : -1;
}
vector<int> KMP::getNextArray(string ms) {
	if (ms.size() == 1) {
		vector<int>res{ -1 };
		return res;
	}
	vector<int>next(ms.size());
	next[0] = -1;
	next[1] = 0;
	int i = 2;
	int cn = 0;
	while (i < next.size()) {
		if (ms[i - 1] == ms[cn]) {
			next[i++] = ++cn;
		}
		else if (cn > 0) {
			cn = next[cn];
		}
		else {
			next[i++] = 0;
		}
	}
	return next;
}
int main() {
	KMP obj;
	string str1 = "hsdjkfahfd";
	string str2 = "jkf";
	cout << obj.getIndexOf(str1, str2);
}
```

## 例题

![image-20250608181623008](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250608181623008.png)
