### Best-First Search

**（最佳优先搜索）**是一种启发式搜索算法，通过**评估函数（heuristic function）**优先扩展当前最有希望接近目标的节点，以高效寻找问题的最优解或可行解。以下是其核心原理、特点及实现细节：

---

### **1. 核心原理**
- **启发式驱动**：  
  使用启发式函数 \( h(n) \) 估计当前节点 \( n \) 到目标节点的代价（如欧氏距离、曼哈顿距离），每次选择 \( h(n) \) 最小的节点扩展。
- **贪心策略**：  
  仅依赖局部最优选择（即当前最小 \( h(n) \)），不回溯已探索路径，因此可能陷入局部最优。
- **数据结构**：  
  通过**优先级队列**（如最小堆）动态排序待扩展节点，确保每次优先处理最有希望的节点。

---

### **2. 算法步骤**
1. **初始化**：将起点加入优先级队列，记录其启发值 \( h(start) \)。
2. **循环扩展**：  
   - 取出队列中 \( h(n) \) 最小的节点 \( current \)。  
   - 若 \( current \) 是目标节点，返回路径；否则生成其邻居节点，计算它们的 \( h(n) \) 并加入队列。
3. **终止条件**：队列为空时表示无解。

---

### **3. 特点与优缺点**
- **优点**：  
  - **高效性**：相比BFS/DFS，显著减少搜索空间，尤其适用于目标明确的场景（如路径规划）。  
  - **灵活性**：启发式函数可根据问题定制（如距离、代价等）。
- **缺点**：  
  - **非最优性**：因贪心策略可能错过全局最优解。  
  - **依赖启发式**：若 \( h(n) \) 设计不合理，可能导致性能下降或无效搜索。

---

### **4. 与A*算法的区别**
- **评估函数**：  
  - Best-First：\( f(n) = h(n) \)（仅启发式）。  
  - A*：\( f(n) = g(n) + h(n) \)（结合实际代价 \( g(n) \) 和启发式）。  
- **最优性**：  
  - A*在 \( h(n) \) 可采纳（不高估真实代价）时保证最优，而Best-First不能。

---

### **5. C++实现示例**
```cpp
#include <iostream>
#include <queue>
#include <unordered_map>
#include <vector>
using namespace std;

struct Node {
    string id;
    int heuristic;
    bool operator<(const Node& other) const { return heuristic > other.heuristic; } // 最小堆
};

vector<string> bestFirstSearch(const unordered_map<string, vector<pair<string, int>>>& graph,
                              const string& start, const string& goal,
                              const unordered_map<string, int>& heuristics) {
    priority_queue<Node> pq;
    unordered_map<string, string> came_from;
    unordered_set<string> visited;

    pq.push({start, heuristics.at(start)});
    visited.insert(start);

    while (!pq.empty()) {
        Node current = pq.top();
        pq.pop();
        if (current.id == goal) break;

        for (const auto& neighbor : graph.at(current.id)) {
            string next = neighbor.first;
            if (visited.find(next) == visited.end()) {
                visited.insert(next);
                came_from[next] = current.id;
                pq.push({next, heuristics.at(next)});
            }
        }
    }

    // 回溯路径
    vector<string> path;
    for (string node = goal; node != ""; node = came_from[node]) {
        path.push_back(node);
    }
    reverse(path.begin(), path.end());
    return path;
}
```
**说明**：  
- `graph` 存储节点及其邻居（带边权），`heuristics` 存储各节点到目标的估计值。  
- 使用优先队列确保按 \( h(n) \) 排序，回溯路径时从目标反向追踪。

---

### **6. 应用场景**
- **路径规划**：如机器人导航、游戏AI寻路。  
- **资源调度**：选择最优任务分配路径。  
- **问题求解**：如拼图问题、逻辑推理。

---

### **总结**
Best-First Search通过启发式函数快速导向目标，适合对实时性要求高但最优性非绝对的问题。若需保证最优解，可结合A*算法。