**UCS（统一成本搜索）**

#### **原理**  
- **目标**：在加权图中找到从起点到目标节点的**最低成本路径**，是Dijkstra算法的变体（当启发函数 \( h(n)=0 \) 时等价）。  
- **核心机制**：  
  - 使用**优先级队列**（按路径成本 \( g(n) \) 排序），每次扩展当前累计成本最小的节点。  
  - 保证**最优性**（边权非负时）和**完备性**（有限状态空间）。  
- **复杂度**：  
  - 时间：\( $$O(b^{C^*/ε})$$ \)（\( $$C^*$$ \) 为最优解成本，\($$ ε$$ \) 为最小边权）。  
  - 空间：\( $O(b^{C^*/ε}$) \)（需存储所有已扩展节点）。

#### **C++实现**  
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <unordered_map>
using namespace std;

struct Node {
    string name;
    int cost;
    bool operator<(const Node& other) const { return cost > other.cost; } // 最小堆
};

vector<string> ucs(const unordered_map<string, vector<pair<string, int>>>& graph, 
                  const string& start, const string& goal) {
    priority_queue<Node> pq;
    unordered_map<string, int> cost_so_far;
    unordered_map<string, string> came_from;

    pq.push({start, 0});
    cost_so_far[start] = 0;
    came_from[start] = "";

    while (!pq.empty()) {
        Node current = pq.top();
        pq.pop();
        if (current.name == goal) break;

        for (const auto& neighbor : graph.at(current.name)) {
            string next = neighbor.first;
            int new_cost = cost_so_far[current.name] + neighbor.second;
            if (cost_so_far.find(next) == cost_so_far.end() || new_cost < cost_so_far[next]) {
                cost_so_far[next] = new_cost;
                pq.push({next, new_cost});
                came_from[next] = current.name;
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