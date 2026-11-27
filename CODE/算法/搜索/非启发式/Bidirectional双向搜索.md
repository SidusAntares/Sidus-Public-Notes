**4. Bidirectional（双向搜索）**
#### **原理**  
- **目标**：**同时从起点和目标点出发**，通过**正向和反向搜索**加速路径查找。  
- **核心机制**：  
  - 正向搜索（如BFS）从起点扩展，反向搜索（逆向操作）从目标扩展，直到路径相遇。  
  - **复杂度**：时间/空间均为 \( $O(b^{d/2})$ \)，显著优于单向搜索。  
- **限制**：需状态空间可双向遍历（如无向图或操作可逆）。

#### **C++实现（双向BFS）**  
```cpp
vector<string> bidirectional_bfs(const unordered_map<string, vector<string>>& graph, 
                               const string& start, const string& goal) {
    queue<string> q_start, q_goal;
    unordered_map<string, string> came_from_start, came_from_goal;
    unordered_set<string> visited_start, visited_goal;

    q_start.push(start);
    q_goal.push(goal);
    came_from_start[start] = "";
    came_from_goal[goal] = "";
    visited_start.insert(start);
    visited_goal.insert(goal);

    while (!q_start.empty() && !q_goal.empty()) {
        // 正向搜索
        string current_start = q_start.front();
        q_start.pop();
        for (const string& neighbor : graph.at(current_start)) {
            if (visited_goal.count(neighbor)) { // 相遇
                vector<string> path;
                for (string node = neighbor; node != ""; node = came_from_start[node]) {
                    path.push_back(node);
                }
                reverse(path.begin(), path.end());
                for (string node = came_from_goal[neighbor]; node != ""; node = came_from_goal[node]) {
                    path.push_back(node);
                }
                return path;
            }
            if (!visited_start.count(neighbor)) {
                visited_start.insert(neighbor);
                came_from_start[neighbor] = current_start;
                q_start.push(neighbor);
            }
        }

        // 反向搜索（代码类似，方向相反）
        // ...
    }
    return {};
}
```

---

### **总结对比**
| **算法**          | **原理**             | **最优性** | **完备性**        | **适用场景**       |
| ----------------- | -------------------- | ---------- | ----------------- | ------------------ |
| **UCS**           | 优先级队列按成本扩展 | 是         | 是                | 加权图最短路径     |
| **DLS**           | 限制深度的DFS        | 否         | 若 \( l \geq d \) | 已知解深度范围     |
| **IDS**           | 迭代增加深度的DLS    | 是         | 是                | 内存受限且需最优解 |
| **Bidirectional** | 双向BFS/A*加速搜索   | 是         | 是*               | 明确目标的大规模图 |

> *注：双向搜索的完备性依赖状态空间可逆性。