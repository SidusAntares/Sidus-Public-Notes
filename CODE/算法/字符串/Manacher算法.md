# `Manacher`算法

最初用来处理处理字符串最长回文子串的问题，但其中每一个位置的最长回文半径一信息可以用于其他题

## 一、概念

### 1.最长回文子串

最长+回文+连续

### 2.回文直径与回文半径

以一个字符为中心向左右两边扩时，扩出的整个区域大小叫回文直径，一般的长度叫做回文半径（四舍五入）
例如直径7，半径4

### 3.回文半径数组

在扩的过程将每个位置得到的回文半径记下来，得到一个回文半径数组，从左往右依次求好

### 4.之前扩的所有位置中所到达的最右回文右边界

开始默认这个值R为-1，只要扩出来的右边界比记录的值大就更新，否则不动，只增不减

### 5.值R对应的中心点位置C

开始默认C为-1

## 二、解法

### 经典解法

做字符串前后及每两个字符中间加一个特殊字符，遍历，每个字符做一次对称轴，向左右两边扩，统计每个位置对应回文子串长度，除以2后得到在原字符串对应的子串长度，保证奇数偶数都能处理

==特殊字符不要求是原字符串没出现过的字符==，如果特殊字符算虚的，原字符串字符算实的，根本不会影响到，一直是实碰实，虚碰虚。
因此没有任何时候，虚的与实的比

时间复杂度$O(n^2)$,最差情况整个字符串所有字符相同，每次都扩到左边界或者有边界，以中点为中心，两个等差数列。

`Manacher`处理流程与经典一样，但有加速，与`KMP`有点像

### `Manacher`

#### 第一种情况

**中心点位置没在最右回文右边界里**

这种情况没有优化，就是往两边暴力扩

#### 第二种情况

**中心点在回文右边界内部**
又有概念叫取得最有回文右边界时的中心点c，即此时位置即此时中心点位置为i，因此就一定有c在i的左侧，回文右边界R在i的右侧，c到R是回文右半径，那么相应的一定存在回文左半径，那么R关于c对称点L，i关于c对称点i‘。

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611104703817.png" alt="image-20250611104703817" style="zoom:50%;" />

##### 1）i’的回文区域在L到R里

形如下图

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611104855913.png" alt="image-20250611104855913" style="zoom:50%;" />

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105020231.png" alt="image-20250611105020231" style="zoom: 33%;" />

> 图中省略两个字符中间 加的特殊字符

**那么此时i的回文半径一定是与i‘一样的**

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105213776.png" alt="image-20250611105213776" style="zoom:50%;" />

证明：由于到R是一个大的回文区域，关于c对称，那么i’的回文区域是i回文区域的逆序，回文串的逆序也是回文串，因此i位置的回文半径至少是i‘这么大

i’回文区域外前一个字符与后一个字符一定不同，由对称（这些字符在大的回文区域里面），i回文区域外前一个字符与后一个字符一定也不同，因此两者回文半径相同

##### 2）i‘的回文区域有一部分已经在LR外面

形如下图

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105404992.png" alt="image-20250611105404992" style="zoom:50%;" />

**此时i位置的回文半径就是i到R这一段**，即：

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105701015.png" alt="image-20250611105701015" style="zoom:50%;" />

证明：

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105725623.png" alt="image-20250611105725623" style="zoom:50%;" />

R关于i位置对称是R‘，L关于i’位置对称是L‘

设关于i’位置对称得到的LL‘区域的叫作甲，关于i位置对称得到的R’R区域叫作乙，甲前一个字符叫作X，后一个字符叫做Y，乙前一个字符叫作Z，后一个字符叫作P。

由于X、Y都在i’的对称区域内，因此X=Y，又由于在以c为中心点的回文区域中，那么X=Y=Z，由于P不在大回文区域中，因此P不等于X也不等于Z，即证

##### 3）i‘的回文区域左边界与L重合

形如下图：

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611105907055.png" alt="image-20250611105907055" style="zoom:50%;" />

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611110003417.png" alt="image-20250611110003417" style="zoom:50%;" />

没有彻底在大回文区域内部，也没有部分在外面

L到R范围内的区域不需要验，但不确定i的回文区域能不能达到更远

这种情况有个小加速，i位置的回文半径大于等于i’，但并不能直接得出i位置的回文半径，需要继续往下扩，由于是在一定基础上往下扩，故有个小加速

#### 实现

##### 伪代码

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611110927139.png" alt="image-20250611110927139" style="zoom:80%;" />

##### 估计时间复杂度

每个位置求答案时，如果有扩的过程最多失败一次，第二种情况的一二分支没有扩的过程，失败零次。因此因为扩失败的代价整体就是$O(N)$

| 分支             | i    | R    |
| ---------------- | ---- | ---- |
| 第一种情况       | 增   | 增   |
| 第二种情况一分支 | 增   | -    |
| 第二种情况二分支 | 增   | -    |
| 第二种情况三分支 | 增   | 增   |

i、R最大都是N，每次扩R都会变大，R变大的幅度就是阔成功的次数，失败的次数是可以估计出来$O(N)$的，所以整个的循环是$O(N)$的复杂度

##### 代码

插入特殊字符，处理成特殊字符串

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611111008445.png" alt="image-20250611111008445" style="zoom:80%;" />

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611111139903.png" alt="image-20250611111139903" style="zoom:80%;" />

此处R是上文R再右一个位置，原来表示有效区最后一个位置，此时表示该位置再往下的终止位置，即从左开右闭变成左开右开

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611111301869.png" alt="image-20250611111301869" style="zoom: 33%;" />

```java
pArr[i]=R>i?Math.min(pArr[2*C-i],R-i):1;
```

将所有情况做一个汇总，都有个至少不用验的区域，如果R>i不成立，那么就是第一种情况，至少不要验的区域长度1，即自己；如果成立就是第二种情况，`pArr[2*C-i]` 就是i‘位置，如果是第一种小情况，那么`pArr[2*C-i]` 会更小，如果是第二个或者第三个小情况，R-I更小，

<img src="D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\算法\字符串\image-20250611111900715.png" alt="image-20250611111900715" style="zoom:80%;" />

对第二种情况一二小情况即使往外扩扩一次也就会失败，因此用更综合的写法，时间复杂度没有改变而代码变得更短
最后一句，因为处理串的半径减一就是原串长度

**回文半径数组对该算法来说是最关键的**

## 三、实现

```cpp
#include<iostream>
#include<string>
#include<vector>
using namespace std;
string manacher_string(const string& s){
    string res(2*s.size()+1,0);int index = 0;
    for(int i=0;i<res.size();i++)res[i]=(i&1)==0?'#':s[index++];
    return res;
}
int manacher(const string& s){
    if (s.empty())return 0;
    string str=manacher_string(s);
    int c=-1,r=-1,max_ans=0;
    vector<int>vec(str.size(),1);
    for(int i=0;i<str.size();i++){
        vec[i]=r>i?min(vec[2*c-i],r-i):1;
        while (i+vec[i]<str.size()&&i-vec[i]>=0&&str[i-vec[i]]==str[i+vec[i]])vec[i]++;//注意越界问题
        if (i+vec[i]>r){
            r=i+vec[i];
            c=i;
        }
        max_ans=max(max_ans,vec[i]);
    }
    return max_ans-1;
}
int main(){
    string s;
    cin>>s;
    cout<<manacher(s)<<endl;
}
```

