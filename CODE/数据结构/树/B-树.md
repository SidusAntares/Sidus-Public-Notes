# B-树详解：原理与C++实现

## 1. B-树概述

B-树（B-Tree）是一种自平衡的树数据结构，广泛应用于数据库和文件系统中。它能够保持数据有序，并允许进行高效的搜索、顺序访问、插入和删除操作。

![image-20250531123013908](D:\All_Documents\note\programm\Sidus-Programme-Notes\编程\数据结构\树\image-20250531123013908.png)

### 1.1 B-树的特点

- 多路平衡搜索树
- 所有叶子节点位于同一层
- 每个节点包含多个键和子节点指针
- 保持数据有序
- 高度平衡，保证操作效率

==关键字个数满足$⌈\frac {m}{2}⌉−1≤k≤m−1$其中左边向上取整==

## 2. B-树的定义

一棵m阶的B-树具有以下性质：

1. 每个节点最多有m个子节点
2. 除根节点外，每个非叶子节点至少有⌈m/2⌉个子节点
3. 根节点至少有2个子节点（除非它是叶子节点）
4. 所有叶子节点位于同一层
5. 非叶子节点若有k个子节点，则包含k-1个键

## 3. B-树的操作原理

### 3.1 搜索操作

从根节点开始：
1. 在当前节点中查找目标键
2. 如果找到则返回
3. 如果未找到，找到合适的子节点继续搜索
4. 重复直到叶子节点

### 3.2 插入操作

1. 搜索合适的叶子节点插入
2. 如果叶子节点未满，直接插入
3. 如果叶子节点已满，进行分裂：
   - 将中间键提升到父节点
   - 分裂节点为两部分
4. 如果分裂导致父节点溢出，递归向上分裂

### 3.3 删除操作

1. 找到要删除的键
2. 如果是叶子节点：
   - 直接删除（如果节点仍有足够键）
   - 否则从兄弟节点借键或合并节点
3. 如果是内部节点：
   - 用前驱或后继替换
   - 递归删除前驱或后继

## 4. C++实现

以下是B-树的C++实现代码：

```cpp
#include <iostream>
#include <vector>
using namespace std;

// B-树节点类模板
template <typename T, int M>  // T为键类型，M为B-树的阶
class BTreeNode {
public:
    bool isLeaf;               // 标记是否为叶子节点
    vector<T> keys;            // 存储键的数组
    vector<BTreeNode*> children; // 存储子节点指针的数组
    
    // 构造函数，默认创建叶子节点
    BTreeNode(bool leaf = true) : isLeaf(leaf) {}
    
    // 析构函数，递归删除所有子节点
    ~BTreeNode() {
        for (auto child : children) {
            delete child;  // 递归删除子节点
        }
    }
};

// B-树类模板
template <typename T, int M>
class BTree {
private:
    BTreeNode<T, M>* root;      // 根节点指针
    const int minKeys = (M - 1) / 2; // 非根节点最少键数
    
    // 分裂子节点函数
    void splitChild(BTreeNode<T, M>* parent, int index) {
        // 获取需要分裂的子节点
        BTreeNode<T, M>* child = parent->children[index];
        // 创建新节点，继承子节点的叶子属性
        BTreeNode<T, M>* newNode = new BTreeNode<T, M>(child->isLeaf);
        
        // 将子节点的后半部分键移动到新节点
        newNode->keys.assign(child->keys.begin() + minKeys + 1, child->keys.end());
        
        // 如果不是叶子节点，还需要移动子节点指针
        if (!child->isLeaf) {
            newNode->children.assign(child->children.begin() + minKeys + 1, child->children.end());
            child->children.resize(minKeys + 1); // 调整子节点数量
        }
        
        // 提升中间键到父节点
        T middleKey = child->keys[minKeys];
        parent->keys.insert(parent->keys.begin() + index, middleKey);
        // 在父节点中插入新节点的指针
        parent->children.insert(parent->children.begin() + index + 1, newNode);
        
        // 调整子节点的键数量
        child->keys.resize(minKeys);
    }
    
    // 向非满节点插入键
    void insertNonFull(BTreeNode<T, M>* node, const T& key) {
        int i = node->keys.size() - 1; // 从最后一个键开始
        
        if (node->isLeaf) {
            // 如果是叶子节点，找到合适位置插入
            while (i >= 0 && key < node->keys[i]) {
                i--;  // 向前查找插入位置
            }
            node->keys.insert(node->keys.begin() + i + 1, key);
        } else {
            // 非叶子节点，找到合适的子节点
            while (i >= 0 && key < node->keys[i]) {
                i--;
            }
            i++; // 调整到正确的子节点索引
            
            // 检查子节点是否需要分裂
            if (node->children[i]->keys.size() == M - 1) {
                splitChild(node, i); // 分裂子节点
                // 分裂后可能需要调整插入位置
                if (key > node->keys[i]) {
                    i++;
                }
            }
            
            // 递归插入到子节点
            insertNonFull(node->children[i], key);
        }
    }
    
    // 合并两个子节点
    void mergeChildren(BTreeNode<T, M>* parent, int index) {
        BTreeNode<T, M>* left = parent->children[index];
        BTreeNode<T, M>* right = parent->children[index + 1];
        
        // 将父节点的键下移到左子节点
        left->keys.push_back(parent->keys[index]);
        
        // 合并右子节点的键到左子节点
        left->keys.insert(left->keys.end(), right->keys.begin(), right->keys.end());
        
        // 如果不是叶子节点，还需要合并子节点指针
        if (!left->isLeaf) {
            left->children.insert(left->children.end(), right->children.begin(), right->children.end());
        }
        
        // 从父节点中删除被下移的键和右子节点指针
        parent->keys.erase(parent->keys.begin() + index);
        parent->children.erase(parent->children.begin() + index + 1);
        
        // 删除右子节点
        delete right;
    }
    
    // 从左兄弟节点借一个键
    void borrowFromLeft(BTreeNode<T, M>* parent, int index) {
        BTreeNode<T, M>* child = parent->children[index];
        BTreeNode<T, M>* sibling = parent->children[index - 1];
        
        // 将父节点的键下移到子节点开头
        child->keys.insert(child->keys.begin(), parent->keys[index - 1]);
        
        // 将兄弟节点的最后一个键上移到父节点
        parent->keys[index - 1] = sibling->keys.back();
        sibling->keys.pop_back();
        
        // 如果不是叶子节点，还需要移动子节点指针
        if (!child->isLeaf) {
            child->children.insert(child->children.begin(), sibling->children.back());
            sibling->children.pop_back();
        }
    }
    
    // 从右兄弟节点借一个键
    void borrowFromRight(BTreeNode<T, M>* parent, int index) {
        BTreeNode<T, M>* child = parent->children[index];
        BTreeNode<T, M>* sibling = parent->children[index + 1];
        
        // 将父节点的键下移到子节点末尾
        child->keys.push_back(parent->keys[index]);
        
        // 将兄弟节点的第一个键上移到父节点
        parent->keys[index] = sibling->keys.front();
        sibling->keys.erase(sibling->keys.begin());
        
        // 如果不是叶子节点，还需要移动子节点指针
        if (!child->isLeaf) {
            child->children.push_back(sibling->children.front());
            sibling->children.erase(sibling->children.begin());
        }
    }
    
    // 删除内部节点中的键
    void deleteInternalNode(BTreeNode<T, M>* node, int index) {
        T key = node->keys[index]; // 要删除的键
        
        // 尝试从前驱节点获取替代键
        BTreeNode<T, M>* leftChild = node->children[index];
        if (leftChild->keys.size() > minKeys) {
            T predecessor = getPredecessor(leftChild); // 获取前驱
            node->keys[index] = predecessor; // 用前驱替换要删除的键
            deleteKey(leftChild, predecessor); // 递归删除前驱
            return;
        }
        
        // 尝试从后继节点获取替代键
        BTreeNode<T, M>* rightChild = node->children[index + 1];
        if (rightChild->keys.size() > minKeys) {
            T successor = getSuccessor(rightChild); // 获取后继
            node->keys[index] = successor; // 用后继替换要删除的键
            deleteKey(rightChild, successor); // 递归删除后继
            return;
        }
        
        // 如果前后节点键数都不足，则合并子节点
        mergeChildren(node, index);
        deleteKey(leftChild, key); // 递归删除键
    }
    
    // 获取子树中的最大键(前驱)
    T getPredecessor(BTreeNode<T, M>* node) {
        // 一直向右下查找，直到叶子节点
        while (!node->isLeaf) {
            node = node->children.back();
        }
        return node->keys.back(); // 返回最后一个键
    }
    
    // 获取子树中的最小键(后继)
    T getSuccessor(BTreeNode<T, M>* node) {
        // 一直向左下查找，直到叶子节点
        while (!node->isLeaf) {
            node = node->children.front();
        }
        return node->keys.front(); // 返回第一个键
    }
    
    // 删除键的核心函数
    void deleteKey(BTreeNode<T, M>* node, const T& key) {
        int index = 0;
        // 找到键的位置或应该继续搜索的子节点
        while (index < node->keys.size() && key > node->keys[index]) {
            index++;
        }
        
        // 如果找到要删除的键
        if (index < node->keys.size() && key == node->keys[index]) {
            if (node->isLeaf) {
                // 叶子节点直接删除
                node->keys.erase(node->keys.begin() + index);
            } else {
                // 内部节点需要特殊处理
                deleteInternalNode(node, index);
            }
        } else {
            // 键不存在于当前节点
            if (node->isLeaf) {
                return; // 叶子节点中没有找到，直接返回
            }
            
            // 判断是否是最后一个子节点
            bool lastChild = (index == node->children.size());
            BTreeNode<T, M>* child = node->children[index];
            
            // 如果子节点键数不足，需要调整
            if (child->keys.size() == minKeys) {
                // 尝试从左兄弟借一个键
                if (index > 0 && node->children[index - 1]->keys.size() > minKeys) {
                    borrowFromLeft(node, index);
                }
                // 尝试从右兄弟借一个键
                else if (index < node->children.size() - 1 && node->children[index + 1]->keys.size() > minKeys) {
                    borrowFromRight(node, index);
                }
                // 无法借键，需要合并
                else {
                    if (index != node->children.size() - 1) {
                        mergeChildren(node, index);
                    } else {
                        mergeChildren(node, index - 1);
                        index--; // 合并后调整索引
                    }
                }
            }
            
            // 递归删除
            deleteKey(node->children[index], key);
        }
    }
    
public:
    // 构造函数，初始化空树
    BTree() : root(nullptr) {}
    
    // 析构函数，删除整棵树
    ~BTree() {
        if (root) {
            delete root; // 递归删除所有节点
        }
    }
    
    // 搜索键是否存在
    bool search(const T& key) const {
        if (!root) return false; // 空树返回false
        
        BTreeNode<T, M>* current = root;
        while (current) {
            int i = 0;
            // 在当前节点中查找键
            while (i < current->keys.size() && key > current->keys[i]) {
                i++;
            }
            
            // 如果找到键
            if (i < current->keys.size() && key == current->keys[i]) {
                return true;
            }
            
            // 如果是叶子节点且没找到，返回false
            if (current->isLeaf) {
                return false;
            }
            
            // 继续在子节点中搜索
            current = current->children[i];
        }
        
        return false;
    }
    
    // 插入键
    void insert(const T& key) {
        if (!root) {
            // 空树，创建根节点(叶子节点)
            root = new BTreeNode<T, M>(true);
            root->keys.push_back(key);
            return;
        }
        
        // 如果根节点已满，需要分裂
        if (root->keys.size() == M - 1) {
            // 创建新的根节点
            BTreeNode<T, M>* newRoot = new BTreeNode<T, M>(false);
            newRoot->children.push_back(root);
            splitChild(newRoot, 0); // 分裂原根节点
            root = newRoot; // 更新根节点
        }
        
        // 插入到非满节点
        insertNonFull(root, key);
    }
    
    // 删除键
    void remove(const T& key) {
        if (!root) return; // 空树直接返回
        
        deleteKey(root, key); // 递归删除
        
        // 如果根节点没有键了且不是叶子节点，降低树的高度
        if (root->keys.empty() && !root->isLeaf) {
            BTreeNode<T, M>* oldRoot = root;
            root = root->children[0]; // 子节点成为新根
            oldRoot->children.clear(); // 清除指针避免重复删除
            delete oldRoot; // 删除原根节点
        }
    }
    
    // 打印树结构
    void print() const {
        if (root) {
            printNode(root, 0); // 从根节点开始打印
        }
    }
    
private:
    // 递归打印节点
    void printNode(BTreeNode<T, M>* node, int level) const {
        // 打印当前层级和键
        cout << "Level " << level << ": ";
        for (auto key : node->keys) {
            cout << key << " ";
        }
        cout << endl;
        
        // 递归打印子节点
        if (!node->isLeaf) {
            for (auto child : node->children) {
                printNode(child, level + 1);
            }
        }
    }
};

// 测试代码
int main() {
    BTree<int, 3> tree; // 创建一个3阶B-树
    
    // 插入测试
    tree.insert(10);
    tree.insert(20);
    tree.insert(5);
    tree.insert(6);
    tree.insert(12);
    tree.insert(30);
    tree.insert(7);
    tree.insert(17);
    
    cout << "B-Tree after insertion:" << endl;
    tree.print();
    
    // 搜索测试
    cout << "\nSearching for 6: " << (tree.search(6) ? "Found" : "Not found") << endl;
    cout << "Searching for 15: " << (tree.search(15) ? "Found" : "Not found") << endl;
    
    // 删除测试
    tree.remove(6);
    tree.remove(12);
    tree.remove(17);
    
    cout << "\nB-Tree after deletion:" << endl;
    tree.print();
    
    return 0;
}
```

## 5. 实现说明

1. **节点结构**：每个节点包含一个键数组和一个子节点指针数组
2. **分裂操作**：当节点满时，将中间键提升到父节点，分裂为两个节点
3. **插入操作**：递归找到合适的叶子节点插入，必要时分裂节点
4. **删除操作**：处理三种情况（叶子节点、内部节点、合并节点）
5. **平衡维护**：通过借键和合并操作保持B-树性质

## 6. 复杂度分析

- **搜索**：O(log n)
- **插入**：O(log n)
- **删除**：O(log n)

B-树通过保持高度平衡和节点填充度，确保了高效的磁盘I/O操作，特别适合大规模数据存储系统。