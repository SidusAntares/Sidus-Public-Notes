### **迪杰斯特拉（Dijkstra）算法原理与C++实现**

#### **1. 算法原理**
迪杰斯特拉算法用于解决**单源最短路径问题**（SSSP），即从给定源点出发，计算到图中所有其他顶点的最短路径。其核心思想是**贪心策略**，通过逐步扩展已知最短路径的顶点集合来求解。算法步骤如下：

1. **初始化**：  
   - 设置源点到自身的距离为0（$d[s] = 0$），其他顶点距离为无穷大（$d[v] = \infty$）。  
   - 将所有顶点标记为未访问。

2. **迭代过程**：  
   - 从未访问的顶点中选择当前距离最小的顶点$u$，标记为已访问。  
   - 对$u$的所有邻接顶点$v$，进行松弛操作：  
     $$d[v] = \min(d[v], d[u] + w(u, v))$$  
     其中$w(u,v)$是边$(u,v)$的权重。

3. **终止条件**：  
   - 当所有顶点均被访问时，算法结束，$d[v]$即为源点到$v$的最短路径长度。

**特点**：  
- 仅适用于**边权非负**的图。  
- 时间复杂度：  
  - 朴素实现：$O(V^2)$（适合稠密图）。  
  - 优先队列优化：$O(E \log V)$（适合稀疏图）。
> [!important]
> 求最短路径经过的点时，通过回溯法实现，由于该算法“逐步扩展已知最短路径的顶点集合”，那么从一个点出发，回溯到其最短路径更新时，集合新扩展的点就是经过的点，重复过程，得到完整路径

---

#### **2. C++实现（邻接矩阵版本）**
```cpp
#include <iostream>
#include <vector>
#include <climits>
using namespace std;

#define V 6  // 顶点数

// 找到当前未访问顶点中距离最小的顶点
int minDistance(const vector<int>& dist, const vector<bool>& visited) {
    int min = INT_MAX, min_index;
    for (int v = 0; v < V; v++) {
        if (!visited[v] && dist[v] <= min) {
            min = dist[v];
            min_index = v;
        }
    }
    return min_index;
}

// 打印最短路径结果
void printSolution(const vector<int>& dist) {
    cout << "顶点\t最短距离" << endl;
    for (int i = 0; i < V; i++)
        cout << i << "\t" << dist[i] << endl;
}

// Dijkstra算法主函数
void dijkstra(int graph[V][V], int src) {
    vector<int> dist(V, INT_MAX);  // 存储最短距离
    vector<bool> visited(V, false);  // 标记顶点是否已访问

    dist[src] = 0;  // 源点距离初始化为0

    for (int count = 0; count < V - 1; count++) {
        int u = minDistance(dist, visited);  // 选择当前最小距离顶点
        visited[u] = true;

        // 更新邻接顶点的距离
        for (int v = 0; v < V; v++) {
            if (!visited[v] && graph[u][v] && dist[u] != INT_MAX && 
                dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v];
            }
        }
    }
    printSolution(dist);
}

int main() {
    // 邻接矩阵表示的图（无边用0表示）
    int graph[V][V] = {
        {0, 4, 0, 0, 0, 0},
        {4, 0, 8, 0, 0, 0},
        {0, 8, 0, 7, 0, 4},
        {0, 0, 7, 0, 9, 14},
        {0, 0, 0, 9, 0, 10},
        {0, 0, 4, 14, 10, 0}
    };

    dijkstra(graph, 0);  // 从顶点0开始计算
    return 0;
}
```

---

#### **3. 代码逐行解释**
1. **`minDistance`函数**：  
   - 遍历未访问顶点，返回当前距离最小的顶点索引。

2. **`printSolution`函数**：  
   - 输出每个顶点的最短距离。

3. **`dijkstra`函数**：  
   - **初始化**：`dist`数组记录距离，`visited`数组标记访问状态。  
   - **主循环**：  
     - 选择当前最小距离顶点`u`，标记为已访问。  
     - 对`u`的邻接顶点`v`，若通过`u`到`v`的路径更短，则更新`dist[v]`（松弛操作）。  

4. **主函数**：  
   - 定义图的邻接矩阵，调用`dijkstra`从顶点0开始计算。

---

#### **4. 示例输出**
对于示例图，输出结果为：
```
顶点  最短距离
0     0
1     4
2     12
3     19
4     21
5     16
```
表示从顶点0到其他顶点的最短距离。

---

#### **5. 优化版本（优先队列）**

```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <climits>
using namespace std;

typedef pair<int, int> pii; // {distance, node}

vector<int> dijkstra(const vector<vector<pii>>& graph, int start) {
    int n = graph.size();
    vector<int> dist(n, INT_MAX);
    priority_queue<pii, vector<pii>, greater<pii>> pq; // 最小堆
    
    dist[start] = 0;
    pq.emplace(0, start);

    while (!pq.empty()) {
        auto [cur_dist, u] = pq.top();
        pq.pop();
        
        // 跳过旧记录（懒惰删除）
        if (cur_dist > dist[u]) continue;
        
        for (auto& [v, weight] : graph[u]) {
            if (dist[v] > dist[u] + weight) {
                dist[v] = dist[u] + weight;
                pq.emplace(dist[v], v);
            }
        }
    }
    return dist;
}

int main() {
    // 示例图结构（邻接表）
    vector<vector<pii>> graph = {
        {{1, 4}, {2, 1}},  // 节点0的邻接节点及边权
        {{3, 2}},          // 节点1
        {{1, 2}, {3, 5}},  // 节点2
        {}                 // 节点3
    };

    auto dist = dijkstra(graph, 0); // 从节点0出发
    for (int i = 0; i < dist.size(); ++i) {
        cout << "Distance to node " << i << ": " << dist[i] << endl;
    }
    return 0;
}
```



#### **6. 优化版本（优先队列+链式前向星）**

以下是结合链式前向星和堆优化的Dijkstra算法完整实现，包含逐行注释和关键优化点说明：

```cpp
#include <iostream>
#include <cstring>
#include <queue>
#include <vector>
#include <climits>
using namespace std;

const int MAX_N = 1e5 + 10;  // 最大节点数
const int MAX_M = 2e5 + 10;  // 最大边数

struct Edge {
    int to;      // 边的终点
    int weight;  // 边权值
    int next;    // 同起点的下一条边索引（链式结构）
} edges[MAX_M];

int head[MAX_N];      // head[u]：节点u的第一条边索引
int dist[MAX_N];      // 存储起点到各点的最短距离
bool vis[MAX_N];      // 标记是否已确定最短路径（关键优化）
int edge_count;       // 当前边数计数器
int n, m, start;      // 节点数、边数、起点

// 添加边（链式前向星核心）
void addEdge(int u, int v, int w) {
    edges[++edge_count].to = v;        // 存储终点（边编号从1开始）
    edges[edge_count].weight = w;      // 存储边权
    edges[edge_count].next = head[u];  // 新边指向原第一条边（头插法）
    head[u] = edge_count;              // 更新头指针
}

// 优先队列节点（小根堆优化）
struct Node {
    int distance;    // 当前距离
    int vertex;      // 节点编号
    bool operator<(const Node& other) const {
        return distance > other.distance;  // 小根堆（距离小的优先）
    }
};

void dijkstra() {
    memset(dist, 0x3f, sizeof(dist));  // 初始化为无穷大（0x3f3f3f3f）
    memset(vis, false, sizeof(vis));   // 初始化访问标记（关键优化）
    dist[start] = 0;

    priority_queue<Node> pq;
    pq.push({0, start});

    while (!pq.empty()) {
        Node current = pq.top();
        pq.pop();
        int u = current.vertex;

        if (vis[u]) continue;  // 已确定最短路径则跳过（避免重复计算）
        vis[u] = true;         // 标记为已处理（关键优化）

        // 遍历u的所有邻接边（链式前向星遍历）
        for (int i = head[u]; i != 0; i = edges[i].next) {
            int v = edges[i].to;
            int w = edges[i].weight;
            
            // 松弛操作
            if (dist[v] > dist[u] + w) {
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});  // 允许重复入队（简化实现）
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(false);  // IO加速
    cin.tie(nullptr);

    cin >> n >> m >> start;
    memset(head, 0, sizeof(head));  // 初始化头指针

    // 输入边并构建链式前向星
    for (int i = 0; i < m; ++i) {
        int u, v, w;
        cin >> u >> v >> w;
        addEdge(u, v, w);
    }

    dijkstra();

    // 输出结果
    for (int i = 1; i <= n; ++i) {
        if (dist[i] == 0x3f3f3f3f) cout << INT_MAX << " ";
        else cout << dist[i] << " ";
    }

    return 0;
}
```

##### 关键优化点说明：
1. **链式前向星存储**  
   - 使用静态数组模拟邻接表，空间复杂度$O(m)$
   - `head[u]`指向节点`u`的第一条边，`next`字段形成链表结构

2. **堆优化（优先队列）**  
   - 时间复杂度从$O(n^2)$降至$O(m \log n)$
   - 小根堆确保每次取当前距离最小的节点

3. **访问标记数组`vis`**  
   - 避免重复处理节点，严格保证时间复杂度
   - 首次出队时即标记为已访问，后续跳过该节点

4. **松弛操作优化**  
   - 允许重复入队（简化`decrease-key`操作）
   - 通过`vis`数组过滤已处理的节点

5. **初始化技巧**  
   - 使用`0x3f3f3f3f`表示无穷大（满足`INF + INF`不溢出）

##### 典型输入输出：
**输入**：
```
4 5 1
1 2 5
1 3 2
2 4 1
3 4 7
3 2 1
```
**输出**：
```
0 3 2 4 
```

该实现适用于稀疏图（如$m < n^2$），在算法竞赛中可处理$n \leq 10^5$规模的数据。如需处理负权边，需改用SPFA算法。

---

#### **总结**
- **核心思想**：贪心策略 + 松弛操作。  
- **适用场景**：边权非负的图。  
- **扩展**：结合优先队列可进一步提升效率。