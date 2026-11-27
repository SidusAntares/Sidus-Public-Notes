**3. IDS（迭代加深搜索）**

#### **原理**  
- **目标**：结合DFS的**空间效率**和BFS的**完备性**，通过**逐步增加深度限制**重复调用DLS。  
- **核心机制**：  
  - 从 \( l=1 \) 开始迭代，每次执行DLS直到找到解或遍历完状态空间。  
  - **最优性**：无权图中等价于BFS。  
- **复杂度**：  
  - 时间：\( O(b^d) \)（与BFS同阶，但常数因子更高）。  
  - 空间：\( O(bd) \)（仅存储当前路径）。

#### **C++实现**  
```cpp
vector<string> ids(const unordered_map<string, vector<string>>& graph, 
                  const string& start, const string& goal) {
    unordered_map<string, string> came_from;
    for (int depth = 0; ; depth++) {
        came_from.clear();
        came_from[start] = "";
        if (dls(graph, start, goal, depth, came_from)) {
            vector<string> path;
            for (string node = goal; node != ""; node = came_from[node]) {
                path.push_back(node);
            }
            reverse(path.begin(), path.end());
            return path;
        }
    }
    return {};
}
```