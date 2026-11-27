### **弗洛伊德算法（Floyd-Warshall）原理**
弗洛伊德算法用于求解**加权图中所有顶点对之间的最短路径**，支持负权边（但不能有负权环）。其核心思想是**动态规划**，通过逐步引入中间顶点来更新最短路径。算法的时间复杂度为$O(n^3)$，空间复杂度为$O(n^2)$。

#### **算法步骤**
1. **初始化距离矩阵**：`dist[i][j]`表示顶点$i$到$j$的直接距离，无边时设为$\infty$，自身到自身为0。
2. **动态规划更新**：对每个中间顶点$k$，检查是否通过$k$能缩短$i$到$j$的路径：
   $$
   dist[i][j] = \min(dist[i][j], dist[i][k] + dist[k][j])
   $$
3. **迭代完成**：最终`dist[i][j]`即为$i$到$j$的最短路径。

---

### **C++实现（带逐行注释）**
```cpp
#include <iostream>
#include <vector>
#include <climits>
using namespace std;

void floydWarshall(vector<vector<int>>& graph) {
    int V = graph.size();
    vector<vector<int>> dist = graph; // 复制初始距离矩阵

    // 三重循环：k为中间顶点，i为起点，j为终点
    for (int k = 0; k < V; k++) {
        for (int i = 0; i < V; i++) {
            for (int j = 0; j < V; j++) {
                // 避免溢出且检查是否可松弛
                if (dist[i][k] != INT_MAX && dist[k][j] != INT_MAX 
                    && dist[i][j] > dist[i][k] + dist[k][j]) {
                    dist[i][j] = dist[i][k] + dist[k][j];
                }
            }
        }
    }

    // 输出最短路径矩阵
    cout << "最短路径矩阵:\n";
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < V; j++) {
            if (dist[i][j] == INT_MAX) cout << "INF ";
            else cout << dist[i][j] << " ";
        }
        cout << endl;
    }
}

int main() {
    // 示例图的邻接矩阵（INF表示不可达）
    vector<vector<int>> graph = {
        {0, 5, INT_MAX, 10},
        {INT_MAX, 0, 3, INT_MAX},
        {INT_MAX, INT_MAX, 0, 1},
        {INT_MAX, INT_MAX, INT_MAX, 0}
    };

    floydWarshall(graph);
    return 0;
}
```

#### **代码逐行解释**
1. **初始化**：`dist`矩阵初始化为图的邻接矩阵，`INT_MAX`表示无穷大。
2. **三重循环**：
   - **外层循环（k）**：依次将每个顶点作为中间点。
   - **中层循环（i）**：遍历所有起点。
   - **内层循环（j）**：遍历所有终点，检查通过`k`是否能缩短路径。
3. **松弛操作**：若`dist[i][k] + dist[k][j]`比当前路径更短，则更新`dist[i][j]`。
4. **输出结果**：打印最终的最短路径矩阵。

---

### **示例输出**
对于输入图：
```
0       5       INF     10
INF     0       3       INF
INF     INF     0       1
INF     INF     INF     0
```
输出结果为：
```
最短路径矩阵:
0 5 8 9 
INF 0 3 4 
INF INF 0 1 
INF INF INF 0 
```
表示顶点0到2的最短路径为8（0→1→2），顶点1到3的最短路径为4（1→2→3）。