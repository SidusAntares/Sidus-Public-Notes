# Prim算法与Kruskal算法介绍

## 1. **Prim算法**

**用途**：用于在加权无向连通图中找到**最小生成树（MST）**，即包含所有顶点且边权值之和最小的树。
 **核心思想**：贪心策略。从任意顶点开始，每次选择连接当前生成树与未选顶点的最小权值边，逐步扩展生成树。
 **时间复杂度**：

- 邻接矩阵：$O(V^2)$
- 优先队列（二叉堆）+邻接表：$O(E \log V)$

## 2. **Kruskal算法**

**用途**：同样用于求解最小生成树，但通过边的贪心选择实现。
 **核心思想**：按边权值从小到大排序，依次选择不形成环的边，直到生成树包含所有顶点。
 **时间复杂度**：$O(E \log E)$（主要来自排序步骤）。
 **关键工具**：并查集（Union-Find）用于高效判断环。

# 关键区别：

- **选择方式**：Prim基于顶点扩展，Kruskal基于边选择。
- **适用场景**：Prim适合稠密图，Kruskal适合稀疏图。

------

# C++实现

## 1. **Prim算法实现（邻接表 + 优先队列）**

```cpp
#include<iostream>
#include<vector>
#include<climits>
#include<queue>
using namespace std;
void prim(const vector<vector<pair<int,int>>>&adj){
    int size=adj.size();
    priority_queue<pair<int,int>,vector<pair<int,int> >,greater< > >q;//{weight,vertex}
    vector<int>parent(size,-1),dist(size,INT_MAX);
    vector<bool>vis(size,false);
    dist[0]=0;q.emplace(0,0);
    while(!q.empty()){
        int u=q.top().second;q.pop();
        if(vis[u])continue;
        vis[u]=true;
        for(auto edge:adj[u]){
            auto[w,v]=edge;
            if (!vis[v]&&dist[v]>w){
                dist[v]=w;
                parent[v]=u;
                q.emplace(dist[v],v);
            }
        }
    }
    for (int i=0;i<size;i++)cout<<parent[i]<<" "<<i<<endl;
}
```

这段代码实现了Prim算法来求解加权无向图的最小生成树（MST）。以下是代码的详细解释：

### 1. **数据结构与初始化**

- **邻接表**：使用`vector<vector<pii>> adj`存储图，其中`pii`是`pair<int,int>`，表示`{邻接顶点, 边权值}`。
- 辅助数组：
  - `key`：记录每个顶点到当前生成树的最小权值，初始为`INT_MAX`。
  - `parent`：记录生成树中每个顶点的父节点，初始为`-1`。
  - `inMST`：标记顶点是否已加入生成树，初始为`false`。
- **优先队列**：`priority_queue<pii, ..., greater<pii>>`，按权值升序排列，用于高效选择最小边。

### 2. **算法流程**

1. **初始化**：从顶点0开始，设置`key[0] = 0`，并将其加入优先队列。
2. **主循环**：
   - **选择顶点**：取出队列中权值最小的顶点`u`，标记为已加入生成树。
   - **更新邻居**：遍历`u`的邻居`v`，若`v`未加入生成树且边权值小于`key[v]`，则更新`key[v]`和`parent[v]`，并将`{key[v], v}`入队。
3. **输出结果**：循环结束后，输出生成树的边及其权值。

### 3. **示例图分析**

- 输入图：5个顶点的无向图，邻接表如下：

  ```cpp
  adj = {
      {{1, 2}, {3, 6}},         // 0
      {{0, 2}, {2, 3}, {3, 8}, {4, 5}}, // 1
      {{1, 3}, {4, 7}},         // 2
      {{0, 6}, {1, 8}, {4, 9}}, // 3
      {{1, 5}, {2, 7}, {3, 9}}  // 4
  };
  ```

- 输出：生成树的边为：

  ```markdown
  0 - 1 (weight: 2)
  1 - 2 (weight: 3)
  0 - 3 (weight: 6)
  1 - 4 (weight: 5)
  ```

  总权值为2+3+6+5=162 + 3 + 6 + 5 = 162+3+6+5=16。

### 4. **时间复杂度与空间复杂度**

- **时间复杂度**：$O(E \log V)$，优先队列每次操作$O(\log V)$，最多处理$E$条边。
- **空间复杂度**：$O(V + E)$，存储邻接表和辅助数组。

### 5. **关键点**

- **贪心策略**：每次选择最小权值边扩展生成树。
- **优先队列优化**：避免每次遍历所有顶点，提升效率。

如需进一步优化（如处理大规模图），可结合斐波那契堆等数据结构。

## 2. **Kruskal算法实现（并查集优化）**

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

// 定义边的结构体，包含起点u、终点v和权重weight
struct Edge {
    int u, v, weight;
    Edge(int u, int v, int w) : u(u), v(v), weight(w) {}  // 构造函数初始化
};

// 并查集类（Union-Find）用于检测环
class UnionFind {
    vector<int> parent;  // 存储每个节点的父节点
public:
    UnionFind(int size) : parent(size) {  // 构造函数初始化
        for (int i = 0; i < size; ++i) 
            parent[i] = i;  // 初始时每个节点自成一集合
    }
    
    // 查找根节点（带路径压缩优化）
    int find(int x) {
        if (parent[x] != x) 
            parent[x] = find(parent[x]);  // 递归压缩路径
        return parent[x];
    }
    
    // 合并两个集合（按秩合并的简化版）
    bool unite(int x, int y) {
        int rootX = find(x), rootY = find(y);
        if (rootX == rootY) return false;  // 已在同一集合，合并失败
        parent[rootX] = rootY;             // 合并集合
        return true;
    }
};

// Kruskal算法实现函数
vector<Edge> kruskalMST(int V, vector<Edge>& edges) {
    // 1. 按边权升序排序（贪心选择）
    sort(edges.begin(), edges.end(), [](const Edge& a, const Edge& b) {
        return a.weight < b.weight;
    });
    
    UnionFind uf(V);       // 初始化并查集
    vector<Edge> mst;      // 存储最小生成树的边
    
    // 2. 遍历所有边
    for (const Edge& e : edges) {
        if (uf.unite(e.u, e.v)) {  // 如果边不形成环
            mst.push_back(e);      // 加入生成树
            if (mst.size() == V - 1) break;  // 边数达标时提前终止
        }
    }
    return mst;
}

int main() {
    int V = 4;  // 顶点数
    // 边集合（示例数据）
    vector<Edge> edges = {
        {0, 1, 1}, {1, 2, 2}, {0, 2, 3}, {0, 3, 4}
    };
    
    // 计算最小生成树
    vector<Edge> mst = kruskalMST(V, edges);
    
    // 输出结果
    cout << "Kruskal MST Edges:\n";
    for (const Edge& e : mst)
        cout << e.u << " - " << e.v << " (weight: " << e.weight << ")\n";
    
    return 0;
}
```

------

### 总结

- **Prim**：适合稠密图，基于顶点扩展。
- **Kruskal**：适合稀疏图，基于边选择，需排序和并查集。
- 两者均保证生成树的边权值和最小，但实现策略不同。

