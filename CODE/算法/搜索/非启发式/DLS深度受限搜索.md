**DLS（深度受限搜索）**

#### **原理**  
- **目标**：在**有限深度**内进行DFS，避免无限递归。  
- **核心机制**：  
  - 设置深度限制 \( l \)，递归搜索时深度每层减1，达到 \( l \) 时终止。  
  - **不完备**（若解深度 \( d > l \)）且**非最优**（可能错过更优解）。  
- **应用**：常用于IDS的子过程或已知解深度范围的问题。

#### **C++实现**  
```cpp
bool dls(const unordered_map<string, vector<string>>& graph, 
         const string& current, const string& goal, int limit, 
         unordered_map<string, string>& came_from) {
    if (current == goal) return true;
    if (limit <= 0) return false;

    for (const string& neighbor : graph.at(current)) {
        came_from[neighbor] = current;
        if (dls(graph, neighbor, goal, limit - 1, came_from)) {
            return true;
        }
    }
    return false;
}
```