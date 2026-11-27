`<algorithm>`是C++标准库中的一个非常重要的头文件，它提供了大量基于迭代器的非成员模板函数，用于执行各种算法操作。以下是对`<algorithm>`中一些常用函数的详细介绍：

### 一、排序和关系操作

1. **sort**
   - 功能：对指定范围内的元素进行升序排序。
   - 用法：`sort(first, last)`，其中`first`和`last`是迭代器，表示要排序的范围。

2. **stable_sort**
   - 功能：在保持相等元素的相对顺序的情况下对指定范围内的元素进行排序。
   - 用法：`stable_sort(first, last)`。

3. **partial_sort**
   - 功能：对范围内的元素进行部分排序，使得前部分是最小的，但不保证顺序。
   - 用法：`partial_sort(first, middle, last)`，其中`middle`表示排序后前部分元素的末尾位置。

4. **nth_element**
   - 功能：对范围内的元素进行分区，使得第n个元素是第n小的元素，不保证其他元素的顺序。
   - 用法：`nth_element(first, nth, last)`。

5. **lower_bound**
   - 功能：在有序范围内查找第一个不小于指定值的元素。
   - 用法：`lower_bound(first, last, value)`。

6. **upper_bound**
   - 功能：在有序范围内查找第一个大于指定值的元素。
   - 用法：`upper_bound(first, last, value)`。

7. **binary_search**
   - 功能：在有序范围内使用二分查找来查找指定值。
   - 用法：`binary_search(first, last, value)`。

8. **equal_range**
   - 功能：在有序序列中确定给定元素可以插入的最大和最小位置范围。
   - 用法：`equal_range(first, last, value)`。

9. **lexicographical_compare**
   - 功能：比较两个序列的字典序。
   - 用法：`lexicographical_compare(first1, last1, first2, last2)`。

### 二、非修改性顺序操作

1. **find**
   - 功能：在范围内查找指定值，返回第一个匹配元素的迭代器。
   - 用法：`find(first, last, value)`。

2. **find_if**
   - 功能：在范围内找出符合某谓词的第一个元素。
   - 用法：`find_if(first, last, pred)`，其中`pred`是谓词函数或函数对象。

3. **find_if_not**
   - 功能：在范围内找出不符合某谓词的第一个元素。
   - 用法：`find_if_not(first, last, pred)`。

4. **find_end**
   - 功能：在范围内找出子序列的最后一次出现位置。
   - 用法：`find_end(first1, last1, first2, last2)`。

5. **find_first_of**
   - 功能：在范围内找出第一次出现指定值集中的值。
   - 用法：`find_first_of(first1, last1, first2, last2)`。

6. **adjacent_find**
   - 功能：在范围内找出相邻的一对值。
   - 用法：`adjacent_find(first, last)`或`adjacent_find(first, last, pred)`。

7. **count**
   - 功能：在范围内计算指定值的出现次数。
   - 用法：`count(first, last, value)`。

8. **count_if**
   - 功能：在范围内计算与某谓词匹配的次数。
   - 用法：`count_if(first, last, pred)`。

9. **mismatch**
   - 功能：找出两个序列相异的第一个元素。
   - 用法：`mismatch(first1, last1, first2)`或`mismatch(first1, last1, first2, pred)`。

10. **equal**
    - 功能：判断两个序列中的对应元素是否都相同。
    - 用法：`equal(first1, last1, first2)`或`equal(first1, last1, first2, pred)`。

11. **search**
    - 功能：在范围内找出一子序列的第一次出现位置。
    - 用法：`search(first1, last1, first2, last2)`或`search(first1, last1, first2, last2, pred)`。

12. **search_n**
    - 功能：在范围内找出一值的连续n次出现位置。
    - 用法：`search_n(first, last, count, value)`或`search_n(first, last, count, value, pred)`。

### 三、可变顺序操作

1. **copy**
   - 功能：从序列的第一个元素起进行复制。
   - 用法：`copy(first, last, d_first)`，其中`d_first`是目标序列的起始迭代器。

2. **copy_backward**
   - 功能：从序列的最后一个元素起进行复制。
   - 用法：`copy_backward(first, last, d_last)`，其中`d_last`是目标序列的末尾迭代器（复制后的末尾位置）。

3. **swap**
   - 功能：交换两个元素或两个范围内的元素。
   - 用法：`swap(a, b)`或`swap_ranges(first1, last1, first2)`。

4. **transform**
   - 功能：将某操作应用于指定范围的每个元素。
   - 用法：`transform(first, last, d_first, unary_op)`或`transform(first1, last1, first2, d_first, binary_op)`。

5. **replace**
   - 功能：用一个给定值替换一些值。
   - 用法：`replace(first, last, old_value, new_value)`。

6. **replace_if**
   - 功能：替换满足谓词的一些元素。
   - 用法：`replace_if(first, last, pred, new_value)`。

7. **replace_copy**
   - 功能：复制序列时用一给定值替换元素。
   - 用法：`replace_copy(first, last, d_first, old_value, new_value)`。

8. **replace_copy_if**
   - 功能：复制序列时替换满足谓词的元素。
   - 用法：`replace_copy_if(first, last, d_first, pred, new_value)`。

9. **fill**
    - 功能：在某区间内填充某个值。
    - 用法：`fill(first, last, value)`。

10. **fill_n**
    - 功能：用一给定值取代前n个元素。
    - 用法：`fill_n(first, n, value)`。

11. **generate**
    - 功能：用一操作的结果取代所有元素。
    - 用法：`generate(first, last, gen)`，其中`gen`是生成器函数或函数对象。

12. **generate_n**
    - 功能：用一操作的结果取代前n个元素。
    - 用法：`generate_n(first, n, gen)`。

13. **remove**
    - 功能：删除具有给定值的元素（实际是移动到末尾，并返回新末尾迭代器）。
    - 用法：`remove(first, last, value)`。

14. **remove_if**
    - 功能：删除满足谓词的元素。
    - 用法：`remove_if(first, last, pred)`。

15. **remove_copy**
    - 功能：复制序列时删除具有给定值的元素。
    - 用法：`remove_copy(first, last, d_first, value)`。

16. **remove_copy_if**
    - 功能：复制序列时删除满足谓词的元素。
    - 用法：`remove_copy_if(first, last, d_first, pred)`。

17. **unique**
    - 功能：删除相邻的重复元素。
    - 用法：`unique(first, last)`。

18. **unique_copy**
    - 功能：复制序列时删除相邻的重复元素。
    - 用法：`unique_copy(first, last, d_first)`。

19. **reverse**
    - 功能：反转元素的次序。
    - 用法：`reverse(first, last)`。

20. **reverse_copy**
    - 功能：复制序列时反转元素的次序。
    - 用法：`reverse_copy(first, last, d_first)`。

21. **rotate**
    
    `std::rotate` 函数用于重新排列给定范围内的元素，使得某个“旋转点”之前的元素被移动到范围的末尾，而该点之后的元素则被移动到范围的开始部分。这种操作不会改变范围内元素的相对顺序，只是将它们重新分布。
    
    `std::rotate` 的函数签名通常如下：
    
    ```cpp
    template< class ForwardIterator >
    void rotate( ForwardIterator first, ForwardIterator middle, ForwardIterator last );
    ```
    
    - `first`：指向要旋转的序列的起始位置的迭代器。
    - `middle`：指向旋转点的迭代器，即该点之前的元素将被移动到序列的末尾。
    - `last`：指向要旋转的序列的结束位置的迭代器（不包括此位置的元素）。
    
    例如，假设我们有一个包含字符的向量 `vec`，其内容为 `{'a', 'b', 'c', 'd', 'e'}`。如果我们调用 `std::rotate(vec.begin(), vec.begin() + 3, vec.end())`，那么 `vec` 的内容将被重新排列为 `{'c', 'd', 'e', 'a', 'b'}`。在这里，`vec.begin() + 3` 是旋转点，它指向元素 `'c'`。
    
    `std::rotate` 算法通常通过三次反转来实现：首先反转从 `first` 到 `middle` 的部分，然后反转从 `middle` 到 `last` 的部分，最后反转整个从 `first` 到 `last` 的范围。这种方法不需要额外的存储空间，因为它是在原地（in-place）进行的。
    
    下面是一个使用 `std::rotate` 的简单示例：
    
    ```cpp
    #include <iostream>
    #include <algorithm>
    #include <vector>
     
    int main() {
        std::vector<char> vec = {'a', 'b', 'c', 'd', 'e'};
     
        // 旋转向量，使得 'c' 成为第一个元素
        std::rotate(vec.begin(), vec.begin() + 2, vec.end());
     
        // 输出旋转后的向量
        for (char c : vec) {
            std::cout << c << ' ';
        }
        std::cout << std::endl;
     
        return 0;
    }
    ```
    
    然而，请注意上面的示例中有一个错误：旋转点应该是 `vec.begin() + 3` 而不是 `vec.begin() + 2`，如果我们想要 `'c'` 成为第一个元素的话（如之前的描述）。正确的代码应该是：
    
    ```cpp
    cpp复制代码
    
    std::rotate(vec.begin(), vec.begin() + 3, vec.end());
    ```
    
    这将输出 `c d e a b`，正如我们之前所期望的。在编写代码时，请确保旋转点是正确的，以便得到您想要的结果。